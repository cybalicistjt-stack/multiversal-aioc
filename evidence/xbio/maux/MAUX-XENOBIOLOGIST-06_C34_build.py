from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='0912bad242be9d871b3305f7b2d5cc80fd60c304dc8cc53979e77e4b2fd7a872'
idx=base.index('const legacyRender=render');prefix=base[:idx];s=base[idx:]
def replace(old,new):
 global s
 assert s.count(old)==1,(old,s.count(old));s=s.replace(old,new)
replace(' function saveNotice(){', ''' // C34: details affect controls only; do not restart the live scene or feedback timer.
 function refreshDetailRail(origin){const view=$('view'),rail=view.querySelector('.maux-rail');if(!rail||!['sanctuary','hatchery'].includes(tab)){render();return}const tpl=document.createElement('template');tpl.innerHTML=tab==='sanctuary'?sanctuaryView():hatchView();const next=tpl.content.querySelector('.maux-rail');rail.replaceWith(next);let l=lessonPlan();if(l){let t=view.querySelector(l.target);if(t&&!t.disabled)t.dataset.teachTarget='true'}(origin?.isConnected?origin:next.querySelector('[data-maux=details]'))?.focus({preventScroll:true})}
 function saveNotice(){''')
replace('if(op===\'details\'){detail=!detail;render();$(\'view\').querySelector(\'[data-maux="details"]\')?.focus({preventScroll:true});return}',"if(op==='details'){detail=!detail;refreshDetailRail(b);return}")
replace("if(detail){detail=false;render();$('view').querySelector('.maux-rail [data-maux=details]')?.focus({preventScroll:true})}else showMenu()","if(detail){detail=false;refreshDetailRail()}else showMenu()")
s=prefix+s
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
