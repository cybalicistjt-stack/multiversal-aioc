from pathlib import Path
from playwright.sync_api import sync_playwright
import json, hashlib, os
p=Path(__file__).resolve().parent; game=p/'Multiversal_MBF_GFX09_Tester.html' if (p/'Multiversal_MBF_GFX09_Tester.html').exists() else p.parent/'Multiversal_MBF_GFX09_Tester.html'
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(game.as_uri());page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16",timeout=10000)
  assert page.locator('#overviewCards .operation').count()==20
  page.locator('nav [data-view=enterprises]:visible').click();page.locator('button[data-filter=Manufacturing]').click();assert page.locator('#operationCards .operation:visible').count()==3;page.locator('button[data-filter=Technology]').click();assert page.locator('#operationCards .operation:visible').count()==3
  if width in [1440,390]:page.screenshot(path=str(p/f'GFX09_Milestones_{width}.png'),full_page=True)
  page.locator('button[data-filter=All]').click()
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'" )
    for v in ['empire','enterprises','roadmap']:
     page.locator(f'nav [data-view={v}]:visible').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,mode,scale,v,page.evaluate('document.documentElement.scrollWidth'))
     small=page.locator('button:visible,select:visible').evaluate_all('(els)=>els.filter(e=>e.getBoundingClientRect().height<43.9).length');assert small==0,(width,mode,scale,v,small)
   page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();page.locator('nav [data-view=roadmap]:visible').click();page.locator('#gfx-fallback').click();page.locator('nav [data-view=empire]:visible').click();assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible'
  assert not errors and not net,(errors,net);results.append({'width':width,'all_modes_all_views_200_percent':'PASS','decoded_existing':16,'filter':'PASS','fallback':'PASS','external_requests':len(net),'page_errors':errors});c.close();print(results[-1],flush=True)
 # native user actions and migrated v1 backup
 c=b.new_context(viewport={'width':1440,'height':1000},offline=True);page=c.new_page();errs=[];page.on('pageerror',lambda e:errs.append(str(e)));page.clock.install(time=1800000000000);page.goto(game.as_uri())
 card=lambda id:page.locator('#overviewCards [data-operation='+id+']')
 page.locator('#overviewCards [data-operation=courier] [data-action=buy]').click();assert card('courier').locator('[data-part=level]').inner_text()=='1 unit'
 card('courier').locator('[data-action=start]').click();page.clock.run_for(3100);assert page.locator('#topBalance').inner_text()=='12 CR',page.locator('#topBalance').inner_text()
 # import valid old-format save seeded from exact old engine
 page.locator('nav [data-view=roadmap]:visible').click();raw=json.loads(page.evaluate('()=>{let s=MBF.create();s.credits=10000;s.earned=9975;return MBFSaves.encode(s,Date.now())}'));raw['version']=1;del raw['state']['profiles'];
 for k in ['levels','jobs','managers']:
  raw['state'][k]={i:raw['state'][k][i] for i in ['commerce','mining','outpost','quarry']}
 page.locator('#save-text').fill(json.dumps(raw));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 raw2=json.loads(page.evaluate("()=>{let s=MBF.create();s.credits=10000;s.earned=9975;for(let i=0;i<3;i++)MBF.buy(s,'courier',0);MBF.selectProfile(s,'courier','fast',0);return MBFSaves.encode(s,Date.now())}"));raw2['version']=2;oldids=['commerce','mining','outpost','quarry','brokerage','exchange','courier','freight','terminal']
 for k in ['levels','jobs','managers','profiles']:raw2['state'][k]={i:raw2['state'][k][i] for i in oldids}
 page.locator('#save-text').fill(json.dumps(raw2));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 raw3=json.loads(page.evaluate("()=>{let s=MBF.create();s.credits=10000;s.earned=9975;for(let i=0;i<6;i++)MBF.buy(s,'garden',0);MBF.selectProfile(s,'garden','bountiful',0);MBF.hire(s,'garden',0);return MBFSaves.encode(s,Date.now())}"));raw3['version']=3;oldids3=oldids+['crystal','shaft','garden','farm','orchard']
 for k in ['levels','jobs','managers','profiles']:raw3['state'][k]={i:raw3['state'][k][i] for i in oldids3}
 for job in raw3['state']['jobs'].values():
  if job:job.pop('units');job.pop('multiplier')
 page.locator('#save-text').fill(json.dumps(raw3));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 page.locator('nav [data-view=empire]:visible').click();assert card('garden').locator('select').input_value()=='bountiful';assert card('garden').locator('[data-part=level]').inner_text()=='6 units';assert card('garden').locator('[data-part=manager-state]').inner_text()=='Auto active'
 page.locator('nav [data-view=roadmap]:visible').click();page.locator('#save-text').fill(json.dumps(raw));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 page.locator('nav [data-view=empire]:visible').click();assert card('courier').locator('[data-part=level]').inner_text()=='Not owned'
 for i in range(3):card('courier').locator('[data-action=buy]').click()
 card('courier').locator('select').select_option('fast');card('courier').locator('[data-action=manager]').click();page.clock.run_for(4000);assert card('courier').locator('[data-part=manager-state]').inner_text()=='Auto active';card('courier').locator('[data-action=manager]').click()
 for i in range(6):card('garden').locator('[data-action=buy]').click()
 for i in range(5):card('mining').locator('[data-action=buy]').click()
 card('garden').locator('select').select_option('bountiful');card('mining').locator('select').select_option('deep');card('garden').locator('[data-action=manager]').click();card('mining').locator('[data-action=manager]').click();page.clock.run_for(5000)
 assert card('garden').locator('[data-part=manager-state]').inner_text()=='Auto active';assert card('mining').locator('[data-part=manager-state]').inner_text()=='Auto active'
 for i in range(6):
  card('workshop').locator('[data-action=buy]').click();card('repair').locator('[data-action=buy]').click()
 card('workshop').locator('select').select_option('efficient');card('repair').locator('select').select_option('performance');card('workshop').locator('[data-action=manager]').click();card('repair').locator('[data-action=manager]').click();page.clock.run_for(5000)
 assert card('workshop').locator('[data-part=manager-state]').inner_text()=='Auto active';assert card('repair').locator('[data-part=manager-state]').inner_text()=='Auto active'
 for i in range(9):card('commerce').locator('[data-action=buy]').click()
 assert card('commerce').locator('[data-part=milestone]').inner_text()=='Payout ×2 · Next milestone: 25 units'
 assert card('commerce').locator('[data-part=payout]').inner_text()=='160 CR'
 card('commerce').locator('[data-action=start]').click();page.clock.run_for(2100)
 page.locator('nav [data-view=roadmap]:visible').click();page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==5 and v['state']['profiles']['courier']=='fast';assert v['state']['levels']['courier']==3;assert v['state']['managers']['courier']['hired'];assert v['state']['profiles']['garden']=='bountiful';assert v['state']['profiles']['mining']=='deep';assert v['state']['profiles']['workshop']=='efficient';assert v['state']['profiles']['repair']=='performance';assert v['state']['levels']['commerce']==10;page.reload();assert card('workshop').locator('select').input_value()=='efficient';assert card('repair').locator('select').input_value()=='performance';assert card('garden').locator('select').input_value()=='bountiful';assert card('mining').locator('select').input_value()=='deep';assert card('courier').locator('select').input_value()=='fast';assert card('courier').locator('[data-part=level]').inner_text()=='3 units';assert card('commerce').locator('[data-part=milestone]').inner_text().startswith('Payout ×2');assert not errs,errs;results.append({'native_file':True,'storage_shim':False,'old_save_import':'PASS','v2_save_import':'PASS','courier_buy_run':'PASS','profile_selection_automation_reload':'PASS','mining_harvest_choices_automation_reload':'PASS','manufacturing_technology_choices_automation_reload':'PASS','v3_save_import':'PASS','milestone_purchase_and_restore':'PASS'});print(results[-1],flush=True);b.close()
(p/'gameplay_native_receipt.json').write_text(json.dumps({'artifact_sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'results':results},indent=2));print('ALL PASS',flush=True)
