"""Public official feeds and the public content APIs used by publisher websites."""
from datetime import datetime, timezone
from urllib.parse import urlencode, urlsplit, parse_qs, urljoin
import re
import html
import json
from zoneinfo import ZoneInfo
from bs4 import BeautifulSoup

QWEN_LIST = 'https://qwen.ai/api/v2/article/retrieval?type=qwen_ai&language=en-US'
HUNYUAN_LIST = 'https://api.hunyuan.tencent.com/api/blog/publicList'


def public_date(value):
    if isinstance(value, (int, float)):
        return datetime.fromtimestamp(value / 1000 if value > 100000000000 else value, ZoneInfo('Asia/Shanghai')).date().isoformat()
    value = str(value or '').strip()
    if re.match(r'^20\d{2}-\d{2}-\d{2}', value):
        return value[:10]
    for fmt in ('%B %d, %Y', '%b %d, %Y', '%d %B %Y', '%Y/%m/%d'):
        try:
            return datetime.strptime(value, fmt).date().isoformat()
        except ValueError:
            pass
    return None


def qwen_items(client):
    r = client.get(QWEN_LIST); r.raise_for_status()
    return r.json()['data']['articles']


def hunyuan_items(client):
    rows = []
    for page in range(1, 51):
        r = client.get(HUNYUAN_LIST, method='POST', json_body={'pageNum':page,'pageSize':100,'renderType':0}, language='en')
        r.raise_for_status(); data = r.json()
        if data.get('code') != 0:
            raise ValueError('Hunyuan public listing returned an error')
        batch = data['data']['list']; rows.extend(batch)
        if not batch or len(rows) >= data['data']['totalNum']:
            return rows
    raise ValueError('Hunyuan pagination limit reached')


def discover(source, client):
    from archive.pipeline import canonical
    found = {}
    def add(url, title, date, origin):
        url = canonical(url)
        found[url] = dict(url=url,title=title,published_at=public_date(date),discovered_via=[origin])
    if source['adapter'] == 'qwen':
        for row in qwen_items(client):
            extra = row.get('extra') or {}
            add('https://qwen.ai/blog?' + urlencode({'id':row['path']}),row['title'],extra.get('date'),QWEN_LIST)
    elif source['adapter'] == 'hunyuan':
        for row in hunyuan_items(client):
            add('https://hunyuan.tencent.com/' + (row.get('customUrl') or 'blog/' + str(row['id'])),row['title'],
                row.get('displayPublishTime') or row.get('publishedAt'),HUNYUAN_LIST)
    elif source['adapter'] == 'seed':
        for origin in source['listings']:
            response = client.get(origin); response.raise_for_status()
            soup = BeautifulSoup(response.text, 'lxml')
            script = next((x.get_text() for x in soup.select('script') if 'window._ROUTER_DATA =' in x.get_text()), None)
            if not script: raise ValueError('Seed public page data missing')
            data = json.loads(script[script.index('{'):].rstrip(';'))['loaderData']
            for key, value in data.items():
                if '/blog_list/' not in key: continue
                for row in value.get('article_list', []):
                    meta = row['ArticleMeta']; content = row.get('ArticleSubContentEn') or {}
                    if meta.get('ArticleType') == 2 and content.get('TitleKey'):
                        add('https://seed.bytedance.com/en/blog/'+content['TitleKey'],content['Title'],meta.get('PublishDate'),origin)
    return found, []


def clean_custom_markdown(text):
    # Keep prose and data; remove presentation attributes and temporary media signatures.
    text = re.sub(r'(https://[^\s"<>]+?)\?q-sign-[^\s"<>]+', r'\1', text)
    lines = []
    for line in text.splitlines():
        if line.startswith('@@@') or re.match(r'^\[\[?[^\]]+\]\]?$',line.strip()):
            continue
        m = re.match(r'^(\w+)\s*=\s*"(.*)"\s*$',line)
        if m:
            key, value = m.groups()
            if key in ('content','title','subtitle','text','description','brandName','authorName','caption'):
                lines.append(value.replace('\\n','\n').replace('\\"','"'))
            continue
        if re.match(r'^\w+\s*=\s*(\d+|true|false)',line):
            continue
        lines.append(line)
    return '\n'.join(lines).strip()


def fetch(record, client):
    from archive.pipeline import canonical, extract
    url = record['url']
    if record['source'] == 'qwen':
        slug = parse_qs(urlsplit(url).query)['id'][0]
        endpoint = 'https://qwen.ai/api/v2/article/?' + urlencode({'path':slug,'type':'qwen_ai','language':'en-US'})
        r = client.get(endpoint); r.raise_for_status(); row = r.json()['data']
        content = row.get('content') or row.get('markdown') or ''
        if not isinstance(content,str):
            raise ValueError('Qwen article body schema changed')
        if content.lstrip().startswith('<'):
            body = extract(content,url)['body']
        else:
            body = content
        extra = row.get('extra') or {}
        title, published = row['title'], public_date(extra.get('date'))
    else:
        rows = hunyuan_items(client)
        row = next((r for r in rows if canonical('https://hunyuan.tencent.com/' + (r.get('customUrl') or 'blog/' + str(r['id']))) == canonical(url)),None)
        if not row: raise ValueError('Blog absent from public Hunyuan listing')
        body = clean_custom_markdown(row.get('content',''))
        title = row['title']; published = public_date(row.get('displayPublishTime') or row.get('publishedAt'))
    resources = sorted(set(re.findall(r'https://[^\s\)"<>]+(?:\.pdf|github\.com/[^\s\)"<>]+|arxiv\.org/[^\s\)"<>]+)',body)))
    return dict(title=title,published_at=published,date_source='official_public_api',modified_at=None,
        canonical_url=canonical(url),description=None,author=None,resources=resources,resource_links=[],body=body,language='en'), r if record['source']=='qwen' else None
