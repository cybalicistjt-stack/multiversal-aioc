
 // CSHT-34: independent recovery envelope; life operation schemas and domain owners unchanged.
 const WORKSPACE_SCHEMA='csht-workspace/1', LOCAL_LIMIT=1500000, PORTABLE_LIMIT=24000000;
 const journalKeys=['multiversal.csht.workspace/1:a','multiversal.csht.workspace/1:b'];
 const legacyKey='multiversal.csht.recovery/1';
 const archiveHash=x=>portableSha256(new TextEncoder().encode(JSON.stringify(x)));
 function makeWorkspace(lives,active,assetPack,generation=0){
 check(Number.isSafeInteger(generation)&&generation>=0,'Invalid generation');
 const payload={active,lives:lives.map(exportLife),assetPack:assetPack?clone(assetPack):null};
 const body={schema:WORKSPACE_SCHEMA,generation,payload};return {...body,digest:archiveHash(body)};
 }
 function decodeWorkspace(text){
 check(typeof text==='string'&&text.length>0&&text.length<=PORTABLE_LIMIT,'Archive size limit');
 const a=JSON.parse(text);check(a&&a.schema===WORKSPACE_SCHEMA&&Number.isSafeInteger(a.generation)&&a.generation>=0&&typeof a.digest==='string','Invalid workspace header');
 const {schema,generation,payload,digest}=a;check(archiveHash({schema,generation,payload})===digest,'Workspace digest mismatch');
 check(payload&&Array.isArray(payload.lives)&&payload.lives.length>=1&&payload.lives.length<=24&&typeof payload.active==='string'&&Object.hasOwn(payload,'assetPack'),'Invalid workspace payload');
 return a;
 }
 function replayWorkspacePayload(p){
 check(p&&Array.isArray(p.lives)&&p.lives.length>=1&&p.lives.length<=24&&typeof p.active==='string','Invalid workspace payload');
 const lives=Object.create(null);for(const raw of p.lives){const l=restore(raw);check(!Object.hasOwn(lives,l.id),'Duplicate life identity');lives[l.id]=l;}
 check(Object.hasOwn(lives,p.active),'Active life missing');return {lives,active:p.active};
 }
 async function stageWorkspace(text,packValidator=verifyPack){
 const a=decodeWorkspace(text),staged=replayWorkspacePayload(a.payload);
 const pack=a.payload.assetPack===null?null:await packValidator(a.payload.assetPack);
 return {...staged,pack,generation:a.generation,digest:a.digest};
 }
 function journalRead(store){return journalKeys.map(k=>store.getItem(k));}
 async function inspectJournal(store,packValidator=verifyPack){
 const raw=journalRead(store),valid=[],errors=[];
 for(let slot=0;slot<2;slot++){if(raw[slot]===null)continue;try{valid.push({slot,raw:raw[slot],...await stageWorkspace(raw[slot],packValidator)})}catch(e){errors.push({slot,message:String(e.message)})}}
 valid.sort((a,b)=>b.generation-a.generation||a.slot-b.slot);
 if(valid.length===2&&valid[0].generation===valid[1].generation&&valid[0].digest!==valid[1].digest)errors.push({slot:null,message:'Conflicting equal generations'});
 if(valid.length||raw.some(v=>v!==null))return {raw,valid,errors,current:valid[0]??null,locked:errors.length>0||!valid.length,legacy:false};
 const old=store.getItem(legacyKey);if(old!==null){try{const p=JSON.parse(old),staged=replayWorkspacePayload(p);return {raw,valid,errors,current:{...staged,pack:null,generation:0,slot:null},locked:false,legacy:true,legacyRaw:old}}catch(e){errors.push({slot:null,message:'Legacy: '+e.message});return {raw,valid,errors,current:null,locked:true,legacy:true,legacyRaw:old}}}
 return {raw,valid,errors,current:null,locked:false,legacy:false};
 }
 // Write ONLY the inactive slot. A quota/interruption failure cannot replace the last valid slot.
 function journalWrite(store,session,lives,active,pack,explicit=false){
 check(session&&!session.readFailed,'Storage unavailable; use portable export');
 check(!session.locked||explicit,'Recovery locked: review and explicitly resume saving');
 check(eq(journalRead(store),session.raw),'Another window changed the saved workspace; export and reopen');
 if(session.legacy)check(store.getItem(legacyKey)===session.legacyRaw,'Legacy save changed; export and reopen');
 const generation=(session.current?.generation??0)+1,slot=session.current?.slot===0?1:0;
 const archive=makeWorkspace(lives,active,pack,generation),raw=JSON.stringify(archive);
 check(raw.length<=LOCAL_LIMIT,'Local archive exceeds safe slot budget; export full workspace instead');
 store.setItem(journalKeys[slot],raw);
 check(store.getItem(journalKeys[slot])===raw,'Local write verification failed; reopen before retry');
 const nextRaw=session.raw.slice();nextRaw[slot]=raw;
 return {raw:nextRaw,current:{slot,generation,digest:archive.digest,raw},locked:false,legacy:false,errors:[],valid:[],size:raw.length};
 }
 function memoryAdvance(prior,old,next){
 check(old.id===next.id&&next.rev===old.rev+1,'Incremental visibility requires one accepted operation');
 const sets=Object.fromEntries(Object.entries(prior).map(([k,v])=>[k,new Set(v)]));
 const add=v=>{const set=sets[v.map]??(sets[v.map]=new Set());for(const k of visibleCells(v))set.add(k)};
 const rec=next.receipts.at(-1);if(rec.op.kind==='move')for(const [x,y] of rec.meta.path)add({...old,x,y});add(next);
 return Object.fromEntries(Object.entries(sets).map(([k,v])=>[k,[...v]]));
 }
