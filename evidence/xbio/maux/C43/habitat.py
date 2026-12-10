from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
src=Path(sys.argv[1]);label=sys.argv[2];out=Path(__file__).parent
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);p=b.new_context(viewport={'width':390,'height':844},offline=True).new_page();p.set_default_timeout(5000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(src.read_text());p.evaluate('state=XBIO.newGame(42);render()');p.locator('[data-maux=play]').click();p.locator('[data-action="tab:explore"]').click();p.locator('[data-action="exp:verdant"]').click();p.locator('[data-maux=hatch]').click();eid=p.evaluate('state.eggs[0].id');p.locator(f'[data-action="match:{eid}"]').click();p.locator(f'[data-action="inc:{eid}"]').click();p.locator(f'[data-action="inc:{eid}"]').click();p.wait_for_timeout(450);p.screenshot(path=str(out/f'{label}_hatch.png'))
 # Real visible rectangles, not a check of CSS presence.
 assert p.locator('[data-milestone=first-hatch]').is_visible()
 a=p.locator('.lesson-note');m=p.locator('[data-milestone]');ar=a.bounding_box();mr=m.bounding_box();overlap=max(0,min(ar['y']+ar['height'],mr['y']+mr['height'])-max(ar['y'],mr['y']))
 assert a.evaluate("e=>getComputedStyle(e).visibility==='hidden'") or overlap==0, f'Lesson and milestone overlap by {overlap:.1f}px'
 p.wait_for_timeout(4200);p.screenshot(path=str(out/f'{label}_care.png'))
 assert p.locator('.lesson-note').is_visible(),'Tutorial did not return after celebration'
 assert p.locator('[data-biome="nursery"] [data-habitat-layer="vista"]').count()==1,'Nursery lacks a distinct distant vista and foreground habitat'
 for w,h in [(390,844),(360,640),(844,390),(768,1024),(1366,768),(1920,1080)]:
  p.set_viewport_size({'width':w,'height':h});assert p.evaluate('document.documentElement.scrollWidth<=innerWidth');assert p.locator('[data-biome=nursery]').count()==1;assert p.locator('.maux-creature').is_visible();assert all(a.bounding_box()['y']+a.bounding_box()['height']<=h+1 for a in p.locator('.maux-actions button').all());p.screenshot(path=str(out/f'{label}_{w}x{h}.png'))
 before=p.evaluate('JSON.stringify(state)');p.locator('.maux-rail [data-maux=details]').click();p.keyboard.press('Escape');assert p.evaluate('JSON.stringify(state)')==before
 assert not errors,errors;print(json.dumps({'six_viewports':True,'milestone_separation':True,'tutorial_restored':True,'read_only_details':True,'errors':errors}));b.close()
