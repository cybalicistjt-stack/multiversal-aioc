from pathlib import Path
import json,hashlib,os,subprocess
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent; root=p.parent; game=root/'Multiversal_MBF_04B_Tester.html'; native=os.getenv('MBF_NATIVE','0')=='1'; results=[]
shim="""raw=>Object.defineProperty(window,'localStorage',{configurable:true,value:(()=>{const m=new Map(Object.entries(raw||{}));return {getItem:k=>m.get(k)??null,setItem:(k,v)=>m.set(k,String(v)),removeItem:k=>m.delete(k)}})()})"""
def open_game(page,storage=None):
 if native:page.goto(game.as_uri())
 else:page.evaluate(shim,storage or {});page.set_content(game.read_text())
 page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16")
def nav(page,v):page.locator(f'nav [data-view={v}]:visible').click()
def fit(page,w,mode,scale,v):
 assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(w,mode,scale,v,page.evaluate('document.documentElement.scrollWidth'))
 assert page.locator('button:visible,select:visible').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().height>=43.9)'),(w,mode,scale,v)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,900),(1024,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True);page=c.new_page();errors=[];net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None);open_game(page)
  assert page.locator('#overviewCards .operation').count()==50;assert page.locator('#overviewCards .gfx-art[data-vector=true]').count()==34;assert page.locator('#overviewCards .gfx10-emblem').count()==18
  if width>800:
   assert page.locator('.sidebar').bounding_box()['width']==72
   page.locator('#nav-toggle').click();assert page.locator('.sidebar').bounding_box()['width']==240;page.keyboard.press('Escape');assert page.locator('.sidebar').bounding_box()['width']==72
  else:assert not page.locator('.sidebar').is_visible() and page.locator('.tabs-mobile').is_visible()
  nav(page,'enterprises')
  for domain,n in [('Commerce',4),('Mining',4),('Transportation',3),('Agriculture',3),('Manufacturing',3),('Technology',3),('Mercenary',3),('Exploration',3),('Magic',3),('Science',3),('Criminal',3),('Paranormal',3),('Political',3),('Settlement',3),('Entertainment',3),('Creature Husbandry',3)]:
   page.locator(f'button[data-filter="{domain}"]').click();assert page.locator('#operationCards .operation:visible').count()==n
   if domain not in ['Political','Settlement','Entertainment','Creature Husbandry']:assert page.locator('.gfx09-header h2').inner_text()==domain and page.locator('.gfx09-header').is_visible()
   if domain in ['Mercenary','Exploration','Magic','Science','Criminal','Paranormal']:
    assert page.locator('.gfx09-header').get_attribute('data-g10')=='true'
    assert page.locator('#operationCards .operation:visible .gfx10-emblem').count()==3
    assert page.locator('#operationCards .operation:visible .gfx10-emblem').evaluate_all('(els)=>els.every(e=>e.getBBox().width>0)')
   if width in [1440,390] and domain in ['Entertainment','Creature Husbandry']:page.screenshot(path=str(p/f'MBF_04B_{domain}_{width}.png'))
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
    for v in ['empire','enterprises','roadmap']:nav(page,v);fit(page,width,mode,scale,v)
    page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();nav(page,'roadmap');page.locator('#gfx-fallback').click();nav(page,'empire');assert page.locator('#overviewCards .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert page.locator('#overviewCards .gfx-art[data-g10=true] .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert not page.locator('#overviewCards .gfx10-emblem').first.is_visible();assert not errors and not net,(errors,net);results.append({'width':width,'all_modes_200_percent':'PASS','sixteen_filters_and_twelve_headers':'PASS','operation_emblems':'PASS','navigation':'PASS','fallback':'PASS','errors':errors,'network':len(net)});print(results[-1],flush=True);c.close()
 c=b.new_context(viewport={'width':1440,'height':900},offline=True);page=c.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.clock.install(time=1800000000000);open_game(page)
 card=lambda id:page.locator('#operationCards [data-operation='+id+']')
 nav(page,'enterprises');page.locator('button[data-filter=Commerce]').click();assert card('outpost').locator('[data-action=buy]').is_disabled();assert '25 Market stall units' in card('outpost').locator('[data-part=afford]').inner_text();assert '1,200' in card('commerce').locator('[data-action=manager]').inner_text()
 # Create a genuine old version 6 save using the original engine, with a paid legacy manager and an active job.
 oldfile=root/'Multiversal_MBF_04A_Tester.html';src=oldfile.read_text();import re
 oldscripts=re.findall(r'<script[^>]*>(.*?)</script>',src,re.S)[:2]
 raw=page.evaluate("(scripts)=>{let fn=new Function(scripts.join('\\n')+';let s=MBF.create();s.credits+=1000000;s.earned+=1000000;MBF.hire(s,\"commerce\",0);return MBFSaves.encode(s,Date.now())');return fn()}",oldscripts)
 nav(page,'roadmap');page.locator('#save-text').fill(raw);page.once('dialog',lambda d:d.accept());page.locator('#import-save').click();assert 'Save imported' in page.locator('#save-message').inner_text()
 nav(page,'enterprises');page.locator('button[data-filter=Commerce]').click()
 for _ in range(24):card('commerce').locator('[data-action=buy]').click()
 assert card('outpost').locator('[data-action=buy]').is_disabled();assert 'min completed production' in card('outpost').locator('[data-part=afford]').inner_text()
 page.screenshot(path=str(p/'MBF_04B_Expansion_1440.png'));page.clock.fast_forward(610000);assert not card('outpost').locator('[data-action=buy]').is_disabled()
 page.locator('button[data-filter=Criminal]').click()
 assert card('shadow_market').locator('.hazard-box').get_attribute('data-g10-kind')=='heat';assert card('shadow_market').locator('.gfx10-hazard-icon use').get_attribute('href')=='#g10-heat'
 for _ in range(15):card('shadow_market').locator('[data-action=buy]').click()
 card('shadow_market').locator('select').select_option('high_stakes');card('shadow_market').locator('[data-action=start]').click();assert 'Assignment active' in card('shadow_market').locator('[data-part=status]').inner_text()
 page.clock.fast_forward(30000);assert 'Cooldown' in card('shadow_market').locator('[data-part=hazard-phase]').inner_text();assert card('shadow_market').locator('[data-action=start]').is_disabled();assert float(card('shadow_market').locator('[data-part=hazard-meter]').get_attribute('value'))>0
 page.locator('button[data-filter=Paranormal]').click()
 assert card('anomaly_station').locator('.hazard-box').get_attribute('data-g10-kind')=='reserve';assert card('anomaly_station').locator('.gfx10-hazard-icon use').get_attribute('href')=='#g10-reserve'
 for _ in range(15):card('anomaly_station').locator('[data-action=buy]').click()
 card('anomaly_station').locator('select').select_option('deep_scan');card('anomaly_station').locator('[data-action=manager]').click();assert 'Investigating' in card('anomaly_station').locator('[data-part=status]').inner_text();page.clock.fast_forward(30000);assert 'Stabilizing' in card('anomaly_station').locator('[data-part=hazard-phase]').inner_text()
 page.locator('button[data-filter=Political]').click()
 for _ in range(15):card('civic_office').locator('[data-action=buy]').click()
 assert card('civic_office').locator('option[value=coalition]').is_disabled();assert 'Influence · 0 / 180' in card('civic_office').locator('[data-part=society-name]').inner_text()
 card('civic_office').locator('[data-action=manager]').click();page.clock.fast_forward(650000);assert not card('civic_office').locator('option[value=coalition]').is_disabled();card('civic_office').locator('select').select_option('coalition')
 page.locator('button[data-filter=Settlement]').click()
 for _ in range(15):card('homestead').locator('[data-action=buy]').click()
 assert card('homestead').locator('option[value=expansion]').is_disabled();assert 'Residents · 0 / 150' in card('homestead').locator('[data-part=society-name]').inner_text()
 card('homestead').locator('[data-action=manager]').click();page.clock.fast_forward(1280000);assert not card('homestead').locator('option[value=expansion]').is_disabled();card('homestead').locator('select').select_option('expansion');page.screenshot(path=str(p/'MBF_04B_Settlement_Growth_1440.png'))
 page.locator('button[data-filter=Entertainment]').click()
 for _ in range(15):card('street_show').locator('[data-action=buy]').click()
 assert card('street_show').locator('option[value=festival]').is_disabled();assert 'Audience · 0 / 300' in card('street_show').locator('[data-part=society-name]').inner_text()
 card('street_show').locator('[data-action=manager]').click();page.clock.fast_forward(1555000);assert not card('street_show').locator('option[value=festival]').is_disabled();card('street_show').locator('select').select_option('festival');page.screenshot(path=str(p/'MBF_04B_Audience_Growth_1440.png'))
 page.locator('button[data-filter="Creature Husbandry"]').click()
 for _ in range(15):card('creature_care').locator('[data-action=buy]').click()
 assert card('creature_care').locator('option[value=training]').is_disabled();assert 'Care expertise · 0 / 90' in card('creature_care').locator('[data-part=society-name]').inner_text()
 card('creature_care').locator('[data-action=manager]').click();page.clock.fast_forward(1250000);assert not card('creature_care').locator('option[value=training]').is_disabled();card('creature_care').locator('select').select_option('training');page.screenshot(path=str(p/'MBF_04B_Care_Growth_1440.png'))
 nav(page,'roadmap');page.locator('#save-now').click();page.locator('#export-save').click();v=json.loads(page.locator('#save-text').input_value());assert v['version']==11 and v['state']['managers']['commerce']['hired'] and v['state']['profiles']['shadow_market']=='high_stakes' and v['state']['profiles']['anomaly_station']=='deep_scan' and v['state']['managers']['anomaly_station']['enabled'];assert v['state']['jobs']['anomaly_station'] is not None;assert v['state']['profiles']['homestead']=='expansion' and v['state']['profiles']['civic_office']=='coalition';assert v['state']['profiles']['street_show']=='festival' and v['state']['profiles']['creature_care']=='training';assert v['state']['earned']>1000000;assert not errors,errors
 saved=page.evaluate("()=>({[MBFSaves.key]:localStorage.getItem(MBFSaves.key)})")
 if native:page.reload()
 else:page.close();page=c.new_page();page.clock.install(time=1800000060000);open_game(page,storage=saved)
 nav(page,'enterprises');page.locator('button[data-filter=Paranormal]').click();assert card('anomaly_station').locator('select').input_value()=='deep_scan';assert card('anomaly_station').locator('[data-part=manager-state]').inner_text()=='Auto active';page.locator('button[data-filter=Settlement]').click();assert card('homestead').locator('select').input_value()=='expansion';assert 'Auto active' in card('homestead').locator('[data-part=manager-state]').inner_text();page.locator('button[data-filter="Creature Husbandry"]').click();assert card('creature_care').locator('select').input_value()=='training';assert 'Auto active' in card('creature_care').locator('[data-part=manager-state]').inner_text();page.locator('button[data-filter=Entertainment]').click();assert card('street_show').locator('select').input_value()=='festival';results.append({'audience_care_unlock_and_reload':'PASS','v10_import':'PASS','gates':'PASS','heat_containment':'PASS','automation_and_reload':'PASS','native':native});print(results[-1],flush=True);b.close()
(p/('native_receipt.json' if native else 'local_receipt.json')).write_text(json.dumps({'sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'native_file':native,'storage_shim':not native,'results':results},indent=2))
