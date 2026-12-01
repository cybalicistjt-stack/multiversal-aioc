# CSHT-24 — Scavenge, salvage, repair and component reuse

## Scope and authority

Owner-selected standalone tester successor to CSHT-23, not a native product implementation. OPS5 revision 684, product freeze false, draft branch `governance/csht-standalone-cozy-solo-plan`. Predecessor verified SHA-256 `ba30f8b2d3942fbabe52c5b66429937d52d63b61649346d2e6e1b65018b1a14b`. No changes to protected main, CURRENT, LANES or CV24. Recovered historical parity limitations remain; see inherited recovery, economy and resource audits.

## Exact source references

Native repository `cybalicistjt-stack/Multiversal-app`, revision `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`.

| Source | Git blob | Reused behavior |
|---|---|---|
| packages/contracts/src/loot-scavenge-salvage/lss-05-starter-library.ts | ad1fbb7d3da9aa18c97e1ef5b81a92787a3ea993 | Wreck-yard surface brass output, 2 pieces, authored depletion; no result for unknown derelict |
| packages/contracts/src/loot-scavenge-salvage/lss-06-starter-library.ts | db3fb349fb54e03ad0dd058453d00812b3ea9cf1 | Spent field generator, exact coil and casing plate slots, 1 component each, authored total-removal rule |
| packages/contracts/src/loot-scavenge-salvage/lss-08-starter-library.ts | 202ae27c3c78cae662243af65d5554e3fb98fb5a | Lantern brass cannibalization: damaged bracket, one used brass piece, preserve remaining lot, serviceable outcome |
| packages/contracts/src/loot-scavenge-salvage/repair-reassembly-engine.ts | 5ea7f6aee22835ea411003780161a6dac7af7b24 | Explicit condition and compatibility requirements, atomic target/donor transformation and owner boundary |
| packages/contracts/src/crafting/mib-i12-starter-library.ts | c2b97515729f015952401f30569d54d3c25f0c47 | Lantern repair reference and damage-history preservation |

## Implementation and local decisions

All three map sites are bounded adaptations on the Haunted Lighthouse map, not native Blackglass geography or native D17 instances. Reuse existing receipt/time/inventory authority. No second inventory, money, source-condition or parent ledger. Parent identities, removed slots, condition and depletion are derived from accepted receipts scoped to life and site. Shared carried stock and chest inventory gain four zero-initialized item keys; `salvagedbrass` is a separate local item key bound to the existing brass definition and used condition, not a second currency or an unrestricted substitute for generic market brass. The used classification is an explicitly local binding to bridge the source scavenging output and native repair donor requirement. The source scavenging fixture does not itself specify a condition. Coil and casing plate condition is unresolved. Only explicit local kit claims provide kit stock (one per scavenge/salvage site); the kit and claim are demonstration access, not proof of native permit, industrial capability, hazard resolution or tool asset. There is no native service invocation. Time and energy costs below are local testing decisions. The repair changes a fixed, uniquely referenced damaged bracket fixture to serviceable, not an arbitrary carried item or the crafted bracket stack. It does not produce a second bracket. It consumes one used brass piece, keeps the other, records source condition and target identity. No native condition-point conversion asserted.

| Operation | Inputs | Outputs / condition | Cost |
|---|---|---|---|
| Claim local access | One-time local site entitlement | 1 practice pry kit | 0 min, 0 energy |
| Surface recovery | Available local kit + unreserved pry kit | 2 used brass pieces, source depleted | 20 min, 1 energy |
| Selective coil | Available local kit + unreserved pry kit | 1 field coil, slot removed | 30 min, 1 energy |
| Selective plate | Available local kit + unreserved pry kit | 1 casing plate, slot removed | 30 min, 1 energy |
| Total teardown | Intact authored slot set + local access and unreserved kit | 1 coil + 1 plate; parent removed | 60 min, 2 energy |
| Repair target | 1 unreserved used brass piece | Same fixed bracket serviceable | 30 min, 1 energy |

Selective removal of both slots leaves a stripped remnant; explicit total teardown requires both slots intact, removes source only on successful atomic commit. Removed source is retained as an inert map/history marker. Local repair does not model native damage scaling, target custody transfer, installed component graph, repair skill checks, costs from MIB-13 or actual condition history on arbitrary inventory assets. Other native operations are review-only: rover sensor replacement/substitution lacks compatibility proof; fragment reassembly requires exact distinct damaged fragments and is not interchangeable with intact recovered coil; remote derelict lacks authored result. No generic salvage yield, universal hazard check, material prices, unmodeled component installation, canonical permit or wall-clock progress. The map workspace lists three local sites and blocks operation when not visible/nearby; map interaction itself honors visibility/reach, but listing is not a hidden-site discovery system.

## Validation

`node --test salvage.test.mjs`: 6/6 red on predecessor for missing projection, then green unchanged. `node --test *.test.mjs test.mjs`: 75/75 (69 inherited + 6 new), no failure. Browser: all eight inherited suites completed, 196/196 checks, plus 25/25 new salvage checks; 221 total checks, no reported browser exceptions. Full HTML offline Chromium set_content. Actual prior recovery/8 save imported without grants; new recovery/9 save exported through UI and replayed. Separate life total teardown, partial extraction, stale/cancel, inventory reservations, exact donor consumption, repair condition, provenance and mobile-width layout tested. Direct-file attempt was blocked by administrator; restart persistence and physical devices not verified. All seven inherited domain modules asset-pack, economy, social, resources, farm, husbandry and workshop byte-identical. Exact HTML rebuild verified. Source bundle includes prior fixture saves, regression scripts, logs and receipts. The first UI assembly attempt failed its template insertion assertion before browser validation; corrected journal section anchor, then successfully built and tested. No TDD claim for each individual UI interaction. Native service integration and full historical regression remain unverified.

HTML: 146074 bytes, SHA-256 `891a01e0461fec57e2f028015df211938330e8917eec7062364f6d289b99c0bd`.
Example save: SHA-256 `5e1631aedd6211e76cf075e2a79c1b372229d8562c958331b788109d880480b7`.

## Reproduction

Unzip, run `python csht24/build.py`, compare HTML SHA-256. From csht24 run `node --test *.test.mjs test.mjs`; run `python browser_test.py` and the eight `*_browser.py` scripts (Python Playwright, `/usr/bin/chromium`). Use a fresh extraction; browser checks overwrite test output files. Next owner-selected cycle CSHT-25: CEL-03 home/base/facility/rooms/utilities/decor; inspect native facility, room, map and ownership systems first. Preserve existing single inventory and time authority, deliver tested cumulative HTML, source/evidence ZIP, audit, example save and exact Git backup.
