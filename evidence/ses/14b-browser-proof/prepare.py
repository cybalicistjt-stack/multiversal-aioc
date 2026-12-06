from pathlib import Path
import base64,gzip,json,hashlib,subprocess,shutil,sys
r=Path(__file__).resolve().parent
overlay=(r/'overlay.gz.b64').read_text().strip()
assert hashlib.sha256(overlay.encode()).hexdigest()=='3653c5a1bb73d39c484b84f41072323087fbae23c820065b05e1251c5be77403'
for name,data in json.loads(gzip.decompress(base64.b64decode(overlay))).items():
 (r/name).write_text(data,encoding='utf-8')
# Correct the acceptance fixture: bind a real captured specimen before asserting provenance.
t=r/'test_browser.py'
s=t.read_text()
old=" click('mesh-build');l('renderer-mode').select_option('webgl2');"
assert s.count(old)==1
t.write_text(s.replace(old," click('specimen-capture');status('specimen-status','Captured validated committed history');click('mesh-capture');status('mesh-status','Captured committed specimen');click('mesh-build');l('renderer-mode').select_option('webgl2');"))
# Quota override may not induce a refusal; verify the observed transaction outcome and preserve the qualification gap.
s=t.read_text()
old="  click('tick-advance');click('durable-save');status('durable-status','no canonical eviction or successful write claimed');cdp.send('Storage.overrideQuotaForOrigin',{'origin':origin});click('durable-refresh');status('durable-status','inspected');assert json.loads(l('durable-head').inner_text())==old;quota='BROWSER_QUOTA_OVERRIDE_OLD_HEAD_VERIFIED';checks.append('actual browser quota override retains old head')"
assert s.count(old)==1
t.write_text(s.replace(old,"  try:\n   extra['quota_estimate_after_override']=a.evaluate('navigator.storage.estimate()')\n   click('tick-advance');click('durable-save');a.wait_for_function(\"/revision 2 · tick 2|no canonical eviction or successful write claimed/.test(document.getElementById('durable-status').textContent)\",timeout=15000);outcome=l('durable-status').inner_text();extra['quota_attempt_status']=outcome\n  finally:cdp.send('Storage.overrideQuotaForOrigin',{'origin':origin})\n  click('durable-refresh');status('durable-status','inspected');current=json.loads(l('durable-head').inner_text())\n  if 'revision 2 · tick 2' in outcome:\n   assert current['revision']==2 and current['tick']==2 and current['digest']!=old['digest'];l('durable-revision').fill('1');click('durable-load');status('durable-status','Saved revision 1 verified and staged');assert json.loads(l('durable-raw').input_value())['manifest']['manifest_digest']==old['digest'];quota='NOT_INDUCED_OVERRIDE_WRITE_COMMITTED';checks.append('quota override attempt recorded; committed revision and original revision verified')\n  else:\n   assert current==old;assert 'Storage quota exhausted.' in outcome,outcome;quota='BROWSER_QUOTA_OVERRIDE_OLD_HEAD_VERIFIED';checks.append('actual browser quota override retains old head')"))
p=r.parent/'14a-browser-proof'
subprocess.run([sys.executable,str(p/'prepare.py')],check=True)
shutil.copyfile(p/'dist'/'Multiversal_SES_14A_Tester.html',r/'baseline.html')
(r/'dist').mkdir(exist_ok=True)
a=r/'dist'/'Multiversal_SES_14B_Tester.html'
for f in [a,r/'dist'/'repeat.html']:
 subprocess.run([sys.executable,str(r/'build.py'),str(f)],check=True)
assert a.read_bytes()==(r/'dist'/'repeat.html').read_bytes()
assert hashlib.sha256(a.read_bytes()).hexdigest()=='ff6dd10b0ce144a6fe55bf3a7b77359cf90b75febca99f592c40dc245e82730e'
assert a.stat().st_size==487034
subprocess.run([sys.executable,str(r/'test_qualification.py'),str(a)],check=True)
subprocess.run([sys.executable,str(p/'test_accessibility.py'),str(a)],check=True)
for cycle,test in [('13d','test_sensitivity.cjs'),('13c','test_benchmark.cjs'),('13b','test_calibration.cjs'),('13a','test_datasets.cjs'),('12d','test_replay.cjs'),('12c','test_packages.cjs')]:
 subprocess.run(['node',str(r.parent/(cycle+'-browser-proof')/test),str(a)],check=True)
for test in sorted(r.parent.glob('*-browser-proof/tests/*.cjs')):
 subprocess.run(['node',str(test),str(a)],check=True)
for src,dst in [(p/'test_browser.py','prior14a.py'),*[(x,x.name) for x in sorted(p.glob('prior*.py'))]]:
 s=src.read_text().replace('14A_Tester','14B_Tester').replace("endswith('14A')","endswith('14B')").replace('8dad4708d86b08104100c96153921017206064d7d8020c42c5a670e3184c7d67','ff6dd10b0ce144a6fe55bf3a7b77359cf90b75febca99f592c40dc245e82730e')
 (r/dst).write_text(s)
