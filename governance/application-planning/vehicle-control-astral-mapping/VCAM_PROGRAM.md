# VCAM — Vehicle Control & Astral Mapping
Owner-directed planning, 2026-12-03. Status: planning proposal; no CURRENT selector change or product implementation authority. OPS5 research-evaluation lane for planning. Explicit owner request: two separate cumulative standalone HTML testers, research first; controller integrates into main HTML tester first; maps expansion integrates into Cosmos/space maps tester first. Neither standalone depends on the other at runtime; eventual combined main application is a later integration, not this program's immediate target.

## Architecture and boundaries
VCAM-C owns the controller UI, simulation previews, operational proposals and local tester runtime. VCAM-M owns spatial authoring/projections and galaxy-to-encounter navigation. One vehicle model with 2D and 3D presentations and mode-specific movement profiles; no duplicate vehicle configuration/engineering/cargo/repair/character or action engine. Shared versioned fixture/exchange contract, each artifact independently executable offline. Integration uses thin stable IDs, owner receipts, map ID/revision, frame/unit/time/transform metadata, route/feature IDs, role-filtered projection, expected state version, event IDs and import/export validation. Map visual pixels are not authoritative; spatial profile must explicitly bind geometry to mechanics. No live cross-tester dependency or forced merge; preserve existing testers. Controller consumes terrestrial maps and space maps, map expansion exports geometry and scene/route links not combat outcomes.

Authority: PPIA-04 / MIB-14 / F014 owns platforms/configuration/operation; F013 positioning; F007 action/approval; F020 projection and F021 recovery; MERA-13 engineering adapters (completed_verified report); D17 identity; shared Character/skills/abilities/conditions/resources; MMHT map geometry and thin references; SSA/MSLR spatial law; SCL-08 fleet; APM/CEL bounded cozy; ENV, APW, logistics where needed. No invented canon: record gaps and provisional sandbox profiles separately; unknown is not zero. Source PPIA-04 inventory: 5,628 governed rows (1,200 Vehicles, 2,117 Mecha, 2,311 Spacecraft), 24 retained PDFs/608 pages; not unique playable counts. PPIA-04 differentiates definition, asset, installed configuration, scene deployment, operational state and ownership/control/station authority. Do not silently merge these. F014 requires semantic positioning, atomic resource effects, station authorization, expected versions and accessibility. MERA-13 emits typed requests, no competing ledger.

## Baseline evidence and debt
Read current main OPS5 bootstrap, CURRENT revision 684 and LANES, operating contract; freeze false; GPR, MTLC and other existing selectors unchanged. Read PPIA-04 specification (blob 921115a07a9b03076ae215cb1e4c3b40f1a54ffc), F014 (1dab9230c6e5c823196199842cda5b1222fbeda9), MERA-13 completion (6d44e5ba422c2a6ea53271ccaac515bad00a3a19), MMHT program (283ed83e4ecef7c63f53c29dac15dc82a183e8a0); repository searches surfaced SCL-08, SSA/MSLR, CEL/APM. Drive folder Html testers: https://drive.google.com/drive/folders/1AHs9v-_vbxHg6xhdWBnTNpDubc5dz8vI. Enumerated 11 files; inspected readable HTML source of CSHT35 (vehicleDock/vehicleStation/vehicleView/vehicleMutate, route, exportLife), PWS AD05 (map exchange/import/export), Cosmos MEX06A (systemVisual/renderSystem/MEX05CosmosEarth). Main Convergence_24_CSHT37_MEX07C, tester24, UHT24_MME02H and other variants not fully inspected; large file read interrupted previously. Do not claim entire corpus/tester audit complete. R01–R05 require source hashes, exact interfaces, and comparison, including all Drive files, archive and repo source registry. Prefer targeted extraction instead of loading 59 MB into chat. NCG current resource pinned 8f5baac1b5e7d273b23fde52c7122c9138b2b15d; R01 checks relevant study CURRENT/exact sources and status. External research seed: https://wiki.hoodedhorse.com/NEBULOUS_Fleet_Command/Beginner%27s_Guide ; https://spaceengine.org/news/blog100201/ ; https://forum.kerbalspaceprogram.com/topic/189763-illustrated-guide-to-docking/ . No external findings promoted to Multiversal rules.

## Stage R — Research and source reconciliation (16 cycles)
R01 corpus catalog: Project Canon Register, retained raw sources, engineering and NCG research status; coverage ledger with exclusions and exact source citations.
R02 vehicle/mecha/ship mechanics: movement, acceleration, turning, speed, damage, size, components, control station, action economy, crew skills, drives and resources.
R03 engineering source crosswalk: MERA/MRCS/MIB-14/D17/F014/PPIA-04, combat, ENV, SCL, character, cozy and time; owner and data gaps.
R04 tester source audit: all 11 Drive files, hashes and interface extraction; compare current vs legacy/main vs Cosmos vs cozy vs PWS, identify actual map imports, exports, save schemas and runtime hooks.
R05 map/cosmos corpus audit: MMHT/MME, SSA/MSLR, PWS/SSB/MEX, solar system IDs, planet/world links, routes and map revisions; check existing galaxy functionality instead of assuming absent.
R06 flight instruments: civilian/flight sim (MSFS, X-Plane, FlightGear), attitude, compass, track vs heading, vertical speed, autopilot and accessibility.
R07 space flight: Elite Dangerous, Star Citizen, Kerbal, Orbiter; inertial vs assisted movement, 6DOF, navball, reference frames, rendezvous.
R08 space tactics: NEBULOUS, Homeworld, Children of a Dead Earth, Star Wars Squadrons; tactical projection, contacts, arcs, relative motion, prediction; game abstractions only.
R09 tabletop combat: Traveller, Starfinder, GURPS Spaceships, Lancer/BattleTech, Car Wars; initiative, crew actions, movement and adjudication; no adoption of external canon.
R10 ground/aerial/water gameplay: driving/racing sims, BeamNG, naval/flight games; steering, road routing, traction, braking, altitude, depth, collision.
R11 simulation math: vectors, angular velocity, quaternions, integration/time steps, frame transformations, swept collision and trajectory uncertainty, simplified gravity and atmospheres; document errors and limits.
R12 target UI/GM orchestration: depth cues, orthographic projections, range/bearing, line of sight, target-relative closing speed, predicted motion and hidden contacts; avoid reflex skill requirements.
R13 galaxy and stars: SpaceEngine, Elite Stellar Forge, Gaia-style coordinates, seeded hierarchical generation, octree/LOD, sparse persistence, frame precision, galaxy morphologies.
R14 travel and routing: roads, traffic, route graphs, stellar lanes, costs, hazards, jump networks, Multiversal drive/cosmology rules, route vs physical coordinates, time compression.
R15 live/Cozy: repeatable routes, deliveries, exploration, safe autopilot, bounded automation, resource/time/encounter transitions, pausing and resume; no autonomous permanent outcomes outside authority.
R16 synthesis: decision matrix, missing-rule register, data contracts, acceptance tests and two-track design freeze; source-backed vs provisional clearly marked. No development before R exit.

## Stage I — Shared interfaces (4 cycles, both tracks produce independent cumulative HTML starting here)
I01 shared schema & fixtures (versioned JSON, coordinate frames, unit conversions, IDs/revisions, validation; independently loadable in each HTML).
I02 event/command and character/asset adapters (F007 lifecycle, crew authorization, action costs, roll provenance, role-safe views; local simulated fixture authority).
I03 map exchange adapters (existing map schema import/export, terrestrial and cosmic example fixtures, unknown extensions, revisions, errors, read-only vs editable).
I04 independent save/reopen, migration, deterministic fixtures, baseline tests, shared handoff manifest; no embedding another tester.

## Stage C1 — Controller movement foundation (8 cycles, VCAM-C only)
C01 control workspace, vehicle selector, GM/player, station roster and instrument cluster.
C02 kinematics and time: position, velocity vector, acceleration, momentum, orientation, angular rate; named reference frames; inertial/coast/stop distinctions.
C03 3D visual aid: orbit/pan/zoom, orthographic XY/XZ/YZ, depth stems, altitude, trails, independent facing and velocity arrows, camera controls.
C04 6DOF piloting: yaw pitch roll, translation/thrust, brake/retrograde, assisted/drift modes constrained by profile; maneuvers and preview before commit.
C05 2D visual aid: heading, speed, turn radius, movement path, grid/gridless, terrain, map scale and occupancy.
C06 ground/walker/hover profiles: steering, traction, slopes, braking, terrain and turn limits, mecha movement/reach; movement rules remain canon-bound.
C07 aerial/water/submersible/hybrid profiles: altitude/depth, lift/drag proxies where supported, stall/buoyancy/transition, takeoff and landing; space vs atmospheric distinction.
C08 mixed-scale movement and environment: switches between local/settlement/regional, air/ground/space, collisions/hazards, docking and approach, explicit frame transform, route linkage.

## Stage C2 — Combat and crew operation (8 cycles)
C09 character and station integration: skills, ability effects, relevant stats/proficiencies, crew roles and check previews; no player dexterity substituted for character competence.
C10 tactical targeting: relative bearing/range/closing speed, sensors, visible/unknown contacts, line-of-sight, target selection and uncertainty.
C11 firing arcs, mounted systems, range and trajectory previews, coverage and defense, declared game actions, no unauthorized omniscience.
C12 resources and system management: fuel/energy/ammo/heat/power/readiness and component availability; existing engineering adapters.
C13 damage, conditions, failure, repair and emergency controls; hull vs subsystem, mobility loss, crew and cargo effects, ownership preserved.
C14 GM turn-based orchestration: initiative, phase timing, movement declarations, previews, resolution and reactions, simultaneous elapsed time once per round or profile; no double integration of motion.
C15 multi-crew and multi-vehicle encounters: station authority, conflicting orders, NPC controls, support actions, boarding/capture/escape/objectives, role-safe projections.
C16 combat playtest and deterministic replay: space duel, fleet skirmish, aerial encounter, chase, mixed mecha/infantry; rollback/checkpoint and GM alterations.

## Stage C3 — Map-connected live and cozy movement (6 cycles)
C17 regional navigation: routes, terrain, distance, travel costs, time, fuel, journey checkpoints and encounter hooks.
C18 settlement streets: road topology, intersections, lane widths, traffic/obstacles, parking, delivery, races and pursuit.
C19 tactical map integration: move vehicle and mecha tokens, scale/footprint, elevation, combat hazards, line of sight, passengers and interior transitions.
C20 space navigation: waypoint/route, approach, rendezvous, dock, stellar lanes and travel/jump requests using independent VCAM-M-compatible fixture.
C21 live mode: fixed timestep with pause/speed control, player manual or assisted route execution; deterministic accepted events, interrupt into turn-based without resetting state, safe resumption.
C22 cozy integration: patrol, transport, hauling, deliveries, sightseeing, exploration, service stops, bounded autopilot and role-safe handoff; no unattended canonical resource/ownership mutation.

## Stage M1 — Spatial map foundation (8 cycles, VCAM-M only)
M01 workspace, GM/player map catalog and frame hierarchy (galaxy > sector/neighborhood > stellar system > local space/encounter; planetary map links).
M02 galaxy authoring: spiral/barred/elliptical/lenticular/irregular/custom, dimensions, orientation, density and seed; galaxy-relative coords, origin and version.
M03 procedural galaxy visualization: hierarchical spatial tiles/octree, deterministic seeded stars and LOD, view-dependent rendering, bounded caches, pan/zoom/select; no per-dot database writes.
M04 sparse persistence: promote selected star to stable ID with absolute galaxy-relative position, generator version/seed/cell identity and metadata; pin authored system independent of regeneration. Others remain ephemeral; warn on regeneration/shape change, do not move pinned coordinates.
M05 neighborhood 3D mapping: local frame, system imports/links, multiple stars, labels, distances, known/unknown and restricted locations, selectable projections.
M06 interstellar route authoring: directed/bidirectional lanes, waypoint and jump/drive eligibility, hazards, access, capacity/annotations; distinguish straight-line distance and governed travel cost.
M07 star-system map adapter: connect existing Cosmos system and planet IDs/orbital views, ports and orbital anchors without cloning objects; orbital epoch explicit.
M08 local space encounter authoring: bounded 3D areas, objects, stations, asteroids, debris, obstacles, hazard volumes, objective zones, spawn points, encounter templates and GM fog.

## Stage M2 — Map operation and compatibility (6 cycles)
M09 local navigation lanes, approach corridors, docking anchors/ports and links to MMHT deck maps; typed geometry and clearance, no automatic docking outcomes.
M10 environment authoring: gravity/atmosphere/radiation/nebula profile links, time-dependent hazards, spatial-law extension hooks; ENV/MSLR authority retained.
M11 GM map workflows: assign reusable encounter references, campaign-independent reusable maps, per-campaign placements/visibility, discovery, notes, triggers and author permissions.
M12 coordinate transforms and scale transitions: stable IDs, floating-origin display, precision budgets, test galaxy/local distances, world/planet link transforms and path export.
M13 exchange and interoperability: VCAM-C fixture exchange roundtrip, Cosmos import/export, old schema migration, preserve unknown extensions, version/conflict handling, role-filtered exports.
M14 map usability/performance: no billions of stored stars, bounded visible point counts, responsive offline rendering, keyboard/nonvisual alternatives, sample galaxies and encounters, save/reload, no hidden object leakage.

## Stage Q — Independent proof and separate integration (6 cycles)
Q01 controller terminal standalone: cumulative HTML, verify ground/aerial/space/Mecha profiles, skill checks, live/turn handoff, map fixture input, no internet needed.
Q02 map terminal standalone: cumulative HTML, seeded galaxy, pin persistence, routes, encounter authoring, Cosmos fixtures, independent offline tests.
Q03 controller first integration candidate into MAIN HTML tester only; compare latest current source and preserve all prior functions; no map expansion embedding. Validate existing features, character and map adapters; owner review.
Q04 map expansion first integration candidate into COSMOS/SPACE MAPS tester only; preserve existing worldbuilding and solar-system functions; no controller embedding. Validate actual latest source and owner review.
Q05 cross-tester interoperable exchange proof using the two integrated candidates, shared fixtures and versioned exports; no forced combined artifact.
Q06 handoff to eventual full product integration: dependency matrix, regression results, compatibility/migrations, outstanding real multiplayer/installed validation, owner decision for final unification; no product main changes or deployment in this program.

## Delivery gates
Each research cycle: concise source ledger (URLs/commits/blob/path, claims, limitations, differences from Multiversal, recommendation, debt, next cycle). Each software cycle: downloadable cumulative self-contained HTML for the affected track (both during I), not a fragment or mockup; actual interactive functionality, previous features retained, fixture and self-test, browser smoke/interaction results with explicit untested items, save/reload and artifact checksum, version/change notes. No external CDN, server, credentials or installation required. Record baseline version, tests and exact artifact links; verify downloadable files exist. Use small focused tests and avoid duplicating massive embedded assets or reprocessing whole testers every cycle. Separate source modules during development, bundle into one HTML per track. Maintain a lightweight progress ledger with stable cycle IDs and evidence, no automatic rewrite of existing lanes. Owner-only unresolved canon or integration choices explicitly identified; ordinary reversible work can proceed within authorized scope. No production security, multiplayer or product readiness claim from standalone evidence.

Totals: R16 + I4 + C22 + M14 + Q6 = 62 cycles, planning only; proposed next cycle R01, not selected in CURRENT. The owner requested research first; proposed sequence R, I, C/M independent (C first by default, M can run in parallel with fixtures), Q controller-to-main then map-to-Cosmos. Existing selectors and protected main remain untouched pending governed publication/activation.
