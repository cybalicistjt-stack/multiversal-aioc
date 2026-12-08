# MRR-10 — Power-ups, shields and temporary abilities
Date: 2026-12-08. Owner-approved standalone source-only continuation. CURRENT revision 781, freeze false, MRR registered false. No protected main or other program changes.
## Implementation
Exact MRR-09 archive SHA256 1acace904ff2451b16b7978b3e01a7ae8ec662963a5def3981e5f0cbd1270bf0 recovered, 63/63 baseline tests. Three deterministic collectibles: Rift Shield (12s or one obstacle impact), Credit Magnet (8s, widened lateral/longitudinal pickup bounds, unchanged height bounds), Phase Veil (5s, halves chase closure from 1.2 to .6 units/s, no speed change). Effects fixed-step, repeat refreshes not stacks, different powers coexist, reset at new run. Shield consumes earliest contact, removes struck obstacle, no clearance reward, does not stop pursuit capture or second contact. Pickup applied after tick, cannot prevent same-tick impact. First pickup at 17, every 70 units thereafter, deterministic type rotation and seeded lane. Experimental tuning, not RPG canon. Original story content preserved. Rainbow in the Dark tokens retained, names/timers/next pickup lane and shield impacts displayed, distinct proxy glyphs and shield frame. No new assets or dependencies.
## Verification
Focused RED 0/8 on behaviorless adapter (missing APIs/behavior, not deep mutation proof), GREEN 8/8. Final node --test *.test.cjs 71/71, zero failures, all CJS syntax checks passed. Real Chromium in-memory assembled source with diagnostic guard enabled: 320x568,390x844,1280x720 all passed shield pickup/absorption, second collision, magnet, veil, pause, reset; no JS errors, external requests or horizontal overflow. Eight inherited browser probes pass after isolated reruns. Original obstacle shell test expected terminal collision after now collecting a shield; revised fixture starts beyond shield and adds explicit unshielded obstacle, retains collision assertion and moving hazard proof. Parallel rewards probe failed bank balance assertion; sequential rerun passed; exact cause unestablished. Original failure logs preserved. Canvas2D observed; actual WebGL2, file origin, reload persistence, physical devices, performance, human/AT and comprehensive solvability remain open. No real playthrough acceptance.
## Exact archive
Multiversal_Rift_Runner_MRR-10_Source.zip, 89505 bytes, SHA256 6094dc81bb0237ad87e75b66442bcc8778b9c7822ad8d7775b0e15f481e1d9e8, attachment file_000000008cb881fd9eb7034879e1b3b1. 81 entries, ZIP integrity pass, no HTML. Source bytes preserved in attachment, not committed to branch. Exact changed file SHA256:
- engine.cjs 9640bae83bf5d021ce74d10ea05167250f9fa217f252d0059fbbe56a67b07ab0
- chase.cjs 151a106ac9c049946f76e1f7aa387185d0d70f576f21e65c195e567b2063c451
- rewards.cjs 310ba653cc817703382b277f0e55fb8bf98a1c7c844b62112a7f80eb79a41fa4
- powers.cjs 42384c559bdbf41149f29e3db4eef6ac8888edc9509a5321fc1fb6724c9ceb1f
- powers.test.cjs ffcced59d972e31560f2d5d2c6e4a5527bbb6b12594e3d07528cd16fecb90089
- app.cjs 51f88238a0d4b229791da18f2e2f0489479002b2fab89586be83dbff265d28f6
- shell.txt a741c6a3381d1c4ee7bd7ae3f989682d0a78d75876c6f40f5ce6f331cf849c02
- build.py e5d2bca02a7616a28bf860afb978fd03f214d80f8b0f730786ab2c3e35f57d40
- powers_browser_probe.py 72e1eaf2169784c2d7fb961ddd1f6d0ddc38f1250e163c5620ec8affae96754d
- obstacle_browser_probe.py ccbaf67408c13331e1956437c02206146074eba5d717e88d91aa16d306b2dc0f
MRR-06 HTML unchanged SHA256 7eaab8fb9e5a8fe2b066432d86168159108b2163e67c05f85de826890c3f7ea0. Build guard retains output only 12/18/24 milestone names.
## Next
MRR-11 vehicles, hoverboards, ziplines and alternative traversal; recover exact MRR-10 archive. 10/24 cycles implemented, next HTML MRR-12. Preserve story and UISK-11. Formal lane registration and publication outstanding.