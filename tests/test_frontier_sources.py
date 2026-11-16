from archive.pipeline import canonical,article_id,extract
from archive.frontier_sources import public_date,clean_custom_markdown,discover

def test_qwen_content_id_is_not_dropped_with_tracking():
 assert canonical('https://qwen.ai/blog?id=qwen4-max&utm_source=x')=='https://qwen.ai/blog?id=qwen4-max'
 assert article_id('https://qwen.ai/blog?id=qwen4-max')!=article_id('https://qwen.ai/blog?id=qwen3.8')
 assert canonical('https://openai.com/index/test/?utm_source=x')=='https://openai.com/index/test'

def test_chinese_publisher_dates_use_local_calendar():
 assert public_date(1794758400)=='2026-11-16'
 assert public_date(1794153600000)=='2026-11-09'

def test_seed_date_only_from_visible_label():
 html='<html><head><title>Seedream</title></head><body><h1>Seedream</h1><p>Date 2026-11-09 Category Visual</p><article>New model</article></body></html>'
 assert extract(html,'https://seed.bytedance.com/en/blog/seedream')['published_at']=='2026-11-09'

def test_hunyuan_keeps_evidence_removes_presentation_and_signatures():
 source='@@@testimonial\ncontent = "WorkBuddy reports a 70% time reduction."\nlogo = "https://example.com/x?q-sign-secret=value"\n@@@\nActual paragraph.'
 result=clean_custom_markdown(source)
 assert '70% time reduction' in result and 'Actual paragraph.' in result
 assert 'q-sign' not in result and '@@@' not in result
