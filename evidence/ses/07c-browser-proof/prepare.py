from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='b84c1d23acd55f5bdb66e176b323b0ad83df8e86fd380aee45fc86e92ebdb4b7'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'07b-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_07B_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_07C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_07C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='d54688f254e9f0d6e4a600241d89e9906f01a73c80920c60d94b7d17925e1bd7' and len(a)==213163
for v,t in [('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_07C_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior07b.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('07B_Tester','07C_Tester').replace("endswith('07B')","endswith('07C')").replace('9ae5fd3cd0af4f28ad5561100c1c94e7addbbe5fa96713c23ccae2e258b5bb4f','d54688f254e9f0d6e4a600241d89e9906f01a73c80920c60d94b7d17925e1bd7')
 (r/dst).write_text(s)
