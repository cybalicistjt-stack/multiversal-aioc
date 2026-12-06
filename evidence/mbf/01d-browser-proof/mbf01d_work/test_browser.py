from pathlib import Path
from datetime import datetime,timezone
from playwright.sync_api import sync_playwright,expect
import json,hashlib,os,shutil
root=Path(__file__).resolve().parent.parent
html=root/'Multiversal_MBF_01D_Tester.html'
key='multiversal.mbf.save.v1'
report={'sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'checks':[]}
with sync_playwright() as p:
 exe=next((path for name in ['google-chrome','google-chrome-stable','chromium','chromium-browser'] if (path:=shutil.which(name))),None)
 browser=p.chromium.launch(executable_path=exe,args=['--no-sandbox'])
 report['browser']=browser.version
 for width,height in [(1440,900),(390,844),(320,780)]:
  ctx=browser.new_context(viewport={'width':width,'height':height},offline=True,reduced_motion='reduce')
  page=ctx.new_page();errors=[];requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
  direct=os.environ.get('MBF_FILE_ORIGIN')=='1'
  url=html.as_uri() if direct else 'about:blank'
  def load(reload=False, overrides=None):
   # Freeze the wall clock at the same instant across simulated reloads. Seed the
   # checkpoint AFTER the previous document's pagehide handler has run.
   now=page.evaluate('Date.now()') if reload else 1700000000000
   if direct:
    if reload:
     if overrides:
      stamp='seed-'+str(len(requests));page.add_init_script("if(!sessionStorage.getItem("+json.dumps(stamp)+")){const values="+json.dumps(overrides)+";for(const [k,v] of Object.entries(values))localStorage.setItem(k,v);sessionStorage.setItem("+json.dumps(stamp)+",'1')}")
     page.reload(wait_until='load')
    else:page.goto(url,wait_until='load')
   else:
    values=page.evaluate('window.__storage||{}') if reload else {}
    values.update(overrides or {})
    # set_content replaces document and its JS realm only after navigation.
    page.goto('about:blank');page.clock.install(time=datetime.fromtimestamp(now/1000,timezone.utc))
    shim="<script>window.__storage="+json.dumps(values)+";Object.defineProperty(window,'localStorage',{configurable:true,value:{getItem:k=>window.__storage[k]??null,setItem:(k,v)=>window.__storage[k]=String(v),removeItem:k=>delete window.__storage[k]}});</script>"
    page.set_content(html.read_text().replace('<script id="ui">',shim+'<script id="ui">'),wait_until='load')
  page.clock.install(time=datetime.fromtimestamp(1700000000,timezone.utc));load();expect(page.locator('#topBalance')).to_have_text('25 CR')
  op=page.locator('#overviewCards');c=op.locator('[data-operation="commerce"]');m=op.locator('[data-operation="mining"]')
  c.locator('[data-action="start"]').click();m.locator('[data-action="start"]').click();page.clock.run_for(4600)
  c.locator('[data-action="start"]').click();page.clock.run_for(2100);expect(page.locator('#topBalance')).to_have_text('59 CR')
  c.locator('[data-action="manager"]').click();expect(page.locator('#topBalance')).to_have_text('9 CR')
  nav=page.locator('.sidebar nav' if width>800 else '.tabs-mobile');nav.locator('[data-view="roadmap"]').click()
  page.locator('#save-now').click();expect(page.locator('#save-state')).to_contain_text('Saved locally')
  page.locator('#export-save').click();raw=page.locator('#save-text').input_value();v=json.loads(raw);assert v['version']==1 and v['state']['managers']['commerce']['enabled']
  with page.expect_download() as event:page.locator('#download-save').click()
  downloaded=event.value;assert downloaded.suggested_filename=='Multiversal_MBF_Save_v1.json';assert json.loads(Path(downloaded.path()).read_text())['state']['credits']==9
  page.locator('#save-file').set_input_files({'name':'backup.json','mimeType':'application/json','buffer':raw.encode()});expect(page.locator('#save-text')).to_have_value(raw)
  # Simulate a saved checkpoint from ten seconds ago, then reload; don't use real sleep.
  aged=json.loads(raw);aged['savedAt']=page.evaluate('Date.now()')-10000
  load(True,{key:json.dumps(aged)});expect(page.locator('#topBalance')).to_have_text('49 CR');expect(page.locator('#offline-summary')).to_contain_text('40 CR');expect(page.locator('#return-summary')).to_contain_text('40 CR');expect(page.locator('#return-summary')).to_be_visible()
  load(True);expect(page.locator('#topBalance')).to_have_text('49 CR')
  nav.locator('[data-view="roadmap"]').click();page.locator('#save-text').fill('{broken')
  page.locator('#import-save').click();expect(page.locator('#save-message')).to_contain_text('Import rejected');expect(page.locator('#topBalance')).to_have_text('49 CR')
  page.locator('#save-text').fill(raw);page.once('dialog',lambda d:d.dismiss());page.locator('#import-save').click();expect(page.locator('#save-message')).to_contain_text('Import cancelled')
  # Explicit import restores a chosen snapshot; exported timestamp may be aged by a few ms, no extra cycles expected.
  v['savedAt']=page.evaluate('Date.now()');page.locator('#save-text').fill(json.dumps(v));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();expect(page.locator('#topBalance')).to_have_text('9 CR')
  page.locator('#save-now').click();backup=page.evaluate('k=>localStorage.getItem(k)',key)
  load(True,{key:'corrupt',key+'.backup':backup});expect(page.locator('#offline-summary')).to_contain_text('Recovered backup');expect(page.locator('#topBalance')).to_have_text('9 CR')
  # Reset requires confirmation and returns to starting balance.
  nav.locator('[data-view="roadmap"]').click();page.once('dialog',lambda d:d.dismiss());page.locator('#reset-save').click();expect(page.locator('#topBalance')).to_have_text('9 CR')
  page.once('dialog',lambda d:d.accept());page.locator('#reset-save').click();expect(page.locator('#topBalance')).to_have_text('25 CR')
  for view in ['empire','enterprises','roadmap']:
   nav.locator(f'[data-view="{view}"]').click();d=page.evaluate("() => ({doc:document.documentElement.scrollWidth,small:[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length && b.getBoundingClientRect().height<43.9).length})")
   assert d['doc']<=width and d['small']==0,(width,view,d)
  assert not errors and all(x==url for x in requests),(errors,requests)
  if width in (1440,390):page.screenshot(path=str(root/f'MBF_01D_{width}.png'),full_page=True,animations='disabled')
  report['checks'].append({'viewport':width,'save_reload_offline':'PASS','import_rejection_confirmation':'PASS','backup_recovery_reset':'PASS','layout':'PASS','errors':errors,'extra_requests':[]})
  ctx.close()
 # Test denial: opaque origin cannot use localStorage; portable export stays available.
 ctx=browser.new_context(offline=True);page=ctx.new_page();page.add_init_script("Object.defineProperty(window,'localStorage',{get(){throw new Error('blocked')}})")
 page.goto('about:blank');page.set_content(html.read_text());expect(page.locator('#save-state')).to_contain_text('Portable saves only');page.locator('.sidebar nav [data-view="roadmap"]').click();page.locator('#export-save').click();assert json.loads(page.locator('#save-text').input_value())['version']==1;ctx.close();browser.close()
 report['storage_denial']='PASS';report['file_origin']=direct;report['result']='PASS'
(root/'MBF_01D_Browser_Evidence.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
