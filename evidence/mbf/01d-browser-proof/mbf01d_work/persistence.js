'use strict';
var MBFSaves=(()=>{
 const key='multiversal.mbf.save.v1',backupKey=key+'.backup',cap=8*3600000,limit=Number.MAX_SAFE_INTEGER;
 const fail=msg=>{throw new Error(msg)},integer=(n,min=0,max=limit)=>Number.isSafeInteger(n)&&n>=min&&n<=max,finite=(n,min,max)=>Number.isFinite(n)&&n>=min&&n<=max;
 const object=x=>x!==null&&typeof x==='object'&&!Array.isArray(x),exact=(x,keys)=>object(x)&&Object.keys(x).length===keys.length&&keys.every(k=>Object.hasOwn(x,k));
 function validate(s){
  if(!exact(s,['credits','earned','spent','levels','jobs','managers','now','ledger'])||!['credits','earned','spent'].every(k=>integer(s[k]))||BigInt(s.credits)!==25n+BigInt(s.earned)-BigInt(s.spent)||!finite(s.now,0,limit-10000))fail('Invalid economy or clock');
  if(!['levels','jobs','managers'].every(k=>exact(s[k],MBF.ids)))fail('Invalid operation registry');
  let pending=0n;
  for(const id of MBF.ids){const d=MBF.definitions[id],n=s.levels[id],m=s.managers[id],j=s.jobs[id];if(!integer(n,d.initial,MBF.maxLevel)||!exact(m,['hired','enabled'])||typeof m.hired!=='boolean'||typeof m.enabled!=='boolean'||m.enabled&&!m.hired||m.hired&&!n)fail('Invalid operation or manager');
   if(j!==null){if(!exact(j,['start','ends','reward'])||!n||!finite(j.start,0,s.now)||!finite(j.ends,s.now,limit)||j.ends<=s.now||Math.abs(j.ends-j.start-d.duration)>0.01||!integer(j.reward,d.reward,d.reward*n)||j.reward%d.reward)fail('Invalid pending job');pending+=BigInt(j.reward);}
  }
  if(BigInt(s.credits)+pending>BigInt(limit)||BigInt(s.earned)+pending>BigInt(limit))fail('Invalid reward reservation');
  if(!Array.isArray(s.ledger)||s.ledger.length<1||s.ledger.length>12||s.ledger.some(x=>!exact(x,['label','amount'])||typeof x.label!=='string'||!x.label.length||x.label.length>160||/[<>\x00-\x1f]/.test(x.label)||!integer(x.amount,-limit,limit)))fail('Invalid ledger');
  return s;
 }
 function encode(s,wall){if(!integer(wall))fail('Invalid timestamp');validate(s);return JSON.stringify({format:'MBF',version:1,savedAt:wall,state:s});}
 function decode(raw){if(typeof raw!=='string'||raw.length>65536)fail('Save too large or invalid');let v;try{v=JSON.parse(raw)}catch{fail('Invalid JSON save')}if(!exact(v,['format','version','savedAt','state'])||v.format!=='MBF'||v.version!==1||!integer(v.savedAt))fail('Unsupported or invalid save format');validate(v.state);return v;}
 function restore(raw,wall){if(!integer(wall))fail('Invalid current time');const v=decode(raw),actual=Math.max(0,wall-v.savedAt),elapsed=Math.min(actual,cap,Math.max(0,Math.floor(limit-10000-v.state.now))),before=v.state.earned; if(!MBF.advance(v.state,v.state.now+elapsed))fail('Cannot reconcile clock');return {state:v.state,elapsed,earned:v.state.earned-before,savedAt:Math.max(wall,v.savedAt),capped:actual>elapsed,backwards:wall<v.savedAt};}
 function persist(storage,s,wall){try{const raw=encode(s,wall),old=storage.getItem(key);if(old!==null&&old!==raw){try{decode(old);storage.setItem(backupKey,old)}catch{/* retain existing valid backup on bad primary */}}storage.setItem(key,raw);return {ok:true}}catch(e){return {ok:false,message:String(e.message||e)}}}
 function load(storage,wall){try{const raw=storage.getItem(key),backup=storage.getItem(backupKey);for(const [source,value] of [['primary',raw],['backup',backup]]){if(value===null)continue;try{return {...restore(value,wall),source}}catch{/* try backup */}}return {source:raw!==null||backup!==null?'corrupt':'new',state:MBF.create(),savedAt:wall,elapsed:0,earned:0}}catch{return {source:'unavailable',state:MBF.create(),savedAt:wall,elapsed:0,earned:0}}}
 return Object.freeze({key,backupKey,cap,encode,decode,restore,persist,load});
})();
