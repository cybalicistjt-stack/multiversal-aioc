from pathlib import Path
import re, hashlib
root=Path(__file__).resolve().parent.parent
s=(root/'Multiversal_MBF_GFX09_Tester.html').read_text()
def rep(a,b):
 global s
 if a not in s: raise ValueError('Missing anchor '+a[:100])
 s=s.replace(a,b,1)
rows=[('escort','Escort company','Mercenary',60,108,12000,'Contract captain',220,'#FF718A','Complete timed protection contracts for traveling clients.'),('security','Security detachment','Mercenary',240,540,24000,'Security coordinator',840,'#FF718A','Provide scheduled security assignments at frontier installations.'),('response','Response corps','Mercenary',800,1950,45000,'Operations commander',2700,'#FF718A','Deploy a specialist response team on extended fictional contracts.'),('survey','Survey team','Exploration',55,100,12000,'Survey lead',200,'#B59CFF','Chart local terrain and return with survey rewards.'),('recon','Reconnaissance crew','Exploration',200,450,24000,'Expedition coordinator',720,'#B59CFF','Map unfamiliar regions on longer expeditions.'),('expedition','Expedition fleet','Exploration',720,1700,45000,'Expedition director',2450,'#B59CFF','Organize long-range discovery expeditions.')]
extra=',\n'.join('{'+f"id:'{i}',name:'{name}',domain:'{dom}',base:{base},reward:{r},duration:{d},initial:0,manager:'{m}',managerCost:{cost},accent:'{accent}',description:'{desc}'"+'}' for i,name,dom,base,r,d,m,cost,accent,desc in rows)
rep("description:'Provide computing services at industrial scale.'}];", "description:'Provide computing services at industrial scale.'},\n"+extra+"];" )
rep("const profiles=Object.freeze", "const v4Ids=Object.freeze(ids.filter(id=>!['Mercenary','Exploration'].includes(definitions[id].domain)));\nconst profiles=Object.freeze")
rep("technology=d.domain==='Technology';", "technology=d.domain==='Technology',mercenary=d.domain==='Mercenary',exploration=d.domain==='Exploration';")
rep("technology?'Standard service':'Standard'", "technology?'Standard service':mercenary?'Standard contract':exploration?'Local expedition':'Standard'")
rep(" return [d.id,Object.freeze(Object.fromEntries(items.map", " if(mercenary||exploration)items.push({id:'rapid',label:mercenary?'Rapid assignment':'Focused survey',unlock:3,reward:Math.max(1,Math.floor(d.reward*3/4)),duration:Math.floor(d.duration*3/4)},{id:'extended',label:mercenary?'Extended contract':'Deep expedition',unlock:6,reward:Math.floor(d.reward*9/5),duration:Math.floor(d.duration*3/2)});\n return [d.id,Object.freeze(Object.fromEntries(items.map")
# Preserve old safe clock horizon, prevent unsafe longer job ends near numeric ceiling.
rep("if(s.jobs[id]||!s.levels[id]||reward>headroom(s))", "if(s.jobs[id]||!s.levels[id]||reward>headroom(s)||at>limit-d.duration)")
rep("const p=profile(s,id),first=job?job.ends:now,count=Math.floor((now-first)/p.duration)+1;", "const p=profile(s,id),first=job?job.ends:now;if(first>limit-p.duration)continue;const count=Math.floor((Math.min(now,limit-p.duration)-first)/p.duration)+1;")
rep("ids,legacyIds,v2Ids,v3Ids,profiles", "ids,legacyIds,v2Ids,v3Ids,v4Ids,profiles")
rep("format:'MBF',version:5,savedAt:wall", "format:'MBF',version:6,savedAt:wall")
rep("![1,2,3,4,5].includes(v.version)", "![1,2,3,4,5,6].includes(v.version)")
rep("fail('Unsupported or invalid save format');if(v.version===1)", "fail('Unsupported or invalid save format');const originalVersion=v.version;if(v.version===1)")
rep("if(v.version===4){const s=v.state;", "if((originalVersion===4||originalVersion===5)){const s=v.state;if(!exact(s,['credits','earned','spent','levels','jobs','managers','now','ledger','profiles'])||!['levels','jobs','managers','profiles'].every(k=>exact(s[k],MBF.v4Ids)))fail('Invalid pre-03A operation registry');const fresh=MBF.create();for(const id of MBF.v4Ids)for(const k of ['levels','jobs','managers','profiles'])fresh[k][id]=s[k][id];v.state={...s,levels:fresh.levels,jobs:fresh.jobs,managers:fresh.managers,profiles:fresh.profiles};}if(v.version===4){const s=v.state;")
rep("v.version=5;}validate(v.state);", "v.version=5;}if(v.version===5)v.version=6;validate(v.state);")
rep("Multiversal_MBF_Save_v5.json", "Multiversal_MBF_Save_v6.json")
rep("Multiversal: Beyond Fortune · GFX-09", "Multiversal: Beyond Fortune · MBF-03A")
rep("MBF · 02D", "MBF · 03A")
rep("02D / 40 cycles", "03A / 40 cycles")
rep("Build six core economic pathways. Twenty independent operations, one treasury.", "Build eight independent pathways. Twenty-six businesses, missions and expeditions, one treasury.")
rep("Expand into six independent pathways", "Expand into eight independent pathways")
rep("Older version 1–4 saves", "Older version 1–5 saves")
rep("'In development · Six core economic pathways available':'Planned · not yet available'", "'Verified · Six core economic pathways':i===2?'In development · Mercenary missions and exploration expeditions':'Planned · not yet available'")
rep('<button data-filter="Technology" aria-pressed="false">Technology</button></div>', '<button data-filter="Technology" aria-pressed="false">Technology</button><button data-filter="Mercenary" aria-pressed="false">Mercenary</button><button data-filter="Exploration" aria-pressed="false">Exploration</button></div>')
rep("d.domain==='Manufacturing'?'Production strategy':'Automation strategy'", "d.domain==='Manufacturing'?'Production strategy':d.domain==='Mercenary'?'Mission contract':d.domain==='Exploration'?'Expedition plan':'Automation strategy'")
rep("n===0?'Locked':'Start job';", "n===0?'Locked':d.domain==='Mercenary'?'Dispatch mission':d.domain==='Exploration'?'Launch expedition':'Start job';")
rep("job?'Running · '+cr(job.reward)", "job?(d.domain==='Mercenary'?'Mission active':d.domain==='Exploration'?'Expedition active':'Running')+' · '+cr(job.reward)")
# Compact navigation, with a readable expanded state. Mobile retains all three accessible tabs.
rep('<body data-gfx="rich">','<body data-gfx="rich" data-nav="compact">')
rep('<nav class="nav" aria-label="Desktop navigation">','<button type="button" id="nav-toggle" aria-controls="desktop-nav" aria-expanded="false" aria-label="Expand navigation" title="Expand navigation"><span aria-hidden="true">›</span></button><nav class="nav" id="desktop-nav" aria-label="Desktop navigation">')
css='''\n/* MBF-03A compact navigation: desktop rail; mobile compact tabs. */
@media(min-width:801px){
.app{grid-template-columns:72px minmax(0,1fr)}body[data-nav="expanded"] .app{grid-template-columns:240px minmax(0,1fr)}
.sidebar{padding:12px 8px;gap:10px;overflow-x:hidden}.sidebar .brand{justify-content:center;min-height:44px}.sidebar .brand svg{width:38px;height:38px}.sidebar .nav button{min-height:48px;min-width:44px;padding:8px;justify-content:center}.sidebar .nav button svg{width:24px;height:24px}.sidebar .nav-label,.sidebar .brand>div,.sidebar footer{display:none}
body[data-nav="expanded"] .sidebar{padding:1rem;gap:1rem}body[data-nav="expanded"] .sidebar .brand{justify-content:flex-start}body[data-nav="expanded"] .sidebar .brand>div,body[data-nav="expanded"] .sidebar footer,body[data-nav="expanded"] .sidebar .nav-label{display:block}body[data-nav="expanded"] .sidebar .nav button{justify-content:flex-start;flex-wrap:wrap}.main{max-width:1600px;padding:1rem clamp(12px,2vw,28px) 2rem}
#nav-toggle{min-width:44px;min-height:44px;padding:0;font-size:1.6rem;line-height:1;align-self:center;width:100%;max-width:52px}body[data-nav="expanded"] #nav-toggle{align-self:flex-end}body[data-nav="expanded"] #nav-toggle span{display:inline-block;transform:rotate(180deg)}
}
@media(max-width:800px){.tabs-mobile{gap:4px;padding:4px 6px max(4px,env(safe-area-inset-bottom));}.tabs-mobile button{min-height:44px;padding:4px 2px;gap:2px;font-size:.75rem;line-height:1.15}.tabs-mobile button svg{width:20px;height:20px}.main{padding-bottom:8rem}}
'''
rep('</style>',css+'</style>')
script='''\n<script id="compact-navigation">(()=>{'use strict';const b=document.body,t=document.getElementById('nav-toggle');let expanded=false;const labels={empire:'Empire',enterprises:'Enterprises',roadmap:'Saves & guide'};for(const btn of document.querySelectorAll('nav [data-view]')){const label=labels[btn.dataset.view],svg=btn.querySelector('svg'),span=document.createElement('span');span.className='nav-label';span.textContent=label;btn.setAttribute('aria-label',label);btn.title=label;btn.replaceChildren(...(svg?[svg,span]:[span]));}function apply(v){expanded=v;b.dataset.nav=v?'expanded':'compact';t.setAttribute('aria-expanded',String(v));t.setAttribute('aria-label',v?'Collapse navigation':'Expand navigation');t.title=v?'Collapse navigation':'Expand navigation';}t.addEventListener('click',()=>{apply(!expanded);try{localStorage.setItem('multiversal.mbf.nav.expanded',String(expanded))}catch{}});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&expanded&&matchMedia('(min-width:801px)').matches){apply(false);t.focus();try{localStorage.setItem('multiversal.mbf.nav.expanded','false')}catch{}}});try{apply(localStorage.getItem('multiversal.mbf.nav.expanded')==='true')}catch{apply(false)}})();</script>'''
rep('</body></html>',script+'</body></html>')
out=root/'Multiversal_MBF_03A_Tester.html';out.write_text(s);print(out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
