import hashlib
import io
import json

import pytest
from pypdf import PdfWriter

from archive import model_reports as m
from archive.pipeline import write_json


def test_hub_discovery_includes_items_hidden_by_view_more():
    items = [[0, {'title':[0,f'Model {i} System Card'], 'href':[0,f'/model-{i}'],
                  'published':[0,True], 'date':[0,'2026-11-12']}] for i in range(32)]
    props = json.dumps({'items':[1,items]}).replace('"','&quot;')
    html = f'<a href="/model-0">Visible item</a><astro-island props="{props}"></astro-island>'
    rows = m.hub_items('openai',html)
    assert len(rows) == 32
    assert rows[-1]['url'] == 'https://deploymentsafety.openai.com/model-31'


def test_anthropic_hub_preserves_month_precision_and_redirect_url():
    html = '<div class="test_row"><div>Claude Example</div><div>November 2026</div><div><a href="https://anthropic.com/example-system-card">Read system card</a></div></div>'
    row = m.hub_items('anthropic',html)[0]
    assert row['published_at'] is None
    assert row['publication_label'] == 'November 2026'
    assert row['url'] == 'https://www.anthropic.com/example-system-card'
    with pytest.raises(ValueError,match='Empty'):
        m.hub_items('openai','<html>Site changed</html>')


def test_google_model_card_hub_collects_pdf_and_html_cards():
    html = '''<table>
      <tr><th>Gemini Example</th><th>Updated 12 November 2026</th><th><a href="https://storage.googleapis.com/deepmind-media/Model-Cards/example.pdf">View model card</a></th></tr>
      <tr><td>Gemma Example</td><td>Updated 1 October 2026</td><td><a href="https://ai.google.dev/gemma/docs/core/model_card_example">View model card</a></td></tr>
    </table>'''
    rows = m.hub_items('google', html)
    assert len(rows) == 2
    assert rows[0]['report_kind'] == 'model_card'
    assert rows[0]['publication_label'] == 'Updated 12 November 2026'
    assert rows[1]['url'] == 'https://ai.google.dev/gemma/docs/core/model_card_example'


def test_github_pdf_cdn_fallback_preserves_public_evidence(monkeypatch, tmp_path):
    url = 'https://github.com/QwenLM/example/blob/main/docs/card.pdf'
    calls = []
    def download(target, headers=None):
        calls.append((target, headers))
        response = m.requests.Response()
        if headers is None:
            response.status_code = 503
            response.raise_for_status()
        response._content = b'%PDF-1.7'
        return response
    monkeypatch.setattr(m, 'request', download)
    monkeypatch.setattr(m, 'extract_pdf', lambda buf: ('text', {'pages': 1}))
    result = m.fetch({'id': 'example', 'url': url}, tmp_path)
    assert calls == [(url.replace('/blob/', '/raw/'), None),
                     ('https://api.github.com/repos/QwenLM/example/contents/docs/card.pdf?ref=main',
                      {'Accept': 'application/vnd.github.raw+json'})]
    assert result['final_url'] == 'https://raw.githubusercontent.com/QwenLM/example/main/docs/card.pdf'
    assert result['file_hash'] == m.sha(b'%PDF-1.7')


def test_github_pdf_fallback_fails_closed(monkeypatch):
    def download(target, headers=None):
        if headers is None:
            raise m.requests.Timeout()
        response = m.requests.Response()
        response._content = b'{"type": "file"}'
        return response
    monkeypatch.setattr(m, 'request', download)
    with pytest.raises(ValueError, match='did not return a PDF'):
        m.request_report('https://raw.githubusercontent.com/Tencent-Hunyuan/repo/main/report.pdf')
    with pytest.raises(m.requests.Timeout):
        m.request_report('https://github.com/other/repo/blob/main/report.pdf')


def test_pdf_validator_rejects_html_and_image_only_documents():
    with pytest.raises(ValueError,match='not a PDF'):
        m.extract_pdf(b'<html>Access denied</html>')
    writer=PdfWriter();writer.add_blank_page(width=300,height=400)
    output=io.BytesIO();writer.write(output)
    with pytest.raises(ValueError,match='incomplete'):
        m.extract_pdf(output.getvalue())


def test_report_download_aliases():
    assert m.pdf_source_url('https://github.com/QwenLM/Qwen3-Omni/tree/main/assets/Qwen3_Omni.pdf') == (
        'https://github.com/QwenLM/Qwen3-Omni/raw/main/assets/Qwen3_Omni.pdf')
    assert m.pdf_source_url('https://hy.tencent.ai/Hy4_system_card.pdf') == (
        'https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf')
    for url in ('https://hy.tencent.ai/other.pdf', 'https://github.com/QwenLM/Qwen3-Omni/tree/main/assets'):
        assert m.pdf_source_url(url) == url


def test_only_unfetched_viewer_alias_merges_into_existing_pdf():
    alias = 'https://hy.tencent.ai/Hy4_system_card.pdf'
    pdf = m.pdf_source_url(alias)
    card = dict(status='archived', url=pdf, discovered_via=['readme'], fetched={'file_hash': 'verified'})
    viewer = dict(status='pending', url=alias, discovered_via=['blog'], contexts=[{'label': 'Hy4'}])
    inventory = {m.article_id(alias): viewer, m.article_id(pdf): card}
    m.merge_pending_aliases(inventory)
    assert list(inventory.values()) == [card]
    assert card['contexts'] == viewer['contexts']
    assert card['discovered_via'] == ['readme', 'blog']
    assert card['source_aliases'] == [alias]
    assert card['fetched']['file_hash'] == 'verified'
    inventory[m.article_id(alias)] = dict(viewer, fetched={'file_hash': 'different'})
    m.merge_pending_aliases(inventory)
    assert len(inventory) == 2


def test_github_report_uses_raw_bytes_without_changing_source(monkeypatch, tmp_path):
    from types import SimpleNamespace
    entry = dict(id='report', url='https://github.com/QwenLM/Model/blob/main/assets/report.pdf')
    raw = 'https://github.com/QwenLM/Model/raw/main/assets/report.pdf'
    content = b'%PDF-test fixture'
    def request(url):
        assert url == raw
        return SimpleNamespace(content=content, url='https://raw.githubusercontent.com/QwenLM/Model/main/assets/report.pdf')
    monkeypatch.setattr(m, 'request', request)
    monkeypatch.setattr(m, 'extract_pdf', lambda data: ('Verified PDF body', {'pages': 1}))
    result = m.fetch(entry, tmp_path)
    assert result['format'] == 'pdf'
    assert result['file_hash'] == m.sha(content)
    assert '/blob/' in entry['url']


def seed_cache(root,entry,data,body):
    folder=root/'.cache/model-reports'/entry['id'];folder.mkdir(parents=True,exist_ok=True)
    (folder/'original.pdf').write_bytes(data)
    (folder/'body.md').write_text(body)
    return dict(title='Example System Card',published_at='2026-11-12',format='pdf',
                final_url='https://cdn.openai.com/example.pdf',file_hash=m.sha(data),content_hash=m.sha(body),pages=1)


def test_mirrors_deduplicate_and_revised_url_preserves_original_pdf(tmp_path):
    records={}
    e=dict(id='first',url='https://openai.com/example',publisher='openai',first_seen_at='2026-11-12',
           discovered_via=['https://deploymentsafety.openai.com/'],trusted_report=True)
    d=dict(include=True,kind='system_card',title='Example System Card',published_at='2026-11-12')
    f=seed_cache(tmp_path,e,b'%PDF-original','Initial complete report')
    assert m.persist(e,f,d,records,tmp_path)=='new'
    mirror=dict(e,id='mirror',url='https://cdn.openai.com/mirror.pdf')
    f2=seed_cache(tmp_path,mirror,b'%PDF-original','Different extractor whitespace')
    assert m.persist(mirror,f2,d,records,tmp_path)=='unchanged'
    assert len(records)==1
    assert records['first']['content_hash']==m.sha('Initial complete report')
    original=tmp_path/records['first']['path']/records['first']['file_path']
    f3=seed_cache(tmp_path,e,b'%PDF-revised','Revised complete report')
    assert m.persist(e,f3,d,records,tmp_path)=='updated'
    assert original.read_bytes()==b'%PDF-original'
    assert len(records['first']['revisions'])==2
    assert records['first']['classification_method']=='pending_semantic_review'


def test_mirror_title_preserves_review_until_authoritative_title_changes(tmp_path):
    entry = dict(id='first', url='https://cdn.openai.com/report.pdf', publisher='openai',
                 first_seen_at='2026-11-12', discovered_via=[])
    decision = dict(title='Who’s Aligned?', kind='technical_report')
    records = {}
    source = seed_cache(tmp_path, entry, b'same PDF', 'Same full text')
    m.persist(entry, source, decision, records, tmp_path)
    records['first'].update(tags=['llm'], classification_input_hash='reviewed',
                            tag_evidence={'llm': 'source quotation'})
    mirror = dict(entry, id='alias', url='https://openai.com/copy.pdf')
    copy = seed_cache(tmp_path, mirror, b'same PDF', 'Same full text')
    m.persist(mirror, copy, dict(decision, title="Who's Aligned?"), records, tmp_path)
    assert records['first']['title'] == 'Who’s Aligned?'
    assert records['first']['classification_input_hash'] == 'reviewed'
    m.persist(dict(mirror, trusted_report=True), copy, dict(decision, title='Official title'),
              records, tmp_path)
    assert records['first']['title'] == 'Official title'
    assert records['first']['classification_method'] == 'pending_semantic_review'
    assert records['first']['tags'] == [] and records['first']['tag_evidence'] == {}
    assert 'classification_input_hash' not in records['first']


def test_report_file_hash_is_verified_before_publication(tmp_path,monkeypatch):
    from archive import validate
    e=dict(id='a',url='https://cdn.openai.com/a.pdf',publisher='openai',first_seen_at='2026-11-12',discovered_via=[])
    f=seed_cache(tmp_path,e,b'%PDF-original','Complete report body')
    records={};m.persist(e,f,dict(title='Report',kind='technical_report',published_at=None),records,tmp_path)
    write_json(tmp_path/'state/catalog.json',records)
    monkeypatch.setattr(validate,'ROOT',tmp_path)
    validate.main()
    (tmp_path/records['a']['path']/records['a']['file_path']).write_bytes(b'corrupted')
    with pytest.raises(AssertionError,match='PDF hash'):
        validate.main()


def test_reports_have_separate_bilingual_entries_and_file_links(tmp_path):
    e=dict(id='a',url='https://cdn.openai.com/a.pdf',publisher='openai',first_seen_at='2026-11-12',discovered_via=[])
    f=seed_cache(tmp_path,e,b'%PDF-original','Complete report body')
    records={};m.persist(e,f,dict(title='Report',kind='technical_report',published_at=None),records,tmp_path)
    m.render(records,tmp_path)
    for lang in ('zh','en'):
        text=(tmp_path/f'indexes/{lang}/openai/reports.md').read_text()
        assert records['a']['file_path'] in text
        assert 'original.md' in text
        assert '../' in text


@pytest.mark.parametrize('status', [400, 401, 429])
def test_cli_fallback_receives_public_payload_not_api_credentials(monkeypatch,tmp_path,status):
    from archive import cli_json
    class Restricted:
        status_code=status
    monkeypatch.setattr(cli_json.requests,'post',lambda *a,**k:Restricted())
    received=[]
    def complete(prompt,payload,root):
        received.append((prompt,payload,root))
        return {'faithful':True,'issues':[]}
    monkeypatch.setattr(cli_json,'complete',complete)
    response=cli_json.post('https://api.example.test',headers={'Authorization':'Bearer secret-token'},
        json={'messages':[{'role':'system','content':'Review source.'},{'role':'user','content':'{"original":"Public report"}'}]},
        timeout=10,allow_cli=True,root=tmp_path)
    assert response.status_code==200
    assert received==[('Review source.',{'original':'Public report'},tmp_path)]
    assert 'secret-token' not in str(received)


def test_cached_pdf_text_normalizes_platform_newlines_before_hashing(tmp_path):
    entry=dict(id='newlines',url='https://cdn.openai.com/report.pdf',publisher='openai',
               first_seen_at='2026-11-13',discovered_via=[])
    fetched=seed_cache(tmp_path,entry,b'%PDF-original','Page one\r\nPage two\rPage three')
    records={}
    m.persist(entry,fetched,dict(title='Report',kind='technical_report',published_at=None),records,tmp_path)
    rec=records['newlines']
    body=(tmp_path/rec['path']/'original.md').read_text().split('\n\n',2)[2].removesuffix('\n')
    assert rec['content_hash']==m.sha(body)
    assert rec['revisions'][0]['content_hash']==m.sha(body)


def test_cross_company_citation_cannot_change_report_publisher(tmp_path):
    entry=dict(id='openai',url='https://deploymentsafety.openai.com/example',publisher='openai',
               first_seen_at='2026-11-13',discovered_via=[],trusted_report=True)
    fetched=seed_cache(tmp_path,entry,b'%PDF-original','Report text')
    decision=dict(title='OpenAI report',kind='system_card',published_at=None)
    records={};m.persist(entry,fetched,decision,records,tmp_path)
    mirror=dict(entry,id='anthropic-citation',publisher='anthropic',trusted_report=False)
    mirror_fetched=seed_cache(tmp_path,mirror,b'%PDF-original','Report text')
    m.persist(mirror,mirror_fetched,decision,records,tmp_path)
    assert len(records)==1
    assert records['openai']['publisher']=='openai'
    assert m.report_publisher(dict(publisher='anthropic'),dict(final_url='https://cdn.openai.com/paper.pdf'))=='openai'


def test_restricted_input_is_never_routed_to_another_model(monkeypatch):
    from archive import cli_json
    class Restricted:
        status_code=400
        text='1301: unsafe or sensitive content'
    monkeypatch.setattr(cli_json.requests,'post',lambda *a,**k:Restricted())
    def forbidden(*a,**k):
        raise AssertionError('Restricted input must not reach fallback')
    monkeypatch.setattr(cli_json,'complete',forbidden)
    with pytest.raises(cli_json.ContentRestricted):
        cli_json.post('https://api.example.test',headers={},json={},timeout=1,allow_cli=True)


def test_overview_extraction_excludes_later_method_sections():
    from archive.cli_json import report_overview
    overview='We describe a model evaluation study and its broad findings. The benchmark measures task performance across several settings, with limitations in coverage and uncertainty about real-world transfer. These are research results rather than deployment guarantees.'
    source='# Report\n\nContents\nOverview\nWhat is the system?\n\n## Page 2\nOverview\n'+overview+'\n1 Introduction\nDetailed method section.'
    result=report_overview(source)
    assert overview in result
    assert 'Detailed method section' not in result


def test_month_only_recent_reports_receive_daily_revision_checks():
    from datetime import datetime, timezone
    at=datetime(2026,11,14,tzinfo=timezone.utc)
    assert m.recently_published({'publication_label':'November 2026'}, {}, at)
    assert m.recently_published({'publication_label':'October 2026'}, {}, at)
    assert not m.recently_published({'publication_label':'September 2026'}, {}, at)
    assert m.recently_published({'record_id':'r'}, {'r':{'published_at':'2026-11-01'}}, at)
    assert not m.recently_published({}, {}, at)


def test_shared_host_does_not_imply_google_ownership():
    from archive.report_ownership import official_publisher
    assert official_publisher('https://storage.googleapis.com/other-company/report.pdf') is None
    assert official_publisher('https://storage.googleapis.com') is None
    assert official_publisher('https://storage.googleapis.com/deepmind-media/report.pdf') == 'google'
    assert official_publisher('https://raw.githubusercontent.com/Tencent-Hunyuan/CL-bench/main/paper.pdf') == 'tencent'


def test_arxiv_report_uses_reviewed_authors_instead_of_citing_blog(tmp_path):
    from archive.report_ownership import resolve
    source = dict(id='o1', url='https://arxiv.org/pdf/2412.16720', file_hash='pdfhash',
                  publisher='tencent')
    with pytest.raises(ValueError, match='authorship requires review'):
        resolve(source, {}, tmp_path)
    source['ownership'] = dict(version=1, file_hash='pdfhash', publisher='openai',
                               authors=['openai'], evidence='OpenAI')
    proof = resolve(source, {}, tmp_path)
    assert proof['publisher'] == 'openai'
    assert m.report_publisher(dict(source, ownership=proof), dict(file_hash='pdfhash')) == 'openai'
    source['file_hash'] = 'revised-pdf'
    with pytest.raises(ValueError, match='authorship requires review'):
        resolve(source, {}, tmp_path)


def test_cross_company_citation_cannot_override_current_proof(tmp_path):
    from archive.report_ownership import resolve
    rec = dict(id='o1', url='https://arxiv.org/pdf/2412.16720', file_hash='current',
               publisher='tencent', ownership=dict(version=1, file_hash='old',
               publisher='tencent', authors=['tencent'], evidence='Tencent'))
    with pytest.raises(ValueError, match='authorship requires review'):
        resolve(rec, {}, tmp_path)
    with pytest.raises(ValueError, match='current ownership evidence'):
        m.report_publisher(dict(rec, trusted_report=True),
                          dict(file_hash='current', final_url=rec['url']))


def test_export_rejects_wrong_report_owner(tmp_path):
    from archive.site_export import export
    rec = dict(id='o1', status='archived', kind='model_report', publisher='tencent',
               file_hash='pdf', ownership=dict(version=1, file_hash='pdf',
               publisher='openai', authors=['openai'], evidence='OpenAI'))
    write_json(tmp_path/'state/catalog.json', {'o1': rec})
    with pytest.raises(ValueError, match='ownership review required'):
        export(tmp_path)


@pytest.mark.parametrize('shared_url', [
    'https://arxiv.org/abs/2612.00001',
    'https://storage.googleapis.com/unrelated-bucket/paper.pdf',
])
def test_discovery_keeps_shared_host_candidate_without_claiming_authorship(monkeypatch, tmp_path, shared_url):
    monkeypatch.setattr(m, 'HUBS', {})
    article = tmp_path / 'article'
    article.mkdir()
    (article / 'original.md').write_text('[Read paper](' + shared_url + ')')
    records = {'blog': dict(id='blog', publisher='tencent', status='archived',
        path='article', title='Research announcement', url='https://hunyuan.tencent.com/blog/example')}
    inventory = {}
    m.discover(records, inventory, tmp_path)
    entry = next(iter(inventory.values()))
    assert entry['status'] == 'pending'
    assert entry['discovered_by'] == ['tencent']
    assert records['blog']['url'] in entry['discovered_via']
    with pytest.raises(ValueError, match='current ownership evidence'):
        m.report_publisher(entry, dict(final_url=m.normalize(shared_url), file_hash='new'))
    entry['publisher'] = 'openai'
    entry['ownership'] = dict(version=1, file_hash='verified', publisher='openai',
        authors=['openai'], evidence='OpenAI')
    m.discover(records, inventory, tmp_path)
    assert entry['publisher'] == 'openai'
    assert m.report_publisher(entry, dict(final_url=m.normalize(shared_url), file_hash='verified')) == 'openai'


def test_image_appendix_ocr_is_complete_and_records_page_provenance(monkeypatch):
    writer = PdfWriter()
    for _ in range(4): writer.add_blank_page(width=300, height=400)
    data = io.BytesIO(); writer.write(data)
    seen = []
    def ocr(raw, pages):
        assert raw == data.getvalue()
        seen.extend(pages)
        return {p: ('Extracted source text ' * 40) for p in pages}
    monkeypatch.setattr(m, 'ocr_pdf_pages', ocr)
    body, info = m.extract_pdf(data.getvalue())
    assert seen == [1, 2, 3, 4]
    assert info['ocr_pages'] == seen and info['low_text_pages'] == []
    assert all(f'## Page {p}' in body for p in seen)
    monkeypatch.setattr(m, 'ocr_pdf_pages', lambda raw, pages: {1: 'Too little'})
    with pytest.raises(ValueError, match='incomplete'):
        m.extract_pdf(data.getvalue())


def test_revised_official_pdf_keeps_original_date_and_edition_proofs(tmp_path, monkeypatch):
    old_url, new_url = next(iter(m.REPORT_REPLACEMENTS.items()))
    old_id = m.article_id(old_url)
    entry = dict(id=old_id, url=old_url, publisher='google', first_seen_at=m.now(),
                 discovered_via=['https://deepmind.google/blog/introducing-alphaproof-code'])
    records = {}
    inventory = {old_id: entry}
    assert m.inventory_url(new_url, inventory) == old_url
    assert m.inventory_url(old_url, {}) == new_url
    decision = dict(include=True, kind='technical_report', title='Earlier report',
                    published_at='2026-11-10', reviewed=True, scope_version=m.SCOPE_VERSION)
    earlier = seed_cache(tmp_path, entry, b'%PDF-old', 'earlier')
    earlier.update(final_url=old_url, published_at='2026-11-10')
    monkeypatch.setattr(m, 'REPORT_REPLACEMENTS', {})
    assert m.persist(entry, earlier, decision, records, tmp_path) == 'new'
    entry.update(fetched=earlier, scope=decision, last_checked_at=m.now())
    write_json(tmp_path/'state/catalog.json', records)
    write_json(tmp_path/'state/report-inventory.json', inventory)
    monkeypatch.setattr(m, 'REPORT_REPLACEMENTS', {old_url: new_url})
    calls = []
    def fetch(candidate, root, force):
        calls.append((candidate['fetch_url'], force))
        current = seed_cache(root, candidate, b'%PDF-new', 'revised')
        current.update(final_url=new_url, published_at='2026-12-16')
        return current
    monkeypatch.setattr(m, 'fetch', fetch)
    monkeypatch.setattr(m, 'render', lambda *args: None)
    revised = dict(decision, title='Revised report', published_at='2026-12-16')
    write_json(tmp_path/'.cache/model-reports'/old_id/(m.sha(b'%PDF-new')+'.scope.json'), revised)
    for attempt in range(2):
        result = m.sync(root=tmp_path, discover_sources=False, inventory_only=True)
        assert result['pending'] == 0 and result['reports'] == 1
        assert result['updated'] == ([old_id] if not attempt else [])
    assert calls == [(new_url, True)]
    rec = m.read_json(tmp_path/'state/catalog.json', {})[old_id]
    assert rec['canonical_url'] == rec['url'] == new_url
    assert rec['published_at'] == '2026-11-10'
    assert rec['title'] == 'Revised report'
    assert set(rec['aliases']) == {old_url, new_url}
    assert [v['published_at'] for v in rec['revisions']] == ['2026-11-10', '2026-12-16']
    for edition in rec['revisions']:
        assert edition['ownership']['evidence'] == edition['source_url']
        assert edition['file_hash'] == edition['ownership']['file_hash']
        assert m.sha((tmp_path/rec['path']/edition['path']).read_bytes()) == edition['file_hash']


def test_inventory_only_scan_before_replacement_does_not_fork_a_report():
    old_url, new_url = next(iter(m.REPORT_REPLACEMENTS.items()))
    old_id, new_id = m.article_id(old_url), m.article_id(new_url)
    original = dict(record_id=old_id, status='archived', last_checked_at=m.now(),
                    fetched={'file_hash': 'original'}, discovered_via=['blog'])
    candidate = dict(status='scope_pending', fetched={'file_hash': 'new'},
                     discovered_via=['announcement'], contexts=[{'label': 'read paper'}])
    inventory = {old_id: original, new_id: candidate}
    m.merge_pending_aliases(inventory)
    assert list(inventory) == [old_id]
    assert original['source_aliases'] == [new_url]
    assert original['discovered_via'] == ['blog', 'announcement']
    assert original['contexts'] == candidate['contexts']
    assert original['fetched']['file_hash'] == 'original'
    assert 'last_checked_at' not in original
    inventory[new_id] = dict(candidate, record_id=new_id, status='archived')
    m.merge_pending_aliases(inventory)
    assert len(inventory) == 2


def test_same_day_pdf_retry_requires_identical_source_and_review(tmp_path):
    runtime = tmp_path/'daily-sync'
    root = runtime/'run-2'
    other = runtime/'run-1'
    entry = dict(id='a', record_id='a', url='https://openai.com/a.pdf', status='archived', last_checked_at='2020-01-01T00:00:00+00:00')
    meta = seed_cache(root, entry, b'%PDF-a', 'body')
    entry.update(fetched=meta, ownership={'file_hash': meta['file_hash']}, scope={'reviewed': True})
    write_json(root/'.cache/model-reports/a/fetch.json', meta)
    checked = m.now()
    prior = dict(entry, last_checked_at=checked)
    path = other/'state/report-inventory.json'
    for change in [dict(last_error='timeout'),dict(last_checked_at='2020-01-02T00:00:00+00:00'),
                   dict(url='https://openai.com/b.pdf'), dict(ownership={}), dict(scope={})]:
        write_json(path, {'a': dict(prior, **change)})
        assert m.restore_pdf_checks(root, {'a':entry}, {'a':meta}) == 0
    write_json(path, {'a':prior})
    assert not m.restore_pdf_checks(root, {'a':dict(entry, last_error='retry')}, {'a':meta})
    assert not m.restore_pdf_checks(root, {'a':entry}, {'a':dict(meta, file_hash='changed')})
    assert m.restore_pdf_checks(root, {'a':entry}, {'a':meta}) == 1
    assert entry['last_checked_at'] == checked
    (root/'.cache/model-reports/a/original.pdf').write_bytes(b'bad')
    entry.pop('last_checked_at')
    assert not m.restore_pdf_checks(root, {'a':entry}, {'a':meta})


def test_september_claude_report_move_keeps_prior_id_and_separate_citation():
    original = 'https://assets.claude.com/e50be2e51e7695dc4b1366a37a245a597377d3b5.pdf'
    replacement = 'https://assets.claude.com/3e20b22f7b265665c2acf86ed3738f6c8ef83337.pdf'
    citation = 'https://assets.claude.com/b2a76c6f6992465c09a6f2fce282f6c0cea8c200.pdf'
    inventory = {m.article_id(original): {'url': original}}
    assert m.inventory_url(replacement, inventory) == original
    assert m.inventory_url(original, {}) == replacement
    assert m.inventory_url(citation, inventory) == citation
