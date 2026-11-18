"""Refresh homepage counts without replacing the reader-facing design."""
import re
from html import escape
from datetime import datetime
from zoneinfo import ZoneInfo
from archive.publishers import LABELS, EN_LABELS

READING_SITE = 'https://frontier-ai-blogs-zongtingwei.confidentgerbil.chatgpt.site/'


def company_cards(counts, language):
    """GitHub-safe cards: square logo assets and identical block structure."""
    labels = LABELS if language == 'zh' else EN_LABELS
    read, years, unit = ('开始阅读', '按年份', '篇博客') if language == 'zh' else ('Read blogs', 'By year', 'blogs')
    # GitHub strips custom CSS; a transparent sizing image lets equal columns fill the README.
    lines = ['<!-- company-cards:start -->', '<table width="100%">']
    for offset in (0, 3):
        lines.append('<tr>')
        for publisher in list(labels)[offset:offset + 3]:
            name = escape(labels[publisher]).replace(' ', '&nbsp;')
            browse = f'{READING_SITE}#browse?publisher={publisher}'
            trends = f'{READING_SITE}#trends?publisher={publisher}'
            lines += ['<td width="33%" align="center" valign="top">',
                '<img src="assets/card-width.svg" width="1200" height="1" alt="" />',
                f'<p align="center"><img src="assets/logos/cards/{publisher}.svg" width="56" height="56" alt="{escape(labels[publisher])}" /></p>',
                f'<h3 align="center">{name}</h3>',
                f'<p align="center"><strong data-company="{publisher}">{counts[publisher]:,} {unit}</strong></p>',
                f'<p align="center"><a href="{browse}">{read.replace(" ", "&nbsp;")}&nbsp;→</a>&nbsp;·&nbsp;<a href="{trends}">{years.replace(" ", "&nbsp;")}</a></p>',
                '</td>']
        lines.append('</tr>')
    return '\n'.join(lines + ['</table>', '<!-- company-cards:end -->'])


def refresh(records, root):
    rows = [r for r in records.values() if r['status'] == 'archived' and r.get('kind') != 'model_report']
    counts = {p: sum(r['publisher'] == p for r in rows) for p in ('openai', 'anthropic','google','qwen','tencent','bytedance')}
    total = f'{len(rows):,}'
    day = datetime.now(ZoneInfo('Asia/Shanghai'))
    for name, language in [('README.md', 'zh'), ('README.en.md', 'en')]:
        page = root / name
        if not page.exists():
            continue
        text = page.read_text()
        text = re.sub(r'<!-- company-cards:start -->.*?<!-- company-cards:end -->',
                      lambda _: company_cards(counts, language), text, flags=re.S)
        text = re.sub(r'(?<=/badge/BLOGS-)[0-9%Cc,]+(?=-)', total.replace(',', '%2C'), text)
        text = re.sub(r'alt="[\d,]+ archived blog posts"', f'alt="{total} archived blog posts"', text)
        i = iter([f'{counts[p]:,}' for p in ('openai', 'anthropic')])
        text = re.sub(r'(?<=<p><strong>)[\d,]+(?= (?:篇博客|blog posts))', lambda _: next(i), text)
        def topic_count(match):
            publisher, topic = match.group(2), match.group(3)
            count = sum(r['publisher'] == publisher and topic in r.get('tags', []) for r in rows)
            return f'[{count:,} →]({match.group(1)})'
        text = re.sub(r'\[[\d,]+ →\]\((indexes/(?:zh|en)/(openai|anthropic)/(llm|productivity|life-sciences)\.md)\)', topic_count, text)
        text = re.sub(r'(<strong data-company="([^"]+)">)[\d,]+', lambda m:m[1]+f'{counts.get(m[2],0):,}', text)
        # Counts refer to archived blog posts; summary coverage remains in its own report.
        line = (f'截至 {day.year} 年 {day.month} 月 {day.day} 日 · 共 {total} 篇博客' if language == 'zh'
                else f'As of {day.strftime("%B")} {day.day}, {day.year} · {total} archived blog posts')
        text = re.sub(r'(?<=<sub>)(?:截至|As of)[^<]+(?=</sub>)', line, text)
        page.write_text(text)
