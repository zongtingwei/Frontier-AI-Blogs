"""Resumable Chinese summaries using the user's explicitly authorized, logged-in Codex CLI.

The CLI receives full article text and returns JSON in a read-only sandbox. Only this
controller writes validated results. It never reads or exports account credentials.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import posixpath
import re
import signal
import subprocess
import threading
import unicodedata

import yaml

from archive.pipeline import ROOT, read_json, write_json, now, summary_current
from archive.reader import table, folded_months

CACHE = ROOT / '.cache/summary-backfill'
FIELDS = ('article_id', 'title_zh', 'summary', 'value', 'limitations', 'source_anchor')
FOCUS = ('life-sciences', 'llm', 'productivity')
from archive.publishers import LABELS as PUBLISHER_LABELS
TOPIC_LABELS = {'llm': '大模型技术与能力', 'productivity': '办公与生产力',
                'life-sciences': '生物医药与生命科学', 'all': '全部博客'}


def article_link(row, page):
    title = row['title_zh'].replace('[', '\\[').replace(']', '\\]')
    target = posixpath.relpath(row['path'], page.parent.relative_to(ROOT).as_posix())
    date = (row.get('published_at') + ' · ') if row.get('published_at') else ''
    return f'- {date}[{title}]({target})'


def write_article_index(page, title, rows, navigation):
    page.parent.mkdir(parents=True, exist_ok=True)
    counterpart = page.relative_to(ROOT).as_posix().replace('indexes/zh/', 'indexes/en/')
    if counterpart != page.relative_to(ROOT).as_posix() and (ROOT / counterpart).is_file():
        navigation += f' · [English]({posixpath.relpath(counterpart, page.parent.relative_to(ROOT).as_posix())})'
    groups = {}
    for row in sorted(rows, key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True):
        year = (row.get('published_at') or '')[:4] or '未标注日期'
        groups.setdefault(year, []).append(row)
    lines = [f'# {title}', '', navigation, '', f'共 {len(rows):,} 篇中文摘要。', '']
    lines += ['展开年份后，点击月份查看博客。', '', '| 年份 | 博客数 |', '| :--- | ---: |']
    lines += [f'| [{year}](#{year}) | {len(items):,} |' for year, items in groups.items()]
    lines.append('')
    for year, articles in groups.items():
        lines += [f'## {year}', '']
        lines += ['<details>', f'<summary>查看 {len(articles):,} 篇博客</summary>', '']
        lines += folded_months(articles, page, ROOT)
        lines += ['</details>', '']
    page.write_text('\n'.join(lines)+'\n')


def write_year_index(page, title, rows, navigation):
    page.parent.mkdir(parents=True, exist_ok=True)
    counterpart = page.relative_to(ROOT).as_posix().replace('indexes/zh/', 'indexes/en/')
    if counterpart != page.relative_to(ROOT).as_posix() and (ROOT / counterpart).is_file():
        navigation += f' · [English]({posixpath.relpath(counterpart, page.parent.relative_to(ROOT).as_posix())})'
    ordered = sorted(rows, key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True)
    sections = [
        ('llm', '🧠 大模型技术与能力'),
        ('productivity', '💼 办公与生产力'),
        ('life-sciences', '🧬 生物医药与生命科学'),
    ]
    groups = {topic: [r for r in ordered if topic in r.get('tags', [])] for topic, _ in sections}
    other = [r for r in ordered if not set(r.get('tags', [])) & set(FOCUS)]
    if other:
        sections.append(('other', '📁 其他博客'))
        groups['other'] = other
    lines = [f'# {title}', '', '<a id="top"></a>', '', navigation, '',
             f'**{len(rows):,} 篇博客** · 中文摘要与原文链接', '',
             '| 分类 | 博客数 |', '| :--- | ---: |']
    for topic, label in sections:
        lines.append(f'| [{label}](#{topic}) | {len(groups[topic]):,} |')
    lines += ['', '点击月份展开列表，点击标题查看中文摘要。多专题博客会在对应分类中重复出现。', '']
    for topic, label in sections:
        lines += [f'<a id="{topic}"></a>', '', f'## {label}', '']
        lines += folded_months(groups[topic], page, ROOT, short_date=True)
        lines += ['[返回分类](#top)', '', '---', '']
    page.write_text('\n'.join(lines) + '\n')


def write_reading_indexes(rows):
    root = ROOT / 'indexes/zh'
    root.mkdir(parents=True, exist_ok=True)
    for publisher, label in PUBLISHER_LABELS.items():
        selected = sorted([r for r in rows if r['publisher'] == publisher],
                          key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True)
        folder = root / publisher
        folder.mkdir(parents=True, exist_ok=True)
        (folder / 'summaries.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in selected))
        for topic in FOCUS + ('all',):
            articles = selected if topic == 'all' else [r for r in selected if topic in r['tags']]
            write_article_index(folder / (topic+'.md'), f'{label} · {TOPIC_LABELS[topic]}', articles,
                                f'[{label} 博客索引](README.md) · [全部博客](all.md)')
        years = {}
        for row in selected:
            year = (row.get('published_at') or '')[:4] or 'undated'
            years.setdefault(year, []).append(row)
        for old in (folder / 'by-year').glob('*.md'):
            if old.stem != 'README' and old.stem not in years:
                old.write_text(f'# {label} · 按年份浏览\n\n[查看年份目录](README.md)\n')
        for year, articles in years.items():
            year_label = '未标注日期' if year == 'undated' else year
            write_year_index(folder / 'by-year' / (year+'.md'), f'{label} · {year_label}', articles,
                                f'[{label} 博客索引](../README.md) · [全部博客](../all.md)')
        year_lines = [f'# {label} · 按年份浏览', '', f'[{label} 博客索引](../README.md)', '',
                      '| 年份 | 博客数 |', '| :--- | ---: |']
        year_lines += [f'| [{"未标注日期" if year == "undated" else year}]({year}.md) | {len(items):,} |'
                       for year, items in years.items()]
        (folder / 'by-year').mkdir(exist_ok=True)
        (folder / 'by-year/README.md').write_text('\n'.join(year_lines) + '\n')
        page = folder / 'README.md'
        english_link = f' · [English](../../en/{publisher}/README.md)' if (ROOT / f'indexes/en/{publisher}/README.md').is_file() else ''
        lines = [f'# {label} 博客索引', '', '[返回仓库首页](../../../README.md)' + english_link, '',
                 f'共 **{len(selected):,} 篇中文摘要**。', '', '**[浏览全部博客](all.md)**', '',
                 '**[技术报告与 System/Model Card](reports.md)**' if (folder / 'reports.md').exists() else '', '',
                 '## 按专题浏览', '', '| 专题 | 博客数 |', '|---|---:|']
        for topic in ('llm', 'productivity', 'life-sciences'):
            lines.append(f'| [{TOPIC_LABELS[topic]}]({topic}.md) | {sum(topic in r["tags"] for r in selected):,} |')
        lines += ['', '## 按年份浏览', '', ' · '.join(
            f'[{"未标注日期" if year == "undated" else year}（{len(articles)}）](by-year/{year}.md)'
            for year, articles in years.items()), '', '## 最近发布', '']
        dated = [r for r in selected if r.get('published_at')]
        lines += table(dated[:12], page, ROOT)
        lines += ['']
        page.write_text('\n'.join(lines))
    # Existing shared URLs remain useful as source selectors, without mixed feeds.
    for topic in FOCUS + ('all',):
        lines = [f'# {TOPIC_LABELS[topic]} · 按公司浏览', '', '[返回仓库首页](../../README.md)', '',
                 '| 公司 | 中文摘要 |', '|---|---:|']
        for publisher, label in PUBLISHER_LABELS.items():
            count = sum(r['publisher']==publisher and (topic=='all' or topic in r['tags']) for r in rows)
            target = 'README.md' if topic == 'all' else topic+'.md'
            lines.append(f'| [{label}]({publisher}/{target}) | {count:,} 篇 |')
        (root / (topic+'.md')).write_text('\n'.join(lines)+'\n')


def words(text):
    return ' '.join(re.findall(r'\w+', unicodedata.normalize('NFKC', text).lower()))


def anchor_present(anchor, text):
    """Accept exact PDF/HTML excerpts after harmless line-wrap normalization."""
    if words(anchor) in words(text):
        return True
    compact = lambda value: re.sub(r'[^\w\u3400-\u9fff]+', '', unicodedata.normalize('NFKC', value).lower())
    return compact(anchor) in compact(text)


def han_count(text):
    return len(re.findall(r'[\u3400-\u9fff]', text))


def substantive_anchor(anchor):
    normalized = words(anchor)
    return (len(normalized.split()) >= 6 or han_count(normalized) >= 12) and len(anchor.split()) <= 25 and han_count(normalized) <= 120


def original(rec):
    return (ROOT / rec['path'] / 'original.md').read_text()


def validate_summary(item, rec, text):
    errors = []
    if set(item) != set(FIELDS) or not all(isinstance(item.get(k), str) for k in FIELDS):
        return ['incorrect fields or types']
    if item['article_id'] != rec['id']:
        errors.append('article ID mismatch')
    if han_count(item['title_zh']) < 2:
        errors.append('Chinese title missing')
    minimum = 25 if rec.get('word_count', 0) < 150 else 60
    if han_count(item['summary']) < minimum:
        errors.append('summary too short or not Chinese')
    if han_count(item['value']) < 8 or han_count(item['limitations']) < 8:
        errors.append('value or limitations missing')
    if not substantive_anchor(item['source_anchor']):
        errors.append('source anchor must be a short substantive excerpt')
    if not anchor_present(item['source_anchor'], text):
        errors.append('source anchor not found verbatim in original')
    combined = item['summary'] + item['value'] + item['limitations']
    if any(x in combined for x in ['无法访问原文', '作为一个人工智能', 'TODO', '待补充摘要']):
        errors.append('placeholder or refusal text')
    return errors


def eligible(records):
    pending = [r for r in records.values() if r['status'] == 'archived' and not summary_current(r)]
    # Round-robin priority topics, newest first within each bucket. Untagged content follows.
    buckets = {t: [] for t in FOCUS + ('other',)}
    for rec in pending:
        bucket = next((t for t in FOCUS if t in rec.get('tags', [])), 'other')
        buckets[bucket].append(rec)
    for rows in buckets.values():
        rows.sort(key=lambda r: (r.get('published_at') or '', r['id']), reverse=True)
    ordered = []
    while any(buckets[t] for t in FOCUS):
        for topic in FOCUS:
            if buckets[topic]:
                ordered.append(buckets[topic].pop(0))
    return ordered + buckets['other']


def pack(records, max_articles=12, max_chars=180000):
    batches, batch, size = [], [], 0
    for rec in records:
        n = len(original(rec))
        if batch and (len(batch) >= max_articles or size + n > max_chars):
            batches.append(batch); batch, size = [], 0
        batch.append(rec); size += n
    if batch:
        batches.append(batch)
    return batches


def save_summary(item, rec, batch_id, method='codex_cli_batch', generator='configured Codex CLI model', source_review=None):
    # Check both current catalog version and actual on-disk body before attaching a summary.
    current = read_json(ROOT / 'state/catalog.json', {}).get(rec['id'])
    if not current or current.get('content_hash') != rec['content_hash']:
        raise ValueError('original changed during generation')
    text = original(current)
    body = text.split('\n\n', 2)[2].removesuffix('\n')
    if hashlib.sha256(body.encode()).hexdigest() != rec['content_hash']:
        raise ValueError('on-disk original hash mismatch')
    header = dict(article_id=rec['id'], source_content_hash=rec['content_hash'], generated_at=now(),
                  language='zh-CN', method=method, generator=generator,
                  batch_id=batch_id, source_anchor=item['source_anchor'],
                  validation='schema, Chinese text, exact source anchor, source version')
    if source_review:
        header['source_review'] = source_review
    markdown = ('---\n' + yaml.safe_dump(header, allow_unicode=True, sort_keys=False) + '---\n\n' +
                f"# {item['title_zh']}\n\n{item['summary']}\n\n" +
                f"**阅读价值：**{item['value']}\n\n**证据与限制：**{item['limitations']}\n\n" +
                f"[原文]({rec['canonical_url']})\n")
    dest = ROOT / current['path'] / 'summary.zh.md'
    temp = dest.with_suffix('.md.tmp'); temp.write_text(markdown); temp.replace(dest)


def import_result(path, batch, batch_id):
    data = json.loads(path.read_text())
    items = data.get('summaries', [])
    expected = {r['id']: r for r in batch}
    counts = {}
    for item in items:
        rid = item.get('article_id')
        counts[rid] = counts.get(rid, 0) + 1
    failures, saved = {}, []
    for rid, rec in expected.items():
        if counts.get(rid) != 1:
            failures[rid] = ['missing or duplicated result']; continue
        item = next(i for i in items if i.get('article_id') == rid)
        errors = validate_summary(item, rec, original(rec))
        if errors:
            failures[rid] = errors; continue
        try:
            save_summary(item, rec, batch_id)
            saved.append(rid)
        except Exception as exc:
            failures[rid] = [str(exc)]
    unknown = set(counts) - set(expected)
    return saved, failures, sorted(str(x) for x in unknown)


def cached_result_valid(path, batch):
    """A rejected cached response must not trap resumable retries forever."""
    try:
        items = json.loads(path.read_text())['summaries']
        expected = {r['id']: r for r in batch}
        if len(items) != len(expected) or {i['article_id'] for i in items} != set(expected):
            return False
        return all(not validate_summary(i, expected[i['article_id']], original(expected[i['article_id']])) for i in items)
    except (ValueError, KeyError, TypeError):
        return False


def access_limited(message):
    return bool(re.search(r'usage.limit|rate.limit|quota|credit|limit.*reached|try again.*at|not.logged.in|authentication.failed|\b429\b|too many requests', message, re.I))


def generate(batch, index, stop, timeout):
    if stop.is_set():
        return {'skipped': True, 'batch': batch}
    key = hashlib.sha256('|'.join(r['id'] + ':' + r['content_hash'] for r in batch).encode()).hexdigest()[:14]
    folder = CACHE / 'batches' / key; folder.mkdir(parents=True, exist_ok=True)
    prompt = (ROOT / 'config/summary-prompt.txt').read_text()
    articles = [dict(article_id=r['id'], title=r['title'], published_at=r.get('published_at'), text=original(r)) for r in batch]
    prompt += json.dumps(articles, ensure_ascii=False)
    (folder / 'prompt.txt').write_text(prompt)
    output = folder / 'result.json'
    result = dict(batch_id=key, index=index, batch=batch, started_at=now())
    if output.exists():
        if cached_result_valid(output, batch):
            result.update(output=output, cached=True); return result
        # Preserve the rejected model output for diagnosis, then regenerate.
        output.rename(folder / ('rejected-' + now().replace(':', '-') + '.json'))
    cmd = ['codex', '--no-daemon', 'exec', '--ephemeral', '--sandbox', 'read-only', '--json',
           '--output-schema', str(ROOT / 'config/summary-schema.json'), '--output-last-message', str(output), '-']
    try:
        with (folder / 'events.jsonl').open('w') as out, (folder / 'stderr.log').open('w') as err:
            run = subprocess.run(cmd, input=prompt, text=True, stdout=out, stderr=err, cwd=ROOT, timeout=timeout)
        events = []
        for line in (folder / 'events.jsonl').read_text().splitlines():
            try:
                events.append(json.loads(line))
            except ValueError:
                pass
        for event in events:
            if event.get('usage'):
                result['usage'] = event['usage']
        error_events = [e for e in events if e.get('type') in ('error', 'turn.failed')]
        if run.returncode != 0 or not output.exists():
            message = json.dumps(error_events, ensure_ascii=False)[-2500:]
            result['error'] = f'CLI exit {run.returncode}: {message}'
            diagnostic = message + (folder / 'stderr.log').read_text()[-2500:]
            if access_limited(diagnostic):
                stop.set(); result['quota_blocked'] = True
        else:
            result['output'] = output
    except subprocess.TimeoutExpired:
        result['error'] = f'CLI timeout after {timeout} seconds'
    result['finished_at'] = now()
    return result


def report():
    from archive.english_summaries import current as english_current
    (ROOT / 'indexes').mkdir(exist_ok=True)
    records = read_json(ROOT / 'state/catalog.json', {})
    rows, pending = [], []
    for r in records.values():
        if r['status'] != 'archived':
            continue
        if summary_current(r):
            p = ROOT / r['path'] / 'summary.zh.md'
            text = p.read_text(); content = text.split('---', 2)[-1].strip()
            title = next((line[2:] for line in content.splitlines() if line.startswith('# ')), r['title'])
            reader_path = ROOT / r['path'] / 'README.md'
            year = (r.get('published_at') or '')[:4] or 'undated'
            index = f'../../../../indexes/zh/{r["publisher"]}'
            heading, body = content.split('\n', 1)
            body = re.sub(r'(?m)^(?:\*\*)?(?:阅读价值|研究价值|应用价值)：(?:\*\*)?', '### 用途\n\n', body)
            body = re.sub(r'(?m)^(?:\*\*)?(?:证据与限制|证据限制)：(?:\*\*)?', '### 证据与限制\n\n', body)
            reader_path.write_text(heading + '\n\n' +
                f'[{PUBLISHER_LABELS[r["publisher"]]} 博客索引]({index}/README.md) · '
                f'[按年份浏览]({index}/by-year/{year}.md) · [原文存档](original.md)' +
                (' · [English summary](README.en.md)' if english_current(r, ROOT) else '') + '\n\n' +
                (f'发布日期：{r["published_at"]}\n\n' if r.get('published_at') else '') + body.strip() + '\n')
            if r.get('kind') == 'model_report':
                reader_path.write_text(heading + '\n\n' +
                    f'[{PUBLISHER_LABELS[r["publisher"]]} 报告目录]({index}/reports.md) · '
                    f'[原始 {r["format"].upper()}]({r["file_path"]}?raw=1) · [提取正文](original.md)' +
                    (' · [English summary](README.en.md)' if english_current(r, ROOT) else '') + '\n\n' +
                    f'报告日期：{r.get("published_at") or r.get("publication_label") or "未标注"}\n\n' + body.strip() + '\n')
                continue
            rows.append(dict(article_id=r['id'], publisher=r['publisher'], title_zh=title,
                             original_title=r['title'], published_at=r.get('published_at'),
                             tags=r.get('tags', []), path=r['path']+'/README.md',
                             source_url=r['canonical_url'], content_hash=r['content_hash'], summary_markdown=content))
        else:
            pending.append(dict(id=r['id'], publisher=r['publisher'], path=r['path'],
                                content_hash=r['content_hash'], tags=r.get('tags', []), task='chinese_summary'))
    rows.sort(key=lambda x: (x['published_at'] or '', x['article_id']), reverse=True)
    report_records = {rid:r for rid,r in records.items() if r.get('kind') == 'model_report'}
    records = {rid:r for rid,r in records.items() if r.get('kind') != 'model_report'}
    pending = [r for r in pending if r['id'] not in report_records]
    summary = dict(updated_at=now(), catalog_total=len(records), originals_available=len(rows)+len(pending),
                   current_summaries=len(rows), pending_summaries=len(pending),
                   missing_originals=sum(r['status'] != 'archived' for r in records.values()),
                   priority_pending=sum(bool(set(x['tags']) & set(FOCUS)) for x in pending),
                   publishers={publisher:dict(total=sum(r['publisher']==publisher and r['status']=='archived' for r in records.values()),
                                              summarized=sum(r['publisher']==publisher for r in rows))
                               for publisher in PUBLISHER_LABELS},
                   topics={t:dict(total=sum(t in r.get('tags', []) and r['status']=='archived' for r in records.values()),
                                  summarized=sum(t in r['tags'] for r in rows)) for t in FOCUS})
    write_json(ROOT / 'reports/summaries.json', summary)
    (ROOT / 'state/enrichment.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in pending))
    (ROOT / 'indexes/summaries.zh.jsonl').write_text(''.join(json.dumps(x, ensure_ascii=False)+'\n' for x in rows))
    labels = TOPIC_LABELS
    write_reading_indexes(rows)
    write_downloads(records, rows)
    # Refresh reader pages after the summaries are ready, without creating a new run.
    from archive.pipeline import write_digest, write_digest_index, write_year_directories, write_public_catalog, write_topic_directories
    write_year_directories(records)
    write_public_catalog(records)
    write_topic_directories()
    write_digest_index(records)
    for digest in (ROOT / 'digests').rglob('*.json'):
        data = read_json(digest, {})
        if all(k in data for k in ('date', 'new', 'updated')):
            write_digest(records, digest, data)
    lines = ['# 中文摘要概览', '', f'更新：{summary["updated_at"]}', '',
             f"已归档 **{summary['originals_available']:,} 篇**博客，其中 **{len(rows):,} 篇**有对应当前正文的中文摘要。", '',
             '| 专题 | 归档博客 | 中文摘要 |', '|---|---:|---:|']
    for t in FOCUS:
        lines.append(f"| {labels[t]} | {summary['topics'][t]['total']} | {summary['topics'][t]['summarized']} |")
    lines += ['', '一篇博客可属于多个专题。', '',
              '[OpenAI 博客索引](../indexes/zh/openai/README.md) · [Anthropic 博客索引](../indexes/zh/anthropic/README.md)']
    (ROOT / 'reports/summaries.md').write_text('\n'.join(lines)+'\n')
    from archive.english import write_english_pages
    write_english_pages({**records, **report_records}, ROOT)
    from archive.model_reports import render as render_reports
    render_reports({**records, **report_records}, ROOT)
    # New years/topics did not have English counterparts during the first pass.
    write_reading_indexes(rows)
    from archive.home import refresh
    refresh(records, ROOT)
    return summary


def write_downloads(records, rows):
    """Publish data fields readers use, separate from crawler and model state."""
    folder = ROOT / 'indexes/public'
    folder.mkdir(parents=True, exist_ok=True)
    fields = ('article_id', 'publisher', 'title_zh', 'original_title', 'published_at',
              'tags', 'path', 'source_url', 'summary_markdown')
    data = [{key: row.get(key) for key in fields} for row in rows]
    current_paths = {row['article_id']: row['path'] for row in rows}
    exports = [('articles', '博客索引', [
        dict(article_id=r['id'], publisher=r['publisher'], title=r.get('title'),
             published_at=r.get('published_at'), tags=r.get('tags', []),
             source_url=r.get('canonical_url') or r['url'],
             path=current_paths.get(r['id']))
        for r in records.values() if r['status'] == 'archived'])]
    exports += [(p, f'{label} 中文摘要', [r for r in data if r['publisher'] == p])
                for p, label in PUBLISHER_LABELS.items()]
    lines = ['# 数据下载', '', '[返回仓库首页](../README.md)', '',
             '文件格式为 JSONL，每行一篇博客。在线阅读请使用 [博客索引](zh/all.md)。', '',
             '| 数据集 | 条目数 | 下载 |', '| :--- | ---: | :--- |']
    for key, label, items in exports:
        (folder / f'{key}.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False)+'\n' for r in items))
        lines.append(f'| [{label}](#{key}) | {len(items):,} | [下载 JSONL](public/{key}.jsonl?raw=1) |')
    for key, label, _ in exports:
        lines += ['', f'<a id="{key}"></a>', '', f'## {label}', '',
                  '字段：公司、标题、发布日期、专题、原文链接、阅读页路径。' if key == 'articles' else
                  '字段：公司、中文标题、原文标题、发布日期、专题、阅读页路径、原文链接、中文摘要。', '',
                  f'[下载 {label}](public/{key}.jsonl?raw=1)']
    lines += ['', '<a id="reports"></a>', '', '## 技术报告与模型卡', '',
              '字段：公司、报告类型、标题、日期、专题、PDF 路径与文件校验值。', '',
              '[下载报告索引](public/model-reports.jsonl?raw=1) · [OpenAI 报告](zh/openai/reports.md) · [Anthropic 报告](zh/anthropic/reports.md) · [Google 报告](zh/google/reports.md)']
    (ROOT / 'indexes/data.md').write_text('# 浏览博客\n\n[按公司浏览](zh/all.md) · [English](en/all.md)\n')


def read_summary(path):
    text = path.read_text()
    if not text.startswith('---\n'):
        raise ValueError('missing summary metadata')
    _, frontmatter, content = text.split('---', 2)
    header = yaml.safe_load(frontmatter)
    title, rest = content.strip().split('\n\n', 1)
    summary, rest = rest.split('\n\n**阅读价值：**', 1)
    value, rest = rest.split('\n\n**证据与限制：**', 1)
    limitations, _ = rest.rsplit('\n\n[原文](', 1)
    return header, dict(article_id=header['article_id'], title_zh=title.removeprefix('# '),
                        summary=summary, value=value, limitations=limitations,
                        source_anchor=header['source_anchor'])


def verify(require_complete=False, include_reports=True):
    records = read_json(ROOT / 'state/catalog.json', {})
    errors, checked, assistant_checked, legacy, pending = {}, 0, 0, 0, 0
    for rec in records.values():
        if rec['status'] != 'archived' or (not include_reports and rec.get('kind') == 'model_report'):
            continue
        if not summary_current(rec):
            pending += 1
            continue
        path = ROOT / rec['path'] / 'summary.zh.md'
        text = path.read_text()
        try:
            header = yaml.safe_load(text.split('---', 2)[1])
            if 'source_anchor' not in header:
                legacy += 1
                if han_count(text.split('---', 2)[2]) < 25:
                    errors[rec['id']] = ['legacy summary has no substantive Chinese text']
                continue
            header, item = read_summary(path)
            problems = validate_summary(item, rec, original(rec))
            if problems:
                errors[rec['id']] = problems
            if header.get('method') == 'codex_cli_batch':
                checked += 1
            else:
                assistant_checked += 1
        except (ValueError, KeyError, TypeError, yaml.YAMLError) as exc:
            errors[rec['id']] = [str(exc)]
    result = dict(checked_at=now(), batch_summaries_checked=checked, assistant_summaries_checked=assistant_checked, legacy_summaries_checked=legacy,
                  pending_summaries=pending, errors=errors,
                  checks=['article ID', 'Chinese fields', 'source anchor', 'source version'],
                  scope='Automated checks; semantic correctness is sampled separately.')
    write_json(ROOT / 'reports/summary-validation.json', result)
    if errors or (require_complete and pending):
        raise ValueError(f'{len(errors)} invalid summaries; {pending} pending summaries')
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument('command', choices=['run','report','import','verify'])
    p.add_argument('--workers', type=int, default=3)
    p.add_argument('--batch-size', type=int, default=12)
    p.add_argument('--max-chars', type=int, default=180000)
    p.add_argument('--timeout', type=int, default=900)
    p.add_argument('--limit', type=int, default=0)
    p.add_argument('--input', type=Path)
    p.add_argument('--require-complete', action='store_true')
    args = p.parse_args()
    CACHE.mkdir(parents=True, exist_ok=True)
    if args.command == 'report':
        print(json.dumps(report(), ensure_ascii=False)); return
    if args.command == 'verify':
        print(json.dumps(verify(args.require_complete), ensure_ascii=False)); return
    records = read_json(ROOT / 'state/catalog.json', {})
    if args.command == 'import':
        data = json.loads(args.input.read_text())
        batch = [records[x['article_id']] for x in data['summaries']]
        saved, failed, extra = import_result(args.input, batch, 'pilot')
        print(json.dumps(dict(saved=saved, failed=failed, extra=extra), ensure_ascii=False)); report(); return
    pending = eligible(records)
    if args.limit:
        pending = pending[:args.limit]
    batches = pack(pending, args.batch_size, args.max_chars)
    manifest = dict(created_at=now(), articles=len(pending), batches=len(batches),
                    priority_articles=sum(bool(set(r.get('tags', [])) & set(FOCUS)) for r in pending),
                    items=[dict(id=r['id'], content_hash=r['content_hash'], tags=r.get('tags', [])) for r in pending])
    write_json(CACHE / 'manifest.json', manifest)
    print(json.dumps({k:v for k,v in manifest.items() if k!='items'}), flush=True)
    stop = threading.Event(); outcomes = read_json(CACHE / 'outcomes.json', {})
    # Finish active requests and preserve their output, but do not start queued work.
    signal.signal(signal.SIGTERM, lambda *_: stop.set())
    signal.signal(signal.SIGINT, lambda *_: stop.set())
    with ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(generate, batch, i, stop, args.timeout) for i,batch in enumerate(batches)]
        for future in as_completed(futures):
            result = future.result()
            if result.get('skipped'):
                continue
            batch = result.pop('batch')
            if result.get('output'):
                output = result.pop('output')
                try:
                    saved, failures, extra = import_result(output, batch, result['batch_id'])
                    result.update(saved=saved, failures=failures, unexpected_ids=extra)
                except Exception as exc:
                    result['error'] = f'import failed: {exc}'
            outcomes[result['batch_id']] = result
            write_json(CACHE / 'outcomes.json', outcomes)
            status = report()
            print(json.dumps(dict(batch=result['batch_id'], index=result['index'],
                                  saved=len(result.get('saved', [])), failed=len(result.get('failures', {})),
                                  error=result.get('error'), completed=status['current_summaries'],
                                  remaining=status['pending_summaries'], priority_pending=status['priority_pending']), ensure_ascii=False), flush=True)
    print(json.dumps(report(), ensure_ascii=False), flush=True)


if __name__ == '__main__':
    main()
