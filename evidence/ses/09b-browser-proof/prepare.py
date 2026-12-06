from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='d3c2d09344f8bfa0ec378969ee111daaeb359f965eec771f47fc11b38e64fb85'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'09a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_09A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_09B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_09B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='3ff5983341b40ca5be41483e63ae17d3680f38cf377f9c6c95abb40dda4ba3a5' and len(a)==264200
for v,t in [('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_09B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior09a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('09A_Tester','09B_Tester').replace("endswith('09A')","endswith('09B')").replace('d08d9a6a56dd0a1c78a4d20ca0d735f040e77334a54b903abb6d169efbd3adea','3ff5983341b40ca5be41483e63ae17d3680f38cf377f9c6c95abb40dda4ba3a5')
 (r/dst).write_text(s)
