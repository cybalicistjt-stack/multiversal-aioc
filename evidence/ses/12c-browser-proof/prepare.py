from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='adf09b2b3422fe30b28eb6b129fd7a843721637c746a81c7a74836d1cc9e4f6b'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'12b-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_12B_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_12C_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='1e6270bc77e5d0e7060e7e20aa3698496a9a0b02734e55af958b384aada3fdd3'
assert a.stat().st_size==415451
subprocess.run(['node',str(r/'test_packages.cjs'),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior12b.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('12B_Tester','12C_Tester').replace("endswith('12B')","endswith('12C')").replace('f9fd23ab20378f052f5f834c4e4a14fc80bc698780902f5559a8868fc4e5a102','1e6270bc77e5d0e7060e7e20aa3698496a9a0b02734e55af958b384aada3fdd3')
 (r/dst).write_text(s)
