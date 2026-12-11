from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='2eaebadbc60e305544bff463620411270433d260ea20a7948914affaf32030c6'
s=base
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('function shell(scene,rail){','function shell(scene,rail,omitBiome=false){')
replace("${tab==='explore'&&worldId==='verdant'?verdantJourney", "${omitBiome?'':tab==='explore'&&worldId==='verdant'?verdantJourney")
replace('function sanctuaryView(railOnly=false){const renderShell=railOnly?(_,rail)=>railMarkup(rail):shell;', 'function sanctuaryView(railOnly=false,omitBiome=false){const renderShell=railOnly?(_,rail)=>railMarkup(rail):(scene,rail)=>shell(scene,rail,omitBiome);')
replace('render=function(){document.body.classList.add(\'maux\');', "render=function(reuseNursery=false){document.body.classList.add('maux');")
replace("$('view').innerHTML=title?titleView():tab==='sanctuary'?sanctuaryView():tab==='explore'?exploreView():hatchView();", """const view=$('view'),backdrop=reuseNursery===true&&!title&&tab==='sanctuary'?view.querySelector('.maux-scene > svg[data-biome=nursery]'):null;if(backdrop){const tpl=document.createElement('template');tpl.innerHTML=sanctuaryView(false,true);const scene=backdrop.parentElement,next=tpl.content.querySelector('.maux-scene');scene.dataset.habitatProfile=next.dataset.habitatProfile;for(const node of [...scene.childNodes])if(node!==backdrop)node.remove();scene.append(...next.childNodes);view.querySelector('.maux-rail').replaceWith(tpl.content.querySelector('.maux-rail'))}else view.innerHTML=title?titleView():tab==='sanctuary'?sanctuaryView():tab==='explore'?exploreView():hatchView();""")
replace('chosen=id;detail=false;render();let selected=', 'chosen=id;detail=false;render(true);let selected=')
replace("state.creatures.length]?.id;render();$('view').querySelector", "state.creatures.length]?.id;render(true);$('view').querySelector")
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
