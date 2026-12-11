from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='d0e33dd124838e02054d43bc060f388c59d42943a0b45e031db36113271693ce'
s=base
old='if(addedC)$(\'view\').querySelector(`[data-maux="creature:${addedC.id}"]`)?.focus({preventScroll:true})};'
new='''if(addedC)$('view').querySelector(`[data-maux="creature:${addedC.id}"]`)?.focus({preventScroll:true});if(document.activeElement===document.body){const next=r.ok&&tab==='explore'&&addedEgg?$('view').querySelector('[data-maux="hatch"]'):null;(next||$('view').querySelector('h2[tabindex="-1"]')||menuButton).focus({preventScroll:true})}};'''
assert s.count(old)==1;s=s.replace(old,new)
old='title=true;closeMenu();render();syncAmbience();return';new='title=true;closeMenu();render();$(\'view\').querySelector(\'h2\')?.focus({preventScroll:true});syncAmbience();return';assert s.count(old)==1;s=s.replace(old,new)
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
