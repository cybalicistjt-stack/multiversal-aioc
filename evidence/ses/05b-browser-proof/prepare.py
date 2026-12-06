from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'05a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_05A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_05B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_05B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='7e5fc2fa38a3d85ef48f0ff33d6cbf296cb4c23b4146f4f734be4870a4e2489f' and len(a)==129797
for t in [r/'tests'/'budget.cjs',p/'tests'/'environment.cjs',p.parent/'04c-browser-proof'/'tests'/'drift.cjs',p.parent/'04b-browser-proof'/'tests'/'locus.cjs',p.parent/'04a-browser-proof'/'tests'/'inheritance.cjs',p.parent/'03c-browser-proof'/'tests'/'tick.cjs',p.parent/'03b-browser-proof'/'tests'/'population.cjs',p.parent/'03a-browser-proof'/'tests'/'kernel.cjs']:
 subprocess.run(['node',str(t),str(r/'dist'/'Multiversal_SES_05B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior05a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('05A_Tester','05B_Tester').replace("endswith('05A')","endswith('05B')").replace('8fa7d040631efc4c3508736f09ea37a697bdd837fa5f369a58707325ce62c7d2','7e5fc2fa38a3d85ef48f0ff33d6cbf296cb4c23b4146f4f734be4870a4e2489f')
 (r/dst).write_text(s)
