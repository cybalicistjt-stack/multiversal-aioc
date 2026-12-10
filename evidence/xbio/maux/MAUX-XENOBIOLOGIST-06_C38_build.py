from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='9c4190716b59be7515e73e3bc9da7c14ac20b4c1d7fdfbe988b5009afa80523f'
idx=base.index('/* MAUX-XENOBIOLOGIST-06: scene art');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('/* MAUX-XENOBIOLOGIST-06: scene art','''/* C38: short milestone feedback and collection counts, no new rewards. */
.maux .slice-feedback[data-milestone]{border-radius:12px;border-color:#d4bc7a;background:#172d29f5;max-width:min(290px,calc(100% - 100px));padding:8px 12px;line-height:1.3;top:55px;bottom:auto}
.maux .slice-feedback[data-milestone] strong{display:block;color:#ffe2a2;font-size:15px;margin-bottom:3px}
.maux .slice-feedback[data-milestone] span{display:block;font-size:13px}
.maux .collection-progress{display:flex;flex-wrap:wrap;gap:8px 24px;margin:0 0 12px;line-height:1.5}
.maux .collection-progress span{display:block;color:#b4c7c3}.maux .collection-progress strong{color:#e1f6eb;display:block;font-size:18px}
/* MAUX-XENOBIOLOGIST-06: scene art''')
replace('function feedback(kind,message){','''function collectionCounts(){const entries=Object.values(state.dex);return {seen:entries.filter(e=>e.seen).length,hatched:entries.filter(e=>e.hatched).length,studied:entries.filter(e=>e.studied).length,total:XBIO.species.length}}
function milestoneFor(kind,subject,before){if(!subject)return null;const d=XBIO.by(subject.species),old=before.dex[subject.species],n=collectionCounts();if(kind==='discover')return {id:old?.seen?'repeat-discovery':'first-discovery',title:old?.seen?'Another egg rescued':'First discovery',body:d.name+' · '+n.seen+' / '+n.total+' discovered'};if(kind==='hatch')return {id:old?.hatched?'repeat-hatch':'first-hatch',title:old?.hatched?'Welcome to the sanctuary':'First hatch',body:d.name+' · '+n.hatched+' / '+n.total+' hatched'};if(kind==='study'){return {id:old?.studied?'repeat-study':'first-study',title:old?.studied?'Additional field report':'Field report complete',body:d.name+' · '+n.studied+' / '+n.total+' studied',reward:'+'+(state.credits-before.credits)+' CR · +'+(state.research-before.research)+' RP'}}return null}
const legacyDex=dex;dex=function(){let n=collectionCounts();return legacyDex().replace('<p class="muted">Encounter → Hatch → Study. Reports reveal ecological details and provide research funding.</p>',`<div data-collection-progress class="collection-progress" aria-label="Species collection progress">${[['Discovered',n.seen],['Hatched',n.hatched],['Studied',n.studied]].map(([label,count])=>`<span><strong>${count} / ${n.total}</strong>${label}</span>`).join('')}</div><p class="muted">Discover an egg, hatch it, then study a healthy adult to reveal field notes and earn funding.</p>`)};
function feedback(kind,message,milestone=null){''')
replace('el.textContent=message;scene.append(el);', '''if(milestone){el.dataset.milestone=milestone.id;let heading=document.createElement('strong'),body=document.createElement('span');heading.textContent=milestone.title;body.textContent=milestone.body;el.append(heading,body);if(milestone.reward){let reward=document.createElement('span');reward.textContent=milestone.reward;el.append(reward)}}else el.textContent=message;scene.append(el);''')
replace('feedbackTimer=setTimeout(()=>el.remove(),2200)', 'feedbackTimer=setTimeout(()=>el.remove(),milestone?4000:2200)')
replace('act=function(fn){let beforeEgg=', 'act=function(fn){let milestoneBefore={dex:Object.fromEntries(Object.entries(state.dex).map(([id,e])=>[id,{seen:e.seen,hatched:e.hatched,studied:e.studied}])),credits:state.credits,research:state.research};let beforeEgg=')
replace('if(kind)feedback(kind,r.message);if(control)',"if(kind){let milestone=r.ok?milestoneFor(kind,addedC||addedEgg||(kind==='study'?state.creatures.find(c=>c.id===focus.slice(6)):null),milestoneBefore):null;feedback(kind,r.message,milestone)}if(control)")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
