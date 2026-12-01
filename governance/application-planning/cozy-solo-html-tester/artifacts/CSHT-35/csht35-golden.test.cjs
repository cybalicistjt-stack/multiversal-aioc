// Run: node csht35-golden.test.cjs candidate.html CSHT34-workspace.json
const fs=require('node:fs');const [h,priorRaw]=process.argv.slice(2).map(p=>fs.readFileSync(p,'utf8'));(async()=>{const result=await (async()=>{
const script=t=>t.slice(t.indexOf("<script>")+8,t.lastIndexOf("</script>")),prefix=t=>script(t).split("const $=id=>")[0];
new Function(script(h));
const poly="const structuredClone=x=>JSON.parse(JSON.stringify(x));const TextEncoder=class{encode(x){return Uint8Array.from(unescape(encodeURIComponent(x)),c=>c.charCodeAt(0))}};const atob=x=>{const a='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+/';let b=0,n=0,o='';for(const c of x){if(c==='=')break;b=(b<<6)|a.indexOf(c);n+=6;if(n>=8){n-=8;o+=String.fromCharCode((b>>n)&255)}}return o};";
const v=new Function(poly+prefix(h)+"\nreturn {newLife,newPathLife,apply,exportLife,restore,makeWorkspace,stageWorkspace,inspectJournal,journalWrite,journalKeys,memory,verifyPack,BUILTIN,lifePathProjection,dayCloseProjection,dayReview,environment,resourceProjection,workshopProjection,baseProjection,enterpriseProjection,storyProjection,professionProjection,economyProjection,routineProjection,routinePlanProjection,advanceRoutine};")();
const tests=[],trace=[],sessions=[],eq=(a,b)=>JSON.stringify(a)===JSON.stringify(b),reject=async f=>{try{await f();return false}catch{return true}};
async function test(name,f){try{if(!await f())throw Error("false");tests.push({name,pass:true})}catch(e){tests.push({name,pass:false,error:e.message})}}
function insist(c,m){if(!c)throw Error(m);}
class Store{constructor(){this.m=new Map;this.fail=false}getItem(k){return this.m.get(k)??null}setItem(k,v){if(this.fail)throw Error("injected quota");this.m.set(k,v)}}
const pack=await v.verifyPack(v.BUILTIN),store=new Store;
let js=await v.inspectJournal(store),s=v.newPathLife("Lighthouse Keeper","Human","lighthouse","golden-light","cel02","lighthouse","light-path"),second=v.newPathLife("Field Scholar","Human","lantern","golden-scholar","credit","research","scholar-path");
const initial=v.newLife(s.name,s.species,s.start,s.id,"cel02"),secondInitial=v.newLife(second.name,second.species,second.start,second.id,"credit");
const summarize=z=>({rev:z.rev,map:z.map,x:z.x,y:z.y,time:z.time,day:v.environment(z).day,energy:z.energy,xp:z.xp,wallet:z.stock.credits,stock:z.stock});
function run(z,op){const a=v.apply(z,{...op,id:z.id+"-"+z.rev,rev:z.rev});trace.push({life:z.id,day:v.environment(z).day,receipt:a.receipts.at(-1),before:summarize(z),after:summarize(a)});return a;}
const move=(z,x,y)=>z.x===x&&z.y===y?z:run(z,{kind:"move",x,y});
const act=(z,activity)=>run(z,{kind:"activity",activity});
const own=(z,domain,action,extra={})=>{const p=v[domain+"Projection"](z),d=p.actions?.find(d=>d.id===action);return run(z,{kind:domain,action,token:d?.token??p.token,...extra});};
const gather=(z,action)=>{const p=v.resourceProjection(z)[0];insist(p,"resource site missing");return run(z,{kind:"resource",action,site:p.id,token:p.token});};
const craft=(z,recipe)=>{const d=v.workshopProjection(z).find(d=>d.id===recipe);return run(z,{kind:"workshop",recipe,token:d.token});};
const buy=(z,id)=>{const d=v.economyProjection(z).offers.find(d=>d.id===id);return run(z,{kind:"economy",action:"settle",offer:d.id,quote:d.token});};
const close=z=>run(z,{kind:"day-close",token:v.dayCloseProjection(z).token,consent:true});
const day=(z,n)=>insist(v.environment(z).day===n,"day "+n+" expected; got "+v.environment(z).day);
async function checkpoint(label,active){js=v.journalWrite(store,js,[s,second],active,pack);const q=await v.inspectJournal(store);insist(q.current.generation===js.current.generation&&!q.locked,"checkpoint failed");insist(eq(v.exportLife(q.current.lives[s.id]),v.exportLife(s))&&eq(v.exportLife(q.current.lives[second.id]),v.exportLife(second)),"reopen mismatch");insist(q.current.active===active,"active life changed");sessions.push({label,generation:q.current.generation,active,lightDay:v.environment(s).day,lightRevision:s.rev,secondRevision:second.rev,serializedCharacters:q.current.raw.length});s=q.current.lives[s.id];second=q.current.lives[second.id];js=q;}
let scenarioError=null;
try{
 day(s,1);s=act(s,"survey");s=act(s,"survey");s=own(s,"base","claim");s=close(s);await checkpoint("Session 1 close; reopen day 2",s.id);
 day(s,2);s=run(s,{kind:"economy",action:"budget",reserve:1000,ceiling:1500,target:2500});s=move(s,10,9);s=gather(s,"claim-tool");s=gather(s,"harvest");s=buy(s,"cel02-order:buy-brass-scrap");s=close(s);
 day(s,3);s=move(s,9,4);s=craft(s,"cook-fish");s=act(s,"rest");s=close(s);await checkpoint("Session 2 close; reopen day 4",s.id);
 day(s,4);s=craft(s,"bracket");s=act(s,"restore");s=close(s);
 day(s,5);s=move(s,3,3);s=run(s,{kind:"inventory",action:"transfer",item:"practicemeal",qty:1,from:"carried",to:"chest-lighthouse"});s=own(s,"enterprise","open");const plan={steps:["storage","upkeep"],pace:"bounded-batch",limits:{minutes:20,energy:0,currency:200}};s=run(s,{kind:"routine",action:"grant",...plan,consent:true,token:v.routinePlanProjection(s,plan).token});const pre=s;s=v.advanceRoutine(s,v.routineProjection(s).token,"golden-upkeep");for(const rec of s.receipts.slice(pre.rev))trace.push({life:s.id,day:v.environment(pre).day,receipt:rec});insist(v.routineProjection(s).status==="completed","routine not completed");s=own(s,"story","accept");s=own(s,"story","postpone");s=close(s);await checkpoint("Session 3 close; reopen day 6",s.id);
 day(s,6);s=own(s,"enterprise","stall");s=own(s,"story","resume");s=own(s,"story","resolve");s=own(s,"story","complete");s=own(s,"enterprise","close");s=close(s);
 day(s,7);s=own(s,"base","install",{socket:"home-a",item:"food"});s=own(s,"profession","study");s=close(s);await checkpoint("Session 4 close; reopen day 8",s.id);
 day(s,8);s=run(s,{kind:"note",text:"Restoration complete, local stall settled, harbor fitting secured. Meal stored and foodcraft station installed. No pending automatic progression."});await checkpoint("Day 8 return checkpoint",s.id);
 second=move(second,10,9);second=gather(second,"harvest");second=move(second,9,4);second=craft(second,"dry-herbs");second=close(second);await checkpoint("Switch to Lantern Post; reopen day 2",second.id);
 second=craft(second,"extract");second=move(second,2,3);second=own(second,"profession","study");second=own(second,"profession","art");second=run(second,{kind:"note",text:"Woodland sample preserved and neutral extract recorded; no scientific discovery or native advancement."});await checkpoint("Scholar complete; switch back to lighthouse",s.id);
}catch(e){scenarioError=e.message;}
await test("eight-day scenario and second setting executed without owner-operation errors",()=>!scenarioError);
await test("ten lighthouse and six scholar milestones complete",()=>v.lifePathProjection(s).completed===10&&v.lifePathProjection(second).completed===6);
await test("days 1–8, seven explicit transitions, no wait grind",()=>{const d=v.dayReview(s);return d.day===8&&d.days.length===8&&d.days.every(q=>q.actions>0)&&s.receipts.filter(r=>r.op.kind==="day-close").length===7&&!s.receipts.some(r=>r.op.activity==="wait"||r.meta.routine?.step==="wait")});
await test("calendar changes only time/rev/receipt; no passive output",()=>{let a=initial;for(const rec of s.receipts){const next=v.apply(a,rec.op);if(rec.op.kind==="day-close"){const {time,rev,receipts,...before}=a,{time:t,rev:n,receipts:rr,...after}=next;if(!eq(before,after)||t!==Math.floor(time/1440)*1440+1920||n!==rev+1)return false;}a=next;}return true});
await test("consent, stale, duplicate and legacy schema gates",async()=>{const a=initial,p=v.dayCloseProjection(a),data={kind:"day-close",token:p.token,consent:true,rev:a.rev,id:"close-test"},b=v.apply(a,data);return await reject(()=>v.apply(a,{...data,consent:false}))&&await reject(()=>v.apply(a,{...data,token:"stale"}))&&await reject(()=>v.apply(b,data))&&await reject(()=>v.restore({...v.exportLife(b),schema:"csht-recovery/18"}))});
await test("active routine blocks day transition",async()=>{const plan={steps:["rest"],pace:"one-step-at-a-time",limits:{minutes:60,energy:0,currency:0}},a=v.apply(initial,{kind:"routine",action:"grant",...plan,consent:true,token:v.routinePlanProjection(initial,plan).token,rev:0,id:"block-routine"});return v.dayCloseProjection(a).reasons.length===1&&await reject(()=>v.apply(a,{kind:"day-close",token:v.dayCloseProjection(a).token,consent:true,rev:a.rev,id:"block-day"}))});
await test("wallet and counterparty conservation",()=>{const m=s.economy.markets;return s.stock.credits===3640&&m.blackglass.cash===10360&&m.northshore.cash===10000&&s.stock.credits+m.blackglass.cash+m.northshore.cash===24000&&s.receipts.filter(r=>r.meta.enterprise?.action==="stall").length===1});
const ledger=[
 ["supplies",3,0,3,s.stock.supplies,"restore 1; foodcraft facility 2"],
 ["brass carried",1,2,2,s.stock.brass,"buy 2; craft 2"],
 ["market brass",10,0,2,s.economy.markets.blackglass.brass,"purchase transfer"],
 ["bracket carried",0,1,1,s.stock.bracket,"craft; sell"],
 ["merchant bracket",0,1,0,s.economy.markets.blackglass.enterpriseGoods?.bracket??0,"stall sale"],
 ["fish",0,1,1,s.stock.fish,"fish; cook"],
 ["meal carried + chest",0,1,0,s.stock.practicemeal+s.inventory.storage["chest-lighthouse"].practicemeal,"cook; custody transfer"],
 ["fishing rod",0,1,0,s.stock.fishingrod,"finite tool grant"],
 ["ration",2,0,0,s.stock.ration,"untouched"],
 ["wallet minor Marks",4000,500,860,s.stock.credits,"stall 500; brass 660; upkeep 200"],
 ["Blackglass minor Marks",10000,860,500,s.economy.markets.blackglass.cash,"counterparty"],
 ["Northshore minor Marks",10000,0,0,s.economy.markets.northshore.cash,"untouched"]
 ].map(([item,opening,sourced,sunk,closing,reason])=>({item,opening,sourced,sunk,closing,reason}));
await test("independent source/sink balances close incl. custody and merchant goods",()=>ledger.every(a=>a.opening+a.sourced-a.sunk===a.closing)&&s.inventory.storage["chest-lighthouse"].practicemeal===1&&s.stock.practicemeal===0);
await test("all other stock unchanged and no negative inventory",()=>{const allowed=new Set(["supplies","brass","bracket","fish","practicemeal","fishingrod","credits"]);return Object.keys(initial.stock).every(k=>s.stock[k]>=0&&(allowed.has(k)||s.stock[k]===initial.stock[k]))&&Object.entries(s.inventory.storage).every(([id,bin])=>Object.entries(bin).every(([k,n])=>n===(id==="chest-lighthouse"&&k==="practicemeal"?1:0)))});
await test("second setting non-farm chain and independent currency",()=>second.stock.credits===100&&!second.economy&&second.stock.practiceextract===1&&second.stock.herbs===0&&second.stock.driedherbs===0&&!second.receipts.some(r=>r.op.kind==="farm"||r.op.kind==="economy")&&second.stock.supplies===secondInitial.stock.supplies);
await test("bounded routine exact cost; no hidden XP awards",()=>{const q=v.routineProjection(s);return q.status==="completed"&&q.completed===2&&q.usage.minutes===20&&q.usage.currency===200&&q.usage.energy===0&&s.xp===initial.xp&&second.xp===secondInitial.xp&&s.receipts.filter(r=>r.meta.profession).every(r=>r.meta.profession.awarded===false)});
await test("story defer/resume and completion, no automatic award",()=>{const q=v.storyProjection(s);return q.request==="completed"&&q.pressure==="resolved"&&s.receipts.filter(r=>r.meta.story).every(r=>r.meta.story.ownerAward===false&&r.meta.story.automatic===false)});
await test("home facility, shift closure and project completion",()=>v.baseProjection(s).capabilities.includes("capability:foodcraft")&&v.enterpriseProjection(s).status==="closed"&&s.progress===3);
await test("seven journal reopen checkpoints preserve lives/active identity",()=>sessions.length===7&&sessions.every((a,i)=>a.generation===i+1)&&sessions.at(-1).active===s.id);
await test("full workspace replay exact incl. memory and pack",async()=>{const raw=JSON.stringify(v.makeWorkspace([s,second],s.id,pack,js.current?.generation??0));const q=await v.stageWorkspace(raw);return q.active===s.id&&eq(v.exportLife(q.lives[s.id]),v.exportLife(s))&&eq(v.exportLife(q.lives[second.id]),v.exportLife(second))&&eq(v.memory(q.lives[s.id]),v.memory(s))&&q.pack.blobs.length===pack.blobs.length});
await test("old CSHT34 four-life archive replays exact",async()=>{const q=await v.stageWorkspace(priorRaw);return Object.keys(q.lives).length===4&&JSON.parse(priorRaw).payload.lives.every(p=>eq(v.exportLife(q.lives[p.origin.id]),p))});
await test("corrupt latest and quota failure preserve golden checkpoint",async()=>{const st=new Store;let j=await v.inspectJournal(st);j=v.journalWrite(st,j,[s,second],s.id,pack);j=v.journalWrite(st,j,[s,second],second.id,pack);st.setItem(v.journalKeys[j.current.slot],"corrupt");const q=await v.inspectJournal(st),bytes=st.getItem(v.journalKeys[q.current.slot]);st.fail=true;return q.locked&&q.current.active===s.id&&await reject(()=>v.journalWrite(st,q,[s,second],s.id,pack,true))&&st.getItem(v.journalKeys[q.current.slot])===bytes});
await test("unsupported GM/AI route rejected",async()=>await reject(()=>v.apply(s,{kind:"gm-award",id:"reject-gm",rev:s.rev}))&&await reject(()=>v.apply(s,{kind:"ai-award",id:"reject-ai",rev:s.rev})));
await test("full script compile and UI anchors",()=>["id=\"dayClose\"","id=\"dayReviewRows\"","refreshDayReview();","dayReview:()=>dayReview(s)"].every(k=>h.includes(k)));
const report={scenarioError,tests,ledger,sessions,light:{...summarize(s),milestones:v.lifePathProjection(s).completed,days:v.dayReview(s).days.map(({receipts,...d})=>d),receipts:s.receipts.length},scholar:{...summarize(second),milestones:v.lifePathProjection(second).completed,receipts:second.receipts.length},htmlBytes:unescape(encodeURIComponent(h)).length,mode:"actual standalone core JS / memory storage; no browser or human playtest"};
return {report,trace,workspace:v.makeWorkspace([s,second],s.id,pack,js.current?.generation??0),light:v.exportLife(s),scholar:v.exportLife(second)};
})();console.log(JSON.stringify(result.report,null,2));if(result.report.tests.some(t=>!t.pass))process.exitCode=1;})().catch(e=>{console.error(e);process.exitCode=1;});
