from pathlib import Path
import json, hashlib
from playwright.sync_api import sync_playwright
p=Path(__file__).resolve().parent
game=p/'Multiversal_MBF_GFX09_Tester.html'
expected={'Commerce':4,'Mining':4,'Transportation':3,'Agriculture':3,'Manufacturing':3,'Technology':3}
results=[]
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox'])
 for width,height in [(1440,1000),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':width,'height':height},offline=True); page=c.new_page(); errors=[]; net=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:net.append(r.url) if r.url.startswith(('http:','https:')) else None)
  page.goto(game.as_uri());page.wait_for_function("document.querySelectorAll('.gfx-art[data-loaded=true],.gfx-portrait[data-loaded=true]').length===16")
  assert page.locator('#overviewCards .operation').count()==20
  assert page.locator('#overviewCards .gfx-art[data-vector=true]').count()==16
  assert page.locator('#overviewCards .gfx09-illustration').evaluate_all("els=>els.every(s=>{let b=s.getBBox();return b.width>0&&b.height>0})")
  page.locator('nav [data-view=enterprises]:visible').click()
  for domain,count in expected.items():
   page.locator(f'button[data-filter={domain}]').click();assert page.locator('#operationCards .operation:visible').count()==count
   assert page.locator('.gfx09-header h2').inner_text()==domain
   assert page.locator('.gfx09-header').is_visible()
   assert page.locator('.gfx09-header-art svg').count()==2
   if width in [1440,390] and domain in ['Manufacturing','Agriculture','Technology']:page.screenshot(path=str(p/f'GFX09_{domain}_{width}.png'),full_page=True)
  for mode in ['rich','quiet','contrast']:
   page.locator({'rich':'#gfx-rich','quiet':'#quiet','contrast':'#gfx-contrast'}[mode]).click();assert page.locator('body').get_attribute('data-gfx')==mode
   for scale in [100,200]:
    page.evaluate(f"document.documentElement.style.fontSize='{scale}%'")
    for v in ['empire','enterprises','roadmap']:
     page.locator(f'nav [data-view={v}]:visible').click();assert page.evaluate('document.documentElement.scrollWidth<=innerWidth+1'),(width,mode,scale,v)
     assert page.locator('button:visible,select:visible').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().height>=43.9)'),(width,mode,scale,v)
    page.evaluate("document.documentElement.style.fontSize='100%'")
  page.locator('#gfx-rich').click();page.locator('#gfx-fallback').click();page.locator('nav [data-view=empire]:visible').click();assert page.locator('#overviewCards .gfx-art[data-vector=true] .gfx-fallback').first.evaluate("e=>getComputedStyle(e).visibility")=='visible';assert not page.locator('#overviewCards .gfx09-illustration').first.is_visible()
  assert not net and not errors,(net,errors)
  results.append({'viewport':width,'illustrations':20,'vector_render':'PASS','six_headers':'PASS','200_percent_modes':'PASS','fallback':'PASS','network':len(net),'errors':errors});c.close();print(results[-1],flush=True)
 b.close()
(p/'browser_receipt.json').write_text(json.dumps({'native_file':True,'artifact_sha256':hashlib.sha256(game.read_bytes()).hexdigest(),'results':results},indent=2))
