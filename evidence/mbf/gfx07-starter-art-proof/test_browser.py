from pathlib import Path
import json,hashlib,os,shutil
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parent;path=R/'Multiversal_MBF_GFX07_Starter_Art_Lab.html';native=os.getenv('MBF_FILE_ORIGIN')=='1';report={'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'file_origin':native,'checks':[]}
with sync_playwright() as p:
 exe=next((x for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(n))),None);assert exe
 b=p.chromium.launch(executable_path=exe,args=['--no-sandbox']);report['browser']=b.version
 for w,h in [(1440,900),(768,1024),(390,844),(320,780)]:
  c=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce');page=c.new_page();req=[];err=[];page.on('request',lambda x:req.append(x.url));page.on('pageerror',lambda x:err.append(str(x)))
  if native:page.goto(path.as_uri(),wait_until='load');assert page.url==path.as_uri()
  else:page.set_content(path.read_text(),wait_until='load')
  expect(page.locator('[data-loaded=true]')).to_have_count(8)
  assert page.locator('.card').count()==4
  for op in ['commerce','mining','outpost','quarry']:
   card=page.locator(f'[data-op={op}]');sel=card.locator('select');expect(sel).to_be_visible();sel.focus();page.keyboard.press('Home');page.keyboard.press('Enter');expect(card).to_have_attribute('data-state','locked');expect(card.locator('.tag')).to_contain_text('Locked');assert 'grayscale' in card.locator('.art').evaluate("e=>getComputedStyle(e,'::before').filter")
   sel.select_option('upgraded');expect(card).to_have_attribute('data-state','upgraded');expect(card.locator('.tag')).to_contain_text('Level 10');sel.select_option('unlocked');expect(card.locator('.tag')).to_contain_text('Level 1')
  # Keep two locked examples in the render.
  for op in ['outpost','quarry']:page.locator(f'#state-{op}').select_option('locked')
  if w in (1440,390):page.screenshot(path=str(R/f'GFX07_{w}.png'),full_page=True)
  for mode in ['quiet','contrast','rich']:
   btn=page.locator(f'button[data-mode={mode}]');btn.focus();page.keyboard.press('Enter');expect(btn).to_have_attribute('aria-pressed','true');expect(page.locator('body')).to_have_attribute('data-mode',mode)
   assert page.locator('.art').first.evaluate("e=>getComputedStyle(e,'::before').display") == ('block' if mode=='rich' else 'none')
   assert page.evaluate('document.documentElement.scrollWidth')==w
   assert page.evaluate("()=>[...document.querySelectorAll('button,select')].every(e=>e.getBoundingClientRect().height>=44)")
   page.evaluate('document.documentElement.style.fontSize="200%"');dims=page.evaluate('''()=>({font:getComputedStyle(document.body).fontSize,scroll:document.documentElement.scrollWidth})''');assert dims=={'font':'32px','scroll':w},(w,mode,dims);page.evaluate('document.documentElement.style.fontSize=""')
  fb=page.locator('#fallback-toggle');fb.focus();page.keyboard.press('Enter');expect(fb).to_have_attribute('aria-pressed','true');assert page.locator('.art .fallback').first.evaluate('e=>getComputedStyle(e).visibility')=='visible';assert page.locator('.art').first.evaluate("e=>getComputedStyle(e,'::before').display")=='none';expect(page.locator('[data-op=commerce] h2')).to_have_text('Market stall');page.keyboard.press('Enter');expect(fb).to_have_attribute('aria-pressed','false')
  # Missing payload: remove image variable, preserve opaque surface and explicit labels.
  art=page.locator('.art').first;art.evaluate("e=>{e.style.setProperty('--op-art','none');e.dataset.loaded='false'}");assert art.evaluate("e=>getComputedStyle(e,'::before').backgroundImage")=='none';assert art.locator('.fallback').evaluate('e=>getComputedStyle(e).visibility')=='visible';assert req==([path.as_uri()] if native else []),(req,err);assert not err,err
  report['checks'].append({'viewport':[w,h],'eight_images_decoded':'PASS','locked_unlocked_upgraded':'PASS','keyboard_modes':'PASS','200_percent_all_modes':'PASS','fallback':'PASS','external_requests':0,'page_errors':0});c.close()
 b.close()
report['result']='PASS';(R/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
