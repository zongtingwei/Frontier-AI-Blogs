from datetime import datetime, timezone, timedelta
import hashlib
import json
from pathlib import Path
import shutil
import subprocess

import pytest

from archive import daily, enrich, summaries as zh, pipeline, english_summaries as en, english_review as review
from archive.pipeline import write_json


def fixture_archive(tmp_path, monkeypatch):
    import archive.briefing as briefing
    import archive.validate as validate
    for module in (pipeline, zh, enrich, en, review, briefing, validate):
        monkeypatch.setattr(module, 'ROOT', tmp_path)
    (tmp_path / 'config').mkdir()
    for name in ('summary-prompt.txt', 'topics.yaml', 'classification-prompt.txt', 'report-topic-policy.txt'):
        shutil.copy(Path('config') / name, tmp_path / 'config' / name)
    (tmp_path / 'digests').mkdir()
    records = {}
    for publisher, tag in [('openai', 'llm'), ('anthropic', 'life-sciences')]:
        body = 'We evaluate the model using a collection of carefully reviewed tasks. The study uses controlled benchmarks and does not establish clinical effectiveness.'
        rid = publisher + '-test'
        rec = dict(id=rid, publisher=publisher, source=publisher, status='archived', title='Evaluation',
            url=f'https://example.com/{rid}', canonical_url=f'https://example.com/{rid}',
            path=f'articles/{publisher}/2027/{rid}', tags=[tag], published_at='2027-01-01',
            content_hash=hashlib.sha256(body.encode()).hexdigest(), word_count=len(body.split()))
        folder = tmp_path / rec['path']; folder.mkdir(parents=True)
        (folder / 'original.md').write_text('# Evaluation\n\nSource: ' + rec['url'] + '\n\n' + body + '\n')
        write_json(folder / 'metadata.json', rec)
        records[rid] = rec
    write_json(tmp_path / 'state/catalog.json', records)
    write_json(tmp_path / 'reports/latest-run.json', {'finished_at':datetime.now(timezone.utc).isoformat()})
    return records


def fake_api(calls):
    class Response:
        status_code = 200
        def __init__(self, data): self.data = data
        def json(self): return {'choices':[{'finish_reason':'stop','message':{'content':json.dumps(self.data)}}]}
    def post(url, headers, json, timeout):
        payload = __import__('json').loads(json['messages'][1]['content'])
        system = json['messages'][0]['content']
        if 'Classify official OpenAI' in system:
            calls.extend(('classify-review' if 'separate review pass' in system else 'classify', i['article_id']) for i in payload)
            return Response({'articles':[dict(article_id=i['article_id'], tags=['llm'], evidence={'llm':'We evaluate the model using a collection of carefully reviewed tasks'}, reason='The article describes model evaluation and its limits.') for i in payload]})
        if 'source-grounding editor' in system:
            calls.append(('source-review', payload['summary']['article_id']))
            return Response(dict(faithful=True, issues=[]))
        if 'original' in payload:
            calls.append(('zh', payload['article_id']))
            assert 'does not establish clinical effectiveness' in payload['original']
            return Response({'summaries':[dict(article_id=payload['article_id'], title_zh='模型评测方法',
                summary='文章介绍模型评测的方法和结果，并说明测试场景与样本范围。研究团队讨论了结果的适用边界，不能直接推广到所有实际任务。',
                value='可用于参考任务评测与实验设计。', limitations='文章结果来自特定测试，仍需要独立复核。',
                source_anchor='We evaluate the model using a collection of carefully reviewed tasks')]})
        if 'quality editor' in system:
            calls.extend(('review', item['article_id']) for item in payload)
            return Response({'reviews':[dict(article_id=i['article_id'], faithful=True, issues=[]) for i in payload]})
        calls.extend(('en', item['article_id']) for item in payload)
        return Response({'summaries':[dict(article_id=i['article_id'], title_en='Model evaluation methods',
            summary='The article describes model evaluation methods and results, including the test settings and sample scope. The findings cannot be generalized to all practical tasks.',
            value='The method can inform task evaluation and experimental design.',
            limitations='The results come from specific tests and require independent verification.') for i in payload]})
    return post


def test_pending_pdf_does_not_block_verified_latest_blogs(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    calls = []
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api(calls))
    write_json(tmp_path / 'reports/model-report-sync.json', {'pending': 1, 'source_errors': 0})
    result = enrich.complete(workers=2, allow_pending_reports=True)
    assert result['report_pending'] == 1
    assert result['chinese_pending'] == result['english_pending'] == 0
    for rec in records.values():
        assert review.reviewed(rec, tmp_path)
        for lang in ('zh', 'en'):
            page = tmp_path / f'indexes/{lang}/{rec["publisher"]}/README.md'
            assert rec['id'] in page.read_text()
    with pytest.raises(RuntimeError, match='Report discovery/archive incomplete'):
        enrich.complete(workers=2)


def test_recent_missing_blog_cannot_be_reported_as_success(tmp_path):
    write_json(tmp_path / 'state/catalog.json', {
        'recent': {'id': 'recent', 'status': 'pending', 'published_at': '2026-11-15'},
        'old': {'id': 'old', 'status': 'pending', 'published_at': '2020-01-01'},
        'report': {'id': 'report', 'kind': 'model_report', 'status': 'pending', 'published_at': '2026-11-15'},
    })
    assert daily.recent_blog_gaps(tmp_path, datetime(2026, 11, 16, tzinfo=timezone.utc)) == ['recent']


def test_blog_phase_leaves_unfinished_report_enrichment_for_later(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    rec = records['anthropic-test']
    pdf = b'%PDF-test fixture bytes'
    file_hash = hashlib.sha256(pdf).hexdigest()
    rec.update(kind='model_report', source='model-reports', report_kind='system_card',
               format='pdf', file_hash=file_hash, file_path='files/report.pdf', pages=1,
               revisions=[dict(path='files/report.pdf', file_hash=file_hash)])
    rec['ownership'] = dict(version=1, file_hash=file_hash, publisher=rec['publisher'],
                            authors=[rec['publisher']], method='official_publication_url',
                            evidence=f'https://www.{rec["publisher"]}.com/report')
    folder = tmp_path / rec['path']
    (folder / 'files').mkdir(); (folder / 'files/report.pdf').write_bytes(pdf)
    write_json(folder / 'metadata.json', rec)
    write_json(tmp_path / 'state/catalog.json', records)
    calls = []
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api(calls))
    result = enrich.complete(workers=2, allow_pending_reports=True)
    assert result['scope'] == 'blogs' and result['articles'] == 1
    assert all(rid == 'openai-test' for _, rid in calls)
    assert review.reviewed(records['openai-test'], tmp_path)
    assert not (folder / 'summary.zh.md').exists()
    assert read_json(tmp_path / 'state/catalog.json')['anthropic-test'] == rec


def test_entire_backlog_new_year_both_languages_and_resume(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    calls = []
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api(calls))
    enrich.complete(workers=2)
    assert len(calls) == 12
    for rec in records.values():
        assert review.reviewed(rec, tmp_path)
        year = tmp_path / f'indexes/zh/{rec["publisher"]}/by-year/2027.md'
        assert '[English]' in year.read_text()
        assert 'README.en.md' in (tmp_path / f'indexes/en/{rec["publisher"]}/by-year/2027.md').read_text()
        assert rec['id'] in (tmp_path / f'indexes/public/{rec["publisher"]}.en.jsonl').read_text()
        assert read_json(tmp_path / f'indexes/briefing-{rec["publisher"]}.json')['candidates'][0]['id'] == rec['id']
    enrich.complete(workers=2)
    assert len(calls) == 12  # No API use on repeated successful sync.
    rec = records['openai-test']
    file = tmp_path / rec['path'] / 'original.md'
    body = file.read_text().split('\n\n', 2)[2].removesuffix('\n') + ' A new evaluation was added.'
    file.write_text('# Evaluation\n\nSource: ' + rec['url'] + '\n\n' + body + '\n')
    rec['content_hash'] = hashlib.sha256(body.encode()).hexdigest()
    write_json(tmp_path / rec['path'] / 'metadata.json', rec)
    write_json(tmp_path / 'state/catalog.json', records)
    assert not en.current(rec, tmp_path)
    enrich.complete(workers=2)
    assert calls[12:] == [('zh', 'openai-test'), ('source-review', 'openai-test'), ('en', 'openai-test'), ('classify', 'openai-test'), ('classify-review', 'openai-test')]
    assert review.reviewed(rec, tmp_path)  # Identical bilingual text reuses the bound review cache.


def read_json(path):
    return json.loads(path.read_text())


def test_api_quota_falls_back_and_missing_translation_cannot_pass(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    calls = []
    success = fake_api(calls)
    monkeypatch.setenv('GLM_API_KEY', 'test-glm')
    monkeypatch.setenv('KIMI_API_KEY', 'test-kimi')
    class Limited:
        status_code = 429
    def post(url, **kwargs):
        return Limited() if 'bigmodel' in url else success(url, **kwargs)
    monkeypatch.setattr(enrich.requests, 'post', post)
    assert enrich.complete(workers=1)['articles'] == 2
    assert len(calls) == 12
    for rec in records.values():
        assert review.reviewed(rec, tmp_path)
    # Lost English translation + no service credentials must be a failure, not an empty success.
    rec = records['openai-test']
    path = tmp_path / rec['path'] / 'summary.en.md'
    path.rename(path.with_suffix('.backup'))
    monkeypatch.delenv('GLM_API_KEY'); monkeypatch.delenv('KIMI_API_KEY')
    with pytest.raises(RuntimeError, match='incomplete'):
        enrich.complete(workers=1)


def test_record_is_idempotent_and_rejects_changed_or_wrong_company(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api([]))
    enrich.complete(workers=2)
    rec = records['openai-test']
    payload = dict(publisher='openai', thread_id='existing-thread', markdown='# Daily briefing\n\nTest article',
        articles=[dict(article_id=rec['id'], content_hash=rec['content_hash'])])
    result = daily.record_briefing(tmp_path, payload)
    assert not result['already_saved']
    assert daily.record_briefing(tmp_path, payload)['already_saved']
    assert len(read_json(tmp_path / 'state/deliveries/openai.json')['items']) == 1
    with pytest.raises(ValueError, match='changed'):
        daily.record_briefing(tmp_path, {**payload, 'articles':[dict(article_id=rec['id'], content_hash='changed')]})
    with pytest.raises(ValueError, match='changed'):
        daily.record_briefing(tmp_path, {**payload, 'publisher':'anthropic'})


def test_readme_counts_refresh_without_losing_design(tmp_path):
    from archive.home import refresh
    site = 'https://zongtingwei.github.io/Frontier-AI-Blogs/'
    publishers = ('openai', 'anthropic', 'google', 'qwen', 'tencent', 'bytedance')
    for name in ('README.md', 'README.en.md'):
        shutil.copy(name, tmp_path / name)
    refresh({'a':dict(status='archived', publisher='openai'), 'b':dict(status='pending', publisher='anthropic')}, tmp_path)
    for name in ('README.md', 'README.en.md'):
        text = (tmp_path / name).read_text()
        if 'BLOGS-' in Path(name).read_text():
            assert 'BLOGS-1-' in text and 'alt="1 archived blog posts"' in text
        assert '<img src="assets/logos/cards/openai.svg"' in text
        assert '<strong data-company="openai">1 ' in text
        assert '<strong data-company="qwen">0 ' in text
        assert 'Learn from Frontier AI Blogs' in text
        assert text.count('data-company=') == 6
        for publisher in publishers:
            for view in ('browse', 'trends'):
                assert f'href="{site}#{view}?publisher={publisher}"' in text
            for topic in ('llm', 'productivity', 'life-sciences'):
                assert f'({site}#browse?publisher={publisher}&topic={topic})' in text
        for publisher in ('openai', 'anthropic'):
            assert f'({site}#browse?publisher={publisher}&kind=report)' in text


def test_pdf_anchor_repair_preserves_grounded_excerpt_and_skips_title():
    text = '# Example\n\nSource: https://example.org/model.pdf\n\n## Page 1\n\nGemini 4 Neon — Model Card\n\nWe evaluate the model using a collection of carefully reviewed tasks.\n'
    valid = 'a collection of carefully reviewed tasks'
    item = {'source_anchor': valid}
    enrich.repair_pdf_anchor(item, text)
    assert item['source_anchor'] == valid
    item = {'source_anchor': 'This sentence does not appear in the original.'}
    enrich.repair_pdf_anchor(item, text)
    assert item['source_anchor'] == 'We evaluate the model using a collection of carefully reviewed tasks.'


def test_freshness_missing_old_and_current(tmp_path):
    assert daily.stale_archive(tmp_path)
    at = datetime.now(timezone.utc)
    write_json(tmp_path / 'reports/latest-run.json', {'finished_at':(at-timedelta(hours=19)).isoformat()})
    assert daily.stale_archive(tmp_path, at)
    write_json(tmp_path / 'reports/latest-run.json', {'finished_at':at.isoformat()})
    assert not daily.stale_archive(tmp_path, at)
    write_json(tmp_path / 'reports/latest-run.json', {'finished_at':at.isoformat(), 'full_scan':False})
    assert daily.stale_archive(tmp_path, at)


def test_report_runs_through_bilingual_classification_and_briefing_pipeline(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    rec = records['openai-test']
    pdf = b'%PDF-test fixture bytes'
    file_hash = hashlib.sha256(pdf).hexdigest()
    rec.update(kind='model_report', source='model-reports', report_kind='system_card',
               format='pdf', file_hash=file_hash, file_path='files/report.pdf', pages=1,
               revisions=[dict(path='files/report.pdf', file_hash=file_hash)])
    rec['ownership'] = dict(version=1, file_hash=file_hash, publisher=rec['publisher'],
                            authors=[rec['publisher']], method='official_publication_url',
                            evidence=f'https://www.{rec["publisher"]}.com/report')
    folder = tmp_path / rec['path']
    (folder/'files').mkdir(); (folder/'files/report.pdf').write_bytes(pdf)
    write_json(folder/'metadata.json',rec)
    write_json(tmp_path/'state/catalog.json',records)
    monkeypatch.setenv('GLM_API_KEY','test-key')
    monkeypatch.setattr(enrich.requests,'post',fake_api([]))
    enrich.complete(workers=2)
    for lang, reader in [('zh','README.md'),('en','README.en.md')]:
        index=(tmp_path/f'indexes/{lang}/openai/reports.md').read_text()
        assert rec['id'] in index and reader in index and 'files/report.pdf' in index
        assert rec['id'] not in (tmp_path/f'indexes/{lang}/openai/all.md').read_text()
        assert 'files/report.pdf' in (folder/reader).read_text()
    inputs=read_json(tmp_path/'indexes/briefing-openai.json')
    assert inputs['report_candidates'][0]['id']==rec['id']
    assert inputs['report_candidates'][0]['kind']=='model_report'


@pytest.fixture
def configure_archive_identity(monkeypatch):
    def configure(root):
        monkeypatch.setattr(daily, 'CODE_ROOT', root)
        daily.git(root, 'config', 'user.name', 'Archive Owner')
        daily.git(root, 'config', 'user.email', '1234+archive-owner@users.noreply.github.com')
    return configure


def test_fast_forward_race_never_overwrites_other_writer(tmp_path, configure_archive_identity):
    remote = tmp_path / 'remote.git'
    subprocess.run(['git', 'init', '--bare', '-q', str(remote)], check=True)
    first = tmp_path / 'first'
    subprocess.run(['git', 'clone', '-q', str(remote), str(first)], check=True, capture_output=True)
    daily.git(first, 'checkout', '-b', 'main')
    configure_archive_identity(first)
    for name in ('articles', 'indexes', 'reports', 'state', 'digests'):
        folder = first / name; folder.mkdir(); (folder / '.keep').write_text('')
    for name in ('README.md', 'README.en.md'): (first / name).write_text('Archive\n')
    assert daily.publish(first, 'initial')
    second = tmp_path / 'second'
    subprocess.run(['git', 'clone', '-q', '-b', 'main', str(remote), str(second)], check=True)
    (first / 'state/first.json').write_text('{}')
    (second / 'state/second.json').write_text('{}')
    assert daily.publish(first, 'first writer')
    assert not daily.publish(second, 'second writer')
    identity = 'Archive Owner <1234+archive-owner@users.noreply.github.com>'
    signature = daily.git(second, 'log', '-1', '--format=%an <%ae>%n%cn <%ce>', 'origin/main')
    assert signature.stdout.splitlines() == [identity, identity]
    assert daily.git(second, 'show', 'origin/main:state/first.json').stdout == '{}'
    assert (second / 'state/second.json').exists()  # Losing writer keeps work for retry.


def test_completed_work_resumes_only_against_matching_sources(tmp_path, monkeypatch):
    previous = tmp_path / 'previous'; previous.mkdir()
    records = fixture_archive(previous, monkeypatch)
    fresh = tmp_path / 'fresh'
    shutil.copytree(previous, fresh)
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api([]))
    enrich.complete(workers=2)
    changed = dict(records['anthropic-test'], content_hash='changed')
    write_json(fresh / 'state/catalog.json', {**records, 'anthropic-test':changed})
    daily.restore_completed(previous, fresh)
    assert review.reviewed(records['openai-test'], fresh)
    assert not (fresh / changed['path'] / 'summary.zh.md').exists()


def test_isolated_sync_retries_concurrent_update_and_preserves_dirty_worktree(tmp_path, monkeypatch,
                                                                     configure_archive_identity):
    from types import SimpleNamespace
    remote = tmp_path / 'remote.git'
    subprocess.run(['git', 'init', '--bare', '-q', str(remote)], check=True)
    repo = tmp_path / 'repo'
    subprocess.run(['git', 'clone', '-q', str(remote), str(repo)], check=True, capture_output=True)
    daily.git(repo, 'checkout', '-b', 'main')
    configure_archive_identity(repo)
    for name in ('articles', 'indexes', 'reports', 'state', 'digests'):
        (repo / name).mkdir(); (repo / name / '.keep').write_text('')
    (repo / 'README.md').write_text('Committed\n'); (repo / 'README.en.md').write_text('English\n')
    write_json(repo / 'reports/latest-run.json', {'finished_at':datetime.now(timezone.utc).isoformat()})
    write_json(repo / 'state/catalog.json', {})
    assert daily.publish(repo, 'initial')
    (repo / 'README.md').write_text('Unrelated user edit\n')
    monkeypatch.setattr(daily, 'ROOT', repo)
    runs = []
    def run_module(work, module, *args):
        if module == 'site_export':
            daily.git(work, 'fetch', '--quiet', 'origin', 'main')
            assert daily.git(work, 'show', 'origin/main:reports/bilingual-sync.json').returncode == 0
            write_json(Path(args[1]), {'schema':1,'items':[]})
            return
        if module == 'model_reports':
            # The public reading update must already be on the remote before
            # report extraction starts (which can be slow or fail).
            daily.git(work, 'fetch', '--quiet', 'origin', 'main')
            assert daily.git(work, 'show', 'origin/main:reports/bilingual-sync.json').returncode == 0
            return
        assert module == 'enrich'
        runs.append(work)
        write_json(work / 'reports/bilingual-sync.json', {'articles':0})
    monkeypatch.setattr(daily, 'run_module', run_module)
    real_publish = daily.publish
    def race(work, message):
        if len(runs) == 1:
            other = tmp_path / 'other'
            subprocess.run(['git', 'clone', '-q', '-b', 'main', str(remote), str(other)], check=True)
            (other / 'state/concurrent.json').write_text('{}')
            assert real_publish(other, 'concurrent writer')
        return real_publish(work, message)
    monkeypatch.setattr(daily, 'publish', race)
    result = daily.execute(SimpleNamespace(command='sync', credentials_docx=None, workers=1, remote=str(remote)))
    # One rejected blog publication, then blog and report passes on the new head.
    assert result['status'] == 'success' and len(runs) == 3
    assert (repo / 'README.md').read_text() == 'Unrelated user edit\n'
    assert (Path(result['worktree']) / 'state/concurrent.json').exists()
    assert daily.git(Path(result['worktree']), 'show', 'HEAD:README.md').stdout == 'Committed\n'
    repeated = daily.execute(SimpleNamespace(command='sync', credentials_docx=None, workers=1, remote=str(remote)))
    assert repeated['worktree'] == result['worktree']  # Daily runs do not accumulate successful clones.
    work = Path(repeated['worktree'])
    write_json(work / 'state/sources.json', {'tencent-news': {'discovery_health': 'failed'}})
    assert real_publish(work, 'record blog source outage')
    reports = daily.execute(SimpleNamespace(command='sync', credentials_docx=None, workers=1,
                                             remote=str(remote), reports_only=True))
    assert reports['status'] == 'success'
    assert daily.failed_blog_sources(Path(reports['worktree'])) == ['tencent-news']


def test_writer_lock_excludes_a_second_process(tmp_path):
    import sys
    path = tmp_path / 'writer.lock'
    code = '''import fcntl, sys
with open(sys.argv[1], 'a') as handle:
    try:
        fcntl.flock(handle, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except BlockingIOError:
        sys.exit(0)
    sys.exit(1)
'''
    with daily.writer_lock(path):
        assert subprocess.run([sys.executable, '-c', code, str(path)]).returncode == 0


def test_discovery_gate_distinguishes_lost_sources_from_optional_endpoint_errors(tmp_path):
    write_json(tmp_path / 'state/sources.json', {
        'openai': {'discovery_health': 'ok', 'errors': [{'url':'listing', 'error':'403'}]},
        'google': {'discovery_health': 'failed', 'errors': []},
    })
    assert daily.failed_blog_sources(tmp_path) == ['google']


def test_source_review_rejects_factual_error_before_any_summary_is_saved(tmp_path, monkeypatch):
    import threading
    records = fixture_archive(tmp_path, monkeypatch)
    generator = fake_api([])
    attempts = []
    class Rejected:
        status_code = 200
        def json(self):
            return {'choices':[{'finish_reason':'stop','message':{'content':json.dumps(dict(faithful=False, issues=['Wrong numeric unit.']))}}]}
    def post(url, **kwargs):
        if 'source-grounding editor' in kwargs['json']['messages'][0]['content']:
            return Rejected()
        attempts.append(json.loads(kwargs['json']['messages'][1]['content']))
        return generator(url, **kwargs)
    monkeypatch.setattr(enrich.requests, 'post', post)
    rec = records['openai-test']
    assert not enrich.chinese(rec, 'test-key', 'glm', threading.Event())
    assert len(attempts) == 3 and attempts[1]['corrections_required'] == ['Wrong numeric unit.']
    assert not (tmp_path / rec['path'] / 'summary.zh.md').exists()


def test_retry_same_commit_only_on_unchanged_remote(monkeypatch):
    from types import SimpleNamespace
    from archive import daily
    monkeypatch.setattr(daily.time, 'sleep', lambda _: None)
    for remote, expected, attempts in [('parent', True, 2), ('head', True, 1), ('other', False, 1)]:
        pushes = []
        def git(work, *args, **kwargs):
            if 'push' in args:
                pushes.append(args)
                return SimpleNamespace(returncode=int(len(pushes) == 1))
            if args[0] == 'fetch':
                return SimpleNamespace(returncode=0)
            return SimpleNamespace(stdout={'HEAD':'head','HEAD^':'parent','origin/main':remote}[args[-1]])
        monkeypatch.setattr(daily, 'git', git)
        assert daily.push_commit('work') == expected
        assert len(pushes) == attempts
        assert all(cmd[-1] == 'HEAD:refs/heads/main' for cmd in pushes)


def test_recover_only_current_reviewed_pairs_from_interrupted_blog_pass(tmp_path, monkeypatch):
    source = tmp_path / 'daily-sync/run-1'
    source.mkdir(parents=True)
    records = fixture_archive(source, monkeypatch)
    monkeypatch.setenv('GLM_API_KEY', 'test-key')
    monkeypatch.setattr(enrich.requests, 'post', fake_api([]))
    enrich.complete(workers=2, allow_pending_reports=True)
    target = tmp_path / 'daily-sync/run-2'
    by_id = list(records.values())
    for rec in by_id:
        folder = target / rec['path']
        folder.mkdir(parents=True)
        shutil.copyfile(source / rec['path'] / 'original.md', folder / 'original.md')
    (target / by_id[1]['path'] / 'original.md').write_text('Revised')
    assert enrich.recover_reviewed(by_id, target) == 1
    assert review.reviewed(by_id[0], target)
    assert not (target / by_id[1]['path'] / 'summary.zh.md').exists()
    assert not enrich.recover_reviewed([dict(by_id[0], content_hash='different')], target)
