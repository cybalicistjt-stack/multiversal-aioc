from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);results=[]
 for w,h in [(320,568),(390,844),(1280,720)]:
  ctx=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=w<500);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0;min-height:180vh}#surface{display:block;width:100%;height:70vh}</style><canvas id="surface"></canvas><input id="outside">')
  for n in ['camera.cjs','engine.cjs','input.cjs']: page.add_script_tag(content=Path(n).read_text())
  page.evaluate('''() => {window.s=MRR.state();window.actions=[];window.active=true;window.surface=document.querySelector('#surface');window.binding=MRRInput.bind(surface,a=>{actions.push(a);MRR.command(s,a)},{enabled:()=>active});window.advance=()=>{for(let i=0;i<60;i++)MRR.step(s);};}''')
  cdp=ctx.new_cdp_session(page); x=w//2;y=120
  def swipe(dx,dy):
   cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x+dx,'y':y+dy}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  swipe(65,0);page.evaluate('advance()');assert page.evaluate('s.x')==2.3
  swipe(-65,0);page.evaluate('advance()');assert page.evaluate('s.x')==0
  swipe(0,-65);swipe(0,65);assert page.evaluate('actions')==['right','left','jump','slide']
  page.keyboard.down('ArrowLeft');page.keyboard.down('ArrowLeft');page.keyboard.up('ArrowLeft');page.evaluate('advance()');assert page.evaluate('s.x')==-2.3 and page.evaluate('actions.length')==5
  assert page.evaluate('getComputedStyle(surface).touchAction')=='none';assert page.evaluate('scrollY')==0
  assert page.evaluate("!surface.dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true}))")
  assert page.evaluate("document.querySelector('#outside').dispatchEvent(new MouseEvent('contextmenu',{bubbles:true,cancelable:true}))")
  cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchCancel','touchPoints':[]});swipe(65,0);page.evaluate('advance()');assert page.evaluate('s.x')==0 and page.evaluate('actions.length')==6
  page.evaluate('active=false;binding.cancel()');swipe(65,0);assert page.evaluate('actions.length')==6
  page.evaluate('active=true;binding.dispose()');assert page.evaluate('getComputedStyle(surface).touchAction')=='auto';assert page.evaluate('!surface.hasAttribute("tabindex")');assert not errors,errors
  results.append({'viewport':[w,h],'real_CDP_touch':True,'keyboard_repeat_suppressed':True,'contextmenu_event_prevented':True,'cancel_and_recover':True,'disabled_and_dispose':True,'scrollY':0,'page_errors':errors});ctx.close()
 print(json.dumps(results));b.close()
