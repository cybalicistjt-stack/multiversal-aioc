from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);ctx=b.new_context(viewport={'width':390,'height':844},offline=True);p=ctx.new_page();p.set_default_timeout(5000);errors=[];p.on('pageerror',lambda e:errors.append(str(e)));p.set_content(Path(sys.argv[1]).read_text());p.evaluate('state=XBIO.newGame(42);render()');p.locator('[data-maux=archive]').click()
 original=p.evaluate('JSON.stringify(state)'); valid=p.evaluate('XBIO.writeSave(XBIO.newGame(123))').encode();bad=b'{invalid'
 def choose(name,buf):p.locator('#save-file').set_input_files({'name':name,'mimeType':'application/json','buffer':buf})
 choose('valid.json',valid);p.locator('[data-action=apply-import]').wait_for(state='visible')
 # Only the asynchronous file read is delayed; selection, parser, and actual UI are production code.
 p.evaluate('''()=>{const native=File.prototype.text;window.delayedReads={};File.prototype.text=function(){if(!this.name.startsWith('slow'))return native.call(this);return new Promise((resolve,reject)=>{window.delayedReads[this.name]=()=>native.call(this).then(resolve,reject)})}}''')
 choose('slow-invalid.json',bad);assert p.locator('[data-action=apply-import]').count()==0,'Old validated save still available for replacement during a different file read'
 assert 'Reading' in p.locator('#status').inner_text();choose('valid-new.json',valid);p.locator('[data-action=apply-import]').wait_for(state='visible');p.evaluate("delayedReads['slow-invalid.json']()");p.wait_for_timeout(200);assert p.locator('[data-action=apply-import]').is_visible(),'Older delayed read overwrote newer validated choice';assert p.evaluate('JSON.stringify(state)')==original
 p.locator('[data-action=cancel-import]').click();assert p.locator('[data-action=apply-import]').count()==0;assert p.evaluate('document.activeElement.id')=='save-file';assert 'cancel' in p.locator('#status').inner_text().lower()
 choose('slow-valid.json',valid);p.locator('[data-maux=back]').click();p.evaluate("delayedReads['slow-valid.json']()");p.wait_for_timeout(200);p.locator('[data-maux=menu]').click();p.locator('[data-action="tab:archive"]').click();assert p.locator('[data-action=apply-import]').count()==0,'Abandoned file selection reopened a stale preview';assert p.evaluate('JSON.stringify(state)')==original
 choose('invalid.json',bad);p.wait_for_function("document.querySelector('#status').textContent==='Cannot parse this save.'");assert p.locator('[data-action=apply-import]').count()==0
 choose('valid-final.json',valid);p.locator('[data-action=apply-import]').wait_for(state='visible');p.once('dialog',lambda d:d.accept());p.locator('[data-action=apply-import]').click();assert p.evaluate('state.seed')==123;assert not errors,errors
 print(json.dumps({'old_preview_invalidated':True,'latest_selection_wins':True,'cancel_focus':True,'abandoned_read_discarded':True,'valid_import':True,'page_errors':errors}));b.close()
