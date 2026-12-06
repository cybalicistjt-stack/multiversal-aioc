from pathlib import Path
import hashlib,re
r=Path(__file__).resolve().parent
base=r.parent/'Multiversal_MBF_01B_Tester.html'
assert hashlib.sha256(base.read_bytes()).hexdigest()=='257ca958f5f9b7cb3af5ef4ef5095ba49a26152319605c216f7063e4f26e776e'
s=base.read_text();s=re.sub(r'(<script id="engine">)[\s\S]*?(</script>)',lambda m:m[1]+'\n'+(r/'engine.js').read_text()+m[2],s,count=1)
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('01B','01C')
sub('Manual production · independently timed','Manual and managed production · independently timed')
sub('Run owned operations together. Reinvest your earnings.','Run operations together. Hire managers to keep production moving.')
sub('A job already in progress retains its original payout.','A job already in progress retains its original payout. Hire a manager for an owned operation to restart jobs automatically. Pause automation to finish the current job without restarting.')
sub('Income/sec estimates assume continuous manual restarts; managers arrive in 01C.','Hire an operation’s manager once to start and repeat its jobs automatically. Pause or resume at any time. Purchases affect the next cycle, not an in-flight payout. Managers continue when navigating or returning to a throttled tab in the same session.')
sub('Automation, saves and offline earnings are upcoming, not simulated here.','Managers are active in this session. Persistent saves and earnings while the game is closed arrive in 01D.')
sub('Current stage · manual production now available','Current stage · managers and manual production available')
sub('<strong id="units">2</strong></div></div></div>','<strong id="units">2</strong></div><div class="stat"><div class="eyebrow">Managers active</div><strong id="managerCount">0 / 4</strong></div></div></div>')
sub('</style>','''
.manager-panel{display:grid;gap:.55rem;background:var(--indigo);border:1px solid var(--edge);border-radius:10px;padding:.7rem;min-width:0}.manager-head{display:flex;align-items:start;justify-content:space-between;gap:.5rem;flex-wrap:wrap}.manager-head strong{overflow-wrap:anywhere}.manager-panel button{min-width:44px;min-height:44px;width:100%;white-space:normal}.manager-panel[data-enabled="true"]{border-color:var(--emerald)}.manager-panel .tag{white-space:normal}.manager-panel .manager-hint{font-size:.8rem;color:var(--secondary)}.manager-panel[data-enabled="true"] [data-part="manager-state"]{color:var(--emerald)}.stats{grid-template-columns:repeat(auto-fit,minmax(min(100%,115px),1fr))}.manager-panel [data-action="manager"]{border-color:var(--violet)}
</style>''')
sub('<div class="muted" data-part="afford" style="font-size:.8rem"></div></article>','''<div class="muted" data-part="afford" style="font-size:.8rem"></div><div class="manager-panel" data-part="manager-panel" data-enabled="false"><div class="manager-head"><div><span class="eyebrow">Operation manager</span><br><strong>${d.manager}</strong></div><span class="tag" data-part="manager-state">Not hired</span></div><div class="manager-hint" data-part="manager-hint"></div><button data-action="manager" data-id="${id}">Hire manager</button></div></article>''')
sub("q('#units').textContent=Object.values(s.levels).reduce((a,b)=>a+b,0);","q('#units').textContent=Object.values(s.levels).reduce((a,b)=>a+b,0);q('#managerCount').textContent=MBF.ids.filter(id=>s.managers[id].enabled).length+' / '+MBF.ids.length;")
sub('quote=MBF.quote(s,id,mode),part=','quote=MBF.quote(s,id,mode),manager=MBF.managerQuote(s,id),part=')
sub("part('remaining').textContent=job?(Math.max(0,job.ends-now)/1000).toFixed(1)+'s left':'Manual cycle';","part('remaining').textContent=job?(Math.max(0,job.ends-now)/1000).toFixed(1)+'s left':manager.enabled?'Auto · awaiting capacity':'Manual cycle';")
sub("start.textContent=job?'Working…':n===0?'Locked':'Start job';","start.textContent=job?manager.enabled?'Auto running…':'Working…':n===0?'Locked':'Start job';")
sub("'Credit accounting limit reached';}if(lastEvent", """'Credit accounting limit reached';const mb=el.querySelector('[data-action="manager"]');part('manager-panel').dataset.enabled=String(manager.enabled);part('manager-state').textContent=manager.enabled?(job?'Auto active':'Auto · limit'):manager.hired?'Paused':'Not hired';mb.disabled=!manager.hired&&!manager.affordable;mb.textContent=manager.hired?(manager.enabled?'Pause automation':'Resume automation'):'Hire · '+cr(manager.cost);mb.setAttribute('aria-label',manager.hired?(manager.enabled?'Pause ':'Resume ')+d.name+' automation':'Hire '+d.manager+' for '+cr(manager.cost));part('manager-hint').textContent=manager.enabled?'Repeats jobs automatically. Pause finishes the current job.':manager.hired?'No extra hiring cost to resume.':!manager.owned?'Purchase an operation unit first.':manager.affordable?'One-time hire · starts continuous production.':s.credits<manager.cost?'Need '+cr(manager.cost-s.credits)+' more to hire.':'Credit accounting limit reached';}if(lastEvent""")
sub("const id=b.dataset.id,ok=b.dataset.action==='start'?MBF.start(s,id,clock()):MBF.buy(s,id,clock(),mode);","const id=b.dataset.id,act=b.dataset.action,ok=act==='start'?MBF.start(s,id,clock()):act==='buy'?MBF.buy(s,id,clock(),mode):act==='manager'?(s.managers[id].hired?MBF.setAutomation(s,id,!s.managers[id].enabled,clock()):MBF.hire(s,id,clock())):false;")
sub('render();}});q(\'#quiet\')',"if(ok&&act==='manager')q('#announce').textContent=MBF.definitions[id].manager+(s.managers[id].enabled?' automation enabled':' automation paused');render();}});q('#quiet')")
(r.parent/'Multiversal_MBF_01C_Tester.html').write_text(s)
