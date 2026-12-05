from pathlib import Path
import base64,gzip,json,subprocess,hashlib
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
subprocess.run(['python',str(r.parent/'01b-browser-proof'/'build.py'),str(r/'src'/'baseline.html')],check=True)
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_01C_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build'/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_01C_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='1f8c1581779e345c7c4f7a11011f5efe86c576a20809c5d2efe924d098821abb'
