import copy
import json
from pathlib import Path
from unittest.mock import Mock

from archive import classification as c
from archive.pipeline import fetch_article, write_json
from test_daily import fixture_archive, fake_api


def test_label_evidence_and_ids_are_strict():
    rec = {'id':'veteran'}
    text = 'A veteran formerly worked in healthcare. Now she uses AI for resumes and interview preparation.'
    item = dict(article_id='veteran', tags=['productivity'], evidence={'productivity':'uses AI for resumes and interview preparation'}, reason='Career-transition workflows are the substantive topic.')
    assert c.valid(item, rec, text)
    assert not c.valid({**item, 'article_id':'other'}, rec, text)
    assert not c.valid({**item, 'tags':['productivity','productivity']}, rec, text)
    assert not c.valid({**item, 'evidence':{'productivity':'An invented quotation from another page.'}}, rec, text)
    assert c.valid(dict(article_id='veteran', tags=[], evidence={}, reason='Corporate announcement without substantive focus topics.'), rec, text)


def test_versioned_classification_and_retries_do_not_relabel_current_articles(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    calls = []
    monkeypatch.setenv('GLM_API_KEY','test-key')
    monkeypatch.setattr(c.requests, 'post', fake_api(calls))
    result = c.complete(workers=2, root=tmp_path)
    assert result['pending'] == 0 and len(calls) == 4
    c.complete(workers=2, root=tmp_path)
    assert len(calls) == 4
    current = json.loads((tmp_path / 'state/catalog.json').read_text())
    state = json.loads((tmp_path / 'state/classifications.json').read_text())
    for rid, rec in current.items():
        assert c.ready(rec, state[rid], tmp_path)
        assert json.loads((tmp_path / rec['path'] / 'metadata.json').read_text()) == rec
        assert not c.ready({**rec, 'tags':['life-sciences']}, state[rid], tmp_path)
    prompt = tmp_path / 'config/classification-prompt.txt'
    prompt.write_text(prompt.read_text() + '\nChanged category definition.\n')
    assert not c.current(current['openai-test'], state['openai-test'], tmp_path)


def test_fetch_never_publishes_incidental_healthcare_keyword_as_a_tag(monkeypatch):
    import archive.pipeline as p
    body = 'A veteran once worked in healthcare. Now she uses ChatGPT for resumes, interviews and preparing for civilian employment. The program offers training and access for people transitioning out of military service.'
    client = Mock()
    response = client.get.return_value
    response.status_code = 200; response.headers = {'Content-Type':'text/html'}
    response.url = 'https://openai.com/index/veterans'; response.text = 'html'
    monkeypatch.setattr(p, 'extract', lambda *a: dict(title='Veteran careers', description='Career preparation', body=body,
        canonical_url=response.url, published_at='2026-11-11', date_source='structured'))
    rec = dict(id='veteran', url=response.url, status='pending')
    result, _, event = fetch_article(rec, client, {'life-sciences':{'terms':['healthcare']}})
    assert event == 'new' and result['tags'] == []
    assert result['classification_method'] == 'pending_semantic_review'
    # A completed semantic label survives a later successful fetch of identical content.
    result.update(tags=['productivity'], tag_evidence={'productivity':'resumes, interviews and preparing for civilian employment'}, classification_method=c.METHOD)
    result['classification_input_hash'] = c.signature(result)
    updated, _, event = fetch_article(result, client, {'life-sciences':{'terms':['healthcare']}})
    assert event == 'unchanged' and updated['tags'] == ['productivity']
    assert updated['classification_method'] == c.METHOD


def test_invalid_member_does_not_discard_valid_classifications(tmp_path, monkeypatch):
    records = fixture_archive(tmp_path, monkeypatch)
    batch = list(records.values())
    items = [dict(article_id=r['id'], tags=['llm'], evidence={'llm':'We evaluate the model using a collection of carefully reviewed tasks'}, reason='The primary content is a model evaluation.') for r in batch]
    items[1]['evidence']['llm'] = 'Invented source evidence that does not occur in the article.'
    class Response:
        status_code = 200
        def json(self): return {'choices':[{'finish_reason':'stop','message':{'content':json.dumps({'articles':items})}}]}
    monkeypatch.setattr(c.requests, 'post', lambda *a, **k:Response())
    result = c.request_batch(batch, 'test-key', 'glm', tmp_path)
    assert set(result) == {batch[0]['id']}
    assert (tmp_path / '.cache/classification' / (c.signature(batch[0],tmp_path)+'.draft.json')).exists()
    assert not (tmp_path / '.cache/classification' / (c.signature(batch[1],tmp_path)+'.draft.json')).exists()


def test_validation_rejects_labels_that_disagree_with_reviewed_classification(tmp_path, monkeypatch):
    import pytest
    import archive.validate as validate
    fixture_archive(tmp_path, monkeypatch)
    monkeypatch.setenv('GLM_API_KEY','test-key')
    monkeypatch.setattr(c.requests,'post',fake_api([]))
    c.complete(workers=2,root=tmp_path)
    records=json.loads((tmp_path/'state/catalog.json').read_text())
    rec=records['openai-test']; rec['tags']=['life-sciences']
    write_json(tmp_path/'state/catalog.json',records)
    write_json(tmp_path/rec['path']/'metadata.json',rec)
    with pytest.raises(AssertionError,match='classification drift'):
        validate.main()


def test_evidence_matches_visible_text_across_source_links_and_typography():
    rec={'id':'test'}
    text='The agent learns by optimizing the game score using [PPO(opens in a new window)](https://example.com/ppo), with **careful evaluation**.'
    item=dict(article_id='test',tags=['llm'],evidence={'llm':'optimizing the game score using PPO, with careful evaluation'},reason='A test of citation rendering only; classification is separately reviewed.')
    assert c.valid(item,rec,text)
    item['evidence']['llm']='optimizing the clinical outcome using PPO, with careful evaluation'
    assert not c.valid(item,rec,text)


def test_source_checked_correction_is_not_overwritten_by_older_model_cache(tmp_path, monkeypatch):
    fixture_archive(tmp_path, monkeypatch)
    calls=[]
    monkeypatch.setenv('GLM_API_KEY','test-key')
    monkeypatch.setattr(c.requests,'post',fake_api(calls))
    c.complete(workers=2,root=tmp_path)
    path=tmp_path/'state/classifications.json'
    entries=json.loads(path.read_text())
    entries['openai-test']['result'].update(tags=[],evidence={},reason='A source-checked correction for this exact content version.')
    entries['openai-test']['model']='assistant_source_review'
    write_json(path,entries)
    c.complete(workers=2,root=tmp_path)
    assert len(calls)==4
    assert json.loads((tmp_path/'state/catalog.json').read_text())['openai-test']['tags']==[]


def test_pdf_mathematical_brackets_do_not_erase_exact_evidence():
    text='The parameter is x < 2.\nWe introduced an efficient approach for scaling influence functions to LLMs.\nThe score is y > 0.'
    item=dict(article_id='pdf',tags=['llm'],evidence={'llm':'We introduced an efficient approach for scaling influence functions to LLMs'},reason='The report develops a model analysis method.')
    assert c.valid(item,dict(id='pdf'),text)
    item['evidence']['llm']='The report establishes a clinically effective treatment.'
    assert not c.valid(item,dict(id='pdf'),text)


def test_report_topic_policy_invalidates_report_classifications_only(tmp_path, monkeypatch):
    records=fixture_archive(tmp_path,monkeypatch)
    blog=records['openai-test']
    report={**blog,'kind':'model_report'}
    before_blog=c.signature(blog,tmp_path)
    before_report=c.signature(report,tmp_path)
    policy=tmp_path/'config/report-topic-policy.txt'
    policy.write_text(policy.read_text()+'\nClarified biomedical scope.\n')
    assert c.signature(blog,tmp_path)==before_blog
    assert c.signature(report,tmp_path)!=before_report
    assert 'biosecurity/CBRN' in c.taxonomy(tmp_path,report=True)
    assert 'dedicated medical/life-science model' in c.taxonomy(tmp_path,report=True)
    assert 'Report-specific topic policy' not in c.taxonomy(tmp_path)
