from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='44d4362b4e7f4a261395ebd3fda6ec214cb10006f593276a95c053515ee244d6'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'13b-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_13B_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_13C_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='82dfc93f82b9aab3fbdfe9285fa27092aa2fa6dafe0b742a642fc0824b581b81'
assert a.stat().st_size==464350
for cycle,test in [('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior13b.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('13B_Tester','13C_Tester').replace("endswith('13B')","endswith('13C')").replace('1e6a3dbf934f345b6d3c2e8532ce214e4f14e3f116c84ebc0aa772c41235ed19','82dfc93f82b9aab3fbdfe9285fa27092aa2fa6dafe0b742a642fc0824b581b81')
 (r/dst).write_text(s)
