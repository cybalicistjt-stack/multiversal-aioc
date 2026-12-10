from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_context(viewport={'width':390,'height':844},offline=True).new_page();p.set_default_timeout(4000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(Path(sys.argv[1]).read_text());p.evaluate('state=XBIO.newGame(42);render()');p.locator('[data-maux=play]').click();p.locator('[data-action="tab:explore"]').click()
 def select(w):p.locator('#maux-world').select_option(w)
 def info():return p.locator('[data-expedition-preview]').inner_text()
 assert p.locator('[data-expedition-preview]').count()==1,'Expedition selection lacks a clear collection and readiness preview'
 assert '0 / 4' in info() and '20 CR' in info() and 'new species' in info().lower()
 before=p.evaluate('JSON.stringify(state)');select('arcane');assert p.locator('[data-action="exp:arcane"]').is_disabled() and 'first field report' in info().lower();select('frost');assert p.locator('[data-action="exp:frost"]').is_disabled() and 'rift research' in info().lower();assert p.evaluate('JSON.stringify(state)')==before
 select('verdant');assert p.evaluate('document.activeElement.id')=='maux-world';assert p.locator('[data-action="exp:verdant"]').is_enabled();expected=p.evaluate('''()=>{let s=structuredClone(state);XBIO.expedition(s,'verdant');delete s.offlineAt;return JSON.stringify(s)}''');p.locator('[data-action="exp:verdant"]').click();assert p.evaluate('''()=>{let s=structuredClone(state);delete s.offlineAt;return JSON.stringify(s)}''')==expected;p.locator('[data-maux=hatch]').click();p.locator('[data-maux=menu]').click();p.locator('[data-action="tab:explore"]').click();assert '1 / 4' in info();assert 'new species' in info().lower()
 # Reach boundary states with the existing engine and controlled test fixtures.
 p.evaluate('state.credits=0;render()');assert p.locator('[data-action="exp:verdant"]').is_disabled() and '20 more CR' in info();p.evaluate('state.credits=1000;while(state.eggs.length<6){XBIO.expedition(state,"verdant")}render()');assert p.locator('[data-action="exp:verdant"]').is_disabled() and 'hatchery full' in info().lower();assert '4 / 4' in info() and 'already discovered' in info().lower()
 p.evaluate('state.eggs=[];state.story=16;state.tech.rift=false;render()');select('ash');assert p.locator('[data-action="exp:ash"]').is_disabled() and 'rift research' in info().lower();p.evaluate('state.tech.rift=true;render()');assert p.locator('[data-action="exp:ash"]').is_enabled() and '0 / 3' in info();assert 'Cinder Beetle' not in info();
 for w,h in [(390,844),(360,640),(844,390),(768,1024),(1366,768),(1920,1080)]:
  p.set_viewport_size({'width':w,'height':h});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth'),(w,h);a=p.locator('[data-action="exp:ash"]').bounding_box();assert a and a['y']+a['height']<=h+1,(w,h,a)
 assert not errors,errors;print(json.dumps({'world_progress':True,'mission_lock':True,'rift_lock':True,'credit_and_egg_capacity':True,'launch_engine_parity':True,'no_spoilers':True,'selection_read_only':True,'six_viewports':True,'errors':errors}));b.close()
