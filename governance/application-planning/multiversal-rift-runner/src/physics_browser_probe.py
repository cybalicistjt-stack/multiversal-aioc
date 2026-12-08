from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); results=[]
 for w,h in [(390,844),(1280,720)]:
  ctx=b.new_context(viewport={'width':w,'height':h},has_touch=True,is_mobile=w<500);page=ctx.new_page();errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<meta name="viewport" content="width=device-width,initial-scale=1"><style>body{margin:0}#surface{position:relative;width:100vw;height:100vh}canvas{position:absolute;inset:0;width:100%;height:100%}canvas[hidden]{display:none}</style><div id="surface"><canvas id="a"></canvas><canvas id="b"></canvas></div>')
  for n in ['camera.cjs','engine.cjs','input.cjs']:page.add_script_tag(content=Path(n).read_text())
  page.evaluate('''() => {window.s=MRR.state();const a=document.querySelector('#a'),b=document.querySelector('#b');a.width=b.width=innerWidth;a.height=b.height=innerHeight;window.r=MRR.renderer(a,b);window.rig=MRRCamera.create();window.draw=()=>r.draw(MRR.scene(s),rig.update(MRR.runnerPose(s),0,a.width/a.height,{snap:true}));window.advance=n=>{for(let i=0;i<n;i++)MRR.step(s);draw()};window.reset=(bottom,height)=>{s=MRR.state();MRR.addObstacle(s,{id:'barrier',distance:3.2,lane:0,bottom,height,width:1.4,depth:.6});draw()};window.binding=MRRInput.bind(document.querySelector('#surface'),a=>MRR.command(s,a));window.reset(0,.65);}''')
  cdp=ctx.new_cdp_session(page);x=w//2;y=h//2
  def swipe(dy):
   cdp.send('Input.dispatchTouchEvent',{'type':'touchStart','touchPoints':[{'x':x,'y':y}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchMove','touchPoints':[{'x':x,'y':y+dy}]});cdp.send('Input.dispatchTouchEvent',{'type':'touchEnd','touchPoints':[]})
  swipe(-70);page.evaluate('advance(24)');assert page.evaluate('s.y>1 && MRR.scene(s).at(-1).center[1]>1.75');page.evaluate('advance(96)');assert page.evaluate('s.hit===null && s.y===0')
  page.evaluate('reset(.85,1)');swipe(70);page.evaluate('advance(30)');assert page.evaluate('s.hit===null && MRR.scene(s).at(-1).size[1]===.55');page.evaluate('advance(60)');assert page.evaluate('s.hit===null && MRR.scene(s).at(-1).size[1]===1.5')
  page.evaluate('reset(0,.65);advance(60)');assert page.evaluate('s.hit.id')=='barrier'
  page.evaluate('reset(0,.65)');page.locator('#surface').focus();page.keyboard.press('Space');page.evaluate('advance(24)');assert page.evaluate('s.y>1');assert not errors,errors
  results.append({'viewport':[w,h],'backend':page.evaluate('r.mode'),'swipe_jump':True,'swipe_slide':True,'collision':True,'keyboard_jump':True,'page_errors':errors});ctx.close()
 print(json.dumps(results));b.close()
