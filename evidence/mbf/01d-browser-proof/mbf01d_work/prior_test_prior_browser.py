from pathlib import Path
from playwright.sync_api import sync_playwright, expect
import hashlib, json, os, shutil
base=Path(__file__).resolve().parent.parent
html=base/'Multiversal_MBF_01D_Tester.html'
report={'artifact':html.name,'sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'file_origin':'NOT_RUN — Chromium file navigation blocked by administrator (observed with preliminary stub)','mode':'exact HTML bytes via page.set_content, offline browser context','checks':[]}
with sync_playwright() as p:
 executable=next((candidate for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (candidate:=shutil.which(n))),None)
 assert executable
 browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox'])
 report['browser']=browser.version
 for width,height in [(1440,900),(390,844),(320,780)]:
  ctx=browser.new_context(viewport={'width':width,'height':height},offline=True,reduced_motion='reduce')
  page=ctx.new_page(); errors=[];requests=[]
  page.on('pageerror',lambda error:errors.append(str(error)))
  page.on('request',lambda req:requests.append(req.url))
  page.clock.install()
  if os.environ.get('MBF_FILE_ORIGIN')=='1':
   page.goto(html.as_uri(),wait_until='load');assert page.url.startswith('file:');report['file_origin']=True;report['mode']='offline direct file'
  else:page.set_content(html.read_text(),wait_until='load')
  expect(page.locator('#topBalance')).to_have_text('25 CR')
  op=page.locator('#overviewCards');c=op.locator('[data-operation="commerce"]');m=op.locator('[data-operation="mining"]')
  expect(m.locator('[data-action="buy"]')).to_be_disabled()
  c.locator('[data-action="start"]').click();m.locator('[data-action="start"]').click()
  expect(page.locator('#active')).to_have_text('2 / 4');expect(c.locator('[data-action="start"]')).to_be_disabled()
  c.locator('[data-action="buy"]').click();expect(page.locator('#topBalance')).to_have_text('15 CR')
  expect(c.locator('[data-part="payout"]')).to_have_text('16 CR')
  expect(c.locator('[data-part="status"]')).to_have_text('Running · 8 CR')
  nav=page.locator('.sidebar nav' if width>800 else '.tabs-mobile')
  nav.locator('[data-view="enterprises"]').click();expect(page.locator('#view-enterprises')).to_be_visible()
  page.clock.run_for(2500);expect(page.locator('#topBalance')).to_have_text('23 CR');expect(page.locator('#operationCards [data-operation="mining"] [data-action="start"]')).to_be_disabled()
  nav.locator('[data-view="roadmap"]').click();page.clock.run_for(2500);expect(page.locator('#topBalance')).to_have_text('41 CR')
  nav.locator('[data-view="empire"]').click();expect(page.locator('#earned')).to_have_text('26 CR');expect(page.locator('#active')).to_have_text('0 / 4');expect(page.locator('#ledger li')).to_have_count(4)
  page.clock.run_for(2000);expect(page.locator('#topBalance')).to_have_text('41 CR')
  # 01B: bulk quantities, unlock and filter across views
  expect(op.locator('[data-operation="outpost"] [data-action="start"]')).to_be_disabled()
  expect(op.locator('[data-operation="quarry"] [data-action="start"]')).to_be_disabled()
  page.locator('#view-empire [data-mode="10"]').click();expect(c.locator('[data-action="buy"]')).to_be_disabled()
  page.locator('#view-empire [data-mode="100"]').click();expect(c.locator('[data-action="buy"]')).to_be_disabled()
  page.locator('#view-empire [data-mode="max"]').click();expect(c.locator('[data-action="buy"]')).to_have_text('Buy +2 · 26 CR')
  c.locator('[data-action="buy"]').click();expect(page.locator('#topBalance')).to_have_text('15 CR');expect(c.locator('[data-part="level"]')).to_have_text('4 units')
  expect(c.locator('[data-part="rate"]')).to_have_text('16 CR/s')
  expect(c.locator('[data-part="price"]')).to_have_text('17 CR')
  nav.locator('[data-view="enterprises"]').click();expect(page.locator('#view-enterprises [data-mode="max"]')).to_have_attribute('aria-pressed','true')
  page.locator('#view-enterprises [data-filter="Commerce"]').click();expect(page.locator('#operationCards [data-operation="mining"]')).to_be_hidden()
  page.locator('#view-enterprises [data-filter="All"]').click();expect(page.locator('#operationCards [data-operation="mining"]')).to_be_visible()
  page.locator('#view-enterprises [data-mode="1"]').click()
  cc=page.locator('#operationCards [data-operation="commerce"]');mm=page.locator('#operationCards [data-operation="mining"]')
  cc.locator('[data-action="start"]').click();mm.locator('[data-action="start"]').click();page.clock.run_for(5000)
  expect(page.locator('#topBalance')).to_have_text('65 CR')
  oo=page.locator('#operationCards [data-operation="outpost"]');oo.locator('[data-action="buy"]').click()
  expect(page.locator('#topBalance')).to_have_text('5 CR');expect(oo.locator('[data-part="level"]')).to_have_text('1 unit')
  oo.locator('[data-action="start"]').click();cc.locator('[data-action="start"]').click();page.clock.run_for(6500)
  expect(page.locator('#topBalance')).to_have_text('71 CR')
  nav.locator('[data-view="empire"]').click();expect(op.locator('[data-operation="outpost"] [data-part="level"]')).to_have_text('1 unit')
  # Keyboard action and mode selection
  q=page.locator('#quiet');q.focus();page.keyboard.press('Enter');expect(q).to_have_attribute('aria-pressed','true');expect(page.locator('body')).to_have_class('quiet')
  q.click();expect(q).to_have_attribute('aria-pressed','false')
  # all reachable views, no horizontal clipping and touch targets
  dimensions=[]
  for v in ['empire','enterprises','roadmap']:
   nav.locator(f'[data-view="{v}"]').click()
   result=page.evaluate('''() => ({viewport:innerWidth, document:document.documentElement.scrollWidth, small:[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length && b.getBoundingClientRect().height<43.9).length})''')
   assert result['document']<=width and result['small']==0,(v,result)
   dimensions.append({'view':v,**result})
  nav.locator('[data-view="empire"]').click()
  # Direct file navigation is the one expected document request, not an external dependency.
  allowed=[html.as_uri()] if os.environ.get('MBF_FILE_ORIGIN')=='1' else []
  assert requests==allowed and not errors,(errors,requests,allowed)
  external_requests=[u for u in requests if u not in allowed]
  if width in (1440,390):page.screenshot(path=str(base/f'MBF_01D_Prior_{width}.png'),full_page=True,animations='disabled')
  report['checks'].append({'viewport':[width,height],'parallel_jobs_and_navigation':'PASS','purchase_and_frozen_reward':'PASS','no_duplicate_rewards':'PASS','keyboard_quiet_mode':'PASS','bulk_max_unlock_filter':'PASS','view_dimensions':dimensions,'errors':errors,'document_requests':requests,'external_requests':external_requests})
  ctx.close()
 browser.close()
report['result']='PASS';report['human_usability']='NOT_RUN';report['physical_device']='NOT_RUN';report['assistive_technology']='NOT_RUN';report['save_offline_catchup']='OUT_OF_SCOPE'
(base/'MBF_01D_Prior_Browser_Evidence.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
