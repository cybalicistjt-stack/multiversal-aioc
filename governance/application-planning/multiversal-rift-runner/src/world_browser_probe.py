from pathlib import Path
from playwright.sync_api import sync_playwright
import json
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);results=[]
 for w,h in [(390,844),(1280,720)]:
  page=b.new_page(viewport={'width':w,'height':h});errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
  page.set_content('<canvas id="a"></canvas><canvas id="b"></canvas>')
  for name in ['camera.cjs','engine.cjs']:page.add_script_tag(content=Path(name).read_text())
  r=page.evaluate('''() => {const a=document.querySelector('#a'),b=document.querySelector('#b');a.width=b.width=innerWidth;a.height=b.height=innerHeight;const r=MRR.renderer(a,b),rig=MRRCamera.create(),s=MRR.state(123);const samples=[];let last=null;for(const d of [0,15.99,16,16.01,1000,1e8]){s.distance=d;const before=JSON.stringify(s),scene=MRR.scene(s);r.draw(scene,rig.update(MRR.runnerPose(s),0,a.width/a.height,{snap:true}));let pixels;if(r.mode==='webgl2'){const gl=a.getContext('webgl2');pixels=new Uint8Array(a.width*a.height*4);gl.readPixels(0,0,a.width,a.height,gl.RGBA,gl.UNSIGNED_BYTE,pixels)}else pixels=b.getContext('2d').getImageData(0,0,b.width,b.height).data;let nonbackground=0,changes=0;for(let i=0;i<pixels.length;i+=4){if(pixels[i+1]>40)nonbackground++;if(last&&(last[i]!==pixels[i]||last[i+1]!==pixels[i+1]||last[i+2]!==pixels[i+2]))changes++;}last=pixels;samples.push({d,count:scene.length,chunks:MRR.worldWindow(s.worldSeed,d).length,nonbackground,changes,stateUnchanged:before===JSON.stringify(s)});}return {mode:r.mode,samples};}''')
  assert all(s['nonbackground']>100 and s['count']<512 and s['chunks']<=7 and s['stateUnchanged'] for s in r['samples']),r
  assert r['samples'][-1]['changes']>100 and not errors,(r,errors)
  results.append({'viewport':[w,h],**r,'page_errors':errors});page.close()
 print(json.dumps(results));b.close()
