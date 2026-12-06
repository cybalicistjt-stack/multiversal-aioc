'use strict';
var MBF=(()=>{
const rows=[
{id:'commerce',name:'Market stall',domain:'Commerce',base:10,reward:8,duration:2000,initial:1,accent:'#FFC44D',description:'Sell everyday goods to travelers.'},
{id:'mining',name:'Mineral prospecting',domain:'Mining',base:35,reward:18,duration:4500,initial:1,accent:'#00E0A6',description:'Recover valuable minerals from the frontier.'},
{id:'outpost',name:'Trade outpost',domain:'Commerce',base:60,reward:34,duration:6000,initial:0,accent:'#FFC44D',description:'Stock a frontier trading post.'},
{id:'quarry',name:'Frontier quarry',domain:'Mining',base:110,reward:70,duration:9000,initial:0,accent:'#00E0A6',description:'Extract stone and mineral deposits.'}];
const definitions=Object.freeze(Object.fromEntries(rows.map(d=>[d.id,Object.freeze(d)]))),ids=Object.freeze(Object.keys(definitions)),maxLevel=10000,limit=Number.MAX_SAFE_INTEGER;
// Integer pricing recurrence: p(n+1)=ceil(115*p(n)/100). BigInt avoids unsafe multiplication/rounding.
const prices=Object.freeze(Object.fromEntries(rows.map(d=>{let p=BigInt(d.base),a=[];while(p<=BigInt(limit)&&a.length<maxLevel){a.push(Number(p));p=(115n*p+99n)/100n;}return [d.id,Object.freeze(a)];})));
function create(){return {credits:25,earned:0,spent:0,levels:Object.fromEntries(rows.map(d=>[d.id,d.initial])),jobs:Object.fromEntries(ids.map(id=>[id,null])),now:0,ledger:[{label:'Starting capital',amount:25}]};}
function index(s,id){return s.levels[id]-definitions[id].initial;}
function cost(s,id){return Object.hasOwn(definitions,id)?prices[id][index(s,id)]??Infinity:Infinity;}
function quote(s,id,mode=1){const invalid={quantity:0,total:0,affordable:false};if(!Object.hasOwn(definitions,id)||!(mode==='max'||[1,10,100].includes(mode)))return invalid;const a=prices[id],start=index(s,id),room=Math.min(a.length-start,maxLevel-s.levels[id]);let total=0,quantity=0;const target=mode==='max'?room:mode;for(let i=0;i<Math.min(target,room);i++){const p=a[start+i];if(!Number.isSafeInteger(p)||p>limit-total||(mode==='max'&&p>Math.min(s.credits,limit-s.spent)-total))break;total+=p;quantity++;}if(mode!=='max'&&quantity!==target)return invalid;return {quantity,total,affordable:quantity>0&&total<=s.credits&&total<=limit-s.spent};}
function record(s,label,amount){s.ledger.unshift({label,amount});s.ledger.length=Math.min(s.ledger.length,12);}
function advance(s,now){if(!Number.isFinite(now)||now<s.now)return false;s.now=now;const complete=ids.filter(id=>s.jobs[id]&&s.jobs[id].ends<=now).sort((a,b)=>s.jobs[a].ends-s.jobs[b].ends);for(const id of complete){const job=s.jobs[id];s.jobs[id]=null;s.credits+=job.reward;s.earned+=job.reward;record(s,definitions[id].name+' completed',job.reward);}return true;}
function start(s,id,now){if(!Object.hasOwn(definitions,id)||!advance(s,now)||s.jobs[id]||s.levels[id]===0)return false;const d=definitions[id],reward=d.reward*s.levels[id],pending=ids.reduce((sum,k)=>sum+(s.jobs[k]?.reward||0),0);if(reward>limit-s.earned-pending||reward>limit-s.credits-pending)return false;s.jobs[id]={start:now,ends:now+d.duration,reward};return true;}
function buy(s,id,now,mode=1){if(!Object.hasOwn(definitions,id)||!(mode==='max'||[1,10,100].includes(mode))||!advance(s,now))return false;const q=quote(s,id,mode);if(!q.affordable)return false;s.credits-=q.total;s.spent+=q.total;s.levels[id]+=q.quantity;record(s,definitions[id].name+' · '+q.quantity+' unit'+(q.quantity===1?'':'s')+' purchased',-q.total);return true;}
return Object.freeze({definitions,ids,maxLevel,create,advance,start,buy,cost,quote});})();
