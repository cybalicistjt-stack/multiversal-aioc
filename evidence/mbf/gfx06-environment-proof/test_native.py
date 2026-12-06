from pathlib import Path
import hashlib,base64,io,re,json,shutil
from PIL import Image
from playwright.sync_api import sync_playwright,expect
R=Path(__file__).resolve().parent
rec=json.loads((R/'local_receipt.json').read_text())
path=R/rec['lab']['filename']; text=path.read_text()
assert hashlib.sha256(path.read_bytes()).hexdigest()==rec['lab']['sha256']
assert hashlib.sha256((R/'Multiversal_MBF_01D_Tester.html').read_bytes()).hexdigest()==rec['baseline']['sha256']
lookup={}
for a in rec['assets']:
    h=a['derivative_sha256']
    found=re.findall(r'--mbf-blob-'+h+r':url\("data:image/webp;base64,([A-Za-z0-9+/=]+)"\);',text)
    assert len(found)==1,a['id']
    raw=base64.b64decode(found[0],validate=True)
    assert len(raw)==a['raw_bytes'] and hashlib.sha256(raw).hexdigest()==h
    assert Image.open(io.BytesIO(raw)).size==tuple(a['size'])
    lookup[a['scene'],a['variant']]=a['size']
assert sum(a['raw_bytes'] for a in rec['assets'])==122816
assert rec['embedded_css_bytes']<=rec['budget']
report={'sha256':rec['lab']['sha256'],'file_origin':True,'checks':[]}
with sync_playwright() as p:
    exe=next((x for n in ('google-chrome','google-chrome-stable','chromium','chromium-browser') if (x:=shutil.which(n))),None)
    assert exe
    b=p.chromium.launch(executable_path=exe,args=['--no-sandbox'])
    report['browser']=b.version
    for w,h in [(1440,900),(768,1024),(390,844),(320,780)]:
        c=b.new_context(viewport={'width':w,'height':h},offline=True,reduced_motion='reduce')
        page=c.new_page();req=[];err=[]
        page.on('request',lambda x:req.append(x.url));page.on('pageerror',lambda x:err.append(str(x)))
        page.goto(path.as_uri(),wait_until='load');assert page.url==path.as_uri()
        hero=page.locator('.hero');sizes=[]
        for scene in ('capital','commerce','archive'):
            btn=page.locator(f'button[data-scene={scene}]');btn.focus();page.keyboard.press('Enter')
            expect(btn).to_have_attribute('aria-pressed','true');expect(hero).to_have_attribute('data-scene',scene)
            sz=hero.evaluate("""async e=>{let bg=getComputedStyle(e,'::before').backgroundImage;let i=new Image();i.src=bg.slice(5,-2);await i.decode();return [i.naturalWidth,i.naturalHeight]}""")
            assert sz==lookup[scene,'mobile' if w<=600 else 'desktop'];sizes.append(sz)
            assert hero.locator('.hero-copy').evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(11, 16, 32)'
            if w in (1440,390):page.screenshot(path=str(R/f'GFX06_{scene}_{w}.png'),full_page=True)
        for mode in ('quiet','contrast','rich'):
            btn=page.locator(f'button[data-mode={mode}]');btn.focus();page.keyboard.press('Enter')
            expect(btn).to_have_attribute('aria-pressed','true')
            assert hero.evaluate("(e)=>getComputedStyle(e,'::before').display")==('block' if mode=='rich' else 'none')
            assert page.evaluate('document.documentElement.scrollWidth')==w
            assert page.evaluate("()=>[...document.querySelectorAll('button')].every(e=>e.getBoundingClientRect().height>=44)")
            page.evaluate('document.documentElement.style.fontSize="200%"')
            dims=page.evaluate("()=>({font:getComputedStyle(document.body).fontSize,scroll:document.documentElement.scrollWidth})")
            assert dims=={'font':'32px','scroll':w},(w,mode,dims)
            page.evaluate('document.documentElement.style.fontSize=""')
        hero.evaluate("e=>{e.style.setProperty('--scene-desktop','none');e.style.setProperty('--scene-mobile','none')}")
        assert hero.evaluate("e=>getComputedStyle(e,'::before').backgroundImage")=='none'
        expect(hero.locator('h2')).to_have_text('Knowledge beyond worlds')
        assert hero.evaluate('(e)=>getComputedStyle(e).backgroundColor')=='rgb(11, 16, 32)'
        assert req==[path.as_uri()] and not err,(req,err)
        report['checks'].append({'viewport':[w,h],'responsive_decodes':sizes,'keyboard_selection':'PASS','opaque_text_plate':'PASS','modes_200_percent':'PASS','missing_asset_fallback':'PASS','external_requests':0,'page_errors':0})
        c.close()
    b.close()
report['result']='PASS'
(R/'browser_receipt.json').write_text(json.dumps(report,indent=2)+'\n')
print(json.dumps(report,indent=2))
