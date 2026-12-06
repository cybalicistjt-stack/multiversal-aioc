from pathlib import Path
import re,json,math
root=Path(__file__).resolve().parent.parent
s=(root/'Multiversal_MBF_04B_Tester.html').read_text()
def rep(a,b):
 global s
 assert a in s,a[:150]
 s=s.replace(a,b,1)
roster={
'Commerce':['Regional trading house','Interrealm bazaar','Trade consortium','Commercial nexus'],
'Mining':['Ore refinery','Subsurface mining complex','Asteroid extraction hub','Deep-reality resource nexus'],
'Transportation':['Regional logistics hub','Intercontinental transit depot','Orbital shipping line','Interrealm transport network','Transliminal freight nexus'],
'Agriculture':['Greenhouse complex','Regional agricultural cooperative','Climate-controlled agriplex','Orbital cultivation habitat','Interrealm food network'],
'Manufacturing':['Precision fabrication plant','Modular factory complex','Automated industrial district','Orbital manufacturing yard','Interrealm industrial nexus'],
'Technology':['Electronics fabrication lab','Network services hub','Robotics development center','Distributed computation grid','Interrealm technology nexus'],
'Mercenary':['Expeditionary protection unit','Regional security command','Specialist response force','Interrealm contract command','Multireality protection consortium'],
'Exploration':['Frontier mapping bureau','Survey flotilla','Deep frontier expedition','Reality survey station','Transliminal exploration nexus'],
'Magic':['Enchantment guild','Arcane research workshop','Grand ritual chamber','Interrealm enchantment academy','Arcane commission nexus'],
'Science':['Experimental complex','Advanced research campus','Orbital research station','Reality science observatory','Interrealm scientific consortium'],
'Criminal':['Shadow brokerage','Underground exchange','Shadow collective','Interrealm syndicate network','Hidden market nexus'],
'Paranormal':['Anomaly monitoring complex','Containment research campus','Interrealm stabilization station','Deep anomaly observatory','Reality containment nexus'],
'Political':['Civic administration center','Regional diplomatic forum','Interrealm civic congress','Federated diplomatic network','Multireality civic assembly'],
'Settlement':['Regional town center','Urban infrastructure district','Metropolitan development authority','Interrealm settlement network','Multireality civic habitat'],
'Entertainment':['Regional concert hall','Performance production studio','Grand exhibition complex','Interrealm festival network','Multireality entertainment nexus'],
'Creature Husbandry':['Habitat training center','Regional care conservatory','Creature rehabilitation campus','Interrealm habitat reserve','Multireality sanctuary network']}
# Parse the reviewed original rows; generate explicit fixed definitions in the output.
m=re.search(r'const tierOrder=Object.freeze\((\{.*?\})\);',s);assert m
original=m.group(1)
paths={k:re.findall(r"'([^']+)'",v) for k,v in re.findall(r"(?:'([^']+)'|([A-Za-z]+)):\[([^\]]+)\]",original) for k in []} if False else {}
for a,b,c in re.findall(r"(?:'([^']+)'|([A-Za-z]+)):\[([^\]]+)\]",original):paths[a or b]=re.findall(r"'([^']+)'",c)
assert len(paths)==16
rows=[]; registry=[]
for d, names in roster.items():
 prior=paths[d][-1]; pattern=r"\{id:'"+prior+r"',name:'[^']+',domain:'[^']+',base:(\d+),reward:(\d+),duration:(\d+),initial:0,manager:'[^']+',managerCost:(\d+),accent:'([^']+)'"
 match=re.search(pattern,s); assert match,prior
 base,reward,duration,manager=map(int,match.groups()[:4]);accent=match[5]
 for name in names:
  tier=len(paths[d])+1;id='exp_'+d.lower().replace(' ','_')+'_'+str(tier)
  base=math.ceil(base*2.3/10)*10;reward=math.ceil(reward*2.8);duration=math.ceil(duration*1.35/1000)*1000;manager=math.ceil(manager*2.3/10)*10
  row=dict(id=id,name=name,domain=d,base=base,reward=reward,duration=duration,initial=0,manager=name+' steward',managerCost=manager,accent=accent,description=f'Advanced {d.lower()} operation, tier {tier} of 8. Develop its predecessor to unlock.')
  rows.append(row);paths[d].append(id);registry.append({**row,'tier':tier,'prior':prior,'actual_cycle_ms':duration*3,'actual_manager_cost':manager*6});prior=id
assert len(rows)==78 and all(len(v)==8 for v in paths.values())
# Existing rows are an exact prefix; old save registries must never include added rows.
rep("description:'Operate a large fictional creature sanctuary and training program.'}];", "description:'Operate a large fictional creature sanctuary and training program.'},\n"+',\n'.join(json.dumps(r,ensure_ascii=False,separators=(',',':')) for r in rows)+'];')
rep('const v4Ids=Object.freeze(ids.filter', 'const v11Ids=Object.freeze(ids.filter(id=>!id.startsWith(\'exp_\')));const v4Ids=Object.freeze(v11Ids.filter')
for key in ('v6Ids','v7Ids','v9Ids','v10Ids'):rep(f'{key}=Object.freeze(ids.filter',f'{key}=Object.freeze(v11Ids.filter')
rep('const tenureLimits=Object.freeze([0,600000,1800000,5400000]);const tenureCap=5400000;', 'const tenureLimits=Object.freeze([0,600000,1800000,5400000,10800000,21600000,43200000,86400000]);const tierUnits=Object.freeze([0,25,50,75,75,100,100,125]);const tenureCap=86400000;')
rep('const tierOrder=Object.freeze('+original+');','const tierOrder=Object.freeze('+json.dumps(paths,separators=(',',':'))+');')
rep('units=25*i,requiredMs=tenureLimits[i]', 'units=tierUnits[i],requiredMs=tenureLimits[i]')
rep('v9Ids,v10Ids,profiles','v9Ids,v10Ids,v11Ids,profiles')
rep('tierOrder,tenureLimits,tenureCap','tierOrder,tenureLimits,tierUnits,tenureCap')
rep('version:11,savedAt:wall','version:12,savedAt:wall')
rep('![1,2,3,4,5,6,7,8,9,10,11].includes(v.version)','![1,2,3,4,5,6,7,8,9,10,11,12].includes(v.version)')
# Only pre-existing v8 operations/eligibility get grandfathered, not new expansion tiers.
rep('for(let i=1;i<path.length;i++)if(s.levels[path[i-1]]>=25*i)', 'for(let i=1;i<Math.min(path.length,4);i++)if(MBF.v9Ids.includes(path[i])&&s.levels[path[i-1]]>=25*i)')
rep('v.version=11;}validate(v.state);return v;', "v.version=11;}if(v.version===11){if(originalVersion===11){const s=v.state,keys=['levels','jobs','managers','profiles','legacyManagers','operatingMs'];if(!exact(s,['credits','earned','spent','now','ledger',...keys])||!keys.every(k=>exact(s[k],MBF.v11Ids)))fail('Invalid version 11 operation registry');const fresh=MBF.create();for(const id of MBF.v11Ids)for(const k of keys)fresh[k][id]=s[k][id];v.state={...s,...Object.fromEntries(keys.map(k=>[k,fresh[k]]))};}v.version=12;}validate(v.state);return v;")
# Increased size limit supports 128 active jobs; keep an explicit bounded input.
s=s.replace('65536','131072')
# Progressive disclosure: Empire shows owned operations. Enterprises shows owned and next unowned per path; explicit full roster toggle.
rep('<div id="operationCards" class="grid"></div>', '<div class="roster-tools" role="group" aria-label="Roster visibility"><button id="roster-toggle" aria-pressed="false">Show full roster</button><span id="roster-summary" class="muted" aria-live="polite"></span></div><div id="operationCards" class="grid"></div>')
rep('let view=\'empire\',lastEvent=null,mode=1,filter=\'All\';','let view=\'empire\',lastEvent=null,mode=1,filter=\'All\',fullRoster=false;')
rep('function render(){const now=clock();MBF.advance(s,now);', '''function reveal(){const next=new Set(Object.values(MBF.tierOrder).map(path=>path.find(id=>!s.levels[id])).filter(Boolean));let count=0;for(const el of all('#overviewCards [data-operation]'))el.hidden=!s.levels[el.dataset.operation];for(const el of all('#operationCards [data-operation]')){const id=el.dataset.operation,d=MBF.definitions[id];el.hidden=(filter!=='All'&&d.domain!==filter)||(!fullRoster&&!s.levels[id]&&!next.has(id));if(!el.hidden)count++;}const total=filter==='All'?MBF.ids.length:MBF.tierOrder[filter].length;const msg=count+' / '+total+' operations shown · '+(fullRoster?'Full roster':'Owned + next expansion');if(q('#roster-summary').textContent!==msg)q('#roster-summary').textContent=msg;}function render(){const now=clock();MBF.advance(s,now);reveal();''')
rep("for(const el of all('[data-operation]')){const id=el.dataset.operation", "for(const el of all('#view-'+view+' [data-operation]:not([hidden])')){const id=el.dataset.operation")
rep("for(const el of all('#operationCards [data-operation]'))el.hidden=filter!=='All'&&MBF.definitions[el.dataset.operation].domain!==filter;return;", "render();return;")
rep("if(b.dataset.view){navigate(b.dataset.view);return;}", "if(b.id==='roster-toggle'){fullRoster=!fullRoster;b.setAttribute('aria-pressed',String(fullRoster));b.textContent=fullRoster?'Show next expansions only':'Show full roster';render();return;}if(b.dataset.view){navigate(b.dataset.view);return;}")
rep('In development · All 16 initial pathways; roster expansion next','In development · 128 activities across all 16 pathways')
# Correct old stale copy, keep existing visual layers and original emblems.
s=s.replace('Milestone payouts: 10 units ×2 · 25 units ×3 · 50 units ×4','Milestone payouts: 25 units ×2 · 50 units ×3 · 100 units ×4').replace('MBF-04B</title>','MBF-04C</title>').replace('MBF · 04B<br>','MBF · 04C<br>').replace('04B / 40 cycles','04C / 40 cycles').replace('Older version 1–10 saves','Older version 1–11 saves').replace('Multiversal_MBF_Save_v11.json','Multiversal_MBF_Save_v12.json')
rep('</head>','<style>.roster-tools{display:flex;align-items:center;flex-wrap:wrap;gap:.6rem;margin:.75rem 0}.roster-tools button{min-height:44px}.operation[hidden]{display:none!important}</style></head>')
(root/'Multiversal_MBF_04C_Tester.html').write_text(s)
(root/'mbf04c_work'/'roster.json').write_text(json.dumps({'paths':paths,'added':registry,'tier_units':[0,25,50,75,75,100,100,125],'tier_production_minutes':[0,10,30,90,180,360,720,1440]},indent=2))
