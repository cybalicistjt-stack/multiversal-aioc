from pathlib import Path
import sys, hashlib
p=Path(sys.argv[1]); out=Path(sys.argv[2]); raw=p.read_bytes(); assert hashlib.sha256(raw).hexdigest()=='e9362124bb05a4b92519883fd7a2ac6db64ce04289a7c6b1099415ce1bf955c1'; s=raw.decode()
def once(a,b):
 global s
 assert s.count(a)==1,(a,s.count(a));s=s.replace(a,b,1)
once("q('#quiet').addEventListener('click',()=>{const v=document.body.classList.toggle('quiet');q('#quiet').setAttribute('aria-pressed',String(v));});",'')
once("const mode=(m)=>{b.dataset.gfx=m;b.classList.toggle('quiet',m==='quiet');buttons.forEach((el,i)=>el.setAttribute('aria-pressed',String(['rich','quiet','contrast'][i]===m)));};buttons[0].addEventListener('click',()=>mode('rich'));buttons[1].addEventListener('click',()=>mode(b.classList.contains('quiet')?'quiet':'rich'));buttons[2].addEventListener('click',()=>mode('contrast'));", "const modes=['rich','quiet','contrast'],modeKey='multiversal.mbf.graphics.mode';const mode=(m)=>{if(!modes.includes(m))m='rich';b.dataset.gfx=m;b.classList.toggle('quiet',m==='quiet');buttons.forEach((el,i)=>el.setAttribute('aria-pressed',String(modes[i]===m)));try{localStorage.setItem(modeKey,m)}catch{}};buttons[0].addEventListener('click',()=>mode('rich'));buttons[1].addEventListener('click',()=>mode('quiet'));buttons[2].addEventListener('click',()=>mode('contrast'));")
once("update();}mode('rich');})();", "update();}let preferred='rich';try{preferred=localStorage.getItem(modeKey)||'rich'}catch{}mode(preferred);})();")
out.write_bytes(s.encode());print(out,len(s.encode()),hashlib.sha256(out.read_bytes()).hexdigest())
