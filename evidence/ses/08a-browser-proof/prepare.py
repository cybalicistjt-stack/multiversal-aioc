from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='89eaa66de914f6bc8e739e0a105f5adfb1b743c33e18ebc4a40da2bdc75ef7da'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'07c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_07C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_08A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_08A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='75891310ae0481556eb3c1ffb61412be382219bf8c8cd16b84c45fc76128f71c' and len(a)==222901
for v,t in [('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_08A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior07c.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('07C_Tester','08A_Tester').replace("endswith('07C')","endswith('08A')").replace('d54688f254e9f0d6e4a600241d89e9906f01a73c80920c60d94b7d17925e1bd7','75891310ae0481556eb3c1ffb61412be382219bf8c8cd16b84c45fc76128f71c')
 (r/dst).write_text(s)
