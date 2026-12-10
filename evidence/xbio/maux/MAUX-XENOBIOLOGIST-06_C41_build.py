from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='93e62991e36b99aef532cbb61b728e763c1dc745ba518ccd3236ff39505821a9'
idx=base.index('const legacyRender=render');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace(' function exploreView(){',''' // C41: destination briefing derived from collection and original expedition gates, without rolling an encounter.
 function expeditionBrief(w){let pool=XBIO.species.filter(d=>d.world===w.id),seen=pool.filter(d=>state.dex[d.id]?.seen).length,missing=pool.length-seen,reason='';if(state.story<w.unlock)reason='Complete “'+XBIO.chapters[w.unlock-1][0]+'”'+(w.unlock>=16?' and restore rift research':'')+'.';else if(w.unlock>=16&&!state.tech.rift)reason='Restore rift research to stabilize this gate.';else if(state.eggs.length>=6)reason='Hatchery full · incubate an egg first.';else if(state.eggs.length+state.creatures.length>=48)reason='Sanctuary full · free specimen space.';else if(state.credits<w.cost)reason='Need '+(w.cost-state.credits)+' more CR.';return {seen,total:pool.length,reason,collection:missing?'New species prioritized.':'All local species already discovered.'}}
 function exploreView(){''')
replace("<h3>${E(w.name)}</h3><label for=\"maux-world\">Destination</label>","<h3><label for=\"maux-world\">Destination</label></h3>")
replace("<p>${lock?'Locked · advance story':w.cost+' CR · gate stable'}</p>${btn(lock?'Locked':'Launch expedition','exp:'+w.id,lock||state.credits<w.cost||state.eggs.length>=6||state.eggs.length+state.creatures.length>=48,true)}", "${expeditionBriefMarkup(w)}${btn(lock?'Locked':'Launch expedition','exp:'+w.id,!!expeditionBrief(w).reason,true)}")
replace(' function exploreView(){',''' function expeditionBriefMarkup(w){let b=expeditionBrief(w);return `<p data-expedition-preview role="status" class="action-preview" data-tone="${b.reason?'warning':'ready'}"><strong>${w.cost} CR · ${b.seen} / ${b.total} discovered</strong><br>${E(b.reason||b.collection)}${b.reason?' · '+E(b.collection):''}</p>`}
 function exploreView(){''')
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
