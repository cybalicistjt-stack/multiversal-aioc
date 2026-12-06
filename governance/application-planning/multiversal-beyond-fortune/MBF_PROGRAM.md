# MBF — Multiversal: Beyond Fortune

Owner-approved concept, 2026-12-05 (America/Chicago). Scope: lightweight standalone arcade incremental game; separate from tabletop and other OPS5 lanes. This program is reference, not a selector; CURRENT selects the work item.

## Gameplay
Start as an individual with a small credit balance. Shared arcade-only Credits (CR), distinct from campaign money. Sixteen independent enterprises: commerce, agriculture, mining, manufacturing, mercenary, criminal, magic, science, transportation, exploration, political, settlement, entertainment, technology, creature husbandry, paranormal. Each has 8–12 activity targets, cost/output curves, manual cycles, managers and milestone upgrades. Distinct optional mechanics and capped positive synergies; no mandatory cross-industry dependency. Independent reality operations remain running when switching views. Enterprise, research, reality and legacy progression are separate axes. Modular prestige previews exact losses/retention; never reset unrelated domains. Factions and source-backed recruitable characters, nine optional mini-games, discovery archive. No real money, paid services, live campaign effects or external AI dependency. Specific lore and species claims require exact sources and CORE26-CURRENT-01 when relevant; fictional arcade mechanics are not RPG canon.

## UXR source transfer — MBF-00A design review
- Application source: https://github.com/cybalicistjt-stack/Multiversal-app/blob/main/governance/application-planning/ui-skin-system/UISK_11_RAINBOW_IN_THE_DARK_SKIN_PACK_v1.0.0.md (UISK-11 v1.0.0; directly read).
- UXR-C07 Visual Token Contract (Library file Multiversal_UXR_C07_Visual_Token_Contract.json; relevant requirements retrieved; design-only, no real runtime/AT/human proof). UXR-F03A Art Direction Contract (Library file Multiversal_UXR_F03A_Art_Direction_Contract.json; requirements retrieved; research-design only). UXR-F02 Navigation Discoverability Contract (Library file Multiversal_UXR_F02_Navigation_Discoverability_Contract.json; relevant navigation and evidence excerpts retrieved; 0 human trials). Do not treat the UXR study as a completed product UI implementation. Future cycles use additional source excerpts as needed; F10R reconciliation not reviewed here.
- Dark foundation: void #050710, indigo #0B1020, slate #141B2E, nebula #1F2A4A, panel #0F1526, elevated #19233A, structural edge #34415F. Spectrum: magenta #FF3EB5, ruby #FF3864, gold #FFC44D, emerald #00E0A6, cyan #00D4FF, violet #9B5CFF. Darkness is structure; spectrum is illumination. Mostly opaque obsidian, quiet task surfaces, spectral glass for hero only, narrow edge film. No rainbow wash, continuous color cycling, or glow-only states.
- Proposed MBF domain expression: gold credits/commerce, emerald agriculture, cyan transportation/technology, violet arcane/research, ruby mercenary, magenta influence/entertainment; labels and glyphs carry meaning, status/focus protected. Distinct screens: Empire overview, Enterprises, Realities, Research, Legacy/Archive, settings via header. Mobile 4–5 visible destinations with explicit access to remaining functions, desktop sidebar; industry switcher, persistent credit total, purchase preview, collapsible detail, contextual help. 44px targets, keyboard, 200% text, 4.5:1 normal text and 3:1 large text/essential boundaries, reduced motion/transparency/distraction, high contrast, no horizontal overflow at 320/390px. Verify actual contrast/render and human tests separately. Reuse UXR principles, not 25 main-app route IDs or its permission model.

## Architecture and gates
Single-file HTML/CSS/JS/SVG, no external dependencies, no backend for initial game. Data-driven enterprise/reality catalogs, centralized credit ledger, deterministic elapsed-time/production engine, versioned validated persistence, UI projection, optional mini-game modules. Stable IDs, timestamp reconciliation including backwards clock, capped offline accrual with disclosure, bulk cost and affordability, large-number representation, no duplicate reward on reload. No real-time background timer dependence. Save/export/import with explicit destructive confirmation and recovery; storage denial degrades to portable save. No full asset corpus; procedural/reusable SVG, optional assets and licenses, target <=1 MB core HTML (measure, not guarantee). Each cycle preserves prior behavior, provides cumulative downloadable HTML and a reconstructable source/test package, checksum, exact changes, focused tests, browser/device evidence or honest NOT_RUN. Acceptance: offline file open, no network/runtime errors, responsive desktop/mobile, no negative credits or unintended resets, deterministic timer and save tests. No native release, external spending, product implementation or campaign integration without separate owner decision.

## Roadmap
40 development cycles in 10 stages, preceded by MBF-00A source review/registration. All scope additions are proposals within owner-approved concept; adjust balance after evidence. No successor begins before prior scope verification and CURRENT reconciliation.

### Stage 01 — Playable foundation
- MBF-01A: Dark Rainbow shell, credit ledger, manual commerce/mining cycles, responsive navigation
- MBF-01B: Shared enterprise definitions, bulk purchase and cost scaling
- MBF-01C: Managers, automated cycles, independent parallel timers
- MBF-01D: Save/load, export/import, offline elapsed-time catchup and recovery

### Stage 02 — Economy & core pathways
- MBF-02A: Commerce and transportation, trade opportunities and route bonuses
- MBF-02B: Mining and agriculture, deposits and harvest choices
- MBF-02C: Manufacturing and technology, efficiency and automation
- MBF-02D: Economy calibration, milestone upgrades, first-session pacing and exploit checks

### Stage 03 — Adventure & supernatural pathways
- MBF-03A: Mercenary and exploration: timed missions and expeditions
- MBF-03B: Magic and science: enchantments and research branches
- MBF-03C: Criminal and paranormal: heat and anomaly containment
- MBF-03D: Distinct mechanics, balance and cross-path progression regression

### Stage 04 — Society & remaining pathways
- MBF-04A: Political influence and settlement growth
- MBF-04B: Entertainment and creature husbandry
- MBF-04C: All 16 pathways, 8–12 activity definitions each; progressive disclosure
- MBF-04D: Cross-enterprise synergies, caps and no compulsory dependencies

### Stage 05 — Reality expansion
- MBF-05A: Reality registry, unlocks and independent parallel operation
- MBF-05B: Fantasy, modern, cyberpunk and post-apocalyptic content
- MBF-05C: Space, prehistoric and supernatural-horror content
- MBF-05D: Translimina and Dreaming Realms; source verification and cross-reality balance

### Stage 06 — Recruitment & identity
- MBF-06A: Manager roster, automation roles and assignment
- MBF-06B: Species/archetype source crosswalk and recruitable specialists
- MBF-06C: Manager progression, training, reassignment and stacking rules
- MBF-06D: Faction contracts, reputation, unlocks and conflict handling

### Stage 07 — Long-term progression
- MBF-07A: Enterprise prestige and preview/reset scope
- MBF-07B: Reality prestige and corporate restructuring
- MBF-07C: Research transcendence and optional multiversal ascension
- MBF-07D: Legacy tree, permanent bonuses and long-horizon balance

### Stage 08 — Arcade & discovery
- MBF-08A: Asteroid mining, rift stabilization and navigation mini-games
- MBF-08B: Spell formation, arena and hacking mini-games
- MBF-08C: Archaeology, market trading and creature discovery mini-games
- MBF-08D: Discovery archive, collectibles, source-aware lore and reward balance

### Stage 09 — UXR refinement & resilience
- MBF-09A: Navigation/task testing, information architecture, first-session guidance
- MBF-09B: Typography, icons, responsive art direction and accessibility derivatives
- MBF-09C: Performance, asset budget, elapsed-time and large-number stress
- MBF-09D: Save migrations, recovery, accessibility and desktop/mobile browser regression

### Stage 10 — Release preparation
- MBF-10A: Full playthrough simulations and progression/economy tuning
- MBF-10B: Content coverage, lore provenance, asset rights and regression sweep
- MBF-10C: Offline distributable HTML, optional PWA/native packaging feasibility
- MBF-10D: Owner playtest, acceptance report and release decision; no automatic publishing

## Supplemental graphics track
Owner requested planning Option A followed by Continue into GFX-01. See [MBF-GFX program](MBF_GFX_PROGRAM.md) and [graphics backlog](MBF_GFX_BACKLOG.json). Early visual foundation after 01D acceptance, content-aligned graphics through stages 02–08, GFX-18 gate before Stage 09. Original gameplay cycle IDs and standalone scope unchanged. GFX-01–08 precede 02A; GFX-18 precedes 09A. Owner visual direction decision remains required.
