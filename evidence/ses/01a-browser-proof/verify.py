from pathlib import Path
import base64,gzip,hashlib,json,shutil,subprocess
from playwright.sync_api import sync_playwright,expect
ROOT=Path(__file__).resolve().parent
HTML=ROOT/'Multiversal_SES_01A_Tester.html'
HTML.write_bytes(gzip.decompress(base64.b64decode((ROOT/'exact-html.gz.b64').read_text())))
digest=hashlib.sha256(HTML.read_bytes()).hexdigest()
assert digest=='c4c8b0bd20902ee4012afacd94ec18a0e2d5a634606aa0dc899c996ef26b386b' and HTML.stat().st_size==8447
EXPECTED='09eddfa68e2ce7a09137a1a50f013fff67bb78296d72b94b2248e55eab9d54d5'
checks=[]
def check(name,cond):
    assert cond,name
    checks.append(name)
with sync_playwright() as p:
    executable=shutil.which('google-chrome') or shutil.which('chromium')
    assert executable,'No installed Chromium browser'
    browser=p.chromium.launch(executable_path=executable,headless=True)
    ctx=browser.new_context(offline=True,accept_downloads=True,viewport={'width':1280,'height':900})
    page=ctx.new_page(); errors=[]; requests=[]
    page.on('pageerror',lambda e: errors.append(str(e)))
    page.on('request',lambda r: requests.append(r.url))
    page.goto(HTML.as_uri())
    check('initial extraction explicitly blocked',page.locator('#decision').inner_text()=='Extraction blocked')
    check('initial source not verified',page.locator('#status').inner_text()=='Not verified')
    payload=b'<!doctype html><script>throw new Error("must not execute")</script>'
    page.locator('#baseline').set_input_files({'name':'test.html','mimeType':'text/html','buffer':payload})
    expect(page.locator('#status')).to_have_text('Mismatch',timeout=15000)
    check('hash mismatch blocks extraction',page.locator('#decision').inner_text()=='Extraction blocked')
    check('actual byte count',page.locator('#observedBytes').inner_text()==str(len(payload)))
    check('SHA-256 actual selected bytes',page.locator('#observedHash').inner_text()==hashlib.sha256(payload).hexdigest())
    check('expected baseline pinned',page.locator('#expectedHash').inner_text()==EXPECTED)
    with page.expect_download() as dl: page.locator('#export').click()
    receipt=json.loads(Path(dl.value.path()).read_text())
    check('receipt accurately represents mismatch',receipt['verification']=='MISMATCH' and receipt['observed']['sha256']==hashlib.sha256(payload).hexdigest())
    check('receipt blocks all reuse',receipt['extractionAllowed'] is False and receipt['importedItems']==0)
    check('receipt no raw payload',payload.decode() not in json.dumps(receipt))
    page.locator('#reset').click()
    check('reset clears observed source',page.locator('#status').inner_text()=='Not verified' and page.locator('#observedHash').inner_text()=='—')
    check('no source execution or runtime errors',not errors)
    check('offline no HTTP requests',not [u for u in requests if u.startswith(('http:','https:'))])
    page.set_viewport_size({'width':390,'height':844})
    check('mobile-width no horizontal overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'))
    check('file-origin navigation',page.url.startswith('file:'))
    check('matching digest still rights-blocked',page.evaluate('(x)=>SES01A.classify(31014251,x).extractionAllowed===false && SES01A.classify(31014251,x).verification==="MATCH"',EXPECTED))
    check('matching hash wrong size blocks',page.evaluate('(x)=>SES01A.classify(31014250,x).verification==="MISMATCH"',EXPECTED))
    version=browser.version
    browser.close()
result={'checks':checks,'passed':len(checks),'browser':version,'origin':'file://','offline':True,'physicalDevice':'NOT_RUN','sourceBytes':'NOT_ACQUIRED','matchedFileCase':'decision-function test only','sha256':digest,'bytes':HTML.stat().st_size}
(ROOT/'BROWSER_RESULT.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps(result,indent=2))
