from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='1d9322b4d484f7a8bf3c34ee82689519d049e500374d5d9c6e8cc83c3c726ae4'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'11d-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_11D_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_12A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_12A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='d290c77818edfacd0be7df562ff0c2f9fb7d9d1f82b92781f503119275f94e97' and len(a)==388408
for v,t in [('12a','serialization'),('11d','pilot'),('11c','renderer'),('11b','material-rig'),('11a','mesh'),('10c','visualization'),('10b','morphometrics'),('10a','specimen'),('09c','functional'),('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_12A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior11d.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['11c','11b','11a','10c','10b','10a','09c','09b','09a','08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('11D_Tester','12A_Tester').replace("endswith('11D')","endswith('12A')").replace('d38f0a68aed18f9513ea3a510587b30e288dd8931f5300439a73b0864452f690','d290c77818edfacd0be7df562ff0c2f9fb7d9d1f82b92781f503119275f94e97')
 (r/dst).write_text(s)
