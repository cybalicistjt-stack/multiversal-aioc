from pathlib import Path
from playwright.sync_api import sync_playwright,expect
import hashlib,json,os,shutil
from datetime import datetime,timezone,timedelta
base=Path(__file__).resolve().parent.parent
html=base/'Multiversal_MBF_01D_Tester.html'
file_origin=os.environ.get('MBF_FILE_ORIGIN')=='1'
report={'artifact':html.name,'sha256':hashlib.sha256(html.read_bytes()).hexdigest(),'file_origin':file_origin,'mode':'offline direct file' if file_origin else 'exact HTML via set_content in offline browser context','checks':[]}
with sync_playwright() as p:
 executable=next((c for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (c:=shutil.which(n))),None)
 assert executable
 browser=p.chromium.launch(executable_path=executable,args=['--no-sandbox']);report['browser']=browser.version
 for width,height in [(1440,900),(390,844),(320,780)]:
  ctx=browser.new_context(viewport={'width':width,'height':height},offline=True,reduced_motion='reduce');page=ctx.new_page();errors=[];requests=[]
  page.on('pageerror',lambda error:errors.append(str(error)));page.on('request',lambda req:requests.append(req.url))
  page.clock.install()
  if file_origin:page.goto(html.as_uri(),wait_until='load');assert page.url==html.as_uri()
  else:page.set_content(html.read_text(),wait_until='load')
  c=page.locator('#overviewCards [data-operation="commerce"]');m=page.locator('#overviewCards [data-operation="mining"]');o=page.locator('#overviewCards [data-operation="outpost"]')
  manager=lambda card:card.locator('[data-action="manager"]')
  expect(page.locator('#topBalance')).to_have_text('25 CR');expect(manager(c)).to_be_disabled();expect(manager(o)).to_be_disabled()
  for _ in range(2):
   c.locator('[data-action="start"]').click();m.locator('[data-action="start"]').click();page.clock.run_for(5000)
  expect(page.locator('#topBalance')).to_have_text('77 CR');expect(manager(c)).to_be_enabled();manager(c).click()
  expect(page.locator('#topBalance')).to_have_text('27 CR');expect(page.locator('#managerCount')).to_have_text('1 / 4');expect(c.locator('[data-part="manager-state"]')).to_have_text('Auto active')
  nav=page.locator('.sidebar nav' if width>800 else '.tabs-mobile');nav.locator('[data-view="roadmap"]').click()
  page.clock.fast_forward(30000);expect(page.locator('#topBalance')).to_have_text('147 CR')
  nav.locator('[data-view="enterprises"]').click();cc=page.locator('#operationCards [data-operation="commerce"]');mm=page.locator('#operationCards [data-operation="mining"]');manager(mm).click();expect(page.locator('#topBalance')).to_have_text('27 CR');expect(mm.locator('[data-part="manager-state"]')).to_have_text('Auto active')
  page.clock.fast_forward(9000);expect(page.locator('#topBalance')).to_have_text('95 CR');expect(cc.locator('[data-part="manager-state"]')).to_have_text('Auto active')
  manager(mm).click();expect(mm.locator('[data-part="manager-state"]')).to_have_text('Paused');expect(manager(mm)).to_have_text('Resume automation')
  # Pause settles current mining job exactly once; commerce keeps running.
  page.clock.fast_forward(5000);expect(mm.locator('[data-action="start"]')).to_be_enabled();expect(page.locator('#topBalance')).to_have_text('137 CR')
  # Buy a market unit without replacing its in-flight reward.
  cc.locator('[data-action="buy"]').click();expect(cc.locator('[data-part="payout"]')).to_have_text('16 CR');expect(cc.locator('[data-part="status"]')).to_have_text('Running · 8 CR')
  manager(mm).focus();page.keyboard.press('Enter');expect(mm.locator('[data-part="manager-state"]')).to_have_text('Auto active');expect(page.locator('#topBalance')).to_have_text('127 CR')
  page.clock.fast_forward(5000);expect(cc.locator('[data-part="status"]')).to_have_text('Running · 16 CR');expect(mm.locator('[data-part="manager-state"]')).to_have_text('Auto active')
  nav.locator('[data-view="empire"]').click();expect(page.locator('#managerCount')).to_have_text('2 / 4');expect(c.locator('[data-part="manager-state"]')).to_have_text('Auto active');expect(m.locator('[data-part="manager-state"]')).to_have_text('Auto active')
  dims=[]
  for v in ['empire','enterprises','roadmap']:
   nav.locator(f'[data-view="{v}"]').click();d=page.evaluate("() => ({viewport:innerWidth,document:document.documentElement.scrollWidth,small:[...document.querySelectorAll('button')].filter(b=>b.getClientRects().length&&b.getBoundingClientRect().height<43.9).length})")
   assert d['document']<=width and d['small']==0,(v,d);dims.append({'view':v,**d})
  nav.locator('[data-view="empire"]').click()
  allowed=[html.as_uri()] if file_origin else []
  assert requests==allowed and not errors,(requests,errors,allowed)
  if width in (1440,390):page.screenshot(path=str(base/f'MBF_01D_Manager_{width}.png'),full_page=True,animations='disabled')
  report['checks'].append({'viewport':[width,height],'hire_affordability_and_one_time_debit':'PASS','parallel_auto_navigation_and_throttled_elapsed':'PASS','pause_finish_resume_keyboard':'PASS','in_flight_reward_snapshot':'PASS','dimensions':dims,'external_requests':[],'errors':errors})
  ctx.close()
 browser.close()
report.update(result='PASS',human_usability='NOT_RUN',physical_device='NOT_RUN',assistive_technology='NOT_RUN',closed_game_offline_accrual='OUT_OF_SCOPE')
(base/'MBF_01D_Manager_Browser_Evidence.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
