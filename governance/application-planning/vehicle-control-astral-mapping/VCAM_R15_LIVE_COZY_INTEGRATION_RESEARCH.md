# VCAM-R15 — Live and Cozy Gameplay Integration
2026-12-03 | on-demand research-evaluation | predecessor R14 09ad4ea0e17defdb91e2d33765d24382537b6758 | main CURRENT observed 84f137a2bcc0d27e3123b36c13e75ce829eecc42, freeze false. Proposal only. No existing application or HTML changes; source review and synthetic reference fixture, not implementation or permission to run unattended permanent game outcomes.

## 1. Evidence and existing owner boundaries
Direct source: reconstructed embedded CSHT37 HTML /mnt/data/r04work/cozy.html freshly SHA256 verified 6d3909e3b7f1cfc34f50ddee52309022363be67a04af886c6737ffa4930a24b8, matching R04. Targeted function reads vehicleMutate, route, visible, npcs, mutate, commit, loop, exportLife, routineMutate. Actual inspected behavior:
- vehicleMutate validates token and action reasons. board/disembark move local character between lantern and kestrel maps at fixture dock; blocked arrival rejects. assign only engineer/cargo/passenger, explicit consent, local-practice-grant; release revokes grant/version; maintain decrements supplies; inspect record. Local time and energy updated, receipt flags canonicalRepairApplied:false, travelSettlementApplied:false. Not native campaign piloting/settlement.
- route BFS four-neighbor grid, blocked targets rejected; mutate(move) walks computed path and records feet (2.5 ft cell, terrain doubling) and ceil(feet/100) local minutes. These are authored Cozy fixture mechanics, NOT universal movement or round duration.
- routineMutate grant requires consent, token, no active competing routine; pause/revoke explicit; step checks token/active status, retry explicit when stopped, child mutate delegates to existing local operation, asserts exact owner resource/time/energy/currency cost, complication stops, foregroundOnly grant flag. No new resource ledger. 
- commit gates parent CSHT37Port.isActive, recovery readiness, local apply with fresh generated operation ID and revision; local animation after accepted move, save and status. loop requestAnimationFrame renders only active world/assets page; no autonomous wall-clock advancement seen in this function. exportLife separates receipt history and unused stock filtering; do not treat export as public campaign asset or secure authorization. Native local persistence and recovery must remain unchanged; do not merge private personal save with campaign.
- R04 direct historical audit: CSHT37Port version37.1 mode personal + active Cozy + document visible, isolated workspace/recovery keys; CV checkpoint multiversal-convergence-private-checkpoint-v1 IndexedDB current/previous, memory fallback honest. ECR4 synthetic carrier reference requires explicit approval; actual owner receipts bind campaign/vehicle/time/revision; do not use synthetic practice grant as real campaign crew permission. VCSR18 reference newer than CV embedded12; no silent regression/upgrade. These R04 source anchors reopened from report, not all exact functions re-read this cycle.
Direct commercial app main reads:
- packages/contracts/src/cozy-economy-life-loop/cel-bounded-routine-automation-engine.ts blob cbe52f89d6ef7f55a62990cea8e129c690ccb584, 30532 characters; Cel04BoundedRoutineController.progress lines325–450 directly read. Validates profile/run/grant, flag and remaining step count, pace one-step/bounded-batch/until-next-choice. Checks APW activity identity/version/state, explicit mandatory stop, unapproved currency, budget, prior receipt/idempotency payload, fresh authorization, automation policy, reservation, owner execution and required campaign-time evidence. Receipt binds operation, idempotency, delegation, owner, expectedVersion, fingerprint, fresh auth, events; usage/step cursor updated, complication/activity-completed stops. Existing allowBoundedBackground explicitly gated; not a global prohibition on all supported CEL modes. VCAM foreground-only is narrower project design, no offline progress inferred from wall clock. 
- Important implementation audit target: progress currently checks activity/version/budget BEFORE prior receipt lookup; replay branch advances cursor and carries result/event refs but does not apply usage/currentStepCount/timeEvidence there. This may be correct if restored usage/run snapshot already accounts for accepted receipt, but invariant not verified; inspect recovery ports and restart tests before relying on it. Likewise owner result mismatch/missing campaignTimeEvidence occurs AFTER execute, so recovery required is not proof owner mutation rolled back. Need reconcile, not blind retry. Loop maximumEntries vs candidate.stepCost greater than one and fresh reservation/authorization semantics must be checked under actual grant policy. No assertion of confirmed defect or failing test; new adapter must not bypass existing engine.
- apps/client-ui/src/cel/CelI04BoundedRoutineAutomationWorkbench.tsx e82a9fcee2e28016070b1c1678e73bfcd434b335 starter profiles/summary including bounded background eligibility, explicit no wall-clock advancement. apps/client-ui/src/apm/CozySoloWorkspace.tsx b4232c0405ead76430826101ea6f9dd7767cd32c orientation, safe eligible options, confirm bounds, progress and pause/ordinary play. apps/client-ui/src/apm/ConnectedCozyWorkspace.tsx cd862232353aee3a52125a64c81fdd2c7272a928 authorized shared space projection, illustrative contribution with expected versions/operationId/idempotency/payload fingerprint. UI source evidence, not actual production auth or workflow validation.
- R03 exact owner crosswalk and R04 report, R14 route design, VCAM_PROGRAM reopened. APW/D26 owns approved time/activity, APM/CEL delegation, F006/F007/F014 action/vehicle resolution, D17/D27/MIB14/MERA asset/station/config, ECR cargo and freight settlement, MIB12/13 trade and repair, DPL capability, ENV conditions, MSLR/map owners, GPR receipt path. One native state and history, no second campaign clock, currency, XP, fuel, condition, action or asset ledger. Exact production clock and integration call sites still need I02/C21/C22. R02 rule ambiguity, R03 station arbitration, R05 raw Cosmos and R14 primary numeric travel rules remain open.

Public comparative sources accessed 2026-12-03, indexed excerpts only, not games run:
- SCS Software 1.60 Job Details Widget (May 2026) https://blog.scssoft.com/2026/05/160-update-job-details-widget.html — visible cargo, destination and deadline without interrupting driving; Road Trip Quick Jobs & Freight Market (Sep 2026) https://blog.scssoft.com/2026/09/road-trip-quick-jobs-freight-market.html — announced delivery loop and performance review, prospective module not current implementation proof; 1.58 Route Advisor https://blog.scssoft.com/2026/02/the-new-route-advisor-why-and-how-its.html — readable contextual navigation. 
- Focus SnowRunner season 17 https://community.focus-entmt.com/focus-entertainment/snowrunner/blogs/340-snowrunner-s-season-17-is-out — terrain, cargo and configuration constraints; not real physics accuracy or copied rules.
- Godot fixed-step processing https://docs.godotengine.org/en/latest/tutorials/scripting/idle_and_physics_processing.html and stable pause https://docs.godotengine.org/en/stable/tutorials/scripting/pausing_games.html — separate simulation and render callbacks, pause policies. Do not adopt engine/runtime dependency or imply Unity integration verified.
- MDN Page Visibility https://developer.mozilla.org/en-US/docs/Web/API/Page_Visibility_API and https://developer.mozilla.org/en-US/docs/Web/API/Document/visibilitychange_event — browsers throttle hidden tabs and visibility changes provide stop signal; not a security boundary, no offline progress or catch-up from timer deltas. No external art/code or numerical game rules reused.

## 2. Live play and cadence
A single vehicle state (accepted pose, velocities, profile, location, fuel/energy, component/crew state and version) with separate presentation, preview simulation, owner action and accepted receipt. Live mode is continuous interaction and visual feedback, NOT free authoritative time. Fixed integer step preview per R11; input sample ordered by tick, bounded horizon and step count; interpolate render separately; preview speed is a presentation setting; no timer updates resources or character sheet. Use authorized source-native move/advance operation or bounded CEL owner step; local practice fixtures explicitly noncanonical. Physical previews unsupported by unresolved units remain declarative. Live, turn-based and Cozy are interaction/cadence profiles of the same approved history, not separate campaigns. Native encounter phases and time ownership retained. No actual autonomous real-world control.
On pause/tab hidden/app inactive, stop scheduling new operations, freeze preview, persist accepted state and pending operation references. Do not zero velocity, add elapsed wall clock, change role, auto-end turn, cancel an already committed action or fabricate rollback. Resume requires explicit action, current versions/grant, pending receipt lookup and conflict review; reset preview accumulator to avoid catch-up ticks. Browser visibility is a local safety signal, not authentication. If authoritative owner operation is already in flight, display pending; reconcile accepted/denied/unknown before next action. No assumption that hiding tab cancels remote transaction.
Encounter interrupt: owner or authorized GM event creates/activates encounter and stops delegation; show last accepted position, velocity, route cursor, consumed budget, in-flight state, campaign time and provenance. Convert to native encounter participants/map tokens using same asset/actor IDs; preserve resource and condition state, no free move, no duplication, no full interval twice. Handoff to initiative/phase controls; after owner resolves and ends encounter, replan remaining route from new authoritative pose and versions, reauthorize grants/cost/route; never resume stale route or autopilot automatically. Treat unexplained discrepancy as recovery-required. Mode switch alone is not a game action or clock tick. 

## 3. Cozy journey activities and user-facing loops
- Transport (personal/party/passenger): destination, vehicle/crew and occupancy, route constraints, estimated costs, checkpoints, arrival review, explicit embark/disembark.
- Freight/delivery: ECR shipment/contract/cargo identity and capacity, pickup and load operation, accepted transit legs, arrival/inspection/unload, separate freight owner settlement. Do not pay/reward or transfer cargo from geometry proximity. Existing economy contract prices and penalties not replaced.
- Patrol/survey/exploration/sightseeing: authorized waypoint list, observed discoveries through native knowledge/scene owner, optional photo/map notes where supported, stop at undisclosed new choice or unexpected hazard. No automatic revelation, generated-star pinning, encounter resolution, XP or resource award.
- Service stops/refueling/repair/recovery: owner-approved fuel kind, capacity, source price/cost and station; use MERA/VCSR and MIB12/13/D17, explicit authorization for spend and irreversible alterations; existing CSHT local maintenance is practice only. No automatic repair of actual vehicle or silent charge on approach.
- Repeatable route template: reusable map/edge IDs and revisions, desired travel mode/objective, checkpoint/stop conditions and optional authorized task refs, not a delegation grant or frozen cost quote. Each run binds actor/station, current vehicle/config/crew, scope, current graph/scene/encounter, authority and time/resource ceilings; changed cost/route requires review. Stop and return to ordinary play anytime. Accessible route and waypoint list, basic direct declarations, optional advanced pilot preview. Support routine pace one-step, bounded batch, until-next-choice per actual CEL profile; not unbounded unattended loop. Avoid reflex requirements, mandatory animated map, or task timers based on real time.
Separate personal practice from connected Cozy: practice uses private local stock/time, fictional/local fixtures and local-practice-grant. Connected scope requires actual participant/asset/campaign authority and owner receipts; local role selector is not secure auth. An explicit reviewed promotion/handoff (if supported later) cannot copy practice XP, stock, repairs, ownership or travel as canonical state. GM may approve native actions with real costs, not import fabricated practice outcomes. 

## 4. Bounded autopilot and state machine (proposal)
Route plan from R14 immutable graph/edge versions, typed costs, uncertainty and source profile; no route feasibility from display coordinates. Autopilot is optional installed capability and station grant. Guidance-only proposes path/waypoints; assisted mode may preview authorized controls; delegated execution only within explicitly reviewed eligible native actions. No automatic new route construction, dimensional jump, decision roll, hidden knowledge, irreversible advancement or new spend. Conventional FTL/Alpha/Beta/Gamma and Chaos-flight remain source-gated; R14 missing numeric table blocks automatic execution.
Suggested run states: draft → review → explicitly granted → active → paused / awaiting choice / encounter interrupted / recovery required / completed / revoked. Distinguish accepted step, rejected/stale, failed resolved native action and unknown result. Stop before first unsupported leg, invalidated route/map/profile, changed actor/station, blocked passage, missing sensor/eligibility, hazard/complication, new resource/currency cost, budget exhausted, ownership or irreversible operation, consent/GM decision, phase transition, disconnect, hidden/inactive, manual pause/revoke, invalid clock/chronology or arrival. Some stops occur after accepted step if native complication receipt; preserve that accepted cost. On rerun use same operation ID/fingerprint for uncertain prior result; if already succeeded reconcile cursor/budget/time from owner receipt exactly once, not execute. Conflicting payload same ID rejected, missing/ambiguous receipt recovery review. Persist grant reference and run/cursor revision, accepted snapshot and time, authorized role/route, pending IDs, receipt references, spend/time usage and stop reason. Never assume local UI save and remote owner commit atomic; local journal/checkpoint protects local state only. Checkpoint rollback cannot undo authoritative remote mutation. 
Candidate UI: persistent vehicle/crew, route leg count, current destination/checkpoint, actual vs projected position, next operation and applicable rule, remaining authorized time/fuel/credits/cargo, mode/pause indicator and stop reason; resume/review/abort, switch to encounter, accessible history and textual status. Preview current action diff and expected receipts. Do not reveal hidden route, contacts, hazard names or task counts; filter before queries, totals, exports, cache and accessible list. Use source rules, not imported trucking game reward systems. No unattended offline earning or time compression as free progression.

## 5. Integration contracts and tests
Candidate JourneyRunRef {runId,scope,asset/actor/station refs,grant/run/profile refs,routePlan/revision,expected owner versions,accepted checkpoint,cursor,status,stopReason,typed budget/usage,receipt refs,pending op fingerprint}; owner receipt actual time/resource/event refs, never shadow ledger. ModeHandoff references existing encounter/scene/asset and approved time cursor; projection can show state, not authorize mutation. Reuse actual CEL/APM and vehicle/Action/ECR adapters when source validated. Names provisional; I01/I02/I04 and R16 decide exact contract. C21 bounded live preview and interruption, C22 Cozy integration, C17–20 routes, C14–16 turn/GM, M06/M09/M11 map and author scopes.
Later implementation acceptance: explicit grant scopes/cost/time, exact budget boundary, user pause and revoke, hazard and new cost before action; owner complication after accepted step; resume from latest pose after combat; hidden tab no catch-up; no movement on render/frame rate; source time/round unresolved block; separate modes and practice save; receipt exact replay and conflicting ID; response loss and version/cursor recovery; source CEL replay accounting and timeEvidence after reopen; concurrent requests and reservation failure; owner execution ambiguous failure and true reconciliation; role-safe connected exports and cache; native save current/previous rollback and memory-only indicator; accessibility list/keyboard; actual browser and production owner tests later.
Original synthetic sequential fixture executed here. 16/16 checks passed. It checks preview immutability, cost/time application, replay, conflicting ID, version/route mismatch, inactive/hidden/paused/encounter/revoked, exact budget, pending response/reopen, new cost boundary and budget exhaustion. One local in-memory object simulates accepted owner+receipt atomically; NOT proof of native CEL concurrency, distributed durability, actual browser visibility, authorization, real-time numerical integration, game mechanics or freight settlement. No native engine tests run. Costs fictional.
```json
{
  "scope": "synthetic sequential local fixture, integer costs only; no production transaction, auth, browser, or real CEL/CSHT execution",
  "passed": 16,
  "total": 16,
  "tests": [
    {
      "name": "preview does not mutate accepted state",
      "pass": true
    },
    {
      "name": "first approved leg applies cost and time",
      "pass": true
    },
    {
      "name": "same operation replay is no-op",
      "pass": true
    },
    {
      "name": "different payload same operation rejected",
      "pass": true
    },
    {
      "name": "stale route stops before spending",
      "pass": true
    },
    {
      "name": "stale asset revision stops",
      "pass": true
    },
    {
      "name": "hidden foreground cannot progress",
      "pass": true
    },
    {
      "name": "pause retains velocity and clock",
      "pass": true
    },
    {
      "name": "encounter interrupts routine",
      "pass": true
    },
    {
      "name": "revoked grant stops",
      "pass": true
    },
    {
      "name": "exact budget accepted with unknown response",
      "pass": true
    },
    {
      "name": "pending response prevents new operation",
      "pass": true
    },
    {
      "name": "reopen preserves pending and receipt",
      "pass": true
    },
    {
      "name": "reconcile by same ID without extra spend",
      "pass": true
    },
    {
      "name": "new cost boundary stops",
      "pass": true
    },
    {
      "name": "insufficient authorization budget no spend",
      "pass": true
    }
  ],
  "final": {
    "location": "C",
    "time": 13,
    "fuel": 5,
    "receipts": 2,
    "budgetFuel": 0,
    "budgetTime": 0
  }
}
```
Reproduce in Node:
```javascript
function reference(){
 const tests=[],check=(name,pass)=>tests.push({name,pass:Boolean(pass)});
 const legs=[{id:"leg-a",fuel:2,minutes:5,destination:"B"},{id:"leg-b",fuel:3,minutes:8,destination:"C"},{id:"leg-c",fuel:1,minutes:2,destination:"D",boundary:"new-cost-required"}];
 const fresh=()=>({asset:"fixture-ship",scope:"personal-practice",routeRevision:1,revision:1,location:"A",velocity:[2,0,0],mode:"live",visible:true,grant:true,budgetFuel:5,budgetTime:13,fuel:10,time:0,cursor:0,receipts:{},pending:null,stopped:null});
 const clone=x=>JSON.parse(JSON.stringify(x));
 function step(s,{op,expected,routeRevision=1,legId,loseResponse=false}){
  if(s.receipts[op]){const rec=s.receipts[op];if(rec.legId!==legId||rec.expected!==expected||rec.routeRevision!==routeRevision)return "conflict";return "replayed";}
  if(s.pending)return "recovery-required";
  if(s.mode!=="live"||!s.visible||!s.grant)return "inactive";
  if(s.stopped)return s.stopped;
  if(s.revision!==expected||s.routeRevision!==routeRevision)return "stale";
  const l=legs[s.cursor];if(!l)return "complete";
  if(l.id!==legId)return "wrong-leg";
  if(l.boundary)return l.boundary;
  if(s.budgetFuel<l.fuel||s.fuel<l.fuel||s.budgetTime<l.minutes)return "budget-exhausted";
  s.fuel-=l.fuel;s.budgetFuel-=l.fuel;s.time+=l.minutes;s.budgetTime-=l.minutes;s.cursor++;s.location=l.destination;s.revision++;
  s.receipts[op]={legId,expected,routeRevision,revision:s.revision,fuel:l.fuel,time:l.minutes};
  if(loseResponse){s.pending=op;return "response-unknown";}
  return "accepted";
 }
 const a=fresh(),baseline=JSON.stringify(a);const preview=clone(a);preview.location="B";check("preview does not mutate accepted state",JSON.stringify(a)===baseline);
 check("first approved leg applies cost and time",step(a,{op:"1",expected:1,legId:"leg-a"})==="accepted"&&a.fuel===8&&a.time===5&&a.location==="B");
 const before=JSON.stringify(a);check("same operation replay is no-op",step(a,{op:"1",expected:1,legId:"leg-a"})==="replayed"&&JSON.stringify(a)===before);
 check("different payload same operation rejected",step(a,{op:"1",expected:1,legId:"leg-b"})==="conflict"&&JSON.stringify(a)===before);
 check("stale route stops before spending",step(a,{op:"2",expected:2,routeRevision:2,legId:"leg-b"})==="stale"&&JSON.stringify(a)===before);
 check("stale asset revision stops",step(a,{op:"2",expected:1,legId:"leg-b"})==="stale"&&JSON.stringify(a)===before);
 a.visible=false;const hidden=JSON.stringify(a);check("hidden foreground cannot progress",step(a,{op:"2",expected:2,legId:"leg-b"})==="inactive"&&JSON.stringify(a)===hidden);
 a.visible=true;a.mode="paused";check("pause retains velocity and clock",step(a,{op:"2",expected:2,legId:"leg-b"})==="inactive"&&a.velocity[0]===2&&a.time===5);
 a.mode="encounter";check("encounter interrupts routine",step(a,{op:"2",expected:2,legId:"leg-b"})==="inactive"&&a.cursor===1);
 a.mode="live";a.grant=false;check("revoked grant stops",step(a,{op:"2",expected:2,legId:"leg-b"})==="inactive"&&a.fuel===8);
 a.grant=true;check("exact budget accepted with unknown response",step(a,{op:"2",expected:2,legId:"leg-b",loseResponse:true})==="response-unknown"&&a.budgetFuel===0&&a.budgetTime===0&&a.time===13&&a.fuel===5);
 check("pending response prevents new operation",step(a,{op:"3",expected:3,legId:"leg-c"})==="recovery-required");
 const reopened=clone(a);check("reopen preserves pending and receipt",reopened.pending==="2"&&reopened.receipts["2"].revision===3);
 const recovered=step(reopened,{op:"2",expected:2,legId:"leg-b"});if(recovered==="replayed")reopened.pending=null;check("reconcile by same ID without extra spend",recovered==="replayed"&&reopened.time===13&&reopened.fuel===5&&reopened.cursor===2);
 check("new cost boundary stops",step(reopened,{op:"3",expected:3,legId:"leg-c"})==="new-cost-required"&&reopened.time===13);
 const b=fresh();b.budgetFuel=1;check("insufficient authorization budget no spend",step(b,{op:"1",expected:1,legId:"leg-a"})==="budget-exhausted"&&b.fuel===10&&b.time===0);
 return {scope:"synthetic sequential local fixture, integer costs only; no production transaction, auth, browser, or real CEL/CSHT execution",passed:tests.filter(t=>t.pass).length,total:tests.length,tests,final:{location:reopened.location,time:reopened.time,fuel:reopened.fuel,receipts:Object.keys(reopened.receipts).length,budgetFuel:reopened.budgetFuel,budgetTime:reopened.budgetTime}};
}
const result=reference();
console.log(JSON.stringify(result,null,2));
if(result.passed!==result.total)throw Error("Reference checks failed");
```

## 6. Disposition
R15 bounded study recorded. Propose foreground-only vehicle delegation, shared native owner history and explicit interrupt/recovery. No changes to application, existing testers, protected selector or gameplay canon. No HTML during research. Source-backed behavior vs provisional UI/state names kept distinct. Native CEL replay/usage and recovery ordering must be inspected/tested before integration; direct drive numeric rules, native units and station priority, raw Cosmos remain open. Next VCAM-R16 — synthesis, decision matrix, unresolved-rule register, contracts, acceptance gates and two-track design freeze review. Do not begin development before R exit; unresolved source bindings can be isolated as unavailable/fixture-only rather than invent canon. 
