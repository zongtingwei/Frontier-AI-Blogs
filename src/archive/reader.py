"""Small Markdown components for public reading pages."""
from html import escape
import posixpath
import re


def split_frontmatter(text):
    if not text.startswith('---\n'):
        raise ValueError('missing summary metadata')
    header, delimiter, body = text[4:].partition('\n---\n')
    if not delimiter:
        raise ValueError('missing closing summary metadata delimiter')
    return header, body


def link_text(value):
    value = escape(value).replace('|', '&#124;').replace('\n', ' ')
    return re.sub(r'([\\\[\]*_`])', r'\\\1', value)


def table(rows, page, root, short_date=False, language='zh'):
    english = language == 'en'
    lines = ['| Date | Blog post | Source | Chinese summary |' if english else '| 日期 | 博客 | 原&#8288;文 |',
             '| :--- | :--- | :---: | :---: |' if english else '| :--- | :--- | :---: |']
    for row in rows:
        title = link_text(row['title'] if english else row['title_zh'])
        source = row.get('source_url', '').replace('(', '%28').replace(')', '%29')
        target = posixpath.relpath(row['path'], page.parent.relative_to(root).as_posix()) if row.get('path') else source
        date = row.get('published_at') or '—'
        if short_date and row.get('published_at'):
            date = date[5:]
        date = date.replace('-', '&#8209;')
        original = f'[↗]({source})' if source else '—'
        line = f'| {date} | [{title}]({target}) | {original} |'
        if english:
            summary = row.get('summary_path')
            summary = posixpath.relpath(summary, page.parent.relative_to(root).as_posix()) if summary else None
            line += f' [Chinese]({summary}) |' if summary else ' — |'
        lines.append(line)
    return lines


def folded_months(rows, page, root, short_date=False, language='zh'):
    english = language == 'en'
    undated = 'Undated' if english else '未标注日期'
    months = {}
    for row in sorted(rows, key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True):
        month = row['published_at'][:7] if row.get('published_at') else undated
        months.setdefault(month, []).append(row)
    lines = []
    for month, articles in months.items():
        label = month[5:] + ' 月' if short_date and month != undated and not english else month
        for start in range(0, len(articles), 25):
            chunk = articles[start:start + 25]
            name = f'{label} ({start + 1}–{start + len(chunk)} / {len(articles)})' if len(articles) > 25 else label
            if not english and len(articles) > 25:
                name = f'{label}（{start + 1}–{start + len(chunk)} / {len(articles)}）'
            unit = ('blog post' if len(chunk) == 1 else 'blog posts') if english else '篇'
            lines += ['<details>', f'<summary><strong>{name}</strong> · {len(chunk)} {unit}</summary>', '']
            lines += table(chunk, page, root, short_date, language)
            lines += ['', '</details>', '']
    return lines or ['No blog posts.' if english else '暂无博客。', '']


def reading_row(rec, root, use_summary=True):
    page = root / rec.get('path', '') / 'README.md'
    readable = use_summary and page.is_file()
    title = rec.get('title') or rec['url']
    if readable:
        title = page.read_text().splitlines()[0].removeprefix('# ')
    return dict(article_id=rec['id'], title_zh=title, published_at=rec.get('published_at'),
                source_url=rec.get('canonical_url') or rec['url'],
                path=page.relative_to(root).as_posix() if readable else None)
