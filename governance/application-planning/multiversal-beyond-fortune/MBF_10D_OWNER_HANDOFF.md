# Multiversal: Beyond Fortune — MBF-10D acceptance and owner handoff

**Decision state:** Technical private-playtest candidate verified; owner playtest and release decision outstanding. No public publication, paid service, native installer or main tabletop application integration authorized. OPS5 revision 770 selects 10D after 39 closed cycles.

## Final artifacts

| Artifact | Bytes | SHA-256 |
|---|---:|---|
| Multiversal_MBF_10D_Final.html | 655974 | `8384abf01a854c361805c1b3b290e86407aa0d8f1bf502bcfbd552ce1ed148e6` |
| Multiversal_Beyond_Fortune_Private_Playtest.zip | 657756 | `267402f0aa308bd671b0b4992ed267b81cd510e9b8ff9a66f25b2c42ce4ca854` |

The final HTML is the exact accepted 10B artwork-repaired game; the ZIP is byte-identical to the 10C native-tested temporary ZIP. No game or package byte changes after those gates. The ZIP contains the same HTML named Multiversal_Beyond_Fortune.html, START_HERE.txt and SHA256SUMS.txt. Reconstruct from verified 10A and 04D HTML using 10B build.py, then use 10C package.py with the final HTML hash. The repository source ancestry is `a6919455937289216a933d6ba1dcc18c90efc3da`, workflow `.github/workflows/mbf-10c-source-proof.yml` (historical rebuild and source archives). No further runtime dependencies.

## Verification

- 10A remote native run 47794461546: deterministic reconstruction, full simulated playthrough, engine/recovery/stress and browser regressions.
- 10B remote native run 47795865866: exact final game hash; 24 raster hashes, unchanged runtime scripts and four native suites.
- 10C remote native run 47799245892: exact final HTML and ZIP hashes; offline launch, actual JSON download, fresh-context import/cancel and native reload, at 1440/1024/768/390/320 px; zero page errors or network requests. Native proof archive SHA `4679c970cfc442b5dad23afa9d5fef7b40050b1cd66681e07f9c9595c69fa3c0`.
- Fresh 10D local final-byte checks: all 24 raster digests and script identity, 5 integration tests including 27 winning transcripts and 810 CR cap, 7 recovery tests and 14 historical initial migrations (v13–26), 5 stress tests and the full scripted playthrough. All passed. Reconstructed deterministic ZIP passes 4 packaging tests. Native evidence is reused by exact byte identity, not a new native run.
- Full playthrough from 25 CR: 128 operations, 14 realities, 128 managers, all 3 research ranks, 2 ascension ranks and 3 legacy nodes, six contracts, three restructurings and one prestige in 849616000 simulated ms (9.83 days). This is a scripted policy, not human playtime. 1792 automated jobs, 8-hour cap, offline/step accounting parity, backwards clock and safe integer ceiling passed.

## Included scope

16 enterprise pathways, 128 operations, 32 synergies, 14 realities, 1408 themed activity names, 1792 regional operation slots, 26 canonical player species, 17 specialist roles, 7 patrons, 21 contracts, 9 arcade mini-games, 27 collectibles, 24 raster images, 95 SVG symbols, v26 saves. Source-aware lore is distinct from arcade inventions. No claim of complete tabletop corpus coverage.

## Owner playtest checklist (not yet performed)

- [ ] Extract ZIP and open HTML offline on actual desktop browser. Confirm 25 CR start, clear navigation and playable first job.
- [ ] Buy enterprise units and hire first manager, then reload. Confirm income and save retention. Try an offline interval.
- [ ] Unlock additional pathways, recruit a specialist, accept/claim a contract and test regional progression.
- [ ] Try each of the nine arcade games, unlock collectibles and replay a victory without a duplicate award.
- [ ] Switch Rich/Quiet/High Contrast, reload and test keyboard navigation; test actual phone/tablet file handling and legibility.
- [ ] Export JSON, open a fresh copy in another browser/profile, import and compare progress; confirm cancel does not alter the save. Keep originals.
- [ ] Evaluate pacing and fun, art, readability, lore, and any defects. Record browser/device, action sequence, expected vs observed behavior and save file if useful.

## Release gates and limitations

Technical private candidate: PASS. Owner playtest: NOT RUN by owner in this conversation. Final rights review: PENDING (generated-art metadata incomplete; vector symbol rights documentation incomplete; earlier visual approval not release authorization). Physical mobile devices, macOS/Windows packaging builder, assistive technology and exhaustive contrast conformance: NOT RUN. Actual historical v1–12 saves unavailable; v13–26 tests use initial states, not every populated historical permutation. Human pacing remains provisional; full simulation does not exhaust every regional slot or faction/upgrade combination. Native file-origin persistence can vary by browser/profile/path; portable JSON backups are recommended. PWA and native wrappers are feasibility only. No public release approved.

## Owner decision

Pending. Options: accept private candidate and keep publication on hold; request specific fixes and retest; or separately authorize release preparation after rights and target-device review. Do not infer any of these decisions from a generic Continue. Do not publish automatically.
