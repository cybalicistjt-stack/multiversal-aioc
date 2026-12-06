from pathlib import Path
import hashlib,re
root=Path(__file__).resolve().parent
p=root.parent/'Multiversal_MBF_01A_Tester.html'
assert hashlib.sha256(p.read_bytes()).hexdigest()=='45ceb8105a581890cad5e8172f6d98b8c46823d40e8654e63e0166e4d9cc8c5f'
s=p.read_text();s=re.sub(r'(<script id="engine">)[\s\S]*?(</script>)',lambda m:m[1]+'\n'+(root/'engine.js').read_text()+m[2],s,count=1)
def sub(a,b):
 global s
 assert a in s,a
 s=s.replace(a,b)
sub('01A','01B');sub('Two small enterprises. One shared treasury. A universe of possibility.','Grow commerce and mining. Four independent operations, one treasury.')
sub('Run both at once. Reinvest your earnings.','Run owned operations together. Reinvest your earnings.')
sub('0 / 2','0 / 4');sub('Buy a unit to increase future job rewards.','Choose a purchase quantity, then buy units to increase future job rewards. Unlock new operations by buying their first unit.')
sub('Start the market stall and mineral prospecting simultaneously. Each produces credits at the end of its cycle. Invest credits in more units to earn more next time. Start each cycle manually in this version.','Start market stall and mineral prospecting simultaneously. Expand into trade outposts and frontier quarries by purchasing their first unit. Choose ×1, ×10, ×100 or Max; fixed batches are all-or-nothing. Prices rise by 15% per purchase, rounded up to whole credits. Income/sec estimates assume continuous manual restarts; managers arrive in 01C.')
sub('<div id="overviewCards" class="grid"></div>','<div class="buybar" data-buybar></div><div id="overviewCards" class="grid"></div>')
sub('<div id="operationCards" class="grid"></div>','<div class="buybar" data-buybar></div><div class="filters" aria-label="Filter enterprises"><button data-filter="All" aria-pressed="true">All</button><button data-filter="Commerce" aria-pressed="false">Commerce</button><button data-filter="Mining" aria-pressed="false">Mining</button></div><div id="operationCards" class="grid"></div>')
sub('</style>','''
.buybar{display:flex;gap:.45rem;flex-wrap:wrap;align-items:center;margin:0 0 1rem;padding:.65rem;background:var(--indigo);border:1px solid var(--edge);border-radius:10px}.buybar button,.filters button{min-width:44px}.buybar button[aria-pressed=true],.filters button[aria-pressed=true]{border:2px solid var(--violet);background:var(--nebula)}.buybar .eyebrow{margin-right:.4rem}.filters{display:flex;gap:.5rem;flex-wrap:wrap;margin-bottom:1rem}.op-head{align-items:start}.details{grid-template-columns:repeat(2,minmax(0,1fr))}.operation[data-owned="false"]{border-style:dashed}.controls button{min-width:0}.estimate{font-size:.82rem;color:var(--secondary)}.rate{font-size:1rem}.buybar button{flex:1 1 auto}@media(max-width:360px){.buybar .eyebrow{width:100%}.buybar button{padding:.4rem .55rem}}
</style>''')
sub("let view='empire',lastEvent=s.ledger[0];","let view='empire',lastEvent=s.ledger[0],mode=1,filter='All';")
sub('${icons[id]}','${icons[d.domain.toLowerCase()]}')
sub('<strong>${d.duration/1000}s</strong></div></div>','<strong>${d.duration/1000}s</strong></div><div><span class="eyebrow">Potential CR/sec</span><strong data-part="rate"></strong></div><div><span class="eyebrow">Next unit price</span><strong data-part="price"></strong></div></div>')
sub("q('#overviewCards').innerHTML=",'''for(const bar of all('[data-buybar]'))bar.innerHTML='<span class="eyebrow">Purchase quantity</span>'+[1,10,100,'max'].map(n=>`<button data-mode="${n}" aria-pressed="${n===1}">${n==='max'?'Max':'×'+n}</button>`).join('');q('#overviewCards').innerHTML=''')
sub("length+' / 2'","length+' / '+MBF.ids.length")
sub('price=MBF.cost(s,id),n=s.levels[id]','price=MBF.cost(s,id),n=s.levels[id],quote=MBF.quote(s,id,mode)')
sub("part('level').textContent=n+' '+(n===1?'unit':'units');","el.dataset.owned=String(n>0);part('level').textContent=n===0?'Not owned':n+' '+(n===1?'unit':'units');part('rate').textContent=fmt(Math.round(d.reward*n*100000/d.duration)/100)+' CR/s';part('price').textContent=Number.isFinite(price)?cr(price):'Limit';")
sub("job?'Running · '+cr(job.reward):'Ready to start'","job?'Running · '+cr(job.reward):n===0?'Purchase to unlock':'Ready to start'")
sub("start.disabled=!!job;start.textContent=job?'Working…':'Start job';buy.disabled=s.credits<price||n>=MBF.maxLevel;buy.textContent='Buy +1 · '+cr(price);buy.setAttribute('aria-label','Buy one '+d.name+' unit for '+cr(price));part('afford').textContent=n>=MBF.maxLevel?'Prototype unit limit reached':s.credits>=price?'Affordable · increases future payout':'Need '+cr(price-s.credits)+' more';", "start.disabled=!!job||n===0;start.textContent=job?'Working…':n===0?'Locked':'Start job';buy.disabled=!quote.affordable;buy.textContent=quote.quantity?'Buy +'+quote.quantity+' · '+cr(quote.total):mode==='max'?'Max · none affordable':'Batch unavailable';buy.setAttribute('aria-label',quote.quantity?'Buy '+quote.quantity+' '+d.name+' units for '+cr(quote.total):d.name+' purchase unavailable');part('afford').textContent=quote.quantity===0?'No units available at this quantity':quote.affordable?'Affordable · future payout '+cr(d.reward*(n+quote.quantity)):quote.total>s.credits?'Need '+cr(quote.total-s.credits)+' more':'Credit accounting limit reached';")
sub("if(b.dataset.view){navigate(b.dataset.view);return;}","if(b.dataset.mode){mode=b.dataset.mode==='max'?'max':Number(b.dataset.mode);for(const btn of all('[data-mode]'))btn.setAttribute('aria-pressed',String(btn.dataset.mode===String(mode)));render();return;}if(b.dataset.filter){filter=b.dataset.filter;for(const btn of all('[data-filter]'))btn.setAttribute('aria-pressed',String(btn.dataset.filter===filter));for(const el of all('#operationCards [data-operation]'))el.hidden=filter!=='All'&&MBF.definitions[el.dataset.operation].domain!==filter;return;}if(b.dataset.view){navigate(b.dataset.view);return;}")
sub('MBF.buy(s,id,clock())','MBF.buy(s,id,clock(),mode)')
(root.parent/'Multiversal_MBF_01B_Tester.html').write_text(s)
