from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='d90485e35658d395fba5522277a35ab5b272ae9171dac62e4afab342be59ecb3'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'11a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_11A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_11B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_11B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='8bc9337ca8e08fd7de195d79305d596f74ae3bdd683ffd07b1ec811a3b980dd6' and len(a)==341634
for v,t in [('11b','material-rig'),('11a','mesh'),('10c','visualization'),('10b','morphometrics'),('10a','specimen'),('09c','functional'),('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_11B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior11a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['10c','10b','10a','09c','09b','09a','08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('11A_Tester','11B_Tester').replace("endswith('11A')","endswith('11B')").replace('7811b9a45217409a986c656e8c997ee1d22cb24e60f2417c84265f4d2df7f115','8bc9337ca8e08fd7de195d79305d596f74ae3bdd683ffd07b1ec811a3b980dd6')
 (r/dst).write_text(s)
