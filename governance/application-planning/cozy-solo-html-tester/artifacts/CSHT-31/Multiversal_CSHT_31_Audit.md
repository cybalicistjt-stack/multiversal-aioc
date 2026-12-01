# CSHT-31 — Vehicles, mecha, ships, mobile homes, cargo and maintenance

## Scope and authority
Owner Continue; OPS5 state revision 684, product start freeze false. Draft standalone branch `governance/csht-standalone-cozy-solo-plan`, predecessor checkpoint CSHT-30, repository commit `3dbcc47b472dd3175fc3f8fad698fe2cff6585e9`. Native app head `db8e2d9b9d6cbc72f4386f6af2a5b98d01936e7f`. No native application mutation or protected-main publication. Exact predecessor HTML SHA-256 `45f276768a115ae1653491b45fbdbb86444bce18eae9defada413cc8d60553b3` verified before work and again at closeout. Historical CSHT-16 reconstruction gaps remain.

## Source evidence
Native paths under `packages/contracts/src/` and exact blob identities:

| Source | Git blob | Use |
|---|---|---|
| `vehicle-platform-base/mib-i14-starter-library.ts` | `c62194a6f72f594f2f487975970cd6c043f7bd89` | Utility Rover, Primax RX-07 Hollowstep and Orrukhal Bastion-Class Carrier source capacities, crew and station references, review-only |
| `vehicle-platform-base/smb-06-full-vehicle-system.ts` | `5cc3e490b1e8cc0ef1d993f6c528fdcfce0ffdcb` | Single asset ID, active station grants, declared owner references and repair/travel boundaries |
| `vehicle-platform-base/oarc-06-game-ready-golden-cases.ts` | `f565cc9c807fe16aa61cf42b6d13d7f6f9f998b5` | Crew, cargo, operation/travel and project repair handoff references |
| `shared-assets/vehicle-crew-station-port.ts` | `2992457e0b82fdb1ecac53c4916abe6ac692af99` | Engineer, cargo and passenger station vocabulary, versioned grant/revocation and asset binding |
| `adventure-travel/smb-04-exploration-travel-survival.ts` | `a3b6a0d5364b6ae8f2516a8a394d24e0ba60cc78` | D28 travel, world navigation, committed owner results; no universal travel formula |
| `multiversal-engineering-refit-assembly/mera-07-repair-wear-maintenance-emergency.ts` | `062baf95b307f5572c931eaed97b9ef07416fb92` | MIB-12 compatible repair, permission/version and source parts; no universal repair/wear/service interval |

Original reference PDFs not directly inspected. Native services not invoked. Search for Kestrel Courier source returned no results; absence from search does not establish absence from full native catalog. No source-supported Kestrel route or freight quote obtained. Source review does not establish ownership or compatibility of a catalog reference.

## Implemented behavior and local decisions
- One local asset identity `csht:asset:<life>:kestrel`, shared by existing Kestrel and utility shaft maps; no additional ship ledger. A Kestrel-origin life starts aboard, as it previously did; new boarding actions require standing at the exact Lantern Post practice berth (2,9). Local berth is authored by this cycle, not a canonical world location. Disembark at gangway (2,9), two game minutes each, no fuel or fare. Deck transitions reuse original map links, route engine and game clock. Not travel between two world locations by ship.
- Existing Kestrel chest is cargo custody; 20-item practice capacity, not source mass conversion. Uses the unchanged inventory transfer and reservation logic; remote storage mutations blocked, cargo stays aboard on disembark. Cargo summary is local personal fixture projection. No additional stock, freight or currency account.
- Player explicitly accepts engineer, cargo or passenger station at the Kestrel station near (9,4); only one active station, grant bound to life and ship asset ID, release before disembarking. Station assignment/release has zero time cost. No pilot authority, AI crew, native station grant, NPC consent or global crew scheduling.
- Maintenance: engineer station and proximity required. Inspection 15 minutes/1 energy, then one finite practice service 30 minutes/1 energy/1 unreserved repair supply. Receipt-derived inspection/service state, no native component condition, integrity, fuel, service interval or repair outcome mutation. No repeated harvest of maintenance benefits. Canonical component repair stays blocked.
- Vehicle workspace offers read-only native catalog cards with source slot, power, crew, cargo and fuel values. No Kestrel stat mapping or new ownership from catalog selection. Rover/mecha/carrier operation, arbitrary vehicle purchase/build/install, mobile-home upgrades, authored travel and freight settlement are not implemented. Existing Kestrel interior already supports farming, aquaculture, workbench, rest, study and cargo; no new freely configurable ship interior.
- Explicit review/cancel/confirm, stale revision check, resource gating, separate life scope, receipt replay. Recovery/16 only when vehicle event accepted. Old recovery schemas preserved, including actual CSHT-30 recovery/15 imported/re-exported byte-equivalent in structure. Native economy not changed. All 14 predecessor domain modules unchanged.

## Verification
Focused `node --test vehicle.test.mjs` failed for all six tests on original code (`vehicle-red.log`), then passed all six without assertion changes (`vehicle-green.log`). Full `node --test *.test.mjs test.mjs`: 122 pass, 0 fail, including 116 inherited. Browser `python vehicle_browser.py`: 38 pass, 0 page errors (actual offline Chromium set_content). `python run_browser.py`: all 15 inherited suite subprocess exit codes zero, 411 checks; outer tool timeout after status recorded, individual result receipts available. Total browser checks 449, total component+browser checks 571. Direct-file navigation result from inventory browser receipt retained; physical device, durable browser restart, native integration and actual ship travel not verified. Example save exported by browser and imported into a fresh page, verified exact state replay. No unsupported operation accidentally enabled in browser checks. No change to inherited domain modules. `build.py` reconstructs exact HTML. Packaging retains focused test logs, all test source, fixtures and fresh receipts/logs. No claim of full commercial readiness.

## Acceptance disposition
Single asset identity, board/deck movement, local crew grants, existing cargo custody and local maintenance: bounded executable. Native authored travel/freight/repair: blocked pending source-supported owner results. Native profiles remain review-only. Roadmap checkpoint candidate delivered, not native implementation completion. Next CSHT-32 hobbies, games, sports, recreation and collections.
