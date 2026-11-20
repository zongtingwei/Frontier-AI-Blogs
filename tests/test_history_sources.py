from archive.history_sources import inventory
from archive.pipeline import canonical
import pytest

class Response:
 def __init__(self,data):self.data=data
 def raise_for_status(self):pass
 def json(self):return self.data


def test_seed_paginates_server_cursor_and_merges_translations():
 class Client:
  calls=[]
  def get(self,url,headers=None):
   self.calls.append(url)
   i=2 if 'page_token=20' in url else 1
   return Response({'sub_article_list':[{'ArticleMeta':{'ArticleID':i,'StatusEn':2,'StatusZh':2,'PublishDate':1700000000000},'ArticleSubContentEn':{'Title':'English','TitleKey':str(i)},'ArticleSubContentZh':{'Title':'中文','TitleKey':str(i)}}], 'has_more':i==1,'next_page_token':'20'})
 c=Client();rows,errors=inventory({'adapter':'seed-history','host':'seed.bytedance.com'},c)
 assert not errors and len(rows)==2 and 'page_token=20' in c.calls[1]
 assert rows['https://seed.bytedance.com/en/blog/1']['aliases']==['https://seed.bytedance.com/zh/blog/1']


def test_workspace_uses_actual_batch_length_not_requested_limit(monkeypatch):
 monkeypatch.setattr('archive.history_sources.write_json',lambda *args:None)
 class Client:
  calls=[]
  def get(self,url,headers=None):
   self.calls.append(url);i=len(self.calls)
   return Response({'feed':{'openSearch$totalResults':{'$t':'2'},'entry':[{'id':{'$t':str(i)},'link':[{'rel':'alternate','href':f'https://workspaceupdates.googleblog.com/2020/01/{i}.html'}],'title':{'$t':'Title'},'published':{'$t':'2020-01-01'},'content':{'$t':'body'}}]}})
 c=Client();rows,_=inventory({'adapter':'workspace-history','host':'workspaceupdates.googleblog.com'},c)
 assert len(rows)==2 and 'start-index=2' in c.calls[1]


def test_seed_empty_terminal_page_is_valid():
 class Client:
  def get(self,url,headers=None):return Response({'has_more':False,'next_page_token':''})
 rows,errors=inventory({'adapter':'seed-history','host':'seed.bytedance.com'},Client())
 assert rows=={} and errors


def test_workspace_repeated_page_cannot_claim_complete(monkeypatch):
 monkeypatch.setattr('archive.history_sources.write_json',lambda *args:None)
 class Client:
  def get(self,url,headers=None):
   return Response({'feed':{'openSearch$totalResults':{'$t':'3'},'entry':[{'id':{'$t':'one'},'link':[{'rel':'alternate','href':'https://workspaceupdates.googleblog.com/2020/01/one.html'}],'title':{'$t':'Title'},'published':{'$t':'2020-01-01'},'content':{'$t':'body'}}]}})
 with pytest.raises(ValueError,match='repeated'):
  inventory({'adapter':'workspace-history','host':'workspaceupdates.googleblog.com'},Client())


def test_qwen_keeps_legacy_and_readable_locale_when_other_requests_fail(monkeypatch):
    monkeypatch.setattr('archive.history_sources.write_json', lambda *args: None)
    legacy = 'https://qwenlm.github.io/blog/old-release'

    class Client:
        def get(self, url):
            if url.endswith('language=en-US'):
                raise RuntimeError('robots.txt returned markup')
            if url.endswith('language=zh-CN'):
                return Response({'success': True, 'data': {'articles': [
                    {'path': 'new-release', 'title': '新发布', 'content': '正文',
                     'extra': {'date': '2026-11-16T12:00:00+08:00'}},
                ]}})
            if url.endswith('/zh/sitemap.xml'):
                raise RuntimeError('sitemap unavailable')
            response = Response({})
            response.content = f'<urlset><url><loc>{legacy}</loc></url></urlset>'.encode()
            return response

    rows, errors = inventory(dict(adapter='qwen-history', host='qwen.ai'), Client())
    modern = rows['https://qwen.ai/blog?id=new-release']
    assert modern['source_language'] == 'zh-CN'
    assert modern['discovered_via'][0].endswith('language=zh-CN')
    assert rows[legacy]['source_identity'] == 'qwen:old-release'
    assert [e['url'].rsplit('/', 1)[-1] for e in errors] == [
        'retrieval?type=qwen_ai&language=en-US', 'sitemap.xml',
    ]


def test_tencent_news_reads_all_post_sitemaps_and_groups_official_translations():
    base = 'https://www.tencent.net.cn'
    main = 'https://www.tencent.com'
    english = main + '/tencent-launches-hy4/'
    chinese = main + '/zh-cn/%e6%b7%b7%e5%85%83hy4/'
    article = f'''<url>
        <loc>{chinese}</loc><lastmod>2026-11-16T01:00:00+00:00</lastmod>
        <link rel="alternate" hreflang="en" href="{english}"/>
        <link rel="alternate" hreflang="zh-cn" href="{chinese}"/>
        <link rel="alternate" hreflang="zh-hk" href="https://example.net/unrelated/"/>
        </url>'''
    pages = {
        '/sitemap_index.xml': f'''<sitemapindex>
            <sitemap><loc>{main}/post-sitemap.xml</loc></sitemap>
            <sitemap><loc>{main}/post-sitemap3.xml</loc></sitemap>
            <sitemap><loc>{main}/page-sitemap.xml</loc></sitemap>
            </sitemapindex>''',
        '/post-sitemap.xml': f'<urlset>{article}<url><loc>{main}/ordinary-company-news/</loc></url></urlset>',
        '/post-sitemap3.xml': f'<urlset>{article}<url><loc>{main}/hunyuan-first-release/</loc></url></urlset>',
    }

    class Client:
        def get(self, url):
            assert url.startswith(base)
            page = pages.pop(url.removeprefix(base))
            response = Response({})
            response.content = page.encode()
            response.url = url
            return response

    rows, errors = inventory(dict(adapter='tencent-news-history', host='www.tencent.com',
                                  sitemaps=[base + '/sitemap_index.xml'], paths=[r'hunyuan|hy4']), Client())
    assert not errors and not pages
    assert set(rows) == {canonical(english), main + '/hunyuan-first-release'}
    assert rows[canonical(english)]['aliases'] == [canonical(chinese)]
    assert rows[canonical(english)]['sitemap_lastmod'] == '2026-11-16T01:00:00+00:00'


def test_historical_pending_blog_is_a_daily_failure(tmp_path):
 from archive.pipeline import write_json
 from archive.daily import recent_blog_gaps
 write_json(tmp_path/'state/catalog.json',{'old':dict(id='old',publisher='google',status='pending',published_at='2007-02-27')})
 assert recent_blog_gaps(tmp_path)==['old']


def test_historical_label_requires_every_source_and_reviewed_record():
 from archive.coverage import historical_ready
 records={'one':dict(id='one',publisher='qwen',status='archived')}
 items=[dict(id='one',publisher='qwen',kind='blog')]
 assert not historical_ready('qwen',records,items,{})
 states={'qwen':dict(discovery_health='healthy')}
 assert historical_ready('qwen',records,items,states)
 assert not historical_ready('qwen',records,[],states)


def test_translation_candidates_do_not_merge_similar_titles():
 from archive.translations import candidates
 rows={str(i):dict(id=str(i),status='archived',url=url,canonical_url=url,title='Same model') for i,url in enumerate([
  'https://blog.google/innovation-and-ai/products/gemini/launch',
  'https://blog.google/intl/zh-tw/products/gemini/launch',
  'https://blog.google/intl/zh-tw/products/gemini/update'])}
 pairs=list(candidates(rows))
 assert len(pairs)==1 and pairs[0][1]['id']=='1'
