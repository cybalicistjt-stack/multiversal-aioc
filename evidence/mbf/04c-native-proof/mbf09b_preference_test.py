from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,os
p=Path(sys.argv[1]).resolve();native=os.getenv('MBF_NATIVE')=='1'
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=b.new_context(viewport={'width':390,'height':900},offline=True);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)));data={}
 def load():
  global data,page
  if native:page.goto(p.as_uri());return
  page.close();page=ctx.new_page();page.on('pageerror',lambda e:errors.append(str(e)))
  page.evaluate('data=>{window.testStorage=new Map(Object.entries(data));Object.defineProperty(window,"localStorage",{configurable:true,value:{getItem:k=>testStorage.get(k)??null,setItem:(k,v)=>testStorage.set(k,String(v)),removeItem:k=>testStorage.delete(k)}})}',data);page.set_content(p.read_text())
 load()
 for mode,name in (('gfx-contrast','contrast'),('quiet','quiet'),('gfx-rich','rich')):
  page.locator('#'+mode).click();assert page.locator('#'+mode).get_attribute('aria-pressed')=='true',mode
  if native:page.reload()
  else:data=page.evaluate('Object.fromEntries(testStorage)');load()
  assert page.locator('#'+mode).get_attribute('aria-pressed')=='true',f'{mode} failed reload'
  assert page.locator('body').get_attribute('data-gfx')==name
  assert page.locator('body').evaluate("e=>e.classList.contains('quiet')")==(name=='quiet')
 if native:page.evaluate("localStorage.setItem('multiversal.mbf.graphics.mode','bogus')");page.reload()
 else:data=page.evaluate('Object.fromEntries(testStorage)');data['multiversal.mbf.graphics.mode']='bogus';load()
 assert page.locator('#gfx-rich').get_attribute('aria-pressed')=='true';assert not errors,errors
 print('PASS all three presentation modes survive reload; invalid preference safely falls back; native='+str(native));b.close()
