# MBF-03D — Cross-path balance

Baseline: verified MBF-03C, SHA-256 `90add7559d78db7f538703a4833676cb83824af014339dd7e0f850ae7df223c8`. Candidate: 452910 bytes, SHA-256 `ed35cf7af62be6e3fb7434225dfb872db955abaf6e4b47da6de64618d0347fcb`.

38 businesses / 12 independent pathways. All 76 alternative profiles recalibrated: faster alternatives at most 105% of baseline CR/sec; longer alternatives at most 115%, while faster payout is smaller and longer payout is larger. Standard duration, reward, unit pricing and manager prices unchanged. Tier 2/3/4 require 25/50/75 predecessor units plus 10/30/90 minutes of completed production in that predecessor, including automated and offline completed jobs. Save v9 keeps old economy-1/2 job terms; new jobs use economy-3. Legacy eligible unlocks receive migration time credit; this is grandfathering, not a claim of historical playtime. Local saves are not cryptographically tamper-proof.

## Reproduce
From the extracted root, `python mbf03d_work/build.py`, `node mbf03d_work/test.cjs`, `node mbf03d_work/balance.cjs`. Browser: `python mbf03d_work/browser.py` requires Playwright + Chromium; `MBF_NATIVE=1 python mbf03d_work/browser.py` opens native file URLs instead of the local storage shim. `red.txt` and `red_gate.txt` record failures before the profile and gate fixes. `green.txt`, `balance_receipt.json`, `local_receipt.json` and screenshots record local verification. Native-file acceptance is separate. 

## Balance limitation
Deterministic 1s decision simulation, no offline time or tier expansion, starter-only capped at 25 units: commerce alone earns 349360 CR vs 437880 before at 60 min; parallel starters earn 4696061 CR vs 5133806 before. All 12 starter managers can still be hired within 15 min under the tested strategy. The new time gates constrain later expansion, not early access or cross-path treasury. No claim of optimal-play, human, or long-horizon balance. Dedicated graphics for new pathways remain pending GFX10. No other lane or production changes.
