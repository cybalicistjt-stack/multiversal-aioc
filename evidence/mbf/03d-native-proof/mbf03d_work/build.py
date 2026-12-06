from pathlib import Path
root=Path(__file__).resolve().parent.parent
s=(root/'Multiversal_MBF_03C_Tester.html').read_text()
def rep(a,b):
 global s
 assert a in s,a[:100]
 s=s.replace(a,b,1)
rep('const profiles=Object.freeze(Object.fromEntries(ids.map(id=>','const economy2Profiles=Object.freeze(Object.fromEntries(ids.map(id=>')
rep('const milestoneLevels=Object.freeze([25,50,100]);','''// Preserve pre-calibration terms for saved economy-2 jobs. Future jobs use economy 3.
const profiles=Object.freeze(Object.fromEntries(ids.map(id=>{const old=economy2Profiles[id],base=old.standard,entries=Object.entries(old).map(([k,p],i)=>{if(!i)return [k,p];const duration=i===1?Math.min(p.duration,Math.floor(base.duration*.8)):Math.max(p.duration,Math.ceil(base.duration*1.5));const cap=i===1?105:115;const ceiling=Math.floor(base.reward*duration*cap/(base.duration*100));const reward=i===1?Math.max(1,Math.min(p.reward,base.reward-1,ceiling)):Math.max(base.reward+1,Math.min(p.reward,ceiling));const active=p.active===undefined?{}:{active:Math.max(1,Math.min(duration-1,Math.floor(duration*p.active/p.duration)))};return [k,Object.freeze({...p,duration,reward,...active})];});return [id,Object.freeze(Object.fromEntries(entries))];})));
function jobProfile(id,j){return (j.economy===1?legacyProfiles:j.economy===2?economy2Profiles:profiles)[id][j.profile];}
const milestoneLevels=Object.freeze([25,50,100]);''')
rep('p=j?profiles[id][j.profile]:profile(s,id)','p=j?jobProfile(id,j):profile(s,id)')
s=s.replace('economy:2};','economy:3};')
rep('v7Ids,profiles,legacyProfiles,legacyMultiplier','v7Ids,profiles,legacyProfiles,economy2Profiles,jobProfile,legacyMultiplier')
rep('const p=j.economy===1?MBF.legacyProfiles[id][j.profile]:MBF.profiles[id][j.profile];if(![1,2].includes(j.economy)','const p=MBF.jobProfile(id,j);if(![1,2,3].includes(j.economy)')
rep('version:8,savedAt:wall','version:9,savedAt:wall');rep('![1,2,3,4,5,6,7,8].includes(v.version)','![1,2,3,4,5,6,7,8,9].includes(v.version)');rep('v.version=8;}validate(v.state);return v;','v.version=8;}if(v.version===8)v.version=9;validate(v.state);return v;')
# Show next-profile per-unit return without replacing the actual payout or rate.
rep('Changes apply to future jobs.</p>','Changes apply to future jobs. Compare payout and cycle duration; faster cycles pay less per completion, longer cycles pay more.</p>')
s=s.replace('Multiversal_MBF_Save_v8.json','Multiversal_MBF_Save_v9.json').replace('MBF-03C</title>','MBF-03D</title>').replace('MBF · 03C<br>','MBF · 03D<br>').replace('03C / 40 cycles','03D / 40 cycles').replace('Older version 1–7 saves','Older version 1–8 saves')
# Local operating time prevents shared-credit shortcuts, without inter-industry dependency.
rep("function create(){return {legacyManagers:","const tenureLimits=Object.freeze([0,600000,1800000,5400000]);const tenureCap=5400000;function create(){return {operatingMs:Object.fromEntries(ids.map(id=>[id,0])),legacyManagers:")
rep("const prior=path[i-1],units=25*i;return s.levels[prior]>=units?null:{prior,units};", "const prior=path[i-1],units=25*i,requiredMs=tenureLimits[i],remainingMs=Math.max(0,requiredMs-s.operatingMs[prior]);return s.levels[prior]>=units&&!remainingMs?null:{prior,units,requiredMs,remainingMs};")
rep("reward:job.reward,count:1,automatic:false}","reward:job.reward,count:1,automatic:false,operatingMs:jobProfile(id,job).duration}")
rep("reward:finished*x.reward,count:finished,automatic:true}","reward:finished*x.reward,count:finished,automatic:true,operatingMs:Math.min(tenureCap,finished*x.duration)}")
rep("for(const e of completed){s.credits+=e.reward;", "for(const e of completed){s.operatingMs[e.id]=Math.min(tenureCap,s.operatingMs[e.id]+e.operatingMs);s.credits+=e.reward;")
rep("tierOrder,unlockRequirement,hazard});", "tierOrder,tenureLimits,tenureCap,unlockRequirement,hazard});")
rep("'ledger','profiles','legacyManagers'])||!['credits'", "'ledger','profiles','legacyManagers','operatingMs'])||!['credits'")
rep("if(!['levels','jobs','managers','profiles','legacyManagers'].every(k=>exact(s[k],MBF.ids)))", "if(!['levels','jobs','managers','profiles','legacyManagers','operatingMs'].every(k=>exact(s[k],MBF.ids))||MBF.ids.some(id=>!integer(s.operatingMs[id],0,MBF.tenureCap)||(!s.levels[id]&&s.operatingMs[id])))")
# Fresh registry migrations may have inherited an operatingMs field through create, but old schemas never have one.
rep("if(v.version===8)v.version=9;validate(v.state);return v;", """if(v.version===8){const s=v.state;if(!exact(s,['credits','earned','spent','levels','jobs','managers','now','ledger','profiles','legacyManagers']))fail('Invalid pre-tenure save');s.operatingMs=Object.fromEntries(MBF.ids.map(id=>[id,0]));for(const path of Object.values(MBF.tierOrder))for(let i=1;i<path.length;i++)if(s.levels[path[i-1]]>=25*i)s.operatingMs[path[i-1]]=MBF.tenureLimits[i];v.version=9;}validate(v.state);return v;""")
rep("'Unlock at '+gate.units+' '+MBF.definitions[gate.prior].name+' units'", "'Unlock at '+gate.units+' '+MBF.definitions[gate.prior].name+' units and '+Math.ceil(gate.requiredMs/60000)+' min completed production'+(gate.remainingMs?' · '+Math.ceil(gate.remainingMs/60000)+' min remaining':' · time met')")
rep("part('profile-help').textContent=job?", "part('profile-help').textContent=job?")
# Existing guide text is dynamic; add the gate summary to the operation status rather than a new view.
(root/'Multiversal_MBF_03D_Tester.html').write_text(s)
