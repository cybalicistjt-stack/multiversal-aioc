from pathlib import Path
import hashlib,json,os,shutil
from playwright.sync_api import sync_playwright,expect
root=Path(__file__).resolve().parent
html=root/'Multiversal_MBF_01A_Tester.html'
expected='45ceb8105a581890cad5e8172f6d98b8c46823d40e8654e63e0166e4d9cc8c5f'
assert hashlib.sha256(html.read_bytes()).hexdigest()==expected
report={'sha256':expected,'bytes':len(html.read_bytes()),'file_origin':True,'checks':[]}
with sync_playwright() as p:
 executable=next((candidate for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (candidate:=shutil.which(n))),None)
 assert executable, 'No preinstalled Chromium-compatible browser'
 browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox'])
 report['browser']=browser.version
 report['executable']=executable
 for width,height in [(1440,900),(390,844),(320,780)]:
  ctx=browser.new_context(viewport={'width':width,'height':height},offline=True,reduced_motion='reduce')
  page=ctx.new_page(); errors=[];requests=[]
  page.on('pageerror',lambda e:errors.append(str(e)))
  page.on('request',lambda req:requests.append(req.url))
  page.clock.install()
  page.goto(html.as_uri(),wait_until='load')
  assert page.url.startswith('file:')
  expect(page.locator('#topBalance')).to_have_text('25 CR')
  op=page.locator('#overviewCards'); c=op.locator('[data-operation="commerce"]'); m=op.locator('[data-operation="mining"]')
  expect(m.locator('[data-action="buy"]')).to_be_disabled()
  c.locator('[data-action="start"]').click();m.locator('[data-action="start"]').click()
  expect(page.locator('#active')).to_have_text('2 / 2')
  c.locator('[data-action="buy"]').click()
  expect(page.locator('#topBalance')).to_have_text('15 CR')
  expect(c.locator('[data-part="payout"]')).to_have_text('16 CR')
  expect(c.locator('[data-part="status"]')).to_have_text('Running · 8 CR')
  nav=page.locator('.sidebar nav' if width>800 else '.tabs-mobile')
  nav.locator('[data-view="enterprises"]').click()
  page.clock.run_for(2500);expect(page.locator('#topBalance')).to_have_text('23 CR')
  expect(page.locator('#operationCards [data-operation="mining"] [data-action="start"]')).to_be_disabled()
  nav.locator('[data-view="roadmap"]').click()
  page.clock.run_for(2500);expect(page.locator('#topBalance')).to_have_text('41 CR')
  nav.locator('[data-view="empire"]').click()
  expect(page.locator('#earned')).to_have_text('26 CR');expect(page.locator('#active')).to_have_text('0 / 2')
  expect(page.locator('#ledger li')).to_have_count(4)
  page.clock.run_for(2000);expect(page.locator('#topBalance')).to_have_text('41 CR')
  q=page.locator('#quiet');q.focus();page.keyboard.press('Enter')
  expect(q).to_have_attribute('aria-pressed','true')
  q.click();expect(q).to_have_attribute('aria-pressed','false')
  dims=[]
  for v in ['empire','enterprises','roadmap']:
   nav.locator(f'[data-view="{v}"]').click()
   d=page.evaluate("() => ({viewport:innerWidth, document:document.documentElement.scrollWidth, small:[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length && b.getBoundingClientRect().height<43.9).length})")
   assert d['document']<=width and d['small']==0,(v,d)
   dims.append({'view':v,**d})
  assert not errors and not [u for u in requests if not u.startswith('file:')],(errors,requests)
  report['checks'].append({'viewport':[width,height],'parallel_navigation_purchase_ledger':'PASS','keyboard_quiet':'PASS','dimensions':dims,'network_requests':[],'errors':errors})
  ctx.close()
 browser.close()
report['result']='PASS'
print(json.dumps(report,indent=2))
