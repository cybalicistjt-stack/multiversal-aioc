from pathlib import Path
import json,hashlib,re
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent;game=p/'Multiversal_MBF_03B_Tester.html';baseline=p/'Multiversal_MBF_03A_Tester.html';results=[]
def nav(page,v):page.locator(f'nav [data-view={v}]:visible').click()
def open_game(page):
 page.goto(game.as_uri());page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16")
def fit(page,w,mode,scale,v):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,mode,scale,v)
 assert page.locator('button:visible,select:visible').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().height>=43.9)'),(w,mode,scale,v)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,900),(1024,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);open_game(page)
  assert page.locator('#overviewCards .operation').count()==32;assert page.locator('#overviewCards .gfx-art[data-vector=true]').count()==16
  if width>800:
   assert page.locator('.sidebar').bounding_box()['width']==72
   page.locator('#nav-toggle').click();assert page.locator('.sidebar').bounding_box()['width']==240;page.keyboard.press('Escape');assert page.locator('.sidebar').bounding_box()['width']==72
  else:assert not page.locator('.sidebar').is_visible() and page.locator('.tabs-mobile').is_visible()
  nav(page,'enterprises')
  for domain,n in [('Commerce',4),('Mining',4),('Transportation',3),('Agriculture',3),('Manufacturing',3),('Technology',3),('Mercenary',3),('Exploration',3),('Magic',3),('Science',3)]:
   page.locator(f'button[data-filter={domain}]').click();assert page.locator('#operationCards .operation:visible').count()==n
   if width in [1440,390] and domain in ['Magic','Science']:page.screenshot(path=str(p/f'MBF_03B_{domain}_{width}.png'))
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
    for v in ['empire','enterprises','roadmap']:nav(page,v);fit(page,width,mode,scale,v)
    page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();nav(page,'roadmap');page.locator('#gfx-fallback').click();nav(page,'empire');assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert not errors and not net,(errors,net);results.append({'width':width,'all_modes_200_percent':'PASS','ten_filters':'PASS','navigation':'PASS','fallback':'PASS','errors':errors,'network':len(net)});print(results[-1],flush=True);c.close()
 c=b.new_context(viewport={'width':1440,'height':900},offline=True);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.clock.install(time=1800000000000);open_game(page)
 card=lambda id:page.locator('#operationCards [data-operation='+id+']')
 nav(page,'enterprises');page.locator('button[data-filter=Commerce]').click();assert card('outpost').locator('[data-action=buy]').is_disabled();assert '25 Market stall units' in card('outpost').locator('[data-part=afford]').inner_text();assert '1,200' in card('commerce').locator('[data-action=manager]').inner_text()
 oldscripts=re.findall(r'<script[^>]*>(.*?)</script>',baseline.read_text(),re.S)[:2]
 raw=page.evaluate("(scripts)=>{let fn=new Function(scripts.join('\\n')+';let s=MBF.create();s.credits+=1000000;s.earned+=1000000;MBF.hire(s,\"commerce\",0);return MBFSaves.encode(s,Date.now())');return fn()}",oldscripts)
 nav(page,'roadmap');page.locator('#save-text').fill(raw);page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 nav(page,'enterprises');page.locator('button[data-filter=Magic]').click()
 for _ in range(15):card('enchanter').locator('[data-action=buy]').click()
 card('enchanter').locator('select').select_option('greater');card('enchanter').locator('[data-action=start]').click();assert 'Enchanting' in card('enchanter').locator('[data-part=status]').inner_text();assert '45s' in card('enchanter').locator('[data-part=duration]').inner_text()
 page.locator('button[data-filter=Science]').click()
 for _ in range(15):card('laboratory').locator('[data-action=buy]').click()
 card('laboratory').locator('select').select_option('theory');card('laboratory').locator('[data-action=manager]').click();assert 'Research active' in card('laboratory').locator('[data-part=status]').inner_text();page.clock.fast_forward(50000)
 nav(page,'roadmap');page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==7 and v['state']['legacyManagers']['commerce'] and v['state']['profiles']['enchanter']=='greater' and v['state']['profiles']['laboratory']=='theory' and v['state']['managers']['laboratory']['enabled'];assert v['state']['jobs']['enchanter'] is None;assert v['state']['earned']>1000000;assert not errors,errors
 page.reload();nav(page,'enterprises');page.locator('button[data-filter=Science]').click();assert card('laboratory').locator('select').input_value()=='theory';assert card('laboratory').locator('[data-part=manager-state]').inner_text()=='Auto active';results.append({'v6_import':'PASS','gates':'PASS','magic_science':'PASS','automation_and_reload':'PASS','native':True});print(results[-1],flush=True);b.close()
(p/'native_receipt.json').write_text(json.dumps({'sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'native_file':True,'storage_shim':False,'results':results},indent=2))
