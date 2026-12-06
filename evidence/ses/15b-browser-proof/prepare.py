from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='a79668f1ac848da8cf95202ad5f92fd37e468c50c4e2bcc2edc0dc938b0333c8'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'15a-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_15A_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_15B_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='0a2c59ef19dfcad3f04353f35bf227e7eab9b8ff98fe82312d30fb6031eb72f3'
assert a.stat().st_size==533816
subprocess.run([sys.executable,str(r/'audit_artifact.py'),str(a),str(r/'baseline.html'),str(r/'dist'/'artifact-receipt.json')],check=True)
subprocess.run(['node',str(p/'verify_registry.cjs'),str(a),str(p/'L04-fixture-registry.json')],check=True)
subprocess.run([sys.executable,str(r.parent/'14b-browser-proof'/'test_qualification.py'),str(a)],check=True)
subprocess.run([sys.executable,str(r.parent/'14a-browser-proof'/'test_accessibility.py'),str(a)],check=True)
for cycle,test in [('15b','test_release.cjs'),('15a','test_regression.cjs'),('14d','test_security.cjs'),('14c','test_capacity.cjs'),('13d','test_sensitivity.cjs'),('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior15a.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('15A_Tester','15B_Tester').replace("endswith('15A')","endswith('15B')").replace('438a3a6787d859073148931d538fb3a4acdd2184484cc397668761b1cb916a4d','0a2c59ef19dfcad3f04353f35bf227e7eab9b8ff98fe82312d30fb6031eb72f3')
 (r/dst).write_text(s)
