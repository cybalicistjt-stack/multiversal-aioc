from pathlib import Path
import shutil,json,hashlib,os
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parent;path=R/'Multiversal_MBF_GFX04_Component_Lab.html';native=os.getenv('MBF_FILE_ORIGIN')=='1'
report={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'file_origin':native,'checks':[]}
with sync_playwright() as p:
 exe=next((x for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(n))),None);assert exe
 b=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);report['browser']=b.version
 for w,h in [(1440,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce');page=c.new_page();req=[];err=[];page.on('request',lambda x:req.append(x.url));page.on('pageerror',lambda x:err.append(str(x)))
  if native:page.goto(path.as_uri(),wait_until='load');assert page.url==path.as_uri()
  else:page.set_content(path.read_text(),wait_until='load')
  images=page.evaluate('''async()=>Promise.all([['.hero','::before'],['.divider',null],['.portrait',null],['.plate',null]].map(async ([s,p])=>{let v=getComputedStyle(document.querySelector(s),p).backgroundImage;let im=new Image();im.src=v.slice(5,-2);await im.decode();return [im.naturalWidth,im.naturalHeight]}))''');assert images==[[64,64],[256,42],[96,96],[96,96]],images
  expect(page.locator('.recipes div')).to_have_count(12)
  page.locator('#produce').focus();page.keyboard.press('Enter');expect(page.locator('.rail')).to_have_attribute('aria-valuenow','50');page.locator('#reset').click();expect(page.locator('.rail')).to_have_attribute('aria-valuenow','35')
  page.locator('#manager').click();expect(page.locator('#manager')).to_have_attribute('aria-pressed','true');expect(page.locator('#managerStatus')).to_have_text('Automation active');expect(page.locator('#managerStatus')).to_have_attribute('data-active','true');page.locator('#manager').click();expect(page.locator('#managerStatus')).to_have_text('Automation paused');expect(page.locator('#managerStatus')).to_have_attribute('data-active','false')
  expect(page.locator('.locked button')).to_be_disabled();page.locator('#tabA').focus();page.keyboard.press('ArrowRight');expect(page.locator('#tabB')).to_have_attribute('aria-selected','true');expect(page.locator('#tabPanel')).to_have_text('Managers selected.');page.keyboard.press('Home');expect(page.locator('#tabA')).to_have_attribute('aria-selected','true')
  page.locator('#openDialog').click();expect(page.locator('dialog')).to_be_visible();page.keyboard.press('Escape');expect(page.locator('dialog')).not_to_be_visible();page.locator('#openDialog').click();page.locator('#confirmYes').click();expect(page.locator('#message')).to_have_text('Sample confirmed. No save changed.')
  for mode in ['quiet','contrast','rich']:
   btn=page.locator(f'.modebar [data-mode="{mode}"]');btn.focus();page.keyboard.press('Enter');expect(btn).to_have_attribute('aria-pressed','true');expect(page.locator('body')).to_have_attribute('data-mode',mode)
   assert page.evaluate('''()=>getComputedStyle(document.querySelector('.portrait')).backgroundImage==='none' ''')==(mode!='rich')
   assert page.evaluate('''()=>getComputedStyle(document.querySelector('.hero'),'::before').display==='none' ''')==(mode!='rich')
   assert page.evaluate('document.documentElement.scrollWidth')==w
   assert page.evaluate('''()=>[...document.querySelectorAll('button')].filter(e=>e.getClientRects().length).every(e=>e.getBoundingClientRect().height>=44)''')
   page.evaluate('document.documentElement.style.fontSize="200%"');dims=page.evaluate('''()=>({font:getComputedStyle(document.body).fontSize,scroll:document.documentElement.scrollWidth})''');assert dims=={'font':'32px','scroll':w},(mode,dims);page.evaluate('document.documentElement.style.fontSize=""')
  page.locator('#produce').focus();assert page.locator('#produce').evaluate('(e)=>getComputedStyle(e).outlineWidth')=='3px';page.locator('#produce').blur()
  assert req==([path.as_uri()] if native else []),(req,err);assert not err,err
  if w in (1440,390):page.screenshot(path=str(R/f'GFX04_{w}.png'),full_page=True)
  report['checks'].append({'viewport':[w,h],'decode_four_art_assets':'PASS','production_manager_disabled_dialog_tabs':'PASS','keyboard_focus_modes':'PASS','200_percent_all_modes':'PASS','horizontal_overflow':False,'external_requests':0,'page_errors':0});c.close()
 b.close()
report['result']='PASS';(R/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
