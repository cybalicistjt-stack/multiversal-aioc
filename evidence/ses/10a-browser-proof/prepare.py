from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text()
assert hashlib.sha256(overlay.encode()).hexdigest()=='d55fb666b89d3f108caabc6135c80be4ab5991da8c575b0c73d87c8945d95c88'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'09c-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_09C_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_10A_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_10A_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='63b7c8c8dcbe82886d4a43b183cd4e6cf33a57246a99138569704d864a8dd330' and len(a)==291178
for v,t in [('10a','specimen'),('09c','functional'),('09b','topology'),('09a','reaction'),('08c','counterfactual'),('08b','trophic'),('08a','migration'),('07c','divergence'),('07b','loss'),('07a','forks'),('06c','integrated'),('06b','census'),('06a','recruitment'),('05c','survival'),('05b','budget'),('05a','environment'),('04c','drift'),('04b','locus'),('04a','inheritance'),('03c','tick'),('03b','population'),('03a','kernel')]:
 subprocess.run(['node',str(r.parent/(v+'-browser-proof')/'tests'/(t+'.cjs')),str(r/'dist'/'Multiversal_SES_10A_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior09c.py'),*[(p/('prior'+v+'.py'),'prior'+v+'.py') for v in ['09b','09a','08c','08b','08a','07c','07b','07a','06c','06b','06a','05c','05b','05a','04c','04b','04a','03c','03b','03a','02c']]]:
 s=src.read_text().replace('09C_Tester','10A_Tester').replace("endswith('09C')","endswith('10A')").replace('ce3a11b7d1949d705bd85669c726feef1652d6381ce7954764769a01390de027','63b7c8c8dcbe82886d4a43b183cd4e6cf33a57246a99138569704d864a8dd330')
 (r/dst).write_text(s)
