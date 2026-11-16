"""Historical coverage is based on complete inventories and published records."""
from archive.pipeline import read_json

HISTORICAL_SOURCES={
    'google':('google-deepmind','google-gemini','google-workspace','google-chinese'),
    'qwen':('qwen',),
    'tencent':('hunyuan','tencent-news'),
    'bytedance':('bytedance-seed',),
}


def historical_ready(publisher,records,published,states):
    sources=HISTORICAL_SOURCES.get(publisher)
    if not sources:return publisher in ('openai','anthropic')
    if any(states.get(s,{}).get('discovery_health')!='healthy' for s in sources):return False
    wanted={r['id'] for r in records.values() if r['publisher']==publisher and r.get('kind')!='model_report'}
    visible={r['id'] for r in published if r['publisher']==publisher and r['kind']=='blog'}
    return bool(wanted) and wanted==visible
