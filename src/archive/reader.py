"""Small Markdown components for public reading pages."""
from html import escape
import posixpath
import re


def link_text(value):
    value = escape(value).replace('|', '&#124;').replace('\n', ' ')
    return re.sub(r'([\\\[\]*_`])', r'\\\1', value)


def table(rows, page, root, short_date=False):
    lines = ['| 日期 | 文章 | 原&#8288;文 |', '| :--- | :--- | :---: |']
    for row in rows:
        title = link_text(row['title_zh'])
        source = row.get('source_url', '').replace('(', '%28').replace(')', '%29')
        target = posixpath.relpath(row['path'], page.parent.relative_to(root).as_posix()) if row.get('path') else source
        date = row.get('published_at') or '—'
        if short_date and row.get('published_at'):
            date = date[5:]
        date = date.replace('-', '&#8209;')
        original = f'[↗]({source})' if source else '—'
        lines.append(f'| {date} | [{title}]({target}) | {original} |')
    return lines


def folded_months(rows, page, root, short_date=False):
    months = {}
    for row in sorted(rows, key=lambda r: (r.get('published_at') or '', r['article_id']), reverse=True):
        month = row['published_at'][:7] if row.get('published_at') else '未标注日期'
        months.setdefault(month, []).append(row)
    lines = []
    for month, articles in months.items():
        label = month[5:] + ' 月' if short_date and month != '未标注日期' else month
        for start in range(0, len(articles), 25):
            chunk = articles[start:start + 25]
            name = f'{label}（{start + 1}–{start + len(chunk)} / {len(articles)}）' if len(articles) > 25 else label
            lines += ['<details>', f'<summary><strong>{name}</strong> · {len(chunk)} 篇</summary>', '']
            lines += table(chunk, page, root, short_date)
            lines += ['', '</details>', '']
    return lines or ['暂无文章。', '']


def reading_row(rec, root, use_summary=True):
    page = root / rec.get('path', '') / 'README.md'
    readable = use_summary and page.is_file()
    title = rec.get('title') or rec['url']
    if readable:
        title = page.read_text().splitlines()[0].removeprefix('# ')
    return dict(article_id=rec['id'], title_zh=title, published_at=rec.get('published_at'),
                source_url=rec.get('canonical_url') or rec['url'],
                path=page.relative_to(root).as_posix() if readable else None)
