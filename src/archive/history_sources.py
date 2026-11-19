"""Historical official inventories and publisher-proven translation identities."""
import hashlib
import re
import xml.etree.ElementTree as ET
from urllib.parse import urlsplit, urlunsplit, urlencode
from archive.pipeline import ROOT, accepted, canonical, write_json, read_json
from archive.frontier_sources import public_date, clean_custom_markdown

TENCENT_NEWS_HOST = 'www.tencent.com'
TENCENT_NEWS_FETCH_HOST = 'www.tencent.net.cn'


def tencent_news_url(url):
    """Map a Tencent newsroom URL to Tencent's documented mainland domain."""
    parts = urlsplit(url)
    if parts.netloc not in (TENCENT_NEWS_HOST, TENCENT_NEWS_FETCH_HOST):
        raise ValueError('Unexpected Tencent newsroom host')
    path = parts.path
    if not path.endswith(('/', '.xml', '.html')):
        path += '/'
    return urlunsplit(('https', TENCENT_NEWS_FETCH_HOST, path, '', ''))


def tencent_news_items(source, client):
    def xml(url, tag):
        response = client.get(url)
        response.raise_for_status()
        if urlsplit(response.url).netloc != TENCENT_NEWS_FETCH_HOST:
            raise ValueError('Tencent sitemap redirected outside its published source')
        root = ET.fromstring(response.content)
        if root.tag.rsplit('}', 1)[-1] != tag:
            raise ValueError(f'Tencent sitemap did not contain a {tag}')
        return root

    index = xml(source['sitemaps'][0], 'sitemapindex')
    sitemaps = {
        tencent_news_url(loc) for entry in index
        if (loc := entry.findtext('{*}loc', '')) and
        urlsplit(loc).netloc in (TENCENT_NEWS_HOST, TENCENT_NEWS_FETCH_HOST) and
        re.fullmatch(r'/post-sitemap[0-9]*\.xml', urlsplit(loc).path)
    }
    if not sitemaps:
        raise ValueError('Tencent sitemap index has no post maps')
    for sitemap in sorted(sitemaps):
        entries = xml(sitemap, 'urlset')
        if not len(entries):
            raise ValueError('Tencent post sitemap is empty')
        for entry in entries:
            url = canonical(entry.findtext('{*}loc', ''))
            if urlsplit(url).netloc != TENCENT_NEWS_HOST:
                continue
            variants = {
                a.get('hreflang'): canonical(href)
                for a in entry.findall('{*}link')
                if a.get('rel') == 'alternate' and (href := a.get('href')) and
                urlsplit(href).netloc == TENCENT_NEWS_HOST
            }
            choices = [variants.get(lang) for lang in ('en', 'zh-cn', 'zh-hk')]
            preferred = next((candidate for candidate in [*choices, url]
                              if candidate and accepted(candidate, source)), None)
            if preferred:
                yield preferred, {url, *variants.values()}, entry.findtext('{*}lastmod', ''), sitemap


def content_path(url):
    return ROOT / '.cache/source-content' / (hashlib.sha256(canonical(url).encode()).hexdigest()+'.json')


def inventory(source, client):
    found = {}
    def add(url, title=None, date=None, origin=None, aliases=(), language=None, identity=None, content=None):
        url=canonical(url); row=found.setdefault(url, dict(url=url, discovered_via=[]))
        row.update({k:v for k,v in dict(title=title,published_at=public_date(date),source_language=language,source_identity=identity).items() if v is not None})
        row['discovered_via']=sorted(set(row['discovered_via']+[origin or source['host']]))
        row['aliases']=sorted(set(row.get('aliases',[])+[canonical(u) for u in aliases if canonical(u)!=url]))
        if content is not None:write_json(content_path(url),dict(title=title,date=public_date(date),content=content,language=language,identity=identity))
        return row
    adapter=source['adapter']
    if adapter=='qwen-history':
        groups={}
        for lang in ('en-US','zh-CN'):
            endpoint='https://qwen.ai/api/v2/article/retrieval?'+urlencode(dict(type='qwen_ai',language=lang))
            r=client.get(endpoint);r.raise_for_status()
            for x in r.json()['data']['articles']:groups.setdefault(x['path'],{})[lang]=x
        for slug,versions in groups.items():
            lang='en-US' if 'en-US' in versions else 'zh-CN';x=versions[lang]
            add('https://qwen.ai/blog?'+urlencode({'id':slug}),x['title'],(x.get('extra') or {}).get('date'),endpoint,
                language=lang,identity='qwen:'+slug,content=x.get('content') or x.get('markdown'))
        for lang in ('en','zh'):
            origin=f'https://qwenlm.github.io/{lang}/sitemap.xml';r=client.get(origin);r.raise_for_status()
            for entry in ET.fromstring(r.content):
                loc=entry.find('{*}loc');url=loc.text if loc is not None else ''
                if not re.search(r'^/(?:zh/)?blog/[^/]+/?$',urlsplit(url).path):continue
                versions={el.get('hreflang'):el.get('href') for el in entry if el.get('rel')=='alternate'}
                preferred=versions.get('en') or url;slug=urlsplit(preferred).path.rstrip('/').rsplit('/',1)[-1]
                modern=canonical('https://qwen.ai/blog?'+urlencode({'id':slug}))
                add(modern if modern in found else preferred,origin=origin,aliases=[url,*versions.values()],identity='qwen:'+slug)
    elif adapter=='hunyuan-history':
        groups={};endpoint='https://api.hunyuan.tencent.com/api/blog/publicList'
        for lang in ('en','zh'):
            seen=set();page=1
            while True:
                r=client.get(endpoint,method='POST',json_body={'pageNum':page,'pageSize':100,'renderType':0},language=lang);r.raise_for_status();data=r.json()
                if data.get('code')!=0:raise ValueError('Hunyuan public listing returned an error')
                batch=data['data']['list'];ids={str(x['id']) for x in batch}
                if ids and ids<=seen:raise ValueError('Hunyuan repeated a page')
                for x in batch:groups.setdefault(str(x['id']),{})[lang]=x
                seen.update(ids)
                if len(seen)>=data['data']['totalNum']:break
                if not batch:raise ValueError('Hunyuan listing ended before totalNum')
                page+=1
        for key,versions in groups.items():
            lang='en' if 'en' in versions else 'zh';x=versions[lang]
            add('https://hunyuan.tencent.com/'+(x.get('customUrl') or 'blog/'+key),x['title'],x.get('displayPublishTime') or x.get('publishedAt'),endpoint,
                language=lang,identity='hunyuan:'+key,content=clean_custom_markdown(x['content']))
    elif adapter=='tencent-news-history':
        for url, variants, lastmod, sitemap in tencent_news_items(source, client):
            row = add(url, origin=sitemap, aliases=variants)
            if lastmod or 'sitemap_lastmod' in row:
                row['sitemap_lastmod'] = max(lastmod, row.get('sitemap_lastmod', ''))
    elif adapter=='seed-history':
        for locale in ('zh','en'):
            token='0';seen=set()
            while True:
                if token in seen:raise ValueError('Seed repeated a cursor')
                seen.add(token)
                endpoint='https://seed.bytedance.com/api/get_article_list_v2?'+urlencode(dict(article_type=2,count=12,page_token=token,order_desc='true'))
                r=client.get(endpoint, {'x-tt-locale':'US'} if locale=='en' else {});r.raise_for_status();data=r.json()
                if data.get('BaseResp',{}).get('StatusCode',0)!=0:raise ValueError('Seed listing returned an error')
                for row in data.get('sub_article_list', []):
                    meta=row['ArticleMeta'];key=str(meta['ArticleID'])
                    versions={lang:row.get('ArticleSubContent'+suffix,{}) for lang,suffix in [('en','En'),('zh','Zh')] if meta.get('Status'+suffix)==2 and row.get('ArticleSubContent'+suffix,{}).get('TitleKey')}
                    if not versions:continue
                    lang='en' if 'en' in versions else 'zh';x=versions[lang]
                    urls={l:'https://seed.bytedance.com/'+l+'/blog/'+v['TitleKey'] for l,v in versions.items()}
                    add(urls[lang],x['Title'],meta.get('PublishDate'),endpoint,aliases=urls.values(),language=lang,identity='seed:'+key)
                if not data['has_more']:break
                token=str(data['next_page_token'])
                if not token:raise ValueError('Seed missing next cursor')
    elif adapter=='workspace-history':
        start=1;seen=set()
        while True:
            endpoint='https://workspaceupdates.googleblog.com/feeds/posts/default?'+urlencode({'alt':'json','max-results':150,'start-index':start})
            r=client.get(endpoint);r.raise_for_status();data=r.json()['feed'];batch=data.get('entry',[]);total=int(data['openSearch$totalResults']['$t'])
            if not batch:
                if len(seen)<total:raise ValueError(f'Workspace feed ended early: {len(seen)}/{total}')
                break
            ids={x['id']['$t'] for x in batch}
            if ids<=seen:raise ValueError('Workspace feed repeated a page')
            for x in batch:
                url=next(a['href'] for a in x['link'] if a['rel']=='alternate')
                from bs4 import BeautifulSoup
                content=x.get('content',{}).get('$t') or ''
                if not BeautifulSoup(content,'lxml').get_text(' ',strip=True):
                    source.setdefault('non_blog_urls',{})[canonical(url)]='Media-only feed asset with no blog text'
                    continue
                add(url,x['title']['$t'],x['published']['$t'],endpoint,identity=x['id']['$t'],language='en',content=x.get('content',{}).get('$t'))
            seen.update(ids);start+=len(batch)
            if len(seen)>=total:break
    else:raise ValueError('Unknown history adapter')
    return found, [] if found else [{'url':source['host'],'error':'Empty historical inventory'}]


def fetch_cached(record, client):
    from archive.pipeline import extract
    cached=read_json(content_path(record['url']),None)
    if cached is None:
        import yaml
        source=next(s for s in yaml.safe_load((ROOT/'config/sources.yaml').read_text())['sources'] if s['id']==record['source'])
        inventory(source,client);cached=read_json(content_path(record['url']),None)
    if not cached or not cached.get('content'):return None
    text=cached['content']
    if text.lstrip().startswith('<'):
        data=extract('<html><head><title>'+cached['title']+'</title></head><body><article>'+text+'</article></body></html>',record['url'])
    else:data=dict(body=text,description=None,author=None,resources=[],resource_links=[])
    data.update(title=cached['title'],published_at=cached['date'],date_source='official_public_api',modified_at=None,canonical_url=record['url'],language=cached['language'])
    return data
