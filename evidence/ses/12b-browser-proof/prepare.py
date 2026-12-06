from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys,re
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='9fdd7b4bfeae8f6698175966a691b69af209e7bc41bdbef1c9afe56fc54d2843'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'12a-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_12A_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_12B_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='f9fd23ab20378f052f5f834c4e4a14fc80bc698780902f5559a8868fc4e5a102'
assert a.stat().st_size==404468
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'tests'/'browser.py','prior12a.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('12A_Tester','12B_Tester').replace("endswith('12A')","endswith('12B')").replace('d290c77818edfacd0be7df562ff0c2f9fb7d9d1f82b92781f503119275f94e97','f9fd23ab20378f052f5f834c4e4a14fc80bc698780902f5559a8868fc4e5a102')
 (r/dst).write_text(s)
