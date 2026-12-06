from pathlib import Path
root=Path(__file__).resolve().parent.parent
s=(root/'Multiversal_MBF_03B_Tester.html').read_text()
def rep(a,b):
 global s
 assert a in s,a[:100]
 s=s.replace(a,b,1)
rep("description:'Conduct extended observational research.'}];", """description:'Conduct extended observational research.'},
{id:'shadow_market',name:'Shadow market',domain:'Criminal',base:65,reward:100,duration:12000,initial:0,manager:'Underworld coordinator',managerCost:230,accent:'#E98BB4',description:'Resolve abstract fictional underworld assignments; heat must dissipate before payment.'},
{id:'shadow_network',name:'Shadow network',domain:'Criminal',base:280,reward:430,duration:24000,initial:0,manager:'Network director',managerCost:950,accent:'#E98BB4',description:'Manage fictional high-stakes contracts with mandatory recovery.'},
{id:'syndicate',name:'Syndicate headquarters',domain:'Criminal',base:920,reward:1650,duration:45000,initial:0,manager:'Syndicate steward',managerCost:3200,accent:'#E98BB4',description:'Run extended abstract assignments under the heat limit.'},
{id:'anomaly_station',name:'Anomaly station',domain:'Paranormal',base:80,reward:110,duration:13000,initial:0,manager:'Containment technician',managerCost:270,accent:'#B99CFF',description:'Study fictional anomalies and restore containment before collecting rewards.'},
{id:'anomaly_vault',name:'Containment vault',domain:'Paranormal',base:330,reward:500,duration:26000,initial:0,manager:'Containment supervisor',managerCost:1100,accent:'#B99CFF',description:'Contain larger anomalies and stabilize the research environment.'},
{id:'rift_center',name:'Rift research center',domain:'Paranormal',base:1100,reward:1900,duration:48000,initial:0,manager:'Rift director',managerCost:3700,accent:'#B99CFF',description:'Resolve extended fictional anomaly investigations.'}];""")
rep("'Mercenary','Exploration','Magic','Science'].includes", "'Mercenary','Exploration','Magic','Science','Criminal','Paranormal'].includes")
rep("!['Magic','Science'].includes(definitions[id].domain)));", "!['Magic','Science','Criminal','Paranormal'].includes(definitions[id].domain)));const v7Ids=Object.freeze(ids.filter(id=>!['Criminal','Paranormal'].includes(definitions[id].domain)));")
rep("science=d.domain==='Science';", "science=d.domain==='Science',criminal=d.domain==='Criminal',paranormal=d.domain==='Paranormal';")
rep("science?'General research':'Standard'", "science?'General research':criminal?'Standard assignment':paranormal?'Routine investigation':'Standard'")
rep(" return [d.id,Object.freeze(Object.fromEntries(items.map(x=>[x.id,Object.freeze(x)])))];", """ if(criminal||paranormal){items[0].pressure=criminal?60:55;items[0].active=Math.floor(d.duration*2/3);
 const make=(id,label,unlock,reward,duration,pressure,active)=>({id,label,unlock,reward:Math.floor(d.reward*reward),duration:Math.floor(d.duration*duration),pressure,active:Math.floor(d.duration*active)});
 if(criminal)items.push(make('low_heat','Low-heat assignment',5,.68,.8,30,.6),make('high_stakes','High-stakes assignment',15,1.85,1.7,95,.8));
 else items.push(make('guarded','Guarded investigation',5,.72,.9,25,.65),make('deep_scan','Deep anomaly scan',15,1.9,1.8,90,.7));}
 return [d.id,Object.freeze(Object.fromEntries(items.map(x=>[x.id,Object.freeze(x)])))];""")
rep("{...p,duration:p.duration*rateScale(id)}", "{...p,duration:p.duration*rateScale(id),...(p.active===undefined?{}:{active:p.active*rateScale(id)})}")
rep("function profile(s,id){return profiles[id][s.profiles[id]];}", """function profile(s,id){return profiles[id][s.profiles[id]];}
// Risk is derived from the immutable running job, never the currently selected next profile.
function hazard(s,id,now=s.now){const domain=definitions[id]?.domain;if(!['Criminal','Paranormal'].includes(domain))return null;const criminal=domain==='Criminal',j=s.jobs[id],p=j?profiles[id][j.profile]:profile(s,id);let pressure=0,phase='Ready',remaining=0;
 if(j&&now<j.ends){const elapsed=Math.max(0,now-j.start);if(elapsed<p.active){phase=criminal?'Assignment active':'Investigating';pressure=p.pressure*elapsed/p.active;remaining=p.active-elapsed;}else{phase=criminal?'Cooldown':'Stabilizing';pressure=p.pressure*Math.max(0,(j.ends-now)/(p.duration-p.active));remaining=j.ends-now;}}
 const rounded=Math.round(pressure);return {kind:criminal?'Heat':'Containment',value:criminal?rounded:100-rounded,phase,remaining,peak:p.pressure,recovery:p.duration-p.active};}
""")
rep("Science:['laboratory','institute','observatory']});", "Science:['laboratory','institute','observatory'],Criminal:['shadow_market','shadow_network','syndicate'],Paranormal:['anomaly_station','anomaly_vault','rift_center']});")
rep('v4Ids,v6Ids,profiles,legacyProfiles','v4Ids,v6Ids,v7Ids,profiles,legacyProfiles')
rep('tierOrder,unlockRequirement});})();','tierOrder,unlockRequirement,hazard});})();')
rep('version:7,savedAt:wall','version:8,savedAt:wall')
rep('![1,2,3,4,5,6,7].includes(v.version)','![1,2,3,4,5,6,7,8].includes(v.version)')
rep('v.version=7;}validate(v.state);return v;',"""v.version=7;}if(v.version===7){if(originalVersion===7){const s=v.state;if(!exact(s,['credits','earned','spent','levels','jobs','managers','now','ledger','profiles','legacyManagers'])||!['levels','jobs','managers','profiles','legacyManagers'].every(k=>exact(s[k],MBF.v7Ids)))fail('Invalid version 7 operation registry');const fresh=MBF.create();for(const id of MBF.v7Ids)for(const k of ['levels','jobs','managers','profiles','legacyManagers'])fresh[k][id]=s[k][id];v.state={...s,levels:fresh.levels,jobs:fresh.jobs,managers:fresh.managers,profiles:fresh.profiles,legacyManagers:fresh.legacyManagers};}v.version=8;}validate(v.state);return v;""")
rep('data-filter="Science" aria-pressed="false">Science</button>', 'data-filter="Science" aria-pressed="false">Science</button><button data-filter="Criminal" aria-pressed="false">Criminal</button><button data-filter="Paranormal" aria-pressed="false">Paranormal</button>')
rep("d.domain==='Science'?'Research branch':'Automation strategy'", "d.domain==='Science'?'Research branch':d.domain==='Criminal'?'Heat strategy':d.domain==='Paranormal'?'Containment strategy':'Automation strategy'")
s=s.replace("['Magic','Science'].includes(d.domain)?'5 and 15'", "['Magic','Science','Criminal','Paranormal'].includes(d.domain)?'5 and 15'")
rep('Changes apply to future jobs.</p></div>`:', 'Changes apply to future jobs.</p></div>`:')
rep('<div class="muted" data-part="milestone"', '''${['Criminal','Paranormal'].includes(d.domain)?`<section class="hazard-box" aria-label="${d.domain==='Criminal'?'Heat':'Containment'} status"><div class="statusline"><strong data-part="hazard-name"></strong><span data-part="hazard-phase"></span></div><progress data-part="hazard-meter" max="100" value="0" aria-label="${d.domain==='Criminal'?'Heat':'Containment reserve'}"></progress><p class="muted" data-part="hazard-help"></p></section>`:''}<div class="muted" data-part="milestone"''')
rep("part('duration').textContent=(p.duration/1000)+'s';", """const h=MBF.hazard(s,id,now);if(h){part('hazard-name').textContent=h.kind+' · '+h.value+'%';part('hazard-phase').textContent=h.phase+(h.remaining?' · '+(h.remaining/1000).toFixed(1)+'s':'');part('hazard-meter').value=h.value;part('hazard-help').textContent=(h.kind==='Heat'?'Peak heat '+p.pressure+'%':'Minimum reserve '+(100-p.pressure)+'%')+' · '+((p.duration-p.active)/1000).toFixed(1)+'s recovery for next cycle. Payment only after recovery.';}part('duration').textContent=(p.duration/1000)+'s';""")
rep("d.domain==='Science'?'Research active':'Running'", "d.domain==='Science'?'Research active':h?h.phase:'Running'")
rep("d.domain==='Science'?'Begin research':'Start job'", "d.domain==='Science'?'Begin research':d.domain==='Criminal'?'Start assignment':d.domain==='Paranormal'?'Investigate anomaly':'Start job'")
rep('Multiversal_MBF_Save_v7.json','Multiversal_MBF_Save_v8.json')
s=s.replace('MBF-03B</title>','MBF-03C</title>').replace('MBF · 03B<br>','MBF · 03C<br>').replace('03B / 40 cycles','03C / 40 cycles').replace('Mercenary, exploration, magic and science','Mercenary, exploration, magic, science, criminal and paranormal').replace('Older version 1–6 saves','Older version 1–7 saves')
rep('</head>', '<style>.hazard-box{padding:.65rem;border:1px solid var(--edge);border-radius:.6rem;background:var(--panel);min-width:0}.hazard-box progress{width:100%;height:12px;accent-color:var(--accent)}.hazard-box p{margin:.25rem 0 0;overflow-wrap:anywhere}.hazard-box .statusline{flex-wrap:wrap;gap:.35rem}.hazard-box .statusline span{overflow-wrap:anywhere}</style></head>')
(root/'Multiversal_MBF_03C_Tester.html').write_text(s)
