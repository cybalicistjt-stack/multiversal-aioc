from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='24046aced9c3d2c5e4881228cf84589a343cfae0d2cf5a52f2d0aab8c5f326d0'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
p=r.parent/'13d-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_13D_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_14A_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='8dad4708d86b08104100c96153921017206064d7d8020c42c5a670e3184c7d67'
assert a.stat().st_size==480721
subprocess.run([sys.executable,str(r/'test_accessibility.py'),str(a)],check=True)
for cycle,test in [('13d','test_sensitivity.cjs'),('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior13d.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('13D_Tester','14A_Tester').replace("endswith('13D')","endswith('14A')").replace('8689c61c2f64a450a11572a0f00fcd3ee4dc266d874b17e7d2b9726b329d56fe','8dad4708d86b08104100c96153921017206064d7d8020c42c5a670e3184c7d67')
 (r/dst).write_text(s)
