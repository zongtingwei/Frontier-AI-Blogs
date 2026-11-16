"""Seed recent official blogs; daily discovery continues the inventory."""
from concurrent.futures import ThreadPoolExecutor,as_completed
import argparse,yaml
from archive.pipeline import ROOT,Client,discover,article_id,now,read_json,write_json,fetch_article,write_article,publish
parser=argparse.ArgumentParser();parser.add_argument('--per-source',type=int,default=8);parser.add_argument('--source',action='append');args=parser.parse_args()
sources=[s for s in yaml.safe_load((ROOT/'config/sources.yaml').read_text())['sources'] if s['publisher'] not in ('openai','anthropic') and (not args.source or s['id'] in args.source)]
client=Client();records=read_json(ROOT/'state/catalog.json',{});states=read_json(ROOT/'state/sources.json',{});topics=yaml.safe_load((ROOT/'config/topics.yaml').read_text());events=dict(new=[],updated=[],failed=[]);started=now();queue=[]
for s in sources:
 found,errors=discover(s,client);print(s['id'],len(found),'errors',errors,flush=True)
 states[s['id']]=dict(last_attempt_at=now(),last_success_at=now() if not errors else None,discovered_this_run=len(found),errors=errors,discovery_health='healthy' if found and not errors else 'degraded')
 items=sorted(found.values(),key=lambda r:r.get('published_at') or r.get('sitemap_lastmod') or '',reverse=True)
 for item in items[:args.per_source]:
  rid=article_id(item['url'])
  if rid in records and records[rid]['status']=='archived':
   if item.get('published_at'):
    records[rid].update(published_at=item['published_at'],feed_published_at=item['published_at'],date_source='official_feed');write_article(records[rid],None)
   continue
  rec=dict(id=rid,source=s['id'],publisher=s['publisher'],status='pending',first_seen_at=now(),**item)
  if item.get('published_at'):rec.update(feed_published_at=item['published_at'],date_source='official_feed')
  records[rid]=rec;queue.append(rec)
write_json(ROOT/'state/catalog.json',records);write_json(ROOT/'state/sources.json',states)
with ThreadPoolExecutor(max_workers=8) as pool:
 for future in as_completed([pool.submit(fetch_article,r,client,topics) for r in queue]):
  rec,body,event=future.result();records[rec['id']]=rec;write_article(rec,body)
  if event in events:events[event].append(rec['id'])
  print(event,rec['publisher'],rec.get('published_at'),rec.get('title'),rec.get('last_error') or '',flush=True)
write_json(ROOT/'state/catalog.json',records);publish(records,states,events,started,'frontier-bootstrap')
