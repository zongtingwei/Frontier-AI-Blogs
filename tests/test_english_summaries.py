import json
from pathlib import Path

import pytest

from archive.english_summaries import content_hash, current, prepare, save, validate, read_english


def article(tmp_path):
    body = 'This article describes a controlled evaluation of an AI assistant.'
    folder = tmp_path / 'articles/openai/2026/sample'
    folder.mkdir(parents=True)
    rec = dict(id='sample', publisher='openai', status='archived', title='An AI evaluation',
               published_at='2026-01-01', tags=['llm'], path=folder.relative_to(tmp_path).as_posix(),
               content_hash=content_hash(body), url='https://example.com/article')
    (folder / 'original.md').write_text('# An AI evaluation\n\nSource: https://example.com/article\n\n' + body + '\n')
    (folder / 'summary.zh.md').write_text('---\nsource_content_hash: ' + rec['content_hash'] + '\n---\n\n# 模型评测\n\n中文摘要。\n')
    (folder / 'README.md').write_text('# 模型评测\n')
    (tmp_path / 'state').mkdir()
    (tmp_path / 'state/catalog.json').write_text(json.dumps({'sample':rec}))
    item = dict(article_id='sample', title_en='An AI evaluation',
                summary='The article describes a controlled evaluation of an AI assistant, including the evaluation method and reported results.',
                value='The evaluation method can inform comparable experiments.',
                limitations='The findings apply only to the evaluated setting.')
    return rec, item


def test_translation_is_invalidated_by_either_source_or_chinese_revision(tmp_path):
    rec, item = article(tmp_path)
    data = prepare(rec, tmp_path)
    save(item, rec, data, 'test-model', tmp_path)
    assert current(rec, tmp_path)
    path = tmp_path / rec['path'] / 'summary.zh.md'
    path.write_text(path.read_text().replace('中文摘要。', '修订后的中文摘要。'))
    assert not current(rec, tmp_path)
    with pytest.raises(ValueError, match='Chinese summary changed'):
        save(item, rec, data, 'test-model', tmp_path)
    save(item, rec, prepare(rec, tmp_path), 'test-model', tmp_path)
    assert not current({**rec, 'content_hash':'different'}, tmp_path)


def test_translation_cannot_attach_to_changed_original_file(tmp_path):
    rec, item = article(tmp_path)
    data = prepare(rec, tmp_path)
    (tmp_path / rec['path'] / 'original.md').write_text('# title\n\nSource: url\n\nDifferent body\n')
    with pytest.raises(ValueError, match='Original file hash mismatch'):
        save(item, rec, data, 'test-model', tmp_path)


def test_english_reading_flow_and_downloads_use_summary_not_original(tmp_path, monkeypatch):
    from archive.english import write_english_pages
    import archive.pipeline as pipeline
    monkeypatch.setattr(pipeline, 'ROOT', tmp_path)
    rec, item = article(tmp_path)
    save(item, rec, prepare(rec, tmp_path), 'test-model', tmp_path)
    assert read_english(tmp_path / rec['path'] / 'summary.en.md')[1] == item
    write_english_pages({'sample':rec}, tmp_path)
    index = (tmp_path / 'indexes/en/openai/all.md').read_text()
    assert '[An AI evaluation](../../../articles/openai/2026/sample/README.en.md)' in index
    page = (tmp_path / rec['path'] / 'README.en.md').read_text()
    assert not page.startswith('---') and 'test-model' not in page
    assert all(label in page for label in ['## Practical use', '## Evidence and limitations', '[Chinese summary]', '[Archived original]'])
    rows = [json.loads(line) for line in (tmp_path / 'indexes/public/openai.en.jsonl').read_text().splitlines()]
    assert len(rows) == 1 and rows[0]['path'].endswith('/README.en.md')
    assert item['summary'] in rows[0]['summary_markdown']
    assert not set(rows[0]) & {'source_summary_hash', 'model', 'source_content_hash', 'generated_at'}


def test_rejects_chinese_fields_and_placeholder_output(tmp_path):
    rec, item = article(tmp_path)
    assert not validate(item, rec)
    assert validate({**item, 'summary':'这仍然是中文摘要。'}, rec)
    assert validate({**item, 'summary':'TODO'}, rec)
    assert validate({**item, 'article_id':'other'}, rec)
    assert not validate({**item, 'title_en':'#Exploration: Count-based exploration'}, rec)
    assert not validate({**item, 'title_en':'ChatGPT'}, rec)
    assert not validate({**item, 'limitations':
        'The blog reflects Anthropic\'s position as an AI company, rather than an independent assessment.'}, rec)
    assert validate({**item, 'limitations':
        'As an AI assistant, I cannot translate this source.'}, rec)


def test_alignment_review_is_bound_to_both_language_versions(tmp_path):
    from archive.english_review import snapshot, mark_review, reviewed
    rec, item = article(tmp_path)
    save(item, rec, prepare(rec, tmp_path), 'translation-model', tmp_path)
    inspected = snapshot(rec, tmp_path)
    mark_review(rec, inspected, 'review-model', tmp_path)
    assert reviewed(rec, tmp_path)
    changed = {**item, 'value':'The approach can inform controlled evaluation and deployment experiments.'}
    save(changed, rec, prepare(rec, tmp_path), 'translation-model', tmp_path)
    assert not reviewed(rec, tmp_path)
    with pytest.raises(ValueError, match='changed during review'):
        mark_review(rec, inspected, 'review-model', tmp_path)


def test_alignment_reviewer_never_marks_flagged_translation_as_passed(tmp_path, monkeypatch):
    import archive.english_review as review
    rec, item = article(tmp_path)
    save(item, rec, prepare(rec, tmp_path), 'translation-model', tmp_path)
    class Response:
        status_code = 200
        def json(self):
            return {'choices':[{'finish_reason':'stop','message':{'content':json.dumps({'reviews':[
                {'article_id':'sample','faithful':False,'issues':['The English describes another article.']}]})}}]}
    monkeypatch.setattr(review.requests, 'post', lambda *a, **k:Response())
    result = review.review_batch([rec], 'test-key', 'review-model', tmp_path)
    assert result['passed'] == 0 and result['flagged'][0]['article_id'] == rec['id']
    assert not review.reviewed(rec, tmp_path)


def test_another_pass_does_not_clear_an_unresolved_factual_finding(tmp_path):
    import archive.english_review as review
    rec, item = article(tmp_path)
    save(item, rec, prepare(rec, tmp_path), 'translation-model', tmp_path)
    inspected = review.snapshot(rec, tmp_path)
    review.mark_review(rec, inspected, 'review-model', tmp_path)
    queue = tmp_path / '.cache/english-review/flagged.json'
    queue.parent.mkdir(parents=True)
    queue.write_text(json.dumps({'sample':{'issues':['Check attribution.'], 'input_hash':review.fingerprint(inspected)}}))
    assert review.status({'sample':rec}, tmp_path) == {'total':1,'reviewed':0,'remaining':1,'flagged':1}
