"""English reader navigation, generated from the same archive as Chinese pages."""
import json
import posixpath
from pathlib import Path

from archive.reader import table, folded_months

from archive.publishers import EN_LABELS as COMPANIES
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
    from archive.english_summaries import current, read_english
    root = Path(root)
    rows = []
    for rec in records.values():
        if rec['status'] != 'archived':
            continue
        original = f'{rec.get("path", "")}/original.md'
        summary = f'{rec.get("path", "")}/README.md'
        english = None
        if current(rec, root):
            _, english = read_english(root / rec['path'] / 'summary.en.md')
            reader = root / rec['path'] / 'README.en.md'
            company = COMPANIES[rec['publisher']]
            index = f'indexes/en/{rec["publisher"]}'
            save(reader, [f'# {english["title_en"]}', '',
                 f'[{company} blogs]({relative(index + "/README.md", reader, root)}) · '
                 f'[Browse by year]({relative(index + "/by-year/" + year_of(rec) + ".md", reader, root)}) · '
                 '[Chinese summary](README.md) · [Archived original](original.md)', '',
                 f'Published: {rec.get("published_at") or rec.get("publication_label") or "Date not specified"}', '',
                 english['summary'], '', '## Practical use', '', english['value'], '',
                 '## Evidence and limitations', '', english['limitations'], '',
                 f'[Source]({rec.get("canonical_url") or rec["url"]})'])
            if rec.get('kind') == 'model_report':
                text = reader.read_text()
                _, body = text.split('Published:', 1)
                save(reader, [f'# {english["title_en"]}', '',
                    f'[{company} reports]({relative(index + "/reports.md", reader, root)}) · '
                    f'[Archived {rec["format"].upper()}]({rec["file_path"]}?raw=1) · [Extracted text](original.md) · '
                    '[Chinese summary](README.md)', '', 'Report date: ' + body])
        if rec.get('kind') == 'model_report':
            continue
        rows.append(dict(article_id=rec['id'], publisher=rec['publisher'],
                         title=english['title_en'] if english else rec.get('title') or rec['url'],
                         original_title=rec.get('title'), published_at=rec.get('published_at'),
                         tags=rec.get('tags', []), source_url=rec.get('canonical_url') or rec['url'],
                         path=rec['path'] + '/README.en.md' if english else original if rec.get('path') and (root / original).is_file() else None,
                         english_summary=english,
                         summary_path=summary if rec.get('path') and summary_current(rec) and (root / summary).is_file() else None))
    rows.sort(key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True)
    index_root = root / 'indexes/en'
    for publisher, company in COMPANIES.items():
        selected = [r for r in rows if r['publisher'] == publisher]
        folder = index_root / publisher
        years = {}
        for row in selected:
            years.setdefault(year_of(row), []).append(row)
        for topic, label in {**TOPICS, 'all': 'All blog posts'}.items():
            items = selected if topic == 'all' else [r for r in selected if topic in r['tags']]
            page = folder / f'{topic}.md'
            groups = {y: [r for r in items if year_of(r) == y] for y in years}
            groups = {y: group for y, group in groups.items() if group}
            lines = [f'# {company} · {label}', '',
                     f'[{company} blogs](README.md) · [Home](../../../README.en.md) · '
                     f'[Chinese index](../../zh/{publisher}/{topic}.md)', '',
                     f'**{len(items):,} blog posts** · English summaries and archived originals', '',
                     'Expand a year, then a month to view blog posts.', '',
                     '| Year | Blog posts |', '| :--- | ---: |']
            lines += [f'| [{year_label(y)}](#{y}) | {len(group):,} |' for y, group in groups.items()]
            for year, group in groups.items():
                lines += ['', f'## {year_label(year)}', '', '<details>',
                          f'<summary>View {len(group):,} blog posts</summary>', '']
                lines += folded_months(group, page, root, language='en')
                lines += ['</details>', '']
            save(page, lines)
        for old in (folder / 'by-year').glob('*.md'):
            if old.stem != 'README' and old.stem not in years:
                save(old, [f'# {company} · Browse by year', '', '[View the year index](README.md)'])
        for year, items in years.items():
            page = folder / f'by-year/{year}.md'
            chinese = f'indexes/zh/{publisher}/by-year/{year}.md'
            if not (root / chinese).is_file():
                chinese = f'indexes/zh/{publisher}/README.md'
            groups = {t: [r for r in items if t in r['tags']] for t in TOPICS}
            other = [r for r in items if not set(r['tags']) & TOPICS.keys()]
            sections = dict(TOPICS)
            if other:
                sections['other'] = '📁 Other blog posts'
                groups['other'] = other
            lines = [f'# {company} · {year_label(year)}', '', '<a id="top"></a>', '',
                     f'[{company} blogs](../README.md) · [Browse by year](README.md) · '
                     f'[Chinese index]({relative(chinese, page, root)})', '',
                     f'**{len(items):,} blog posts** · English summaries and archived originals', '',
                     '| Topic | Blog posts |', '| :--- | ---: |']
            lines += [f'| [{label}](#{t}) | {len(groups[t]):,} |' for t, label in sections.items()]
            lines += ['', 'Expand a month to view blog posts. Blog posts can appear in more than one topic.', '']
            for topic, label in sections.items():
                lines += [f'<a id="{topic}"></a>', '', f'## {label}', '']
                lines += folded_months(groups[topic], page, root, short_date=True, language='en')
                lines += ['[Back to topics](#top)', '', '---', '']
            save(page, lines)
        save(folder / 'by-year/README.md', [f'# {company} · Browse by year', '',
             f'[{company} blogs](../README.md) · [Home](../../../../README.en.md)', '',
             '| Year | Blog posts |', '| :--- | ---: |'] +
             [f'| [{year_label(y)}]({y}.md) | {len(items):,} |' for y, items in years.items()])
        page = folder / 'README.md'
        lines = [f'# {company} blogs', '',
                 f'[Home](../../../README.en.md) · [Chinese index](../../zh/{publisher}/README.md)', '',
                 f'**{len(selected):,} blog posts** · **{sum(bool(r["english_summary"]) for r in selected):,} English summaries**', '',
                 '**[All blog posts](all.md)** · [Browse by year](by-year/README.md)', '',
                 '**[Technical reports & System/Model Cards](reports.md)**' if publisher in ('openai','anthropic','google') else '', '',
                 '## Browse by topic', '', '| Topic | Blog posts |', '| :--- | ---: |']
        lines += [f'| [{label}]({t}.md) | {sum(t in r["tags"] for r in selected):,} |' for t, label in TOPICS.items()]
        lines += ['', '## Browse by year', '', ' · '.join(
            f'[{year_label(y)} ({len(items)})](by-year/{y}.md)' for y, items in years.items()), '', '## Latest blog posts', '']
        lines += table([r for r in selected if r.get('published_at')][:12], page, root, language='en')
        lines += ['']
        save(page, lines)
    save(index_root / 'all.md', ['# Browse by company', '', '[Home](../../README.en.md)', '',
         '| Company | Blog posts |', '| :--- | ---: |'] +
         [f'| [{label}]({p}/README.md) | {sum(r["publisher"] == p for r in rows):,} |' for p, label in COMPANIES.items()])
    write_reports(rows, root)
    write_download_page(rows, root)
    write_updates(rows, root)
    from archive.model_reports import render as render_reports
    render_reports(records, root)


def write_reports(rows, root):
    for kind, heading in [('coverage', 'Archive coverage'), ('summaries', 'Summary coverage')]:
        lines = [f'# {heading}', '', f'[Home](../README.en.md) · [Chinese page]({kind}.md)', '',
                 f'**{len(rows):,} archived blog posts**.', '',
                 '| Company | Blog posts | English summaries | Chinese summaries |', '| :--- | ---: | ---: | ---: |']
        for p, label in COMPANIES.items():
            items = [r for r in rows if r['publisher'] == p]
            lines.append(f'| [{label}](../indexes/en/{p}/README.md) | {len(items):,} | {sum(bool(r["english_summary"]) for r in items):,} | {sum(bool(r["summary_path"]) for r in items):,} |')
        if kind == 'summaries':
            lines += ['', 'English and Chinese summaries cover the same content: a summary, practical use, and evidence and limitations.', '',
                      '| Topic | Blog posts | English summaries | Chinese summaries |', '| :--- | ---: | ---: | ---: |']
            for t, label in TOPICS.items():
                items = [r for r in rows if t in r['tags']]
                lines.append(f'| {label} | {len(items):,} | {sum(bool(r["english_summary"]) for r in items):,} | {sum(bool(r["summary_path"]) for r in items):,} |')
            lines += ['', 'A blog post may appear in more than one topic.']
        lines += ['', '[Browse blog posts](../indexes/en/all.md) · [Update log](../digests/en/README.md)']
        save(root / f'reports/{kind}.en.md', lines)


def write_download_page(rows, root):
    public = root / 'indexes/public'
    public.mkdir(parents=True, exist_ok=True)
    articles = [{k: r.get(k) for k in ('article_id', 'publisher', 'title', 'original_title', 'published_at', 'tags', 'path', 'source_url')} for r in rows]
    summaries = []
    for row in rows:
        if not row['english_summary']:
            continue
        item = row['english_summary']
        summaries.append(dict(article_id=row['article_id'], publisher=row['publisher'], title_en=item['title_en'],
            original_title=row['original_title'], published_at=row['published_at'], tags=row['tags'], path=row['path'],
            source_url=row['source_url'], summary_markdown=f'# {item["title_en"]}\n\n{item["summary"]}\n\n## Practical use\n\n{item["value"]}\n\n## Evidence and limitations\n\n{item["limitations"]}'))
    datasets = [('articles', 'Blog index', articles)] + [
        (p, f'{label} English summaries', [r for r in summaries if r['publisher'] == p]) for p, label in COMPANIES.items()]
    lines = ['# Download data', '', '[Home](../README.en.md) · [Chinese page](data.md)', '',
             'JSONL files contain one blog post per line. For reading online, use the [blog indexes](en/all.md).', '',
             'English titles and summaries, with original titles and source URLs.', '',
             '| Dataset | Entries | Download |', '| :--- | ---: | :--- |']
    for key, label, items in datasets:
        (public / f'{key}.en.jsonl').write_text(''.join(json.dumps(item, ensure_ascii=False) + '\n' for item in items))
        lines.append(f'| [{label}](#{key}) | {len(items):,} | [Download JSONL](public/{key}.en.jsonl?raw=1) |')
    for key, label, _ in datasets:
        lines += ['', f'<a id="{key}"></a>', '', f'## {label}', '',
                  'Fields: company, title, original title, publication date, topics, source URL, and reading-page path.' if key == 'articles' else
                  'Fields: company, English title, original title, publication date, topics, reading-page path, source URL, and English summary.', '',
                  f'[Download {label}](public/{key}.en.jsonl?raw=1)']
    lines += ['', '<a id="reports"></a>', '', '## Technical reports & model cards', '',
              'Fields: company, report type, title, date, topics, PDF path, and file checksum.', '',
              '[Download report index](public/model-reports.jsonl?raw=1) · [OpenAI reports](en/openai/reports.md) · [Anthropic reports](en/anthropic/reports.md) · [Google reports](en/google/reports.md)']
    save(root / 'indexes/data.en.md', ['# Browse blogs', '', '[Browse by company](en/all.md) · [中文](zh/all.md)'])


def write_updates(rows, root):
    by_id = {r['article_id']: r for r in rows}
    folder = root / 'digests/en'
    lines = ['# Update log', '', '[Home](../../README.en.md) · [Chinese page](../README.md)', '',
             'Archive updates list newly collected and revised blog posts. Dates in blog lists are original publication dates.', '',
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
                       f'[{label} blogs]({relative(f"indexes/en/{publisher}/README.md", page, root)})', '',
                       'English summaries and archived originals. Chinese summaries are linked separately.', '']
            company_counts = {}
            for kind, heading in [('new', 'Newly archived'), ('updated', 'Revised blog posts')]:
                items = [by_id[i] for i in data[kind] if i in by_id and by_id[i]['publisher'] == publisher]
                company_counts[kind] = len(items)
                content += [f'## {heading} · {len(items):,}', '']
                content += folded_months(items, company_page, root, language='en')
            save(company_page, content)
            daily.append(f'| [{label}]({company_page.name}) | {company_counts["new"]:,} | {company_counts["updated"]:,} |')
        save(page, daily)
    lines += ['', '## Daily briefs (Chinese)', '',
              'Daily briefs are currently written in Chinese.', '', '| OpenAI | Anthropic |', '| :--- | :--- |']
    groups = [sorted((root / 'digests/curated' / p).glob('*.md'), reverse=True) for p in ('openai', 'anthropic')]
    for i in range(max(map(len, groups), default=0)):
        cells = [f'[{group[i].stem.replace("-imported", "")} (Chinese)]({relative(group[i].relative_to(root).as_posix(), folder / "README.md", root)})'
                 if i < len(group) else '—' for group in groups]
        lines.append('| ' + ' | '.join(cells) + ' |')
    save(folder / 'README.md', lines)
