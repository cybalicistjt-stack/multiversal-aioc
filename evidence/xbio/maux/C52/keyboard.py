from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_context(viewport={'width':390,'height':844},offline=True).new_page();p.set_default_timeout(5000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(Path(sys.argv[1]).read_text());p.evaluate('state=XBIO.newGame(42);render()')
 def enter(sel):
  loc=p.locator(sel);loc.focus();p.keyboard.press('Enter')
 def focused(sel):return p.locator(sel).evaluate('e=>e===document.activeElement')
 enter('[data-maux=play]');enter('[data-action="tab:explore"]');enter('[data-action="exp:verdant"]');assert focused('[data-maux=hatch]'),'Keyboard expedition loses focus rather than reaching the recovery action'
 p.keyboard.press('Enter');eid=p.evaluate('state.eggs[0].id');enter(f'[data-action="match:{eid}"]');enter(f'[data-action="inc:{eid}"]');p.keyboard.press('Enter');cid=p.evaluate('state.creatures[0].id');assert focused(f'[data-maux="creature:{cid}"]');enter(f'[data-action="feed:{cid}"]');p.keyboard.press('Enter');enter(f'[data-action="study:{cid}"]');assert p.locator(f'[data-action="study:{cid}"]').is_disabled();assert focused('.maux-scene h2'),'Completed study strands keyboard focus on document body'
 before=p.evaluate('JSON.stringify(state)');enter('[data-maux=menu]');enter('[data-maux=title]');assert focused('.maux-title h2'),'Returning to title loses keyboard focus';assert p.evaluate('JSON.stringify(state)')==before
 assert not errors,errors;print(json.dumps({'keyboard_recovery':True,'hatch_focus':True,'study_focus':True,'title_focus':True,'read_only_title':True,'errors':errors}));b.close()
