# Multiversal: Mythragara — Metamorphosis (MMET)
2026-12-08 | MMET-01 | owner-scoped standalone game design | proposal branch only

## Scope and continuation
Owner requested a moderate-complexity Kirby's Adventure-inspired platformer, modern graphics, storyline, Rainbow in the Dark, actual Mythragara feature library, cumulative HTML testers only every six cycles. This is independent standalone game work, not Multiversal-app product implementation, canon amendment, release or persistent-lane activation. OPS5 bootstrap/current/lanes read from AIOC main; product start freeze inactive; content-design scope for this design cycle. No CURRENT/LANES mutations. MMET-01 foundation documented; MMET-02 next proposed. Future isolated implementation uses explicit owner scope and keeps protected main untouched. Each cycle records changed source, tests or design checks, limitations and successor. Only 06,12,18,24,30,36 publish cumulative offline HTML; no intermediate HTML exports.

## Source pins and boundaries
- CORE26-CURRENT-01, governance/application-planning/species-reconciliation/CORE_26_SPECIES_AUTHORITY_v1.0.0.json blob 95fedb74e626b3dcef73166558d0d5f3f2f7062f.
- CORE26-PRODUCTION-BASELINE-007 blob be946ff444bb735d127c6a38b0c5ce4227e2a993: Mythragara definition/register 1.2.0, current roster; tabletop certification does not certify this game.
- content-db/objects/mv-object-species-definition/mv-core-species-mythragara.json blob d38f93553e1b7b16167ff597823744ae4610d3bf; MVPS-20_SPECIAL_SYSTEM_BINDINGS_v1.0.0.json blob 54ef036d8eeebdda010aac6ce864c9ab4c71f90e, Mythragara.forms_transformation: base humanoid and authorized animal forms; hybrid derived; available form separate from active form.
- PPIA-05 RC-007 blob 960b7a7afa6477e1499353a5b360c2a4b21c7e97; OVC-008 blob f63c4090c8f1af71ba0f99eac2ab92139a81248d: normal form retains hyena-like head/muzzle, fur, mobile ears, digitigrade legs and tail.
- Mythragara vAlpha2.PDF, Library file file_00000000b834822fa9925a6386d35650 version 1, pages 2–5,19–28,31–35 directly inspected. Legacy source has overlapping trait names and costs, tier/form duration ambiguities; reconcile explicitly before final data mapping. No wholesale import of obsolete archetype/AP mechanics.
- Multiversal-app governance/application-planning/ui-skin-system/UISK_11_RAINBOW_IN_THE_DARK_SKIN_PACK_v1.0.0.md current main: exact visual palette and material direction.
- NCG OPS5 pinned source 8f5baac1b5e7d273b23fde52c7122c9138b2b15d README inspected, Kirby-specific search returned no results. No claim of NES research transfer or empirical proof yet.

## Game pillars
Responsive side-scrolling platforming; biological shapeshift rather than enemy consumption; form-specific collision, attack, traversal and sensory advantages; tattoo-based magic independent of ordinary animal-form spellcasting; recover clan identity; discover shortcuts and alternate routes. XP purchases independently selected feature nodes, not classes or AP. Starting animal form selected; later available forms unlocked with source-supported progression and game-local adaptation. Reusable form definitions, unlocked set, active form, derived hybrid, movement and cooldown remain distinct. No arbitrary enemy copies or energy drain solely for sustaining ordinary animal form. Transformation fails safely under obstruction/suppression, no loss of resources on rejected transition. Prototype timing and XP values are game-local, not tabletop amendments.

## Proposed storyline: The Stolen Ink
A Gauntlet competition in Old Vertigon is disrupted by a form-altering wave and stolen tattoos. Protagonist wakes bearing ancient pack glyphs, tracks the source through districts, wilderness and an experimental facility, rescues clan members and defeats artificial hybrid guardians. Proposed antagonist is a rogue researcher using stolen clan magic to force permanent externally controlled forms. Theme: freedom to determine what you become. Existing source hooks Gauntlet Rising, Tattoos of Forgotten Blood, Shadows of the Silent Claw and Trial of the Totem inform original fictional events. No new canon asserted.

Proposed campaign (six regions; target 18 short stages, adjustable): Old Vertigon rooftop Gauntlet (movement and shifting); Neon North alleys (stealth and graffiti); Veridokka wilds (tracking/vertical traversal); flooded industrial undercity (swimming/infiltration); Out-By Totem trial (derived hybrids and pack coordination); metamorphosis facility (suppression, final confrontation). Bosses are original game-local designs. Checkpoint-based narrative chapters; optional revisits and hidden glyphs.

## Feature mapping candidates (not final balancing)
Source sample Big Cat -> fast pounce/stealth; Wolf/Canid -> track and charge; Raptor/Bird -> flight/recon, unlock gating; Serpent -> constriction/climb/swim, smaller collision; hybrid -> derived traits, natural weapons and resilience. Humanoid -> wall-run, talk, interact, graffiti. Advanced size/aquatic/mythic configurations conditional on source.
Shapeshifting Mastery -> faster transitions; Urban Acrobat -> wall traversal; Adaptive Shapeshifter/Hybrid Form -> combined morphology, reconcile naming and requirements; Death-Defying Athlete -> fall recovery; Athletic Charge -> dash strike; Urban Ghost -> decoy; Graffiti Resonance -> selectable tattoo boosts; Artistic Fury -> flash/disorient with reduced-flash option; Form Resistance -> shorter involuntary form effects; Clan Bond, Linked Senses, Coordinated Leap, Howl of the Clan -> companion interactions; Hybrid Apex and Endless Instinct -> late game optional upgrades. Defensive Lines/Fadepaint/Strikeglyph map to shield, stealth and attack. Preserve limitations (animal communication/traditional spells restricted; tattoo powers available in forms; focus disruption). Source says ordinary animal form can persist indefinitely; no mandatory drain, while rapid shifts may cause fatigue. A distinct real-time balancing ledger required before values become playable.

## Rendering and input
Modern illustrated 2.5D side-view: articulated layered vector/sprite rigs, fur/muzzle/ear/tail silhouettes, joint deformation and matching tattoo identity across shapes, parallax architecture and foliage, baked lighting gradients and limited particle pools; high-readability collision silhouettes. Canvas2D initial offline runtime with cached art and sprite atlases; consider GPU only after profiling. No pixel-art-only or generic colored rectangles final. UI follows UISK-11 dark foundation #050710 #0B1020 #141B2E #1F2A4A #0F1526 #19233A #34415F; accents #FF3EB5 #FF3864 #FFC44D #00E0A6 #00D4FF #9B5CFF. Darkness structure, spectrum illumination; non-color cues, high contrast and reduced motion, no rainbow cycling. Target 60 fps on capable devices with adjustable resolution/effects and 30 fps fallback; unmeasured until tested. Touch landscape with held multi-pointer controls, pointer capture, touch-action none on control surface, context-menu suppression there, pointercancel/blur cleanup; keyboard remap; no long press menu or sticky inputs. Responsive HUD: vitality, selected/active form, tattoo cooldown, objective, XP; compact quick swap plus form wheel; pause/settings.

## Roadmap (36 cycles)
01 foundation and source pins
02 feature-library reconciliation, stable IDs, source-to-game adapter
03 narrative script, map topology, first stage and boss design
04 input, physics, camera, collision and movement implementation
05 humanoid/animal rigs, shift state machine, palette, lighting and initial enemies
06 cumulative tester 1: polished first playable Old Vertigon stage, actual form-dependent paths, enemy, checkpoint and initial story
07 XP and unlock graph
08 feline and canid traversal/combat depth
09 tattoo magic and graffiti puzzles
10 enemy AI, damage and feedback
11 Gauntlet boss, dialogue and checkpoint persistence
12 cumulative tester 2: full first chapter, progression and boss
13 avian form and aerial routes
14 serpent and underwater routes
15 enhanced senses, stealth and secrets
16 hybrid derivation and safe shape-space constraints
17 Neon North/wilderness stages and boss
18 cumulative tester 3: expanded forms, routes, region progression
19 pack companion and clan bond
20 coordinated puzzles and pack abilities
21 Out-By trials and advanced hybrid upgrades
22 anti-form magic and countermeasures
23 flooded district/late game levels and bosses
24 cumulative tester 4: multiple regions, pack and hybrid systems
25 final facility and antagonist encounter
26 campaign completion, alternate routes and replay
27 illustrated scenery and animation pass
28 sound/music (original or rights-cleared), touch accessibility
29 save migration, recovery and balance
30 cumulative tester 5: end-to-end campaign
31 art consistency and silhouette refinements
32 combat/physics regression and progression reachability
33 mobile layout, held-input and performance budget tests
34 offline portability and save recovery tests
35 final balance, accessibility, playtest findings and defect repairs
36 cumulative tester 6: final standalone candidate, source handoff, verification report; device/owner acceptance separately reported

## Acceptance
At each six-cycle gate self-contained HTML opens offline, playable title-to-stage flow, actual graphics and interactive gameplay; automated state/geometry/source mapping checks plus actual browser smoke and touch/keyboard checks where available. Never claim real-device or commercial readiness from mock tests. Gate 06 must show at least two distinguishable configurations with mechanically different route, visible morph animation, combat, narrative intro, checkpoint, and modern art. Final target campaign complete, saved/reloaded progress, no blocked mandatory route, six cumulative exports total. Current state: design only, no code/tester/runtime proof. Decisions on exact story, region names, 36-cycle count, initial rendering architecture and adaptation values are proposed design choices. No blocker to proceeding with source reconciliation; full feature inventory not yet extracted; no canon changes.
