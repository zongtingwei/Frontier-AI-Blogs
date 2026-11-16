import hashlib
from pathlib import Path
from archive import history_enrich as h, summaries as zh, english_summaries as en


def test_independent_rejection_is_not_saved_and_retry_receives_corrections(tmp_path,monkeypatch):
    body='We evaluate the model using a collection of carefully reviewed tasks. These controlled tests do not establish performance in every possible real world setting.'
    rec=dict(id='one',content_hash=hashlib.sha256(body.encode()).hexdigest(),path='articles/one',word_count=30)
    folder=tmp_path/rec['path'];folder.mkdir(parents=True);(folder/'original.md').write_text(body)
    (tmp_path/'config').mkdir();(tmp_path/'config/summary-prompt.txt').write_text(Path('config/summary-prompt.txt').read_text())
    monkeypatch.setattr(h,'ROOT',tmp_path);monkeypatch.setattr(zh,'ROOT',tmp_path)
    item=dict(zh=dict(article_id='one',title_zh='模型评测',summary='博客介绍模型的评测方法与测试范围。结果仅来自受控测试，不能推广到所有真实场景。',value='可作为设计模型评测的参考。',limitations='测试未覆盖所有真实使用场景。',source_anchor='We evaluate the model using a collection of carefully reviewed tasks'),
              en=dict(article_id='one',title_en='Model evaluation',summary='The blog describes model evaluation methods and test settings. The results do not establish performance in all real world scenarios.',value='This can inform model evaluation design.',limitations='The tests do not cover every real world setting.'))
    saved=[];calls=[];allow=False
    def request(prompt,payload,key):
        calls.append((prompt,payload))
        if prompt==h.AUDIT:return dict(reviews=[dict(article_id='one',faithful=allow,issues=[] if allow else ['Preserve the controlled-test qualification.'])],_model='reviewer')
        return dict(summaries=[item],_model='generator')
    monkeypatch.setattr(h,'request',request)
    monkeypatch.setattr(zh,'save_summary',lambda *a,**k:saved.append(k))
    monkeypatch.setattr(en,'save',lambda *a,**k:None);monkeypatch.setattr(en,'prepare',lambda *a,**k:{})
    monkeypatch.setattr(h.review,'mark_review',lambda *a,**k:None);monkeypatch.setattr(h.review,'snapshot',lambda *a,**k:{})
    assert h.process([rec],'test')==0 and not saved
    allow=True
    assert h.process([rec],'test')==1
    assert calls[2][1][0]['corrections_required']==['Preserve the controlled-test qualification.']
    assert saved[0]['source_review']['model']=='reviewer'
    assert saved[0]['generator']=='generator'
