# CSHT-16 — cumulative recovery candidate audit

**Status:** playable reconstructed standalone candidate, not byte-identical CSHT-15 recovery. Owner authorized rebuilding after missing prior deliverables. OPS5 revision 684; draft CSHT track only. No protected-main or native application changes.

## Deliverable integrity
- HTML: `Multiversal_CSHT_16.html`, 52,083 bytes, SHA-256 `40be4c04ec317552b25cc4a3001625bfe131f2a476508d3588272c878dd959d8`.
- Example save: `Multiversal_CSHT_16_Example_Save.json`, 3,254 bytes, SHA-256 `de448de78c6674add7d86258d3a1d09600da7b76f51af5539c395aae7f9fd58e`.
- Historical CSHT-15 receipt: 597,456 bytes, SHA-256 `e01abfae82385d78714d4b88abcca81a2454978372f70f87615eb18f2a3c515d`; bytes and historical regression archive not recovered. Do not interpret this new file as that predecessor or assume the historical 308 assertions passed here.

## Recovery coverage and remaining gaps
| Cycle | Reconstructed candidate | Not recovered / limited |
|---|---|---|
| 01 | Named plan and current roster, provenance and explicit sandbox boundaries | Full source-to-feature inventory, CV24 gap mapping and original data ports |
| 02 | Personal dashboard, workspace navigation, goals, journal, responsive controls | Original detailed UI and complete accessibility audit |
| 03 | Three named starts, independent lives and portable state | Original opening-stock and setting source records; fixture values only |
| 04 | Explicit clock, season, daypart, weather, rest, schedule projection | Canonical upkeep and original event calendars |
| 05 | Core26 identities, fixture skill practice and training with persisted cost, cosmetic appearance | Canonical stats, proficiency, knowledge, abilities, equipment and advancement engine; unsupported mechanics not invented as canon |
| 06 | Authored survey/restoration project with prerequisites and costs | Original CEL source mappings and broader routines/projects |
| 07 | Deterministic recorded practice check, validation and rejection of unsupported operations | Canonical action resolver and all historical choices/check fixtures |
| 08 | Five recreated maps, semantic IDs, explicit doors and links | Original 55+ features, exact map IDs/geometry, editable external map import; no original maps claimed |
| 09 | Canvas renderer, zoom/follow, semantic fallback, responsive layout | Original map art, high-DPI/pan and layer optimization parity |
| 10 | Keyboard, click and touch direction buttons, pause, cancel animation, accepted position | Exact predecessor input guards; accepted movement is immediate, cancel only visual |
| 11 | Orthogonal route, wall/door checks, terrain-weighted time, explicit links | Route minimizes steps rather than weighted terrain; no full footprint, dynamic collision, original links/geometry |
| 12 | Current 26 names, Human/Elf partial sprites, 24 labeled fallback tokens | No original pixelAvatar port or production-ready species rigs; cosmetic gear only |
| 13 | Accepted-path interpolation, schedule-based NPC positions, reduced motion | Limited two-frame walking art and horizontal mirroring; no four-direction art or exact six original routes |
| 14 | Nearby doors/links, visible contextual inspection; no inventory or harvest mutation | Original contextual profile/feature IDs and trigger coverage; no general trigger dispatch |
| 15 | 30-ft visibility fixture, wall/door occlusion, per-map exploration replay, lighting/weather, opt-in generated ambience | Original v7/v8 save compatibility, exact fog geometry, full historical regression; local public file not authenticated secrecy |
| 16 | Reused asset verifier/cache, verified PNG bytes, import/export and dependency subsets, real rendering and fallback, browser timing | Real derivative lineage fixtures, installed device, process memory, full-game scale and production rights verification |

New save schema `csht-recovery/1` is explicitly incompatible with original v7/v8. Exported receipts validate against replayed state, not cryptographic authentication. Local-storage access depends on browser; portable import/export tested in fresh document. The fixtures are illustrative, not changes to Multiversal canon. Current roster source: CORE26-CURRENT-01, blob `95fedb74e626b3dcef73166558d0d5f3f2f7062f`. Program blob `b83fff9719455adc995e1c87c73b1cd799010982`.

## Acceptance evidence
- Node: `node --test game.test.mjs test.mjs` — 17 passed, zero failed. Eight prior asset tests retained, eight reconstruction tests, one portable SHA-256 test (compared to WebCrypto). Initial missing interface and portable digest red observed; not individual red for every assertion.
- Browser: `python browser_test.py` — 23 checks passed, 0 page exceptions. Real Chromium offline `set_content`, including actual file chooser imports and downloads. Direct `file://` navigation attempt returned `ERR_BLOCKED_BY_ADMINISTRATOR`; browser storage/restart unverified. 390px mobile viewport no horizontal overflow; not physical-device verification.
- Measured sample (small scene, not production performance):
```
Observed intervals: 60
Mean interval: 16.67 ms
Approximate rate: 60.0 FPS
Decoded cache: {"entries":3,"bytes":7168,"maxBytes":8388608}
Fallback reason: none
Startup: 67.4 ms
Actual process memory not measured.
```

## Usage
Open the downloaded HTML in a browser. Start a new life or use Wayfarer; focus map and use arrow keys/WASD, click visible cells, select nearby door/connection and press E. In Goals complete two surveys and one restoration. In Assets choose the 1 KiB budget to see fallback and restore 8 MiB for sprites. Import sample save from the top toolbar; export your own life regularly. Imported graphical packs must use the exported `csht-asset-pack/1` structure, PNG blobs, declared metadata, matching digest and valid atlas coordinates. All assets are internal-test-only fixtures. No network dependency.

## Continuation
This is the recoverable baseline for subsequent work if owner accepts the reconstruction; preserve the file and ZIP. Do not certify historical parity or advance a completed_verified claim. CSHT-17 inventory/custody scope is not implemented beyond read-only opening stock and fixture costs. The current candidate establishes a practical path to continuing without the lost predecessor.
