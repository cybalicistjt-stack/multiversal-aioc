from pathlib import Path
from playwright.sync_api import sync_playwright
import json, hashlib
p=Path(__file__).resolve().parent
game=p/'Multiversal_MBF_02A_Tester.html'
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[]
  page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(game.as_uri());page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16",timeout=10000)
  assert page.locator('#overviewCards .operation').count()==9
  page.locator('nav [data-view=enterprises]:visible').click();page.locator('button[data-filter=Transportation]').click();assert page.locator('#operationCards .operation:visible').count()==3
  if width in [1440,390]:page.screenshot(path=str(p/f'MBF_02A_Transportation_{width}.png'),full_page=True)
  page.locator('button[data-filter=All]').click()
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
    for v in ['empire','enterprises','roadmap']:
     page.locator(f'nav [data-view={v}]:visible').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,mode,scale,v)
     assert page.locator('button:visible,select:visible').evaluate_all('(els)=>els.filter(e=>e.getBoundingClientRect().height<43.9).length')==0
   page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();page.locator('nav [data-view=roadmap]:visible').click();page.locator('#gfx-fallback').click();page.locator('nav [data-view=empire]:visible').click()
  assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible'
  assert not errors and not net,(errors,net)
  results.append({'width':width,'all_modes_all_views_200_percent':'PASS','decoded_existing':16,'filter':'PASS','fallback':'PASS','external_requests':len(net),'page_errors':errors});c.close();print(results[-1],flush=True)
 c=b.new_context(viewport={'width':1440,'height':1000},offline=True);page=c.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.clock.install(time=1800000000000);page.goto(game.as_uri())
 card=lambda id:page.locator('#overviewCards [data-operation='+id+']')
 card('courier').locator('[data-action=buy]').click();assert card('courier').locator('[data-part=level]').inner_text()=='1 unit'
 card('courier').locator('[data-action=start]').click();page.clock.run_for(3100);assert page.locator('#topBalance').inner_text()=='12 CR'
 page.locator('nav [data-view=roadmap]:visible').click();raw=json.loads(page.evaluate('()=>{let s=MBF.create();s.credits=10000;s.earned=9975;return MBFSaves.encode(s,Date.now())}'));raw['version']=1;del raw['state']['profiles']
 for k in ['levels','jobs','managers']:
  raw['state'][k]={i:raw['state'][k][i] for i in ['commerce','mining','outpost','quarry']}
 page.locator('#save-text').fill(json.dumps(raw));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 page.locator('nav [data-view=empire]:visible').click();assert card('courier').locator('[data-part=level]').inner_text()=='Not owned'
 for i in range(3):card('courier').locator('[data-action=buy]').click()
 card('courier').locator('select').select_option('fast');card('courier').locator('[data-action=manager]').click();page.clock.run_for(4000);assert card('courier').locator('[data-part=manager-state]').inner_text()=='Auto active';card('courier').locator('[data-action=manager]').click()
 page.locator('nav [data-view=roadmap]:visible').click();page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==2 and v['state']['profiles']['courier']=='fast';assert v['state']['levels']['courier']==3;assert v['state']['managers']['courier']['hired']
 page.reload();assert card('courier').locator('select').input_value()=='fast';assert card('courier').locator('[data-part=level]').inner_text()=='3 units';assert not errs,errs
 results.append({'native_file':True,'old_save_import':'PASS','courier_buy_run':'PASS','profile_selection_automation_reload':'PASS'});b.close()
(p/'browser_receipt.json').write_text(json.dumps({'artifact_sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'results':results},indent=2));print('ALL PASS',flush=True)
