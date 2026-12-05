from pathlib import Path
import hashlib,sys,gzip,base64,re
root=Path(__file__).resolve().parent
src=root
base=gzip.decompress(base64.b64decode((root.parent/'01a-browser-proof'/'exact-html.gz.b64').read_text()))
assert hashlib.sha256(base).hexdigest()=='c4c8b0bd20902ee4012afacd94ec18a0e2d5a634606aa0dc899c996ef26b386b'
s=base.decode('utf-8')
def one(a,b):
    global s
    assert s.count(a)==1, f'expected exactly one marker: {a}'
    s=s.replace(a,b,1)
one('Studio | 01A','Studio | 01B')
one('Development 01A · Source baseline &amp; extraction boundary','Development 01B · Versioned workspace')
one('</style>',(src/'shell.css').read_text(encoding='utf-8')+'</style>')
one('<body><header>','<body><a class="skip" href="#workspace-main">Skip to workspace</a><header>')
one('<main><div class="facts">','<main id="workspace-main">'+(src/'shell.html').read_text(encoding='utf-8')+'<section id="view-source" aria-labelledby="heading-source" hidden><div class="facts">')
one('<h2>NCCT D30 baseline</h2>','<h2 id="heading-source" tabindex="-1">NCCT D30 baseline</h2>')
one('01A · 1 of 49 planned','01B · 2 of 49 planned')
one('Current: local identity audit','Verified: local identity audit')
one('<small>Planned next</small>','<small>Current: workspace shell</small>')
one('</aside></div><p class="foot">','</aside></div></section><p class="foot">')
one('</script></body></html>','</script><script>\n'+(src/'shell.js').read_text(encoding='utf-8')+'</script></body></html>')
old=re.findall(r'<script>([\s\S]*?)</script>',base.decode('utf-8'))
new=re.findall(r'<script>([\s\S]*?)</script>',s)
assert new[:1]==old and len(new)==2
out=Path(sys.argv[1]) if len(sys.argv)>1 else root/'Multiversal_SES_01B_Tester.html'
out.write_bytes(s.encode('utf-8'))
digest=hashlib.sha256(out.read_bytes()).hexdigest()
assert digest=='3ae4bfd987a760cc7705cc77fc064c04370cf39429471e7dc87e90bdd7e4da02' and out.stat().st_size==12972,(digest,out.stat().st_size)
print(f'{digest}  {out.name} ({out.stat().st_size} bytes)')
