from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'02b-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_02B_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_02C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build'/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_02C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='6ee27e13028abb79dabca3ae3bf75cf7f88346cc07e1f600290c6a656c980f02' and len(a)==61722
subprocess.run(['node',str(r/'tests'/'import.cjs'),str(r/'dist'/'Multiversal_SES_02C_Tester.html')],check=True)
s=(p/'browser.py').read_text().replace('02B_Tester','02C_Tester').replace('1b8ef31d39cfb16a8e0b3ccc62d2492212470a23988782d92afd9e2b8571b168','6ee27e13028abb79dabca3ae3bf75cf7f88346cc07e1f600290c6a656c980f02')
assert s.count(' for w in (390,320):')==1
(r/'browser.py').write_text(s.replace(' for w in (390,320):',(r/'browser-addition.txt').read_text()+' for w in (390,320):'))
