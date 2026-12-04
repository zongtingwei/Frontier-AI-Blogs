"""Validate persisted archive before publishing; failures may not erase good content."""
import hashlib
from archive.pipeline import ROOT, read_json
from archive.publishers import PUBLISHERS


def main():
    from archive.classification import METHOD, ready
    records = read_json(ROOT / 'state/catalog.json', {})
    classifications = read_json(ROOT / 'state/classifications.json', {})
    seen = set()
    for rid, rec in records.items():
        assert rid == rec['id']
        assert rec['publisher'] in PUBLISHERS
        if rec['status'] != 'archived':
            continue
        target = rec['canonical_url']
        assert target not in seen, f'duplicate canonical: {target}'
        seen.add(target)
        folder = ROOT / rec['path']
        assert (folder / 'original.md').exists(), rec['id']
        stored = read_json(folder / 'metadata.json', {})
        assert stored == rec, f'metadata drift: {rid}'
        text = (folder / 'original.md').read_text()
        body = text.split('\n\n', 2)[2].removesuffix('\n')
        assert hashlib.sha256(body.encode()).hexdigest() == rec['content_hash'], f'hash mismatch: {rid}'
        if rec.get('kind') == 'model_report':
            from archive.report_ownership import VERSION, cached, official_publisher
            from archive.classification import quote_present
            proof = rec.get('ownership', {})
            assert proof.get('version') == VERSION, f'missing ownership review: {rid}'
            assert proof.get('file_hash') == rec['file_hash'], f'stale ownership review: {rid}'
            assert proof.get('publisher') == rec['publisher'], f'ownership drift: {rid}'
            assert cached(rec, ROOT), f'invalid ownership evidence: {rid}'
            if proof.get('method') == 'official_publication_url':
                assert official_publisher(proof['evidence']) == rec['publisher'], f'untrusted publisher URL: {rid}'
            else:
                assert quote_present(proof['evidence'], body), f'ownership quote missing: {rid}'
            for version in rec['revisions']:
                file = folder / version['path']
                assert file.is_file(), f'missing report file: {rid}'
                assert hashlib.sha256(file.read_bytes()).hexdigest() == version['file_hash'], f'PDF hash mismatch: {rid}'
            assert rec['file_hash'] in {v['file_hash'] for v in rec['revisions']}
        if rec.get('classification_method') == METHOD:
            assert ready(rec, classifications.get(rid, {}), ROOT), f'classification drift: {rid}'
    inventory = read_json(ROOT / 'state/report-inventory.json', {})
    for entry in inventory.values():
        if entry.get('status') == 'archived':
            rec = records.get(entry.get('record_id'))
            assert rec and entry['publisher'] == rec['publisher'], f'candidate ownership drift: {entry["id"]}'
    print(f'Validated {len(records)} catalog records and {len(seen)} archived originals.')


if __name__ == '__main__':
    main()
