from pathlib import Path
import hashlib,sys
base=Path(sys.argv[1]);out=Path(sys.argv[2]);raw=base.read_bytes();assert hashlib.sha256(raw).hexdigest()=='66f6e67b068cac463aba7dc6663d99d324f5caeeb2ff0a698a0848acdddbbb03';s=raw.decode()
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a));s=s.replace(a,b)
links={
'Commerce':[('Transportation','Distribution network'),('Political','Civic partnerships')],
'Mining':[('Technology','Survey instrumentation'),('Mercenary','Site protection')],
'Transportation':[('Commerce','Trade demand'),('Manufacturing','Fleet supply')],
'Agriculture':[('Science','Cultivation research'),('Creature Husbandry','Animal-assisted farming')],
'Manufacturing':[('Mining','Material network'),('Technology','Industrial tooling')],
'Technology':[('Science','Research transfer'),('Manufacturing','Component supply')],
'Mercenary':[('Settlement','Contract network'),('Technology','Field equipment')],
'Exploration':[('Transportation','Expedition logistics'),('Mercenary','Expedition support')],
'Magic':[('Science','Experimental methods'),('Paranormal','Anomaly knowledge')],
'Science':[('Exploration','Field observations'),('Technology','Research instruments')],
'Criminal':[('Commerce','Fictional underworld demand'),('Entertainment','Fictional nightlife contacts')],
'Paranormal':[('Magic','Arcane expertise'),('Criminal','Fictional rumor network')],
'Political':[('Settlement','Civic institutions'),('Entertainment','Public engagement')],
'Settlement':[('Agriculture','Food supply'),('Political','Civic partnerships')],
'Entertainment':[('Commerce','Sponsorship network'),('Magic','Spectacle expertise')],
'Creature Husbandry':[('Agriculture','Feed network'),('Exploration','Habitat knowledge')]}
import json
catalog=json.dumps({k:[dict(source=a,label=b) for a,b in v] for k,v in links.items()},separators=(',',':'))
code='''const synergyLinks=Object.freeze(Object.fromEntries(Object.entries(CATALOG).map(([d,ls])=>[d,Object.freeze(ls.map(Object.freeze))])));
const synergyCap=2000;
function synergy(s,id){const d=definitions[id]?.domain;if(!d)return {bps:0,rawBps:0,links:[]};const links=synergyLinks[d].map(link=>{const units=tierOrder[link.source].reduce((sum,k)=>sum+s.levels[k],0),bps=units>=50?1500:units>=25?1000:units>=10?500:0;return {...link,units,bps,next:units<10?10:units<25?25:units<50?50:null};});const rawBps=links.reduce((sum,l)=>sum+l.bps,0);return {links,rawBps,bps:Math.min(synergyCap,rawBps)};}
function rewardWithSynergy(base,bps){return Number(BigInt(base)*BigInt(10000+bps)/10000n);}
// Ownership is monotonic and changes only after advance. Historic job snapshots may be lower than current support.
function validSynergySnapshot(s,id,bps){if(!Number.isInteger(bps)||bps<0||bps>synergyCap)return false;const [a,b]=synergy(s,id).links;return [0,500,1000,1500].some(x=>x<=a.bps&&[0,500,1000,1500].some(y=>y<=b.bps&&Math.min(synergyCap,x+y)===bps));}
function payout(s,id,n=s.levels[id]){return rewardWithSynergy(profile(s,id).reward*n*multiplier(n),synergy(s,id).bps);}'''.replace('CATALOG',catalog)
rep('function payout(s,id,n=s.levels[id]){return profile(s,id).reward*n*multiplier(n);}',code)
rep('multiplier:multiplier(s.levels[id]),economy:3};return true;}','multiplier:multiplier(s.levels[id]),economy:4,synergyBps:synergy(s,id).bps};return true;}')
rep('multiplier:multiplier(s.levels[id]),count,accepted:0','multiplier:multiplier(s.levels[id]),synergyBps:synergy(s,id).bps,count,accepted:0')
rep('multiplier:x.multiplier,economy:3};','multiplier:x.multiplier,economy:4,synergyBps:x.synergyBps};')
rep('milestoneLevels,multiplier,payout,invested','milestoneLevels,multiplier,payout,synergy,synergyLinks,synergyCap,rewardWithSynergy,validSynergySnapshot,invested')
rep("!exact(j,['start','ends','reward','profile','units','multiplier','economy'])","!exact(j,['start','ends','reward','profile','units','multiplier','economy',...(j.economy===4?['synergyBps']:[])])")
rep('![1,2,3].includes(j.economy)||(!MBF.v9Ids.includes(id)&&j.economy!==3)','![1,2,3,4].includes(j.economy)||(!MBF.v9Ids.includes(id)&&j.economy<3)')
rep('j.reward!==p.reward*j.units*j.multiplier','(j.economy===4?(!MBF.validSynergySnapshot(s,id,j.synergyBps)||j.reward!==MBF.rewardWithSynergy(p.reward*j.units*j.multiplier,j.synergyBps)):j.reward!==p.reward*j.units*j.multiplier)')
rep("version:12,savedAt:wall","version:13,savedAt:wall")
rep('10,11,12].includes(v.version)','10,11,12,13].includes(v.version)')
rep('v.version=12;}validate(v.state);return v;','v.version=12;}if(v.version===12){if(!object(v.state)||!object(v.state.jobs)||Object.values(v.state.jobs).some(j=>j!==null&&j?.economy===4))fail(\'Invalid v12 pending job\');v.version=13;}validate(v.state);return v;')
rep('Multiversal_MBF_Save_v12.json','Multiversal_MBF_Save_v13.json')
s=s.replace('04C','04D')
rep('Build eight independent pathways. Twenty-six businesses, missions and expeditions, one treasury.','Build sixteen independent pathways. 128 businesses, missions and expeditions, one treasury. Optional enterprise synergies reward diversification.')
rep('Expand into eight independent pathways','Expand into sixteen independent pathways')
rep('In development · 128 activities across all 16 pathways','Playable · 128 activities and optional cross-enterprise synergies')
rep('<span id="roster-summary" class="muted" aria-live="polite"></span></div>','<span id="roster-summary" class="muted" aria-live="polite"></span></div><details class="panel synergy-panel" id="synergy-panel"><summary><strong>Cross-enterprise synergies</strong> <span id="synergy-summary" class="muted"></span></summary><p class="muted">Optional income bonuses only. Each supporting pathway grants +5% at 10 owned units, +10% at 25 and +15% at 50. Two links per pathway; combined bonus capped at +20%. No unlock, purchase, upkeep, or transfer requirement. Running jobs retain their quoted reward. Fractional credits round down.</p><label for="synergy-domain">Inspect pathway</label><select id="synergy-domain"></select><div id="synergy-links"></div></details>')
s=s.replace('</style>','''
.synergy-panel{margin-block:12px;overflow-wrap:anywhere}.synergy-panel summary{cursor:pointer;min-height:44px;display:flex;flex-wrap:wrap;align-items:center;gap:8px}.synergy-panel select{max-width:100%;min-height:44px;margin:8px 0}.synergy-link{padding:10px 0;border-top:1px solid var(--edge);display:grid;gap:4px}.synergy-bonus{font-weight:700;color:var(--text,#edf4ff);overflow-wrap:anywhere}.synergy-panel[open] summary{margin-bottom:8px}.synergy-note{margin:4px 0 8px;overflow-wrap:anywhere}
</style>''',1)
rep('<strong class="money" data-part="payout"></strong></div>','<strong class="money" data-part="payout"></strong><small class="muted" data-part="synergy"></small></div>')
rep("let view='empire',lastEvent=null,mode=1,filter='All',fullRoster=false;","""let view='empire',lastEvent=null,mode=1,filter='All',fullRoster=false;
const sySelect=q('#synergy-domain');for(const d of Object.keys(MBF.tierOrder)){const opt=document.createElement('option');opt.value=d;opt.textContent=d;sySelect.append(opt);}let synergyKey='';function renderSynergy(){const domain=sySelect.value,x=MBF.synergy(s,MBF.tierOrder[domain][0]),active=Object.keys(MBF.tierOrder).filter(d=>MBF.synergy(s,MBF.tierOrder[d][0]).bps>0).length;const summary=active+' / 16 pathways have a bonus';if(q('#synergy-summary').textContent!==summary)q('#synergy-summary').textContent=summary;const key=JSON.stringify(x);if(synergyKey===key)return;synergyKey=key;const box=q('#synergy-links');box.replaceChildren();const head=document.createElement('p');head.className='synergy-bonus';head.textContent=domain+' · +'+x.bps/100+'% income'+(x.rawBps>x.bps?' (cap applied)':'');box.append(head);for(const l of x.links){const row=document.createElement('div');row.className='synergy-link';const a=document.createElement('strong'),b=document.createElement('span');a.textContent=l.source+' → '+domain+' · '+l.label;b.textContent=l.units+' units · +'+l.bps/100+'%'+(l.next===null?' · maximum support':' · next at '+l.next+' units');row.append(a,b);box.append(row);}}sySelect.addEventListener('change',()=>{synergyKey='';renderSynergy();});""")
rep('MBF.advance(s,now);reveal();','MBF.advance(s,now);reveal();renderSynergy();')
rep("part('payout').textContent=cr(MBF.payout(s,id));","part('payout').textContent=cr(MBF.payout(s,id));const syn=MBF.synergy(s,id);part('synergy').textContent='Optional synergy +'+syn.bps/100+'%'+(syn.rawBps>syn.bps?' (capped)':'');")
out.write_text(s,encoding='utf-8');print(out,len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
