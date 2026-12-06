from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'04c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_04C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_05A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_05A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='8fa7d040631efc4c3508736f09ea37a697bdd837fa5f369a58707325ce62c7d2' and len(a)==121064
for t in [r/'tests'/'environment.cjs',p/'tests'/'drift.cjs',p.parent/'04b-browser-proof'/'tests'/'locus.cjs',p.parent/'04a-browser-proof'/'tests'/'inheritance.cjs',p.parent/'03c-browser-proof'/'tests'/'tick.cjs',p.parent/'03b-browser-proof'/'tests'/'population.cjs',p.parent/'03a-browser-proof'/'tests'/'kernel.cjs']:
 subprocess.run(['node',str(t),str(r/'dist'/'Multiversal_SES_05A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior04c.py'),(p/'prior04b.py','prior04b.py'),(p/'prior04a.py','prior04a.py'),(p/'prior03c.py','prior03c.py'),(p/'prior03b.py','prior03b.py'),(p/'prior03a.py','prior03a.py'),(p/'prior02c.py','prior02c.py')]:
 s=src.read_text().replace('04C_Tester','05A_Tester').replace("endswith('04C')","endswith('05A')").replace('0203af562d60158576457648712a87284ea9faab7c775048ff7991535a8433cc','8fa7d040631efc4c3508736f09ea37a697bdd837fa5f369a58707325ce62c7d2')
 (r/dst).write_text(s)
