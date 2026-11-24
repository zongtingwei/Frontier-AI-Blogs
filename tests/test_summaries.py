import pytest

from archive.summaries import validate_summary, pack, eligible


def sample():
    rec = {'id':'a', 'word_count':100}
    item = dict(article_id='a', title_zh='模型评测方法',
                summary='博客介绍模型评测的方法和结果，并说明测试场景与样本范围。研究团队讨论了结果的适用边界，不能直接推广到所有实际任务。',
                value='可用于参考任务评测与实验设计。', limitations='博客结果来自特定测试，仍需要独立复核。',
                source_anchor='We evaluate the model using a collection of carefully reviewed tasks')
    return rec,item


def test_grounding_anchor_must_exist_in_original():
    rec,item=sample()
    assert validate_summary(item,rec,'We evaluate the model using a collection of carefully reviewed tasks.') == []
    assert 'source anchor not found verbatim in original' in validate_summary(item,rec,'An unrelated document.')


def test_wrong_article_or_placeholder_rejected():
    rec,item=sample();item['article_id']='wrong'
    assert 'article ID mismatch' in validate_summary(item,rec,item['source_anchor'])
    item['summary']='TODO'
    assert any('placeholder' in x for x in validate_summary(item,rec,item['source_anchor']))


def test_priority_topics_precede_other_content(monkeypatch):
    import archive.summaries as s
    monkeypatch.setattr(s,'summary_current',lambda r:False)
    records={k:dict(id=k,status='archived',tags=tags,published_at='2026-11-13') for k,tags in [('other',[]),('bio',['life-sciences']),('llm',['llm']),('work',['productivity'])]}
    assert [r['id'] for r in eligible(records)] == ['bio','llm','work','other']


def test_packing_preserves_long_original_in_single_batch(monkeypatch):
    import archive.summaries as s
    monkeypatch.setattr(s,'original',lambda r:r['text'])
    rows=[{'id':'a','text':'a'*100},{'id':'b','text':'b'*5}]
    result=pack(rows,max_articles=12,max_chars=20)
    assert result == [[rows[0]],[rows[1]]]


def test_rejected_cache_is_not_reused(tmp_path, monkeypatch):
    import json
    import archive.summaries as s
    rec, item = sample()
    monkeypatch.setattr(s, 'original', lambda r:item['source_anchor'])
    path = tmp_path / 'result.json'
    path.write_text(json.dumps({'summaries':[item]}))
    assert s.cached_result_valid(path, [rec])
    path.write_text(json.dumps({'summaries':[item, item]}))
    assert not s.cached_result_valid(path, [rec])
    item['summary'] = 'TODO'
    path.write_text(json.dumps({'summaries':[item]}))
    assert not s.cached_result_valid(path, [rec])


@pytest.mark.parametrize('anchor', [
    'We evaluate the model using a collection of carefully reviewed tasks',
    'Several modalities---and combinations thereof---share a unified vector space',
])
def test_saved_summary_fields_round_trip(tmp_path, anchor):
    import yaml
    from archive.english_summaries import chinese_content
    from archive.site_export import chinese_item
    from archive.summaries import read_summary
    rec, item = sample()
    rec['path'] = '.'
    item['source_anchor'] = anchor
    path = tmp_path / 'summary.zh.md'
    header = dict(article_id=rec['id'], source_anchor=item['source_anchor'])
    path.write_text('---\n' + yaml.safe_dump(header) + '---\n\n# ' + item['title_zh'] + '\n\n' +
                    item['summary'] + '\n\n**阅读价值：**' + item['value'] +
                    '\n\n**证据与限制：**' + item['limitations'] + '\n\n[原文](https://example.com)\n')
    assert read_summary(path) == (header, item)
    parsed_header, body = chinese_content(rec, tmp_path)
    assert parsed_header == header
    assert body.startswith(f"# {item['title_zh']}\n")
    assert chinese_item(path)['title_zh'] == item['title_zh']


def test_429_stops_queue_without_requiring_quota_wording():
    from archive.summaries import access_limited
    assert access_limited('exceeded retry limit, last status: 429 Too Many Requests')
    assert access_limited('Usage limit reached; try again later')
    assert not access_limited('CLI timeout after 900 seconds')


def test_section_based_summary_still_receives_anchor_validation(tmp_path, monkeypatch):
    import yaml
    import pytest
    import archive.summaries as s
    rec, item = sample()
    rec.update(status='archived', path='article')
    folder = tmp_path / 'article'; folder.mkdir()
    header = dict(article_id='a', method='codex_reading_sections', source_anchor='Unrelated words that never occur within the provided source')
    body = ('# ' + item['title_zh'] + '\n\n' + item['summary'] + '\n\n**阅读价值：**' + item['value'] +
            '\n\n**证据与限制：**' + item['limitations'] + '\n\n[原文](https://example.com)\n')
    (folder / 'summary.zh.md').write_text('---\n' + yaml.safe_dump(header) + '---\n\n' + body)
    monkeypatch.setattr(s, 'ROOT', tmp_path)
    monkeypatch.setattr(s, 'read_json', lambda *args:{'a':rec})
    monkeypatch.setattr(s, 'summary_current', lambda r:True)
    monkeypatch.setattr(s, 'original', lambda r:item['source_anchor'])
    with pytest.raises(ValueError, match='1 invalid summaries'):
        s.verify()


def test_reading_indexes_separate_publishers_and_resolve_nested_links(tmp_path, monkeypatch):
    import json
    import re
    import archive.summaries as s
    monkeypatch.setattr(s, 'ROOT', tmp_path)
    (tmp_path / 'README.md').write_text('# Archive')
    (tmp_path / 'indexes').mkdir()
    (tmp_path / 'indexes/data.md').write_text('# Downloads')
    rows = []
    for rid, publisher, date in [('a','openai','2025-01-01'), ('b','anthropic','2026-01-01'),
                                 ('c','openai',None), ('d','openai','2026-02-01')]:
        path = f'articles/{publisher}/{rid}/summary.zh.md'
        target = tmp_path / path; target.parent.mkdir(parents=True, exist_ok=True); target.write_text(rid)
        rows.append(dict(article_id=rid, publisher=publisher, published_at=date, path=path,
                         title_zh='博客 '+rid, tags=['llm']))
    s.write_reading_indexes(rows)
    for publisher, expected in [('openai', {'a','c','d'}), ('anthropic', {'b'})]:
        folder = tmp_path / 'indexes/zh' / publisher
        data = [json.loads(line) for line in (folder/'summaries.jsonl').read_text().splitlines()]
        assert {r['article_id'] for r in data} == expected
        links = re.findall(r'\]\(([^)]+summary\.zh\.md)\)', (folder/'all.md').read_text())
        assert {((folder/link).resolve().parent.name) for link in links} == expected
    page = (tmp_path/'indexes/zh/openai/all.md').read_text()
    assert page.index('## 2026') < page.index('## 2025') < page.index('## 未标注日期')
    assert '../../articles/' not in (tmp_path/'indexes/zh/all.md').read_text()
    for page in (tmp_path/'indexes/zh').rglob('*.md'):
        for target in re.findall(r'\]\(([^)]+)\)', page.read_text()):
            if not target.startswith('#'):
                assert (page.parent/target.split('#')[0]).exists(), (page, target)


def test_year_topics_keep_overlaps_other_articles_and_bounded_tables(tmp_path, monkeypatch):
    import re
    import archive.summaries as s
    monkeypatch.setattr(s, 'ROOT', tmp_path)
    rows = [dict(article_id=f'a{i:02}', publisher='openai', published_at='2026-03-01',
                 title_zh='测试 | 标题 [附录]', path=f'articles/a{i:02}/summary.zh.md',
                 source_url='https://example.org/article(test)', tags=['llm']) for i in range(28)]
    rows[0]['tags'] = ['llm', 'life-sciences']
    rows += [dict(article_id='other', publisher='openai', published_at='2026-04-02',
                  title_zh='其他博客', path='articles/other/summary.zh.md', tags=[])]
    page = tmp_path / 'indexes/zh/openai/by-year/2026.md'
    s.write_year_index(page, 'OpenAI · 2026', rows, '')
    text = page.read_text()
    sections = dict(re.findall(r'<a id="(llm|productivity|life-sciences|other)"></a>(.*?)(?=<a id=|\Z)', text, re.S))
    assert 'a00/summary.zh.md' in sections['llm'] and 'a00/summary.zh.md' in sections['life-sciences']
    assert 'other/summary.zh.md' in sections['other'] and 'other/summary.zh.md' not in sections['llm']
    assert '暂无博客' in sections['productivity']
    assert '**29 篇博客**' in text
    assert '&#124;' in text and '\\[附录\\]' in text
    assert 'article%28test%29' in text
    assert '<details open' not in text
    for block in re.findall(r'<details>(.*?)</details>', text, re.S):
        assert 1 <= block.count('/summary.zh.md') <= 25
    assert set(re.findall(r'articles/(.*?)/summary.zh.md', text)) == {r['article_id'] for r in rows}
    rows[0]['published_at'] = None
    s.write_year_index(page, '未标注日期', rows[:1], '')
    assert '未标注日期</strong>' in page.read_text()
    assert '| — |' in page.read_text()


def test_report_builds_reader_pages_and_public_downloads(tmp_path, monkeypatch):
    import json
    import yaml
    import archive.summaries as s
    import archive.pipeline as p
    monkeypatch.setattr(s, 'ROOT', tmp_path)
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    folder = tmp_path / 'articles/openai/2026/a'
    folder.mkdir(parents=True)
    rec = dict(id='a', source='openai', publisher='openai', status='archived',
               title='Research', published_at='2026-01-01', path='articles/openai/2026/a',
               url='https://example.org/a', canonical_url='https://example.org/a',
               tags=['llm'], content_hash='hash', last_error='secret diagnostic')
    header = dict(article_id='a', source_content_hash='hash', generator='local CLI', batch_id='private-run')
    body = '# 研究摘要\n\n结果和具体限制。\n\n[原文](https://example.org/a)\n'
    original = '---\n' + yaml.safe_dump(header) + '---\n\n' + body
    (folder / 'summary.zh.md').write_text(original)
    p.write_json(tmp_path / 'state/catalog.json', {'a':rec})
    s.report()
    reader = (folder / 'README.md').read_text()
    assert reader.startswith('# 研究摘要\n') and '结果和具体限制。' in reader
    assert 'hash' not in reader and 'private-run' not in reader and 'CLI' not in reader
    assert (folder / 'summary.zh.md').read_text() == original
    index = (tmp_path / 'indexes/zh/openai/all.md').read_text()
    assert 'articles/openai/2026/a/README.md' in index and '<details>' in index
    assert 'summary.zh.md' not in index
    download = json.loads((tmp_path / 'indexes/public/openai.jsonl').read_text())
    assert 'content_hash' not in download and download['summary_markdown'] == body.strip()
    assert download['path'].endswith('/README.md')
    assert (tmp_path / 'digests/README.md').exists()
    assert (tmp_path / 'indexes/zh/openai/by-year/README.md').exists()
    assert 'summary-validation.json' not in (tmp_path / 'reports/summaries.md').read_text()
