from archive import model_reports as m
from archive.pipeline import read_json


def test_cited_older_edition_does_not_replace_current_record(tmp_path):
    records = {}
    base = 'https://arxiv.org/pdf/2602.22755'
    decision = dict(kind='technical_report', title='Test report', published_at=None)
    for version, url, event in [(4, base, 'new'), (3, base+'v3', 'unchanged'), (3, base+'v3', 'unchanged')]:
        rid = str(version)
        text = f'## Page 1\n\nAnthropic\narXiv:2602.22755v{version}'
        data = b'%PDF-' + rid.encode()
        cache = tmp_path / '.cache/model-reports' / rid
        cache.mkdir(parents=True, exist_ok=True)
        (cache / 'body.md').write_text(text)
        (cache / 'original.pdf').write_bytes(data)
        ownership = dict(version=1, file_hash=m.sha(data), publisher='anthropic',
                         authors=['anthropic'], evidence='Anthropic', method='source_affiliation_review')
        entry = dict(id=rid, url=url, first_seen_at=m.now(), publisher='anthropic', ownership=ownership,
                     discovered_via=['https://www.anthropic.com/research'])
        fetched = dict(format='pdf', final_url=url, file_hash=m.sha(data), content_hash=m.sha(text))
        assert m.persist(entry, fetched, decision, records, tmp_path) == event
        assert entry['record_id'] == '4'
    assert len(records) == 1
    record = records['4']
    assert record['file_hash'] == m.sha(b'%PDF-4')
    assert len(record['revisions']) == 2
    assert base+'v3' in record['aliases']
    folder = tmp_path / record['path']
    assert read_json(folder/'metadata.json', {}) == record
    assert (folder/record['revisions'][1]['path']).read_bytes() == b'%PDF-3'
    assert record['revisions'][1]['ownership']['file_hash'] == m.sha(b'%PDF-3')


def test_repository_edition_requires_reviewed_hash(tmp_path, monkeypatch):
    base = 'https://arxiv.org/pdf/2509.17765'
    url = 'https://raw.githubusercontent.com/QwenLM/Qwen3-Omni/main/assets/Qwen3_Omni.pdf'
    records = {'current': dict(id='current', kind='model_report', publisher='qwen',
                               canonical_url=base, path='paper', revisions=[], file_hash='current')}
    (tmp_path/'paper/files').mkdir(parents=True)
    cache = tmp_path/'.cache/model-reports/mirror'
    cache.mkdir(parents=True)
    data = b'%PDF-repository-edition'
    text = 'Qwen Team'
    (cache/'body.md').write_text(text)
    (cache/'original.pdf').write_bytes(data)
    entry = dict(id='mirror', url=url, discovered_via=[url], publisher='qwen')
    fetched = dict(format='pdf', final_url=url, file_hash=m.sha(data), content_hash=m.sha(text))
    monkeypatch.setitem(m.EARLIER_EDITIONS, m.sha(data), base)
    assert m.persist(entry, fetched, {}, records, tmp_path) == 'unchanged'
    assert entry['record_id'] == 'current'
    assert records['current']['file_hash'] == 'current'
    assert records['current']['revisions'][0]['ownership']['evidence'] == url
    assert not m.preserve_older_arxiv(entry, dict(fetched, file_hash=m.sha(b'changed')), {}, records, tmp_path)
