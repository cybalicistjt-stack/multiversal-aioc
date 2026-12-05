from pathlib import Path
import subprocess,hashlib,shutil
r=Path(__file__).resolve().parent
p=r.parent/'02a-browser-proof'
subprocess.run(['python',str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_02A_Tester.html',r/'src'/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
for f in ['Multiversal_SES_02B_Tester.html','repeat.html']:
 subprocess.run(['python',str(r/'build.py'),str(r/'dist'/f)],check=True)
a=(r/'dist'/'Multiversal_SES_02B_Tester.html').read_bytes()
assert a==(r/'dist'/'repeat.html').read_bytes() and hashlib.sha256(a).hexdigest()=='1b8ef31d39cfb16a8e0b3ccc62d2492212470a23988782d92afd9e2b8571b168' and len(a)==49680
s=(p/'tests'/'browser.py').read_text().replace('02A_Tester','02B_Tester').replace('b84aaa8d9c309b529ef15e283ed59734ac6ed0b134106a9d9d4b88974d4ed367','1b8ef31d39cfb16a8e0b3ccc62d2492212470a23988782d92afd9e2b8571b168')
assert s.count(' for w in (390,320):')==1
(r/'browser.py').write_text(s.replace(' for w in (390,320):',(r/'browser-addition.txt').read_text()+' for w in (390,320):'))
