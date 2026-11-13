"""English reader navigation, generated from the same archive as Chinese pages."""
import json
import posixpath
from pathlib import Path

from archive.reader import table, folded_months

COMPANIES = {'openai': 'OpenAI', 'anthropic': 'Anthropic'}
TOPICS = {'llm': '🧠 LLM research & capabilities', 'productivity': '💼 Work & productivity',
          'life-sciences': '🧬 Biomedicine & life sciences'}


def save(page, lines):
    page.parent.mkdir(parents=True, exist_ok=True)
    page.write_text('\n'.join(lines).rstrip() + '\n')


def relative(target, page, root):
    return posixpath.relpath(target, page.parent.relative_to(root).as_posix())


def year_of(row):
    return (row.get('published_at') or '')[:4] or 'undated'


def year_label(year):
    return 'Undated' if year == 'undated' else year


def write_english_pages(records, root):
    # Import at call time so both pipeline.publish and summaries.report can refresh pages.
    from archive.pipeline import summary_current
    root = Path(root)
    rows = []
    for rec in records.values():
        if rec['status'] != 'archived':
            continue
        original = f'{rec.get("path", "")}/original.md'
        summary = f'{rec.get("path", "")}/README.md'
        rows.append(dict(article_id=rec['id'], publisher=rec['publisher'],
                         title=rec.get('title') or rec['url'], published_at=rec.get('published_at'),
                         tags=rec.get('tags', []), source_url=rec.get('canonical_url') or rec['url'],
                         path=original if rec.get('path') and (root / original).is_file() else None,
                         summary_path=summary if rec.get('path') and summary_current(rec) and (root / summary).is_file() else None))
    rows.sort(key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True)
    index_root = root / 'indexes/en'
    for publisher, company in COMPANIES.items():
        selected = [r for r in rows if r['publisher'] == publisher]
        folder = index_root / publisher
        years = {}
        for row in selected:
            years.setdefault(year_of(row), []).append(row)
        for topic, label in {**TOPICS, 'all': 'All articles'}.items():
            items = selected if topic == 'all' else [r for r in selected if topic in r['tags']]
            page = folder / f'{topic}.md'
            groups = {y: [r for r in items if year_of(r) == y] for y in years}
            groups = {y: group for y, group in groups.items() if group}
            lines = [f'# {company} · {label}', '',
                     f'[{company} articles](README.md) · [Home](../../../README.en.md) · '
                     f'[Chinese index](../../zh/{publisher}/{topic}.md)', '',
                     f'**{len(items):,} articles**. Titles open archived originals. Chinese summaries are linked separately.', '',
                     'Expand a year, then a month to view articles.', '',
                     '| Year | Articles |', '| :--- | ---: |']
            lines += [f'| [{year_label(y)}](#{y}) | {len(group):,} |' for y, group in groups.items()]
            for year, group in groups.items():
                lines += ['', f'## {year_label(year)}', '', '<details>',
                          f'<summary>View {len(group):,} articles</summary>', '']
                lines += folded_months(group, page, root, language='en')
                lines += ['</details>', '']
            save(page, lines)
        for year, items in years.items():
            page = folder / f'by-year/{year}.md'
            chinese = f'indexes/zh/{publisher}/by-year/{year}.md'
            if not (root / chinese).is_file():
                chinese = f'indexes/zh/{publisher}/README.md'
            groups = {t: [r for r in items if t in r['tags']] for t in TOPICS}
            other = [r for r in items if not set(r['tags']) & TOPICS.keys()]
            sections = dict(TOPICS)
            if other:
                sections['other'] = '📁 Other articles'
                groups['other'] = other
            lines = [f'# {company} · {year_label(year)}', '', '<a id="top"></a>', '',
                     f'[{company} articles](../README.md) · [Browse by year](README.md) · '
                     f'[Chinese index]({relative(chinese, page, root)})', '',
                     f'**{len(items):,} articles** · Archived originals and optional Chinese summaries', '',
                     '| Topic | Articles |', '| :--- | ---: |']
            lines += [f'| [{label}](#{t}) | {len(groups[t]):,} |' for t, label in sections.items()]
            lines += ['', 'Expand a month to view articles. Articles can appear in more than one topic.', '']
            for topic, label in sections.items():
                lines += [f'<a id="{topic}"></a>', '', f'## {label}', '']
                lines += folded_months(groups[topic], page, root, short_date=True, language='en')
                lines += ['[Back to topics](#top)', '', '---', '']
            save(page, lines)
        save(folder / 'by-year/README.md', [f'# {company} · Browse by year', '',
             f'[{company} articles](../README.md) · [Home](../../../../README.en.md)', '',
             '| Year | Articles |', '| :--- | ---: |'] +
             [f'| [{year_label(y)}]({y}.md) | {len(items):,} |' for y, items in years.items()])
        page = folder / 'README.md'
        lines = [f'# {company} articles', '',
                 f'[Home](../../../README.en.md) · [Chinese index](../../zh/{publisher}/README.md)', '',
                 f'**{len(selected):,} articles**. Titles open archived originals. Chinese summaries are linked separately.', '',
                 '**[All articles](all.md)** · [Browse by year](by-year/README.md)', '',
                 '## Browse by topic', '', '| Topic | Articles |', '| :--- | ---: |']
        lines += [f'| [{label}]({t}.md) | {sum(t in r["tags"] for r in selected):,} |' for t, label in TOPICS.items()]
        lines += ['', '## Browse by year', '', ' · '.join(
            f'[{year_label(y)} ({len(items)})](by-year/{y}.md)' for y, items in years.items()), '', '## Latest articles', '']
        lines += table([r for r in selected if r.get('published_at')][:12], page, root, language='en')
        lines += ['', '[Download data](../../data.en.md)', '']
        save(page, lines)
    save(index_root / 'all.md', ['# Browse by company', '', '[Home](../../README.en.md)', '',
         '| Company | Articles |', '| :--- | ---: |'] +
         [f'| [{label}]({p}/README.md) | {sum(r["publisher"] == p for r in rows):,} |' for p, label in COMPANIES.items()])
    write_reports(rows, root)
    write_download_page(rows, root)
    write_updates(rows, root)


def write_reports(rows, root):
    for kind, heading in [('coverage', 'Archive coverage'), ('summaries', 'Chinese summaries')]:
        lines = [f'# {heading}', '', f'[Home](../README.en.md) · [Chinese page]({kind}.md)', '',
                 f'**{len(rows):,} archived articles**.', '',
                 '| Company | Articles | Chinese summaries |', '| :--- | ---: | ---: |']
        for p, label in COMPANIES.items():
            items = [r for r in rows if r['publisher'] == p]
            lines.append(f'| [{label}](../indexes/en/{p}/README.md) | {len(items):,} | {sum(bool(r["summary_path"]) for r in items):,} |')
        if kind == 'summaries':
            lines += ['', 'Summaries are written in Chinese. English indexes use original article titles and link to archived originals.', '',
                      '| Topic | Articles | Chinese summaries |', '| :--- | ---: | ---: |']
            for t, label in TOPICS.items():
                items = [r for r in rows if t in r['tags']]
                lines.append(f'| {label} | {len(items):,} | {sum(bool(r["summary_path"]) for r in items):,} |')
            lines += ['', 'An article may appear in more than one topic.']
        lines += ['', '[Browse articles](../indexes/en/all.md) · [Update log](../digests/en/README.md)']
        save(root / f'reports/{kind}.en.md', lines)


def write_download_page(rows, root):
    datasets = [('articles', 'Article index', len(rows))] + [
        (p, f'{label} Chinese summaries', sum(r['publisher'] == p and bool(r['summary_path']) for r in rows))
        for p, label in COMPANIES.items()]
    lines = ['# Download data', '', '[Home](../README.en.md) · [Chinese page](data.md)', '',
             'JSONL files contain one article per line. For reading online, use the [article indexes](en/all.md).', '',
             'Summary text and translated titles are in Chinese. Original titles and source URLs are included.', '',
             '| Dataset | Entries | Download |', '| :--- | ---: | :--- |']
    for key, label, count in datasets:
        lines.append(f'| [{label}](#{key}) | {count:,} | [Download JSONL](public/{key}.jsonl?raw=1) |')
    for key, label, _ in datasets:
        lines += ['', f'<a id="{key}"></a>', '', f'## {label}', '',
                  'Fields: company, title, publication date, topics, source URL, and Chinese reading-page path.' if key == 'articles' else
                  'Fields: company, Chinese title, original title, publication date, topics, Chinese reading-page path, source URL, and Chinese summary.', '',
                  f'[Download {label}](public/{key}.jsonl?raw=1)']
    save(root / 'indexes/data.en.md', lines)


def write_updates(rows, root):
    by_id = {r['article_id']: r for r in rows}
    folder = root / 'digests/en'
    lines = ['# Update log', '', '[Home](../../README.en.md) · [Chinese page](../README.md)', '',
             'Archive updates list newly collected and revised articles. Dates in article lists are original publication dates.', '',
             '## Archive updates', '', '| Date | Added | Revised |', '| :--- | ---: | ---: |']
    for source in sorted((root / 'digests').glob('*/*/*.json'), reverse=True):
        data = json.loads(source.read_text())
        if not all(k in data for k in ('date', 'new', 'updated')):
            continue
        page = folder / source.relative_to(root / 'digests').with_suffix('.md')
        parent = relative('digests/en/README.md', page, root)
        daily = [f'# {data["date"]} archive update', '', f'[All updates]({parent})', '',
                 '| Company | Added | Revised |', '| :--- | ---: | ---: |']
        counts = {k: sum(i in by_id for i in data[k]) for k in ('new', 'updated')}
        lines.append(f'| [{data["date"]}]({page.relative_to(folder).as_posix()}) | {counts["new"]:,} | {counts["updated"]:,} |')
        for publisher, label in COMPANIES.items():
            company_page = page.with_name(f'{page.stem}-{publisher}.md')
            content = [f'# {label} · {data["date"]} archive update', '',
                       f'[This update]({page.name}) · [All updates]({parent}) · '
                       f'[{label} articles]({relative(f"indexes/en/{publisher}/README.md", page, root)})', '',
                       'Titles open archived originals. Chinese summaries are linked separately.', '']
            company_counts = {}
            for kind, heading in [('new', 'Newly archived'), ('updated', 'Revised articles')]:
                items = [by_id[i] for i in data[kind] if i in by_id and by_id[i]['publisher'] == publisher]
                company_counts[kind] = len(items)
                content += [f'## {heading} · {len(items):,}', '']
                content += folded_months(items, company_page, root, language='en')
            save(company_page, content)
            daily.append(f'| [{label}]({company_page.name}) | {company_counts["new"]:,} | {company_counts["updated"]:,} |')
        save(page, daily)
    lines += ['', '## Daily briefs (Chinese)', '',
              'Daily briefs are currently written in Chinese.', '', '| OpenAI | Anthropic |', '| :--- | :--- |']
    groups = [sorted((root / 'digests/curated' / p).glob('*.md'), reverse=True) for p in COMPANIES]
    for i in range(max(map(len, groups), default=0)):
        cells = [f'[{group[i].stem.replace("-imported", "")} (Chinese)]({relative(group[i].relative_to(root).as_posix(), folder / "README.md", root)})'
                 if i < len(group) else '—' for group in groups]
        lines.append('| ' + ' | '.join(cells) + ' |')
    save(folder / 'README.md', lines)
