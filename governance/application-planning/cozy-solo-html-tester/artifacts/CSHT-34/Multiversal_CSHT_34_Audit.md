# CSHT-34 — Persistence, recovery, portable saves and hardware performance

Owner Continue; OPS5 CURRENT revision 684 freeze false; predecessor exact CSHT-33 Git blob 6f8e9779110726d4ce3cb5a2a73244286e00732c, commit b8f5b08e34885f7167d235436f82eddb5cab54d6. No native product or protected-main writes.

## Source basis
CSHT_PROGRAM.md CSHT-34 exit requires real supported browser restart, corruption/rollback, asset closure, stable position, receipts, clock and scene. DB-004 DevelopmentBible/01-architecture/asset-and-image-pipeline.md (DB-003 v0.1.0, 2026-07-26) requires digest verification, source/derivative lineage and required blobs/dependency references in backups. Reuses predecessor SHA-256, pack verifier, decoder, cache, receipt replay, movement and domain owner operations. Original predecessor source ZIP and complete inherited regression inaccessible.

## Local implementation and decisions
Separate workspace envelope csht-workspace/1, SHA-256 over generation and payload; existing per-life schemas unchanged. All lives replay in staging, duplicate identities/missing active rejected. Pack verifies source and derivative dependencies and PNG digest; browser path also decodes images before installation. Full archive preserves active life, all lives and active pack, including rights declarations, and existing single-life import/export remains. Two alternating local slots; no pointer update, write only inactive slot, readback, prior slot retained on quota error. On corruption choose newest valid generation but lock writes; explicit review to resume. Explicit rollback restores previous valid checkpoint as new generation; no auto-clock advance. Raw slot export; legacy key preserved, migration only after verified replay. Session snapshot detects changed local slots before writes; not atomic cross-tab transaction or cryptographic authentication. Local limit 1.5 million serialized characters/slot, portable 24 million, max 24 lives; inherited 2048 receipts/life. Large packs may require portable backup; UI exposes unsaved status. Portable import replaces workspace only after validation/confirmation; if local save fails, imported workspace remains in memory and status warns export. Existing pack remains workspace-global. Incremental map exploration visibility updates after one accepted action; multi-step routine or restore uses full replay. No world/asset schema migration.

## Focused evidence
- PASS: all four actual CSHT33 saves replay exactly
- PASS: full archive replay and active identity, pack dependencies
- PASS: digest rejects corrupt projection
- PASS: recomputed digest cannot bypass receipt replay
- PASS: duplicate identities and absent active rejected
- PASS: pack dependency deletion rejected even with recomputed envelope hash
- PASS: legacy workspace all-or-nothing and migration
- PASS: two alternating slots reopen newest and retain prior
- PASS: quota failure keeps previously valid slots byte-identical
- PASS: corrupt latest falls back, locks writes until explicit recovery
- PASS: both invalid stay locked and raw retained
- PASS: rollback writes previous as newer generation
- PASS: stale second-window writer rejected
- PASS: malformed legacy never partially installs a life
- PASS: incremental visibility matches complete replay on all example receipts
- PASS: no elapsed wall time or unaccepted state at restart
- PASS: archive size bounds and unsupported headers
- PASS: UI integration syntax and anchors

Core executed in V8 using JSON clone, UTF-8 and base64 shims for plain data; injected memory storage, not browser storage. Full inline JS syntax compiled. Actual four CSHT-33 examples replayed. Bench measured wall time in connector V8, not target hardware; no frame rate/process memory claim. {"incremental120MovesMs":233,"oneFullReplay120MovesMs":231,"visibilityEqual":true,"fiveFourLifeArchiveReplaysMs":244,"archiveCharacters":47249,"packEncodedPNGBytes":655,"packDecodedRGBABytes":7168}

## Outstanding
Chromium exists in local container but private repo bytes cannot be transferred through current connector/container boundary; no full candidate real-browser restart, file URL, DOM, hardware, complete inherited regression or source rebuild ZIP proof. No acceptance claim. SHA-256 detects corruption and replay detects inconsistent events, not malicious fully regenerated valid histories. Cross-tab check is optimistic only. Explicit user review required for rollback. Next CSHT-35 on owner direction, carry all evidence gaps forward.
