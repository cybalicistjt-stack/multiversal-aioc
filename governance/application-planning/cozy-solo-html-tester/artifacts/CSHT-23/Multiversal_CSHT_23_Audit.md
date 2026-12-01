# CSHT-23 — Workshop implementation and source audit

Status: bounded standalone candidate, based on exact CSHT-22 HTML SHA-256 `0b0adeb3564faa2459d73b4309f57c112fe18604c751b79842cabc8303333735`. CSHT-23 HTML SHA-256 `ba30f8b2d3942fbabe52c5b66429937d52d63b61649346d2e6e1b65018b1a14b` (135505 bytes). Build script reproduces exact bytes. No native product mutation or canonical rule adoption.

## Source authority

Native Multiversal-app `packages/contracts/src/crafting/mib-i12-starter-library.ts` blob `c2b97515729f015952401f30569d54d3c25f0c47`: native lantern bracket recipe consumes 2 pieces of `material:lighthouse-brass-scrap` and produces 1 `item:lighthouse-lantern-bracket`; metalwork bench; default serviceable quality. `packages/contracts/src/crafting/crafting-deterministic-engine.ts` blob `cc4642584f3b8994a597f7b212ee3d00ed170639`: exact requirements, versions, D17 ownership and atomic output. This is a local adapter, not execution of the native distributed owner services. CEL-02 brass counts map to pieces in that specific profile. The 30-minute and 1-energy work cost are local fixtures; native score-based fine/masterwork qualities remain unimplemented.

Governed multiversal-aioc `governance/application-planning/ingredient-cultivation-foodcraft/`:
- `ICF-14_SOURCE_RECIPES.json` blob `286e86f495d95bbaec3a9e74b50c19f0a64a9778`: 8 culinary and 3 alchemy records preserved as review-only, since source ingredients are not exact quantity requirements. No free outputs.
- `ICF-12_CULINARY_RULES.json` blob `310f6789a2ec0cd4e6e5c47fa431b9e01d3735b5`: culinary effect authority. No canonical effects applied by practice food.
- `ICF-11_ALCHEMY_RULES.json` blob `a2f107e3ac94c027ee9750e69b079c80610819d2`: phased alchemy and conflicting preparation assertions; no canonical potion execution.
- `ICF-10_PREPARATION_PROCESSING_DERIVED_INGREDIENTS.md` blob `750929ddae52c6a10020a38bcd1cec0617eed8c7`: input identity and lineage; no universal yield/time or shelf life. Library breadth not imported.
- `ICF-13_PRODUCTION_RULES.json` blob `4798e25102e51caddeab156f775c556bdfb14c9c`: raw preservation scope; no unapproved composition or inferred shelf life.

## Executable local recipes

| Recipe | Inputs | Output | Game minutes | Scope |
|---|---|---|---:|---|
| Lantern bracket | 2 brass pieces | 1 bracket | 30 | Native exact quantity, local execution |
| Fish meal | 1 practice fish | 1 practice portion | 15 | Fixture, +2 energy only on explicit use |
| Dry herbs | 1 practice herb bundle | 1 dried bundle | 30 | Fixture, no shelf-life extension asserted |
| Neutral extract | 1 dried bundle | 1 inert vial | 30 | Fixture, not a potion or consumable |
| Mill grain | 2 practice grain bundles | 1 milled bundle | 20 | Fixture |

All cost one energy, require visible reachable workbench, exact unreserved stock and output capacity. Preview token binds life, revision, scene, station and recipe. Confirmation validates again, then applies one atomic mutation via existing receipt path; no independent stock/currency ledger. Bracket requires CEL-02 Lighthouse profile. All other stations are generic practice benches, not canonical alchemy/cooking facilities. Input lineage, source, time, energy, output identity and quality evidence appear in accepted receipt. Schema recovery/8 used only after workshop events; older saves preserved without granting items. No wall-clock progress. Existing capacity is a simplified unit-count limit, not mass/volume.

## Validation and recovery

Rebuilt HTML byte-for-byte. `node --test *.test.mjs test.mjs`: 69 pass, 0 fail (63 inherited + 6 workshop). Prior red23.log records six failures for missing workshop projection on predecessor; green23-focused.log records six passes. Fresh full node run green23-final.log. Inherited browser23.status records seven successful suites on same final HTML (170 checks); receipts and logs included. New workshop_browser.py: 26 checks passed, zero exceptions, offline Chromium set_content. Browser first attempt in resumed turn used incorrect inventory Use selector; fixed test harness only, no app changes; rerun passed. New browser cases include review-only records, category filter, context access, cancel, reservation, stale review, exact stock/wallet/time, receipt lineage, meal use, drying/extraction, mobile width and actual recovery/7 migration. Milling tested in component suite only; its test sets practice grain directly in isolated state and does not verify an end-to-end farming-to-milling browser flow. Full example save produced by actual browser download (recovery/8). Prior direct-file navigation was blocked by environment; this turn tested embedded full HTML, not direct file, browser restart or physical device. Six inherited domain modules (asset-pack, economy, social, resources, farm, husbandry) verified byte-identical to local CSHT-22 source.

Historical reconstruction gaps from CSHT-16 persist. No claim of full ingredient/recipe catalog, live source effect execution, alchemical check phases, native quality state, actual food expiry, storage preservation multiplier, crafting arbitrary recipes, or production readiness. Original PDFs were not directly examined this cycle. Preserve source ambiguity and local fixtures rather than silently invent canon. Next cycle CSHT-24: scavenge, salvage, repair and component reuse; consult LSS and Recovery authority before adding mechanics. Deliver HTML, source/evidence ZIP, audit and save each cycle; retain exact HTML in repository.

## Reproduce

Unzip to a folder. Run `python csht23/build.py` at package root; compare HTML SHA-256 above. From `csht23` run `node --test *.test.mjs test.mjs`. Browser suites: `python browser_test.py`, `python inventory_browser.py`, `python economy_browser.py`, `python social_browser.py`, `python resource_browser.py`, `python farm_browser.py`, `python husbandry_browser.py`, `python workshop_browser.py` (Python Playwright and Chromium at `/usr/bin/chromium` required). These write test saves and receipts; use a fresh extraction to keep originals.
