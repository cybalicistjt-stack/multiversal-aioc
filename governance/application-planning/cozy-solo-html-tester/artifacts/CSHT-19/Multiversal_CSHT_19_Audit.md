# CSHT-19 — NPC population, routines, contacts and dialogue

Status: bounded standalone cumulative candidate; not a native product release or historical recovery certification.

## Baseline and scope

Owner `Continue` following CSHT-18 selects CSHT-19 in the 38-cycle standalone program. OPS5 CURRENT revision 684, product freeze false; only the draft CSHT evidence branch may be changed. The local CSHT-18 HTML matched its recorded SHA-256 `ba1da60f86bde3a472a79d2348a268a341245736a40b6ac63d55932abc165fa7` (81,077 bytes), repository blob `babefd6ba614b2a1c0ca15c8dd088576cdcf1df7`. No new player species or native product rules, no protected-main, CURRENT, LANES or CV24 mutation. Existing economy and assets modules were copied unchanged; game and UI modules extend the current standalone owner-receipt path. Historical CSHT-15 gaps remain documented in inherited audit.

## Native source reuse and exclusions

Application repository `cybalicistjt-stack/Multiversal-app` exact read head `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`. These are inspected source blobs, not assertions of executing native services:

| Source | Git blob | Applied seam |
|---|---|---|
| `packages/contracts/src/content-narrative-interoperability/cni-05-executable-dialogue-governed-action-binding.ts` | `3d03a95b2311c6894d78dd9c5d268f659fac43c5` | Nodes, explicit participant reach, eligible choices, missing/failed predicate rejection, effect proposals separate from execution. Bounded JavaScript adapter, not full graph compiler. |
| `packages/contracts/src/content-narrative-interoperability/cni-07-npc-continuity-relationship-callback-binding.ts` | `f7d8ece8d8bdb961ef95665e3af20e2b05b07440` | Re-encounter projection references the same NPC identity and existing receipt-derived relationship history; no hidden world or relationship mutation by callback. |
| `packages/contracts/src/social-relations/relationship-reputation-engine.ts` | `d6245fc1e02f5d4012255aa3042e8b964a1f613d` | Familiarity range 0–100, neutral 0, version starts at 1, duplicate event/version rejection, clamp, append-only history; intensity bands from MIB-09. Local adapter only, not full D25 port or all dimensions. |
| `packages/contracts/src/social-relations/mib-i09-starter-library.ts` | `66280671ea8bc5ecae89203b568d355add12caa1` | D25 remains relationship owner, profiles are definition-driven and not a universal scale; no reputation aggregation invented. |
| `packages/contracts/src/multiversal-npc-creature-studio/mncs-06-persona-actor-context.ts` | `d3e132395df58d7fbeb8a70965f83c37299f956e` | Persona context separate from objective world truth and social owner state; dialogue observations are authored fixture speech, not objective world changes. |
| `packages/contracts/src/multiversal-npc-creature-studio/mncs-20-continuity-resolution.ts` | `d6d634529192d20a055c4393777f59c0234f12d9` | Preserve stable identities and authoritative event history; no unresolved facts promoted to canon. |
| `DevelopmentBible/02-game-framework/creatures-npcs-and-species.md` | `c23432a74edc8d899f067848523f24c7e733e898` | Distinguish NPC instance from archetype/species and preserve authored schedule/location context and provenance. |
| `apps/client-ui/src/mtlc/scheduling-authority.ts` | `34fcb00a5f19e3bb4c6b40b851abe086275717b2` | Inspected and excluded: real group/calendar scheduling, not in-game NPC movement. |

NPC routes reuse exact reconstructed CSHT-18 route geometry (two 4-point loops per map, 15-minute game-clock phase). Ten stable authored sample identities bind to those existing route IDs and scene IDs. Names, occupations, remarks, +10 first-introduction familiarity and one-minute choice cost are new sandbox fixtures; not native NPC catalog records, canon speech, universal social rules or proof of native parity. Existing economic rules and data remain unchanged; no dialogue-triggered transactions or gifts.

## Implementation and acceptance mapping

- `social.mjs`: stable scoped owner reference from life + route NPC identity; named records, public fixture roles and route descriptions; contact history derived from accepted action receipts only. No second stored contact or relationship ledger. MIB-09-shaped directed edge NPC -> player; no reciprocal inference. Only first introduction has an authored familiarity event; repeat greetings do not grant additional points.
- `game.mjs`: same `apply` owner operation with global revision/idempotency check, fresh participant/scene/position check and preview token tied to life, revision, map, target, node and edge version. Choice selection is read-only until explicit owner action; no hidden UI state grants authority. Missing predicate on GM-only deal fails closed. Routine unlocks authored observation. Choices record reply, provenance, selection and event edge snapshot in one receipt, advance one game minute and do not touch stock, wallet, advancement or project.
- `ui.js` and `index.template.html`: People & contacts page, nearby people, contextual Talk buttons and clickable visible nearby map NPC, preview, conditional choices, known contacts, familiarity band, conversation receipt history. Close preview is not a gameplay event. Away or out-of-reach contacts cannot be talked to; known contacts do not expose remote coordinates. Public reference geometry is not authenticated secrecy.
- `csht-recovery/4` emitted only when a social event exists; no persistent social projection fields added. Restore replays receipts, compares exact receipt/projection values and rejects tampered reply. Prior /1, /2 and /3 save handling preserved; original /3 save loaded unchanged. Data is local structural replay, not authenticated storage. A conversation node remains active only if the latest accepted receipt is that NPC's non-leave dialogue choice; intervening actions restart the encounter.
- Existing 26-species roster, five maps, inventory, reservations, economy and asset cache retained. Ten NPC position fixtures tested over 96 game-clock phases on each map; no actor collision or inter-map NPC travel introduced.

## Verification

`node --test *.test.mjs test.mjs`: 41 passing, zero failing (33 inherited, 8 new). Initial missing public social interface test was observed red (see red19.log); first six tests written before code, two coverage checks added afterward; not a claim of per-assertion red-green proof.

Chromium offline `set_content` of exact full generated HTML: browser_test.py 23/23, inventory_browser.py 17/17, economy_browser.py 23/23, social_browser.py 20/20. Total 83 browser checks and 41 Node tests; zero reported page exceptions across suites. Actual sample /4 portable download and fresh-document import verified, as were separate lives, repeated introductions, conditional choices and actual inherited /3 economy save. Inventory and economy regressions rerun. Mobile width tested at 390 px, not physical-device testing. Inherited render test observed 60 intervals averaging 16.67 ms, 7,168 decoded-cache bytes, 75.6 ms startup in one small fixture run; not whole-game throughput or process memory. Direct file navigation still blocked by environment (`ERR_BLOCKED_BY_ADMINISTRATOR`); browser persistent restart unverified. No real native D25/CNI service calls or runtime NPC simulation exercised.

## Remaining limits

No full native NPC population or canon identity import, arbitrary dialogue graph authoring, generative dialogue, hidden objective truths, generalized predicate evaluator, faction influence, full reputation grid, bonds, consent-dependent romance, persuasion/check resolution, actor-to-actor custody or commerce bindings. Native full CNI-05/07 compiler, native MIB-09 service execution, native MNCS lifecycle, production authentication and canonical schedule data remain integration work. Existing NPC routes are local periodic fixtures, not full-day job/sleep/social plans or dynamic pathfinding. Re-encounters are a bounded callback projection, not a full continuity service. All original CSHT-15 parity gaps remain; this candidate preserves the exact available reconstructed CSHT-18 baseline.

## Reproduction

Archive contains cumulative HTML, sample /4 save, native source map (this audit), buildable source under `csht19/`, prior actual save fixtures, scripts and recorded logs. Extract into a writable directory; from `csht19` run `python build.py`, `node --test *.test.mjs test.mjs`, and the four Python browser scripts (`browser_test.py`, `inventory_browser.py`, `economy_browser.py`, `social_browser.py`) with Playwright and Chromium installed. The scripts may generate separate regression saves and overwrite the example save with a fresh fixture. To play, open the HTML locally, move to an NPC (e.g. Lighthouse cell 3,6), use Talk on the Local schedules list or People & contacts, introduce yourself, ask about routine, then ask for an observation. Use Export life to preserve progress. Sample save shows returning-contact history. Actual HTML and exact evidence identities must be backed on the draft CSHT track; keep delivering cumulative files every cycle.

Next selected by owner Continue: CSHT-20 exploration, foraging, gathering, mining, fishing and finite reserves. Inspect native D17, resource site, time, tools, ecology, and related domain contracts before extending; preserve the same owner operation and stock ledger.
