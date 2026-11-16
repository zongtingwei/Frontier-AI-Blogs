"""Refresh homepage counts without replacing the reader-facing design."""
import re
from datetime import datetime
from zoneinfo import ZoneInfo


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
