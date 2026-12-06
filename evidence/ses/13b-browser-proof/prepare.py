from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='e0dbedd7aa65d06abde948904ea3da2cca5a5bd035a173dc518d11441b495865'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'13a-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_13A_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_13B_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='1e6a3dbf934f345b6d3c2e8532ce214e4f14e3f116c84ebc0aa772c41235ed19'
assert a.stat().st_size==452616
subprocess.run(['node',str(r/'test_calibration.cjs'),str(a)],check=True)
subprocess.run(['node',str(p/'test_datasets.cjs'),str(a)],check=True)
subprocess.run(['node',str(r.parent/'12d-browser-proof'/'test_replay.cjs'),str(a)],check=True)
subprocess.run(['node',str(r.parent/'12c-browser-proof'/'test_packages.cjs'),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior13a.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('13A_Tester','13B_Tester').replace("endswith('13A')","endswith('13B')").replace('50962d468c8ecdc212c31f6ce70ca8e8318aa5e6428b3ded9b3d298a83c454c9','1e6a3dbf934f345b6d3c2e8532ce214e4f14e3f116c84ebc0aa772c41235ed19')
 (r/dst).write_text(s)
