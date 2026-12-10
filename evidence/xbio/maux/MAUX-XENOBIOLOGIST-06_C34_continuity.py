from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=b.new_context(viewport={'width':390,'height':844},offline=True);p=ctx.new_page();errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(Path(sys.argv[1]).read_text());p.evaluate('state=XBIO.newGame(42);render()');p.locator('[data-maux=play]').click();p.locator('[data-action="tab:explore"]').click();p.locator('[data-action="exp:verdant"]').click();p.locator('[data-maux=hatch]').click();eid=p.evaluate('state.eggs[0].id');p.locator(f'[data-action="match:{eid}"]').click();
 def snapshot():
  p.evaluate('''()=>{window.oldScene=document.querySelector('.maux-scene');window.oldArt=oldScene.querySelector('.living-egg,.living-art');window.oldFeedback=oldScene.querySelector('.slice-feedback');window.oldState=JSON.stringify(state)}''')
 def unchanged():
  assert p.evaluate("document.querySelector('.maux-scene')===oldScene"),'Opening details recreates the live habitat scene and interrupts ongoing animation'
  assert p.evaluate("oldScene.querySelector('.living-egg,.living-art')===oldArt"),'Subject artwork replaced'
  assert p.evaluate("oldFeedback && oldFeedback.isConnected"),'Action-result feedback removed prematurely'
  assert p.evaluate('JSON.stringify(state)===oldState'),'Presentation-only change mutated game state'
 snapshot();p.locator('.maux-rail [data-maux=details]').click();unchanged();assert p.locator(f'#{eid}-temp').is_visible();assert p.evaluate("document.activeElement.dataset.maux")=='details';p.keyboard.press('Escape');unchanged();assert p.locator('.maux-rail [data-maux=details]').get_attribute('aria-expanded')=='false'
 p.locator(f'[data-action="inc:{eid}"]').click();p.locator(f'[data-action="inc:{eid}"]').click();cid=p.evaluate('state.creatures[0].id');p.locator(f'[data-action="feed:{cid}"]').click();snapshot();p.locator('.maux-rail [data-maux=details]').click();unchanged();assert p.locator(f'#hab-{cid}').is_visible();p.locator(f'#hab-{cid}').focus();p.keyboard.press('Escape');unchanged();assert p.locator('.maux-rail [data-maux=details]').get_attribute('aria-expanded')=='false';assert p.evaluate("document.activeElement.dataset.maux")=='details';p.wait_for_timeout(2300);assert p.locator('.slice-feedback').count()==0;assert not errors,errors
 print(json.dumps({'hatchery_and_sanctuary_scene_identity':True,'feedback_retained_until_timeout':True,'details_keyboard_focus':True,'game_state_unchanged':True,'page_errors':errors}));b.close()
