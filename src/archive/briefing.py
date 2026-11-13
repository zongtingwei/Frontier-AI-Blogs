"""Build small, auditable inputs for the two existing Codex daily briefings."""
import argparse
from datetime import datetime, timezone, timedelta
import json
from pathlib import Path

from archive.pipeline import ROOT, read_json, write_json, now


def candidates(records, deliveries, publisher, limit=40, at=None):
    sent = {x['article_id'] for x in deliveries.get('items', []) if x.get('article_id')}
    versions = {(x.get('article_id'), x.get('content_hash')) for x in deliveries.get('items', [])}
    sent_urls = {x.get('url') for x in deliveries.get('items', [])}
    rows = []
    for rec in records.values():
        if rec['publisher'] != publisher or rec['status'] != 'archived':
            continue
        if (rec['id'], rec.get('content_hash')) in versions:
            continue
        if rec['id'] not in sent and (rec['url'] in sent_urls or rec.get('canonical_url') in sent_urls):
            continue
        item = {k: rec.get(k) for k in ('id', 'source', 'title', 'description', 'published_at', 'first_seen_at', 'content_updated_at', 'canonical_url', 'content_hash', 'tags', 'path', 'word_count')}
        item.update(kind=rec.get('kind', 'blog'), report_kind=rec.get('report_kind'),
                    file_path=rec.get('file_path'), publication_label=rec.get('publication_label'),
                    related_blogs=rec.get('discovered_via', []))
        item['previously_delivered'] = rec['id'] in sent
        item['summary_zh_path'] = rec.get('path', '') + '/README.md'
        item['summary_en_path'] = rec.get('path', '') + '/README.en.md'
        rows.append(item)
    at = at or datetime.now(timezone.utc)
    def rank(item):
        date = item.get('published_at') or ''
        if item['previously_delivered']:
            date = max(date, item.get('content_updated_at') or '')
        try:
            timestamp = datetime.fromisoformat(date.replace('Z', '+00:00'))
            if timestamp.tzinfo is None:
                timestamp = timestamp.replace(tzinfo=timezone.utc)
            age = (at - timestamp).total_seconds() / 86400
            bucket = next((i for i, days in enumerate((1, 7, 30)) if age <= days), 3)
        except ValueError:
            bucket = 4
        return (-bucket, bool(item['tags']), date, item['id'])
    rows.sort(key=rank, reverse=True)
    return rows[:limit]


def main():
    from archive.english_review import reviewed
    from archive.classification import ready
    records = read_json(ROOT / 'state/catalog.json', {})
    classifications = read_json(ROOT / 'state/classifications.json', {})
    eligible = {rid: r for rid, r in records.items() if r['status'] == 'archived' and reviewed(r, ROOT)
                and ready(r, classifications.get(rid, {}), ROOT)}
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
            'instructions': 'Read original.md before summarizing. Include new or revised technical reports and system/model cards as well as blogs. For reports link both bilingual summaries and the archived PDF; group a report with its release blog rather than repeat the same announcement. Distinguish publication from backfill and file revisions; unknown dates must not be invented. Mark historical selections. Record article_id and content_hash only after a successful briefing.',
            'candidates': candidates(eligible, ledger, publisher),
            'report_candidates': candidates({rid:r for rid,r in eligible.items() if r.get('kind') == 'model_report'}, ledger, publisher, limit=40),
        })


if __name__ == '__main__':
    main()
