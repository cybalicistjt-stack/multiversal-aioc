# VSNC — Vehicle & Space Navigation Controller

**Date:** 2026-12-03. **Status:** owner-requested planning candidate; research and development not started. **Scope:** on-demand research-evaluation planning followed by separately bounded standalone HTML work; no product integration, release, or persistent lane change. **Proposed next cycle:** VSNC-A01 after registration/owner direction. OPS5 CURRENT remains sole selector. This planning document is not execution authority.

## Owner scope
One common vehicle operation engine, distinct 3D and 2D/2.5D controller projections, turn-based encounters and live movement with Cozy loops; character skills/attributes/abilities must matter; crew, ship components, terrain, momentum, attitude, heading, velocity and targeting readable without simulation expertise. Expand cartography to local encounter volumes, solar system, stellar neighborhood and galaxies; retain chosen positions while not storing all random stars. Ground/regional/settlement/tactical maps use existing map systems. Produce cumulative offline standalone HTML after every software development cycle; do not merge into other testers now. Research first, then software.

## Source baseline, limitations and coverage
OPS5 bootstrap on main, CURRENT revision 684, freeze false; persistent GPR, CWKS, MTLC selections untouched. Live design and implementation source evidence: PPIA-04 spec blob 921115a07a9b03076ae215cb1e4c3b40f1a54ffc; F014 blob 1dab9230c6e5c823196199842cda5b1222fbeda9; PPIA-04 source inventory blob 83eb8ca30734840a17b250f533e63b6a166a2bd2; MERA-13 app contract blob 9555e9365e8002c8805e5c93343b5f7fd221bd64; MMHT program blob 283ed83e4ecef7c63f53c29dac15dc82a183e8a0; UHT roadmap blob d30333bedc4199e466b74fb7703251ebf402a0be; canon register blob 468933e081ab8dfae39ca323d4b1862445f0e16d. Indexed searches across AIOC and Multiversal-app covered vehicle, mecha, ship, engineering, piloting, map, spatial, cozy and archival references. PPIA-04 identifies 3 vehicle CSVs/5,628 rows and 24 retained PDFs/608 pages; UHT historical baseline reports 5,593 GM operational asset catalog entries (distinct scope). Counts not certified against latest HTML. Read retained Project Bible sections 24,49 and Feature Bible vehicle headings; archive coverage inventory identified, not exhaustive raw archive ingestion. A01 must reconcile all sources, including exact rule text and engineers/professions/ability sources. Relevant owners: D17, MIB-14, PPIA-04, F014, MERA-13/MRCS/OARC, SCL-08, F007/F013/F020/F021, GPR, MCS/SSA/MSLR, MMHT/MME/MVAC, A5/GM/UHT, APM/CEL/CSHT, ECR, SSB/PWS/MEX. Do not infer compatibility from names. Unknown is not zero. NCG optional pin 8f5baac1b5e7d273b23fde52c7122c9138b2b15d; read OPS5 index description; no relevant family validated yet.

Drive folder https://drive.google.com/drive/folders/1AHs9v-_vbxHg6xhdWBnTNpDubc5dz8vI (11 entries). Read actual text from PWS_AD05_Bidirectional_Map_Exchange (cube-sphere and map/terrain algorithms), CSHT_35 (receipt-based local state and scene/map references, versioned previews), Cosmos_Worldbuilder_MEX06A (getScene/renderSystem identified), Cosmos_Integration_12_Candidate, ECR_Cycle_08 (multiversal-map-references-v1, multiversal-ecr-04-proposed-vehicle-v1, multiversal-ecr-06-world-reference-v1). These are source inspections, not runtime validation. Latest Convergence_24_CSHT37_MEX07C 58,976,197 bytes (Drive 18KiSJmPXiIWQ5s6GT0MqG07b5lgzMlQL): text fetch exceeded decoded tool limit 67,108,864 bytes; must stream and unpack raw HTML with capable executor in A05. Earlier consolidated UHT24_MME02H 58,675,296 and tester 24 57,005,492 not inspected directly; PWS_E05, PWS_E11 and tiny file.html inventoried only. Do not call this exhaustive inspection. A05 must obtain byte hashes and inspect nested code without outputting whole HTML. No other tester mutated.

Initial external research leads, not completed studies: https://wiki.flightgear.org/JSBSim ; https://github.com/JSBSim-Team/jsbsim ; https://spaceengineers.wiki.gg/wiki/Inertial_Dampeners ; https://spaceengineers.wiki.gg/wiki/Autopilot ; https://forum.kerbalspaceprogram.com/topic/27861-how-to-read-the-navball/ . Study each source/game with version, link, licensing, observed UI or code, transferable mechanism and rejected assumptions; commercial source not assumed available.

## Architecture and guardrails
One shared state, separate motion profile and renderer. Explicit coordinate frames (body, scene, planet surface, orbital/system, galaxy), units, epoch, origin, velocity, acceleration, mass/momentum where source-defined, attitude and angular rate; projections may use local floating origin but stored coordinates never depend on camera. Tactical turns vs live fixed-step use same accepted commands/state, explicit time mapping and no double execution. Semantic zone/band authority stays intact until explicit rules profile approved. Player chooses intent, game derives allowable assistance and rolls from source-backed character and vehicle capabilities. Do not turn into twitch-skill substitute or change dice/DC/skill thresholds. GM records calculated vs accepted outcome. Local role switch is not authentication. Map owns geometry, vehicle owner owns assets, rules owner owns effects, Cozy owner owns routine state; typed handoffs with versions, IDs, visibility and receipts. No new canonical values without owner resolution. Galaxy generation hierarchical deterministic seed+sector+algorithm version; generated dots are transient, promotion persists exact coordinates, stable identity and source version, only authored systems/routes/overrides saved. Save size independent of unselected candidate count. No exhaustive galaxy array, no re-randomization when zooming/panning. Allow nonphysical settings as explicit profiles, not silent physics overrides. Prototype physics are game abstractions, not real-world targeting or operational guidance. No paid API or external dependency required for HTML.

## Cycle ledger (112 planned; 0 completed)
 denotes dependency on prior stage gate; IDs immutable. A–E research, F design, G–N development. Each research cycle saves concise evidence/decisions/unknowns; each development cycle produces a runnable cumulative HTML, changelog, focused test result, persistent scenario fixture and verified downloadable artifact. No disconnected single-feature demos. Never claim source coverage or browser passes without evidence. Keep latest artifact and compact machine-readable progress; resume at first incomplete ID, no repeated context sweeps. Every stage ends with reviewable acceptance; owner-only decisions include unresolved rules that change canon, fidelity tradeoffs affecting gameplay, external costs and eventual main-app integration. Routine reversible implementation decisions may be made and recorded, not escalated. Preserve prior functionality.

### Stage A — Corpus and interoperability audit

- [ ] VSNC-A01 — Census all corpus surfaces: canon register, archive inventories, PPIA-04 24 PDFs/608 pages, raw CSVs, recovered text; record coverage and inaccessible items.
- [ ] VSNC-A02 — Extract vehicle/ship/mecha operations, movement, timing, damage, civilian travel and squad/fleet rules by source/page; separate canon/conflict/unknown.
- [ ] VSNC-A03 — Extract actual skills, attributes, proficiencies, abilities, engineer roles/trees and modifiers with stable IDs; source-to-executable matrix.
- [ ] VSNC-A04 — Read MIB-14/F014/PPIA-04 and MERA/MRCS/OARC implementation contracts, adapters, tests and engineering dependency boundaries.
- [ ] VSNC-A05 — Inspect newest UHT/Convergence HTML raw source, nested tester exports and runtime state; compare historical UHT versions; hash and identify actual schemas.
- [ ] VSNC-A06 — Inspect MMHT/MME/MVAC map contracts, road/region/settlement/battle/deck features and legacy mapforge adapter; sample import/export.
- [ ] VSNC-A07 — Inspect CSHT/CEL/APM and ECR/PWS/SSB/MEX latest and historical sources; map live clock, world/scene and handoff contracts.
- [ ] VSNC-A08 — Crosswalk all owners and source rows; gap/conflict registry, exact source coverage ledger and explicit source access debt; no unsupported canon.

### Stage B — Flight and physics simulator research

- [ ] VSNC-B01 — Frames, position/velocity/momentum vs attitude; SI units, local tangent coordinates and origin shifting.
- [ ] VSNC-B02 — FlightGear/JSBSim architecture, atmospheric models and instruments; source and license.
- [ ] VSNC-B03 — Microsoft Flight Simulator/X-Plane UX, compass, attitude, airspeed vs groundspeed, altitude, route and assist.
- [ ] VSNC-B04 — Kerbal Space Program/KSP2 and Orbiter: navball, orbital vs surface vs target frames, maneuvers, trajectories and time warp.
- [ ] VSNC-B05 — Descent/Overload and 6DOF translation/rotation; compare free-flight navigation feedback.
- [ ] VSNC-B06 — Space dynamics: acceleration, torque, quaternion integration, inertia and drift; validate simple analytical cases.
- [ ] VSNC-B07 — Air, sea, underwater, ground and walker constraints: drag, lift, buoyancy, traction, turning and terrain abstractions; no high-fidelity simulation obligation.
- [ ] VSNC-B08 — Model fidelity and instrument usability synthesis: motion profiles, test vectors, feature decisions and rejected approaches.

### Stage C — Space games and fleet interfaces

- [ ] VSNC-C01 — Elite Dangerous: scanner, relative elevation, flight assist, navigation and supercruise UX.
- [ ] VSNC-C02 — Star Citizen and X4: flight modes, station duties, map selection, travel/docking interface.
- [ ] VSNC-C03 — Everspace 2, Star Wars Squadrons and Freelancer: approachable controls, target cues, resource grouping.
- [ ] VSNC-C04 — Space Engineers: inertial dampening, power, component status and docking; compare MERA.
- [ ] VSNC-C05 — Children of a Dead Earth and Nebulous Fleet Command: spatial displays, uncertainty, motion preview and scale abstraction.
- [ ] VSNC-C06 — Homeworld and Nexus: fleet-scale orders, 3D waypoints, camera and vertical placement.
- [ ] VSNC-C07 — EVE Online and FTL: overview/contacts, crew tasks, system damage, navigation and encounter pacing.
- [ ] VSNC-C08 — Comparative matrices, source/code availability/licensing, progressive disclosure and tabletop transfer recommendations.

### Stage D — Ground, Mecha, maritime and TTRPG research

- [ ] VSNC-D01 — BeamNG.drive and Euro Truck Simulator: handling state, roads, instrumentation, low-pressure driving.
- [ ] VSNC-D02 — Assetto Corsa and racing games: waypoints, laps, checkpoints, splits, course feedback.
- [ ] VSNC-D03 — MechWarrior/BattleTech games: torso versus legs, component status, heat, weapon groups, pilot feedback.
- [ ] VSNC-D04 — Naval and submarine games: heading/course/depth, sonar/contact uncertainty and surface/submerged transitions.
- [ ] VSNC-D05 — BattleTech tabletop and Lancer: turn-based movement, facing, elevation, terrain and mixed-scale encounters.
- [ ] VSNC-D06 — Traveller, Starfinder, Star Wars RPG and other available tabletop ship systems: crew action economy and abstract ranges; no copied proprietary rules.
- [ ] VSNC-D07 — Road routing and chase games, vehicle-to-foot transitions, accessibility and turn pacing.
- [ ] VSNC-D08 — Character mastery vs player motor skill: authorized assistance, maneuver complexity, meaningful failures, comparison playtests.

### Stage E — Galactic and space cartography research

- [ ] VSNC-E01 — Gaia/ESA and NASA reference catalogs; synthetic vs imported data, galactic frames and epochs.
- [ ] VSNC-E02 — Galaxy shapes: spiral, barred, elliptical, lenticular, irregular; dimensions, density and morphology options.
- [ ] VSNC-E03 — Elite Dangerous/Stellaris/No Man's Sky/SpaceEngine: procedural exploration, star catalogs and multiscale navigation.
- [ ] VSNC-E04 — Deterministic spatial hashing, seeded sector generation, multiresolution sampling and stable selected IDs.
- [ ] VSNC-E05 — Octrees/tiles, screen-space density, floating origin, precision and progressive rendering.
- [ ] VSNC-E06 — Local encounter volumes: orbital bodies, stations, rings, hazards, routes and encounter areas; no planet-wide exhaustive geometry.
- [ ] VSNC-E07 — Interstellar graphs, jump lanes, drive compatibility, distances, travel time, maps across realities and source cosmology.
- [ ] VSNC-E08 — Storage/performance comparison, selected-star persistence proof design and SSB/PWS/MEX integration research synthesis.

### Stage F — Architecture, interaction and acceptance design

- [ ] VSNC-F01 — Shared entity/asset/station/character/scene identity and owner reference schema; no duplicate ledgers.
- [ ] VSNC-F02 — Motion profiles and time model; separate render and rule spaces; explicit configurable realism/abstraction.
- [ ] VSNC-F03 — 3D display sketches and orthographic fallback; vector, relative frame and uncertainty legend.
- [ ] VSNC-F04 — 2D map controller, regional/settlement/tactical scales, road graphs, footprint and mixed actor interaction.
- [ ] VSNC-F05 — Rule action/roll contract including source-derived skills, effects, constraints, GM adjudication and high-skill assistance.
- [ ] VSNC-F06 — Galaxy/system/encounter map hierarchy, deterministic procedural persistence and editable lane/zone authoring contracts.
- [ ] VSNC-F07 — Live/turn-based state machine, bounded Cozy movement and synchronization/export adapters.
- [ ] VSNC-F08 — Freeze design acceptance matrix, baseline scenarios, performance budgets and owner decisions; unresolved mechanics remain fixtures.

### Stage G — Standalone foundation and shared engine

- [ ] VSNC-G01 — Create cumulative single-file offline shell, role/workspace selection and versioned demo fixtures.
- [ ] VSNC-G02 — Vehicle/Mecha/ship import with stable references and configuration snapshot validation.
- [ ] VSNC-G03 — Character/crew/station import, permissions and visible capabilities.
- [ ] VSNC-G04 — Command validation, rule adapter, roll receipt and GM approve/alter/deny.
- [ ] VSNC-G05 — Clock, deterministic event ledger, versioned operation IDs, undo where legal and replay.
- [ ] VSNC-G06 — Resources, installed components, damage, maintenance and engineer actions via typed requests.
- [ ] VSNC-G07 — Versioned local save/load/export/import, migration and recovery diagnostics.
- [ ] VSNC-G08 — Integrated baseline scenario and browser regression: same state in all controllers.

### Stage H — Three-dimensional movement and controller

- [ ] VSNC-H01 — 3D viewport, camera orbit/pan/zoom, top/front/side views and accessible contacts list.
- [ ] VSNC-H02 — Heading, pitch, roll, angular motion and quaternion orientation; body/world frame conversion.
- [ ] VSNC-H03 — Independent velocity, acceleration, momentum, thrust and drift arrows; course and speed readouts.
- [ ] VSNC-H04 — Manual and assisted motion, brake/match velocity/hold orientation subject to capabilities; preview vs commit.
- [ ] VSNC-H05 — Relative bearing/elevation, range, closure and predicted path; uncertainty and time horizon.
- [ ] VSNC-H06 — Air and underwater constrained movement profiles, altitude/depth, terrain/ceiling and environment checks.
- [ ] VSNC-H07 — Waypoints, safe approach/docking, movement limits and explicit transition to/from surface.
- [ ] VSNC-H08 — 3D regression: rotate without changing velocity, coast, frame changes, skill-assisted maneuver and pause/replay.

### Stage I — 2D/2.5D controller and map interoperability

- [ ] VSNC-I01 — Ground/surface/walker viewport, heading/velocity, speed and path projection.
- [ ] VSNC-I02 — Calibrated map import, stable map/floor/feature refs and scale/unit conversion; retain legacy adapter.
- [ ] VSNC-I03 — Regional travel: roads/routes, terrain, pace, fuel and travel segment time.
- [ ] VSNC-I04 — Settlement streets: lanes, turns, intersections, parking, routing and traffic fixtures.
- [ ] VSNC-I05 — Racing/chase interface: checkpoints, laps, pursuit/escape objective and timing.
- [ ] VSNC-I06 — Tactical maps: size/footprint, obstacles, cover, slopes, doors, elevation and mixed pedestrian actors.
- [ ] VSNC-I07 — Mecha torso/leg orientation, gaits and ground/flight transition; surface vessel constraints.
- [ ] VSNC-I08 — Round-trip map fixtures, road/regional/city/tactical cases and 2D↔3D continuity.

### Stage J — Turn-based encounter and crew operations

- [ ] VSNC-J01 — GM encounter authoring, participants, objectives, initiative/phase, deployment and visibility.
- [ ] VSNC-J02 — Turn planning and movement preview with elapsed time; simultaneous versus sequential timing profile; reactions.
- [ ] VSNC-J03 — Station action palette: pilot, navigator, commander, engineer, sensors, communications and other authorized roles.
- [ ] VSNC-J04 — Game targeting and arc/range/line-of-sight projections, target selection and uncertainty; rule adapter only.
- [ ] VSNC-J05 — Attack/defend/evade/scan checks and authorized modifier explanation, dice receipts and outcomes.
- [ ] VSNC-J06 — Power/fuel/heat/ammo, shields/hull/components, damage control and repair events.
- [ ] VSNC-J07 — Dock/board/launch, carried craft, rescue, capture and disabled/adrift states; no identity cloning.
- [ ] VSNC-J08 — Mixed encounter scenario set, GM/NPC operations, privacy projection and novice/expert rule comparison.

### Stage K — Local space and solar system map authoring

- [ ] VSNC-K01 — 3D encounter volume editor with units, bounds, reference frame and background layers.
- [ ] VSNC-K02 — Place stations, asteroids, planetary bodies, debris, hazards and semantic encounter areas.
- [ ] VSNC-K03 — Zones, trigger metadata, spawn points, objectives and fog-of-war/player projection.
- [ ] VSNC-K04 — Local travel lanes, approach corridors, docking links and GM route authoring.
- [ ] VSNC-K05 — SSB/MEX import by explicit world/system ID, version, epoch, body refs and coordinate conversion.
- [ ] VSNC-K06 — Solar system navigator, orbital position at selected epoch and abstract travel estimates with source profiles.
- [ ] VSNC-K07 — Planet↔orbit↔space↔deck handoff; separate render precision and persistent IDs.
- [ ] VSNC-K08 — Export editable map, filtered map references and round-trip fixture; no change to other testers.

### Stage L — Interstellar neighborhood and galaxy editor

- [ ] VSNC-L01 — Galaxy wizard: shape, physical size, thickness, orientation, seed, density and generation version.
- [ ] VSNC-L02 — Hierarchical sector rendering, density visualizations and progressive zoom without enumerating all stars.
- [ ] VSNC-L03 — Stable deterministic candidate-star coordinates and selection; no save of unselected dots.
- [ ] VSNC-L04 — Promote selected point into authored star/system: stable ID, immutable absolute coordinates, system reference, labels and overrides.
- [ ] VSNC-L05 — Neighborhood mapping, manual authored systems, star-to-star links and distance calculation.
- [ ] VSNC-L06 — Interstellar lanes, drive/reality constraints, travel estimates, route alternatives and GM visibility.
- [ ] VSNC-L07 — Galaxy-to-neighborhood-to-system-to-encounter navigation; preserve local origin and selected points across zoom/reload.
- [ ] VSNC-L08 — Storage and reproducibility proof: million-scale conceptual stars, bounded in-memory visible samples, size proportional to saved selections/routes; migration and generator version pin.

### Stage M — Live movement, travel and Cozy loops

- [ ] VSNC-M01 — Live fixed-step motion clock, pause, step and bounded fast-forward with explicit time units.
- [ ] VSNC-M02 — Click-to-travel and assisted movement, waypoints, stop/resume, route change and safe cancellation.
- [ ] VSNC-M03 — Routine commutes, deliveries, patrols, cargo movement, passenger transport and noncombat exploration.
- [ ] VSNC-M04 — Fuel/maintenance/repair, travel time and inventory owner request handoffs; no autonomous unauthorized spend.
- [ ] VSNC-M05 — Cozy event/receipt bridge, bounded routine completion and interruption without duplicate rewards.
- [ ] VSNC-M06 — GM and player transitions between live and encounter at same authoritative position, time, velocity and resources.
- [ ] VSNC-M07 — Accessibility, touch/keyboard, nonvisual controls, beginner/expert layouts and motion reduction.
- [ ] VSNC-M08 — Live scenario suite: delivery, race, regional travel, flight, dock, encounter interrupt and restore.

### Stage N — Validation, interoperability and later-integration handoff

- [ ] VSNC-N01 — Newest consolidated tester character/asset/action/map adapter fixtures; verify real exported/imported files.
- [ ] VSNC-N02 — Latest map/Cosmos/PWS round-trip; world/scene references, units, revisions and collision semantics.
- [ ] VSNC-N03 — CSHT/ECR/CEL/APM integration fixtures and clock/idempotency semantics; no edits to those apps.
- [ ] VSNC-N04 — Performance, memory, galaxy save growth, origin shifting and browser portability; record measured budgets.
- [ ] VSNC-N05 — Deterministic replay, malformed inputs, hidden information, permissions, version mismatches, offline recovery.
- [ ] VSNC-N06 — End-to-end golden scenarios: space, air, ground, Mecha, maritime, mixed actors, galaxy and Cozy.
- [ ] VSNC-N07 — Owner-facing usability review, regression repairs, documentation and standalone tester delivery verification.
- [ ] VSNC-N08 — Terminal integration package: schemas, source mappings, adapter tests, unresolved debt and future product merge plan; no actual integration or deployment.

## Completion definition
All 112 cycle receipts accounted for (or explicitly deferred by owner); source/contract coverage including archive access limitations; browser-tested cumulative HTML with 3D and 2D, map authoring, galaxy persistence, character-driven checks, turn-based and live modes; interoperability tests on actual exported inputs, not synthetic-only; independent product integration remains separately authorized. No PCV/MTLC or app release certification from standalone tester.
