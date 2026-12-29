import json
from pathlib import Path
from unittest.mock import Mock

import requests
import pytest
import yaml

from archive.pipeline import canonical, article_id, accepted, extract, classify, fetch_article, date_value, summary_current, discovery_health


def test_openai_public_page_retries_with_browser_transport(monkeypatch):
    from archive import pipeline as p
    denied = Mock(status_code=403)
    success = Mock(status_code=200)
    monkeypatch.setattr(p.requests, 'get', Mock(return_value=denied))
    browser = Mock(return_value=success)
    monkeypatch.setattr(p.browser_requests, 'get', browser)
    client = p.Client()
    assert client.get('https://openai.com/index/new-blog', check_robots=False) is success
    assert browser.call_args.args == ('https://openai.com/index/new-blog',)
    assert client.get('https://example.com/private', check_robots=False) is denied
    assert browser.call_count == 1


def test_browser_transport_cannot_bypass_robots(monkeypatch):
    from archive import pipeline as p
    import pytest
    client = p.Client()
    client.robots['openai.com'] = Mock(can_fetch=Mock(return_value=False))
    browser = Mock()
    monkeypatch.setattr(p.browser_requests, 'get', browser)
    with pytest.raises(RuntimeError, match='robots.txt'):
        client.get('https://openai.com/index/new-blog')
    browser.assert_not_called()


def test_html_robots_challenge_does_not_allow_discovery(monkeypatch):
    from archive import pipeline as p
    import pytest
    challenge = Mock(status_code=200, text='\n<script>challenge</script>', encoding='utf-8')
    request = Mock(return_value=challenge)
    monkeypatch.setattr(p.requests, 'get', request)

    with pytest.raises(RuntimeError, match='robots.txt returned markup'):
        p.Client().get('https://www.tencent.com/post-sitemap.xml')

    request.assert_called_once()
    assert request.call_args.args == ('https://www.tencent.com/robots.txt',)


def test_qwen_default_homepage_redirect_does_not_block_public_blog(monkeypatch):
    from archive import pipeline as p

    robots = Mock(status_code=200, url='https://qwen.ai/', encoding='utf-8',
                  headers={'Content-Type': 'text/html; charset=utf-8'},
                  history=[Mock(status_code=302, url='https://qwen.ai/robots.txt',
                                headers={'Location': '/'})],
                  text='<html><head><title>Qwen</title><meta property="og:title" content="Qwen"></head></html>')
    article = Mock(status_code=200, encoding='utf-8')
    request = Mock(side_effect=[robots, article])
    monkeypatch.setattr(p.requests, 'get', request)

    client = p.Client()
    assert client.get('https://qwen.ai/api/v2/article/retrieval?language=en-US') is article
    with pytest.raises(RuntimeError, match='robots.txt'):
        client.get('https://qwen.ai/private')
    assert request.call_count == 2


@pytest.mark.parametrize(('markup', 'location', 'final_url'), [
    ('<title>Access Denied</title>', '/', 'https://qwen.ai/'),
    ('<title>Qwen</title>', '/blocked', 'https://qwen.ai/blocked'),
    ('<title>Qwen</title>', 'https://example.org/', 'https://example.org/'),
])
def test_unrecognized_qwen_robots_markup_blocks_requests(monkeypatch, markup, location, final_url):
    from archive import pipeline as p

    response = Mock(status_code=200, url=final_url, encoding='utf-8', text=markup,
                    headers={'Content-Type': 'text/html'},
                    history=[Mock(status_code=302, url='https://qwen.ai/robots.txt',
                                  headers={'Location': location})])
    request = Mock(return_value=response)
    monkeypatch.setattr(p.requests, 'get', request)

    with pytest.raises(RuntimeError, match='robots.txt returned markup'):
        p.Client().get('https://qwen.ai/blog?id=sample')
    request.assert_called_once()


def test_qwen_uses_robot_directives_when_available(monkeypatch):
    from archive import pipeline as p

    response = Mock(status_code=200, encoding='utf-8',
                    text='User-agent: *\nDisallow: /api/v2/article/')
    request = Mock(return_value=response)
    monkeypatch.setattr(p.requests, 'get', request)

    with pytest.raises(RuntimeError, match='robots.txt disallows URL'):
        p.Client().get('https://qwen.ai/api/v2/article/retrieval')
    request.assert_called_once()


def test_tracking_and_redirect_host_normalization():
    assert canonical('http://anthropic.com/news/test/?utm_source=x#part') == 'https://www.anthropic.com/news/test'
    assert article_id('https://openai.com/index/test/?utm=x') == article_id('https://openai.com/index/test')


def test_tencent_article_uses_its_published_domain_and_decodes_the_title(monkeypatch):
    from archive import pipeline as p

    original = 'https://www.tencent.com/tencent-launches-hy4'
    fetch_url = 'https://www.tencent.net.cn/tencent-launches-hy4/'
    response = Mock(url=fetch_url, status_code=200, text='article', headers={'Content-Type': 'text/html'})
    client = Mock()
    client.get.return_value = response
    monkeypatch.setattr(p, 'extract', Mock(return_value=dict(
        title='The World&#8217;s Model', body='Substantive details about model evaluation and limits. ' * 6,
        resources=[], published_at='2026-11-04', canonical_url=original, description=None,
    )))
    rec, _, event = p.fetch_article(dict(id='test', source='tencent-news', url=original), client, {})
    assert event == 'new'
    assert rec['title'] == 'The World’s Model'
    assert rec['canonical_url'] == original
    client.get.assert_called_once_with(fetch_url, {})


def test_tencent_newsroom_uses_the_local_publication_day():
    html = '''<html><head><meta property="article:published_time"
              content="2024-09-04T20:14:54+00:00"></head>
              <body><article><h1>Tencent launch news</h1></article></body></html>'''
    item = extract(html, 'https://www.tencent.net.cn/tencent-launch-news/')
    assert item['published_at'] == '2024-09-05'


def test_scope_rejects_localized_and_navigation_pages():
    sources = yaml.safe_load(Path('config/sources.yaml').read_text())['sources']
    oa = sources[0]
    assert accepted('https://openai.com/index/example', oa)
    assert not accepted('https://openai.com/zh-Hans/index/example', oa)
    assert not accepted('https://openai.com/pricing', oa)
    an = sources[2]
    assert not accepted('https://www.anthropic.com/research/team', an)
    assert accepted('https://www.anthropic.com/research/real-paper', an)
    assert accepted('https://www.anthropic.com/conjectures', an)
    assert not accepted('https://www.anthropic.com/conjectures/other', an)


def test_publication_not_confused_with_modification():
    html = '''<html lang="en"><head><script type="application/ld+json">{
    "@type":"BlogPosting", "headline":"Original title", "datePublished":"2020-01-03T00:00:00Z",
    "dateModified":"2026-11-13T00:00:00Z"}</script></head><body><article><h1>Title</h1><p>Research.</p></article></body></html>'''
    result = extract(html, 'https://openai.com/index/test')
    assert result['published_at'] == '2020-01-03'
    assert result['modified_at'] == '2026-11-13'
    assert date_value('Fri, 13 Nov 2026 00:00:00 GMT') == '2026-11-13'
    assert date_value('2026-99-99') is None


def test_missing_date_stays_unknown():
    result = extract('<html><h1>Test</h1><p>Copyright 2026</p></html>', 'https://openai.com/index/test')
    assert result['published_at'] is None


def test_failure_preserves_existing_archive():
    record = {'url': 'https://openai.com/index/test', 'content_hash': 'old', 'status': 'archived'}
    client = Mock()
    client.get.side_effect = requests.Timeout('timeout')
    updated, body, event = fetch_article(record, client, {})
    assert event == 'failed' and body is None
    assert updated['status'] == 'archived'
    assert updated['content_hash'] == 'old'
    assert record.get('last_error') is None


def test_not_modified_does_not_create_revision():
    client = Mock()
    client.get.return_value.status_code = 304
    record = {'url': 'https://openai.com/index/test', 'content_hash': 'old', 'status': 'archived', 'etag': 'v1', 'extractor_version': 2}
    updated, body, event = fetch_article(record, client, {})
    assert event == 'unchanged' and body is None
    assert updated['content_hash'] == 'old'
    assert client.get.call_args.args[1] == {'If-None-Match': 'v1'}


def test_model_biology_not_life_sciences_by_title_alone():
    topics = yaml.safe_load(Path('config/topics.yaml').read_text())
    tags, _ = classify('On the biology of a language model', 'Interpretability research', '', topics)
    assert 'llm' in tags and 'life-sciences' not in tags
    tags, _ = classify('Protein design', 'Antibody drug discovery', '', topics)
    assert 'life-sciences' in tags


def test_explicit_research_byline_date():
    result = extract('<html><h1>Research</h1><div class="section-authors">A. Scientist<div>July 8, 2026</div></div></html>', 'https://alignment.anthropic.com/2026/test/')
    assert result['published_at'] == '2026-07-08'
    assert result['date_source'] == 'visible_article_header'


def test_related_card_date_cannot_replace_publication_date():
    html = '<html><main><p>December 11, 2015</p><h1>Introducing OpenAI</h1><article>Original article</article><aside><time datetime="2024-03-13">Related post</time></aside></main></html>'
    result = extract(html, 'https://openai.com/index/introducing-openai')
    assert result['published_at'] == '2015-12-11'
    assert result['date_source'] == 'visible_article_header'
    result = extract('<html><h1>Original</h1><aside><time datetime="2024-03-13">Other</time></aside></html>', 'https://openai.com/index/unknown')
    assert result['published_at'] is None


def test_summary_becomes_stale_when_original_changes(tmp_path, monkeypatch):
    import archive.pipeline as p
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    folder = tmp_path / 'article'; folder.mkdir()
    (folder / 'summary.zh.md').write_text('---\nsource_content_hash: v1\n---\n摘要')
    assert summary_current({'path':'article', 'content_hash':'v1'})
    assert not summary_current({'path':'article', 'content_hash':'v2'})


def test_reading_word_count_ignores_urls_and_markup_but_keeps_link_labels():
    from archive.pipeline import reading_word_count
    body = ('[Google Calendar](https://example.org/path/to/file?x=1) '
            '<a href="https://example.org/a/b/c">Play Store</a> 官方日历 '
            '[https://example.org/docs](https://example.org/docs)')
    assert reading_word_count(body) == 6


def test_recount_requeues_short_summary_even_with_unchanged_hash(tmp_path, monkeypatch):
    import archive.pipeline as p
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    rec = dict(path='article', content_hash='v1', word_count=149)
    folder = tmp_path / rec['path']
    folder.mkdir()
    path = folder / 'summary.zh.md'
    template = '---\nsource_content_hash: v1\nsource_anchor: example\n---\n\n# 标题\n\n{}\n\n**阅读价值：**说明'
    path.write_text(template.format('文' * 59))
    assert p.summary_current(rec)
    rec['word_count'] = 150
    assert not p.summary_current(rec)
    path.write_text(template.format('文' * 60))
    assert p.summary_current(rec)


def test_extractor_upgrade_bypasses_http_cache(monkeypatch):
    import archive.pipeline as p
    body = 'A scientific study with measured evidence and clearly reported limitations. ' * 20
    monkeypatch.setattr(p, 'extract', lambda html, url: dict(title='Study', body=body, published_at='2020-01-01', date_source='structured_metadata', canonical_url=url, description='Study', resources=[]))
    client = Mock()
    response = client.get.return_value
    response.status_code = 200
    response.headers = {'Content-Type': 'text/html'}
    response.url = 'https://openai.com/index/test'
    response.text = '<html>study</html>'
    rec = dict(url=response.url, content_hash='old', status='archived', etag='same-server-document', extractor_version=1)
    updated, _, _ = fetch_article(rec, client, {})
    assert client.get.call_args.args[1] == {}
    assert updated['extractor_version'] == 2
    assert updated['published_at'] == '2020-01-01'


def test_redundant_endpoint_failure_is_visible_but_not_total_outage():
    assert discovery_health(100, [{'url':'listing', 'error':'403'}], 100) == 'degraded'
    assert discovery_health(0, [{'error':'offline'}], 100) == 'failed'
    assert discovery_health(20, [], 100) == 'failed'
    assert discovery_health(100, [], 100) == 'healthy'


def test_reader_pages_exclude_diagnostics_but_retries_remain(tmp_path, monkeypatch):
    import archive.pipeline as p
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    (tmp_path / 'state').mkdir()
    (tmp_path / 'config').mkdir()
    (tmp_path / 'config/topics.yaml').write_text('{}')
    records = {
        'saved': dict(id='saved', source='openai', publisher='openai', status='archived',
                      title='Available article', url='https://openai.com/index/saved',
                      last_error='403 Client Error: Forbidden'),
        'missing': dict(id='missing', source='openai', publisher='openai', status='pending',
                        title='Unavailable article', url='https://openai.com/index/missing',
                        last_error='incomplete extraction: 11 words'),
    }
    states = {'openai': {'errors': [{'url': 'https://openai.com/news/', 'error': '403 Client Error'}]}}
    p.publish(records, states, {'new': ['saved', 'missing'], 'updated': [], 'failed': ['missing']},
              '2026-11-13T00:00:00+00:00', 'daily')
    coverage = (tmp_path / 'reports/coverage.md').read_text()
    digest = next((tmp_path / 'digests').glob('*/*/*-openai.md')).read_text()
    assert '**1 篇**' in coverage
    assert 'Available article' in digest
    for text in (coverage, digest):
        for internal in ('403', 'incomplete extraction', 'Unavailable article',
                         '待处理', '发现入口异常', 'partial', '运行状态'):
            assert internal not in text
    pending = [json.loads(line) for line in (tmp_path / 'state/pending.jsonl').read_text().splitlines()]
    assert len(pending) == 2
    assert pending[0]['last_error']
    assert json.loads((tmp_path / 'reports/latest-run.json').read_text())['status'] == 'partial'
    assert records['saved']['last_error'] == '403 Client Error: Forbidden'
    exported = [json.loads(line) for line in (tmp_path / 'indexes/all.jsonl').read_text().splitlines()]
    assert len(exported) == 1 and exported[0]['id'] == 'saved'
    assert 'last_error' not in exported[0] and 'status' not in exported[0]


def test_digest_uses_original_when_saved_summary_is_stale(tmp_path, monkeypatch):
    import archive.pipeline as p
    monkeypatch.setattr(p, 'ROOT', tmp_path)
    folder = tmp_path / 'articles/openai/2026/a'
    folder.mkdir(parents=True)
    (folder / 'summary.zh.md').write_text('---\nsource_content_hash: old\n---\n旧摘要')
    (folder / 'README.md').write_text('# 旧摘要\n')
    rec = dict(id='a', publisher='openai', status='archived', path='articles/openai/2026/a',
               content_hash='new', title='Updated article', url='https://example.org/a')
    digest = tmp_path / 'digests/2026/11/13.json'
    digest.parent.mkdir(parents=True)
    p.write_digest({'a': rec}, digest, dict(date='2026-11-13', new=[], updated=['a']))
    text = digest.with_name('13-openai.md').read_text()
    assert '[Updated article](https://example.org/a)' in text
    assert 'articles/openai/2026/a/README.md' not in text


def test_changelog_collects_dated_entry_without_related_updates():
    from archive import pipeline as p
    import yaml
    source = next(s for s in yaml.safe_load((p.ROOT / 'config/sources.yaml').read_text())['sources'] if s['id'] == 'claude')
    url = 'https://claude.com/changelog/claude-comes-to-apple-watch'
    assert p.accepted(url, source)
    assert not p.accepted('https://claude.com/changelog', source)
    page = """<main><div class="Changelog__postKicker">Dec 1, 2026</div><h1>Claude on Apple Watch</h1>
    <article><div class="w-richtext"><p>Start a voice conversation from your wrist.</p></div></article>
    <aside>Earlier updates: Nov 30, 2026 <a href="https://github.com/other/example">Unrelated link</a></aside></main>"""
    item = p.extract(page, url)
    assert item['published_at'] == '2026-12-01'
    assert 'from your wrist' in item['body']
    assert 'Earlier updates' not in item['body']
    assert not item['resources']


def test_claude_feed_is_not_an_article():
    source = dict(host='claude.com', paths=['^/resources/articles/[^/]+$', '^/changelog/[^/]+$'])
    assert not accepted('https://claude.com/resources/articles/rss.xml', source)
    assert accepted('https://claude.com/resources/articles/using-rss', source)
    assert accepted('https://claude.com/changelog/claude-comes-to-apple-watch', source)


def test_alignment_sections_merge_overlaps_and_detect_empty_listing():
    from archive.pipeline import discover
    source = next(s for s in yaml.safe_load(Path('config/sources.yaml').read_text())['sources']
                  if s['id'] == 'alignment')
    base = 'https://alignment.anthropic.com/'
    pages = {
        base: '<a href="2024/older/index.html">Older</a><a href="/fellows/">Fellows</a>',
        base+'fellows/': '<a href="../2024/older/">Older</a><a href="../2026/new/">New</a>',
        base+'reports/': '<a href="a-report/">Report</a>',
        base+'training/': '<a href="evaluations/">Evaluations</a>',
    }
    client = Mock()
    client.get.side_effect = lambda url: Mock(content=pages[url].encode())
    found, errors = discover(source, client)
    assert not errors
    assert set(found) == {base+slug for slug in ('2024/older','2026/new','reports/a-report','training/evaluations')}
    assert found[base+'2024/older']['discovered_via'] == [base, base+'fellows/']
    assert article_id(base+'2024/older/index.html') == article_id(base+'2024/older/')
    assert canonical('https://example.org/2024/older/index.html').endswith('/index.html')
    pages[base+'reports/'] = '<a href="/">Articles</a>'
    _, errors = discover(source, client)
    assert [e['url'] for e in errors] == [base+'reports/']


def test_claude_launch_uses_published_label_not_an_unrelated_date():
    url = 'https://www.anthropic.com/claude-opus-5-6-and-sonnet-5-6'
    html = '''<main><h1>Model launch</h1><dl>
    <div><dt>Updated</dt><dd><time datetime="2026-12-22">December 22</time></dd></div>
    <div><dt>Published</dt><dd><time datetime="2026-12-21">December 21</time></dd></div>
    </dl></main>'''
    assert extract(html, url)['published_at'] == '2026-12-21'
    assert not extract(html.replace('Published', 'Related'), url)['published_at']


def test_openai_heading_excludes_only_citation_links():
    page = '''<main>December 23, 2026<h1>A model 2<sup><span id="citation-top-1">
              <a href="#citation-bottom-1">1</a></span></sup></h1></main>'''
    article = extract(page, 'https://openai.com/index/example')
    assert article['title'] == 'A model 2'
    assert article['published_at'] == '2026-12-23'
    assert extract('<h1>Model 1</h1>', 'https://openai.com/index/one')['title'] == 'Model 1'


def test_changelog_pages_detect_repeats_and_keep_non_sitemap_posts():
    from archive.pipeline import discover
    base = 'https://claude.com/changelog'
    source = next(s for s in yaml.safe_load(Path('config/sources.yaml').read_text())['sources']
                  if s['id'] == 'claude')
    assert base in source['listings']
    pages = {
        base: '<a href="/changelog/a">One</a><a href="/changelog/rss.xml">Feed</a><a href="?page=2">Next</a>',
        base+'?page=2': '<a href="/changelog/b">Two</a><a href="?page=1">Previous</a>',
        source['sitemaps'][0]: f'<urlset><url><loc>{base}/a</loc></url></urlset>',
        'https://claude.com/resources/articles': '<html/>',
    }
    client = Mock()
    client.get.side_effect = lambda url: Mock(url=url, content=pages[url].encode())
    found, errors = discover(source, client)
    assert not errors and set(found) == {base+'/a', base+'/b'}
    assert found[base+'/b']['discovered_via'] == [base+'?page=2']
    pages[base+'?page=2'] = pages[base]
    assert 'repeated' in discover(source, client)[1][0]['error']
    pages[base] = '<a href="/changelog/b">Two</a>'
    assert 'missed' in discover(source, client)[1][0]['error']


def test_customer_redirect_does_not_replace_prior_case_study():
    url = 'https://claude.com/customers/example'
    client = Mock()
    client.get.return_value = Mock(status_code=200, url='https://claude.com/customers/',
                                   headers={'Content-Type':'text/html'})
    rec = dict(source='claude', url=url, status='archived', canonical_url=url, content_hash='previous')
    result, body, event = fetch_article(rec, client, {})
    assert body is None and event == 'unchanged'
    assert result['content_hash'] == 'previous' and result['canonical_url'] == url
    assert result['redirected_to'] == 'https://claude.com/customers'
    assert fetch_article(dict(source='claude', url=url, status='pending'), client, {})[2] == 'failed'
