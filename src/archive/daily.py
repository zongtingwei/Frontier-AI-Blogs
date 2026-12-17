"""Serialized daily writer using isolated checkouts and fast-forward-only publication."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timezone, timedelta
import fcntl
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import uuid
from zoneinfo import ZoneInfo

import yaml

from archive.pipeline import ROOT, read_json, write_json, now
from archive import english_summaries as en, english_review as review

REMOTE = 'git@github.com:zongtingwei/Frontier-AI-Blogs.git'
CODE_ROOT = Path(__file__).resolve().parents[2]


@contextmanager
def writer_lock(path):
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open('a') as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        yield


def git(root, *args, check=True):
    return subprocess.run(['git', '-C', str(root), *args], check=check, text=True, capture_output=True)


def run_module(work, module, *args):
    env = dict(os.environ, BLOG_ARCHIVE_ROOT=str(work), PYTHONPATH=str(CODE_ROOT / 'src'))
    subprocess.run([sys.executable, '-m', 'archive.' + module, *map(str, args)], env=env, check=True)


def stale_archive(root, at=None):
    at = at or datetime.now(timezone.utc)
    result = read_json(root / 'reports/latest-run.json', {})
    try:
        finished = datetime.fromisoformat(result['finished_at'])
        zone = ZoneInfo('Asia/Shanghai')
        return (result.get('status', 'success') != 'success' or result.get('full_scan') is False
                or finished.astimezone(zone).date() != at.astimezone(zone).date()
                or at - finished > timedelta(hours=18))
    except (KeyError, TypeError, ValueError):
        return True


def restore_completed(previous, work, *, copy_cache=True):
    """Reuse results only when their source versions still match the new main."""
    if not previous or not previous.is_dir():
        return
    before = read_json(previous / 'state/catalog.json', {})
    after = read_json(work / 'state/catalog.json', {})
    for rid, rec in after.items():
        old = before.get(rid, {})
        if rec.get('status') != 'archived' or old.get('content_hash') != rec.get('content_hash'):
            continue
        source = previous / old['path']
        target = work / rec['path']
        try:
            old_header, old_body = en.chinese_content(old, previous)
            try:
                header, _ = en.chinese_content(rec, work)
            except (OSError, ValueError):
                header = {}
            if header.get('source_content_hash') != rec['content_hash'] and old_header.get('source_content_hash') == rec['content_hash']:
                shutil.copy2(source / 'summary.zh.md', target / 'summary.zh.md')
            if not en.current(rec, work) and en.current(old, previous):
                _, body = en.chinese_content(rec, work)
                if body == old_body:
                    shutil.copy2(source / 'summary.en.md', target / 'summary.en.md')
        except (OSError, ValueError, KeyError, yaml.YAMLError):
            continue
    if not copy_cache:
        return
    # Preserve unresolved findings across retries; stale fingerprints are ignored.
    for name in ('english-review', 'classification', 'model-reports', 'report-ownership', 'report-cli'):
        cache = previous / '.cache' / name
        if cache.is_dir():
            shutil.copytree(cache, work / '.cache' / name, dirs_exist_ok=True)


def recent_blog_gaps(root, at=None):
    """Include the entire four-publisher history, not only the last seven days."""
    at = at or datetime.now(timezone.utc)
    cutoff = (at - timedelta(days=7)).date().isoformat()
    records = read_json(root / 'state/catalog.json', {})
    return [r['id'] for r in records.values()
            if r.get('kind') != 'model_report' and ((r.get('published_at') or '') >= cutoff
                or r.get('publisher') in ('google','qwen','tencent','bytedance'))
            and (r.get('status') != 'archived' or not en.current(r, root)
                 or not review.reviewed(r, root))]


def failed_blog_sources(root):
    """A successful summary pass must not conceal lost discovery coverage."""
    states = read_json(root / 'state/sources.json', {})
    return [name for name, state in states.items()
            if state.get('discovery_health') == 'failed']


def record_briefing(root, payload):
    publisher = payload['publisher']
    if publisher not in ('openai', 'anthropic'):
        raise ValueError('Invalid publisher')
    if not payload.get('thread_id') or not payload.get('markdown', '').strip():
        raise ValueError('A thread and final briefing text are required')
    items = payload['articles']
    if not isinstance(items, list) or not items or len({x['article_id'] for x in items}) != len(items):
        raise ValueError('Select unique article IDs; an empty briefing needs no delivery record')
    records = read_json(root / 'state/catalog.json', {})
    path = root / f'state/deliveries/{publisher}.json'
    ledger = read_json(path, {'items': []})
    sent = {(x.get('article_id'), x.get('content_hash')): x for x in ledger['items']}
    duplicates = [sent[(x['article_id'], x['content_hash'])] for x in items if (x['article_id'], x['content_hash']) in sent]
    if duplicates:
        digest_paths = {x.get('digest_path') for x in duplicates}
        if len(duplicates) == len(items) and len(digest_paths) == 1 and None not in digest_paths:
            return dict(already_saved=True, digest_path=duplicates[0]['digest_path'])
        raise ValueError('Selection overlaps previous deliveries; rebuild from fresh candidates')
    for item in items:
        rec = records[item['article_id']]
        if rec['publisher'] != publisher or rec.get('status') != 'archived' or rec['content_hash'] != item['content_hash']:
            raise ValueError('Selected article changed; refresh the briefing')
        if not review.reviewed(rec, root):
            raise ValueError('Selected article is missing a current reviewed bilingual summary')
        from archive.classification import ready
        if not ready(rec, read_json(root / 'state/classifications.json', {}).get(rec['id'], {}), root):
            raise ValueError('Selected article is missing a current reviewed topic classification')
    date = datetime.now(ZoneInfo('Asia/Shanghai')).strftime('%Y-%m-%d')
    folder = root / 'digests/curated' / publisher
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / f'{date}.md'
    if target.exists():
        target = folder / f'{date}-{datetime.now(ZoneInfo("Asia/Shanghai")):%H%M%S}-{uuid.uuid4().hex[:6]}.md'
    target.write_text(payload['markdown'].strip() + '\n')
    relative = target.relative_to(root).as_posix()
    for item in items:
        rec = records[item['article_id']]
        ledger['items'].append(dict(article_id=rec['id'], url=rec.get('canonical_url') or rec['url'],
            content_hash=rec['content_hash'], delivered_at=now(), thread_id=payload['thread_id'], digest_path=relative))
    write_json(path, ledger)
    return dict(already_saved=False, digest_path=relative)


def publish(work, message):
    git(work, 'add', 'articles', 'indexes', 'reports', 'state', 'digests', 'README.md', 'README.en.md')
    if git(work, 'diff', '--cached', '--quiet', check=False).returncode == 0:
        return True
    name = git(CODE_ROOT, 'config', '--get', 'user.name').stdout.strip()
    email = git(CODE_ROOT, 'config', '--get', 'user.email').stdout.strip()
    git(work, '-c', f'user.name={name}', '-c', f'user.email={email}',
        'commit', '--quiet', '-m', message)
    return push_commit(work)


def push_commit(work):
    # Retry the already validated commit. A dropped acknowledgement can mean
    # that the server accepted it, so check the remote before uploading again.
    head = git(work, 'rev-parse', 'HEAD').stdout.strip()
    for attempt in range(3):
        result = git(work, '-c', 'lfs.concurrenttransfers=2', '-c', 'lfs.activitytimeout=120',
                     'push', 'origin', 'HEAD:refs/heads/main', check=False)
        if result.returncode == 0:
            return True
        fetched = git(work, 'fetch', '--quiet', 'origin', 'main', check=False)
        if fetched.returncode == 0:
            remote = git(work, 'rev-parse', 'origin/main').stdout.strip()
            if remote == head:
                return True
            if remote != git(work, 'rev-parse', '--verify', 'HEAD^', check=False).stdout.strip():
                return False
        if attempt < 2:
            print('Push unconfirmed, retrying commit', head[:12], flush=True)
            time.sleep(5 * (attempt + 1))
    raise RuntimeError('Unable to confirm publication of retained commit ' + head)


def execute(args):
    runtime = ROOT / '.cache/daily-sync'
    with writer_lock(runtime / 'writer.lock'):
        state_path = runtime / ('status.json' if args.command == 'sync' else 'record-status.json')
        saved = read_json(state_path, {})
        previous = Path(saved['worktree']) if saved.get('worktree') else None
        payload = read_json(args.input, {}) if args.command == 'record' else None
        for attempt in range(3):
            reusable = (attempt == 0 and saved.get('status') == 'success' and previous
                        and previous.parent == runtime and (previous / '.git').is_dir()
                        and not git(previous, 'status', '--porcelain').stdout.strip())
            work = previous if reusable else runtime / ('run-' + datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + uuid.uuid4().hex[:8])
            # Reuse clean, successful task checkouts; retain failed work for recovery.
            if not reusable:
                subprocess.run(['git', 'clone', '--quiet', '--shared', '--no-checkout', str(CODE_ROOT), str(work)], check=True)
            # Carry repository-specific network overrides into isolated daily checkouts.
            for option in ('http.proxy', 'https.proxy'):
                setting = git(CODE_ROOT, 'config', '--local', '--get', option, check=False)
                if setting.returncode == 0:
                    git(work, 'config', '--local', option, setting.stdout.strip())
            if (CODE_ROOT / '.gitattributes').exists():
                common = git(CODE_ROOT, 'rev-parse', '--path-format=absolute', '--git-common-dir').stdout.strip()
                git(work, 'config', '--local', 'lfs.storage', str(Path(common) / 'lfs'))
                git(work, 'lfs', 'install', '--local')
            git(work, 'remote', 'set-url', 'origin', args.remote)
            git(work, 'fetch', '--quiet', 'origin', 'main')
            git(work, 'checkout', '--quiet', '--detach', 'origin/main')
            if (work / '.gitattributes').exists():
                git(work, 'lfs', 'pull', 'origin')
            if args.command == 'sync' and previous != work:
                restore_completed(previous, work)
            write_json(state_path, dict(status='running', worktree=str(work), started_at=now()))
            try:
                if args.command == 'sync':
                    options = ['--workers', str(args.workers)]
                    if args.credentials_docx:
                        options += ['--credentials-docx', str(args.credentials_docx)]
                    if not getattr(args, 'reports_only', False):
                        if getattr(args, 'force_scan', False) or stale_archive(work):
                            run_module(work, 'pipeline', '--mode', 'daily', '--workers', str(args.workers))
                        # New URLs from a failed run do not exist in the remote
                        # catalog until discovery finishes; reuse their reviewed
                        # summaries now that matching originals are available.
                        if previous != work:
                            restore_completed(previous, work, copy_cache=False)
                        run_module(work, 'enrich', *options, '--allow-pending-reports')
                        if not publish(work, 'archive: refresh bilingual blog reading'):
                            previous = work
                            continue
                        # Export after the verified blog commit, before potentially slow PDFs.
                        run_module(work, 'site_export', '--output', str(runtime / 'site-catalog.json'))
                        if getattr(args, 'blogs_only', False):
                            failed_sources = failed_blog_sources(work)
                            if failed_sources and not getattr(args, 'publish_partial', False):
                                raise RuntimeError('Blog discovery coverage lost: ' + ', '.join(failed_sources))
                            missing = recent_blog_gaps(work)
                            if missing and not getattr(args, 'publish_partial', False):
                                raise RuntimeError(f'{len(missing)} blogs still need archival or review, including historical backlog')
                            result = read_json(work / 'reports/bilingual-sync.json', {})
                            result.update(status='partial' if failed_sources or missing else 'success', phase='blogs', worktree=str(work), commit=git(work,'rev-parse','HEAD').stdout.strip(),site_catalog=str(runtime / 'site-catalog.json'))
                            write_json(state_path, result)
                            print(json.dumps(result, ensure_ascii=False), flush=True)
                            return result
                    write_json(state_path, dict(status='running', phase='reports', worktree=str(work),
                        blog_commit=git(work, 'rev-parse', 'HEAD').stdout.strip(), updated_at=now()))
                    run_module(work, 'model_reports', *options)
                    if previous != work:
                        restore_completed(previous, work, copy_cache=False)
                    run_module(work, 'enrich', *options)
                    result = read_json(work / 'reports/bilingual-sync.json', {})
                else:
                    result = record_briefing(work, payload)
                    run_module(work, 'summaries', 'report')
                    run_module(work, 'briefing')
                    run_module(work, 'validate')
                if publish(work, 'archive: synchronize bilingual reading and briefings'):
                    if args.command == 'sync' and not getattr(args, 'reports_only', False):
                        failed_sources = failed_blog_sources(work)
                        if failed_sources:
                            raise RuntimeError('Blog discovery coverage lost: ' + ', '.join(failed_sources))
                        missing = recent_blog_gaps(work)
                        if missing:
                            write_json(work / '.cache/recent-blog-gaps.json', missing)
                            raise RuntimeError(f'{len(missing)} recent blogs still need archival or bilingual review; verified pages published')
                    result.update(status='success', worktree=str(work), commit=git(work, 'rev-parse', 'HEAD').stdout.strip())
                    write_json(state_path, result)
                    print(json.dumps(result, ensure_ascii=False), flush=True)
                    return result
            except Exception:
                write_json(state_path, dict(status='failed', worktree=str(work), finished_at=now()))
                raise
            previous = work
        raise RuntimeError('Main changed during all publication attempts; rerun to resume saved work')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('command', choices=['sync', 'record'])
    parser.add_argument('--credentials-docx', type=Path)
    parser.add_argument('--workers', type=int, default=6)
    phases = parser.add_mutually_exclusive_group()
    phases.add_argument('--blogs-only', action='store_true')
    phases.add_argument('--reports-only', action='store_true')
    parser.add_argument('--remote', default=REMOTE)
    parser.add_argument('--input', type=Path)
    args = parser.parse_args()
    if args.workers < 1 or (args.command == 'record' and not args.input):
        parser.error('Positive workers and --input for record are required')
    execute(args)


if __name__ == '__main__':
    main()
