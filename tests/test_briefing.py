from archive.briefing import candidates


def test_sent_version_excluded_but_revision_returns():
    record = dict(id='a', publisher='openai', source='openai', status='archived', url='https://openai.com/index/a', canonical_url='https://openai.com/index/a', content_hash='v1', tags=['llm'], published_at='2026-11-13')
    ledger = {'items': [{'article_id': 'a', 'content_hash': 'v1'}]}
    assert candidates({'a': record}, ledger, 'openai') == []
    record['content_hash'] = 'v2'
    assert candidates({'a': record}, ledger, 'openai')[0]['previously_delivered']
    assert candidates({'a': record}, ledger, 'anthropic') == []
