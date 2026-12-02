# TCTS-A03 — Structured timeline reconciliation
Date: 2026-12-02. OPS5 content-design, on-demand, CURRENT revision 684, freeze false. Approved 116-cycle program. Research only; no canonical data or implementation changes.

## Evidence
- Supplied 8E-008G ZIP, maps/Multiversal_8E-008G_Source_Reference_Occurrence_Map.csv (111,532,030 uncompressed bytes), streamed all rows with Python csv.DictReader; selected exact record_type keys timeline-definition, era-definition, historical-event-definition, deduplicated (type,record_id), compared complete sets across packs. 288 rows all direct-source-reference; exactly four packs each 72 IDs, sets identical. All four version 0.1.2: 8E-006D factions-cultures-lore-history-timelines, 8E-006E adventures-campaigns-scenes-objectives-clues-cast-placement, 8E-006F world-pack-assembly-dependencies-release-preparation, 8E-006G setting-adventure-integration-release-candidate. 44 timeline, 72 era, 172 historical event reference occurrences = 11+18+43 unique IDs. No duplicates within these type sets in each release. These are historical conversion inventories, not the live database.
- Pack_Record_Provenance_Coverage_Map.csv confirms 8E-006D 1,204/1,204 direct-source-reference records, zero unaccounted at this audit level. Direct reference coverage does not prove exact semantic matches to every primary source line or field completeness.
- PROJECT_BIBLE_OPS3_REFERENCE.md §§31.16–31.23 agrees with 11/18/43, forbids inventing universal calendars, separates reusable definitions from campaign state, requires conflicting claims and hidden history preservation. 
- Reopened actual Waitbooks.zip member Timeline revision.PDF, SHA256 929b3fcf928fd6ec423128ca0688061eaaff812605b5986380553adda3795ffc, extracted both pages and visually inspected both rendered pages. 49 nonempty source entry lines excluding title; 14 angle-marked dates (including current/relative/range), 2 additional parenthetical-only date labels, 33 without individual date marker. Page1 27 entries, page2 22. On p2 all 11 entries from New Tokyo through VerseFall purple; six entries New Tokyo through Reawakening enclosed in double brackets. Preserve color, brackets, source position, not inferred semantics. On p1 three blocks separated by horizontal rules; the Invasions Era date has a left arrow. No universal real-world dating anchor supplied.
- MIB-11_LIVE_WORLD_REALITY_TAXONOMY_INVENTORY.md on Multiversal-app main blob 0cb6094f4f1d31db5c00a541d812d222ce7ec1c3; taxonomy Multiverse/Branch/Reality/Timeline/Era-Segment/Event; D18 sole World runtime authority; no second source of truth. Existing contract supports explicit-evidence classification, not proof of live editor or database deployment.
- GitHub exact ID searches and Library title search for standalone 8E-006D pack and mvPreFinal did not return the raw structured records. Audit contains IDs and source anchors, not full record payloads. The merged Library PDF and Orilaun original supply supplementary wording; no assumption they are byte-identical to mvPreFinal. Thus bounded source identity crosswalk complete, payload-level dates, relationships and current DB reconciliation remain unverified. No silent canonical binding.

## Exact historical inventory
IDs below use prefix mv.setting.timeline., mv.setting.era., mv.setting.history-event. respectively. Source spans are the audit's mvPreFinal.pdf page range, not the source PDF's physical page numbers.

| Timeline ID suffix | Source span | Era ID suffixes | Historical event ID suffixes in same source span (not asserted membership edges) |
|---|---|---|---|
| multiversal-macro; goblin-imperial | 3715–3832 | goblin-dark-era; goblin-fractured-era; goblin-wars-era; orilaun-era | exo-gods-reawakening; false-republic; first-kosmer-dynasty; fractured-empire; garrocks-reign; goblin-wars; great-orilaun-war; malgeas-dynasty; new-tokyo-event; north-briar-dynasty; second-kosmer-dynasty |
| dionasia-fracture | 3953–4003 | — | dionasia-great-fracturing; dionasia-mercy-of-aser |
| stratebrait-war-history | 4025–4035 | stratebrait-postwar; stratebrait-prewar; stratebrait-war | stratebrait-blood-tech; stratebrait-government-collapse; stratebrait-priest-attack |
| sharra-last-millennium | 4036–4058 | sharra-calamity; sharra-current; sharra-enlightenment; sharra-exploration; sharra-split; sharra-symbiosis | sharra-precarious-peace; sharra-war-of-depths |
| heimenhearth-history | 4059–4080 | — | heimenhearth-consortium-takeover; heimenhearth-dyson-construction; heimenhearth-first-resource-conflicts; heimenhearth-orilaun-wars; heimenhearth-rise-etherflotilla |
| black-vegas-history | 4081–4098 | — | black-vegas-expansion; black-vegas-joint-purchase; black-vegas-singularity; black-vegas-vegas-built |
| apogine-garrock-history | 4099–4133 | — | apogine-garrock-breach; apogine-rise-goblifex |
| vertigon-history | 4170–4238 | — | vertigon-abandonment; vertigon-arborae-war; vertigon-capital-rise; vertigon-garrock-warfront; vertigon-reclamation |
| sassannaverse-integration | 4381–4413 | sassanna-conversion; sassanna-mediation; sassanna-naturalization; sassanna-stabilization; sassanna-whispering | sassanna-cult-turnovers; sassanna-hybrid-infiltrations; sassanna-memory-wars; sassanna-raven-accords; sassanna-rogue-accord-breaches; sassanna-serpent-raven-war |
| eubagaru-history | 4818–4821 | — | balance-from-high-healers; eubagaru-fallout-strike-force; eubagaru-founding |

The source spans do not prove timeline membership, parent relationships, or exact event dates. 11 timeline +18 era +43 event IDs listed. Additional types: mv.setting.timeline-node-type.{anchor,constant,divergent-point,mutable-node}, source pp3835–3840; mv.setting.timeline-state.{active,collapsed,divergent,merged}, pp3833–3841; each four unique, inherited across 8E-006B–G (24 occurrences per type). mv.adventure.lost-key.timeline.{before-arrival,players-arrive,investigation,rift-erupts,enter-pocket-dimension,final-decision}, pp4822–4914, six unique across 8E-006E–G (18 occurrences). 86 unique in these six exact types, 354 occurrence rows. Do not merge reusable definitions with adventure state.

## Macro chronology source crosswalk
49 source entries, ordered as printed. IDs are candidate connections only; no binding or date injection. N = no independently named matching anchor in this 72-ID subset (not evidence the entry is missing from nested macro data or broader corpus). R = related existing timeline/era/event scope, ambiguous identity; L = strong label match, requires full payload check. Source labels and temporal annotations retained.

| Ordinal | Source entry (date as printed where present) | Candidate relation |
|---:|---|---|
| 1 | 15 Bya — Beginning | N |
| 2 | 15–13.85 Bya — Gods playing | N |
| 3 | Losuljian Era (lost, earliest civilization era, divine) | N |
| 4 | 13.8 Bya — Giant's Era (giants causeway) | N |
| 5 | 12.301 Bya — Dawnspire | N |
| 6 | Mercy's Edge setting | N |
| 7 | The Dawn Wars | N |
| 8 | 12.3 Bya — Mercy Tidal Event | N; not equivalent to Dionasia Mercy of Aser |
| 9 | Gods sleep | N |
| 10 | 12.3 Bya — Era of Separation | N |
| 11 | 5.60001 Bya (left arrow) — Invasions Era | N; preserve arrow |
| 12 | 5.6 Bya — Mystraphaelian Era (lost civilization, responsible for glitch-stepping) | N |
| 13 | 5.5 Bya — Golden Era | N; not automatically Chronospire Golden Epoch |
| 14 | Decline of golden age, rise of the consortium | N |
| 15 | 4.5 Bya — Consortium begins Human seeding | N |
| 16 | 30 Winds complete | N; protected history possible, no new reveal assignment |
| 17 | Hobgoblin banishment to Apogine | R apogine-garrock-history |
| 18 | The Rakuuta Dissolution | N |
| 19 | Apogine's destruction | R apogine-garrock-history; keep destruction instances distinct |
| 20 | Goblins escape Apogine | R apogine-rise-goblifex; not necessarily same event |
| 21 | Havalaea: Goblin empire begins | R goblin-imperial |
| 22 | Aircean | N; setting label, not necessarily event |
| 23 | 1 Mya — Age of insects Oara | N |
| 24 | Dwarven home-world self destruction | N |
| 25 | Heimenhearth's construction begins | R heimenhearth-dyson-construction; start milestone not whole event |
| 26 | Elven home-world destruction | N |
| 27 | Heimenhearths's completion | R heimenhearth-dyson-construction; completion distinct milestone |
| 28 | 999.2 Kya — Orilaun wars | R great-orilaun-war; heimenhearth-orilaun-wars; scope ambiguous |
| 29 | Second destruction of Apogine | R apogine-garrock-history; no matching numbered destruction |
| 30 | Lord and Lady events | N |
| 31 | Serpent Wars and Raven Accords | R sassanna-serpent-raven-war and sassanna-raven-accords; composite versus distinct, scope needs review |
| 32 | Caravan falls to Sharra (250,000 ya) | R sharra-last-millennium; do NOT insert 250k event into millennium without scope evidence |
| 33 | Necron home-world of Skoaltarra founded | N |
| 34 | Black Vegas | R black-vegas-history; ambiguous which milestone |
| 35 | Sharra joins empire (around 1000 years ago) | R sharra-last-millennium; approximate |
| 36 | current — Oara Dev (+100 years) | N; preserve both labels; no absolute date |
| 37 | The Blood Wars of Apogine | R apogine-garrock-history; not automatically Garrock's reign |
| 38 | Eldritch hollow | N |
| 39 | [[+1 Ky — New Tokyo event | L new-tokyo-event; relative to source epoch, not actual year |
| 40 | Third destruction of Apogine | R apogine-garrock-history; distinct instance |
| 41 | Dominix | N |
| 42 | First Raven/Serpent War (Oara) | R sassanna-serpent-raven-war; Oara scope and ordinal differ |
| 43 | Gehenna setting | N |
| 44 | Reawakening of gods]] | L exo-gods-reawakening; brackets end |
| 45 | Goblin wars | L goblin-wars; era goblin-wars-era separately typed |
| 46 | Second Raven/Serpent War (Oara) | R sassanna-serpent-raven-war; distinct from first |
| 47 | Dark sun age Oara | N |
| 48 | War of the gods | N |
| 49 | VerseFall | N |

Additional supporting source Orilaun and the multiverse.PDF (Library file_00000000ab4471fd8ae40bc02ccb1137) explicitly describes New Tokyo on Earth roughly a thousand years later and multiversal transition from knotted to more stable Voronoi-like geometry; supports relative label, not precise absolute dating or exact scope of brackets. This source treats hypothetical possibilities separately. A06 must reconcile chronology-dependent Chronospire route states without conflating Golden Era and Golden Epoch.

## Design consequences and acceptance fixtures (proposals)
- Use immutable reusable historical definitions and source claims, separate campaign occurrence IDs, observed/planned/conditional status and history fork deltas. Use existing D18/MIB-11, MSS-11 and MAS-09/CNI-08 authorities; no second graph source of truth.
- Represent raw date text, source epoch/calendar, date precision/approximation, range, open bound, relative offset, source order, group annotations, interpretation and optional approved mapping. Unmapped local dates remain on own tracks. Display same-date events without inventing tie-breaking causality. Preserve 15 Bya and 5.60001 Bya precision as source data (fictional chronology, not astronomical claims); no conversion to Gregorian.
- Separate chronology ordering from causal dependency. A list order is not a causal edge. Era boundaries, setting names, repeated destructions, war instances and linked source claims require typed identity.
- Fixtures: two source events at 12.3 Bya; arrow marker on Invasions Era; partial construction milestones; 250k-year caravan outside millennium; three Apogine destructions; two numbered Oara wars; six-entry bracket inside eleven-entry purple future sequence; current +100 and +1 Ky relative dates; same stable source event across multiple campaign branches. Verify no duplicate counts across releases, no automatic merge or fabricated precise dates, no player leak from hidden timeline labels.
- Keep source revisions and provenance, conflicts and authorization. Additional source coverage debt: raw pack payload exact field match, exact current database inventory, candidate-to-record bindings, calendar mappings and owner decision on source date semantics. No runtime tests or approval inferred.

## Disposition
A03 bounded provenance/identity reconciliation complete; 72 unique IDs across four historical packs, 49 macro entries crosswalked, 14 additional typed definitions across separate scopes. Full record payload/runtime audit remains evidence debt (not proof of missing implementation). Next TCTS-A04 — inventory temporal powers, items, creatures, species and vehicles. A01–A03 branch records, PR #2072 not published to protected main. No changes to CURRENT, LANES, canon, or app code.
