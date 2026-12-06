from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='99a75bdc2694c563ec1218705c8a20df2f07d8176eccae2e9f800f8b6b91b911'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'14b-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_14B_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_14C_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='5e20ba53ce64aa160e3bf47a21872acce98781a207428db657992b51ce8d1a4e'
assert a.stat().st_size==496944
subprocess.run([sys.executable,str(p/'test_qualification.py'),str(a)],check=True)
subprocess.run([sys.executable,str(r.parent/'14a-browser-proof'/'test_accessibility.py'),str(a)],check=True)
for cycle,test in [('14c','test_capacity.cjs'),('13d','test_sensitivity.cjs'),('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior14b.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('14B_Tester','14C_Tester').replace("endswith('14B')","endswith('14C')").replace('ff6dd10b0ce144a6fe55bf3a7b77359cf90b75febca99f592c40dc245e82730e','5e20ba53ce64aa160e3bf47a21872acce98781a207428db657992b51ce8d1a4e')
 (r/dst).write_text(s)
