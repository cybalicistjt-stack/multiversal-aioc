from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil,re
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'02c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_02C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_03A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_03A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='bf3a038696280badb6abd6c524d1ea5734776b698274bcdad4a14abfef42eb75' and len(a)==68757
prior=(r/'src'/'baseline.html').read_text()
assert re.findall(r'<script[^>]*>(.*?)</script>',prior,re.S)==re.findall(r'<script[^>]*>(.*?)</script>',a.decode(),re.S)[:-1]
subprocess.run(['node',str(r/'tests'/'kernel.cjs'),str(r/'dist'/'Multiversal_SES_03A_Tester.html')],check=True)
s=(p/'browser.py').read_text().replace('02C_Tester','03A_Tester').replace('6ee27e13028abb79dabca3ae3bf75cf7f88346cc07e1f600290c6a656c980f02','bf3a038696280badb6abd6c524d1ea5734776b698274bcdad4a14abfef42eb75')
(r/'prior-browser.py').write_text(s)
