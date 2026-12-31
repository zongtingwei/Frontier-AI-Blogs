from datetime import datetime, timezone
from types import SimpleNamespace

import pytest

from archive import daily, maintain as job, model_reports as reports, pages_sync, report_repositories
from archive.pipeline import write_json, now


def test_yesterday_is_not_a_daily_scan(tmp_path):
    write_json(tmp_path / 'reports/latest-run.json', {'finished_at': '2026-12-11T15:55:00+00:00'})
    assert daily.stale_archive(tmp_path, datetime(2026, 12, 11, 16, 5, tzinfo=timezone.utc))


def test_late_evening_check_does_not_suppress_morning_scan():
    overnight = '2026-12-31T16:21:00+00:00'  # Jan 1, 00:21 in Beijing
    before = datetime(2027, 1, 1, 0, 29, 59, tzinfo=timezone.utc)
    first = datetime(2027, 1, 1, 0, 30, tzinfo=timezone.utc)
    later = datetime(2027, 1, 1, 12, 30, tzinfo=timezone.utc)
    assert job.current(overnight, at=before)
    assert not job.current(overnight, at=first)
    assert not job.current(overnight, at=later)
    assert job.current('2027-01-01T08:30:00+08:00', at=later)
    assert not job.current('2026-12-31T15:59:00+00:00', at=before)
    assert not job.current(None, at=first)


def test_require_all_six_current_report_sources(tmp_path):
    summary = dict(finished_at=now(), pending=0, pending_ids=[], source_errors=0)
    write_json(tmp_path / 'reports/model-report-sync.json', summary)
    saved = dict(scope='all', report_pending=0, report_source_errors=0)
    sources = {name: dict(checked_at=now(), discovered=1, errors=[]) for name in job.REPORTS}
    path = tmp_path / 'state/report-sources.json'
    write_json(path, sources)
    assert job.reports_ready(tmp_path, saved)
    sources['tencent']['errors'].append('timeout')
    write_json(path, sources)
    assert not job.reports_ready(tmp_path, saved)
    sources.pop('tencent')
    write_json(path, sources)
    assert not job.reports_ready(tmp_path, saved)


def test_repository_links_ignore_comments_foreign_hosts_and_correct_hy4():
    md = ('<!-- [Report](https://hy.tencent.ai/Hy4_system_card.pdf) -->'
          '[Model card](https://other.test/model.pdf) [System card](https://hy.tencent.ai/Hy4_system_card.pdf)')
    assert list(report_repositories.links(md, 'https://github.com/', {'cdn-front.hy.tencent.ai'})) == [
        'https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf']


def test_unchanged_ocr_only_when_file_and_text_match(tmp_path, monkeypatch):
    content = b'%PDF-test'
    url = 'https://example.org/report.pdf'
    response = SimpleNamespace(url=url, content=content)
    monkeypatch.setattr(reports, 'request', lambda url: response)
    previous = dict(file_hash=reports.sha(content), content_hash=reports.sha('text'), ocr_pages=[2], format='pdf')
    entry = dict(id='id', record_id='id', status='archived', url=url, fetched=previous)
    write_json(tmp_path / 'state/catalog.json', {'id':dict(previous, path='article')})
    folder = tmp_path / 'article'
    folder.mkdir()
    (folder / 'original.md').write_text('header\n\ntitle\n\ntext\n')
    monkeypatch.setattr(reports, 'extract_pdf', lambda data: ('changed', {}))
    assert reports.fetch(entry, tmp_path, force=True)['content_hash'] == previous['content_hash']
    response.content += b'2'
    assert reports.fetch(entry, tmp_path, force=True)['content_hash'] == reports.sha('changed')
    response.content = content
    (folder / 'original.md').write_text('header\n\ntitle\n\nwrong')
    assert reports.fetch(entry, tmp_path, force=True)['content_hash'] == reports.sha('changed')


def test_recent_error_must_retry_even_if_reviewed(tmp_path, monkeypatch):
    entry = dict(id='x', url='https://example.com/test.pdf', status='excluded', fetched={'file_hash':'x'},
                 scope=dict(reviewed=True, scope_version=reports.SCOPE_VERSION), last_checked_at=now(), last_error='timeout')
    write_json(tmp_path / 'state/report-inventory.json', {'x':entry})
    calls = []
    def fetch(entry, root, force):
        calls.append(force)
        return entry['fetched']
    monkeypatch.setattr(reports, 'fetch', fetch)
    monkeypatch.setattr(reports, 'render', lambda *args: None)
    entry['scope'].update(include=False, reason='out of scope')
    write_json(tmp_path / 'state/report-inventory.json', {'x':entry})
    result = reports.sync(root=tmp_path, discover_sources=False, inventory_only=True)
    assert calls == [True] and result['pending'] == 0


def test_recover_failures_then_skip_completed_day(tmp_path, monkeypatch):
    args = SimpleNamespace(verify_only=False, confirm_browser=None)
    calls = []
    path = tmp_path / 'status.json'
    def stage(args, blogs):
        calls.append('blog' if blogs else 'report')
        if calls.count('report') == 1:
            write_json(path, {'status':'failed'})
            raise TimeoutError
        value = dict(commit='archive', status='success', worktree=str(tmp_path), articles=7, scope='blogs' if blogs else 'all')
        write_json(path, value)
        return value
    def release(saved, runtime, final):
        calls.append('final' if final else 'preview')
        if not final or calls.count('final') == 1:
            raise TimeoutError
        return dict(site_verified=True, site_count=7, site_revision='rev', site_deployment_commit='pages')
    monkeypatch.setattr(job, 'up_to_date', lambda rt, state, **kwargs: state.get('status') == 'success')
    monkeypatch.setattr(job, 'blogs_ready', lambda work: True)
    monkeypatch.setattr(job, 'reports_ready', lambda work, state: state['scope'] == 'all')
    monkeypatch.setattr(daily, 'git', lambda *a: SimpleNamespace(stdout='pages'))
    monkeypatch.setattr(job, 'stage', stage)
    monkeypatch.setattr(pages_sync, 'sync', release)
    for _ in range(2):
        with pytest.raises(TimeoutError):
            job.cycle(tmp_path, args)
    assert job.cycle(tmp_path, args)['status'] == 'check_browser'
    args.confirm_browser = 'old'
    with pytest.raises(ValueError):
        job.cycle(tmp_path, args)
    args.confirm_browser = 'rev'
    assert job.cycle(tmp_path, args)['status'] == 'complete'
    args.confirm_browser = None
    assert job.cycle(tmp_path, args)['status'] == 'complete'
    assert calls == ['blog','preview','report','report','final','final']


def test_failed_blog_review_cannot_be_hidden_by_report_success(tmp_path, monkeypatch):
    args = SimpleNamespace(verify_only=False, confirm_browser=None)
    path = tmp_path / 'status.json'
    def stage(args, blogs):
        if blogs:
            raise ValueError('failed blog review')
        result = dict(status='success', scope='all', worktree=str(tmp_path), commit='report')
        write_json(path, result)
        return result
    monkeypatch.setattr(job, 'stage', stage)
    monkeypatch.setattr(job, 'up_to_date', lambda rt, state, **kwargs: state.get('status') == 'success')
    monkeypatch.setattr(job, 'reports_ready', lambda work, state: True)
    with pytest.raises(RuntimeError, match='blog scan or review'):
        job.cycle(tmp_path, args)
    status = job.read_json(path, {})
    assert status['status'] == 'partial'
    assert status['retry_phase'] == 'blogs'


def test_readme_recovers_from_busy_raw_cdn(monkeypatch):
    rr = report_repositories
    repo = dict(full_name='QwenLM/Model', default_branch='release/v1')
    calls = []
    monkeypatch.setattr(rr.time, 'sleep', lambda _: None)
    def get(url, **kwargs):
        calls.append(url)
        return SimpleNamespace(status_code=503)
    def api(cmd, **kwargs):
        assert cmd[-1] == 'repos/QwenLM/Model/readme?ref=release%2Fv1'
        return b'{"type":"file","path":"README.md","size":5,"encoding":"base64","content":"SGVsbG8="}'
    monkeypatch.setattr(rr.requests, 'get', get)
    monkeypatch.setattr(rr.subprocess, 'check_output', api)
    assert rr.readme(repo) == ('https://github.com/QwenLM/Model/blob/release/v1/README.md', 'Hello')
    assert len(calls) == 3 and len(set(calls)) == 1
    monkeypatch.setattr(rr.subprocess, 'check_output', lambda *a, **k: b'{}')
    with pytest.raises(rr.requests.RequestException, match='HTTP 503'):
        rr.readme(repo)


def test_readme_retry_and_missing_filename(monkeypatch):
    rr = report_repositories
    monkeypatch.setattr(rr.time, 'sleep', lambda _: None)
    replies = iter([rr.requests.Timeout(), SimpleNamespace(status_code=404),
                    SimpleNamespace(status_code=200, content=b'report', raise_for_status=lambda: None)])
    def get(url, **kwargs):
        response = next(replies)
        if isinstance(response, Exception):
            raise response
        return response
    monkeypatch.setattr(rr.requests, 'get', get)
    assert rr.readme(dict(full_name='ByteDance-Seed/Model', default_branch='main')) == (
        'https://github.com/ByteDance-Seed/Model/blob/main/Readme.md', 'report')
