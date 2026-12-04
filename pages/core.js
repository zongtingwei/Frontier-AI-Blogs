export const dayMs=86400000;
export function windowCounts(items,days,now=Date.now()){
 const end=new Date(now+8*3600000).toISOString().slice(0,10),endExclusive=Date.parse(end)+dayMs,start=endExclusive-days*dayMs,previous=start-days*dayMs;
 const current=[],prior=[];for(const r of items){if(!r.date)continue;const t=Date.parse(r.date);if(t>=start&&t<endExclusive)current.push(r);else if(t>=previous&&t<start)prior.push(r);}
 return {current,prior,start:new Date(start).toISOString().slice(0,10),end};
}
export function keywordCounts(items,keywords){return keywords.map(k=>({...k,count:items.filter(r=>r.keywords.includes(k.id)).length})).sort((a,b)=>b.count-a.count);}
export function oneEdit(a,b){if(Math.abs(a.length-b.length)>1)return false;let i=0,j=0,errors=0;while(i<a.length&&j<b.length){if(a[i]===b[j]){i++;j++;continue;}if(++errors>1)return false;if(a.length>b.length)i++;else if(a.length<b.length)j++;else{if(a[i]===b[j+1]&&a[i+1]===b[j]){i+=2;j+=2;}else{i++;j++;}}}return errors+(i<a.length||j<b.length?1:0)<=1;}
export function normalize(s){return s.toLowerCase().normalize('NFKC').replace(/[\u2010-\u2015]/g,'-');}
export function lexicalScore(item,query){
 const q=normalize(query).trim();if(!q)return 0;
 const title=normalize(item.zh.title+' '+item.en.title),body=normalize(item.zh.summary+' '+item.en.summary);
 let score=(title.includes(q)?6:0)+(body.includes(q)?2:0);
 for(const phrase of ['选择模型','模型选择','思考强度','推理强度','任务难度','办公自动化','会议纪要','药物发现','生物研究'])if(q.includes(phrase)){if(title.includes(phrase))score+=4;if(body.includes(phrase))score+=2;}
 const tokens=q.match(/[a-z0-9][a-z0-9-]*|[\u3400-\u9fff]{2,}/g)||[];
 const words=title.match(/[a-z0-9-]+/g)||[];
 for(const t of tokens){if(title.includes(t))score+=3;else if(t.length>=4&&/^[a-z]/.test(t)&&words.some(w=>oneEdit(w,t)))score+=1.8;if(body.includes(t))score+=.8;
  if(/[\u3400-\u9fff]/.test(t)&&t.length>3){let matched=0;for(let i=0;i<t.length-1;i++)if((title+' '+body).includes(t.slice(i,i+2)))matched++;score+=matched/(t.length-1);}
 }
 return score;
}
export function cosineQuantized(query,bytes,offset,dimensions=384){let dot=0,norm=0;for(let j=0;j<dimensions;j++){const x=bytes[offset+j]/127;dot+=query[j]*x;norm+=x*x;}return norm?dot/Math.sqrt(norm):0;}

export function publicationSeries(items,days,now=Date.now()){
 const window=windowCounts(items,days,now),start=Date.parse(window.start),bucketDays=Math.ceil(days/12),buckets=Math.ceil(days/bucketDays);
 const points=Array.from({length:buckets},(_,i)=>({date:new Date(start+i*bucketDays*dayMs).toISOString().slice(0,10),end:new Date(start+Math.min(days-1,(i+1)*bucketDays-1)*dayMs).toISOString().slice(0,10),count:0}));
 for(const r of window.current)points[Math.floor((Date.parse(r.date)-start)/(bucketDays*dayMs))].count++;
 return {start:window.start,end:window.end,points};
}

export function topicPublicationSeries(items,keywords,days,now=Date.now()){
 const window=windowCounts(items,days,now),axis=publicationSeries([],days,now);
 const series=keywordCounts(window.current,keywords).slice(0,6).map(k=>({...k,points:publicationSeries(window.current.filter(r=>r.keywords.includes(k.id)),days,now).points}));
 return {...axis,total:window.current.length,series};
}

// Layout only uses displayed records; links represent shared keyword topics.
export function atlasGraph(items,{focused=false,excludedKeyword=''}={}){
 let rows;
 if(focused)rows=items.slice(0,36);
 else{
  const groups=[...new Set(items.map(r=>r.publisher))].map(p=>items.filter(r=>r.publisher===p));
  rows=[];for(let i=0;rows.length<120&&groups.some(g=>g[i]);i++)for(const group of groups){if(group[i]&&rows.length<120)rows.push(group[i]);}
 }
 const nodes=rows.map((row,i)=>{const angle=i*2.3999632297,radius=43*Math.sqrt((i+.5)/Math.max(1,rows.length));return {row,id:row.id,x:50+Math.cos(angle)*radius,y:50+Math.sin(angle)*radius};});
 const edges=[];
 if(focused){
  const candidates=[],degree=nodes.map(()=>0);
  for(let a=0;a<nodes.length;a++)for(let b=a+1;b<nodes.length;b++){
   const shared=[...new Set(nodes[a].row.keywords)].filter(k=>k!==excludedKeyword&&nodes[b].row.keywords.includes(k));
   if(shared.length)candidates.push({a,b,shared});
  }
  candidates.sort((a,b)=>b.shared.length-a.shared.length||a.a-b.a||a.b-b.b);
  for(const edge of candidates)if(degree[edge.a]<2&&degree[edge.b]<2){edges.push(edge);degree[edge.a]++;degree[edge.b]++;}
  for(let iteration=0;iteration<90;iteration++){
   const forces=nodes.map(n=>({x:(50-n.x)*.008,y:(50-n.y)*.008}));
   for(let a=0;a<nodes.length;a++)for(let b=a+1;b<nodes.length;b++){
    const dx=nodes[a].x-nodes[b].x,dy=nodes[a].y-nodes[b].y,d=Math.max(.1,Math.hypot(dx,dy)),force=18/(d*d)+Math.max(0,10-d)*.16;
    forces[a].x+=dx/d*force;forces[a].y+=dy/d*force;forces[b].x-=dx/d*force;forces[b].y-=dy/d*force;
   }
   for(const {a,b} of edges){const dx=nodes[b].x-nodes[a].x,dy=nodes[b].y-nodes[a].y,d=Math.max(.1,Math.hypot(dx,dy)),force=(d-23)*.012;forces[a].x+=dx/d*force;forces[a].y+=dy/d*force;forces[b].x-=dx/d*force;forces[b].y-=dy/d*force;}
   nodes.forEach((n,i)=>{n.x=Math.max(7,Math.min(93,n.x+forces[i].x));n.y=Math.max(7,Math.min(93,n.y+forces[i].y));});
  }
 }
 return {nodes,edges,focused};
}
