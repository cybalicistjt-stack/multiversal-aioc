'use strict';
var MBF=(()=>{
const rows=[
{id:'commerce',name:'Market stall',domain:'Commerce',base:10,reward:8,duration:2000,initial:1,manager:'Stall steward',managerCost:50,accent:'#FFC44D',description:'Sell everyday goods to travelers.'},
{id:'mining',name:'Mineral prospecting',domain:'Mining',base:35,reward:18,duration:4500,initial:1,manager:'Prospecting foreman',managerCost:120,accent:'#00E0A6',description:'Recover valuable minerals from the frontier.'},
{id:'outpost',name:'Trade outpost',domain:'Commerce',base:60,reward:34,duration:6000,initial:0,manager:'Outpost factor',managerCost:220,accent:'#FFC44D',description:'Stock a frontier trading post.'},
{id:'quarry',name:'Frontier quarry',domain:'Mining',base:110,reward:70,duration:9000,initial:0,manager:'Quarry overseer',managerCost:400,accent:'#00E0A6',description:'Extract stone and mineral deposits.'}];
const definitions=Object.freeze(Object.fromEntries(rows.map(d=>[d.id,Object.freeze(d)]))),ids=Object.freeze(Object.keys(definitions)),maxLevel=10000,limit=Number.MAX_SAFE_INTEGER;
// Integer pricing recurrence: p(n+1)=ceil(115*p(n)/100). BigInt avoids unsafe multiplication/rounding.
const prices=Object.freeze(Object.fromEntries(rows.map(d=>{let p=BigInt(d.base),a=[];while(p<=BigInt(limit)&&a.length<maxLevel){a.push(Number(p));p=(115n*p+99n)/100n;}return [d.id,Object.freeze(a)];})));
function create(){return {credits:25,earned:0,spent:0,levels:Object.fromEntries(rows.map(d=>[d.id,d.initial])),jobs:Object.fromEntries(ids.map(id=>[id,null])),managers:Object.fromEntries(ids.map(id=>[id,{hired:false,enabled:false}])),now:0,ledger:[{label:'Starting capital',amount:25}]};}
function index(s,id){return s.levels[id]-definitions[id].initial;}
function cost(s,id){return Object.hasOwn(definitions,id)?prices[id][index(s,id)]??Infinity:Infinity;}
function quote(s,id,mode=1){const invalid={quantity:0,total:0,affordable:false};if(!Object.hasOwn(definitions,id)||!(mode==='max'||[1,10,100].includes(mode)))return invalid;const a=prices[id],start=index(s,id),room=Math.min(a.length-start,maxLevel-s.levels[id]);let total=0,quantity=0;const target=mode==='max'?room:mode;for(let i=0;i<Math.min(target,room);i++){const p=a[start+i];if(!Number.isSafeInteger(p)||p>limit-total||(mode==='max'&&p>Math.min(s.credits,limit-s.spent)-total))break;total+=p;quantity++;}if(mode!=='max'&&quantity!==target)return invalid;return {quantity,total,affordable:quantity>0&&total<=s.credits&&total<=limit-s.spent};}
function record(s,label,amount){s.ledger.unshift({label,amount});s.ledger.length=Math.min(s.ledger.length,12);}
// Every running job reserves its reward against both safe-integer ceilings.
function headroom(s){const pending=ids.reduce((sum,k)=>sum+(s.jobs[k]?.reward||0),0);return Math.max(0,Math.min(limit-s.earned-pending,limit-s.credits-pending));}
function schedule(s,id,at){const d=definitions[id],reward=d.reward*s.levels[id];if(s.jobs[id]||!s.levels[id]||reward>headroom(s))return false;s.jobs[id]={start:at,ends:at+d.duration,reward};return true;}
// Batch chronological automatic start events. Each accepted start reserves one reward.
// When headroom is scarce, binary-search complete millisecond buckets, then resolve
// the next exact-time event with stable catalog order. At most four series can fail.
function allocate(series,capacity){let room=BigInt(capacity);const remaining=x=>x.blocked?0:x.count-x.accepted;const demand=xs=>xs.reduce((sum,x)=>sum+BigInt(remaining(x))*BigInt(x.reward),0n);const take=(x,n)=>{x.accepted+=n;room-=BigInt(n)*BigInt(x.reward);};
 while(true){const active=series.filter(x=>remaining(x)>0);if(!active.length)return;if(demand(active)<=room){for(const x of active)take(x,remaining(x));return;}
  const through=(x,bucket)=>Math.max(0,Math.min(remaining(x),Math.floor((bucket-Math.floor(x.first))/x.duration)+1-x.accepted));
  let lo=Math.min(...active.map(x=>Math.floor(x.first)+x.accepted*x.duration))-1,hi=Math.max(...active.map(x=>Math.floor(x.first)+(x.count-1)*x.duration));
  while(hi-lo>1){const mid=lo+Math.floor((hi-lo)/2),cost=active.reduce((sum,x)=>sum+BigInt(through(x,mid))*BigInt(x.reward),0n);if(cost<=room)lo=mid;else hi=mid;}
  for(const x of active)take(x,through(x,lo));
  const next=active.filter(x=>remaining(x)>0).sort((a,b)=>(a.first+a.accepted*a.duration)-(b.first+b.accepted*b.duration)||a.order-b.order)[0];
  if(BigInt(next.reward)<=room)take(next,1);else next.blocked=true;
 }
}
function advance(s,now){if(!Number.isFinite(now)||now<s.now||now>limit-10000)return false;s.now=now;
 const series=[],completed=[];const capacity=headroom(s);
 for(const [order,id] of ids.entries()){const job=s.jobs[id],d=definitions[id];if(job&&job.ends<=now)completed.push({id,time:job.ends,reward:job.reward,count:1,automatic:false});
  if(!s.managers[id].enabled||!s.levels[id]||(job&&job.ends>now))continue;
  const first=job?job.ends:now,count=Math.floor((now-first)/d.duration)+1;
  series.push({id,order,first,duration:d.duration,reward:d.reward*s.levels[id],count,accepted:0,blocked:false});
 }
 allocate(series,capacity);
 for(const e of completed)s.jobs[e.id]=null;
 for(const x of series){if(!x.accepted)continue;const start=x.first+(x.accepted-1)*x.duration,ends=start+x.duration;const finished=x.accepted-(ends>now?1:0);
  if(finished>0)completed.push({id:x.id,time:x.first+finished*x.duration,reward:finished*x.reward,count:finished,automatic:true});
  if(ends>now)s.jobs[x.id]={start,ends,reward:x.reward};
 }
 completed.sort((a,b)=>a.time-b.time||ids.indexOf(a.id)-ids.indexOf(b.id));
 for(const e of completed){s.credits+=e.reward;s.earned+=e.reward;record(s,definitions[e.id].name+(e.automatic?' · '+e.count+' automated cycle'+(e.count===1?'':'s'):'')+' completed',e.reward);}
 return true;
}
function start(s,id,now){if(!Object.hasOwn(definitions,id)||!advance(s,now))return false;return schedule(s,id,now);}
function managerQuote(s,id){if(!Object.hasOwn(definitions,id))return {cost:0,affordable:false,owned:false,hired:false,enabled:false};const d=definitions[id],m=s.managers[id],owned=s.levels[id]>0;return {cost:d.managerCost,owned,hired:m.hired,enabled:m.enabled,affordable:owned&&!m.hired&&s.credits>=d.managerCost&&d.managerCost<=limit-s.spent};}
function hire(s,id,now){if(!Object.hasOwn(definitions,id)||!advance(s,now))return false;const q=managerQuote(s,id);if(!q.affordable)return false;s.credits-=q.cost;s.spent+=q.cost;s.managers[id]={hired:true,enabled:true};record(s,definitions[id].manager+' hired',-q.cost);schedule(s,id,now);return true;}
function setAutomation(s,id,enabled,now){if(!Object.hasOwn(definitions,id)||typeof enabled!=='boolean'||!s.managers[id].hired||!advance(s,now)||s.managers[id].enabled===enabled)return false;s.managers[id].enabled=enabled;if(enabled)schedule(s,id,now);return true;}
function buy(s,id,now,mode=1){if(!Object.hasOwn(definitions,id)||!(mode==='max'||[1,10,100].includes(mode))||!advance(s,now))return false;const q=quote(s,id,mode);if(!q.affordable)return false;s.credits-=q.total;s.spent+=q.total;s.levels[id]+=q.quantity;record(s,definitions[id].name+' · '+q.quantity+' unit'+(q.quantity===1?'':'s')+' purchased',-q.total);return true;}
return Object.freeze({definitions,ids,maxLevel,create,advance,start,buy,cost,quote,managerQuote,hire,setAutomation});})();
