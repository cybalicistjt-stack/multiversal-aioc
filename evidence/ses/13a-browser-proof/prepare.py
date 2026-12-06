from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='275eb76aff8f841d608e7b98585282280a4126944c68a44d9d7804c5654dd64e'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'12d-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_12D_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_13A_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='50962d468c8ecdc212c31f6ce70ca8e8318aa5e6428b3ded9b3d298a83c454c9'
assert a.stat().st_size==444511
subprocess.run(['node',str(r/'test_datasets.cjs'),str(a)],check=True)
subprocess.run(['node',str(p/'test_replay.cjs'),str(a)],check=True)
subprocess.run(['node',str(r.parent/'12c-browser-proof'/'test_packages.cjs'),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior12d.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('12D_Tester','13A_Tester').replace("endswith('12D')","endswith('13A')").replace('af7feeb3678879a82a3a67ff27798b06248b78032f04ced39e16c1ea3bb84e9c','50962d468c8ecdc212c31f6ce70ca8e8318aa5e6428b3ded9b3d298a83c454c9')
 (r/dst).write_text(s)
