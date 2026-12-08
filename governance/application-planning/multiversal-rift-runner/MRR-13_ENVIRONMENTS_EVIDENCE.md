# MRR-13 — Medieval and cyberpunk environments
Date: 2026-12-08. Owner-approved standalone continuation. CURRENT revision 781, freeze inactive, MRR lane not registered. No protected main or other program modified.
## Baseline and implementation
Recovered exact MRR-12 ZIP SHA256 f6d1ca6e692d8499ad9458388b920eda675bc83fe79040c007780f8c255f5f4e. Baseline 85/85. Added deterministic environment profiles and procedural roadside lots, medieval timber/plaster houses, stepped roof proxies, towers, lantern windows; cyberpunk high-rises, window bands, neon signs and antennas. Distinct road and sky palettes. Scenery constrained outside both road branches; shared renderer and existing collision/obstacle positions unchanged. Medieval begins at distance 0; cyberpunk at 140 (The Neon Relay); currently cyberpunk persists after that pending MRR-14. Next environment may be visible ahead at boundary; portal/seamless transition belongs to MRR-15. Original six-chapter story and Rainbow in the Dark tokens preserved; realm label and environmental description added. No new canon, textures, final art, or external dependencies. No intermediate HTML generated; build guard allows MRR-18/24 only.
## Verification
Baseline 85/85. Focused RED 0/6 on stub (missing APIs; not assertion-level mutation proof; test subsequently corrected to use public pack export and populated gameplay fixture), final 91/91 PASS. All CJS syntax checks pass. Real Chromium in-memory diagnostic fixtures rendered both worlds at 320x568,390x844,1280x720, verified realm and chapter labels, no page errors/network requests/horizontal overflow. All ten inherited browser probes pass. Archived MRR-12 exact-byte probe still targets MRR-12 and is not counted as current regression. 64 on-foot witness simulations to 1400, 6272 obstacles cleared, no rides or shield impacts; 640 populated scene samples max 425 instances before app avatar expansion. These are sampled tests, not all-seed or human-run proof. Canvas2D observed; actual WebGL2, sustained rendering, physical devices, file-origin, persistence, full accessibility remain unverified. Screenshots are diagnostic fixture captures with overlay hidden, not uninterrupted gameplay. Canvas painter sorting may produce occlusion artifacts.
## Archive
Multiversal_Rift_Runner_MRR-13_Source.zip, 408914 bytes, SHA256 dc759d33f691cded03f526c7c50a24e88109cfdc37c669706b3026f411ad874e, attachment file_000000005ac8820ea122e242eeb62578. 149 entries; ZIP integrity passed, no HTML. Source preserved in attachment, not committed to GitHub. Exact changed source hashes:
- environments.cjs bfb72319469c649cf2ef834034d59f1cb751565bf434a7acadacabc20fbe938c
- environments.test.cjs 51b742c28a7fa86734760344e1543732ed1e46c10172a51f0b84454c944af1c9
- environments_browser_probe.py 7fd95a685ab715225f605def053877860ff12c7472eaa97042a3f22945b69d94
- engine.cjs 3f20041f7ea40c28d03c2366dc4ee0f5d690d2ce5559a6f993ad5862604d931c
- route.cjs 99a08e35145a92b28b7175e66cac0511197160a47f911d287984694e9f306829
- app.cjs 2c7ad7d8240fdb5d75ef7ff59113129e7d66bcad24cd8499c1c737734495de9b
- shell.txt 0dd5bc115527ecce8f61b13c9a8c617f4347099a372da0e761b6230fcdd2f1a1
- build.py c8797e22f45cf8f3abf973d586f40ac7efb5715792229b7b4d79fb00bec62f73
MRR-12 HTML unchanged SHA256 6b3a8d2449821f6cb140a401ed7e4e05a76c8a2cc1b54ef453bac5ac307cc732.
## Next
MRR-14 alien jungle, spaceship and wasteland; recover exact MRR-13 archive. 13/24 implementation cycles, next HTML MRR-18. Formal OPS5 lane registration/publication still outstanding.