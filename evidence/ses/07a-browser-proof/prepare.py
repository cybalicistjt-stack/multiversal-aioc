from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='67820be4ce2c629a132d3694fc8bfb9318acfd982a43c9e3a1bfe62cd9736957'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'06c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_06C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_07A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_07A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='5b8e62f180becf6b387f56c8a2f63aabbbed2e5a8e416b1a975cce3ff71f8aa3' and len(a)==190541
for v,t in [('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_07A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior06c.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('06C_Tester','07A_Tester').replace("endswith('06C')","endswith('07A')").replace('5006cb3f703d8d6801f292f41f4c621776e94913cea611a082c356fcaac9b2ee','5b8e62f180becf6b387f56c8a2f63aabbbed2e5a8e416b1a975cce3ff71f8aa3')
 (r/dst).write_text(s)
