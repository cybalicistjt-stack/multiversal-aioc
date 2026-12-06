from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='ae0de54d05ae50abe48d922da9e625f9aef7389e0bdbadd1fecceb3762fef112'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'08a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_08A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_08B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_08B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='693df400f7047a4f860a60b17e7d3faddf5b353abe7f65d052f8a5fbcdf1f2f3' and len(a)==232617
for v,t in [('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_08B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior08a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('08A_Tester','08B_Tester').replace("endswith('08A')","endswith('08B')").replace('75891310ae0481556eb3c1ffb61412be382219bf8c8cd16b84c45fc76128f71c','693df400f7047a4f860a60b17e7d3faddf5b353abe7f65d052f8a5fbcdf1f2f3')
 (r/dst).write_text(s)
