from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='de98ccea7d81801e57abfac01fc76555946d371f1d806ced243683030dfd0507'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'10c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_10C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_11A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_11A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='7811b9a45217409a986c656e8c997ee1d22cb24e60f2417c84265f4d2df7f115' and len(a)==327929
for v,t in [('11a','mesh'),('10c','visualization'),('10b','morphometrics'),('10a','specimen'),('09c','functional'),('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_11A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior10c.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['10b','10a','09c','09b','09a','08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('10C_Tester','11A_Tester').replace("endswith('10C')","endswith('11A')").replace('d7dcab7f9dcfae94be75dc1d454f660de4995d0e2f6b6f70126c61a3524c00ef','7811b9a45217409a986c656e8c997ee1d22cb24e60f2417c84265f4d2df7f115')
 (r/dst).write_text(s)
