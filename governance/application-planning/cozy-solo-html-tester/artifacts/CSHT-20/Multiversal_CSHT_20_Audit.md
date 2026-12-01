# CSHT-20 — Exploration and finite resource sites

OPS5 revision 684; owner-selected standalone tester, not native-product implementation. Date 2026-12-01. Baseline: exact CSHT-19 HTML SHA-256 `7a68eb041844711d50974643bf525ee7fe8108efa46ca3a5d044d7c4b86e20d2`, Git blob `dd8217af5912a64c5a4d0b956a29fb9be6aa282b`. The inherited CSHT-16 reconstruction is still not certified parity with historical CSHT-01–15.

## Native source evidence and decisions

Native repository `cybalicistjt-stack/Multiversal-app`, pinned head `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`.

| File under packages/contracts/src | Git blob | Reuse or boundary |
|---|---|---|
| deep-professions-life-simulation/mining-resource-extraction-contracts.ts | c6ea08ef7fbaf705c5835de889891c2c4e3eae5e | DPL-06 exact source-scoped checks; DPL-06 projection is nonmutating; World-Hazard-Action owns site, D17 owns output. Unresolved checks must not be invented. |
| deep-professions-life-simulation/dpl-06-starter-library.ts | 3c7104323d218fc55f87fd7ff3d835980745f9d1 | Manual excavation Strength/Athletics DC 12, extraction Strength/Mining Proficiency DC 12, moderate density +0, one hour per excavation unit; pickaxe and prospector kit references, crystals listed for deep caves. Source explicitly leaves deposit depletion rate unresolved; not universal. |
| multiversal-systemic-worldplay-integration/mswi-04-ecology-population-runtime.ts | 3420a561cfad49bd214b4b1668136833dc47afed | Preserve World/Environment/MNCS owners, explicit authored transitions and time, no fabricated universal ecology equation. No population simulation introduced. |
| loot-scavenge-salvage/salvage-extraction-engine.ts | bc0a4eb366008449d95e04960764c9d95ad03451 | Inspection before mutation, source/profile scoped evidence and custody. No actual salvage teardown integrated. |
| loot-scavenge-salvage/lss-05-starter-library.ts | ad1fbb7d3da9aa18c97e1ef5b81a92787a3ea993 | Herb patch is an ICF/foraging handoff, not LSS loot. No authored yields. |
| deep-professions-life-simulation/dpl-10-starter-library.ts | 54d8720d2e193a4e161b50e78232e21863970116 | Fishing is a listed personal hobby; no catch-rate/gear rule inferred. |
| cozy-economy-life-loop/cel-home-base-production-loop-engine.ts | 1dfd87a096459f04a283f2e34648ec9503667615 | Existing CEL-03 foraging activity kind, not a complete harvest resolver. Farming is next cycle. |

This is a bounded JS fixture adapter, not execution of the complete native TypeScript services. No original Mining Rules.PDF was independently read in this cycle; the source references and exact DCs above are from the pinned native starter package. Preserve native ownership separation rather than allowing DPL-06/preview to create assets. Accepted local action creates a single receipt with both source depletion and inventory output; no second stored reserve or currency ledger. No hidden GM information claim. Exact source IDs, path, and policy appear in each receipt.

## Site fixture matrix

Existing map feature ID `gather-<map>` retained. New label and color only; geometry unchanged. Every success adds exactly one unit and removes one from the finite fixture reserve. No passive regrowth. Quantities, starting reserves, energy, issue and non-mining time values are authored here for the bounded tester, not canonical mechanics.

| Map | Method | Reserve | Output | Tool | Game time | Energy |
|---|---|---:|---|---|---:|---:|
| Haunted Lighthouse | fishing | 3 | fresh fish | practice fishing rod | 30 min | 1 |
| Lighthouse Annex | mining practice | 3 | raw crystal | practice pickaxe | 60 min | 2 |
| Lantern Post | foraging | 3 | herb bundle | field pack | 15 min | 1 |
| Kestrel Courier | gathering | 4 | repair supplies | field pack | 10 min | 1 |
| Utility Shaft | gathering | 2 | repair supplies | field pack | 10 min | 1 |

Fishing rod and pickaxe may be claimed once per life from the respective local site by explicit accepted action. No repeated claims or silent migration grants; new item types have zero opening stock. Field pack may be equipped but must be carried and unreserved; tools are not consumed. No tool durability rules invented. Inventory capacities, reservations and storage are the existing CSHT-17 fixture rules. Outputs have no authored commerce price, consumable effect or processing recipe in this cycle. Mining practice rolls two deterministic d20 checks with no character modifier in one 60-minute attempt. Both must pass; failure consumes time/energy but yields nothing and does not deplete. That is a **local practice policy**, not the source failure's 25% material loss. Native loss rounding, enhanced yield, survey/prospecting progression, facility-backed mining, hazards and genuine capability checks remain unresolved; no canonical adjudication performed. No automatic hazard roll. Fictional shore fish and herb categories are not species records or ecological population counts.

## Verification

- `node --test *.test.mjs test.mjs` — 51/51 passing (41 inherited + 10 new). Eight initial new tests had observed red due to missing projection, then green; two later checks added after implementation, not separately red-tested.
- `python browser_test.py` — 23/23; `python inventory_browser.py` — 17/17; `python economy_browser.py` — 23/23; `python social_browser.py` — 20/20; `python resource_browser.py` — 28/28. 111 total, 83 inherited + 28 new; zero page exceptions after repair.
- During actual browser regression, inherited animation sometimes computed negative path index when rAF timestamp preceded animation start. Reproduced intentionally with `drawScene(null,990)` at animation start 1000; `red20-animation.log` shows TypeError. Clamp interpolation to [0,1]; exact regression now passes. No gameplay movement mutation.
- Resource checks cover reach/visibility, read-only preview, confirmation/cancel, finite tool claim, reserved tools, exact stock/time/energy, depleted site rejection, rest does not replenish, stale/duplicate rejection, full capacity, two mining checks, failure and success, separate lives, and portable restore. No new currency grants or exchange. UI checks cover fishing, foraging and mining; gathering is component-tested. Full inherited browser suite rerun. Economy, asset pack and social modules byte-identical to CSHT-19.
- New resource events use `csht-recovery/5`; legacy 1–4 replay retained; exact prior CSHT-19 save roundtrip verified, zero new opening resource item grants. Resource reserves derived from accepted receipts, replay verifies receipt and projection. Sample is actual browser-exported life with depleted fishing site.
- Direct-file launch attempted, browser policy returned ERR_BLOCKED_BY_ADMINISTRATOR. Entire HTML tested using offline Chromium set_content; localStorage persistence across actual browser restart and physical devices remain unverified. Receipt replay is structural, not tamper-proof authentication.

## Use and rebuild

Open `Multiversal_CSHT_20.html` locally in a modern browser. Select a map resource marker within reach, then Interact or open Resource sites; Review a tool claim or harvest and Confirm. Choose Lantern Post in Begin a new life for foraging, Haunted Lighthouse for fishing, its annex for mining, or Kestrel Courier for supply gathering. Export life to retain state. Existing credit/Marks profile and economic rules remain intact. Source package contains build.py, index.template.html, modules, browser and component tests, fixture and legacy save inputs. Extract into a folder, run `python build.py` to emit HTML in its parent. Requires Node 22 for tests and Python Playwright with Chromium for browser suites (scripts use /usr/bin/chromium). No runtime external dependency. No native application or protected main modifications.

Next CSHT-21: farming, cultivation, greenhouse and irrigation. Read ICF, CEL-03 and relevant environment/asset sources before implementation; preserve resource site, inventory and clock ownership. Deliver cumulative HTML, buildable source/test ZIP, audit and example save, repository-backed HTML each cycle.
