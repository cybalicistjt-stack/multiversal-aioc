from pathlib import Path
import hashlib
root=Path(__file__).resolve().parent.parent
src=root/'Multiversal_MBF_02A_Tester.html'
s=src.read_text()
assert hashlib.sha256(src.read_bytes()).hexdigest()=='271336c28fc6469f86904c6a38acb38765eaef71afecd876683ff422ea2c6bc5'
def rep(a,b):
 global s
 assert s.count(a)==1,(a[:120],s.count(a))
 s=s.replace(a,b,1)
rep("description:'Coordinate cargo transfers and regional deliveries.'}];", """description:'Coordinate cargo transfers and regional deliveries.'},
{id:'crystal',name:'Crystal mine',domain:'Mining',base:260,reward:110,duration:7000,initial:0,manager:'Crystal works supervisor',managerCost:900,accent:'#00E0A6',description:'Extract valuable crystals from mineral-bearing rock.'},
{id:'shaft',name:'Deep shaft',domain:'Mining',base:520,reward:220,duration:9000,initial:0,manager:'Shaft superintendent',managerCost:1800,accent:'#00E0A6',description:'Reach deeper deposits with engineered shafts.'},
{id:'garden',name:'Garden plot',domain:'Agriculture',base:20,reward:10,duration:3000,initial:0,manager:'Garden keeper',managerCost:80,accent:'#A3D86B',description:'Grow and sell fresh produce in small plots.'},
{id:'farm',name:'Field farm',domain:'Agriculture',base:85,reward:42,duration:6000,initial:0,manager:'Field overseer',managerCost:310,accent:'#A3D86B',description:'Cultivate staple crops across productive fields.'},
{id:'orchard',name:'Orchard estate',domain:'Agriculture',base:230,reward:110,duration:8500,initial:0,manager:'Orchard steward',managerCost:820,accent:'#A3D86B',description:'Manage longer-growing fruit and perennial crops.'}];""")
rep("const legacyIds=Object.freeze(['commerce','mining','outpost','quarry']);", "const legacyIds=Object.freeze(['commerce','mining','outpost','quarry']),v2Ids=Object.freeze([...legacyIds,'brokerage','exchange','courier','freight','terminal']);")
rep("const trade=d.domain==='Commerce',transport=d.domain==='Transportation';", "const trade=d.domain==='Commerce',transport=d.domain==='Transportation',mining=d.domain==='Mining',agriculture=d.domain==='Agriculture';")
rep("transport?'Standard route':'Standard',unlock:0", "transport?'Standard route':mining?'Common deposit':agriculture?'Regular harvest':'Standard',unlock:0")
rep(" return [d.id,Object.freeze(Object.fromEntries(items.map(x=>[x.id,Object.freeze(x)])))];", """ if(mining)items.push({id:'surface',label:'Surface deposit',unlock:3,reward:Math.max(1,Math.floor(d.reward*3/5)),duration:Math.floor(d.duration/2)},{id:'deep',label:'Deep deposit',unlock:6,reward:Math.floor(d.reward*7/4),duration:Math.min(10000,Math.floor(d.duration*3/2))});
 if(agriculture)items.push({id:'early',label:'Early harvest',unlock:3,reward:Math.max(1,Math.floor(d.reward*7/10)),duration:Math.floor(d.duration*3/5)},{id:'bountiful',label:'Bountiful harvest',unlock:6,reward:Math.floor(d.reward*8/5),duration:Math.min(10000,Math.floor(d.duration*7/5))});
 return [d.id,Object.freeze(Object.fromEntries(items.map(x=>[x.id,Object.freeze(x)])))];""")
rep('definitions,ids,legacyIds,profiles,profile,selectProfile', 'definitions,ids,legacyIds,v2Ids,profiles,profile,selectProfile')
rep("version:2,savedAt:wall,state:s", "version:3,savedAt:wall,state:s")
rep('![1,2].includes(v.version)', '![1,2,3].includes(v.version)')
rep("v.version=2;}validate(v.state);return v;", """v.version=3;}else if(v.version===2){const s=v.state;if(!exact(s,['credits','earned','spent','levels','jobs','managers','now','ledger','profiles'])||!['levels','jobs','managers','profiles'].every(k=>exact(s[k],MBF.v2Ids)))fail('Invalid version 2 operation registry');const fresh=MBF.create();for(const id of MBF.v2Ids){if(MBF.definitions[id].domain==='Mining'&&(s.profiles[id]!=='standard'||(s.jobs[id]!==null&&s.jobs[id]?.profile!=='standard')))fail('Invalid version 2 mining profile');for(const k of ['levels','jobs','managers','profiles'])fresh[k][id]=s[k][id];}v.state={...s,levels:fresh.levels,jobs:fresh.jobs,managers:fresh.managers,profiles:fresh.profiles};v.version=3;}validate(v.state);return v;""")
rep('Invalid trade or route profile','Invalid production profile')
rep('Multiversal_MBF_Save_v2.json','Multiversal_MBF_Save_v3.json')
rep("d.domain==='Commerce'?'Trade opportunity':'Route choice'", "d.domain==='Commerce'?'Trade opportunity':d.domain==='Transportation'?'Route choice':d.domain==='Mining'?'Deposit choice':'Harvest choice'")
rep('In development · Commerce and transportation available','In development · Commerce, mining, transportation and agriculture available')
rep('Expand commerce, mining and transportation. Nine independent operations, one treasury.','Expand commerce, mining, transportation and agriculture. Fourteen independent operations, one treasury.')
rep('Commerce & transportation · local saves and portable backups.','Mining & agriculture · local saves and portable backups.')
rep('Trade opportunities and route choices unlock at 3 and 6 units; changes affect future jobs only.','Trade opportunities, route choices, deposit choices and harvest choices unlock at 3 and 6 units; changes affect future jobs only.')
rep('<button data-filter="Transportation" aria-pressed="false">Transportation</button>','<button data-filter="Transportation" aria-pressed="false">Transportation</button><button data-filter="Agriculture" aria-pressed="false">Agriculture</button>')
rep('Expand into trade outposts, frontier quarries, brokerage, exchange halls and transportation by purchasing their first unit. Trade and route profiles offer different payouts and cycle durations. Older version 1 saves migrate on import; export a fresh portable backup.','Expand into commerce, transportation, mineral extraction and agriculture by purchasing an operation’s first unit. Trade, route, deposit and harvest profiles offer different payouts and cycle durations. Older version 1 and 2 saves migrate on import; export a fresh portable backup.')
rep('02A / 40 cycles','02B / 40 cycles')
rep('MBF · GFX-08','MBF · 02B')
rep('<title>Multiversal: Beyond Fortune · MBF-02A</title>','<title>Multiversal: Beyond Fortune · MBF-02B</title>') if '<title>Multiversal: Beyond Fortune · MBF-02A</title>' in s else None
# Initial markup is replaced immediately by the existing engine render. Keep it accurate even before JS starts.
for id in ['active','managerCount']:
 rep(f'id="{id}">0 / 4',f'id="{id}">0 / 14') if f'id="{id}">0 / 4' in s else None
out=root/'Multiversal_MBF_02B_Tester.html';out.write_text(s);print(out, len(out.read_bytes()), hashlib.sha256(out.read_bytes()).hexdigest())
