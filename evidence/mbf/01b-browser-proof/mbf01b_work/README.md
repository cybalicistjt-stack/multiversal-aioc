# MBF-01B source and verification

Baseline: exact MBF-01A SHA256 `45ceb8105a581890cad5e8172f6d98b8c46823d40e8654e63e0166e4d9cc8c5f`.
Rebuild from extracted archive root: `python mbf01b_work/build.py`.
Engine: `node mbf01b_work/test_engine.cjs Multiversal_MBF_01B_Tester.html`.
Browser: Python Playwright, preinstalled Chrome or Chromium; `python mbf01b_work/test_browser.py` runs offline set_content; `MBF_FILE_ORIGIN=1 python mbf01b_work/test_browser.py` checks exact offline file origin. Browser tests use virtual time to accelerate production, no application modifications.
Pricing: first additional unit cost equals base; each subsequent price is ceil(previous * 1.15), computed via exact integer arithmetic. Fixed batches all-or-nothing; Max respects credit and lifetime accounting headroom. Rates are potential CR/sec assuming continuous manual restarts. Two new operations start unowned. No managers, save, offline earnings or other enterprise families yet. No physical device, assistive technology or human study performed. Provisional arcade-only values and names; not tabletop canon. Large integer limit remains until later economy work.
