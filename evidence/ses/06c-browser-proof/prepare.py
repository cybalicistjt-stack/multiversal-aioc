from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='52c02d3fdd77e7d692872e3068b3ff426e388ede17bc67fd91da4d608dca49cf'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'06b-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_06B_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_06C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_06C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='5006cb3f703d8d6801f292f41f4c621776e94913cea611a082c356fcaac9b2ee' and len(a)==173480
for v,t in [('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_06C_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior06b.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('06B_Tester','06C_Tester').replace("endswith('06B')","endswith('06C')").replace('ce58c28c53f4deee3c255b2fd2ded279a934044e18df4fab40fde45b91bd3e3d','5006cb3f703d8d6801f292f41f4c621776e94913cea611a082c356fcaac9b2ee')
 (r/dst).write_text(s)
