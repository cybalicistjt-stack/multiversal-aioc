from pathlib import Path
import hashlib,re,sys
src=Path(sys.argv[1]);out=Path(sys.argv[2]);base=src.read_text();assert hashlib.sha256(src.read_bytes()).hexdigest()=='47f229a7a2ad587e353192e38c7dfdea4a4e6acb6163f7558fc44dab5720e8d0'
s=base
needle='function biome(kind){';assert s.count(needle)==1;s=s.replace(needle,Path(__file__).with_name('nursery.js').read_text()+needle+"if(kind==='nursery')return auroraNursery();")
needle='/* MAUX-XENOBIOLOGIST-06: scene art';assert s.count(needle)==1;s=s.replace(needle,'''/* C43: milestone takes temporary precedence over the tutorial; restore the lesson when it expires. */
.maux-scene:has(.slice-feedback[data-milestone]) .lesson-note{visibility:hidden}
/* MAUX-XENOBIOLOGIST-06: scene art''')
assert re.findall(r'<script>(.*?)</script>',s,re.S)[:2]==re.findall(r'<script>(.*?)</script>',base,re.S)[:2]
out.write_text(s);print(out.stat().st_size,hashlib.sha256(out.read_bytes()).hexdigest())
