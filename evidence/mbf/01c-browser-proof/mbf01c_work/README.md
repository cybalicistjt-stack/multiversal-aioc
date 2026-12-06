# MBF-01C — Managers and automation

Standalone cumulative tester. Open `Multiversal_MBF_01C_Tester.html` in a browser; no install or network required. Session-only; reloading resets.

Baseline: `Multiversal_MBF_01B_Tester.html`, SHA256 257ca958f5f9b7cb3af5ef4ef5095ba49a26152319605c216f7063e4f26e776e.
Output: Multiversal_MBF_01C_Tester.html, 31862 bytes, SHA256 ebd5ec621af1cc795cc6df396a2135b7092f39a437a88a061a469abf372ff278.

## Rebuild and test
From archive root: `python mbf01c_work/extend_engine.py && python mbf01c_work/build.py`. Verify the output SHA256 above. Run `node mbf01c_work/test_manager.cjs Multiversal_MBF_01C_Tester.html` and `node mbf01c_work/test_prior_engine.cjs Multiversal_MBF_01C_Tester.html`. Browser tests: install Playwright and provide a supported preinstalled Chrome/Chromium, then run `python mbf01c_work/test_browser.py` and `python mbf01c_work/test_prior_browser.py`; set `MBF_FILE_ORIGIN=1` for direct offline file testing. The local runner used offline set_content rather than file navigation.

## Design
Four one-time manager hires: Stall steward 50 CR, Prospecting foreman 120 CR, Outpost factor 220 CR, Quarry overseer 400 CR. Hire requires owning a unit; active jobs keep their frozen reward. Pause finishes the in-flight job; resume starts without paying again. All operations advance independently using elapsed time and batch chronological reservation of safe-integer capacity; grouped ledger entries represent elapsed cycles. No purchases or automation when accounting cannot reserve a reward. Costs and roles provisional, not tabletop lore. No reload persistence, offline earnings with app closed, roster reassignment or species bonuses yet.

## Evidence
New engine 8/8 and retained engine 8/8; both local browser suites pass 1440/390/320, zero unexpected requests and page errors. Local visual screenshot review; physical device, human usability, assistive technology and 200% text scaling not tested. Independent hosted direct-file proof pending at packaging.
