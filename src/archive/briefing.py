"""Build small, auditable inputs for the two existing Codex daily briefings."""
import argparse
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path

from archive.pipeline import ROOT, read_json, write_json, now


def candidates(records, deliveries, publisher, limit=40):
    sent = {x['article_id']: x.get('content_hash') for x in deliveries.get('items', []) if x.get('article_id')}
    sent_urls = {x.get('url') for x in deliveries.get('items', [])}
    rows = []
    for rec in records.values():
        if rec['publisher'] != publisher or rec['status'] != 'archived':
            continue
        if rec['id'] in sent and sent[rec['id']] == rec.get('content_hash'):
            continue
        if rec['id'] not in sent and (rec['url'] in sent_urls or rec.get('canonical_url') in sent_urls):
            continue
        item = {k: rec.get(k) for k in ('id', 'source', 'title', 'description', 'published_at', 'first_seen_at', 'content_updated_at', 'canonical_url', 'content_hash', 'tags', 'path', 'word_count')}
        item['previously_delivered'] = rec['id'] in sent
        rows.append(item)
    rows.sort(key=lambda x: (bool(x['tags']), x['published_at'] or '', x['id']), reverse=True)
    return rows[:limit]


def main():
    records = read_json(ROOT / 'state/catalog.json', {})
    for publisher in ('openai', 'anthropic'):
        ledger = read_json(ROOT / f'state/deliveries/{publisher}.json', {'items': []})
        aliases = {url: r for r in records.values() for url in [r['url'], r.get('canonical_url', r['url'])] + r.get('aliases', [])}
        for item in ledger['items']:
            rec = aliases.get(item.get('url'))
            if rec and not item.get('article_id'):
                item.update(article_id=rec['id'], content_hash=rec.get('content_hash'),
                            hash_assigned_at=now(), hash_basis='current_archive_at_history_import')
        write_json(ROOT / f'state/deliveries/{publisher}.json', ledger)
        write_json(ROOT / f'indexes/briefing-{publisher}.json', {
            'generated_at': now(), 'publisher': publisher,
            'archive_status': read_json(ROOT / 'reports/latest-run.json', {}),
            'instructions': 'Read original.md before summarizing. Distinguish publication from backfill; verify live availability claims. Mark historical selections. Record article_id and content_hash only after a successful briefing.',
            'candidates': candidates(records, ledger, publisher),
        })


if __name__ == '__main__':
    main()
