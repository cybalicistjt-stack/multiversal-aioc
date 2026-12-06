from pathlib import Path
import shutil,json,hashlib,os,re
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).parent;path=R/'Multiversal_MBF_GFX03_Material_Lab.html'
report={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'file_origin':os.getenv('MBF_FILE_ORIGIN')=='1','checks':[]}
with sync_playwright() as p:
 exe=next((x for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(n))),None);assert exe
 b=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);report['browser']=b.version
 for w,h in [(1440,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce');page=c.new_page();req=[];err=[];page.on('request',lambda x:req.append(x.url));page.on('pageerror',lambda x:err.append(str(x)))
  if report['file_origin']:page.goto(path.as_uri(),wait_until='load');assert page.url==path.as_uri()
  else:page.set_content(path.read_text(),wait_until='load')
  assert page.locator('.sample').count()==6
  decoded=page.evaluate('''async()=>Promise.all([...document.querySelectorAll('.sample')].map(async e=>{let v=getComputedStyle(e).backgroundImage;let im=new Image();im.src=v.slice(5,-2);await im.decode();return [im.naturalWidth,im.naturalHeight]}))''');assert decoded==[[256,256],[256,256],[128,128],[256,256],[256,256],[128,128]],decoded
  for mode in ['repeat','quiet','contrast','rich']:
   btn=page.locator(f'[data-mode="{mode}"]');btn.focus();page.keyboard.press('Enter');expect(btn).to_have_attribute('aria-pressed','true')
   assert page.evaluate('''()=>[...document.querySelectorAll('.sample')].every(e=>getComputedStyle(e).backgroundImage==='none')''')==(mode in ('quiet','contrast'))
   assert page.evaluate('document.documentElement.scrollWidth')==w
   assert page.evaluate('''()=>[...document.querySelectorAll('button')].every(e=>e.getBoundingClientRect().height>=44)''')
   if mode=='repeat' and w==1440:page.screenshot(path=str(R/'GFX03_Tile_Repeat.png'),full_page=True)
  assert page.locator('.fallback-example').evaluate('(e)=>getComputedStyle(e).backgroundImage')=='none'
  page.evaluate('document.documentElement.style.fontSize="200%"');dims=page.evaluate('''()=>({font:getComputedStyle(document.body).fontSize,scroll:document.documentElement.scrollWidth})''');assert dims=={'font':'32px','scroll':w},dims
  page.evaluate('document.documentElement.style.fontSize=""');assert req==([path.as_uri()] if report['file_origin'] else []),(req,err);assert not err,err
  if w in (1440,390):page.screenshot(path=str(R/f'GFX03_{w}.png'),full_page=True)
  report['checks'].append({'viewport':[w,h],'image_decode':'PASS','keyboard_modes':'PASS','fallback':'PASS','200_percent_body_text':'PASS','horizontal_overflow':False,'external_requests':0,'page_errors':0});c.close()
 b.close()
report['result']='PASS';(R/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
