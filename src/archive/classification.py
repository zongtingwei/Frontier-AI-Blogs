"""Versioned semantic classification of full originals, with a second review pass."""
import argparse
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import html
import json
from pathlib import Path
import re
import threading
import unicodedata

import requests
from archive.cli_json import post as model_post, ContentRestricted, report_overview

from archive.pipeline import ROOT, read_json, write_json, now
from archive.english_summaries import credentials, ENDPOINTS

TAGS = ('llm', 'productivity', 'life-sciences')
MODELS = {'glm': 'glm-5.3-flash', 'kimi': 'k3.1-pro-highspeed'}
METHOD = 'semantic_topics_v2'
SCOPE_LOCK = threading.Lock()


def digest(value):
    return hashlib.sha256(value.encode()).hexdigest()


def taxonomy(root=ROOT, report=False):
    text = (root / 'config/classification-prompt.txt').read_text()
    if report:
        text += '\n' + (root / 'config/report-topic-policy.txt').read_text()
    return text


def signature(rec, root=ROOT):
    return digest(json.dumps([METHOD, taxonomy(root, report=rec.get('kind') == 'model_report'), rec['id'], rec.get('title'), rec.get('description'), rec['content_hash']], ensure_ascii=False))


def original(rec, root=ROOT):
    text = (root / rec['path'] / 'original.md').read_text()
    body = text.split('\n\n', 2)[2].removesuffix('\n')
    if digest(body) != rec['content_hash']:
        raise ValueError('Original hash mismatch')
    return text


def normalized(text):
    text = html.unescape(unicodedata.normalize('NFKC', text))
    text = re.sub(r'!?\[([^\]]+)\]\([^)]*\)', r'\1', text)
    text = text.replace('(opens in a new window)', '')
    text = re.sub(r'<[^>]+>', '', text)
    text = text.translate(str.maketrans({'’':"'", '‘':"'", '“':'"', '”':'"'}))
    text = re.sub(r'[`*_]', '', text)
    return re.sub(r'\s+', ' ', text).strip()


def quote_present(quote, text):
    # PDF mathematics can contain unmatched < and >; HTML cleanup must not
    # erase an otherwise exact quotation spanning that portion of the report.
    plain = lambda value: re.sub(r'\s+', ' ', value).strip()
    return plain(quote) in plain(text) or normalized(quote) in normalized(text)


def valid(item, rec, text):
    if not isinstance(item, dict) or set(item) != {'article_id', 'tags', 'evidence', 'reason'}:
        return False
    tags = item['tags']
    if item['article_id'] != rec['id'] or not isinstance(tags, list) or any(t not in TAGS for t in tags) or len(tags) != len(set(tags)):
        return False
    if not isinstance(item['reason'], str) or len(item['reason']) < 12 or not isinstance(item['evidence'], dict) or set(item['evidence']) != set(tags):
        return False
    for quote in item['evidence'].values():
        if not isinstance(quote, str) or not 12 <= len(quote) <= 300 or len(quote.split()) > 40 or not quote_present(quote, text):
            return False
    return True


def current(rec, entry, root=ROOT):
    return (entry.get('input_hash') == signature(rec, root) and entry.get('reviewed') is True
            and valid(entry.get('result'), rec, original(rec, root)))


def ready(rec, entry, root=ROOT):
    return (rec.get('classification_method') == METHOD and rec.get('classification_input_hash') == entry.get('input_hash')
            and rec.get('tags') == entry.get('result', {}).get('tags') and current(rec, entry, root))


def classification_overview(rec, text, root):
    try:
        return report_overview(text)
    except ContentRestricted:
        from archive.english_summaries import chinese_content
        header, summary = chinese_content(rec, root)
        if header.get('source_content_hash') != rec['content_hash'] or header.get('source_review', {}).get('verdict') != 'pass':
            raise ContentRestricted('No reviewed high-level overview available')
        return (f"# {rec['title']}\n\nReviewed high-level summary:\n{summary}\n\n"
                f"Use only this original excerpt for evidence: {header['source_anchor']}")


def request_batch(batch, key, provider, root=ROOT, review=False, stop=None, overview=False):
    if stop is not None and stop.is_set():
        return {}
    cache_dir = root / '.cache/classification'
    texts = {r['id']: original(r, root) for r in batch}
    scoped = read_json(root / 'state/report-reading-scope.json', {})
    if any(scoped.get(r['id'], {}).get('content_hash') == r['content_hash'] for r in batch):
        overview = True
    if review and any(read_json(cache_dir / (signature(r, root) + '.draft.json'), {}).get('reading_scope') == 'overview' for r in batch):
        overview = True
    original_texts = texts
    if overview:
        try:
            texts = {r['id']: classification_overview(r, texts[r['id']], root) for r in batch}
        except (ContentRestricted, OSError, ValueError, KeyError):
            return {}
    inputs = []
    for rec in batch:
        item = dict(article_id=rec['id'], title=rec.get('title'), description=rec.get('description'), original=texts[rec['id']])
        if review:
            draft = read_json(cache_dir / (signature(rec, root) + '.draft.json'), {})
            item['proposed_classification'] = draft.get('result')
        inputs.append(item)
    prompt = taxonomy(root, report=any(r.get('kind') == 'model_report' for r in batch))
    if overview:
        prompt += '\nClassify only the high-level subject supported by the supplied overview. Do not infer omitted procedures or claim to have reviewed the full report.'
    if any(r.get('kind') == 'model_report' for r in batch):
        prompt += '\nFor PDF reports, evidence must be copied from one contiguous source line or uninterrupted paragraph. Never reconstruct a quote across two interleaved columns or silently dehyphenate its words. Choose a short, clean source excerpt supporting the substantive subject.'
    if review:
        prompt += '\nThis is a separate review pass. Re-read the original and challenge EACH proposed tag and omission. Correct broad keyword-based overclassification, especially incidental healthcare references and general AI usage mistaken for model research. Return the final classification in the same schema for EVERY input article, including unchanged classifications. Return exactly the full input ID set, not only corrections, and never merge articles; do not rubber-stamp the proposal.'
    last_error = 'Invalid classification output'
    for attempt in range(3):
        if stop is not None and stop.is_set():
            return {}
        try:
            response = model_post(ENDPOINTS[provider] + '/chat/completions',
                headers={'Authorization':'Bearer '+key},
                json=dict(model=MODELS[provider], messages=[dict(role='system', content=prompt + (f'\nPrevious response failed validation: {last_error}. Correct the schema and exact source quotations.' if attempt else '')),
                    dict(role='user', content=json.dumps(inputs, ensure_ascii=False))],
                    response_format={'type':'json_object'}, reasoning_effort='low', max_tokens=12000), timeout=(15,240),
                    allow_cli=True, root=root)
            if response.status_code in (401,402,403) and stop is not None:
                stop.set()
            if response.status_code != 200:
                raise ValueError(f'API HTTP {response.status_code}')
            choice = response.json()['choices'][0]
            if choice.get('finish_reason') != 'stop':
                raise ValueError('Incomplete classification output')
            results = json.loads(choice['message']['content'])['articles']
            if not isinstance(results, list) or not all(isinstance(i, dict) for i in results):
                raise ValueError('Invalid classification articles')
            expected = {r['id']:r for r in batch}
            counts = Counter(i.get('article_id') for i in results if isinstance(i.get('article_id'), str))
            output = {}
            for item in results:
                rid = item.get('article_id')
                if not isinstance(rid, str) or rid not in expected or counts[rid] != 1:
                    continue
                rec = expected[rid]
                if not valid(item, rec, original_texts[rid]):
                    continue
                item['tags'] = [t for t in TAGS if t in item['tags']]
                output[rec['id']] = dict(input_hash=signature(rec, root), source_content_hash=rec['content_hash'],
                    model=getattr(response,'provider_model',MODELS[provider]), reading_scope='overview' if overview else 'full_text', method=METHOD, reviewed=review, checked_at=now(), result=item)
            for rid, entry in output.items():
                write_json(cache_dir / (entry['input_hash'] + ('.review.json' if review else '.draft.json')), entry)
            if not output:
                raise ValueError('No valid classification results')
            return output
        except ContentRestricted:
            if not overview and all(r.get('kind') == 'model_report' for r in batch):
                with SCOPE_LOCK:
                    scope_path = root / 'state/report-reading-scope.json'
                    scopes = read_json(scope_path, {})
                    scopes.update({r['id']: dict(content_hash=r['content_hash'], scope='overview', reason='Topic classification uses a non-operational overview.') for r in batch})
                    write_json(scope_path, scopes)
                return request_batch(batch, key, provider, root, review, stop, overview=True)
            return {}
        except requests.RequestException as exc:
            last_error = type(exc).__name__
        except (ValueError, KeyError, TypeError) as exc:
            last_error = 'Invalid JSON' if isinstance(exc, json.JSONDecodeError) else str(exc)
        if stop is not None and stop.wait(2 ** attempt):
            break
    print(json.dumps(dict(classification_failed=[r['id'] for r in batch], error=last_error)), flush=True)
    return {}


def batches(rows, root, size):
    result, group, length = [], [], 0
    for rec in rows:
        n = len(original(rec, root))
        limit = 400000 if rec.get('kind') == 'model_report' and all(r.get('kind') == 'model_report' for r in group) else 110000
        if group and (len(group) >= size or length + n > limit):
            result.append(group); group, length = [], 0
        group.append(rec); length += n
    if group:
        result.append(group)
    return result


def complete(docx=None, workers=12, batch_size=6, root=ROOT, include_reports=True):
    records = read_json(root / 'state/catalog.json', {})
    rows = [r for r in records.values() if r['status'] == 'archived'
            and (include_reports or r.get('kind') != 'model_report')]
    path = root / 'state/classifications.json'
    entries = read_json(path, {})
    for rec in rows:
        cached = read_json(root / '.cache/classification' / (signature(rec, root)+'.review.json'), {})
        if not current(rec, entries.get(rec['id'], {}), root) and cached and current(rec, cached, root):
            entries[rec['id']] = cached
    for provider in MODELS:
        pending = [r for r in rows if not current(r, entries.get(r['id'], {}), root)]
        if not pending:
            break
        try:
            key = credentials(docx, provider)
        except (ValueError, OSError):
            continue
        stop = threading.Event()
        for is_review in (False, True):
            wanted = []
            for rec in pending:
                draft = read_json(root / '.cache/classification' / (signature(rec, root)+'.draft.json'), {})
                has_draft = draft.get('input_hash') == signature(rec, root) and valid(draft.get('result'), rec, original(rec, root))
                if has_draft == is_review:
                    wanted.append(rec)
            groups = batches(wanted, root, batch_size)
            print(json.dumps(dict(stage='classification_review' if is_review else 'classification', provider=provider, pending=len(wanted), batches=len(groups))), flush=True)
            finished = 0
            with ThreadPoolExecutor(max_workers=workers) as pool:
                futures = {pool.submit(request_batch, group, key, provider, root, is_review, stop): group for group in groups}
                failed = []
                for future in as_completed(futures):
                    output = future.result()
                    failed.extend(r for r in futures[future] if r['id'] not in output)
                    finished += len(output)
                    if is_review:
                        entries.update(output)
                        write_json(path, entries)
                    if output:
                        print(json.dumps(dict(stage='review' if is_review else 'classify', completed=finished, total=len(wanted))), flush=True)
                if failed and not stop.is_set() and batch_size > 1:
                    retries = [pool.submit(request_batch, [rec], key, provider, root, is_review, stop) for rec in failed]
                    for future in as_completed(retries):
                        output = future.result()
                        if is_review:
                            entries.update(output)
                            write_json(path, entries)
    # Never overwrite a source update that happened while model requests were running.
    records = read_json(root / 'state/catalog.json', {})
    rows = [r for r in records.values() if r['status'] == 'archived'
            and (include_reports or r.get('kind') != 'model_report')]
    pending = [r['id'] for r in rows if not current(r, entries.get(r['id'], {}), root)]
    write_json(path, entries)
    if pending:
        raise RuntimeError(f'{len(pending)} article classifications pending; cached results retained')
    changes = []
    for rec in rows:
        entry = entries[rec['id']]
        tags = entry['result']['tags']
        if tags != rec.get('tags', []):
            changes.append(dict(article_id=rec['id'], title=rec.get('title'), before=rec.get('tags',[]), after=tags))
        rec.update(tags=tags, tag_evidence=entry['result']['evidence'], classification_method=METHOD,
                   classification_input_hash=entry['input_hash'])
        write_json(root / rec['path'] / 'metadata.json', rec)
    write_json(root / 'state/catalog.json', records)
    result = dict(checked_at=now(), scope='all' if include_reports else 'blogs', total=len(rows), reviewed=len(rows), pending=0, changed=len(changes),
                  topics={t:sum(t in r['tags'] for r in rows) for t in TAGS}, changes=changes)
    write_json(root / 'reports/classification-audit.json', result)
    print(json.dumps({k:v for k,v in result.items() if k!='changes'}), flush=True)
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--credentials-docx', type=Path)
    parser.add_argument('--workers', type=int, default=12)
    parser.add_argument('--batch-size', type=int, default=6)
    args = parser.parse_args()
    if args.workers < 1 or args.batch_size < 1:
        parser.error('workers and batch-size must be positive')
    complete(args.credentials_docx, args.workers, args.batch_size)


if __name__ == '__main__':
    main()
