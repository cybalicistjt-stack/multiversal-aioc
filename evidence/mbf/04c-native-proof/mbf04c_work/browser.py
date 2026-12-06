from pathlib import Path
import json,hashlib,os,re
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent;root=p.parent;game=root/'Multiversal_MBF_04C_Tester.html';native=os.getenv('MBF_NATIVE','0')=='1';results=[]
shim="""raw=>Object.defineProperty(window,'localStorage',{configurable:true,value:(()=>{const m=new Map(Object.entries(raw||{}));return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()})"""
def op(page,storage=None):
 if native:page.goto(game.as_uri())
 else:page.evaluate(shim,storage or {});page.set_content(game.read_text())
 page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16")
def nav(page,v):page.locator(f'nav [data-view={v}]:visible').click()
def count(page):return page.locator('#operationCards .operation:visible').count()
def fit(page):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1')
 assert page.locator('button:visible,select:visible').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().height>=43.9)')
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,900),(1024,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);op(page)
  assert page.locator('#overviewCards .operation').count()==128;assert page.locator('#overviewCards .operation:visible').count()==2
  if width>800:
   assert page.locator('.sidebar').bounding_box()['width']==72;page.locator('#nav-toggle').click();assert page.locator('.sidebar').bounding_box()['width']==240;page.keyboard.press('Escape');assert page.locator('.sidebar').bounding_box()['width']==72
  else:assert not page.locator('.sidebar').is_visible() and page.locator('.tabs-mobile').is_visible()
  nav(page,'enterprises');assert count(page)==18,(width,count(page))
  filters=page.locator('button[data-filter]').evaluate_all('(els)=>els.map(e=>e.dataset.filter)');assert len(filters)==17
  for domain in filters[1:]:
   page.locator(f'button[data-filter="{domain}"]').click();assert count(page)==(2 if domain in ['Commerce','Mining'] else 1),(domain,count(page));page.locator('#roster-toggle').click();assert count(page)==8,(domain,count(page));assert '8 / 8' in page.locator('#roster-summary').inner_text()
   if width in [1440,390] and domain in ['Commerce','Creature Husbandry']:page.screenshot(path=str(p/f'MBF_04C_{domain.replace(" ","_")}_{width}.png'))
   page.locator('#roster-toggle').click()
  page.locator('button[data-filter="All"]').click();page.locator('#roster-toggle').click();assert count(page)==128;page.locator('#roster-toggle').click();assert count(page)==18
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   page.evaluate("document.documentElement.style.fontSize='200%'")
   for v in ['empire','enterprises','roadmap']:nav(page,v);fit(page)
   page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();nav(page,'roadmap');page.locator('#gfx-fallback').click();nav(page,'empire');assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert not errors and not net,(errors,net)
  results.append({'width':width,'filters':'16/16','disclosure':'2/18/128','200_percent_modes':'PASS','navigation':'PASS','errors':errors,'network':len(net)});print(results[-1],flush=True);c.close()
 c=b.new_context(viewport={'width':1440,'height':900},offline=True);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.clock.install(time=1800000000000);op(page)
 oldscripts=re.findall(r'<script[^>]*>(.*?)</script>',(root/'Multiversal_MBF_04B_Tester.html').read_text(),re.S)[:2]
 raw=page.evaluate("scripts=>new Function(scripts.join('\\n')+';let s=MBF.create();s.credits+=1000000;s.earned+=1000000;MBF.hire(s,\"commerce\",0);return MBFSaves.encode(s,Date.now())')()",oldscripts)
 nav(page,'roadmap');page.locator('#save-text').fill(raw);page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 nav(page,'enterprises');page.locator('button[data-filter=Commerce]').click();card=lambda id:page.locator('#operationCards [data-operation='+id+']')
 for _ in range(24):card('commerce').locator('[data-action=buy]').click()
 assert card('outpost').locator('[data-action=buy]').is_disabled();page.clock.fast_forward(610000);assert not card('outpost').locator('[data-action=buy]').is_disabled();card('outpost').locator('[data-action=buy]').click();assert count(page)==3;assert card('brokerage').is_visible()
 page.locator('#roster-toggle').click();assert count(page)==8;assert card('exp_commerce_8').locator('[data-action=buy]').is_disabled();assert '1440 min completed production' in card('exp_commerce_8').locator('[data-part=afford]').inner_text();page.screenshot(path=str(p/'MBF_04C_Expansion_1440.png'))
 nav(page,'roadmap');page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==12 and len(v['state']['levels'])==128 and v['state']['levels']['outpost']==1 and v['state']['managers']['commerce']['hired'];saved=page.evaluate("()=>({[MBFSaves.key]:localStorage.getItem(MBFSaves.key)})")
 if native:page.reload()
 else:page.close();page=c.new_page();page.clock.install(time=1800000060000);op(page,storage=saved)
 nav(page,'enterprises');page.locator('button[data-filter=Commerce]').click();assert count(page)==3;assert card('outpost').locator('[data-part=level]').inner_text()=='1 unit';assert not errors,errors;results.append({'v11_migration':'PASS','expansion_disclosure':'PASS','late_gate':'PASS','save_reload':'PASS','native':native});print(results[-1],flush=True);b.close()
(p/('native_receipt.json' if native else 'local_receipt.json')).write_text(json.dumps({'sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'native_file':native,'storage_shim':not native,'results':results},indent=2))
