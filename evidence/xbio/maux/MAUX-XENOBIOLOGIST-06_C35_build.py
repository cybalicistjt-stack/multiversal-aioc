from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='64ba09deaa78388cd7618232a5b2a59ed278ee194828db0c9ff881b55470a2fe'
idx=base.index('const legacyRender=render');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace('let command=null, changeControl=null;', 'let command=null, changeControl=null, saveReadGeneration=0;')
replace('const navTo=t=>{title=false;', "const navTo=t=>{if(tab==='archive'&&t!=='archive')abandonSavePreview();title=false;")
replace("if(op==='title'){title=true;closeMenu();render();syncAmbience();return}","if(op==='title'){if(tab==='archive')abandonSavePreview();title=true;closeMenu();render();syncAmbience();return}")
# Intercept only the file-picker event. Retain original parser, confirmation, save and recovery handlers.
replace(" document.addEventListener('change',e=>{const t=e.target;changeControl=",''' // C35: a preview belongs to the latest file selection and current archive visit.
 function abandonSavePreview(){saveReadGeneration++;pendingImport=null;$('status').textContent=''}
 document.addEventListener('change',async e=>{if(e.target.id!=='save-file')return;e.stopImmediatePropagation();const f=e.target.files[0];if(!f)return;const generation=++saveReadGeneration;pendingImport=null;$('status').textContent='Reading save: '+f.name;render();$('save-file')?.focus({preventScroll:true});let result;try{result=f.size>2000000?{ok:false,message:'Save exceeds 2 MB.'}:XBIO.readSave(await f.text())}catch(_){result={ok:false,message:'Cannot read file.'}}if(generation!==saveReadGeneration||title||tab!=='archive')return;pendingImport=result.ok?result.state:null;$('status').textContent=result.ok?'Validated '+f.name+'. Review before replacing your current game.':result.message;render();$('save-file')?.focus({preventScroll:true})},true);
 document.addEventListener('click',e=>{const b=e.target.closest('button[data-action]');if(b&&!b.disabled&&['recover-local','apply-import','cancel-import','approve-local','reset'].includes(b.dataset.action))saveReadGeneration++},true);
 document.addEventListener('click',e=>{if(e.target.closest('button[data-action="cancel-import"]')){$('status').textContent='Save recovery canceled. Current game unchanged.';$('save-file')?.focus({preventScroll:true})}});
 document.addEventListener('change',e=>{const t=e.target;changeControl=''')
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
