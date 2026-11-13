from archive.briefing import candidates


def test_sent_version_excluded_but_revision_returns():
    record = dict(id='a', publisher='openai', source='openai', status='archived', url='https://openai.com/index/a', canonical_url='https://openai.com/index/a', content_hash='v1', tags=['llm'], published_at='2026-11-13')
    ledger = {'items': [{'article_id': 'a', 'content_hash': 'v1'}]}
    assert candidates({'a': record}, ledger, 'openai') == []
    record['content_hash'] = 'v2'
    assert candidates({'a': record}, ledger, 'openai')[0]['previously_delivered']
    assert candidates({'a': record}, ledger, 'anthropic') == []


def test_recent_articles_precede_old_priority_and_revisions_rank_by_update():
    from datetime import datetime, timezone
    base = dict(publisher='openai', source='openai', status='archived', content_hash='v2', tags=[], published_at='2026-11-13')
    records = {rid:dict(base, id=rid, url=f'https://example.com/{rid}', canonical_url=f'https://example.com/{rid}') for rid in ('new','old','revised')}
    records['old'].update(tags=['llm'], published_at='2020-01-01')
    records['revised'].update(tags=['llm'], published_at='2020-01-01', content_updated_at='2026-11-13T01:00:00+00:00')
    ledger = {'items':[{'article_id':'revised','content_hash':'v1'}]}
    assert [x['id'] for x in candidates(records, ledger, 'openai', at=datetime(2026,11,13,2,tzinfo=timezone.utc))] == ['revised','new','old']
    # Returning to an older, already-delivered hash must not resend that version.
    ledger['items'].append({'article_id':'revised','content_hash':'v2'})
    records['revised']['content_hash'] = 'v1'
    assert 'revised' not in [x['id'] for x in candidates(records, ledger, 'openai')]
