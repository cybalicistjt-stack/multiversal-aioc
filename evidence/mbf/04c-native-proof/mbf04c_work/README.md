# MBF-04C — 128-operation roster and progressive disclosure

Baseline: exact verified MBF-04B. This is a standalone arcade tester, not campaign canon.

Rebuild: `python mbf04c_work/build.py` from the archive root.
Engine tests: `node mbf04c_work/test.cjs` (historical fixtures included).
Local browser test: `python mbf04c_work/browser.py`; set MBF_NATIVE=1 to exercise file-origin storage with Chromium and Playwright. Local run used set_content + storage shim. Native acceptance is separate.

All 50 existing operations preserved; 78 fixed new definitions, eight per pathway. New tier requirements: 75/100/100/125 preceding units and 3/6/12/24 hours of completed production. Legacy tiers unchanged. Save v12 accepts v1–11. Empire shows owned operations; Enterprises shows owned + next per path, with a full-roster toggle. 1 MB standalone ceiling retained. No external dependencies. Balance values and generic later-tier artwork provisional; long-horizon/human playtesting not yet performed.

Checks: red test failed for missing roster (50 != 128), green 6/6; local browser 5 widths, 16 filters, disclosure, 200% text, migration and reload. See receipts/logs.
