from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='3c39d2fc03b67a57babdc3f3cea88b32e69fcf513c34aa7a974913ee9b81d742'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'14d-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_14D_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_15A_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='d20b2bd30baecf1e21541797a5bccf15afc70b145bbaa486841833fcd972c1e4'
assert a.stat().st_size==525048
subprocess.run(['node',str(r/'verify_registry.cjs'),str(a),str(r/'L04-fixture-registry.json')],check=True)
subprocess.run([sys.executable,str(r.parent/'14b-browser-proof'/'test_qualification.py'),str(a)],check=True)
subprocess.run([sys.executable,str(r.parent/'14a-browser-proof'/'test_accessibility.py'),str(a)],check=True)
for cycle,test in [('15a','test_regression.cjs'),('14d','test_security.cjs'),('14c','test_capacity.cjs'),('13d','test_sensitivity.cjs'),('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior14d.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('14D_Tester','15A_Tester').replace("endswith('14D')","endswith('15A')").replace('7da29835badab8fc8b13c72229ff7a3a41b2edfd90d7874e1dbdfc517c7ea091','d20b2bd30baecf1e21541797a5bccf15afc70b145bbaa486841833fcd972c1e4')
 (r/dst).write_text(s)
