from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'06a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_06A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_06B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_06B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='ce58c28c53f4deee3c255b2fd2ded279a934044e18df4fab40fde45b91bd3e3d' and len(a)==156633
for v,t in [('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_06B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior06a.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('06A_Tester','06B_Tester').replace("endswith('06A')","endswith('06B')").replace('ebe7f76cc5c4d5822ccb5ca60725199f0f2d1c867ce59f9a0b8be1a542021354','ce58c28c53f4deee3c255b2fd2ded279a934044e18df4fab40fde45b91bd3e3d')
 (r/dst).write_text(s)
