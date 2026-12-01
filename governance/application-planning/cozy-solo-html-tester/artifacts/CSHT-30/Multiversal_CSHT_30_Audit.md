# Multiversal CSHT-30 — CEL-04/APM bounded routine automation

## Authority and scope
OPS5 revision 684; owner-selected standalone tester continuation. Protected main, CURRENT and LANES unchanged. Plan `governance/application-planning/cozy-solo-html-tester/CSHT_PROGRAM.md`: CSHT-30 one-step/until-choice/batch, fresh authority, time/resource ceilings, revoke, stop/retry and summary. Next CSHT-31: Vehicles/mecha/ships/mobile homes, cargo and maintenance. Exact CSHT-29 predecessor SHA-256 `2adbca4340818b416ce4662b628f71b125b386fff0ef469deccd9b43d4ee436e`, Git backup commit `99d812f19ca127ee1a5b49c8f63b91419364786b`. Verified predecessor bytes before and after development. Original CSHT-15 recovery gaps remain; no complete native-service parity or product authority.

## Source inspection
Application repository `cybalicistjt-stack/Multiversal-app`, head `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`.

| Path under packages/contracts/src | Git blob | Reuse |
|---|---|---|
| cozy-economy-life-loop/cel-bounded-routine-automation-engine.ts | cbe52f89d6ef7f55a62990cea8e129c690ccb584 | Source paces, budget stops, fresh authorization, reservation/owner execution seams, manual fallback and no indefinite autonomy |
| cozy-economy-life-loop/cel-i04-starter-library.ts | 170e55d0835182339bb17ba77323521bbecb2d19 | Check storage; top-off requires 1 measure native lamp oil; upkeep 200 minor Storm Coast Marks; guest choice human stop; source three-step limit |
| authority-control/automation-run-authority.ts | c8296baa5c0613725c8ee53f19e22a4033884a43 | Delegation subject, context, object selectors, fresh authorization, bounded run, paused/revoked/review states |
| authority-control/cozy-solo-core.ts | 5ada8882f3f90c8aa828c88f8ffc4f0d51d2855c | One-step/until-next-choice/bounded-batch; all mandatory stop classes; zero real-money budget; Personal-only scope and no AI mechanical authority |

This is a bounded local JS adapter, not execution of the native TS controller, native APM grant, APW campaign activity service or recovery port. Actual new gameplay operations are the already delivered local owner adapters; canonical source fixtures and local practice costs remain distinct.

## Implemented operations
`routine.mjs` defines a selectable whitelist. `game.mjs` routes each accepted step through the existing owner mutation functions (activity, farm, husbandry, workshop, enterprise), using the same stock, custody, game time, energy, project progress and economy state. No parallel resource, project or currency ledger. The storage check is a new nonmutating local inspection with 5 explicit game minutes. The original native lamp-oil top-off is visible but blocked because the tester does not possess an authorized mapping for its required item/unit. No substitute repair supply is invented.

| Step | Minutes | Energy spent | Resource/Marks |
|---|---:|---:|---|
| Check nearby storage | 5 | 0 | none; requires reachable reviewed storage |
| Wait | 15 | 0 | none |
| Rest | 60 | 0 | existing capped energy restoration |
| Restore surveyed fixture | 60 | 2 | 1 unreserved repair supply; existing project prerequisites |
| Maintain practice crop | 10080 | 1 | 1 existing 10-gallon irrigation allocation; existing growth check and complications |
| Care for production animals | 15 | 1 | 1 feed and 1 water; no companion care |
| Cook practice fish meal | 15 | 1 | 1 fish |
| Craft lantern bracket | 30 | 1 | 2 brass pieces; existing MIB-12 recipe |
| Pay existing shift upkeep | 15 | 0 | 200 minor Marks; explicit ceiling and existing open shift/budget constraints |
| Guest hospitality choice | 0 | 0 | always human stop, no automated choice |
| Native lamp-oil top-off | 0 | 0 | unsupported-owner-resource; review only |

## Delegation, execution and recovery
- Player chooses 1–3 steps, pace, game-minute ceiling (0–30240), energy spend ceiling (0–8), and minor Marks ceiling (0–600; only a CEL-02 life may approve positive Marks). Exact per-item resource ceilings are computed as sums of the selected inputs and displayed in the reviewed plan. The 5-minute inspection, all ceiling ranges and the exact-cell scope are local design decisions, not universal native parameters. Existing operation costs are reused unchanged; no new conversion.
- Review token includes life identity, revision, exact scene/cell, step list and bound targets, costs and limits. Explicit checkbox approval records grant, no game-time advancement. A fresh token and the existing owner readiness checks are required at each step. Movement away from the reviewed cell stops; return/review required. Workstation/plot/habitat/storage targets are bound at authorization, not silently replaced. No unsupported operations allowed; scope cannot expand.
- One-step click executes at most one accepted or stopped step. Until-choice and bounded-batch execute at most three steps, with the same mandatory stops. They are both foreground-only; the latter does not implement native bounded background mode. The explicit grant caps total steps. No clock or background scheduler, no AI, no automatic human consent, GM adjudication, ownership, irreversible advancement, publication, or real money. Unsupported classes not in whitelist cannot execute. Revoke terminates authority without undoing committed operations; pause requires explicit retry. A budget, missing input, scope/owner conflict or choice stops before the blocked operation. An accepted farm failure can stop after its legitimate costs/receipt; no automatic retry of failed cultivation. A fresh explicit retry can proceed only once next action is available and within the original grant. Hard barriers require manual fallback or revocation, not bypass. Currency ceiling cannot be increased inside a grant. Manual resource release or owner action remains available.
- Accepted steps append `meta.routine` plus the actual existing owner `meta` in the same receipt and same revision increment. Run state and budget usage derive from those receipts, not a separate ledger. Step costs are checked against actual owner mutations. Summary shows latest grant, queue, usage, next action and stop reason; older runs remain in the receipt log/export. Duplicate operation IDs and stale tokens reject. Save schema recovery/15 only for routine events; previous recovery/1–14 logic and exact receipt replay retained. Export preserves farm, husbandry and workshop fields if those operations were delegated. Example save is a browser export with a paid upkeep and stopped oil routine. No independent native asynchronous crash recovery/idempotency lookup, durable browser restart, actual multi-device sync or real-time operation cancellation proven. Synchronous clicks execute atomically in local JS; unexpected throw returns no new batch state, not an external partial transaction. No automatic settlement or offline unattended work.

## Verification and acceptance evidence
- `node --test routine.test.mjs`: first six tests failed against predecessor (missing routine projection); identical focused command passed 6/6 after implementation. Two extra farm/care and crafting/scope integration tests were added after implementation, not separately red-tested. `node --test *.test.mjs test.mjs` final **116/116**, 108 inherited + 8 new. No assertion weakened. Supporting TDD reference was not loaded; main TDD and verification skills were read.
- `python run_browser.py`: 14 inherited suites on exact final HTML all exit zero; 376 checks. `python routine_browser.py`: 35 new checks, final total **411/411** browser checks, zero browser exceptions. Initial browser test used incorrect reservation release selector `[data-release]`, timed out, corrected to actual `[data-inv-action="release"]`; no product change. Initial streaming execution unsupported and wrong template insertion anchor were corrected before full browser testing; no predecessor overwrite. Browser uses full HTML offline with Playwright/Chromium `set_content`, not direct-file launch or physical-device proof.
- Browser verifies initial no-run, no-cost review/grant, stale draft invalidation, no unattended progress, one-step/pause/resume, until-choice stop, revoke, time ceiling, reservation stop/manual release/retry, farm duration and owner receipt, unapproved and approved existing upkeep settlement, unsupported oil stop, exact recovery/15 replay and actual recovery/14 import, mobile viewport width, no JS page exceptions. Component tests additionally cover actual husbandry and bracket crafting, location scope, stale tokens and tampered receipts. Meal cooking is delegated through the same existing workshop adapter but was not exercised as a delegated end-to-end browser workflow in this cycle.
- All 13 inherited domain modules byte-identical: asset-pack, economy, social, resources, farm, husbandry, workshop, salvage, base, enterprise, profession, story, relationship. Only game/UI/template/build integration and new routine/test files changed. Rebuild produces byte-identical HTML SHA-256 `45f276768a115ae1653491b45fbdbb86444bce18eae9defada413cc8d60553b3`. Actual predecessor save imported/re-exported exactly in component test. All 527 combined checks passed; this is standalone verification, not full native acceptance.

## Successor
CSHT-31: inspect native MIB-14/SMB, D17, crew, boarding, movement, freight and maintenance owner contracts. Preserve asset identity, existing maps/cargo/ownership/time/economy; block unsupported movement and costs. Continue exact cumulative HTML with source/evidence ZIP, audit and example save. Historical reconstruction gaps remain disclosed.
