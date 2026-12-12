"""Publish verified data on top of the current Pages UI and check the live release."""
import base64
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
import time

import requests

from archive import daily
from archive.pipeline import read_json
from archive.publishers import PUBLISHERS

REPOSITORY = 'zongtingwei/Frontier-AI-Blogs'
SITE = 'https://zongtingwei.github.io/Frontier-AI-Blogs/'
REMOVED = re.compile(r"""<footer\b|(?:id|class)=["'][^"']*\b(?:update-status|method-button|footer-brand|footer-note|live-dot)\b""")
SCRIPT = re.compile(r'src="(\./app\.js\?v=[^"]+)"')


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(catalog, vectors, expected, final):
    items = catalog['items']
    revision = catalog['revision']
    digest = hashlib.sha256(json.dumps(items, ensure_ascii=False, sort_keys=True).encode()).hexdigest()
    require(digest == revision == vectors['revision'], 'Mismatched catalog or vector revision')
    ids = [row['id'] for row in items]
    require(ids == vectors['ids'] and len(ids) == len(set(ids)), 'Search IDs differ')
    require(len(base64.b64decode(vectors['data'], validate=True)) == len(ids) * vectors['dimensions'],
            'Incomplete vector data')
    require(vectors['dimensions'] == 384 and vectors['encoding'] == 'int8-base64', 'Unexpected vector format')
    for kind in ('blog', 'report'):
        require({r['publisher'] for r in items if r['kind'] == kind} == set(PUBLISHERS), 'Missing publisher: ' + kind)
    if final:
        require(len(ids) == expected and not catalog['coverage']['excluded_unreviewed'], 'Incomplete final export')
    require(not any(k['id'] == 'reasoning' for k in catalog['keywords']), 'Removed topic returned')
    require(not any('reasoning' in row['keywords'] for row in items), 'Removed keyword returned')
    require(any('claude-comes-to-apple-watch' in row['url'] for row in items), 'Missing Claude Changelog control')


def check_ui(html, script, revision):
    require(not REMOVED.search(html + script), 'Removed footer returned')
    require("cache:'no-cache'" in script, 'Missing cache policy')
    for name in ('catalog', 'vectors'):
        require(f'./data/{name}.json?v={revision}' in script, 'Stale resource version')


def package(folder, catalog, vectors):
    revision = catalog['revision']
    app = (folder / 'app.js').read_text()
    html = (folder / 'index.html').read_text()
    for name, value in [('catalog', catalog), ('vectors', vectors)]:
        path = folder / 'data' / (name + '.json')
        current = read_json(path, {})
        if name == 'catalog':
            current.pop('generated_at', None)
            same = current == {k:v for k,v in value.items() if k != 'generated_at'}
        else:
            same = current == value
        if not same:
            path.write_text(json.dumps(value, ensure_ascii=False, separators=(',', ':')))
        app, n = re.subn(r"""\./data/""" + name + r"""\.json\?v=[^"']+""", f'./data/{name}.json?v={revision}', app)
        require(n == 1, 'Unexpected data URL layout')
    version = hashlib.sha256((app + (folder / 'style.css').read_text()).encode()).hexdigest()[:16]
    html, n = SCRIPT.subn(f'src="./app.js?v={version}"', html)
    require(n == 1, 'Unexpected script URL layout')
    check_ui(html, app, revision)
    (folder / 'app.js').write_text(app)
    (folder / 'index.html').write_text(html)


def publish(source, runtime, catalog, vectors):
    # Keep failed packaging and pushes out of the resumable archive checkout.
    with tempfile.TemporaryDirectory(dir=runtime) as scratch:
        work = Path(scratch)
        subprocess.run(['git', 'clone', '-q', '--shared', '--no-checkout', str(source), str(work)], check=True)
        git = daily.git
        git(work, 'remote', 'set-url', 'origin', daily.REMOTE)
        git(work, 'fetch', '-q', 'origin', 'main')
        git(work, 'sparse-checkout', 'set', 'pages')
        git(work, 'checkout', '-q', '--detach', 'origin/main')
        base = git(source, 'rev-parse', 'HEAD').stdout.strip()
        git(work, 'diff', '--quiet', base, 'HEAD', '--', 'articles', 'state', 'src/archive/site_export.py')
        package(work / 'pages', catalog, vectors)
        git(work, 'add', 'pages')
        if git(work, 'diff', '--cached', '--name-only').stdout.strip():
            email = git(daily.CODE_ROOT, 'config', 'user.email').stdout.strip()
            git(work, '-c', 'user.name=zongtingwei', '-c', f'user.email={email}',
                'commit', '-q', '-m', 'site: publish reviewed archive ' + catalog['revision'][:12])
            git(work, 'push', 'origin', 'HEAD:refs/heads/main')
        return git(work, 'log', '-1', '--format=%H', '--', 'pages', '.github/workflows/pages.yml').stdout.strip()


def deployed(commit, *, retry=False):
    retried = False
    for _ in range(45):
        raw = subprocess.check_output(['gh', 'run', 'list', '--repo', REPOSITORY, '--workflow', 'pages.yml',
                                       '--branch', 'main', '--commit', commit, '--limit', '1',
                                       '--json', 'headSha,status,conclusion,url,databaseId,attempt'])
        runs = json.loads(raw)
        if runs and runs[0]['status'] == 'completed':
            run = runs[0]
            require(run['headSha'] == commit, 'Mismatched workflow')
            if retry and run['conclusion'] == 'failure' and run['attempt'] == 1:
                if not retried:
                    subprocess.run(['gh', 'run', 'rerun', str(run['databaseId']), '--repo', REPOSITORY,
                                    '--failed'], check=True)
                    retried = True
                time.sleep(8)
                continue
            require(run['conclusion'] == 'success', run['url'])
            return run['url']
        time.sleep(8)
    raise TimeoutError('No completed Pages deployment for ' + commit)


def verify(commit, revision, count, *, retry=False):
    deployment = deployed(commit, retry=retry)
    def get(path):
        response = requests.get(SITE + path, timeout=(12, 90), headers={'Cache-Control': 'no-cache'})
        response.raise_for_status()
        return response
    html = get('').text
    script = SCRIPT.search(html)
    require(script, 'Missing versioned Pages script')
    check_ui(html, get(script.group(1)[2:]).text, revision)
    catalog = get('data/catalog.json?v=' + revision).json()
    vectors = get('data/vectors.json?v=' + revision).json()
    require(catalog['revision'] == revision and len(catalog['items']) == count, 'Stale Pages deployment')
    validate(catalog, vectors, count, False)
    return dict(site_verified=True, site_count=count, site_revision=revision,
                site_deployment_commit=commit, deployment=deployment, verified_at=daily.now())


def sync(status, runtime, final):
    source = Path(status['worktree'])
    site = daily.CODE_ROOT.parent / 'frontier-ai-blogs-site'
    with daily.writer_lock(runtime / 'writer.lock'):
        require(daily.git(source, 'rev-parse', 'HEAD').stdout.strip() == status['commit'], 'Archive moved')
        require(not daily.git(source, 'status', '--porcelain').stdout, 'Archive checkout changed')
        path = runtime / 'site-catalog.json'
        if final or not path.is_file():
            daily.run_module(source, 'site_export', '--output', path)
        catalog = read_json(path, {})
        subprocess.run(['node', 'scripts/embeddings.mjs', str(path)], cwd=site, check=True)
        snapshot = read_json(site / '.cache/snapshot.json', {})
        require(snapshot['catalog'] == catalog, 'Snapshot changed during packaging')
        vectors = snapshot['vectors']
        validate(catalog, vectors, status['articles'], final)
        commit = publish(source, runtime, catalog, vectors)
    return verify(commit, catalog['revision'], len(catalog['items']), retry=True)
