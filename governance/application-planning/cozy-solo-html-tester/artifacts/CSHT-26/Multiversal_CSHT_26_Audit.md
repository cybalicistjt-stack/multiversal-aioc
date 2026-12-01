# CSHT-26 — Shops, stalls, inns, hospitality and enterprises

Owner-selected standalone tester, December 1, 2026. OPS5 revision 684; no production implementation authority. Predecessor HTML SHA-256 `e838028bbc77458560ab346b39ac04e0a1685ab2cdcff32d22449287f660bde5`, verified before development and restored to exact bytes after an accidental build-target collision. Actual predecessor portable save retained as `legacy25.json`. Prior historical reconstruction limitations remain in inherited audits.

## Source authority

Inspected native app repo `cybalicistjt-stack/Multiversal-app` at main commit `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`:

- `packages/contracts/src/deep-professions-life-simulation/business-enterprise-staffing-operations-contracts.ts` blob `c738d45115b4dad383a66a330c87dd0f41ea7b92`: source-scoped enterprise definitions; MIB-13 value, D17 asset, MIB-14 facility, APW/D26 project/time, Character-Actors and Social-Relations ownership; no automatic hiring, firing, income, payroll, or universal profitability.
- `packages/contracts/src/deep-professions-life-simulation/dpl-08-starter-library.ts` blob `e8216a4683126dcaf2ea0c066d168eea02e4bdbd`: retail, service, food/drink and production families; first source size row 1–2 employees, 500–1000 CR startup, 50 CR/day overhead, 150–500 CR income range. Customer Service DC 10, hiring DC 12, morale DC 10, oversight DC 12, restocking DC 10. Keep as review-only; no authorized CR-to-Marks conversion or automatic growth outcomes.
- `packages/contracts/src/cozy-economy-life-loop/cel-i04-starter-library.ts` blob `170e55d0835182339bb17ba77323521bbecb2d19`: workshop upkeep 200 minor Storm Coast Marks under a preauthorized-cost reference, arriving guest requires human choice. Tester uses amount but explicit manual confirmation, not native automation or a claimed preauthorization.
- Prior cycle CEL-02 MIB-13 price/availability adapter, native 500-minor inspection/reinvestment offer, MIB-12 bracket recipe, ICF/CEL-03 foodcraft constraints, SMB-05/MIB-14 home control and installed capabilities remain controlling local seams. Native simple bread supper exact ingredients unresolved, review-only. No native service calls or original source PDFs inspected this cycle.

## Implemented scope

A Lighthouse-start CEL-02 Marks life with claimed practice home control can interact with trading and guest desk at (3,3). One finite shift per life, explicit open (5 minutes), mandatory upkeep (200 minor, 15 minutes), close (5 minutes). No automatic day/shift rollover. A review token binds life, revision, market version, selected operation and quote checksum; rechecks at commit; no partial application on rejection. Every operation is recorded in existing receipt stream; no separately stored business or payroll ledger. Native price quote function reused even for clearly local prices. Refactored existing economy wallet/counterparty balance movement into shared `economyExchangeLocal` function; existing native offer receipts unchanged. The same Blackglass local merchant account acts as clearing pool for practice customers and helper, not individual customer or staff wallets. Retail asset transfer decrements carried bracket by exactly one and increments `enterpriseGoods.bracket` in that same merchant account. Meal consumes one practice portion for service; no second inventory. All currency transfer legs conserve shared balances. Budget reserve, spend ceiling, counterparty funds, ownership, visible reach and unavailable/reserved inputs gate operations. Time uses existing clock, no real-world accrual.

| Operation | Cash minor units | Time minutes | Conditions |
|---|---:|---:|---|
| Open | 0 | 5 | Claimed local home, Marks, desk, not previously opened |
| Upkeep | -200 | 15 | Open, source CEL-04 amount; explicit choice |
| Stall order | +500 | 10 | One unreserved crafted bracket; local price |
| Guest meal | +300 | 15 | One unreserved practice fish meal and powered foodcraft facility; local price |
| Guest lodging | +400 | 480 | One authored practice stay, explicit time and local price; not a general room capacity or booking engine |
| Helper shift | -200 | 30 | One fixture explicit voluntary agreement and payment; local wage, customer-service role reference only |
| Reinvest | -500 | 0 | Existing CEL-02 inspection/reinvestment offer; shared fulfillment state and native starter quote |
| Close | 0 | 5 | Open and upkeep paid; no repeat shift |

All except open/close/upkeep require paid upkeep. No automatic staff labor, skill, affection, ownership or productivity effects; helper is a local scripted consent record, not a recruited persistent NPC or full payroll engine. Lodging is a single atomic completed stay, not a live room assignment. No guest dialogue or schedule changes. Native inspection service yields its existing project intent, not an actual installed upgrade. DPL-08 growth, source startup/cost ranges and employment checks are review-only. No arbitrary orders, general shop stock catalogs, multi-shift enterprise, independent customer wallets, recurring wages, profit accounting, tax, investments/returns or automated settlement. Net shift cash excludes unrelated purchases, material valuation and facility installation; not profit. All customer prices, helper wage, geometry, time durations and one-shift bounds are local decisions. Existing credit lives remain unchanged; no conversion.

## Verification

- `node --test enterprise.test.mjs`: six red failures on predecessor for missing enterprise projection, six green unchanged after implementation. `node --test *.test.mjs test.mjs` on final source: 89 passed, zero failed (83 inherited + 6 new). See logs.
- `python run_browser.py`: ten inherited suites passed, 249 checks, zero errors. `python enterprise_browser.py`: 31 checks, zero errors, actual UI actions including map desk, explicit review/cancel, power gate, fish-to-cooked-meal-to-paid service, acquired brass-to-craft-to-sale, wage, lodging, upkeep, native reinvestment and exact save replay. 280 total browser checks; 369 combined. Offline Chromium `set_content`, not direct-file navigation or physical device/restart proof. No production readiness claim.
- Exact CSHT-25 save import/re-export unchanged. CSHT-26 schema `csht-recovery/11` selected only for accepted enterprise events; all previous schemas retained. No implicit grants. Example saved life from actual browser run: completed guest shift, income 700 minor, expenses 900 minor, net -200 minor. Altered receipt rejected in component test.
- Eight inherited modules byte-identical: asset-pack, social, resources, farm, husbandry, workshop, salvage and base. Economy module refactored to share wallet-clearing helper; new enterprise module uses it. Game, UI, template and build extended. Initial UI template anchor assertion aborted, and an accidental build to predecessor path was corrected by rebuilding CSHT-25 to its exact known hash before generating CSHT-26; no protected repository changes. Full rebuilt file exact SHA-256 verified.

## Delivery

Standalone cumulative HTML, rebuildable source/regression ZIP, audit, portable example save. Source-backed draft track only. Next owner-selected planned cycle CSHT-27 — Professions, research, study, teaching, arts, science and life skills. Keep native source rules and authority seams; no advancement without owner selection.
