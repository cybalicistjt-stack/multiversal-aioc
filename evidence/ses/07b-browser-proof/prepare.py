from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='f4ba126621cee367b7f00177f19dc9b69f337e96843f8406698cc4607c839e1a'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'07a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_07A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_07B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_07B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='9ae5fd3cd0af4f28ad5561100c1c94e7addbbe5fa96713c23ccae2e258b5bb4f' and len(a)==202512
for v,t in [('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_07B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior07a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('07A_Tester','07B_Tester').replace("endswith('07A')","endswith('07B')").replace('5b8e62f180becf6b387f56c8a2f63aabbbed2e5a8e416b1a975cce3ff71f8aa3','9ae5fd3cd0af4f28ad5561100c1c94e7addbbe5fa96713c23ccae2e258b5bb4f')
 (r/dst).write_text(s)
