"""Discover report links from the publishers' official repository READMEs."""
from concurrent.futures import ThreadPoolExecutor
import re
from urllib.parse import urljoin, urlsplit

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


def readme(repo):
    path = repo['full_name']
    branch = repo['default_branch']
    for name in ('README.md', 'Readme.md', 'readme.md', 'README.MD', 'README'):
        response = requests.get(f'https://raw.githubusercontent.com/{path}/{branch}/{name}', timeout=(10, 30))
        if response.status_code == 404:
            continue
        response.raise_for_status()
        return f'https://github.com/{path}/blob/{branch}/{name}', response.content.decode('utf-8', 'replace')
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
            with ThreadPoolExecutor(8) as pool:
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
