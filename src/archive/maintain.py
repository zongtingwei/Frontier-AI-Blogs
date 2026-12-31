"""Daily archive and Pages lifecycle. Re-enter after interruption using the same command."""
import argparse
from datetime import datetime
import fcntl
import json
import os
from pathlib import Path
import time
from types import SimpleNamespace
from zoneinfo import ZoneInfo

from archive import daily, pages_sync
from archive.pages_sync import require
from archive.pipeline import read_json, write_json, now

ZONE = ZoneInfo('Asia/Shanghai')
BLOGS = {'openai', 'anthropic', 'claude', 'google-gemini', 'google-deepmind', 'google-workspace',
         'google-chinese', 'qwen', 'hunyuan', 'tencent-news', 'bytedance-seed'}
REPORTS = {'openai', 'anthropic', 'google', 'qwen', 'tencent', 'bytedance'}
PENDING = ('chinese_pending', 'english_pending', 'review_pending', 'classification_pending')


def current(timestamp, *, at=None):
    """A delayed evening check after midnight must not replace the 08:30 scan."""
    if not timestamp:
        return False
    local = (at or datetime.now(ZONE)).astimezone(ZONE)
    checked = datetime.fromisoformat(timestamp).astimezone(ZONE)
    first_run = local.replace(hour=8, minute=30, second=0, microsecond=0)
    return checked.date() == local.date() and (checked >= first_run) == (local >= first_run)


def blogs_ready(work):
    scan = read_json(work / 'reports/latest-run.json', {})
    sources = read_json(work / 'state/sources.json', {})
    return (current(scan.get('finished_at')) and scan.get('status') == 'success'
            and scan.get('full_scan', True) and scan.get('mode') == 'daily'
            and scan.get('pending') == scan.get('failures') == 0 and BLOGS <= sources.keys()
            and all(current(s.get('last_success_at')) and s.get('discovery_health') == 'healthy'
                    and not s.get('errors') for s in sources.values()))


def reports_ready(work, saved):
    summary = read_json(work / 'reports/model-report-sync.json', {})
    sources = read_json(work / 'state/report-sources.json', {})
    healthy = {k for k, s in sources.items() if current(s.get('checked_at'))
               and s.get('discovered') and not s.get('errors')}
    # Earlier manual runs recorded the three GitHub inventories in a separate audit.
    if saved.get('audit_path'):
        audit = read_json(Path(saved['audit_path']), {})
        if audit.get('archive') == saved['commit'] and audit.get('revision') == saved.get('site_revision'):
            healthy.update(k for k, s in audit.get('repository_counts', {}).items() if s.get('read'))
    return (saved.get('scope') == 'all' and REPORTS <= healthy and current(summary.get('finished_at'))
            and summary.get('pending') == summary.get('source_errors') == 0 and not summary.get('pending_ids')
            and saved.get('report_pending') == saved.get('report_source_errors') == 0)


def up_to_date(runtime, saved, *, checkpoint=False):
    if not (saved.get('status') == 'success' and current(saved.get('finished_at'))
            and all(saved.get(field) == 0 for field in PENDING)):
        return False
    work = Path(saved['worktree'])
    if work.parent != runtime or not (work / '.git').is_dir():
        return False
    git = daily.git
    require(git(work, 'remote', 'get-url', 'origin').stdout.strip() == daily.REMOTE, 'Wrong checkout remote')
    git(work, 'fetch', '--quiet', 'origin', 'main')
    if not checkpoint and (git(work, 'status', '--porcelain').stdout or
                           git(work, 'rev-parse', 'HEAD').stdout.strip() != saved['commit']):
        return False
    return (git(work, 'merge-base', '--is-ancestor', saved['commit'], 'origin/main', check=False).returncode == 0
            and git(work, 'diff', '--quiet', saved['commit'], 'origin/main', '--',
                    'articles', 'state', 'src/archive/site_export.py', 'config', check=False).returncode == 0
            and (checkpoint or blogs_ready(work)))


def stage(args, blogs):
    return daily.execute(SimpleNamespace(command='sync', workers=args.workers, credentials_docx=args.credentials_docx,
                         remote=daily.REMOTE, blogs_only=blogs, reports_only=not blogs,
                         force_scan=True, publish_partial=True))


def finish(runtime, saved, args):
    work = Path(saved['worktree'])
    revision = saved.get('site_revision')
    deploy = daily.git(work, 'log', '-1', '--format=%H', 'origin/main', '--',
                       'pages', '.github/workflows/pages.yml').stdout.strip()
    verified = saved.get('site_verified') and deploy == saved.get('site_deployment_commit') and revision
    if verified:
        require(saved.get('site_count') == saved['articles'], 'Wrong deployment size')
    if args.confirm_browser:
        require(verified and args.confirm_browser == revision, 'Browser result belongs to a different deployment')
        saved['browser_verified_revision'] = revision
    elif verified:
        if args.verify_only or saved.get('browser_verified_revision') != revision:
            saved.update(pages_sync.verify(deploy, revision, saved['articles']))
    else:
        require(not args.verify_only, 'Pages release required')
        saved.pop('browser_verified_revision', None)
        saved.update(pages_sync.sync(saved, runtime, True))
    with daily.writer_lock(runtime / 'writer.lock'):
        latest = read_json(runtime / 'status.json', {})
        require(latest.get('commit') == saved['commit'] and latest.get('status') == 'success', 'Archive changed')
        if saved != latest:
            write_json(runtime / 'status.json', saved)
    return dict(status='complete' if saved.get('browser_verified_revision') == saved['site_revision']
                else 'check_browser', commit=saved['commit'], revision=saved['site_revision'],
                count=saved['site_count'], deployment=saved.get('deployment', saved['site_deployment_commit']))


def cycle(runtime, args):
    checkpoint = runtime / 'blogs.json'
    saved = read_json(runtime / 'status.json', {})
    readonly = args.verify_only or args.confirm_browser
    with daily.writer_lock(runtime / 'writer.lock'):
        ready = up_to_date(runtime, saved)
        complete = ready and reports_ready(Path(saved['worktree']), saved)
        if not ready and not readonly:
            # A failed PDF pass can leave a dirty checkout. Reuse only its committed blog baseline.
            ready = up_to_date(runtime, read_json(checkpoint, {}), checkpoint=True)
    if complete:
        return finish(runtime, saved, args)
    require(not readonly, 'Archive not yet complete for today')
    if not ready:
        try:
            blog = stage(args, True)
            if blog['status'] == 'success' and blogs_ready(Path(blog['worktree'])):
                write_json(checkpoint, blog)
                ready = True
            pages_sync.sync(blog, runtime, False)
        except Exception as exc:
            print('Blog phase needs attention, continuing reports:', type(exc).__name__, flush=True)
    saved = stage(args, False)
    with daily.writer_lock(runtime / 'writer.lock'):
        if not ready:
            # A reports-only checkout can inherit a successful scheduled scan
            # even when this run's more recent blog review failed.
            latest = read_json(runtime / 'status.json', {})
            if latest.get('commit') == saved['commit']:
                latest.update(status='partial', retry_phase='blogs')
                write_json(runtime / 'status.json', latest)
            raise RuntimeError('Reports archived, blog scan or review still incomplete')
        ready = up_to_date(runtime, saved) and reports_ready(Path(saved['worktree']), saved)
    require(ready, 'Incomplete or changed archive, retry required')
    return finish(runtime, saved, args)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--credentials-docx', type=Path)
    parser.add_argument('--workers', type=int, default=12)
    checks = parser.add_mutually_exclusive_group()
    checks.add_argument('--verify-only', action='store_true')
    checks.add_argument('--confirm-browser', metavar='REVISION')
    args = parser.parse_args()
    root = daily.CODE_ROOT
    require(root == daily.ROOT and args.workers > 0, 'Invalid archive root or workers')
    require(daily.git(root, 'remote', 'get-url', 'origin').stdout.strip() == daily.REMOTE, 'Wrong remote')
    require(daily.git(root, 'config', 'user.name').stdout.strip() == 'zongtingwei', 'Wrong author')
    os.environ['ARCHIVE_SCAN_REPOSITORIES'] = '1'
    runtime = root / '.cache/daily-sync'
    runtime.mkdir(parents=True, exist_ok=True)
    with (runtime / 'maintenance.lock').open('a') as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print('Already running')
            return
        attempts = 1 if args.verify_only or args.confirm_browser else 3
        for attempt in range(attempts):
            try:
                result = cycle(runtime, args)
                print(json.dumps(result), flush=True)
                return
            except Exception as exc:
                if attempt + 1 == attempts:
                    raise
                print(now(), type(exc).__name__, 'Retrying from checkpoint', flush=True)
                time.sleep(30 * (attempt + 1))


if __name__ == '__main__':
    main()
