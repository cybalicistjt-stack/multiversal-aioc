from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='c7c58638ff33d111e6b3d016e4000ce661a205df155df9c52fd96051e9fa4ade'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'10b-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_10B_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_10C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_10C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='d7dcab7f9dcfae94be75dc1d454f660de4995d0e2f6b6f70126c61a3524c00ef' and len(a)==317554
for v,t in [('10c','visualization'),('10b','morphometrics'),('10a','specimen'),('09c','functional'),('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_10C_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior10b.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['10a','09c','09b','09a','08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('10B_Tester','10C_Tester').replace("endswith('10B')","endswith('10C')").replace('364726b0878b7a8eaabc0c7709266efc21b2a604a5dcd14f29d7bd0ea46fb219','d7dcab7f9dcfae94be75dc1d454f660de4995d0e2f6b6f70126c61a3524c00ef')
 (r/dst).write_text(s)

# Repair acceptance navigation: open the existing collapsed pedigree panel by user action.
f=r/'tests'/'browser.py'
s=f.read_text()
a="loc('lineage-input').fill(json.dumps(x));click('viz-declared')"
b="page.locator('#fork-panel details').filter(has=loc('lineage-input')).locator('summary').click();loc('lineage-input').fill(json.dumps(x));click('viz-declared')"
assert s.count(a)==1
f.write_text(s.replace(a,b))
