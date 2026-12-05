from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
subprocess.run(['python',str(r.parent/'01c-browser-proof'/'prepare.py')],check=True)
shutil.copyfile(r.parent/'01c-browser-proof'/'dist'/'Multiversal_SES_01C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_02A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build'/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_02A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='b84aaa8d9c309b529ef15e283ed59734ac6ed0b134106a9d9d4b88974d4ed367'
subprocess.run(['node',str(r/'tests'/'seed.cjs'),str(r/'dist'/'Multiversal_SES_02A_Tester.html')],check=True)
