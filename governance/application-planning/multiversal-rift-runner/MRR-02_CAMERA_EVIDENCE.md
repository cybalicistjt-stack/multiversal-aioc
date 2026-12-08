# MRR-02 — Third-person camera and perspective
Date: 2026-12-08. Owner-approved 24-cycle standalone candidate. No intermediate HTML. CURRENT rev 781 has no MRR lane and no product-start freeze. Branch work only; no main app or other program modifications.
## Changes
New camera.cjs presentation-only chase rig follows position, horizontal heading, elevation and speed; 60-degree vertical field of view; speed-adjusted chase distance; exponential smoothing, explicit snap/reset and reduced-motion path. Shared view projection matrix for WebGL2 and CPU perspective. Canvas faces clipped against near/far planes before projection rather than dropping whole intersecting faces. Existing fixed-step clock, PRNG, scene and mesh limit preserved. Browser load order camera.cjs then engine.cjs. No lane input or real curved track yet; runner is diagnostic box. Heading slope is flattened for camera placement (elevation retained), planned path integration and wall/occlusion handling are deferred. Canvas painter sorting is an approximate fallback, not equal to a depth buffer. No new asset bytes.
## Focused tests
Baseline source matched prior three Git blobs. node --test engine.test.cjs camera.test.cjs: 12/12 PASS (5 inherited, 7 new), 0 fail. RED on empty camera stub: 7/7 failed (missing behavior/API; not a deep mutation test). node --check engine.cjs and camera.cjs PASS. CPU/GPU projection math equivalence tested numerically, not actual GPU pixels. Static target smoothing tested at 30 vs 60 Hz, no claim of full moving-path cadence invariance.
Real Chromium in-memory canvas browser, 320x568, 390x844, 1280x720: Canvas2D diagnostic runner below center, changed pixels 38216/59714/189969 after lateral camera displacement, simulation snapshot unchanged, no page errors. Baseline browser probe still passed with camera load order. Actual WebGL2 unavailable even via independently tested changed ANGLE GL backend (BindToCurrentSequence failed); no deliberate remote CI or physical device tests. GPU shader compile/draw, loss/recovery and native device performance remain NOT_RUN. Browser test has a future GPU path but that path has not been exercised. No full game or installed app acceptance.
## Exact candidate blobs (matched local tested source)
- src/camera.cjs ad8f5c39098963416f21c446c816108be5945427
- src/camera.test.cjs 64b8613a6392b94f242f62f9c73ab550fdc8dad0
- src/engine.cjs 6a779ccd1da0aff97c1d9dd5e10cde9e58bb0c8d
- src/engine.test.cjs f2ce6602f001bf0a3bbc192cad679feca87612b9
- src/camera_browser_probe.py 5c4d1ab81172aa832692f0d7f93823dc863f1229
- src/browser_probe.py bd58f54b25647577b35299e3c8de7e14dfc84928
Run from src: node --test engine.test.cjs camera.test.cjs; python camera_browser_probe.py; python browser_probe.py (requires Playwright and Chromium).
## Next
MRR-01 GPU acceptance still open; MRR-02 source implemented and focused Canvas proof passed, GPU unverified. Continue independent MRR-03 three-lane movement and semantic swipe input on this source while preserving the GPU gate for a capable executor. Formal OPS5 registration/publication still outstanding; do not label as completed_verified. HTML only at MRR-06/12/18/24.
