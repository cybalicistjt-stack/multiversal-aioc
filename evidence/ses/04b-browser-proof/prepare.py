from pathlib import Path
import base64,gzip,json,subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
for name,data in json.loads(gzip.decompress(base64.b64decode((r/'overlay.gz.b64').read_text()))).items():
 p=r/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(data,encoding='utf-8')
p=r.parent/'04a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_04A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_04B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_04B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='771348742ddef743daafb0ccdfbd50afafee30f9b59daaab8ac3381f7f544777' and len(a)==104428
for t in [r/'tests'/'locus.cjs',p/'tests'/'inheritance.cjs',p.parent/'03c-browser-proof'/'tests'/'tick.cjs',p.parent/'03b-browser-proof'/'tests'/'population.cjs',p.parent/'03a-browser-proof'/'tests'/'kernel.cjs']:
 subprocess.run(['node',str(t),str(r/'dist'/'Multiversal_SES_04B_Tester.html')],check=True)
for src,dst in [(p/'tests'/'browser.py','prior04a.py'),(p/'prior03c.py','prior03c.py'),(p/'prior03b.py','prior03b.py'),(p/'prior03a.py','prior03a.py'),(p/'prior02c.py','prior02c.py')]:
 s=src.read_text().replace('04A_Tester','04B_Tester').replace("endswith('04A')","endswith('04B')").replace('2581e0edc611301f4c9b0180dae0523f91e6f67c419faf4e4e51b8a6e9f07f6c','771348742ddef743daafb0ccdfbd50afafee30f9b59daaab8ac3381f7f544777')
 (r/dst).write_text(s)
