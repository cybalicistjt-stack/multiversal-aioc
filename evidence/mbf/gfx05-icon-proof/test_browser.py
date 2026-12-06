from pathlib import Path
import shutil,json,hashlib,os
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parent;path=R/'Multiversal_MBF_GFX05_Icon_Lab.html';native=os.getenv('MBF_FILE_ORIGIN')=='1';report={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'file_origin':native,'checks':[]}
with sync_playwright() as p:
 exe=next((x for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(n))),None);assert exe
 b=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);report['browser']=b.version
 for w,h in [(1440,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce');page=c.new_page();req=[];err=[];page.on('request',lambda x:req.append(x.url));page.on('pageerror',lambda x:err.append(str(x)))
  if native:page.goto(path.as_uri(),wait_until='load');assert page.url==path.as_uri()
  else:page.set_content(path.read_text(),wait_until='load')
  expect(page.locator('.tile')).to_have_count(59);expect(page.locator('svg.glyph')).to_have_count(177)
  dec=page.evaluate('''async()=>Promise.all([...document.querySelectorAll('.art')].map(async a=>{const i=new Image();i.src=getComputedStyle(a).backgroundImage.slice(5,-2);await i.decode();return [i.naturalWidth,i.naturalHeight]}))''');assert dec==[[64,64]]*16
  assert page.evaluate('''()=>[...document.querySelectorAll('.glyph use')].every(u=>{const b=u.getBBox();return b.width>0&&b.height>0&&!!document.querySelector(u.getAttribute('href'))})''')
  assert page.evaluate('''()=>[...document.querySelectorAll('.tile')].every(b=>[...b.querySelectorAll('.glyph')].map(g=>g.getBoundingClientRect().width).join(',')==='16,24,32')''')
  for family,n in [('enterprise',16),('navigation',10),('action',20),('status',12),('currency',1),('all',59)]:
   btn=page.locator(f'[data-filter={family}]');btn.focus();page.keyboard.press('Enter');expect(btn).to_have_attribute('aria-pressed','true');expect(page.locator('.tile:visible')).to_have_count(n)
  tile=page.locator('.tile').first;tile.focus();page.keyboard.press('Enter');expect(tile).to_have_attribute('aria-pressed','true');expect(page.locator('#selection')).to_contain_text('Commerce');assert tile.evaluate('(e)=>getComputedStyle(e).outlineWidth')=='3px'
  for mode in ['quiet','contrast','rich']:
   btn=page.locator(f'button[data-mode={mode}]');btn.focus();page.keyboard.press('Enter');expect(btn).to_have_attribute('aria-pressed','true');expect(page.locator('body')).to_have_attribute('data-mode',mode);expect(page.locator('.art:visible')).to_have_count(16 if mode=='rich' else 0)
   assert page.evaluate('document.documentElement.scrollWidth')==w
   assert page.evaluate('''()=>[...document.querySelectorAll('button')].filter(e=>e.getClientRects().length).every(e=>e.getBoundingClientRect().height>=44)''')
   page.evaluate('document.documentElement.style.fontSize="200%"');dims=page.evaluate('''()=>({font:getComputedStyle(document.body).fontSize,scroll:document.documentElement.scrollWidth})''');assert dims=={'font':'32px','scroll':w},(w,mode,dims);page.evaluate('document.documentElement.style.fontSize=""')
  assert req==([path.as_uri()] if native else []),(req,err);assert not err,err
  if w in (1440,390):page.screenshot(path=str(R/f'GFX05_{w}.png'),full_page=True)
  report['checks'].append({'viewport':[w,h],'svg_render_16_24_32':'PASS','16_art_decodes':'PASS','filter_keyboard_selection':'PASS','modes_200_percent':'PASS','horizontal_overflow':False,'external_requests':0,'page_errors':0});c.close()
 b.close()
report['result']='PASS';(R/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
