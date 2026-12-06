from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'03a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_03A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_03B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_03B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='7775fbc49c588ce751258820bda865f65dbb6c6128c65ca41db59af72de5fe02' and len(a)==78133
for t in [r/'tests'/'population.cjs',p/'tests'/'kernel.cjs']:
 subprocess.run(['node',str(t),str(r/'dist'/'Multiversal_SES_03B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior03a.py'),(p/'prior-browser.py','prior02c.py')]:
 s=src.read_text().replace('03A_Tester','03B_Tester').replace("endswith('03A')","endswith('03B')").replace('bf3a038696280badb6abd6c524d1ea5734776b698274bcdad4a14abfef42eb75','7775fbc49c588ce751258820bda865f65dbb6c6128c65ca41db59af72de5fe02')
 (r/dst).write_text(s)
