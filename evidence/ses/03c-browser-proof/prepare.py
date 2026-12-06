from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'03b-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_03B_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_03C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_03C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='96a77b00b84871863206f71209d2e0d4ef7561321e1ca041312f42b86adfd12e' and len(a)==89469
for t in [r/'tests'/'tick.cjs',p/'tests'/'population.cjs',p.parent/'03a-browser-proof'/'tests'/'kernel.cjs']:
 subprocess.run(['node',str(t),str(r/'dist'/'Multiversal_SES_03C_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior03b.py'),(p/'prior03a.py','prior03a.py'),(p/'prior02c.py','prior02c.py')]:
 s=src.read_text().replace('03B_Tester','03C_Tester').replace("endswith('03B')","endswith('03C')").replace('7775fbc49c588ce751258820bda865f65dbb6c6128c65ca41db59af72de5fe02','96a77b00b84871863206f71209d2e0d4ef7561321e1ca041312f42b86adfd12e')
 (r/dst).write_text(s)
