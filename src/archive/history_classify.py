"""Prepare reviewed classification caches while historical ingestion is running.

This worker never writes the catalog; classification.complete applies the caches
after ingestion, checking source hashes again.
"""
import argparse
import os
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
import time
from archive import classification as c
from archive.pipeline import ROOT, read_json


PROVIDER=os.environ.get('HISTORY_SUMMARY_PROVIDER','kimi')
def prepare(batch, key):
    missing = [r for r in batch if not c.valid(read_json(ROOT/'.cache/classification'/(c.signature(r)+'.draft.json'),{}).get('result'),r,c.original(r))]
    if missing:
        c.request_batch(missing,key,PROVIDER)
    drafted = [r for r in batch if c.valid(read_json(ROOT/'.cache/classification'/(c.signature(r)+'.draft.json'),{}).get('result'),r,c.original(r))]
    return len(c.request_batch(drafted,key,PROVIDER,review=True)) if drafted else 0


def main():
    p=argparse.ArgumentParser();p.add_argument('--credentials-docx',type=Path,required=True);p.add_argument('--workers',type=int,default=12);p.add_argument('--shard-index',type=int,default=0);p.add_argument('--shard-count',type=int,default=1);args=p.parse_args()
    key=c.credentials(args.credentials_docx,PROVIDER);attempts={}
    while True:
        entries=read_json(ROOT/'state/classifications.json',{})
        rows=[r for r in read_json(ROOT/'state/catalog.json',{}).values() if r.get('status')=='archived' and r.get('kind')!='model_report' and r['publisher'] in ('google','qwen','tencent','bytedance')]
        pending=[r for r in rows if attempts.get(r['id'],0)<2 and int(r['id'][-2:],16)%args.shard_count==args.shard_index and not c.current(r,entries.get(r['id'],{})) and not c.current(r,read_json(ROOT/'.cache/classification'/(c.signature(r)+'.review.json'),{}))]
        if not pending:
            if (ROOT/'.cache/history-ingestion.done').exists():break
            time.sleep(10);continue
        print(f'classify backlog {len(pending)}',flush=True)
        with ThreadPoolExecutor(max_workers=args.workers) as pool:
            futures={pool.submit(prepare,b,key):b for b in c.batches(pending,ROOT,8)}
            done=0
            for f in as_completed(futures):
                done+=f.result()
                for r in futures[f]:attempts[r['id']]=attempts.get(r['id'],0)+1
                print(f'classify reviewed {done}/{len(pending)}',flush=True)


if __name__=='__main__':main()
