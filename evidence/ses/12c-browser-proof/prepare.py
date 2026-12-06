from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='060d9a1d467ea089263aabbc82c814ad138cbe8ce79f1ba8e5cba296e0d4f0b2'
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
assert hashlib.sha256(a.read_bytes()).hexdigest()=='091beb42027f5f5e1015e100cf38fbd5c4d27961ebe9514953454f93aaa2ba10'
assert a.stat().st_size==416272
subprocess.run(['node',str(r/'test_packages.cjs'),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior12b.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('12B_Tester','12C_Tester').replace("endswith('12B')","endswith('12C')").replace('f9fd23ab20378f052f5f834c4e4a14fc80bc698780902f5559a8868fc4e5a102','091beb42027f5f5e1015e100cf38fbd5c4d27961ebe9514953454f93aaa2ba10')
 (r/dst).write_text(s)
