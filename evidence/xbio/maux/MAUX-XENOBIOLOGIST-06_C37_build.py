from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='78f13c0901f6bcd938a191b8dbed4405b8543e91a6caad1d63f64e9d252aa8c9'
idx=base.index('/* MAUX-XENOBIOLOGIST-06: scene art');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('/* MAUX-XENOBIOLOGIST-06: scene art', '''/* C37: visible action consequences, not new simulation rules. */
.maux .maux-rail .action-preview{margin:0;font-size:13px;line-height:1.25;color:#c6eee0;overflow-wrap:anywhere}
.maux .action-preview[data-tone="warning"]{color:#ffd1a3}
.maux .action-preview[data-tone="ready"]{color:#b0f7c9}
.maux .maux-actions button{white-space:normal;line-height:1.15;min-width:0}
.maux .maux-actions .action-hint{display:block;font-size:11px;font-weight:500;line-height:1.1;margin-top:2px;opacity:.95}
.maux .maux-actions button:disabled .action-hint{opacity:1}
/* MAUX-XENOBIOLOGIST-06: scene art''')
replace(' function sanctuaryView(){',''' // Predict by running the actual deterministic command on a disposable copy, never the live game.
 function deltaText(n){return n>0?'+'+n:n<0?'−'+Math.abs(n):'0'}
 function feedPreview(c,diet){const d=XBIO.by(c.species),s=structuredClone(state),copy=s.creatures.find(a=>a.id===c.id),r=XBIO.feed(s,c.id,diet),health=copy.health-c.health,growth=copy.growth-c.growth,good=diet===d.diet;if(!r.ok)return {tone:'warning',health:0,text:'No '+diet+' left · open supplies'};let text=(good?'Preferred ':'Unsuitable ')+diet+' · '+state.food[diet]+' left';if(growth)text+=' · +'+growth+'% growth';if(health)text+=' · '+deltaText(health)+' health';if(!growth&&!health)text+=' · no growth or health change';return {tone:good?'ready':'warning',health,text}}
 function incubationPreview(e){let v=settings[e.id],s=structuredClone(state),copy=s.eggs.find(a=>a.id===e.id),r=XBIO.incubate(s,e.id,v.temp,v.humidity,v.mana);if(!r.ok)return {tone:'warning',text:r.message};let gain=copy.progress-e.progress,health=copy.integrity-e.integrity;return {tone:gain?'ready':'warning',text:!gain?'No growth · '+deltaText(health)+' integrity. Adjust conditions.':copy.progress===100?'Hatches on next incubation.': '+'+gain+'% incubation · '+Math.ceil((100-e.progress)/gain)+' steps at these settings'} }
 function previewMarkup(kind,p){return `<p class="action-preview" role="status" data-preview="${kind}" data-tone="${p.tone}" ${p.health!==undefined?'data-health-delta="'+p.health+'"':''}>${E(p.text)}</p>`}
 function refreshActionPreview(kind){let old=$('view').querySelector('[data-preview="'+kind+'"]');if(!old)return;if(kind==='feed'){let c=state.creatures.find(a=>a.id===chosen),diet=c&&$('diet-'+c.id)?.value;if(c&&diet)old.outerHTML=previewMarkup('feed',feedPreview(c,diet))}else{let e=state.eggs.find(a=>a.id===eggId);if(e)old.outerHTML=previewMarkup('incubate',incubationPreview(e))}}
 function sanctuaryView(){''')
replace(" · ${E(d.diet)} ${state.food[d.diet]}","")
replace("${btn('Feed','feed:'+c.id,false,true)}${btn('Care','care:'+c.id,state.credits<5||c.health===100)}${btn(c.studied?'Studied':'Study','study:'+c.id,c.stage!=='Adult'||c.health<60||c.studied)}</div>",'''${btn('Feed','feed:'+c.id,false,true)}${btn('Care<span class="action-hint">'+(c.health===100?'Full health':'5 CR')+'</span>','care:'+c.id,state.credits<5||c.health===100)}${btn((c.studied?'Studied':'Study')+'<span class="action-hint" data-preview="study">'+(c.studied?'Recorded':c.stage!=='Adult'?'Grow first':c.health<60?'Heal first':'Ready')+'</span>','study:'+c.id,c.stage!=='Adult'||c.health<60||c.studied)}</div>${previewMarkup('feed',feedPreview(c,d.diet))}''')
replace("${btn('Match profile','match:'+e.id)}${btn('Incubate','inc:'+e.id,false,true)}</div>","${btn('Match profile','match:'+e.id)}${btn('Incubate','inc:'+e.id,false,true)}</div>${previewMarkup('incubate',incubationPreview(e))}")
replace(" document.querySelector('header h1').setAttribute", " document.addEventListener('input',e=>{if(e.target.dataset.egg)refreshActionPreview('incubate')});document.addEventListener('change',e=>{if(e.target.id.startsWith('diet-'))refreshActionPreview('feed')});\n document.querySelector('header h1').setAttribute")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
