"""Export current, reviewed bilingual reading data for the six-publisher website."""
import argparse,hashlib,json,re
from datetime import datetime,timezone
from pathlib import Path
from archive.pipeline import ROOT,read_json,write_json,summary_current
from archive.publishers import PUBLISHERS
from archive.summaries import read_summary
from archive.english_summaries import read_english,current as english_current
from archive.classification import current as classified
from archive.reader import split_frontmatter

KEYWORDS = {
 'agents': ('智能体','Agents',r'\bagent(?:ic|s)?\b|智能体'),
 'coding': ('编程','Coding',r'\bcod(?:ing|e|ex)\b|software engineer|编程'),
 'office': ('办公协作','Office & collaboration',r'\b(?:workspace|spreadsheet|slides|meeting|documents|office|gmail|sheets|calendar)\b|办公|会议|文档|表格'),
 'multimodal': ('多模态','Multimodal',r'\b(?:multimodal|image|video|audio|speech|vision)\b|多模态'),
 'biology': ('生物与医疗','Biology & health',r'\b(?:biology|biological|genom\w*|clinical|medical|healthcare|drug discovery|protein\w*)\b|生物|医疗|药物'),
 'safety': ('安全与对齐','Safety & alignment',r'\b(?:safety|alignment|cybersecurity|interpretability|red.team)\b|安全|对齐'),
 'open-models': ('开放模型','Open models',r'open.weight|open.source model|开放权重|开源模型'),
 'enterprise': ('企业应用','Enterprise',r'\b(?:enterprise|business|customer|workflow)\b|企业|工作流'),
 'science': ('科学研究','Science',r'\b(?:scientific|science|mathematics|physics|chemistry|theorem)\b|科学研究|数学|物理'),
}


def chinese_item(path):
    try:
        return read_summary(path)[1]
    except (ValueError,KeyError):
        # Earlier human-reviewed summaries use plain labels, without frontmatter anchors.
        _,body=split_frontmatter(path.read_text())
        body=body.strip()
        title,body=body.split('\n\n',1)
        summary,body=re.split(r'\n\n(?:\*\*)?(?:阅读价值|研究价值|应用价值)：(?:\*\*)?',body,maxsplit=1)
        value,body=re.split(r'\n\n(?:\*\*)?(?:证据与限制|证据限制)：(?:\*\*)?',body,maxsplit=1)
        limitations=body.rsplit('\n\n[原文](',1)[0]
        return dict(title_zh=title.removeprefix('# '),summary=summary,value=value,limitations=limitations)


def export(root=ROOT):
    from archive.english_review import reviewed
    records=read_json(root/'state/catalog.json',{}); classifications=read_json(root/'state/classifications.json',{}); items=[]; hidden=0
    for r in records.values():
        if r.get('status')!='archived':continue
        if r.get('kind') == 'model_report':
            from archive.report_ownership import cached
            proof = cached(r, root)
            if not proof or proof['publisher'] != r['publisher']:
                raise ValueError('Report ownership review required before export: ' + r['id'])
        if not (summary_current(r) and english_current(r,root) and classified(r,classifications.get(r['id'],{}),root) and reviewed(r,root)):
            hidden+=1;continue
        try:
            zh=chinese_item(root/r['path']/'summary.zh.md');_,en=read_english(root/r['path']/'summary.en.md')
        except (ValueError,KeyError):
            hidden+=1;continue
        def lang(row,title):return dict(title=row[title],summary=row['summary'],value=row['value'],limitations=row['limitations'])
        title_text=' '.join([en['title_en'],en['summary'],zh['title_zh'],zh['summary']])
        item=dict(id=r['id'],publisher=r['publisher'],date=r.get('published_at'),kind='report' if r.get('kind')=='model_report' else 'blog',
            tags=r.get('tags',[]),keywords=[k for k,(_,_,pattern) in KEYWORDS.items() if re.search(pattern,title_text,re.I)],
            url=r.get('canonical_url') or r['url'],zh=lang(zh,'title_zh'),en=lang(en,'title_en'),
            source_hash=r['content_hash'],read_minutes=max(1,round(r.get('word_count',0)/220)))
        items.append(item)
    items.sort(key=lambda x:(x['date'] or '',x['id']),reverse=True)
    publishers=[];source_states=read_json(root/'state/sources.json',{})
    from archive.coverage import historical_ready
    for id,props in PUBLISHERS.items():
        rows=[r for r in items if r['publisher']==id];dates=[r['date'] for r in rows if r['date']]
        publishers.append(dict(id=id,**props,count=len(rows),blogs=sum(r['kind']=='blog' for r in rows),reports=sum(r['kind']=='report' for r in rows),
            earliest=min(dates) if dates else None,latest=max(dates) if dates else None,
            coverage='historical' if historical_ready(id,records,items,source_states) else 'recent'))
    content_hash=hashlib.sha256(json.dumps(items,ensure_ascii=False,sort_keys=True).encode()).hexdigest()
    return dict(schema=1,revision=content_hash,generated_at=datetime.now(timezone.utc).isoformat(timespec='seconds'),
        publishers=publishers,keywords=[dict(id=k,zh=z,en=e) for k,(z,e,_) in KEYWORDS.items()],items=items,
        update=dict(schedule='08:30 Asia/Shanghai',interval_hours=24),coverage=dict(excluded_unreviewed=hidden))


def main():
    p=argparse.ArgumentParser();p.add_argument('--output',type=Path,default=ROOT/'.cache/site/catalog.json');args=p.parse_args()
    value=export();write_json(args.output,value);print(json.dumps(dict(items=len(value['items']),publishers={p['id']:p['count'] for p in value['publishers']},revision=value['revision'])))
if __name__=='__main__':main()
