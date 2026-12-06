from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='5199dd9c2a400de4fc5abf9056a19d6ec8fc8bac79ba89836b765363bc8b03d5'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'12c-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_12C_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_12D_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='af7feeb3678879a82a3a67ff27798b06248b78032f04ced39e16c1ea3bb84e9c'
assert a.stat().st_size==430379
subprocess.run(['node',str(r/'test_replay.cjs'),str(a)],check=True)
subprocess.run(['node',str(p/'test_packages.cjs'),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior12c.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('12C_Tester','12D_Tester').replace("endswith('12C')","endswith('12D')").replace('091beb42027f5f5e1015e100cf38fbd5c4d27961ebe9514953454f93aaa2ba10','af7feeb3678879a82a3a67ff27798b06248b78032f04ced39e16c1ea3bb84e9c')
 (r/dst).write_text(s)
