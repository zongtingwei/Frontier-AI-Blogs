import {windowCounts,keywordCounts,lexicalScore,cosineQuantized,topicPublicationSeries,atlasGraph} from './core.js';
const $=s=>document.querySelector(s),esc=s=>String(s??'').replace(/[&<>"']/g,c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const state={lang:localStorage.getItem('frontier.language')==='en'?'en':'zh',view:'overview',publisher:'all',topic:'all',kind:'blog',days:0,keyword:'',query:'',page:1,semantic:true,queryVector:null,semanticStatus:'idle'};
let timelineData;let loadError=false;let catalog,vectors,vectorBytes,worker,requestId=0,timer;let saved=new Set();try{saved=new Set(JSON.parse(localStorage.getItem('frontier.saved')||'[]'));}catch{}
const t=(zh,en)=>state.lang==='zh'?zh:en;
const topicNames={llm:['大模型','Models & capabilities'],productivity:['办公生产力','Work & productivity'],'life-sciences':['生命科学','Life sciences']};
const icons={overview:'<rect x="3" y="3" width="7" height="7" rx="1"/><rect x="14" y="3" width="7" height="7" rx="1"/><rect x="3" y="14" width="7" height="7" rx="1"/><rect x="14" y="14" width="7" height="7" rx="1"/>',browse:'<path d="M4 4h6a3 3 0 0 1 3 3v14a4 4 0 0 0-4-3H4zM13 7a3 3 0 0 1 3-3h5v14h-5a3 3 0 0 0-3 3"/>',trends:'<path d="M3 3v18h18M6 15l4-5 4 3 6-8"/>',saved:'<path d="M6 3h12v18l-6-4-6 4z"/>'};
const logo={openai:'openai.svg',anthropic:'anthropic.svg',google:'google.jpeg',qwen:'qwen.png',tencent:'tencent.png',bytedance:'bytedance.png'};
const pub=id=>catalog.publishers.find(p=>p.id===id);
const pname=p=>state.lang==='en'?(p.name_en||p.name):p.name;
const badge=p=>`<span class="company-symbol" style="--company:${p.color}"><img src="./logos/${logo[p.id]}" alt="" width="20" height="20"></span>`;
const labelTopic=id=>topicNames[id]?t(...topicNames[id]):id;
const labelTag=id=>{if(id==='uncategorized')return t('其他','Other');const keyword=catalog?.keywords?.find(k=>k.id===id);return keyword?keyword[state.lang]:labelTopic(id);};
const fallbackKeywordOrder=['science','biology','safety','agents','multimodal','coding','office','enterprise','open-models'];
const displayTags=r=>{if(r.tags?.length)return r.tags;const keys=r.keywords||[],ordered=[...fallbackKeywordOrder.filter(k=>keys.includes(k)),...keys.filter(k=>!fallbackKeywordOrder.includes(k))];return ordered.slice(0,2).length?ordered.slice(0,2):['uncategorized'];};
const num=n=>n.toLocaleString(state.lang==='zh'?'zh-CN':'en-US');
const countLabel=n=>num(n)+' '+(state.kind==='blog'?t('篇博客','posts'):state.kind==='report'?t('份报告','reports'):t('条内容','records'));
function resetView(view){state.view=view;state.page=1;state.semanticStatus='idle';requestId++;state.query='';state.queryVector=null;$('#search').value='';state.keyword='';render();location.hash=view;document.body.classList.remove('menu-open');}
function applyHash(){
 const [viewPart,query='']=location.hash.slice(1).split('?'),view=['overview','browse','trends','saved'].includes(viewPart)?viewPart:'overview',params=new URLSearchParams(query);
 const publishers=new Set(['all',...catalog.publishers.map(p=>p.id)]),topics=new Set(['all',...Object.keys(topicNames)]),kinds=new Set(['blog','report','all']);
 const publisher=params.get('publisher'),topic=params.get('topic'),kind=params.get('kind');
 state.view=view;state.publisher=publisher&&publishers.has(publisher)?publisher:'all';state.topic=topic&&topics.has(topic)?topic:'all';state.kind=kind&&kinds.has(kind)?kind:'blog';state.days=0;state.keyword='';state.query='';state.queryVector=null;state.page=1;state.semanticStatus='idle';
 if($('#search'))$('#search').value='';
}
function baseItems({ignoreDays=false}={}){const allowedDates=state.days&&!ignoreDays?new Set(windowCounts(catalog.items,state.days).current.map(r=>r.id)):null;return catalog.items.filter(r=>(state.publisher==='all'||r.publisher===state.publisher)&&(state.topic==='all'||r.tags.includes(state.topic))&&(state.kind==='all'||r.kind===state.kind)&&(!state.keyword||r.keywords.includes(state.keyword))&&(!allowedDates||allowedDates.has(r.id))&&(state.view!=='saved'||saved.has(r.id)));}
function filtered(){let rows=baseItems();if(!state.query.trim())return rows;const semantic=new Map();if(state.queryVector&&vectors&&vectors.revision===catalog.revision){vectors.ids.forEach((id,i)=>semantic.set(id,cosineQuantized(state.queryVector,vectorBytes,i*384)));}const semanticFloor=Math.max(.38,Math.max(0,...semantic.values())*.72);return rows.map(r=>{const l=lexicalScore(r,state.query),s=semantic.get(r.id)||0;return {r,score:l/(l+5)*.55+Math.max(0,s)*.7,keep:l>=1.5||s>=semanticFloor}}).filter(x=>x.keep).sort((a,b)=>b.score-a.score).map(x=>x.r);}
function languageChrome(){
 document.documentElement.lang=state.lang==='zh'?'zh-CN':'en';
 document.title=t('前沿人工智能博客','Frontier AI Blogs');
 $('.brand-title').innerHTML='Learn from<br>Frontier AI Blogs';

 $('#language').textContent=t('English','Chinese');
 $('#language').setAttribute('aria-label',t('Switch to English','Switch to Chinese'));
 $('#close-reader').setAttribute('aria-label',t('关闭摘要','Close summary'));
 $('#close-method').setAttribute('aria-label',t('关闭说明','Close methodology'));
 $('#clear-search').hidden=!state.query;$('#clear-search').setAttribute('aria-label',t('清除搜索','Clear search'));$('#search').placeholder=t('搜索博客…','Search blogs…');
 $('#search').setAttribute('aria-label',t('搜索博客','Search blogs'));
 if(!catalog)$('#content').innerHTML=`<div class="${loadError?'empty':'loading'}">${loadError?t('暂时无法加载，请刷新重试。','Unable to load. Please refresh to try again.'):t('正在载入博客…','Loading blogs…')}</div>`;
}
function chrome(){
 document.body.dataset.view=state.view;document.body.classList.toggle('has-query',!!state.query);
 const titles={overview:[t('博客与研究','Blogs & research'),t('六家公司的官方博客、技术报告与模型卡。','Official blogs, technical reports and model cards from six AI companies.')],browse:[t('搜索与浏览','Search the blogs'),t('按公司、专题和日期筛选，或直接描述你想找的内容。','Filter by company, topic and date, or describe what you are looking for.')],trends:[t('发布趋势','Publishing trends'),t('按发布日期统计博客主题变化，点开数字查看来源。','Explore changes in published topics. Click through to the supporting blogs.')],saved:[t('我的收藏','Saved reading'),t('收藏保存在当前浏览器。','Bookmarks are saved in this browser.')]};
 $('#nav').innerHTML=Object.entries(icons).map(([id,path])=>`<button class="nav-item ${state.view===id?'active':''}" data-view="${id}" ${state.view===id?'aria-current="page"':''}><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5">${path}</svg>${({overview:t('总览','Overview'),browse:t('浏览博客','Browse blogs'),trends:t('主题趋势','Topic trends'),saved:t('我的收藏','Saved')})[id]}</button>`).join('');
 $('#companies').innerHTML=`<button class="company company-all ${state.publisher==='all'?'active':''}" data-company="all" aria-pressed="${state.publisher==='all'}">${t('全部','All')}</button>`+catalog.publishers.map(p=>`<button class="company ${state.publisher===p.id?'active':''}" data-company="${p.id}" aria-pressed="${state.publisher===p.id}">${badge(p)}<span class="company-label"><span class="company-name">${esc(pname(p))}</span><span class="count">${num(p.blogs)}</span></span></button>`).join('');
 $('#sources-label').textContent=t('公司','Company');$('#companies').setAttribute('aria-label',t('公司','Company'));
 $('#heading').textContent=titles[state.view][0];$('#subheading').textContent=titles[state.view][1];
 const date=new Date(catalog.generated_at);
 const stale=Date.now()-date.getTime()>36*3600000;$('#update-status').innerHTML=esc(t(stale?'数据更新超过 36 小时':'最近数据更新',stale?'Data is over 36 hours old':'Data last updated'))+'<br>'+esc(date.toLocaleString(state.lang==='zh'?'zh-CN':'en-GB',{month:'short',day:'numeric',hour:'2-digit',minute:'2-digit'}));
 $('.live-dot').style.background=stale?'#d99c43':'#27a080';$('#method-button').textContent=t('收录范围与统计方法 ↗','Coverage & methodology ↗');
 $('#clear-search').hidden=!state.query;$('#clear-search').setAttribute('aria-label',t('清除搜索','Clear search'));$('#search').placeholder=t('搜索博客…','Search blogs…');$('#search').setAttribute('aria-label',t('搜索博客','Search blogs'));
searchStatus();filters();
}
function searchStatus(){const labels={idle:'',loading:t('正在准备语义搜索，先显示关键词结果…','Preparing semantic search; showing keyword matches…'),ready:t('按相关性排序','Sorted by relevance'),error:t('当前显示关键词结果','Showing keyword matches')};$('#search-status').textContent=state.semantic?labels[state.semanticStatus]:t('按关键词搜索','Keyword search');}
const chevron='<svg viewBox="0 0 16 16" fill="none" stroke="currentColor" stroke-width="1.4" aria-hidden="true"><path d="m4 6 4 4 4-4"/></svg>';
function periodOptions(){return (state.view==='trends'?[]:[[0,t('不限日期','Any date')]]).concat([[7,t('近 7 天','Past week')],[30,t('近 30 天','Past month')],[90,t('近 90 天','Past 3 months')],[365,t('近一年','Past year')]]);}
function filters(){
 const period=state.days||(state.view==='trends'?30:0),periods=periodOptions(),label=periods.find(([n])=>n===period)?.[1];
 const topics=[['all',t('全部','All')],...Object.keys(topicNames).map(id=>[id,labelTopic(id)])];
 const kinds=[['blog',t('博客','Blogs')],['report',t('报告与模型卡','Reports & cards')],['all',t('全部','All')]];
 const active=state.publisher!=='all'||state.topic!=='all'||state.kind!=='blog'||state.days>0||state.keyword;
 $('#filters').innerHTML=`<div class="filter-topics" role="group" aria-label="${t('专题','Topic')}"><span class="filter-label">${t('专题','Topic')}</span>${topics.map(([id,name])=>`<button class="topic-tab" data-topic="${id}" aria-pressed="${state.topic===id}">${esc(name)}</button>`).join('')}</div><div class="filter-tools"><div class="kind-control" role="group" aria-label="${t('内容类型','Content type')}">${kinds.map(([id,name])=>`<button data-kind="${id}" aria-pressed="${state.kind===id}">${esc(name)}</button>`).join('')}</div><div class="period-control"><button id="period-trigger" class="period-trigger" aria-haspopup="menu" aria-expanded="false" aria-controls="period-menu"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.25" aria-hidden="true"><rect x="3" y="4.5" width="14" height="12.5" rx="2"/><path d="M6 2v5m8-5v5M3 9h14"/></svg><span>${label}</span>${chevron}</button><div class="period-menu" id="period-menu" role="menu" aria-label="${t('发布日期','Publication date')}" hidden><div class="menu-label">${t('发布日期','Publication date')}</div>${periods.map(([value,name])=>`<button role="menuitemradio" aria-checked="${value===period}" data-period="${value}" tabindex="-1"><span>${name}</span><svg viewBox="0 0 16 16" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.6"><path d="m3 8 3 3 7-7"/></svg></button>`).join('')}</div></div>${active?`<button class="filter-reset" id="reset-filters">${t('清除筛选','Clear filters')}</button>`:''}</div>${state.keyword?`<div class="active-filters"><span>${t('关键词','Keyword')}</span><button class="filter-chip" id="clear-keyword">${esc(catalog.keywords.find(k=>k.id===state.keyword)?.[state.lang]||state.keyword)} <span aria-hidden="true">×</span></button></div>`:''}`;
}
function closePeriod(restoreFocus=false){const menu=$('#period-menu');if(!menu)return;menu.hidden=true;$('#period-trigger').setAttribute('aria-expanded','false');if(restoreFocus)$('#period-trigger').focus();}
function openPeriod(edge){const menu=$('#period-menu');menu.hidden=false;$('#period-trigger').setAttribute('aria-expanded','true');const options=[...menu.querySelectorAll('[data-period]')];(edge==='first'?options[0]:edge==='last'?options.at(-1):menu.querySelector('[aria-checked="true"]')||options[0]).focus();}
function applyFilter(key,value,focusSelector){state[key]=value;state.page=1;render();if(focusSelector)$(focusSelector)?.focus();}
function bindFilters(){
 document.querySelectorAll('[data-topic]').forEach(b=>b.onclick=()=>{state.keyword='';applyFilter('topic',b.dataset.topic,`[data-topic="${b.dataset.topic}"]`);});
 document.querySelectorAll('[data-kind]').forEach(b=>b.onclick=()=>applyFilter('kind',b.dataset.kind,`[data-kind="${b.dataset.kind}"]`));
 $('#period-trigger').onclick=()=>$('#period-menu').hidden?openPeriod():closePeriod(true);
 $('#period-trigger').onkeydown=e=>{if(['ArrowDown','ArrowUp'].includes(e.key)){e.preventDefault();openPeriod(e.key==='ArrowDown'?'first':'last');}};
 $('#period-menu').onkeydown=e=>{const options=[...$('#period-menu').querySelectorAll('[data-period]')],i=options.indexOf(document.activeElement);let target;if(e.key==='Escape'){e.preventDefault();closePeriod(true);return;}if(e.key==='ArrowDown')target=(i+1)%options.length;if(e.key==='ArrowUp')target=(i-1+options.length)%options.length;if(e.key==='Home')target=0;if(e.key==='End')target=options.length-1;if(target!==undefined){e.preventDefault();options[target].focus();}};
 document.querySelectorAll('[data-period]').forEach(b=>b.onclick=()=>applyFilter('days',Number(b.dataset.period),'#period-trigger'));
 if($('#reset-filters'))$('#reset-filters').onclick=()=>{Object.assign(state,{publisher:'all',topic:'all',kind:'blog',days:0,keyword:'',page:1});render();$('[data-company="all"]').focus();};
 if($('#clear-keyword'))$('#clear-keyword').onclick=()=>{state.keyword='';state.page=1;render();$('#period-trigger').focus();};
}
document.addEventListener('click',e=>{if(!e.target.closest('.period-control'))closePeriod();});
document.addEventListener('focusin',e=>{if(!e.target.closest('.period-control'))closePeriod();});
function section(title,note='',action=''){return `<div class="section-head"><h2>${title}<small>${note}</small></h2>${action}</div>`;}
function card(r){const p=pub(r.publisher),x=r[state.lang];return `<article class="blog-card"><button class="bookmark ${saved.has(r.id)?'saved':''}" data-save="${r.id}" aria-pressed="${saved.has(r.id)}" aria-label="${saved.has(r.id)?t('取消收藏','Remove bookmark'):t('收藏','Bookmark')}"><svg viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.3" aria-hidden="true"><path d="M5 3.5h10v13l-5-3-5 3z"/></svg></button><div class="card-meta">${badge(p)}<span>${esc(pname(p))}</span><time>${r.date||t('日期未标注','Undated')}</time></div><h3 class="card-title"><button data-read="${r.id}">${esc(x.title)}</button></h3><p class="card-summary">${esc(x.summary)}</p><div class="card-footer">${displayTags(r).slice(0,2).map(tag=>`<span class="tag ${tag==='life-sciences'||tag==='biology'?'bio':''}">${labelTag(tag)}</span>`).join('')}${r.kind==='report'?`<span class="tag">${t('报告','Report')}</span>`:''}<button class="card-arrow" data-read="${r.id}" aria-label="${t('阅读摘要','Read summary')}">↗</button></div></article>`;}
function resultRow(r){const p=pub(r.publisher),x=r[state.lang];return `<article class="result-row"><button class="result-toggle" data-expand="${r.id}" aria-expanded="false" aria-controls="summary-${r.id}"><div class="result-meta">${badge(p)}<span>${esc(pname(p))}</span><time>${r.date||t('日期未标注','Undated')}</time><span class="expand-mark">+</span></div><h3>${esc(x.title)}</h3><div class="result-tags">${displayTags(r).map(k=>`<span>${labelTag(k)}</span>`).join(' · ')}</div></button><div class="result-detail" id="summary-${r.id}" hidden><p>${esc(x.summary)}</p><div class="result-actions"><button data-read="${r.id}">${t('阅读详情','Read more')} ↗</button><a href="${esc(r.url)}" target="_blank" rel="noopener">${t('官方原文','Official source')} ↗</a><button data-save="${r.id}" aria-pressed="${saved.has(r.id)}">${saved.has(r.id)?t('已收藏','Saved'):t('收藏','Save')}</button></div></div></article>`;}
function atlas(rows){
 const focused=!!(state.query.trim()||state.keyword||state.topic!=='all'||state.publisher!=='all'||state.days||state.kind!=='blog');
 const graph=atlasGraph(rows,{focused,excludedKeyword:state.keyword});
 const selected=state.query||(state.keyword?catalog.keywords.find(k=>k.id===state.keyword)?.[state.lang]:'')||(state.topic!=='all'?labelTopic(state.topic):t('全部主题','All topics'));
 const edges=graph.edges.map(({a,b,shared})=>{const from=graph.nodes[a],to=graph.nodes[b],labels=shared.map(id=>catalog.keywords.find(k=>k.id===id)?.[state.lang]||id);return `<line x1="${from.x}" y1="${from.y}" x2="${to.x}" y2="${to.y}" pathLength="100" data-from="${from.id}" data-to="${to.id}"><title>${esc(t('共同主题：','Shared topics: ')+labels.join(' · '))}</title></line>`;}).join('');
 const nodes=graph.nodes.map(({row:r,x,y})=>{const p=pub(r.publisher);return `<button class="atlas-dot atlas-tile" data-read="${r.id}" aria-pressed="false" style="left:${x}%;top:${y}%;--company:${p.color}" aria-label="${esc(pname(p)+' · '+r[state.lang].title)}">${badge(p)}</button>`;}).join('');
 return `<aside class="topic-atlas"><div class="panel-kicker">${t('主题浏览','TOPIC EXPLORER')}</div><h2>${esc(selected)}</h2><p>${focused?t('选择节点查看博客，连线表示共同主题。','Select a node to preview a blog. Lines connect shared topics.'):t('搜索或选择主题，查看相关博客。','Search or select a topic to explore related blogs.')}</p><div class="atlas-field ${focused?'atlas-network':'atlas-cloud'}"><svg class="atlas-edges" viewBox="0 0 100 100" preserveAspectRatio="none" aria-hidden="true">${edges}</svg>${nodes||`<div class="atlas-empty">${t('没有匹配内容','No matching posts')}</div>`}</div><p class="atlas-caption">${t(`显示 ${graph.nodes.length} / ${rows.length} 篇`,`Showing ${graph.nodes.length} of ${rows.length} posts`)}</p><div class="topic-links">${catalog.keywords.map(k=>`<button class="${state.keyword===k.id?'active':''}" data-keyword="${k.id}" data-window="0">${esc(k[state.lang])} ↗</button>`).join('')}</div></aside>`;
}
function animateAtlas(previous){
 if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;
 const nodes=[...document.querySelectorAll('.atlas-dot')];
 nodes.forEach((node,i)=>{const old=previous.get(node.dataset.read),left=node.style.left,top=node.style.top;
  if(old&&old.left===left&&old.top===top)return;
  const angle=i*2.3999632297,radius=43*Math.sqrt((i+.5)/Math.max(1,nodes.length));
  node.animate([{left:old?.left||`${50+Math.cos(angle)*radius}%`,top:old?.top||`${50+Math.sin(angle)*radius}%`,opacity:old?1:0,transform:'translate(-50%,-50%) scale(.5)'},{left,top,opacity:1,transform:'translate(-50%,-50%) scale(1)'}],{duration:620,delay:Math.min(i*5,160),easing:'cubic-bezier(.22,1,.36,1)'});
 });
 document.querySelectorAll('.atlas-edges line').forEach(line=>line.animate([{strokeDasharray:'100',strokeDashoffset:'100',opacity:0},{strokeDasharray:'100',strokeDashoffset:'0',opacity:1}],{duration:750,easing:'ease-out'}));
}
function analysisDays(rows){if(state.days)return state.days;const dates=rows.map(r=>Date.parse(r.date||'')).filter(Number.isFinite);if(!dates.length)return 1;return Math.max(1,Math.ceil((Date.now()+8*3600000-Math.min(...dates))/86400000)+1);}
function periodLabel(days){return state.days?t(`近 ${days} 天`,`Last ${days} days`):t('全部时间','All time');}
function stats(rows){const days=analysisDays(rows),w=windowCounts(rows,days),leaders=keywordCounts(w.current,catalog.keywords);return `<div class="stats"><div class="stat blue"><div class="stat-label">${t('所选内容','Selected records')}</div><strong>${num(rows.length)}</strong><small>${(state.kind==='blog'?t('博客 · 中英文摘要','Blogs · Chinese & English'):state.kind==='report'?t('报告与模型卡 · 中英文摘要','Reports & cards · Chinese & English'):t('博客与报告 · 中英文摘要','Blogs & reports · Chinese & English'))}</small></div><div class="stat"><div class="stat-label">${periodLabel(days)}</div><strong>${num(w.current.length)}</strong><small>${t('按官方发布日期','By official publication date')}</small></div><div class="stat"><div class="stat-label">${t('提及最多的主题','Most-mentioned topic')}</div><strong style="font-size:23px">${leaders[0]?.count?esc(leaders[0][state.lang]):'—'}</strong><small>${leaders[0]?.count?countLabel(leaders[0].count):t('暂无记录','No records')}</small></div><div class="stat"><div class="stat-label">${t('发布公司','Publishing companies')}</div><strong>${new Set(rows.map(r=>r.publisher)).size}</strong><small>${t('当前筛选结果','In the current selection')}</small></div></div>`;}
const topicColors={agents:'#9a6c31',coding:'#376aa3',office:'#2b8578',multimodal:'#b16e49',biology:'#7b873c',safety:'#8968a3','open-models':'#677b87',enterprise:'#bd5962',science:'#5d813c'};
const topicColor=id=>topicColors[id]||'#545b65';
function keywordsPanel(rows,days){const data=topicPublicationSeries(rows,catalog.keywords,days),counts=data.series,max=Math.max(...counts.map(k=>k.count),1);return `<div class="panel"><div class="panel-title">${t('内容主题','Topics')}<span class="tag">${state.days?`${days} ${t('天','DAYS')}`:t('全部','ALL')}</span></div><p class="panel-note">${countLabel(data.total)+t(' · 主题可重叠',' · Topics may overlap')}</p>${counts.map(k=>`<button class="keyword-row" data-keyword="${k.id}" data-window="${days}"><span>${esc(k[state.lang])}</span><span class="bar-track"><span class="bar-fill" style="width:${k.count/max*100}%;background:${topicColor(k.id)}"></span></span><span class="bar-number">${k.count} ↗</span></button>`).join('')}</div>`;}
function insights(rows,days){const w=windowCounts(rows,days),counts=keywordCounts(w.current,catalog.keywords),prior=keywordCounts(w.prior,catalog.keywords);const meaningful=counts.filter(k=>k.count>=3).map(k=>({...k,before:prior.find(p=>p.id===k.id).count})).sort((a,b)=>(b.count/w.current.length-b.before/Math.max(1,w.prior.length))-(a.count/w.current.length-a.before/Math.max(1,w.prior.length))).slice(0,3);
 return `<div class="panel"><div class="panel-title">${t('主题变化','Topic changes')}</div><p class="panel-note">${t('与前一时段比较，点击查看相关博客。','Compared with the previous period. Select a topic to see the posts.')}</p>${meaningful.length?meaningful.map((k,i)=>`<button class="insight" data-keyword="${k.id}" data-window="${days}"><span class="insight-number">0${i+1}</span><div class="insight-title">${esc(k[state.lang])} · ${state.days?t(`近 ${days} 天有 ${k.count} 篇提及`,`${k.count} mentions in ${days} days`):t(`全部时间有 ${k.count} 篇提及`,`${k.count} mentions across all time`)}</div><div class="insight-detail">${t(`占本期 ${Math.round(k.count/w.current.length*100)}%；前期 ${k.before}/${w.prior.length}。`,`Current share: ${Math.round(k.count/w.current.length*100)}%; previous period: ${k.before}/${w.prior.length}.`)}</div><div class="insight-example">${t('近期例子：','Recent example: ')}${esc(w.current.find(r=>r.keywords.includes(k.id))?.[state.lang].title||'')}</div><div class="insight-link">${t('查看相关博客','View posts')} ↗</div></button>`).join(''):`<p class="panel-note">${t('这段时间的博客较少，可选择更长的时间范围。','Too few posts in this period. Try a longer date range.')}</p>`}</div>`;}
function timeline(rows,days){
 const data=topicPublicationSeries(rows,catalog.keywords,days),left=35,right=660,top=18,bottom=170;
 timelineData=data;
 const peak=Math.max(1,...data.series.flatMap(k=>k.points.map(p=>p.count))),step=Math.max(1,Math.ceil(peak/4)),max=step*4;
 const x=i=>left+i*(right-left)/Math.max(1,data.points.length-1),y=n=>bottom-n/max*(bottom-top);
 const lines=data.series.map(k=>`<g class="topic-series" data-series="${k.id}" style="--series:${topicColor(k.id)}"><polyline class="chart-line" points="${k.points.map((p,i)=>`${x(i)},${y(p.count)}`).join(' ')}"/>${k.points.map((p,i)=>`<circle class="chart-dot" cx="${x(i)}" cy="${y(p.count)}" r="3" data-point-index="${i}"></circle>`).join('')}</g>`).join('');
 const tickIndexes=[...new Set([0,Math.floor((data.points.length-1)/2),data.points.length-1])];
 const hits=data.points.map((p,i)=>{const from=i? (x(i-1)+x(i))/2:left-8,to=i<data.points.length-1?(x(i)+x(i+1))/2:right+8;const label=p.date+(p.end===p.date?'':' — '+p.end)+'; '+data.series.map(k=>k[state.lang]+': '+k.points[i].count).join('; ');return `<rect class="chart-hit" x="${from}" y="${top-8}" width="${to-from}" height="${bottom-top+16}" tabindex="${i===0?0:-1}" role="button" aria-label="${esc(label)}" data-chart-index="${i}"/>`;}).join('');
 return `<div class="panel topic-timeline"><div class="panel-title">${t('主题发布趋势','Publishing trends by topic')}</div><p class="panel-note">${data.start} — ${data.end} · ${t('各时段发布数量','Publications per interval')}</p><div class="chart-legend">${data.series.map(k=>`<button data-keyword="${k.id}" data-window="${days}" style="--series:${topicColor(k.id)}"><i></i>${esc(k[state.lang])}</button>`).join('')}</div><svg class="timeline" viewBox="0 0 680 210" role="group" aria-label="${t('六个主题的发布趋势','Publication trends for six topics')}">${Array.from({length:5},(_,i)=>i*step).map(n=>`<line class="chart-grid" x1="${left}" x2="${right}" y1="${y(n)}" y2="${y(n)}"/><text class="chart-label" x="24" y="${y(n)+4}" text-anchor="end">${n}</text>`).join('')}${lines}<line class="chart-crosshair" x1="35" x2="35" y1="${top-8}" y2="${bottom+8}" hidden/>${hits}${tickIndexes.map(i=>`<text class="chart-label" x="${x(i)}" y="201" text-anchor="${i===0?'start':i===data.points.length-1?'end':'middle'}">${data.points[i].date.slice(5)}${data.points[i].end===data.points[i].date?'':'–'+data.points[i].end.slice(5)}</text>`).join('')}</svg><div id="timeline-tooltip" class="timeline-tooltip" role="tooltip" hidden></div></div>`;
}
function hideTimelineTooltip(){
 const tooltip=$('#timeline-tooltip');if(tooltip)tooltip.hidden=true;
 const guide=$('.chart-crosshair');if(guide)guide.setAttribute('hidden','');
 document.querySelectorAll('.chart-dot.is-active').forEach(dot=>{dot.classList.remove('is-active');dot.setAttribute('r','3');});
 document.querySelectorAll('.chart-hit[aria-describedby]').forEach(hit=>hit.removeAttribute('aria-describedby'));
}
function showTimelineTooltip(index){
 const data=timelineData,box=$('#timeline-tooltip'),svg=$('.topic-timeline .timeline');if(!data||!box||!data.points[index])return;
 const point=data.points[index],date=point.date+(point.end===point.date?'':' — '+point.end);
 box.innerHTML=`<div class="timeline-tooltip-date">${esc(date)}</div><div class="timeline-tooltip-unit">${t('发布数量','Publication count')}</div>${data.series.map(k=>`<div class="timeline-tooltip-row"><i style="background:${topicColor(k.id)}"></i><span>${esc(k[state.lang])}</span><strong>${num(k.points[index].count)}</strong></div>`).join('')}`;
 box.hidden=false;
 const guide=svg.querySelector('.chart-crosshair'),x=35+index*625/Math.max(1,data.points.length-1);guide.removeAttribute('hidden');guide.setAttribute('x1',x);guide.setAttribute('x2',x);
 svg.querySelectorAll('.chart-dot').forEach(dot=>{const active=Number(dot.dataset.pointIndex)===index;dot.classList.toggle('is-active',active);dot.setAttribute('r',active?'4.5':'3');});
 svg.querySelectorAll('.chart-hit').forEach(hit=>{const active=Number(hit.dataset.chartIndex)===index;hit.tabIndex=active?0:-1;if(active)hit.setAttribute('aria-describedby','timeline-tooltip');else hit.removeAttribute('aria-describedby');});
 const rect=svg.getBoundingClientRect(),panel=svg.closest('.topic-timeline').getBoundingClientRect();
 const scale=Math.min(rect.width/680,rect.height/210),plotLeft=rect.left+(rect.width-680*scale)/2,anchor=plotLeft+x*scale-panel.left;
 const width=box.offsetWidth;let left=anchor+18;if(left+width>panel.width-12)left=anchor-width-18;
 box.style.left=Math.max(12,Math.min(left,panel.width-width-12))+'px';
 box.style.top=Math.max(12,rect.top-panel.top+8)+'px';
}
function bindTimelineTooltip(){
 const chart=$('.topic-timeline .timeline');if(!chart)return;
 chart.querySelectorAll('.chart-hit').forEach(hit=>{
  const show=()=>showTimelineTooltip(Number(hit.dataset.chartIndex));
  hit.onpointerenter=show;hit.onpointermove=show;hit.onfocus=show;hit.onclick=show;
  hit.onkeydown=e=>{const index=Number(hit.dataset.chartIndex),last=timelineData.points.length-1;let target;
   if(e.key==='ArrowRight')target=Math.min(last,index+1);if(e.key==='ArrowLeft')target=Math.max(0,index-1);if(e.key==='Home')target=0;if(e.key==='End')target=last;
   if(target!==undefined){e.preventDefault();chart.querySelector(`[data-chart-index="${target}"]`).focus();}
   if(e.key==='Escape')hideTimelineTooltip();if(e.key==='Enter'||e.key===' '){e.preventDefault();show();}
  };
 });
 chart.onpointerleave=e=>{if(e.pointerType!=='touch')hideTimelineTooltip();};
 chart.onfocusout=e=>{if(!chart.contains(e.relatedTarget))hideTimelineTooltip();};
}
document.addEventListener('pointerdown',e=>{if(!e.target.closest('.topic-timeline'))hideTimelineTooltip();});
window.addEventListener('resize',hideTimelineTooltip);
function heatmap(rows,days){const current=windowCounts(rows,days).current,keys=catalog.keywords.slice(0,7),ps=catalog.publishers;const limited=ps.filter(p=>p.coverage==='recent').map(pname);const coverageNote=limited.length ? `<p class="trend-note">${esc(t(limited.join('、')+' 的历史来源覆盖尚未核实。','Historical source coverage has yet to be verified for '+limited.join(', ')+'.'))}</p>` : '';return `<div class="panel"><div class="panel-title">${t('各公司的发布主题','Publishing focus by company')}</div><p class="panel-note">${t('数字为内容数量，颜色深浅表示该主题在公司所选内容中的占比。','Counts show publications; color shows the topic’s share of each company’s selected content.')}</p><div style="overflow-x:auto"><table class="heatmap"><thead><tr><th></th>${ps.map(p=>`<th>${esc(pname(p))}</th>`).join('')}</tr></thead><tbody>${keys.map(k=>`<tr><th>${esc(k[state.lang])}</th>${ps.map(p=>{const subset=current.filter(r=>r.publisher===p.id),n=subset.filter(r=>r.keywords.includes(k.id)).length;return `<td><button data-heatmap="${p.id}" data-keyword="${k.id}" data-window="${days}" style="background:rgba(83,111,66,${n?.07+n/subset.length*.37:.025})" title="${n}/${subset.length}">${n||'—'}</button></td>`;}).join('')}</tr>`).join('')}</tbody></table></div>${coverageNote}</div>`;}
function render(){const previousAtlas=new Map([...document.querySelectorAll('.atlas-dot')].map(n=>[n.dataset.read,{left:n.style.left,top:n.style.top}]));hideAtlasPreview();languageChrome();if(!catalog)return;chrome();const rows=filtered(),days=analysisDays(rows);let html='';if(state.view==='overview'&&!state.query){html=stats(rows)+section(t('发布与主题','Publishing & topics'),periodLabel(days))+`<div class="two-columns chart-columns">${timeline(rows,days)}${keywordsPanel(rows,days)}</div>`+'<div class="section-gap"></div>'+insights(baseItems({ignoreDays:true}),days)+section(t('最新发布','Latest posts'),t('按发布日期','By publication date'),`<button data-view="browse">${t('浏览全部','Browse all')} →</button>`)+`<div class="blog-grid">${rows.slice(0,6).map(card).join('')}</div>`;}else if(state.view==='trends'&&!state.query){const all=baseItems({ignoreDays:true});html=stats(all)+timeline(all,days)+section(t('主题与来源','Topics & sources'))+`<div class="two-columns">${keywordsPanel(all,days)}${insights(all,days)}</div>`+section(t('公司 × 主题','Company × topic'))+heatmap(all,days);}else{html=`<div class="browse-layout ${state.view==='saved'?'saved-layout':''}">${state.view==='saved'?'':atlas(rows)}<section class="results-pane">`+section(state.view==='saved'?t('已收藏','Saved posts'):state.query?t('搜索结果','Search results'):(state.kind==='blog'?t('博客','Blogs'):state.kind==='report'?t('报告与模型卡','Reports & model cards'):t('全部内容','All content')),num(rows.length)+t(' 条结果',' results'))+(rows.length?`<div class="result-list">${rows.slice(0,state.page*24).map(resultRow).join('')}</div>${rows.length>state.page*24?`<button class="more" id="load-more">${t('加载更多','Load more')} (${rows.length-state.page*24})</button>`:''}`:`<div class="empty">${(state.view==='saved'&&!saved.size?t('还没有收藏。点击博客上的收藏按钮即可保存。','No bookmarks yet. Use Save on a post to add it here.'):t('没有匹配结果。试试其他关键词或清除筛选。','No results. Try another keyword or clear the filters.'))}</div>`)+`</section></div>`;}
 $('#content').innerHTML=html;bindContent();animateAtlas(previousAtlas);if(activeAtlasId&&$('.atlas-field'))selectAtlasRecord(activeAtlasId);}
let previewTimer,previewAnchor,activeAtlasId=null;
function hideAtlasPreview(){clearTimeout(previewTimer);previewAnchor?.removeAttribute('aria-describedby');previewAnchor=null;$('#atlas-preview').hidden=true;}
function delayHideAtlasPreview(){clearTimeout(previewTimer);previewTimer=setTimeout(hideAtlasPreview,160);}
function showAtlasPreview(button){
 clearTimeout(previewTimer);
 const row=catalog.items.find(r=>r.id===button.dataset.read);if(!row)return;
 previewAnchor?.removeAttribute('aria-describedby');previewAnchor=button;
 const box=$('#atlas-preview'),x=row[state.lang],p=pub(row.publisher);
 box.innerHTML=`<div class="preview-meta">${badge(p)}<span>${esc(pname(p))}</span><time>${esc(row.date||t('日期未标注','Undated'))}</time></div><div class="preview-title">${esc(x.title)}</div><p class="preview-summary">${esc(x.summary)}</p><div class="preview-hint">${t('点击节点展开对应博客','Select the node to expand its blog')} ↗</div>`;
 box.hidden=false;button.setAttribute('aria-describedby','atlas-preview');
 const rect=button.getBoundingClientRect(),gap=14,margin=12,width=box.offsetWidth,height=box.offsetHeight;
 let left=rect.right+gap;if(left+width>innerWidth-margin)left=rect.left-width-gap;
 box.style.left=Math.max(margin,Math.min(left,innerWidth-width-margin))+'px';
 let top=rect.top-18;
 if(matchMedia('(max-width:750px)').matches){
  left=Math.max(margin,Math.min(rect.left+rect.width/2-width/2,innerWidth-width-margin));
  box.style.left=left+'px';top=rect.bottom+gap;
  if(top+height>innerHeight-margin)top=rect.top-height-gap;
 }
 box.style.top=Math.max(margin,Math.min(top,innerHeight-height-margin))+'px';
}
$('#atlas-preview').onpointerenter=()=>clearTimeout(previewTimer);
$('#atlas-preview').onpointerleave=delayHideAtlasPreview;
document.addEventListener('keydown',e=>{if(e.key==='Escape')hideAtlasPreview();});
window.addEventListener('scroll',hideAtlasPreview,true);
window.addEventListener('resize',hideAtlasPreview);
function selectAtlasRecord(id,{reveal=true,scrollPage=false}={}){
 const list=$('.result-list');if(!list)return;
 let toggle=[...list.querySelectorAll('[data-expand]')].find(b=>b.dataset.expand===id);
 if(!toggle){
  const rows=filtered(),index=rows.findIndex(r=>r.id===id);if(index<0){activeAtlasId=null;return;}
  state.page=Math.max(state.page,Math.ceil((index+1)/24));
  list.innerHTML=rows.slice(0,state.page*24).map(resultRow).join('');
  const more=$('#load-more');if(more){const remaining=rows.length-state.page*24;if(remaining>0)more.textContent=t('加载更多','Load more')+' ('+remaining+')';else more.remove();}
  bindContent();toggle=[...list.querySelectorAll('[data-expand]')].find(b=>b.dataset.expand===id);
 }
 activeAtlasId=id;
 list.querySelectorAll('[data-expand]').forEach(b=>{const active=b===toggle;b.setAttribute('aria-expanded',String(active));b.parentElement.classList.toggle('expanded',active);b.parentElement.classList.toggle('atlas-selected',active);b.nextElementSibling.hidden=!active;});
 document.querySelectorAll('.atlas-dot').forEach(b=>{const active=b.dataset.read===id;b.classList.toggle('atlas-selected',active);b.setAttribute('aria-pressed',String(active));});
 if(reveal){
  if(matchMedia('(min-width:751px)').matches){const r=toggle.parentElement.getBoundingClientRect(),bounds=list.getBoundingClientRect();list.scrollTo({top:list.scrollTop+r.top-bounds.top-16,behavior:'instant'});}
  else if(scrollPage)toggle.parentElement.scrollIntoView({block:'center',behavior:matchMedia('(prefers-reduced-motion:reduce)').matches?'instant':'smooth'});
 }
}
function clearAtlasSelection(){activeAtlasId=null;document.querySelectorAll('.atlas-selected').forEach(e=>e.classList.remove('atlas-selected'));document.querySelectorAll('.atlas-dot').forEach(b=>b.setAttribute('aria-pressed','false'));}
function bindAtlasPreview(){document.querySelectorAll('.atlas-dot').forEach(b=>{
 const preview=()=>{if(matchMedia('(min-width:751px)').matches){hideAtlasPreview();selectAtlasRecord(b.dataset.read);}else showAtlasPreview(b);};
 b.onpointerenter=e=>{if(e.pointerType!=='touch')preview();};
 b.onpointerleave=delayHideAtlasPreview;b.onfocus=preview;b.onblur=hideAtlasPreview;
 b.onclick=()=>{hideAtlasPreview();selectAtlasRecord(b.dataset.read,{scrollPage:true});};
});
 document.querySelectorAll('.result-row').forEach(row=>{
  const highlight=()=>{const id=row.querySelector('[data-expand]').dataset.expand;document.querySelectorAll('.atlas-dot').forEach(b=>b.classList.toggle('atlas-hover',b.dataset.read===id));};
  const clear=()=>document.querySelectorAll('.atlas-hover').forEach(b=>b.classList.remove('atlas-hover'));
  row.onpointerenter=highlight;row.onpointerleave=clear;row.onfocusin=highlight;row.onfocusout=clear;
 });
}
function bindContent(){bindTimelineTooltip();bindAtlasPreview();document.querySelectorAll('[data-expand]').forEach(b=>b.onclick=()=>{const open=b.getAttribute('aria-expanded')!=='true';if($('.atlas-field')){if(open){selectAtlasRecord(b.dataset.expand,{reveal:false});return;}clearAtlasSelection();}b.setAttribute('aria-expanded',String(open));b.parentElement.classList.toggle('expanded',open);b.nextElementSibling.hidden=!open;});document.querySelectorAll('[data-read]:not(.atlas-dot)').forEach(b=>b.onclick=()=>read(b.dataset.read));document.querySelectorAll('[data-save]').forEach(b=>b.onclick=()=>{const id=b.dataset.save;saved.has(id)?saved.delete(id):saved.add(id);localStorage.setItem('frontier.saved',JSON.stringify([...saved]));render();});document.querySelectorAll('button[data-view]').forEach(b=>b.onclick=()=>resetView(b.dataset.view));document.querySelectorAll('[data-company]').forEach(b=>b.onclick=()=>{applyFilter('publisher',b.dataset.company,`[data-company="${b.dataset.company}"]`);});document.querySelectorAll('[data-keyword]').forEach(b=>b.onclick=()=>{if(b.dataset.heatmap)state.publisher=b.dataset.heatmap;state.topic='all';state.keyword=b.dataset.keyword;state.days=Number(b.dataset.window);state.view='browse';state.query='';state.queryVector=null;state.page=1;$('#search').value='';render();});document.querySelectorAll('[data-query]').forEach(b=>b.onclick=()=>{state.view='browse';$('#search').value=b.dataset.query;search(b.dataset.query);});bindFilters();if($('#load-more'))$('#load-more').onclick=()=>{const firstNew=state.page*24;state.page++;render();document.querySelectorAll('[data-expand]')[firstNew]?.focus();};}
function read(id){hideAtlasPreview();$('#reader').dataset.record=id;const r=catalog.items.find(x=>x.id===id);if(!r)return;const x=r[state.lang],p=pub(r.publisher);const related=catalog.items.filter(o=>o.id!==id&&o.kind==='blog').map(o=>({o,s:o.tags.filter(k=>r.tags.includes(k)).length+o.keywords.filter(k=>r.keywords.includes(k)).length})).filter(x=>x.s>0).sort((a,b)=>b.s-a.s).slice(0,3);$('#reader-content').innerHTML=`<div class="reader-meta">${esc(pname(p))} &nbsp; / &nbsp; ${r.date||t('日期未标注','Undated')} &nbsp; / &nbsp; ${r.kind==='report'?t('报告','Report'):t('博客','Blog')}</div><h2 class="reader-title">${esc(x.title)}</h2><div class="reader-body">${esc(x.summary)}</div><h3 class="reader-section">${t('用途','Practical use')}</h3><div class="reader-body">${esc(x.value)}</div><h3 class="reader-section">${t('证据与限制','Evidence & limitations')}</h3><div class="reader-body">${esc(x.limitations)}</div><a class="source-link" href="${esc(r.url)}" target="_blank" rel="noopener">${t('阅读官方原文','Read official source')} ↗</a><div class="reader-related"><h3 class="reader-section">${t('相关内容','Related reading')}</h3>${related.map(({o})=>`<button class="related" data-related="${o.id}">${esc(o[state.lang].title)} ↗</button>`).join('')}</div>`;document.querySelectorAll('[data-related]').forEach(b=>b.onclick=()=>read(b.dataset.related));$('#reader').showModal();$('#reader').scrollTop=0;}
async function search(query){activeAtlasId=null;clearTimeout(timer);state.query=query;state.queryVector=null;state.page=1;if(query.trim())state.view='browse';state.semanticStatus='idle';requestId++;render();if(!query.trim()||!state.semantic)return;const currentId=requestId;timer=setTimeout(async()=>{try{state.semanticStatus='loading';searchStatus();if(!vectors){vectors=await fetch('./data/vectors.json?v=041560273ec54dce8e3ed3db4989abb2e9e4cd59946da60c5e06d07d7f2a9b60',{cache:'no-cache'}).then(r=>{if(!r.ok)throw Error('Vectors unavailable');return r.json()});if(vectors.revision!==catalog.revision)throw Error('Vector revision changed; reload');vectorBytes=Int8Array.from(atob(vectors.data),c=>c.charCodeAt(0));}
 if(!worker){worker=new Worker('./semantic-worker.js',{type:'module'});worker.onmessage=({data})=>{if(data.type==='loading'){state.semanticStatus='loading';searchStatus();return;}if(data.requestId!==requestId)return;if(data.type==='result'){state.queryVector=data.vector;state.semanticStatus='ready';render();}else{state.semanticStatus='error';searchStatus();}};worker.onerror=()=>{state.semanticStatus='error';searchStatus();};}if(currentId===requestId)worker.postMessage({query,requestId:currentId});}catch{state.semanticStatus='error';searchStatus();}},400);}
function method(){const dates=catalog.publishers.map(p=>`<div class="coverage-box"><b>${esc(pname(p))}</b><br>${num(p.blogs)} ${t('篇博客','blogs')} · ${num(p.reports)} ${t('份报告','reports')}<br>${p.earliest||'—'} — ${p.latest||'—'}<br>${p.coverage==='recent'?t('近期优先，历史补录中','Recent-first; historical backfill ongoing'):t('包含历史内容','Includes historical content')}</div>`).join('');$('#method-content').innerHTML=`<div class="method-text"><h2>${t('收录范围与统计方法','Coverage & methodology')}</h2><p>${t('收录六家公司的官方博客、技术报告与模型卡，提供中英文摘要和原文链接。','Official blogs, technical reports and model cards from six companies, with Chinese and English summaries and links to the source.')}</p><h3>${t('主题统计','Topic analysis')}</h3><p>${t('按博客发布日期统计，默认不含报告。关键词来自标题与摘要的中英文术语匹配；专题分类依据正文审核。主题可重叠，同一博客在每个主题内只计一次。前期比较使用紧邻的等长时间窗，日期范围按北京时间计算，未标日期与未来日期不参与趋势。','Counts use publication dates and exclude reports by default. Keywords are matched against titles and summaries; topic categories are reviewed against the full source. Topics may overlap, with each post counted once per topic. Comparisons use adjacent equal windows in Beijing time; undated and future-dated entries are excluded.')}</p><p>${t('统计反映已收录博客中的发布主题，不能用来推断模型排名、科研投入或真实市场占有率。','Statistics describe publishing topics in the archived sample. They do not measure model rankings, research investment or market share.')}</p><h3>${t('搜索','Search')}</h3><p>${t('支持关键词、拼写模糊匹配和语义搜索。语义搜索首次使用需要下载模型，之后在浏览器内处理查询。','Search by keyword, approximate spelling or meaning. Semantic search downloads a model on first use, then processes queries in your browser.')}</p><h3>${t('更新','Updates')}</h3><p>${t('更新任务安排在每天 08:30（北京时间）。最近更新时间见页脚。','Updates are scheduled for 08:30 Beijing time daily. The footer shows when the data was last refreshed.')}</p></div><div class="coverage-grid">${dates}</div>`;$('#method').showModal();}
$('#clear-search').onclick=()=>{$('#search').value='';search('');$('#search').focus();};$('#search').oninput=e=>search(e.target.value);$('#language').onclick=()=>{state.lang=state.lang==='zh'?'en':'zh';localStorage.setItem('frontier.language',state.lang);render();if($('#reader').open)read($('#reader').dataset.record);if($('#method').open)method();};$('#method-button').onclick=method;$('#close-reader').onclick=()=>$('#reader').close();$('#close-method').onclick=()=>$('#method').close();document.addEventListener('keydown',e=>{if((e.metaKey||e.ctrlKey)&&e.key==='k'){e.preventDefault();$('#search').focus();}});for(const d of ['reader','method'])$('#'+d).onclick=e=>{if(e.target.id===d){const r=e.target.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)e.target.close();}};
render();
window.addEventListener('hashchange',()=>{if(catalog){applyHash();render();}});
try{const response=await fetch('./data/catalog.json?v=041560273ec54dce8e3ed3db4989abb2e9e4cd59946da60c5e06d07d7f2a9b60',{cache:'no-cache'});if(!response.ok)throw Error('Catalog unavailable');catalog=await response.json();applyHash();render();}catch{loadError=true;render();}
