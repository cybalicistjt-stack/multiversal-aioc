from pathlib import Path
import hashlib,re
root=Path('/mnt/data');p=root/'Multiversal_Xenobiologist_MAUX-XENOBIOLOGIST-06_C30_Tester.html';s=p.read_text();assert hashlib.sha256(p.read_bytes()).hexdigest()=='9ebb2fd450ec32612df50d06c67df7e58bb400eb1ec6dba9b062d88dc425fd40'; base=s
# Change only the new presentation layer, never either D06 script.
idx=s.index('const legacyRender=render'); prefix=s[:idx];s=s[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('let command=null;let title=true','let command=null, changeControl=null;let title=true')
replace("menu.id='maux-menu';document.body.append(menu)","menu.id='maux-menu';menu.setAttribute('aria-labelledby','maux-dialog-title');document.body.append(menu)")
for label in ['Station menu','Sound & motion','Field guide']:
 replace(f'<h2>{label}</h2>',f'<h2 id="maux-dialog-title">{label}</h2>')
replace("let focus=command||document.activeElement?.dataset?.action;let oldStage", "let focus=command||document.activeElement?.dataset?.action;let control=changeControl;let oldStage")
replace("focus?.startsWith('care:')?'care':null;if(kind)feedback(kind,r.message);if(focus)","focus?.startsWith('care:')?'care':control?'habitat':focus?.startsWith('buy:')?'supply':focus==='day'?'day':focus?.startsWith('release:')?'release':null;if(kind)feedback(kind,r.message);if(control)$(control)?.focus({preventScroll:true});if(focus)")
replace(" document.addEventListener('change',e=>{if(e.target.id==='maux-world')", " document.addEventListener('change',e=>{const t=e.target;changeControl=t.dataset.habitat||t.dataset.dome?t.id:null},true);\n document.addEventListener('change',e=>{changeControl=null;if(e.target.id==='maux-world')")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out=Path(__file__).parent/'internal_c31.html';out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
