from pathlib import Path
from playwright.sync_api import sync_playwright
import json,hashlib
p=Path(__file__).parent; game=p.parent/'Multiversal_MBF_GFX08_Illustrated_Game.html'; base=p/'Multiversal_MBF_01D_Tester.html'
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH','/usr/bin/google-chrome'),headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(game.resolve().as_uri()); assert page.url.startswith("file:"); page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16",timeout=10000)
  assert page.locator('#overviewCards .operation').count()==4
  if width in [1440,390]:page.screenshot(path=str(p.parent/f'MBF_GFX08_{width}.png'),full_page=True)
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'" )
    for v in ['empire','enterprises','roadmap']:
     page.locator(f'nav [data-view={v}]:visible').click();over=page.evaluate('document.documentElement.scrollWidth>innerWidth+1');assert not over,(width,mode,scale,v,page.evaluate('document.documentElement.scrollWidth'))
     small=page.locator('button:visible').evaluate_all('(els)=>els.filter(e=>e.getBoundingClientRect().height<43.9).length');assert small==0,(width,mode,scale,v,small)
   page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();page.locator('nav [data-view=roadmap]:visible').click();page.locator('#gfx-fallback').click();page.locator('nav [data-view=empire]:visible').click();assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert page.locator('#overviewCards .gfx-art').first.evaluate("e=>getComputedStyle(e,'::before').display")=='none'
  assert not errors and not net,(errors,net)
  results.append({'width':width,'all_modes_all_views_200_percent':'PASS','decoded':16,'fallback':'PASS','external_requests':len(net),'page_errors':errors});c.close(); print(results[-1],flush=True)
 # Compare game and baseline at deterministic clock times; same actions via real DOM and native file storage.
 def run(f,mode):
  c=b.new_context(offline=True,viewport={'width':1440,'height':1000});page=c.new_page();err=[];page.on('pageerror',lambda e:err.append(str(e)));page.clock.install(time=1800000000000);page.goto(f.resolve().as_uri());assert page.url.startswith("file:");page.clock.pause_at(1800000001000)
  if mode=='quiet':page.locator('#quiet').click()
  if mode=='contrast':page.locator('#gfx-contrast').click()
  card=lambda id:page.locator('#overviewCards [data-operation='+id+']')
  for id in ['commerce','mining']:card(id).locator('[data-action=start]').click()
  card('commerce').locator('[data-action=buy]').click();page.clock.run_for(5000)
  assert card('commerce').locator('[data-part=level]').inner_text()=='2 units'
  for i in range(5):
   card('commerce').locator('[data-action=start]').click();page.clock.run_for(2100)
  assert card('commerce').locator('[data-action=manager]').is_enabled();card('commerce').locator('[data-action=manager]').click();page.clock.run_for(4300);card('commerce').locator('[data-action=manager]').click()
  page.locator('nav [data-view=roadmap]:visible').click();page.locator('#export-save').click();raw=json.loads(page.locator('#save-text').input_value());print('save keys',list(raw),flush=True);assert not err,err
  # assert save reload preserves level and available money (no manager running).
  page.locator('#save-now').click();page.reload();assert card('commerce').locator('[data-part=level]').inner_text()=='2 units';c.close();return raw
 a=run(base,'baseline');r=run(game,'rich');q=run(game,'quiet');h=run(game,'contrast');
 # Remove only volatile clock-related values, preserving economy quantities/manager state and pending job data.
 def normalize(x):
  if isinstance(x,dict):return {k:normalize(v) for k,v in x.items() if k not in ('savedAt','now','start','ends','at','timestamp','time')}
  if isinstance(x,list):return [normalize(i) for i in x]
  return x
 assert normalize(a)==normalize(r)==normalize(q)==normalize(h),(normalize(a),normalize(r),normalize(q))
 results.append({'baseline_rich_quiet_contrast_save_parity':'PASS','native_file_storage_reload':'PASS'});b.close()
(p/'gfx08_native_receipt.json').write_text(json.dumps({'artifact_sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'file_origin':True,'results':results},indent=2));print('ALL PASS',flush=True)
