# MRR-16 — Reality-specific physics and environmental hazards
Date: 2026-12-08. Owner-approved standalone source-only continuation. CURRENT revision 781, freeze inactive, MRR unregistered. No protected main or other program modified.
## Implementation
Exact MRR-15 archive SHA256 631edfb7df7ed142906fe211138efce830f9b663f5fdebdce10139e6f4c33763 recovered; every archive entry matched baseline directory bytes. Shared realm selector in conditions.cjs drives environment rendering selection and physics. Gravity/jump impulse/steer/slide seconds: medieval 24/9.5/11.5/.60, cyberpunk 24/9.5/12.5/.70, jungle 26/9.5/10.5/.60, spaceship 12/8.5/11.5/.60, wasteland 24/9.5/10.75/.50. Fixed-step engine applies new conditions based on pre-step position; position/velocity continuous, active slide retains original timer. Low and overhead barrier dimensions and 25 themed hazard labels vary by realm, same five collision/motion archetypes; hazard hints identify type and action. No new motion families or final hazard geometry/art. Planner uses minimum on-foot steering 10.5; mounted speed and skimmer override, zipline elevation/locked controls preserved. Six-chapter story and UISK-11 CSS preserved. Values are provisional arcade design, not astrophysics or tabletop canon.
## Verification
Baseline 103/103. Focused RED 1 pass/5 fail on actual prior implementation, GREEN 6/6, cumulative node --test *.test.cjs 109/109, zero failures, syntax checks all CJS pass. 64 route witnesses to 1400, 6272 cleared hazards, no rides/shield impacts; 1664 sampled scenes max 432 instances before avatar expansion. Chromium offline in-memory diagnostic assembly: 5 condition profiles x 3 viewport sizes 320x568/390x844/1280x720, airborne transition and slide comparison pass; ship height after 100 ticks 2.875 vs medieval 0. First browser slide fixture failed because previous airborne state was retained; reset between independent fixtures, original log preserved. Inherited rift probe rerun, 21/21 boundary cases pass. No page errors/network requests/horizontal overflow. Other inherited browser probes preserved, not rerun. Canvas2D observed. GPU actual execution, physical devices, file origin, storage persistence, sustained performance, human accessibility and all-seed/vehicle fairness remain unverified. No intermediate HTML generated. MRR-12 HTML remains exact SHA256 6b3a8d2449821f6cb140a401ed7e4e05a76c8a2cc1b54ef453bac5ac307cc732.
## Archive
Multiversal_Rift_Runner_MRR-16_Source.zip, 1442147 bytes, SHA256 770b5697fe76bae9c0a58e4728e13b83e38d2eb2677da31f48f1f188c5d62166, conversation file_0000000032648212b7e7c73662bac378; 206 entries, ZIP integrity pass, no HTML. Source bytes in attachment, not GitHub branch. Exact changed file SHA256:
- conditions.cjs 11ffce479e2381ddfaec1332df51f71ecf9ce07b916b81541ae6c87f50304698
- conditions.test.cjs 16123339e0bbecf8bf312cdfae732d3bc7cce5f3f4a7675627948ed72210b46e
- conditions_browser_probe.py 82182a87520b9abfb41fed496bf985440a336b271a0ed822c5ef335f92d9763e
- engine.cjs 84120db6d88437a4235cf3e52197652bf278ecf276caa59a826ca5ea70392304
- hazards.cjs f96f047c5c2bafc9dd1f9ed39acd0d6ec09eeaf7ba58badc49d068e68027974a
- difficulty.cjs 26497ee42069d7d4b91243f0b7e8f916da31b3dea1240ea016ec3c72fe8b11b2
- environments.cjs e456876d87bf4a1d2ee3d13cdaa0c3962e95f6439c741e9c2d5f74426a95e0ed
- app.cjs f53bd8b8119dc5001a2754523950c8fe91e59dadf8618177b0fda134879384e5
- shell.txt f3ad7b672dad88ae6b72802f572975c4365062ca2f5f311f82ef4b4ab91a7b80
- build.py 22490c1074051d6ed1c1336d0018220b25e77d86344627066b184df398ed6b0b
## Next
MRR-17 Core 26 species movement and ability source analysis. Recover exact MRR-16 archive. 16/24 cycles implemented; next HTML MRR-18. Formal OPS5 lane registration/protected-main publication outstanding.