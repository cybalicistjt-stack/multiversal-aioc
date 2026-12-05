from pathlib import Path
import hashlib,json,shutil,sys
from playwright.sync_api import sync_playwright,expect
root=Path(__file__).resolve().parent
html=root/'Multiversal_SES_01B_Tester.html'
sha=hashlib.sha256(html.read_bytes()).hexdigest()
assert sha=='3ae4bfd987a760cc7705cc77fc064c04370cf39429471e7dc87e90bdd7e4da02' and html.stat().st_size==12972
checks=[]
def check(name,cond):
    assert cond,name
    checks.append(name)
with sync_playwright() as p:
    exe=shutil.which('google-chrome') or shutil.which('chromium')
    assert exe
    browser=p.chromium.launch(executable_path=exe,headless=True)
    ctx=browser.new_context(offline=True,accept_downloads=True,viewport={'width':1280,'height':900})
    page=ctx.new_page(); errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url))
    page.goto(html.as_uri())
    check('file origin',page.url.startswith('file:'))
    check('home visible',page.locator('#view-home').is_visible() and not page.locator('#view-source').is_visible() and not page.locator('#view-plan').is_visible())
    check('01B title',page.title().endswith('01B'))
    check('home current',page.locator('#nav-home').get_attribute('aria-current')=='page')
    check('unimplemented controls disabled',page.get_by_role('button',name='New scenario').is_disabled() and page.get_by_role('button',name='Run experiment').is_disabled())
    page.locator('#nav-source').focus();page.keyboard.press('Enter')
    check('keyboard opens audit',page.locator('#view-source').is_visible() and not page.locator('#view-home').is_visible())
    check('focus on audit heading',page.evaluate('document.activeElement.id')=='heading-source')
    check('audit current',page.locator('#nav-source').get_attribute('aria-current')=='page' and page.locator('#nav-home').get_attribute('aria-current') is None)
    check('initial extraction blocked',page.locator('#decision').inner_text()=='Extraction blocked' and page.locator('#status').inner_text()=='Not verified')
    data=b'<script>throw new Error("must not execute")</script>';digest=hashlib.sha256(data).hexdigest()
    page.locator('#baseline').set_input_files({'name':'test.html','mimeType':'text/html','buffer':data});expect(page.locator('#status')).to_have_text('Mismatch')
    check('byte count',page.locator('#observedBytes').inner_text()==str(len(data)))
    check('actual SHA-256',page.locator('#observedHash').inner_text()==digest)
    page.locator('#nav-plan').click();check('roadmap visible exclusively',page.locator('#view-plan').is_visible() and not page.locator('#view-source').is_visible())
    check('roadmap heading focus',page.evaluate('document.activeElement.id')=='heading-plan')
    page.locator('#nav-home').click();page.locator('#home-audit').click();check('home shortcut preserves audit',page.locator('#observedHash').inner_text()==digest and page.locator('#status').inner_text()=='Mismatch')
    with page.expect_download() as d:page.locator('#export').click()
    receipt=json.loads(Path(d.value.path()).read_text());check('receipt original format and hash',receipt['cycle']=='SES-DEV-01A' and receipt['observed']['sha256']==digest and receipt['verification']=='MISMATCH');check('receipt no reuse',receipt['extractionAllowed'] is False and receipt['importedItems']==0 and data.decode() not in json.dumps(receipt))
    page.locator('#reset').click();check('reset',page.locator('#observedHash').inner_text()=='—' and page.locator('#status').inner_text()=='Not verified')
    expected='09eddfa68e2ce7a09137a1a50f013fff67bb78296d72b94b2248e55eab9d54d5'
    check('matched identity not rights',page.evaluate('(x)=>SES01A.classify(31014251,x).verification==="MATCH"&&!SES01A.classify(31014251,x).extractionAllowed',expected))
    check('wrong size mismatch',page.evaluate('(x)=>SES01A.classify(31014250,x).verification==="MISMATCH"',expected))
    for w in (390,320):
        page.set_viewport_size({'width':w,'height':844})
        for view in ('home','source','plan'):
            page.locator('#nav-'+view).click();check(f'{w}px {view} reflow',page.evaluate('document.documentElement.scrollWidth<=innerWidth'))
    check('no HTTP requests',not [u for u in requests if u.startswith(('http:','https:'))]);check('no page errors',not errors)
    version=browser.version;browser.close()
result={'passed':len(checks),'checks':checks,'browser':version,'origin':'file://','offline':True,'sha256':sha,'bytes':html.stat().st_size,'physicalDevice':'NOT_RUN','AT':'NOT_RUN','actualD30':'NOT_ACQUIRED'}
(root/'BROWSER.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
