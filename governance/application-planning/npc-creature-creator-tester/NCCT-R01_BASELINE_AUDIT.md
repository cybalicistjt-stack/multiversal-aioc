# NCCT-R01 — Reproducible existing tester baseline
Date 2026-12-02. Research only. Owner's CV24/CSHT37 upload remains unmodified. OPS5 research-evaluation on-demand, NCCT plan PR #2073 open, no main/selector/product mutation. Status: bounded baseline evidence recorded; direct-file/persistence and normal iframe pointer acceptance remain unverified.
## Immutable input
Archive Multiversal_Convergence_24_CSHT37_Integration_Candidate(1).zip; 42,888,675 bytes; SHA256 a5c6c05caf3bb5720229f066a61afe178451d947e8adbf09eafef0e48a6b39fe.
Single member Multiversal_Convergence_24_CSHT37_Integration_Candidate.html; 57,375,749 bytes; SHA256 4fb4727bdee3546ef4e50f821fe0f3e1963652c17b09141c1eae7da0a13bdccf; CRC32 decimal 1655812959.
## Payload manifest
123 application/octet-stream script elements, 100 table-* payloads, 147 script tags total. Encoded payload character lengths (not decoded object sizes):
| ID | Length |
|---|---:|
| payload-facs | 2608792 |
| payload-economy | 692728 |
| payload-scenes | 4068816 |
| payload-study | 78436 |
| payload-scene-catalog-ids | 26404 |
| payload-legacy-map | 8637000 |
| payload-shared-blobs | 8605236 |
| payload-species-shared | 6690960 |
| payload-anatomy-shared | 10364 |
| payload-character | 1048692 |
| payload-gm | 1305048 |
| payload-downtime | 338708 |
| payload-recovery | 310836 |
| payload-corpus-version | 28 |
| payload-corpus-originalEntities | 779324 |
| payload-corpus-entities | 3051724 |
| payload-corpus-gear | 2501484 |
| payload-corpus-referenceItems | 282600 |
| payload-corpus-sourceViews | 295028 |
| payload-corpus-canonical | 9104 |
| payload-corpus-audit | 12968 |
| payload-corpus-missingGMTransport | 56272 |
| csht37-payload | 365292 |
## Actual browser observations
Chromium via Playwright, 1440x900; file:/// and localhost navigation returned ERR_BLOCKED_BY_ADMINISTRATOR. Loaded original unmodified bytes decoded as UTF-8 using page.set_content on about:blank; external HTTPS requests aborted. Browser storage unavailable banner. No claim of file://, persistence, or comprehensive offline certification. Outer GM/NPC creator navigation used normal click; iframe Find pointer timed out after visible/enabled/stable and scroll; keyboard Enter worked. Create/save/edit used DOM click handlers, not full pointer acceptance.
1. Home renders title and navigation; no pageerror captured.
2. GM > NPC creator loads native tool-gm srcdoc. No campaign selected, 4453 creature/variant references, 26 playable species, 0 saved NPC, 0 cast. Default 4479 results / 75 pages; five search categories.
3. Search Adult Red Dragon (Enter) gives two same-name creature choices; select first (creature:pdf-f107dd7fb19d6a); Create NPC from this base yields draft with name and public summary, provenance Dragons(1).PDF page 54.
4. Set name NCCT R01 Dragon, role Test guardian; save via DOM button. Observed "Saved NPC NCCT R01 Dragon · revision 1" and count 1; separate campaign placement control appears. Filter My saved NPCs, search name, select sole result, Edit saved NPC; name and role values preserved. No pageerror captured. Test context discarded, no source mutation or durable saved test NPC.
5. Content library opens normally; observed 4453 distinct creature/NPC/template IDs, 4480 source profiles (27 alternate variants), 184 additional harvest-only IDs, 26 Core species, 287 anatomy proposals, 3635 distinct source names, 13325 equipment/operational asset rows, 943 reference rows, 44 canonical item/ammunition objects. UI reports 18765 all-content results / 376 pages. These are runtime-reported counts, not independently verified unique corpus completeness. Distinguish names, IDs, profiles, facets and proposals; never count as interchangeable.
## Reproducible harness outline
Extract exact member, verify SHA256. Python Playwright chromium.launch(executable_path='/usr/bin/chromium', args=['--no-sandbox','--disable-dev-shm-usage']); new_context(viewport={'width':1440,'height':900}); new_page; register pageerror; page.set_content(original_html, wait_until='load'); click outer GM and NPC creator buttons; frame(name='tool-gm'); input[name=query].fill('Adult Red Dragon'); press Enter; #npc-source.select_option(index=0); get_by_role('button',name='Create NPC from this base').evaluate('el=>el.click()'); fill input[name=name], input[name=role]; click Save NPC to library via DOM; search saved name using filter npc; select and DOM click Edit saved NPC; assert input values. Fresh page, click exact Content library, inspect census. R02/R03 expand owner paths and normal UI/persistence proof where allowed.
## Static source observations
blankNPC returns identity/revision/name/pronouns/role/description/goals/notes/hp/defense/initiative/base. fromBase clones NPC as new ID/revision or maps creature/species/cast fields and source references. saveNPC requires nonblank name and base kind creature/species/cast; validates stale revision, integer HP 1–10000, defense 0–100, initiative -50–100 (optional), trims bounded text, then persistNPC. This confirms base-required scratch blocker and narrow mechanics. No scratch path verified. Current live record is not a full mechanical creature definition. Prior plan's creature-editor/Balance Lab audit remains to be verified in R03/R17.
## Regression obligations
Preserve all source IDs, alternate variants, raw provenance, same-name distinct identities, searchable catalog, any-creature NPC foundation, species/cast/saved NPC starts, independent no-campaign drafts, public vs GM-only fields, revision safety, existing campaign placement distinction, optional unknown stats. New scratch, anatomy and modification editing must not destroy these. Do not copy all unrelated embedded workspaces into standalone; maintain source-backed reusable data and lossless handoff. Test ordinary file launch, persistent reload, export/reimport, pointer and keyboard routes, mobile, creature definition authoring and balance adapter separately. Record unknowns, do not fabricate CR.
## Resume
R01 baseline complete for available evidence; remaining real-file/persistence/normal-pointer proof explicitly open for R02/R03 and D29. Next NCCT-R02 — existing NPC creator deep audit. No development or HTML deliverable until R30 closure.