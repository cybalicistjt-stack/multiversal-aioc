from pathlib import Path
import json, hashlib, os
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent; root=p.parent; game=root/'Multiversal_MBF_03A_Tester.html'; base=root/'Multiversal_MBF_GFX09_Tester.html'
native=os.getenv('MBF_NATIVE','0')=='1';results=[]
shim="""raw=>Object.defineProperty(window,'localStorage',{configurable:true,value:(()=>{const m=new Map(Object.entries(raw||{}));return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()})"""
def open_game(page, file=game,storage=None):
 if native:page.goto(file.as_uri())
 else:page.evaluate(shim,storage or {});page.set_content(file.read_text())
 page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16")
def nav(page,v):page.locator(f'nav [data-view={v}]:visible').click()
def assert_fit(page,w,mode,scale,v):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,mode,scale,v,page.evaluate('document.documentElement.scrollWidth'))
 small=page.locator('button:visible,select:visible').evaluate_all('(els)=>els.filter(e=>e.getBoundingClientRect().height<43.9).map(e=>[e.id,e.textContent,e.getBoundingClientRect().height])');assert not small,(w,mode,scale,v,small)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 if not native:
  c=b.new_context(viewport={'width':1440,'height':900},offline=True);pg=c.new_page();open_game(pg,base);pg.screenshot(path=str(p/'MBF_03A_Before_1440.png'));c.close()
 for width,height in [(1440,900),(1024,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);open_game(page)
  assert page.locator('#overviewCards .operation').count()==26
  assert page.locator('#overviewCards .gfx-art[data-vector=true]').count()==16
  assert page.locator('nav [data-view]:visible').count()==3
  if width>800:
   assert page.locator('.sidebar').bounding_box()['width']==72
   assert page.locator('#nav-toggle').get_attribute('aria-expanded')=='false'
   if width==1440:page.screenshot(path=str(p/'MBF_03A_Compact_1440.png'))
   page.locator('#nav-toggle').click();assert page.locator('.sidebar').bounding_box()['width']==240
   assert page.locator('#nav-toggle').get_attribute('aria-expanded')=='true';assert page.locator('.sidebar .nav-label').first.is_visible()
   if width==1440:page.screenshot(path=str(p/'MBF_03A_Expanded_1440.png'))
   page.evaluate("document.documentElement.style.fontSize='200%'")
   for v in ['empire','enterprises','roadmap']:nav(page,v);assert_fit(page,width,'expanded',200,v)
   page.evaluate("document.documentElement.style.fontSize='100%'");page.keyboard.press('Escape');assert page.locator('.sidebar').bounding_box()['width']==72
   assert page.locator('#nav-toggle').get_attribute('aria-expanded')=='false'
  else:
   assert not page.locator('.sidebar').is_visible();assert page.locator('.tabs-mobile').is_visible()
  nav(page,'enterprises')
  for domain,n in [('Commerce',4),('Mining',4),('Transportation',3),('Agriculture',3),('Manufacturing',3),('Technology',3),('Mercenary',3),('Exploration',3)]:
   page.locator(f'button[data-filter={domain}]').click();assert page.locator('#operationCards .operation:visible').count()==n
   if width in [1440,390] and domain in ['Mercenary','Exploration']:page.screenshot(path=str(p/f'MBF_03A_{domain}_{width}.png'))
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
    for v in ['empire','enterprises','roadmap']:nav(page,v);assert_fit(page,width,mode,scale,v)
    page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();nav(page,'roadmap');page.locator('#gfx-fallback').click();nav(page,'empire');assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible'
  assert not errors and not net,(errors,net);results.append({'width':width,'compact_navigation':'PASS','all_modes_200_percent':'PASS','filters':'PASS','fallback':'PASS','errors':errors,'network':len(net)});c.close();print(results[-1],flush=True)
 c=b.new_context(viewport={'width':1440,'height':900},offline=True);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.clock.install(time=1800000000000);open_game(page)
 # Import a prior v5 registry using the unchanged state schema.
 raw=json.loads(page.evaluate('()=>{let s=MBF.create();s.credits=100025;s.earned=100000;MBF.start(s,"commerce",0);return MBFSaves.encode(s,Date.now())}'));raw['version']=5
 for k in ['levels','jobs','managers','profiles']:raw['state'][k]={i:raw['state'][k][i] for i in raw['state'][k] if i not in ['escort','security','response','survey','recon','expedition']}
 nav(page,'roadmap');page.locator('#save-text').fill(json.dumps(raw));page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 nav(page,'enterprises');page.locator('button[data-filter=Mercenary]').click();card=lambda id:page.locator('#operationCards [data-operation='+id+']')
 for _ in range(6):card('escort').locator('[data-action=buy]').click()
 card('escort').locator('select').select_option('extended');assert card('escort').locator('[data-part=duration]').inner_text()=='18s';card('escort').locator('[data-action=start]').click();assert 'Mission active' in card('escort').locator('[data-part=status]').inner_text()
 page.locator('button[data-filter=Exploration]').click();card('survey').locator('[data-action=buy]').click();card('survey').locator('[data-action=manager]').click();assert 'Expedition active' in card('survey').locator('[data-part=status]').inner_text();page.clock.fast_forward(19000)
 nav(page,'roadmap');page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==6 and v['state']['profiles']['escort']=='extended' and v['state']['managers']['survey']['enabled'];assert v['state']['jobs']['escort'] is None;assert v['state']['earned']>100000;assert not errors,errors
 page.locator('#nav-toggle').click();saved=page.evaluate("()=>({[MBFSaves.key]:localStorage.getItem(MBFSaves.key),'multiversal.mbf.nav.expanded':localStorage.getItem('multiversal.mbf.nav.expanded')})")
 if native:page.reload()
 else:page.close();page=c.new_page();page.clock.install(time=1800000020000);open_game(page,storage=saved)
 assert page.locator('.sidebar').bounding_box()['width']==240;nav(page,'enterprises');page.locator('button[data-filter=Mercenary]').click();assert card('escort').locator('select').input_value()=='extended';page.locator('button[data-filter=Exploration]').click();assert card('survey').locator('[data-part=manager-state]').inner_text()=='Auto active';results.append({'old_v5_import':'PASS','mission_dispatch_and_expiry':'PASS','exploration_automation':'PASS','save_reload':'PASS','navigation_preference':'PASS','native':native});print(results[-1],flush=True);b.close()
(p/('native_receipt.json' if native else 'local_receipt.json')).write_text(json.dumps({'sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'native_file':native,'storage_shim':not native,'results':results},indent=2))
