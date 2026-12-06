from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import os,shutil,json,hashlib
root=Path(__file__).resolve().parent;lab=root/'Multiversal_MBF_GFX02_Asset_Lab.html'
report={'sha256':hashlib.sha256(lab.read_bytes()).hexdigest(),'mode':'direct_file' if os.getenv('MBF_FILE_ORIGIN')=='1' else 'offline_set_content','checks':[]}
with sync_playwright() as p:
 exe=next((x for name in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(name))),None);assert exe
 b=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);report['browser']=b.version
 for w,h in [(1440,900),(390,844),(320,780)]:
  ctx=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce');page=ctx.new_page();errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda q:requests.append(q.url))
  if os.getenv('MBF_FILE_ORIGIN')=='1':page.goto(lab.as_uri());assert page.url==lab.as_uri()
  else:page.set_content(lab.read_text())
  assert page.locator('.stat').all_text_contents()[:2]==['3','2']
  arts=page.locator('.art');images=arts.evaluate_all('(els)=>els.map(e=>getComputedStyle(e).backgroundImage)');assert all(s.startswith('url("data:image/') for s in images) and images[0]==images[1] and images[0]!=images[2]
  # Actual browser image decoding, not just CSS string checks.
  assert page.evaluate('''async (images)=>{for(const s of images){const im=new Image();im.src=s.slice(5,-2);await im.decode();if(!im.naturalWidth)return false}return true}''',images)
  for mode in ['quiet','contrast','missing']:
   page.locator(f'button[data-mode={mode}]').click();expect(page.locator(f'button[data-mode={mode}]')).to_have_attribute('aria-pressed','true');assert arts.evaluate_all('(els)=>els.every(e=>getComputedStyle(e).backgroundImage==="none")')
  page.locator('button[data-mode=rich]').focus();page.keyboard.press('Enter');expect(page.locator('body')).to_have_attribute('data-mode','rich')
  # Remove the shared asset CSS var in rich mode, confirm valid fallback.
  blob=json.loads((root/'receipt.json').read_text())['assets'][1]['derivative_sha256'];page.evaluate('(v)=>document.documentElement.style.setProperty(v,"initial")','--mbf-blob-'+blob);assert arts.nth(0).evaluate('(e)=>getComputedStyle(e).backgroundImage')=='none';assert arts.nth(0).evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(15, 21, 38)';page.evaluate('(v)=>document.documentElement.style.removeProperty(v)','--mbf-blob-'+blob)
  assert page.evaluate('document.documentElement.scrollWidth')==w;assert page.locator('button').evaluate_all('(els)=>els.every(e=>e.getBoundingClientRect().height>=44)')
  page.evaluate('document.documentElement.style.fontSize="200%"'); dims=page.evaluate('''() => ({width:innerWidth,scroll:document.documentElement.scrollWidth,bodyFont:getComputedStyle(document.body).fontSize,overflow:[...document.querySelectorAll('body *')].filter(e=>e.getBoundingClientRect().right>innerWidth+1).map(e=>[e.tagName,e.className,e.getBoundingClientRect().right]).slice(0,10)})''');assert dims['scroll']==w and dims['bodyFont']=='32px',dims;page.evaluate('document.documentElement.style.fontSize=""')
  allowed=[lab.as_uri()] if os.getenv('MBF_FILE_ORIGIN')=='1' else [];assert not errors and [x for x in requests if not x.startswith('data:')]==allowed,(errors,requests)
  if w in (1440,390):page.screenshot(path=str(root/f'GFX02_{w}.png'),full_page=True)
  report['checks'].append({'viewport':[w,h],'decode_dedup_modes_keyboard_fallback':'PASS','200_percent_no_horizontal_overflow':'PASS','external_requests':0,'page_errors':0});ctx.close()
 b.close()
report['result']='PASS';(root/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
