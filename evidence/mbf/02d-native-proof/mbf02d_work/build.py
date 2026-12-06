from pathlib import Path
import hashlib,re
root=Path(__file__).resolve().parent.parent
src=root/'Multiversal_MBF_02C_Tester.html'
assert hashlib.sha256(src.read_bytes()).hexdigest()=='e2cd44ad5648094ef5d7282af4cc5dcbcb850c033225d7775421b35b54633c69'
s=src.read_text()
def rep(a,b,count=1):
 global s
 assert s.count(a)==count,(a[:90],s.count(a),count)
 s=s.replace(a,b)
rep('function profile(s,id){','''const milestoneLevels=Object.freeze([10,25,50]);
function multiplier(n){return n>=50?4:n>=25?3:n>=10?2:1;}
function payout(s,id,n=s.levels[id]){return profile(s,id).reward*n*multiplier(n);}
function invested(s){let total=0n;for(const id of ids){const count=index(s,id);if(!Number.isInteger(count)||count<0||count>prices[id].length)return null;for(let i=0;i<count;i++)total+=BigInt(prices[id][i]);if(s.managers[id].hired)total+=BigInt(definitions[id].managerCost);}return total;}
function profile(s,id){''')
rep('const d=profile(s,id),reward=d.reward*s.levels[id];','const d=profile(s,id),reward=payout(s,id);')
rep('reward,profile:d.id};','reward,profile:d.id,units:s.levels[id],multiplier:multiplier(s.levels[id])};')
rep('reward:p.reward*s.levels[id],profile:p.id,count','reward:payout(s,id),profile:p.id,units:s.levels[id],multiplier:multiplier(s.levels[id]),count')
rep('reward:x.reward,profile:x.profile};','reward:x.reward,profile:x.profile,units:x.units,multiplier:x.multiplier};')
rep('profiles,profile,selectProfile,maxLevel','profiles,profile,selectProfile,milestoneLevels,multiplier,payout,invested,maxLevel')
rep("!exact(j,['start','ends','reward','profile'])","!exact(j,['start','ends','reward','profile','units','multiplier'])")
rep('!integer(j.reward,p.reward*Math.max(1,p.unlock),p.reward*n)||j.reward%p.reward','!integer(j.units,Math.max(1,p.unlock),n)||!integer(j.multiplier,1,4)||!(j.multiplier===1||j.multiplier===MBF.multiplier(j.units))||!integer(j.reward,1)||j.reward!==p.reward*j.units*j.multiplier')
rep('if(BigInt(s.credits)+pending>','if(MBF.invested(s)!==BigInt(s.spent))fail(\'Invalid purchase history\');\n  if(BigInt(s.credits)+pending>')
rep("version:4,savedAt:wall","version:5,savedAt:wall")
rep('![1,2,3,4].includes(v.version)','![1,2,3,4,5].includes(v.version)')
rep('v.version=4;}validate(v.state);return v;', '''v.version=4;}if(v.version===4){const s=v.state;if(!object(s)||!exact(s.jobs,MBF.ids))fail('Invalid old pending jobs');for(const id of MBF.ids){const j=s.jobs[id];if(j===null)continue;if(!exact(j,['start','ends','reward','profile'])||!Object.hasOwn(MBF.profiles[id],j.profile))fail('Invalid legacy pending job');const p=MBF.profiles[id][j.profile];s.jobs[id]={...j,units:j.reward/p.reward,multiplier:1};}v.version=5;}validate(v.state);return v;''')
rep('MBF_Save_v4.json','MBF_Save_v5.json')
rep('Manufacturing & technology · local saves and portable backups.','Milestone upgrades · calibrated core economy · portable backups.')
rep('Older version 1, 2 and 3 saves migrate on import','Older version 1–4 saves migrate on import')
rep('Purchases affect the next cycle, not an in-flight payout.','Purchases and milestone bonuses affect the next cycle, not an in-flight payout. Milestones at 10, 25 and 50 units increase future payout to ×2, ×3 and ×4.')
rep('<div class="section-head"><div><h2>Your enterprises</h2>','<div class="panel" id="session-guide"><h3>Next steps</h3><p id="session-tip" class="muted"></p><p class="muted">Milestone payouts: 10 units ×2 · 25 units ×3 · 50 units ×4. No additional purchase required.</p></div><div class="section-head"><div><h2>Your enterprises</h2>')
rep('<div class="details"><div><span class="eyebrow">Next payout','<div class="muted" data-part="milestone" style="font-size:.85rem"></div><div class="details"><div><span class="eyebrow">Next payout')
rep("part('rate').textContent=fmt(Math.round(p.reward*n*100000/p.duration)/100)","const mult=MBF.multiplier(n),next=MBF.milestoneLevels.find(x=>x>n);part('milestone').textContent='Payout ×'+mult+(next?' · Next milestone: '+next+' units':' · All core milestones unlocked');part('rate').textContent=fmt(Math.round(MBF.payout(s,id)*100000/p.duration)/100)")
rep("part('payout').textContent=cr(p.reward*n)","part('payout').textContent=cr(MBF.payout(s,id))")
rep('cr(p.reward*(n+quote.quantity))','cr(MBF.payout(s,id,n+quote.quantity))')
rep("q('#managerCount').textContent=MBF.ids.filter(id=>s.managers[id].enabled).length+' / '+MBF.ids.length;", "q('#managerCount').textContent=MBF.ids.filter(id=>s.managers[id].enabled).length+' / '+MBF.ids.length;q('#session-tip').textContent=!s.managers.commerce.hired?(s.credits>=MBF.definitions.commerce.managerCost?'You can hire the market stall steward now. Automated production continues while you develop other businesses.':'Start market stall and mineral prospecting together; save 50 CR for the stall steward, or choose another pathway.'):(MBF.ids.filter(id=>s.levels[id]>0).length<6?'Expand into any pathway by purchasing its first unit; each can run without inputs from another.':'Build toward the next unit milestone, compare potential CR/s, and automate businesses that suit your strategy.');")
s=s.replace('02C','02D')
out=root/'Multiversal_MBF_02D_Tester.html';out.write_text(s);print(out, len(out.read_bytes()),hashlib.sha256(out.read_bytes()).hexdigest())
