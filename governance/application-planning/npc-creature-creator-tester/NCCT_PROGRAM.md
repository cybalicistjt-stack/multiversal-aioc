# NCCT — NPC & Creature Creator Tester
Date: 2026-12-02. Owner-directed plan registration; research-evaluation on-demand scope. Proposed program ID NCCT. Research first, then cumulative standalone HTML tester development. This plan is not a new persistent implementation lane, does not change CURRENT, and does not authorize production or Convergence changes. Development scope is standalone only under owner direction after research closure.
## Initial audit (static, not browser acceptance)
Owner-provided Multiversal_Convergence_24_CSHT37_Integration_Candidate(1).zip contains one 57,375,749-byte HTML. Embedded GM Playtest 43 and character workspaces and compressed corpus. Extracted counts: 1,427 original entity rows, 3,053 expanded entity rows (overlap, not unique), 13,325 gear rows, 943 reference-item rows. Outer blankNPC/fromBase/saveNPC require base creature/species/cast, save identity/persona text and HP/defense/initiative, revision checks and copy. GM projectCreatureEditor/Commit support cast and encounter placement, HP/defense/initiative, side/zone/wave/quantity, not independent reusable creature customization. Bestiary creatureResults/creatureInspector support search, facets, CR and dossiers. Anatomy/species shared payloads exist; not yet fully decoded/validated. Live CR estimator not verified. Preserve existing functionality and raw source.
## Prior work inspected
- CURRENT-referenced CORE26-CURRENT-01 at governance/application-planning/species-reconciliation/CORE_26_SPECIES_AUTHORITY_v1.0.0.json: 26 core species including Akwi; Morganthyr current, historical Nekron aliases; Ratman subordinate lineages.
- DB-004 reference DevelopmentBible/02-game-framework/creatures-npcs-and-species.md: distinguish species, creature definitions, archetypes, templates, instances; shared grants and source provenance.
- governance/application-planning/parallel-preimplementation/PPIA-02_CREATURE_NPC_EXPERIENCE_SPEC_v1.0.0.md: seven layers, eight profiles, thirteen inspector groups, 23 creature PDFs + Player Creatures; no restoration of sparse historical semantic database as authority.
- governance/application-planning/creature-ecology-wildlife/CEW-02_COMPLETION_REPORT.md: taxonomy/affinity/template/transformation roles; conflicts remain explicit.
- governance/application-planning/player-species/MVPS-03_COMPLETION_REPORT.md: normalized structural morphology and queries, external scale and locomotion/equipment owners.
- governance/application-planning/internal-alpha/feature-packets/MV-IA-F012_ENCOUNTER_BUILDER_AND_BALANCE_LAB.md: multidimensional pressure, deterministic simulation, uncertainties; no guarantee. Locate actual estimator in R17.
- Project/Feature/UI/Screen Bibles: canonical shared object/derived values/permissions, progressive disclosure, search, undo, draft/validation, relationships/reputation and inventory. OPS5 NCG Brain entry read at CURRENT pin 8f5baac1b5e7d273b23fde52c7122c9138b2b15d; targeted research as applicable, no authority substitution.
## Initial competitor evidence (documentary, not hands-on)
- D&D Beyond: scratch or existing monster template, basic stat block fields: https://www.dndbeyond.com/posts/1140-tutorial-how-to-homebrew-monsters-on-d-d-beyond
- Foundry PF2E/SF2E Creature Builder: scratch/existing actor, real-time sticky stat sidebar and recommended ranges: https://foundryvtt.com/packages/pf2e-creature-builder
- Foundry PF2E Monster Maker: roadmaps and manual drop-downs: https://foundryvtt.com/packages/pf2e-monster-maker/
- Spore: modular 228 drag-and-drop flexible parts: https://www.spore.com/creatureCreator
- Monsterbrew: import/edit/export stat blocks: https://www.monsterbrew.app/editor
- NPC Builder Toy Method: factions/relationships/secrets/location: https://npcwiz.com/
These are design evidence, not Multiversal rules or asset licensing.
## Product principles
One shared entity composition engine; persona is a role/overlay, not restricted to humanoids; distinction between reusable definition, variant, NPC persona, placement and runtime. Scratch without campaign. Quick/guided/expert progressively expose complexity. Library search, filters, source inspection, direct edit of local records and non-destructive fork of canon. Persistent anatomy, stat block, balance summary with reasoned warnings. Corpus-sourced modifications and stable references, explicit unknowns, no fabricated rule/effect/CR. Manual override visibly distinct. Preserve user choices on errors. No backend, no CDN, no paid services required for standalone; optimize payload with shared data, lazy indexing, no duplicate art. No consolidated or production changes in this program.
## Research (32 stages: original 30 plus R10A and R10B)
| ID | Stage | Deliverable |
|---|---|---|
| NCCT-R01 | Baseline freeze and reproducible audit | Hash CV24/CSHT37 ZIP and HTML, extract component/payload manifest; inspect NPC and creature workflows in a real browser; record coverage and failures. |
| NCCT-R02 | Existing NPC creator | Trace library, base resolution, copy/edit/revisions, validation, persistence, placement and data loss. |
| NCCT-R03 | Existing bestiary and creature authoring | Trace facets, dossiers, source stats, cast/encounter copies and creator-object workflows; distinguish actual definition editing from placement. |
| NCCT-R04 | Full corpus discovery and provenance | Inventory original 23 dedicated Creature PDFs plus Player Creatures, CSVs, recovered datasets, source coverage audit and live registries; reconcile duplicate identities and missing fields without inventing content. |
| NCCT-R05 | Creature taxonomy and type layers | Recover CEW-01 onward, CEW-TAX, categories, families, affinities, movement tags, templates, source conflicts. |
| NCCT-R06 | Species and playable conversion | Resolve CORE26-CURRENT-01 before historical lists; inspect MVPS/MCCS, Player Creatures, species grants, options and conversion constraints. |
| NCCT-R07 | Morphology grammar | Recover MVPS-03/MCCS-03/AXI body structures, regions, attachment graph, symmetry, limbs, manipulators, worn regions and structural queries. |
| NCCT-R08 | Scale, locomotion and senses | Recover scale owners, MVPS-04, terrain mobility, reach, natural senses and constraints; no morphology-based invented mechanics. |
| NCCT-R09 | Environmental ecology and adaptation | Recover habitats, climate, atmosphere, gravity, aquatic/subterranean/space, ecological roles, survival/adaptation mechanics and CEW ecology. |
| NCCT-R10 | Natural anatomy and capabilities | Audit natural weapons, armor, glands, respiration, organs, appendages, physical traits, innate grants and source-backed mechanical links. |
| NCCT-R10A | Comprehensive cross-species anatomical options | Owner-requested insertion after R10: preserve CHU-02.1 baseline; research and register expanded comparative anatomy and explicitly fictional structural proposals; integrate catalog into D02/D03/D08/D09/D13. |
| NCCT-R10B | Anatomical mechanics and synonym reconciliation | Owner-directed prototype profiles for all retained options, alias redirects and provenance, conditional numeric defaults, shared-system stacking and calibration; use NCCT-R10B_ANATOMICAL_MECHANICS_v1.0.0.json as the picker projection. |
| NCCT-R11 | Mutation and transformation | Recover mutations, forms, stages, lycanthropy, vampirism, templates, stacking, prerequisites and reversibility. |
| NCCT-R12 | Cybernetics and synthetic construction | Recover MSWI/DPL-13 and item augmentation records, replacement/installation slots, compatibility, power, costs, restrictions and grants. |
| NCCT-R13 | Magic, enchantments and supernatural modification | Recover spells, item enchantment vs innate enchantment, magic templates, costs, duration, stacking, curses and source constraints. |
| NCCT-R14 | NPC persona and social systems | Recover PPIA-02, relationships, reputation, factions, motives, secrets, schedules, social/investigation mechanics and visibility. |
| NCCT-R15 | NPC progression and archetypes | Audit attributes, background, AP/XP, skill/knowledge, ability trees, proficiencies, species options, simplified NPC rules vs full character rules. |
| NCCT-R16 | Actions, equipment and resources | Recover canonical actions/effects/conditions/resources, inventory, equipment fit, spells, gear, loot/harvest, summon and control contracts. |
| NCCT-R17 | Balance tool archaeology | Locate existing actual creature/encounter balance engine, source CR conventions, F012, fixtures, formulas, versions, limits and approved harness; distinguish tested code from prose. |
| NCCT-R18 | CR calibration and uncertainty | Compare known creatures, offense/defense, action economy, mobility, immunities, control, synergy, summons, phase changes and party/environment assumptions; identify unknowns and owner decisions. |
| NCCT-R19 | D&D Beyond and Monsterbrew | Compare scratch, copy, source browsing, stat-block editing, versioning, export, difficulty workflow and friction. |
| NCCT-R20 | PF2e/SF2e Foundry builders | Compare level/role roadmaps, real-time computed sidebar, recommended ranges, scaling, skills, spells and existing actor editing. |
| NCCT-R21 | Spore and procedural creature editors | Compare modular anatomy, placement, symmetry, editable parts, silhouettes, previews and functional feedback; separate visual inspiration from rules. |
| NCCT-R22 | NPC tools and campaign managers | Compare NPC Builder/Toy Method, World Anvil, LegendKeeper, other verified options: persona, relationships, locations, reusable templates and rapid creation. |
| NCCT-R23 | Point-buy and cross-genre editors | Evaluate verified GURPS Character Sheet, Hero Lab, Mutants & Masterminds and related tools for advantages, disadvantages, templates, augmentations and validation. |
| NCCT-R24 | Open formats and content libraries | Review import/export, search/facets, content licensing, offline performance, versioning and portable data; research only, no third-party content import without rights. |
| NCCT-R25 | Benchmark journeys and gap matrix | Run like-for-like scratch, variant, noncombat NPC, augmented nonhumanoid and boss workflows where accessible; document observed vs documentary evidence, errors, steps and omissions. |
| NCCT-R26 | Shared entity architecture | Define source definition, variant, persona, saved local draft, placement and runtime separation; reuse existing PPIA-02 profiles and canonical references. |
| NCCT-R27 | UX information architecture | Design quick, guided and expert modes, home/library, progressive disclosure, searchable choice pickers, persistent preview and contextual explanations. |
| NCCT-R28 | Anatomy and enhancement interaction design | Design body graph and accessible list alternative, part attach/replace/remove, preview/impact, grants, conflicts, custom exceptions and undo. |
| NCCT-R29 | Balance and validation design | Specify estimator adapter, live invalidation/debounce, evidence coverage, warnings, missing inputs, target CR guidance and manual override vs computed value. |
| NCCT-R30 | Research closure and implementation contract | Publish source map, decision matrix, schema/adapter contracts, prioritized UX flows, test fixtures, acceptance and unresolved decisions. No development before closure; seek owner judgment only for unresolved canon/scope. |
## Development (30 cycles)
| ID | Cycle | Deliverable |
|---|---|---|
| NCCT-D01 | Standalone foundation | Single offline HTML with home, library, drafts, navigation, theme, shared model and test diagnostics. |
| NCCT-D02 | Data ingestion | Embed or import source-backed deduplicated catalog with provenance, counts, coverage and version manifest; preserve original data; ingest NCCT-R10A anatomy supplement and original CHU-02.1 records without destructive merges; apply R10B active-picker projection and alias redirects. |
| NCCT-D03 | Search and inspect | Unified NPC/creature library, saved drafts, facets, pagination, source dossier, quick preview. |
| NCCT-D04 | Starting flows | Scratch, existing creature, Core 26 species, NPC/cast, saved build, template; edit local drafts or fork source safely. |
| NCCT-D05 | Draft and identity lifecycle | Stable IDs, revisions, auto-save/recovery, undo/redo, copy, delete confirmation, non-destructive migration. |
| NCCT-D06 | Quick creator | Few-step GM workflow with recommended or explicitly unknown defaults and usable stat-block draft. |
| NCCT-D07 | Guided and expert workspaces | Progressive disclosure, free navigation, optional steps, summary, keyboard-accessible inspectors. |
| NCCT-D08 | Body-plan selection | Source-backed morphology profiles plus custom plans; visual schematic and equivalent list. |
| NCCT-D09 | Body-part graph editor | Attach, remove, replace, mirror, count, position limbs/regions/manipulators; use R10A searchable grouped option catalog, scope/host filters, internal/external and material distinction, custom parts; detect orphan attachments and conflicts. |
| NCCT-D10 | Scale and appearance | Size/scale adapter, visual proportions, coverings, descriptive colors, portraits/token references; separate cosmetic and mechanical edits. |
| NCCT-D11 | Movement and senses | Movement modes, terrain, reach and sensory profile from approved owners; show unmet prerequisites. |
| NCCT-D12 | Environment and ecology | Habitat, environmental conditions, tolerances, adaptations, diet, behavior and ecological niche with explanations. |
| NCCT-D13 | Natural capabilities | Natural weapons/armor and physiology-linked grants, sourced stats and constraints; integrate R10B provisional effect profiles via shared-owner adapter, preserve source precedence, validate functional-system requirements and prevent duplicate grants. |
| NCCT-D14 | Base statistics and derived values | Attributes, saves, skills, proficiencies, HP/defenses, resources and rules-profile calculations. |
| NCCT-D15 | NPC identity and role | Names, pronouns, role, motives, personality, goals, biography, GM secrets and visibility; fast noncombat NPC route. |
| NCCT-D16 | Social and investigation links | Relationships, factions, reputation, testimony, knowledge, schedules and locations as portable refs. |
| NCCT-D17 | Abilities, actions and spells | Search and select canonical abilities/actions/passives/reactions, resources, scaling and prerequisites; inspect source. |
| NCCT-D18 | Equipment and inventory | Gear, loadouts, slots, sizing, fit, costs, loot and harvest refs; account for natural vs equipped capabilities. |
| NCCT-D19 | Mutations and transformations | Corpus picker, source-backed mutation grants, form/stage/template rules, incompatibility and reversal. |
| NCCT-D20 | Cybernetics | Body-part-aware installation/replacement, power/resources, stacking, costs, mechanical effects and removal. |
| NCCT-D21 | Enchantments and supernatural templates | Differentiate item/innate modifications, source rules, duration, prerequisites, compatibility and effects. |
| NCCT-D22 | Hybrid builds and interaction rules | Handle mixed modifications, stacking order, conditional grants, dependency invalidation and GM overrides with receipts. |
| NCCT-D23 | Balance adapter and live estimated CR | Reuse recovered approved existing balance code; calibrate R10B provisional effects; show base vs estimated vs GM-assigned CR and uncertainty; unavailable rather than fake values. |
| NCCT-D24 | Balance breakdown and target guidance | Show offense, defense, control, action economy and applicable recovered dimensions, contribution/delta, missing evidence and target guidance. |
| NCCT-D25 | Scenario and sensitivity lab | Bounded deterministic comparisons/simulations where supported, party/environment context and regression against canonical fixtures. |
| NCCT-D26 | Profiles, variants and conversions | Support PPIA-02 creature/persona/hybrid/swarm/summon/stage/modifier/playable-conversion presentation and safe source lineage. |
| NCCT-D27 | Preview, stat block and exports | Readable printable dossier, GM/player-safe exports, versioned JSON, round-trip unknown extensions and source IDs. |
| NCCT-D28 | Integration contract only | Produce and test adapters for later Convergence, GM cast, encounters, map tokens and character conversion without changing consolidated tester or app. |
| NCCT-D29 | UX, accessibility and performance | Real-browser desktop/mobile/keyboard tests, large catalog search, offline recovery, adversarial import, save/load and no dead controls. |
| NCCT-D30 | Standalone acceptance and handoff | End-to-end representative builds, source/CR parity, no regressions, standalone artifact and integration readiness report; separate owner decision for merge. |
## Cycle evidence and delivery
Research cycles: concise evidence artifact, exact source refs/version, observed vs inferred status, implications, unresolved items, next stage. No HTML until research closure. Every D cycle emits a cumulative self-contained downloadable .html file, e.g. Multiversal_NCCT_D01.html, never an isolated feature demo. Retain all earlier functionality and source data across cycles; automated focused checks plus actual browser workflows as appropriate. Include change log, test evidence, file hash, byte count, known limitations and exact next cycle. Confirm exact file existence before providing download links. Keep source findings and reproducible code durable in repository or authorized artifact store; no giant corpus duplication in every commit. Use compact context, batch related tests, no arbitrary owner confirmations or false completion. Every D cycle must open without network and run core creation/previous workflows; cross-boundary claims require real tests. Research closure before D01; D30 only recommends later integration; owner must separately authorize changes to consolidated tester.
## Status
R01–R10, R10A and R10B recorded; owner-directed anatomical catalog, synonym reconciliation and provisional mechanics additions bring the total to 32 research stages. Next R11. Development 0/30. Existing main and lanes unchanged. No full corpus coverage, browser acceptance, estimator parity or production readiness claim.