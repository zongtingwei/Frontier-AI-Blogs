"""Resumable official-blog archive. Run with PYTHONPATH=src python -m archive.pipeline."""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
from html import unescape
import json
import os
from pathlib import Path
import re
import shutil
import threading
import time
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import urljoin, urlsplit, urlunsplit, parse_qs, urlencode
from urllib.robotparser import RobotFileParser
import xml.etree.ElementTree as ET
from zoneinfo import ZoneInfo

import requests
from curl_cffi import requests as browser_requests
from bs4 import BeautifulSoup
import trafilatura
import yaml
from archive.reader import folded_months, reading_row, split_frontmatter
from archive.publishers import LABELS, OFFICIAL_HOSTS

ROOT = Path(os.environ.get('BLOG_ARCHIVE_ROOT', Path(__file__).resolve().parents[2])).resolve()
UA = 'Frontier-AI-Blogs/1.0 (+https://github.com/zongtingwei/Frontier-AI-Blogs)'


def now():
    return datetime.now(timezone.utc).isoformat(timespec='seconds')


def canonical(url):
    p = urlsplit(url)
    host = p.netloc.lower()
    if host == 'anthropic.com':
        host = 'www.anthropic.com'
    query = urlencode({'id':parse_qs(p.query)['id'][0]}) if host == 'qwen.ai' and p.path.rstrip('/') == '/blog' and parse_qs(p.query).get('id') else ''
    path = p.path.rstrip('/') or '/'
    if host == 'alignment.anthropic.com' and path.endswith('/index.html'):
        path = path.removesuffix('/index.html') or '/'
    return urlunsplit(('https', host, path, query, ''))


def article_id(url):
    return hashlib.sha256(canonical(url).encode()).hexdigest()[:20]


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + '.tmp')
    tmp.write_text(json.dumps(value, ensure_ascii=False, indent=2) + '\n')
    tmp.replace(path)


def read_json(path, default):
    return json.loads(path.read_text()) if path.exists() else default


def summary_length_valid(rec, summary):
    minimum = 25 if rec.get('word_count', 0) < 150 else 60
    return len(re.findall(r'[\u3400-\u9fff]', summary)) >= minimum


def summary_current(rec):
    if not rec.get('path'):
        return False
    path = ROOT / rec['path'] / 'summary.zh.md'
    if not path.exists():
        return False
    try:
        raw_header, content = split_frontmatter(path.read_text())
        header = yaml.safe_load(raw_header)
        if header.get('source_content_hash') != rec.get('content_hash'):
            return False
        # A recount can change the minimum even with identical source bytes.
        # Requeue short structured summaries before the final bilingual audit.
        if 'source_anchor' in header:
            _, _, body = content.strip().partition('\n\n')
            summary, marker, _ = body.partition('\n\n**阅读价值：**')
            return bool(marker) and summary_length_valid(rec, summary)
        return True
    except (ValueError, AttributeError, yaml.YAMLError):
        return False


def accepted(url, source):
    p = urlsplit(url)
    # The Claude sitemap also lists the RSS feed beside its articles.
    if p.hostname == 'claude.com' and p.path.rstrip('/').endswith('/rss.xml'):
        return False
    return (p.netloc == source['host'] and
            canonical(url) not in source.get('non_blog_urls', {}) and
            any(re.search(x, p.path) for x in source['paths']) and
            not any(re.search(x, p.path) for x in source.get('exclude', [])))


def discovery_health(count, errors, baseline=0):
    if count == 0 or (baseline >= 10 and count < baseline * 0.7):
        return 'failed'
    return 'degraded' if errors else 'healthy'


def date_value(value):
    if not value:
        return None
    value = str(value).strip()
    if re.match(r'^\d{4}-\d{2}-\d{2}', value):
        try:
            datetime.fromisoformat(value[:10])
            return value[:10]
        except ValueError:
            return None
    try:
        return parsedate_to_datetime(value).date().isoformat()
    except (ValueError, TypeError, OverflowError):
        return None


def qwen_robots_home_redirect(response):
    """Recognize the Qwen site's default route for an unconfigured robots.txt."""
    if (response.status_code != 200 or response.url != 'https://qwen.ai/' or
            len(response.history) != 1 or
            not response.headers.get('Content-Type', '').lower().startswith('text/html')):
        return False
    redirect = response.history[0]
    if (redirect.url != 'https://qwen.ai/robots.txt' or redirect.status_code != 302 or
            redirect.headers.get('Location') != '/'):
        return False
    soup = BeautifulSoup(response.text, 'lxml')
    return bool(soup.title and soup.title.get_text(strip=True) == 'Qwen' and
                soup.select_one('meta[property="og:title"][content="Qwen"]'))


class Client:
    def __init__(self):
        self.lock = threading.Lock()
        self.last = {}
        self.robots = {}

    def get(self, url, conditional=None, check_robots=True, method='GET', json_body=None, language=None):
        host = urlsplit(url).netloc
        if check_robots:
            if host not in self.robots:
                rp = RobotFileParser()
                response = self.get(f'https://{host}/robots.txt', check_robots=False)
                if response.status_code == 404:
                    rp.parse(['User-agent: *', 'Allow: /'])
                else:
                    response.raise_for_status()
                    if response.text.lstrip('\ufeff \t\r\n').startswith('<'):
                        if host != 'qwen.ai' or not qwen_robots_home_redirect(response):
                            raise RuntimeError('robots.txt returned markup instead of crawl directives')
                        rp.parse(['User-agent: *', 'Allow: /api/v2/article/', 'Allow: /blog', 'Disallow: /'])
                    else:
                        rp.parse(response.text.splitlines())
                self.robots[host] = rp
            if not self.robots[host].can_fetch(UA, url):
                raise RuntimeError('robots.txt disallows URL')
        for attempt in range(3):
            with self.lock:
                delay = max(0, self.last.get(host, 0) + 0.45 - time.monotonic())
                self.last[host] = time.monotonic() + delay
            time.sleep(delay)
            try:
                request = requests.post if method == 'POST' else requests.get
                response = request(url, **({'json':json_body} if method == 'POST' else {}), headers={'User-Agent': UA, **({'accept-language':language} if language else {}), **(conditional or {})}, timeout=(15, 55))
                if response.encoding in (None, 'ISO-8859-1'):
                    response.encoding = 'utf-8'
                # Some public OpenAI pages reject the default Python TLS client.
                # Retry the same official URL with a browser-compatible transport;
                # robots checks and all extraction/validation gates still apply.
                if response.status_code == 403 and host in ('openai.com', 'developers.openai.com'):
                    try:
                        rendered = browser_requests.get(url, impersonate='chrome',
                            headers=conditional or {}, timeout=55)
                        if rendered.status_code in (200, 304):
                            response = rendered
                    except browser_requests.RequestsError:
                        pass
                if response.status_code not in (429, 500, 502, 503, 504):
                    return response
                retry = response.headers.get('Retry-After', '')
                time.sleep(min(int(retry), 60) if retry.isdigit() else 2 ** (attempt + 1))
            except requests.RequestException:
                if attempt == 2:
                    raise
                time.sleep(2 ** (attempt + 1))
        return response


def changelog_pages(client, base):
    """Follow numbered official pages, with an independent guard against repeats."""
    seen = set()
    page = 1
    while True:
        url = base if page == 1 else f'{base}?page={page}'
        response = client.get(url)
        response.raise_for_status()
        if canonical(response.url) != base:
            raise ValueError('Changelog listing redirected outside the index')
        soup = BeautifulSoup(response.content, 'lxml')
        items = {}
        following = set()
        for link in soup.select('a[href]'):
            href = urljoin(url, link['href'])
            target = canonical(href)
            if target == base:
                for number in parse_qs(urlsplit(href).query).get('page', []):
                    if number.isdecimal() and int(number) > page:
                        following.add(int(number))
            elif re.fullmatch(re.escape(base) + r'/[^/]+', target) and not target.endswith('.xml'):
                items[target] = link.get_text(' ', strip=True)
        if not items.keys() - seen:
            raise ValueError(f'Empty or repeated Changelog page {page}')
        seen.update(items)
        yield url, items
        if not following:
            return
        if page + 1 not in following:
            raise ValueError(f'Missing Changelog page {page + 1}')
        page += 1


def discover(source, client):
    if source.get('adapter','').endswith('-history'):
        from archive.history_sources import inventory
        try:
            return inventory(source, client)
        except Exception as exc:
            return {}, [{'url':source['host'],'error':str(exc)[:300]}]
    if source.get('adapter'):
        from archive.frontier_sources import discover as discover_public
        try:
            return discover_public(source, client)
        except Exception as exc:
            return {}, [{'url':source['host'],'error':str(exc)[:300]}]
    found, visited, errors = {}, set(), []

    def add(url, origin, title=None, published=None, modified=None, feed_updated=None):
        url = canonical(urljoin(origin, url))
        if not accepted(url, source):
            return
        record = found.setdefault(url, {'url': url, 'discovered_via': []})
        if origin not in record['discovered_via']:
            record['discovered_via'].append(origin)
        for key, val in [('title', title), ('published_at', date_value(published)), ('sitemap_lastmod', modified), ('feed_updated_at', feed_updated)]:
            if val:
                record[key] = val

    def xml(url):
        if url in visited:
            return
        visited.add(url)
        try:
            r = client.get(url); r.raise_for_status()
            root = ET.fromstring(r.content)
            local = lambda tag: tag.rsplit('}', 1)[-1]
            if local(root.tag) == 'sitemapindex':
                for el in root.iter():
                    if local(el.tag) == 'loc' and urlsplit(el.text).netloc == source['host']:
                        xml(el.text)
            elif local(root.tag) == 'urlset':
                for entry in root:
                    fields = {local(el.tag): el.text for el in entry}
                    if fields.get('loc'):
                        add(fields['loc'], url, modified=fields.get('lastmod'))
            else:
                for entry in root.iter():
                    if local(entry.tag) not in ('item', 'entry'):
                        continue
                    fields = {local(el.tag): el.text for el in entry}
                    link = fields.get('link') or next((x.attrib.get('href') for x in entry if local(x.tag) == 'link' and x.attrib.get('rel', 'alternate') == 'alternate'), None)
                    if link:
                        add(link, url, fields.get('title'), fields.get('pubDate') or fields.get('published'), feed_updated=fields.get('updated'))
        except Exception as exc:
            errors.append({'url': url, 'error': str(exc)[:300]})

    for url in source.get('sitemaps', []) + source.get('feeds', []):
        xml(url)
    for url in source.get('listings', []):
        try:
            if url == 'https://claude.com/changelog':
                expected = {key for key in found if key.startswith(url + '/')}
                listed = set()
                for page, items in changelog_pages(client, url):
                    for key, title in items.items():
                        add(key, page, title)
                        listed.add(key)
                if expected - listed:
                    errors.append({'url': url, 'error': f'Changelog listing missed {len(expected - listed)} sitemap entries'})
                continue
            r = client.get(url); r.raise_for_status()
            soup = BeautifulSoup(r.content, 'lxml')
            for a in soup.select('a[href]'):
                add(a['href'], url, a.get_text(' ', strip=True) or None)
            if source.get('id') == 'alignment' and not any(
                    url in item['discovered_via'] for item in found.values()):
                errors.append({'url': url, 'error': 'Empty Alignment section'})
        except Exception as exc:
            errors.append({'url': url, 'error': str(exc)[:300]})
    if source.get('leaf_only'):
        urls=list(found)
        source['collection_urls']=[u for u in urls if any(v.startswith(u.rstrip('/')+'/') for v in urls if v!=u)]
        found={u:r for u,r in found.items() if u not in source['collection_urls']}
    if not found:
        errors.append({'url': source['host'], 'error': 'empty inventory; source discovery may have changed'})
    return found, errors


def extract(html, url):
    soup = BeautifulSoup(html, 'lxml')
    def meta(*names):
        for name in names:
            el = soup.find('meta', attrs={'property': name}) or soup.find('meta', attrs={'name': name})
            if el and el.get('content'):
                return el['content']
    changelog = urlsplit(url).hostname == 'claude.com' and urlsplit(url).path.startswith('/changelog/')
    objects = []
    def walk(value):
        if isinstance(value, dict):
            if any(t in str(value.get('@type', '')) for t in ('Article', 'BlogPosting', 'NewsArticle')):
                objects.append(value)
            for val in value.values():
                walk(val)
        elif isinstance(value, list):
            for val in value:
                walk(val)
    for el in soup.select('script[type="application/ld+json"]'):
        try:
            walk(json.loads(el.string or el.get_text()))
        except (ValueError, TypeError):
            pass
    structured = objects[0] if objects else {}
    h1 = soup.find('h1')
    # Keep real numerals in the headline. Only omit links to footnotes.
    if h1 and urlsplit(url).hostname == 'openai.com':
        for link in h1.select('sup a[href^="#citation-bottom-"]'):
            link.decompose()
    title = structured.get('headline') or (h1.get_text(' ', strip=True) if h1 else None) or meta('og:title') or (soup.title.get_text(' ', strip=True) if soup.title else None)
    published_time = structured.get('datePublished') or meta('article:published_time', 'date', 'citation_publication_date')
    published = date_value(published_time)
    if urlsplit(url).netloc == 'www.tencent.net.cn' and isinstance(published_time, str):
        # The newsroom displays its local calendar day, while WordPress
        # serializes the publication timestamp in UTC.
        try:
            timestamp = datetime.fromisoformat(published_time)
        except ValueError:
            pass
        else:
            if timestamp.tzinfo is not None:
                published = timestamp.astimezone(ZoneInfo('Asia/Shanghai')).date().isoformat()
    modified = date_value(structured.get('dateModified') or meta('article:modified_time'))
    date_source = 'structured_metadata' if published else None
    if not published:
        el = soup.select_one('article header time, main header time, time[itemprop="datePublished"]')
        published = date_value(el.get('datetime') if el else None)
        if published:
            date_source = 'time_element'
    if not published and urlsplit(url).hostname == 'www.anthropic.com':
        # Launch pages label the publication date in a definition list.
        for label in soup.select('main dt'):
            if label.get_text(' ', strip=True).casefold() != 'published':
                continue
            value = label.find_next_sibling()
            stamp = value.select_one('time[datetime]') if value and value.name == 'dd' else None
            published = date_value(stamp['datetime']) if stamp else None
            if published:
                date_source = 'visible_article_header'
                break
    if not published:
        scope = soup.select_one('[class*=__postKicker]' if changelog else '.section-authors')
        if urlsplit(url).netloc in ('openai.com', 'developers.openai.com', 'deepmind.google', 'seed.bytedance.com'):
            scope = soup.find('main')
        if scope:
            text = scope.get_text(' ', strip=True)[:1400]
            if urlsplit(url).netloc == 'openai.com':
                # The main publication date precedes the title; related-card dates are later.
                position = text.find(title or '')
                text = text[:position] if position > 0 else ''
            match = re.search(r'\b(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Sept|Oct|Nov|Dec)\.?\s+(\d{1,2}),?\s+(20\d{2})\b', text)
            if match:
                month = ['jan','feb','mar','apr','may','jun','jul','aug','sep','oct','nov','dec'].index(match[1][:3].lower()) + 1
                published = date_value(f'{match[3]}-{month:02d}-{int(match[2]):02d}')
                date_source = 'visible_article_header'
    if not published and urlsplit(url).netloc == 'seed.bytedance.com':
        # The visible detail header explicitly labels its ISO publication date.
        match = re.search(r'\bDate\s+(20\d{2}-\d{2}-\d{2})\b', soup.get_text(' ', strip=True)[:1800])
        if match:
            published = date_value(match[1]); date_source = 'visible_article_header'
    # Deterministic extraction; never use an LLM to invent missing original text.
    if changelog:
        entry = soup.select_one('main article .w-richtext')
        if entry is None or not entry.get_text(strip=True) or not published:
            raise ValueError('Missing Claude Changelog entry or publication date')
        html = str(entry)
    body = trafilatura.extract(html, url=url, output_format='markdown', include_links=True,
                               include_images=True, include_tables=True, include_comments=False,
                               favor_recall=True) or ''
    if changelog and not body.strip():
        body = entry.get_text(' ', strip=True)
    c = soup.find('link', rel='canonical')
    canon = canonical(urljoin(url, c['href'])) if c and c.get('href') else canonical(url)
    resource_scope = entry if changelog else soup
    attachments = sorted(set(urljoin(url, a['href']) for a in resource_scope.select('a[href]')
                             if re.search(r'\.pdf(?:[?#]|$)|(?:arxiv|biorxiv|medrxiv)\.org/|doi\.org/|github\.com/|huggingface\.co/|transformer-circuits\.pub/|alignment\.anthropic\.com/', a['href'])))
    return dict(title=title, published_at=published, date_source=date_source,
                modified_at=modified, canonical_url=canon, description=meta('description', 'og:description'),
                author=structured.get('author') or meta('author'), resources=attachments,
                resource_links=[dict(url=urljoin(url,a['href']),label=a.get_text(' ',strip=True))
                                for a in resource_scope.select('a[href]') if urljoin(url,a['href']) in attachments], body=body,
                language=soup.html.get('lang', 'und') if soup.html else 'und')


def classify(title, description, body, topics):
    text = ' '.join([title or '', description or '', body[:16000]]).lower()
    matches = {key: [t for t in spec['terms'] if re.search(r'\b' + re.escape(t) + r'\b', text)] for key, spec in topics.items()}
    # "biology of a language model" is about interpretability, not biological research.
    return [key for key, terms in matches.items() if terms], {k: v for k, v in matches.items() if v}


def archive_excerpt(data, body):
    """Select verified source quotations for disclosures archived as excerpts."""
    if urlsplit(data.get('canonical_url') or '').path.rstrip('/') != '/research/server-firmware-vulnerability' or urlsplit(data.get('canonical_url') or '').hostname not in ('anthropic.com', 'www.anthropic.com'):
        return body
    passages = (
        'Alongside these findings, Claude developed a patch, which our team verified and shared with EDK II’s maintainers during the disclosure process.',
        'They merged a refined version into the EDK II reference code on October 15.',
        'Getting the fix onto deployed machines is much harder because of the way UEFI firmware is built and shipped.',
        'UEFI firmware is not a single product but a stack of layers, each built by a different party.',
        'The vulnerability is now fixed in the EDK II reference code on GitHub, and we have been coordinating with TianoCore and vendors including AMI, Insyde, AMD, Intel, Dell, and Supermicro.',
        'The fix still has to move downstream into vendors’ firmware and across product lines.',
    )
    if not all(passage in body for passage in passages):
        raise ValueError('Source disclosure changed; review archived excerpts')
    data['archive_scope'] = 'disclosure_and_remediation_excerpts'
    data['source_page_hash'] = hashlib.sha256(body.encode()).hexdigest()
    return 'Selected excerpts on disclosure and remediation\n\n' + '\n\n'.join(passages)


def reading_word_count(body):
    """Estimate prose length from visible words, excluding link targets and HTML tags."""
    visible = re.sub(r'</?[A-Za-z][^<>\n]*>', ' ', body)
    visible = re.sub(r'https?://[^\s)<>]+', ' ', visible)
    return len(re.findall(r'[A-Za-z0-9]+', visible)) + len(re.findall(r'[\u3400-\u9fff]', visible)) // 2


def fetch_article(record, client, topics):
    rec = dict(record)
    headers = {}
    if rec.get('content_hash') and rec.get('extractor_version') == 2 and not rec.get('date_needs_recheck'):
        if rec.get('etag'):
            headers['If-None-Match'] = rec['etag']
        if rec.get('http_last_modified'):
            headers['If-Modified-Since'] = rec['http_last_modified']
    rec['last_attempt_at'] = now()
    try:
        if rec.get('source') in ('qwen', 'hunyuan', 'google-workspace'):
            from archive.history_sources import fetch_cached
            from types import SimpleNamespace
            data = fetch_cached(rec, client)
            if data is None:
                r = client.get(rec['url']); r.raise_for_status(); data = extract(r.text, r.url)
            else:
                r = SimpleNamespace(url=rec['url'], headers={})
        else:
            fetch_url = rec['url']
            if rec.get('source') == 'tencent-news':
                from archive.history_sources import tencent_news_url
                fetch_url = tencent_news_url(fetch_url)
                if urlsplit(rec.get('final_url') or '').netloc != urlsplit(fetch_url).netloc:
                    headers = {}
            r = client.get(fetch_url, headers)
            if r.status_code == 304:
                rec.update(last_checked_at=now(), last_error=None)
                return rec, None, 'unchanged'
            r.raise_for_status()
            if 'html' not in r.headers.get('Content-Type', ''):
                raise ValueError('non-HTML response')
            if rec.get('source') == 'tencent-news':
                if urlsplit(r.url).netloc != urlsplit(fetch_url).netloc:
                    raise ValueError('Tencent newsroom article redirected outside its published source')
            if (rec.get('source') == 'claude' and urlsplit(rec['url']).path.startswith('/customers/')
                    and canonical(r.url) == 'https://claude.com/customers'):
                # A retired customer URL can redirect to the generic listing.
                # Never use the listing as an article or merge its former customers.
                if (rec.get('content_hash') and rec.get('status') == 'archived'
                        and rec.get('canonical_url') == canonical(rec['url'])):
                    rec.update(last_checked_at=now(), last_error=None, redirected_to=canonical(r.url))
                    return rec, None, 'unchanged'
                raise ValueError('Claude customer URL points to the directory without an archived original')
            rec.pop('redirected_to', None)
            data = extract(r.text, r.url)
            if rec.get('source') == 'tencent-news' and data['title']:
                data['title'] = unescape(data['title'])
        body = archive_excerpt(data, data.pop('body'))
        reading_words = len(re.findall(r'[A-Za-z0-9]+', body)) + len(re.findall(r'[\u3400-\u9fff]', body)) // 2
        reference_page = 10 <= reading_words < 30 and (bool(data['resources']) or
                         (rec.get('source') == 'google-workspace' and bool(data.get('published_at'))))
        short_notice = rec.get('source') == 'claude' and urlsplit(rec['url']).path.startswith('/changelog/') and data.get('published_at') and reading_words > 0
        if not data['title'] or (reading_words < 30 and not reference_page and not short_notice) or data['title'].lower().strip() in ('just a moment...', 'access denied', '403 forbidden'):
            raise ValueError(f'incomplete extraction: {len(body.split())} words')
        if urlsplit(data['canonical_url']).netloc not in OFFICIAL_HOSTS:
            raise ValueError('canonical target outside configured official sources')
        if rec.get('feed_published_at'):
            data['page_published_at'] = data['published_at']
            data['published_at'] = rec['feed_published_at']
            data['date_source'] = 'official_feed'
        elif not data['published_at']:
            data['published_at'] = rec.get('published_at') if rec.get('date_source') != 'time_element' else None
            data['date_source'] = rec.get('date_source') if data['published_at'] else None
        content_hash = hashlib.sha256(body.encode()).hexdigest()
        event = 'new' if not rec.get('content_hash') else ('updated' if rec['content_hash'] != content_hash else 'unchanged')
        # Keep extraction checks above independent of the reading-time estimate.
        reading_words = reading_word_count(body)
        rec.update(data, content_hash=content_hash, word_count=reading_words,
                   extractor_version=2,
                   content_quality='reference_page' if reference_page else ('short_page' if reading_words < 150 else 'extracted'),
                   status='archived',
                   final_url=canonical(r.url), last_checked_at=now(), last_error=None,
                   etag=r.headers.get('ETag'), http_last_modified=r.headers.get('Last-Modified'))
        from archive.classification import METHOD, signature
        if rec.get('classification_method') != METHOD or rec.get('classification_input_hash') != signature(rec):
            rec.update(tags=[], tag_evidence={}, classification_method='pending_semantic_review')
            rec.pop('classification_input_hash', None)
        rec.setdefault('first_archived_at', now())
        if event != 'unchanged':
            rec['content_updated_at'] = now()
        return rec, body, event
    except Exception as exc:
        rec['last_error'] = str(exc)[:400]
        rec['status'] = 'archived' if rec.get('content_hash') else 'pending'
        return rec, None, 'failed'


def write_article(rec, body):
    year = rec['published_at'][:4] if rec.get('published_at') else 'undated'
    path = f"articles/{rec['publisher']}/{year}/{rec['id']}"
    old_path = rec.get('path')
    if old_path and old_path != path and (ROOT / old_path).exists():
        (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
        if (ROOT / path).exists():
            raise ValueError(f'conflicting archive paths for {rec["id"]}')
        shutil.move(str(ROOT / old_path), str(ROOT / path))
    rec['path'] = path
    folder = ROOT / path
    folder.mkdir(parents=True, exist_ok=True)
    if body is not None:
        text = f"# {rec['title']}\n\nSource: {rec['canonical_url']}\n\n{body}\n"
        target = folder / 'original.md'
        if not target.exists() or target.read_text() != text:
            target.write_text(text)
    write_json(folder / 'metadata.json', rec)


def write_coverage(records):
    """Render reader-facing coverage; diagnostics stay in state and run logs."""
    archived = [r for r in records.values() if r['status'] == 'archived' and r.get('kind') != 'model_report']
    labels = LABELS
    lines = ['# 收录概览', '', f'更新：{now()}', '',
             f'已收录 **{len(archived):,} 篇**官方博客，按公司浏览：', '',
             '| 公司 | 已收录博客 |', '|---|---:|']
    for sid in labels:
        count = sum(r['publisher'] == sid for r in archived)
        if count:
            lines.append(f'| {labels.get(sid, sid)} | {count:,} |')
    lines += ['', '## 博客索引', ''] + [f'- [{label} 博客索引](../indexes/zh/{publisher}/README.md)' for publisher,label in LABELS.items()]
    lines += [
              '- [OpenAI 技术报告与模型卡](../indexes/zh/openai/reports.md)',
              '- [Anthropic 技术报告与模型卡](../indexes/zh/anthropic/reports.md)',
              '- [Google 技术报告与模型卡](../indexes/zh/google/reports.md)',
              '- [更新记录](../digests/README.md)']
    (ROOT / 'reports').mkdir(exist_ok=True)
    (ROOT / 'reports/coverage.md').write_text('\n'.join(lines) + '\n')


def write_digest(records, digest, data):
    """Publish available articles without exposing retry queues or run status."""
    archived = {rid: r for rid, r in records.items() if r['status'] == 'archived'}
    lines = [f"# {data['date']} 收录更新", '', '[全部更新](../../README.md)', '',
             '按公司查看本次收录，博客日期为原文发布日期。', '',
             '| 公司 | 新增收录 | 正文修订 |', '| :--- | ---: | ---: |']
    for publisher, company in LABELS.items():
        company_page = digest.with_name(f'{digest.stem}-{publisher}.md')
        company_lines = [f'# {company} · {data["date"]} 收录更新', '',
                         f'[本次更新]({digest.stem}.md) · [全部更新](../../README.md)', '',
                         '点击月份查看博客，日期为原文发布日期。', '']
        counts = {}
        for kind, label in [('new', '新增收录'), ('updated', '正文修订')]:
            items = [reading_row(archived[rid], ROOT, use_summary=summary_current(archived[rid])) for rid in data[kind]
                     if rid in archived and archived[rid]['publisher'] == publisher]
            counts[kind] = len(items)
            if not items:
                company_lines += [f'{label}：0 篇。', '']
                continue
            company_lines += ['<details>', f'<summary><strong>{label}</strong> · {len(items):,} 篇</summary>', '']
            company_lines += folded_months(items, company_page, ROOT)
            company_lines += ['</details>', '']
        company_page.write_text('\n'.join(company_lines).rstrip() + '\n')
        lines.append(f'| [{company}]({company_page.name}) | {counts["new"]:,} | {counts["updated"]:,} |')
    digest.with_suffix('.md').write_text('\n'.join(lines) + '\n')
    write_digest_index(records)


def write_digest_index(records):
    folder = ROOT / 'digests'
    folder.mkdir(exist_ok=True)
    lines = ['# 更新记录', '', '[返回仓库首页](../README.md)', '',
             '归档更新记录新增收录和正文修订。日报按主题介绍选中的博客。', '',
             '## 归档更新', '', '| 日期 | 新增收录 | 正文修订 |', '| :--- | ---: | ---: |']
    for path in sorted(folder.glob('*/*/*.json'), reverse=True):
        data = read_json(path, {})
        if not all(k in data for k in ('date', 'new', 'updated')):
            continue
        counts = {k: sum(i in records and records[i]['status'] == 'archived' for i in data[k])
                  for k in ('new', 'updated')}
        target = path.with_suffix('.md').relative_to(folder).as_posix()
        lines.append(f'| [{data["date"]}]({target}) | {counts["new"]:,} | {counts["updated"]:,} |')
    lines += ['', '## 日报', '', '| OpenAI | Anthropic |', '| :--- | :--- |']
    files = [sorted((folder / 'curated' / p).glob('*.md'), reverse=True) for p in ('openai', 'anthropic')]
    for i in range(max(map(len, files), default=0)):
        cells = []
        for group in files:
            cells.append(f'[{group[i].stem.replace("-imported", "")} 日报]({group[i].relative_to(folder).as_posix()})' if i < len(group) else '—')
        lines.append('| ' + ' | '.join(cells) + ' |')
    (folder / 'README.md').write_text('\n'.join(lines) + '\n')


def write_year_directories(records):
    """Keep legacy year links as company selectors for the categorized pages."""
    rows = [r for r in records.values() if r['status'] == 'archived' and r.get('kind') != 'model_report']
    year_of = lambda r: r['published_at'][:4] if r.get('published_at') else 'undated'
    for year in sorted({year_of(r) for r in rows}):
        path = ROOT / 'indexes/by-year' / f'{year}.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        label = '未标注日期' if year == 'undated' else year
        lines = [f'# {label} · 按公司浏览', '', '[返回仓库首页](../../README.md)', '',
                 '选择公司，按专题和月份查看博客。', '', '| 公司 | 已归档博客 |', '| :--- | ---: |']
        for publisher, company in LABELS.items():
            count = sum(r['publisher'] == publisher and year_of(r) == year for r in rows)
            if count:
                target = f'../zh/{publisher}/by-year/{year}.md'
                if not (path.parent / target).exists():
                    target = f'../zh/{publisher}/README.md'
                lines.append(f'| [{company}]({target}) | {count:,} |')
        path.write_text('\n'.join(lines) + '\n')


def write_public_catalog(records):
    rows = sorted(records.values(), key=lambda x: (x.get('published_at') or '', x['id']), reverse=True)
    (ROOT / 'indexes').mkdir(exist_ok=True)
    public_fields = ('id', 'publisher', 'source', 'title', 'description', 'published_at',
                     'modified_at', 'tags', 'canonical_url', 'path')
    (ROOT / 'indexes/all.jsonl').write_text(''.join(
        json.dumps({k: r.get(k) for k in public_fields}, ensure_ascii=False) + '\n'
        for r in rows if r['status'] == 'archived'))


def write_topic_directories():
    for name, label in [('llm', '大模型技术与能力'), ('productivity', '办公与生产力'),
                        ('life-sciences', '生物医药与生命科学')]:
        path = ROOT / 'indexes/by-topic' / f'{name}.md'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(f'# {label}\n\n[返回仓库首页](../../README.md)\n\n'
                        ' · '.join(f'[{company}](../zh/{publisher}/{name}.md)' for publisher,company in LABELS.items())+'\n')


def publish(records, source_states, events, started, mode, *, full_scan=True):
    rows = sorted(records.values(), key=lambda x: (x.get('published_at') or '', x['id']), reverse=True)
    write_public_catalog(records)
    pending = [r for r in rows if r['status'] == 'pending' or r.get('last_error')]
    (ROOT / 'state/pending.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in pending))
    enrichment = [dict(id=r['id'], publisher=r['publisher'], path=r.get('path'), content_hash=r.get('content_hash'), task='chinese_summary') for r in rows if r['status']=='archived' and not summary_current(r)]
    (ROOT / 'state/enrichment.jsonl').write_text(''.join(json.dumps(r, ensure_ascii=False) + '\n' for r in enrichment))
    write_topic_directories()
    write_year_directories(records)
    write_coverage(records)
    partial = bool(pending or any(s.get('errors') or s.get('discovery_health') == 'failed' for s in source_states.values()))
    result = dict(started_at=started, finished_at=now(), mode=mode, status='partial' if partial else 'success',
                  discovered=len(rows), archived=sum(r['status']=='archived' for r in rows), pending=len(pending),
                  new=len(events['new']), updated=len(events['updated']), failures=len(events['failed']))
    if not full_scan:
        result['full_scan'] = False
    write_json(ROOT / 'reports/latest-run.json', result)
    day = datetime.now(ZoneInfo('Asia/Shanghai')).strftime('%Y/%m/%d')
    digest = ROOT / 'digests' / (day + '.json')
    old = read_json(digest, {'date': day.replace('/', '-'), 'new': [], 'updated': [], 'runs': []})
    for kind in ('new', 'updated'):
        old[kind] = list(dict.fromkeys(old[kind] + events[kind]))
    old['runs'].append(result)
    write_json(digest, old)
    write_digest(records, digest, old)
    from archive.english import write_english_pages
    write_english_pages(records, ROOT)
    print(json.dumps(result, ensure_ascii=False), flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--mode', choices=['backfill', 'daily', 'reconcile'], default='daily')
    parser.add_argument('--limit', type=int, default=0)
    parser.add_argument('--workers', type=int, default=6)
    parser.add_argument('--source', action='append')
    parser.add_argument('--skip-discovery', action='store_true')
    args = parser.parse_args()
    started = now()
    sources = yaml.safe_load((ROOT / 'config/sources.yaml').read_text())['sources']
    if args.source:
        args.source = sorted(set(args.source) | {s['id'] for s in sources if s.get('discovery_owner') in args.source})
    topics = yaml.safe_load((ROOT / 'config/topics.yaml').read_text())
    client = Client()
    records = read_json(ROOT / 'state/catalog.json', {})
    source_states = read_json(ROOT / 'state/sources.json', {})
    for rec in records.values():
        if rec.get('extractor_version') != 2 and rec.get('date_source') == 'time_element':
            rec.update(published_at=None, date_source=None, date_needs_recheck=True)
        if rec.get('extractor_version') != 2 and not rec.get('published_at') and rec['source'] in ('openai', 'openai-developers', 'anthropic', 'alignment'):
            rec['date_needs_recheck'] = True
    excluded = read_json(ROOT / 'state/excluded.json', {})
    source_map = {s['id']: s for s in sources}
    for rid, rec in list(records.items()):
        if rec['source'] in source_map and not accepted(rec['url'], source_map[rec['source']]):
            reason = source_map[rec['source']].get('non_blog_urls', {}).get(rec['url'])
            excluded[rid] = dict(rec, exclusion_reason=reason or 'URL outside configured article scope')
            if rec.get('path') and (ROOT / rec['path']).exists():
                dest = ROOT / '.cache/excluded' / rid
                dest.parent.mkdir(parents=True, exist_ok=True)
                if not dest.exists():
                    shutil.move(str(ROOT / rec['path']), str(dest))
            records.pop(rid)
    write_json(ROOT / 'state/excluded.json', excluded)
    for source in sources:
        if source.get('discovery_owner'):
            continue
        if args.source and source['id'] not in args.source:
            continue
        if args.skip_discovery:
            continue
        found, errors = discover(source, client)
        for rid, rec in list(records.items()):
            if rec['url'] in source.get('collection_urls', []) or rec['url'] in source.get('non_blog_urls', {}):
                excluded[rid] = dict(rec, exclusion_reason=source.get('non_blog_urls', {}).get(rec['url'], 'Official sitemap category with child pages, not an individual blog'))
                if rec.get('path') and (ROOT / rec['path']).exists():
                    dest = ROOT / '.cache/excluded' / rid
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if not dest.exists(): shutil.move(str(ROOT / rec['path']), str(dest))
                records.pop(rid)
        write_json(ROOT / 'state/excluded.json', excluded)
        aliases = {canonical(u): r['id'] for r in records.values() for u in [r['url'], r.get('canonical_url', r['url'])] + r.get('aliases', [])}
        for url, item in found.items():
            rid = aliases.get(url) or next((aliases[canonical(u)] for u in item.get('aliases',[]) if canonical(u) in aliases), article_id(url))
            rec = records.setdefault(rid, dict(id=rid, source=source['id'], publisher=source['publisher'], status='pending', first_seen_at=now(), **item))
            rec['aliases'] = sorted(set(rec.get('aliases', []) + item.get('aliases', [])))
            for alias in [url] + rec['aliases']: aliases[canonical(alias)] = rid
            if item.get('source_identity'): rec['source_identity'] = item['source_identity']
            if item.get('source_language'): rec['source_language'] = item['source_language']
            if urlsplit(rec['url']).netloc == 'qwenlm.github.io': rec['source'] = 'qwen-legacy'
            rec['discovered_via'] = sorted(set(rec.get('discovered_via', []) + item['discovered_via']))
            if item.get('sitemap_lastmod') != rec.get('sitemap_lastmod') and item.get('sitemap_lastmod'):
                rec['needs_recheck'] = True
                rec['sitemap_lastmod'] = item['sitemap_lastmod']
            if not rec.get('published_at') and any(
                    re.match(pattern, urlsplit(url).path) for pattern in source.get('recheck_undated_paths', [])):
                rec['date_needs_recheck'] = True
            if item.get('published_at'):
                rec.update(published_at=item['published_at'], feed_published_at=item['published_at'], date_source='official_feed')
                rec.pop('date_needs_recheck', None)
            if item.get('feed_updated_at'):
                rec['feed_updated_at'] = item['feed_updated_at']
        state = source_states.setdefault(source['id'], {})
        baseline = state.get('last_healthy_discovered_count', state.get('discovered_this_run', 0))
        state.setdefault('last_healthy_discovered_count', baseline)
        health = discovery_health(len(found), errors, baseline)
        state.update(last_attempt_at=now(), discovered_this_run=len(found), errors=errors)
        state['discovery_health'] = health
        if health == 'healthy':
            state['last_success_at'] = now()
            state['last_healthy_discovered_count'] = len(found)
        if health != 'failed':
            state['last_usable_discovery_at'] = now()
        print(f"discover {source['id']}: {len(found)} URLs, {len(errors)} errors", flush=True)
        write_json(ROOT / 'state/catalog.json', records)
        write_json(ROOT / 'state/sources.json', source_states)
    cutoff = (datetime.now(timezone.utc) - timedelta(days=7)).isoformat()
    old_cutoff = (datetime.now(timezone.utc) - timedelta(days=30)).isoformat()
    today = datetime.now(timezone.utc).date().isoformat()
    def due(rec):
        if rec.get('kind') == 'model_report':
            return False  # Report files and revisions are handled by model_reports.
        if rec['status'] == 'pending' or rec.get('last_error') or rec.get('needs_recheck') or rec.get('date_needs_recheck'):
            return True
        if args.mode == 'backfill':
            return False
        if args.mode == 'reconcile':
            return rec.get('last_checked_at', '') < old_cutoff
        return ((rec.get('published_at') or '') >= cutoff[:10] and rec.get('last_checked_at', '')[:10] < today) or rec.get('last_checked_at', '') < old_cutoff
    queue = [r for r in records.values() if (not args.source or r['source'] in args.source) and due(r)]
    queue.sort(key=lambda r: (r['status'] == 'pending', r.get('published_at') or r.get('sitemap_lastmod') or '', r['id']), reverse=True)
    if args.limit:
        queue = queue[:args.limit]
    print(f'fetch queue: {len(queue)}', flush=True)
    events = dict(new=[], updated=[], failed=[])
    with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
        futures = [pool.submit(fetch_article, rec, client, topics) for rec in queue]
        for count, future in enumerate(concurrent.futures.as_completed(futures), 1):
            rec, body, event = future.result()
            if event != 'failed':
                rec.pop('needs_recheck', None)
                rec.pop('date_needs_recheck', None)
            # Merge proven URL aliases only; similar titles do not imply duplicates.
            target = next((r for r in records.values() if r['id'] != rec['id'] and r.get('canonical_url') == rec.get('canonical_url') and r.get('canonical_url') and r.get('content_hash')), None)
            if target and event != 'failed':
                previous_hash = target.get('content_hash')
                protected = {'id', 'url', 'source', 'publisher', 'path', 'first_seen_at', 'first_archived_at', 'aliases', 'discovered_via'}
                target.update({k: v for k, v in rec.items() if k not in protected})
                target['aliases'] = sorted(set(target.get('aliases', []) + rec.get('aliases', []) + [rec['url']]))
                target['discovered_via'] = sorted(set(target.get('discovered_via', []) + rec.get('discovered_via', [])))
                records.pop(rec['id'], None)
                if rec.get('path') and (ROOT / rec['path']).exists():
                    dest = ROOT / '.cache/aliases' / rec['id']
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    if not dest.exists():
                        shutil.move(str(ROOT / rec['path']), str(dest))
                write_article(target, body)
                if previous_hash != target.get('content_hash'):
                    events['updated'].append(target['id'])
            else:
                records[rec['id']] = rec
                write_article(rec, body)
                if event in events:
                    events[event].append(rec['id'])
            if count % 25 == 0 or event == 'failed':
                print(f"fetch {count}/{len(queue)}: {event} {rec['url']} {rec.get('last_error') or ''}", flush=True)
                write_json(ROOT / 'state/catalog.json', records)
    for rec in records.values():
        if rec.get('kind') != 'model_report':
            write_article(rec, None)
    write_json(ROOT / 'state/catalog.json', records)
    publish(records, source_states, events, started, args.mode,
            full_scan=not (args.source or args.limit or args.skip_discovery))


if __name__ == '__main__':
    main()
