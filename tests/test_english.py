import json
import re
from pathlib import Path

from archive.english import write_english_pages
from archive.reader import folded_months


def test_english_readme_does_not_send_readers_to_chinese_navigation():
    root = Path(__file__).resolve().parents[1]
    text = (root / 'README.en.md').read_text()
    targets = re.findall(r'href="([^"]+)"', text) + re.findall(r'\]\(([^)]+)\)', text)
    for target in targets:
        if target.startswith(('https:', '#')) or target == 'README.md':
            continue
        assert target.startswith(('indexes/en/', 'digests/en/')) or '.en.md' in target, target


def test_english_pages_keep_original_titles_and_mark_chinese_content(tmp_path, monkeypatch):
    import archive.pipeline as pipeline
    monkeypatch.setattr(pipeline, 'ROOT', tmp_path)
    records = {}
    for rid, date, current in [('current', '2026-11-13', True), ('stale', None, False)]:
        folder = tmp_path / 'articles/openai' / rid
        folder.mkdir(parents=True)
        (folder / 'original.md').write_text(f'# Original {rid}\n\nEnglish article body.\n')
        (folder / 'README.md').write_text('# 中文摘要\n')
        (folder / 'summary.zh.md').write_text(f'---\nsource_content_hash: {"new" if current else "old"}\n---\n')
        records[rid] = dict(id=rid, publisher='openai', status='archived', title=f'Original {rid}',
                            published_at=date, path=folder.relative_to(tmp_path).as_posix(),
                            content_hash='new', url=f'https://example.com/{rid}', tags=['llm', 'productivity'])
    records['pending'] = dict(id='pending', publisher='anthropic', status='pending', title='Not available')
    digest = tmp_path / 'digests/2026/11/13.json'
    digest.parent.mkdir(parents=True)
    digest.write_text(json.dumps(dict(date='2026-11-13', new=['current', 'pending'], updated=['stale'])))
    brief = tmp_path / 'digests/curated/openai/2026-11-13.md'
    brief.parent.mkdir(parents=True)
    brief.write_text('# 中文日报\n')

    write_english_pages(records, tmp_path)
    index = (tmp_path / 'indexes/en/openai/all.md').read_text()
    assert '[Original current](../../../articles/openai/current/original.md)' in index
    assert '[Chinese](../../../articles/openai/current/README.md)' in index
    assert 'articles/openai/stale/README.md' not in index
    assert 'Not available' not in index and '中文摘要' not in index
    assert '#undated' in index and '## Undated' in index
    annual = (tmp_path / 'indexes/en/openai/by-year/2026.md').read_text()
    assert '#llm' in annual and '#productivity' in annual and '#life-sciences' in annual
    assert annual.count('[Original current]') == 2
    assert 'README.en.md' in (tmp_path / 'indexes/en/openai/README.md').read_text()
    updates = (tmp_path / 'digests/en/README.md').read_text()
    assert 'Daily briefs (Chinese)' in updates and '(Chinese)](../curated/' in updates
    updated = (tmp_path / 'digests/en/2026/11/13-openai.md').read_text()
    assert '[Original stale]' in updated and 'stale/README.md' not in updated
    assert '| [OpenAI](../indexes/en/openai/README.md) | 2 | 0 | 1 |' in (tmp_path / 'reports/summaries.en.md').read_text()
    assert 'Browse by company' in (tmp_path / 'indexes/data.en.md').read_text()
    assert 'Download' not in (tmp_path / 'indexes/data.en.md').read_text()


def test_english_month_tables_are_bounded_and_escape_titles(tmp_path):
    page = tmp_path / 'indexes/en/all.md'
    rows = [dict(article_id=str(i), title='A | [model]', published_at=None,
                 source_url='https://example.com/article', path=None) for i in range(26)]
    text = '\n'.join(folded_months(rows, page, tmp_path, language='en'))
    assert 'Undated (1–25 / 26)' in text and 'Undated (26–26 / 26)' in text
    assert '25 blog posts</summary>' in text and '1 blog post</summary>' in text
    assert 'A &#124; \\[model\\]' in text
    assert '暂无' not in text and '| Date | Blog post | Source | Chinese summary |' in text
