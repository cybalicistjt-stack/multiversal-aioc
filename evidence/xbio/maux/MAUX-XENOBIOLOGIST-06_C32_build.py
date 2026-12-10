from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='274cc37d3b75198d9ea8b96f974e1f7f337d2950255ac37f3057c79fc470b5f6'
idx=base.index('/* MAUX-XENOBIOLOGIST-06: scene art');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('/* MAUX-XENOBIOLOGIST-06: scene art', '''/* C32: distinguish adverse feeding from success; rejected actions leave the creature idle. */
.maux .slice-feedback[data-feedback="poor-diet"]{background:#402631eb;border-color:#ec9cab}
.maux-creature .living-art.recoil .specimen-body{animation:food-recoil .4s ease-out,breathing 3.8s .4s ease-in-out infinite}
@keyframes food-recoil{0%,100%{transform:scale(1)}35%{transform:scale(.97,.93) translateY(3px)}70%{transform:scale(1)}}
/* MAUX-XENOBIOLOGIST-06: scene art''')
replace('error:[156,130],habitat:',"error:[156,130],'poor-diet':[220,165],habitat:")
replace("if(subject){subject.classList.remove('respond');void subject.getBoundingClientRect();subject.classList.add('respond')}","if(subject){subject.classList.remove('respond','recoil');if(kind==='poor-diet')subject.classList.add('recoil');else if(['hatch','grow','feed','study','incubate','match','discover','care'].includes(kind))subject.classList.add('respond')}")
replace("let oldStage=state.creatures.find(c=>c.id===chosen)?.stage;let r=fn();", "let oldStage=state.creatures.find(c=>c.id===chosen)?.stage;let fed=focus?.startsWith('feed:')?state.creatures.find(c=>c.id===focus.slice(5)):null;let poorDiet=!!fed&&$('diet-'+fed.id)?.value!==XBIO.by(fed.species).diet;let r=fn();")
replace("focus?.startsWith('feed:')?(state.creatures.find(c=>c.id===chosen)?.stage!==oldStage?'grow':'feed')", "focus?.startsWith('feed:')?(poorDiet?'poor-diet':state.creatures.find(c=>c.id===chosen)?.stage!==oldStage?'grow':'feed')")
replace("if(detail){detail=false;render()}else showMenu()", "if(detail){detail=false;render();$('view').querySelector('.maux-rail [data-maux=details]')?.focus({preventScroll:true})}else showMenu()")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
