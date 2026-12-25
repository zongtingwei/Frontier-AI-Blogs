"""Discover report links from the publishers' official repository READMEs."""
from concurrent.futures import ThreadPoolExecutor
import base64
import json
import re
import subprocess
import time
from urllib.parse import quote, urlencode, urljoin, urlsplit

import requests

from archive.pipeline import now

ORGS = {'qwen': 'QwenLM', 'tencent': 'Tencent-Hunyuan', 'bytedance': 'ByteDance-Seed'}
LABEL = re.compile(r'(?:tech(?:nical)?[ _-]*report|(?:system|model)[ _-]*card|技术报告|模型卡)', re.I)
# Two official README links point at a viewer or a misspelled filename.
ORIGINALS = {
    'https://hy.tencent.ai/Hy4_system_card.pdf': 'https://cdn-front.hy.tencent.ai/common-files/Hy4_system_card.pdf',
    'https://github.com/Tencent-Hunyuan/Hunyuan-TurboS3/blob/main/Hunyuan_TurboS_Report.pdf':
        'https://github.com/Tencent-Hunyuan/Hunyuan-TurboS3/blob/main/Hunyuan-Turbos_Report.pdf',
}


def links(text, page, hosts):
    from archive.model_reports import pdf_url
    body = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    for label, href in re.findall(r'\[([^\]\n]{1,260})\]\(([^\s)]+)\)', body):
        if not LABEL.search(label + ' ' + href.split('/')[-1]):
            continue
        url = urljoin(page, href)
        url = ORIGINALS.get(url, url)
        if urlsplit(url).hostname in hosts and pdf_url(url):
            yield url


def api_readme(path, branch):
    """Fetch the same official repository and ref when the raw file CDN is busy."""
    endpoint = f'repos/{quote(path, safe="/")}/readme?' + urlencode({'ref': branch})
    try:
        raw = subprocess.check_output(
            ['gh', 'api', '--hostname', 'github.com', endpoint],
            stderr=subprocess.DEVNULL, timeout=40)
        item = json.loads(raw)
        name = item['path']
        if (item['type'] != 'file' or item['encoding'] != 'base64'
                or not re.fullmatch(r'(?i)(?:\.github/|docs/)?readme(?:\.md)?', name)):
            raise ValueError('Unexpected README metadata')
        data = base64.b64decode(''.join(item['content'].split()), validate=True)
        if not data or len(data) != item['size']:
            raise ValueError('Incomplete README')
        return f'https://github.com/{path}/blob/{branch}/{name}', data.decode('utf-8')
    except (OSError, subprocess.SubprocessError, ValueError, KeyError, TypeError, AttributeError) as exc:
        raise requests.RequestException(f'GitHub README fallback failed for {path}: {type(exc).__name__}') from exc


def readme(repo):
    path = repo['full_name']
    branch = repo['default_branch']
    for name in ('README.md', 'Readme.md', 'readme.md', 'README.MD', 'README'):
        url = f'https://raw.githubusercontent.com/{path}/{branch}/{name}'
        for attempt in range(3):
            try:
                response = requests.get(url, timeout=(10, 30))
                if response.status_code == 404:
                    break
                if response.status_code != 429 and response.status_code < 500:
                    response.raise_for_status()
                    if response.content.strip():
                        return f'https://github.com/{path}/blob/{branch}/{name}', response.content.decode('utf-8', 'replace')
                    return api_readme(path, branch)
                error = f'HTTP {response.status_code}'
            except (requests.ConnectionError, requests.Timeout) as exc:
                error = type(exc).__name__
            if attempt < 2:
                time.sleep(2 ** attempt)
        else:
            try:
                return api_readme(path, branch)
            except requests.RequestException as exc:
                raise requests.RequestException(f'{error} on {url}; {exc}') from exc
    return None, ''


def discover(add, seeds):
    from archive.model_reports import request, FIRST_PARTY
    hosts = FIRST_PARTY | {urlsplit(s['url']).hostname for s in seeds} | {'www.arxiv.org', 'export.arxiv.org'}
    states = {}
    for publisher, org in ORGS.items():
        state = states[publisher] = dict(checked_at=now(), errors=[], repositories=0, discovered=0)
        url = f'https://api.github.com/orgs/{org}/repos?per_page=100'
        repos = {}
        try:
            while url:
                response = request(url)
                batch = response.json()
                if not batch or all(r['id'] in repos for r in batch):
                    raise ValueError('Missing or repeated repository page')
                repos.update({r['id']: r for r in batch})
                url = response.links.get('next', {}).get('url')
            with ThreadPoolExecutor(4) as pool:
                jobs = [pool.submit(readme, r) for r in repos.values() if not r['fork']]
                for job in jobs:
                    try:
                        page, text = job.result()
                    except requests.RequestException as exc:
                        state['errors'].append(str(exc)[:200])
                        continue
                    state['repositories'] += 1
                    if page:
                        for report in sorted(set(links(text, page, hosts))):
                            add(report, publisher, page)
                            state['discovered'] += 1
            if not state['discovered']:
                raise ValueError('No official report links discovered')
        except (requests.RequestException, ValueError, KeyError) as exc:
            state['errors'].append(str(exc)[:200])
    return states
