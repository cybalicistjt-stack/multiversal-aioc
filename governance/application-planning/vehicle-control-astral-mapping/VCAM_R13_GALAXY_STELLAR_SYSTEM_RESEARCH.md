# VCAM-R13 — Galaxy and Stellar System Architecture
2026-12-03 | on-demand research-evaluation | predecessor R12 4e0a275288c38274c22d4d791c9c25bf9e3850c7 | main CURRENT 84f137a2bcc0d27e3123b36c13e75ce829eecc42, freeze false. Proposal only, no HTML or existing source modifications. Comparative study plus small original generation/persistence reference fixture, not approved schema, astrophysical simulation or performance benchmark.

## 1. Evidence
Public sources accessed 2026-12-03:
- SpaceEngine official Creating a DSO https://spaceengine.org/manual/making-addons/creating-a-dso/ directly opened lines 54–79,158–196: catalog overrides/additions, cluster parameters and different galaxy rendering methods. Official real objects https://spaceengine.org/universe/real-celestial-object and Creating a star https://spaceengine.org/manual/making-addons/creating-a-star/ indexed: observed catalog objects plus procedural supplementation. Official update 0.991.49.2090 https://spaceengine.org/news/blog251118 directly opened 49–88: generation changes and lost prior featured locations after universe reset. Strong evidence for versioning, not copying its model, catalogs or artwork.
- Frontier developer Q&A, 2021 https://store.steampowered.com/news/posts/?appids=359320&enddate=1617185871&feed=steam_community_announcements directly opened lines 234–241: Stellar Forge uses galaxy structure, mass distribution and age regions to deterministically produce plausible systems. Frontier official 2017 developer presentation https://www.youtube.com/watch?v=Vz3nhCykZNw indexed description only, not watched. Historical developer interview https://www.space.com/31366-elite-dangerous-stellar-forge-interview.html indexed. No internal algorithms, exact star distribution or live gameplay verified. No requirement to generate exactly 400 billion systems.
- ESA Gaia DR3 official data model https://gea.esac.esa.int/archive/documentation/GDR3/Gaia_archive/chap_datamodel/sec_dm_main_source_catalogue/ssec_dm_gaia_source.html direct lines 106–177,237: ICRS RA/Dec, reference epoch, parallax, proper motion components including cos(dec), uncertainties/correlations, different available astrometric solutions. Gaia release-scoped source identity and field definitions corroborated by https://irsa.ipac.caltech.edu/data/Gaia/dr3/gaia_dr3_source_colDescriptions.html indexed. DR3 explicitly selected, not latest release claim. No real catalog download, no distance estimator or astrometric propagation certified.
- NASA galaxy types https://science.nasa.gov/universe/galaxies/types/ directly opened, morphology and differences between spiral/barred, elliptical, lenticular and irregular; not an evolutionary sequence or quantitative density calibration. 
- Cesium 3D Tiles selection https://cesium.com/learn/cesium-native/ref-doc/selection-algorithm-details.html directly opened lines 13–20,105: bounding volume hierarchy, view culling, screen-space detail threshold and child refinement. Transfer architecture, not use Cesium SDK. Potree PDF search result not used (no PDF inspected).
- Random123 documentation https://random123.com/releases/1.00/docs/ directly opened lines 10–21: stateless keyed counter method, deterministic independent evaluation, not cryptographic. No Random123 source copied; illustrative simple hash below is NOT equivalent to a tested generator or a secure ID. Production generator algorithm deferred.
Internal exact reopened R05 cdd8ae0c228eebff7323ba47bc507d7b20a09ff6 (direct report), R11 c7bccb1642f6eddcff2bb876be549b94cff5ceaa, R12 4e0a275288c38274c22d4d791c9c25bf9e3850c7 and VCAM_PROGRAM. R05 direct indexed Cosmos findings and raw hash debt are evidence of system functionality, not proof of no existing galaxy functions in nested sources. No fresh raw Cosmos access attempted in this cycle; raw acquisition and inspect before implementation remain required. Do not rebuild or duplicate existing SSB/PWS system explorer or native World/Reality owner. 

## 2. Galaxy authoring and procedural model
M01–M04: galaxy is independently reusable astronomical spatial catalog; cosmology/Reality/Branch/chronology scope is explicit D18/MIB11 reference, never inferred from shape or coordinates. Galaxy ID, definition revision, generator family/version, seed as exact string, morphology, center/orientation/frame, explicit dimensions/units, density profile parameters, population/age/metallicity regions where evidence supports, validity, source/provenance. Galaxy morphology presets: spiral (disk, bulge, arms), barred spiral (+central bar), elliptical (3D ellipsoid with radial density), lenticular (disk/bulge, no prescribed arms), irregular (clumps/asymmetry), custom authored fields. Halo optional. Scientific approximation only; no source-backed density normalization, stellar mass function, age distribution or habitability chosen here. Galaxy shape is separate from distribution, star population and rendered glow; density field represents candidate number density not mass or luminosity by default. No universal star count, mandatory black hole, morphology-derived travel eligibility or automatic civilization/setting assignment. User-defined seed, dimensions, population estimate and visible point budget separate controls.
Candidate bounded model: evaluate nonnegative density in physical galaxy frame, use fixed canonical leaf cells and deterministic count/sample process. Integrate or bound density over cell volume, with explicit maximum attempts and capacity, avoid silently treating rejected/omitted samples as physical void. Possible log-spiral phase function with authored pitch angle, ellipsoid radius, disk scale-height and radial taper; exact formula, normalization and random distribution law pending M02/R16. Do not claim physical accuracy or enforce Earth-like science on anomalous settings. Preserve source object overrides/additions as separate authored layer, explicit overlap/suppression policy. Existing setting lore/GM-authorized objects override illustrative generation only through reviewed bindings. Named objects not automatically canonical by procedural existence. 
Seeded evaluation uses stable tuple of galaxy ID, immutable generator version, parameter revision/fingerprint, seed, canonical cell address, candidate index, named property stream. Parameter edit creates distinct generation identity; camera, zoom, thread/order, cache and current locale must not change candidate positions. Use counter-based/random-access family with specified integer operations, canonical encoding, reference vectors, cross-runtime verification; no global sequential RNG or Math.random for generated identities. Counts, positions and attributes have separated streams so unrelated attribute additions cannot shift other positions under same version. Boundary convention half-open intervals, negative cell indices floor not truncate; checked range and explicit units. Candidate identity tuple not hash alone; collision detection, stable strings, no dependence on name. No security from predictable PRNG. Do not use fixture hash as production generator. Fixed generation cells independent of render-tree depth; render octree aggregates are not alternate physical star populations. Materializing children must not move or duplicate leaf candidates. At distant LOD, show density samples/aggregate points clearly non-selectable as canonical systems; selecting region refines to leaf candidate or explicit authored record, not pin aggregate as star. 

## 3. Spatial indexing, scale and rendering
M03/M05/M12/M14 proposed hierarchy Galaxy > sector/neighborhood (spatial subset) > stellar system > celestial body/orbit > world/region > local encounter/deck. Galaxy and neighborhood are spatial authoring levels, not new cosmological domains. Octree or bounded hierarchical tiles index in galaxy-local units with fixed bounds and canonical child addressing; subdivision and visibility query independent of identity; deterministic traversal priority including stable tie-break, no locale-sensitive sort in production. Frustum cull, screen-space error/refinement, hard point/tile/time/memory budgets, hysteresis for LOD churn, cancel stale camera tasks, lazy generation, LRU bounded cache; retain last valid view until new selection ready. Start with small bounded canvas fixture, benchmark on target device before choosing WebGL/worker strategy and concrete budgets. No billions of rendered points or database writes. Distant glow/aggregate is visual density, not exact count of available stars. Low detail not evidence of emptiness. Accessible search/list for authorized pinned/known objects and local generated candidates, numeric coordinates, camera fit/reset and view labels. Full galaxy unrestricted procedural search not promised; bound queries to area, count and time. 
R11 binary64 30,000 ly example spacing 32768m. Retain stable galaxy coordinates in declared ly/pc or typed grid/local offsets, system-local km/m and orbit/body frames, never flatten all offsets to galaxy-scale meters. Choose absolute coordinate precision budget per scale, explicit transform and epoch, local origin for nearby geometry and camera-relative rendering. Store epoch and coordinate frame separately; real catalog ICRS observer coordinates not arbitrary galaxy-center axes. Gaia RA/Dec direction with known positive modeled distance d transforms to [d cos(dec) cos(ra), d cos(dec) sin(ra), d sin(dec)] only in explicitly declared Cartesian ICRS-aligned origin/epoch and radian angles. Parallax is measurement with error, negative/zero or poor quality cannot yield naive distance; even positive uncertain parallax requires appropriate inference, no default inverse for all records. Proper motion and radial velocity distinct, missing components unknown; no automatic linear extrapolation across arbitrary epochs. Catalog source IDs exact strings plus release, no JS number for 64-bit identifiers. Author fictional galaxy with named axes/units, coordinate transform from catalog only if known/approved. Astrometry uncertainty distinct from GM-hidden facts. R11 local state transform including velocity/origin rotation remains governing candidate. Galaxy layout edits do not translate pinned coordinates unless explicit reviewed relocation changes frame binding and invalidates dependent route revisions.

## 4. Sparse persistence and promotion workflow
Persistent record set: galaxy recipe/version+frame, authored/pinned system records and edits, explicit source references/overrides/suppression, approved routes and map links, campaign-specific discovery/placements stored under existing owners. Generated transient tiles are disposable cache, not project save. Distinguish preview star (ephemeral tuple), pinned stable system ID (durable, immutable coordinate at authoring epoch unless explicit relocation), imported catalog object (source namespace/release), authored system independent of generator. Pinned stable ID must not be derived solely from mutable seed or name; retain original tuple, immutable generator recipe ref, absolute galaxy position+precision/frame+epoch, source/author provenance, generated metadata snapshot and later approved edits. No generator-version change can reassign pinned ID or position, delete it or silently change its existing Cosmos document. De-duplicate same source candidate by exact binding; reject second promotion unless intentionally reviewed separate object; new recipe near pinned record not silently merged based on distance/name. Explicit collision/overlap policy and repair review. Preserve old versions for reproducible unpinned locations where available; otherwise mark old references unresolved and require restore or review. Routes, discovery, campaign placements and other durable references must use stable IDs (promote/review endpoints first), not ephemeral render points. Discovering/pinning state does not automatically grant player knowledge or ownership. Removal with dependent references blocked or explicit reviewed cascade; preserve lineage. Undo/rollback and import transaction; unknown extensions preserved without unsafe execution, no arbitrary HTML/JS in data. 
Illustrative storage arithmetic: 400 billion records * 64 bytes = 25.6 TB decimal before indexes/metadata; not an actual workload or required target. 1000 pinned records * 512 bytes = 512000 bytes before JSON/metadata; not a measured project size. Savings derive from sparse representation, not promise of fixed size regardless of authored content. Limits apply to generated tiles and project imports separately. Use existing private recovery/backup owner conventions, versioned independent C/M exchange, no dependency on other HTML runtime. Role-safe export: public recipe may reveal predictable procedural coordinates; never put secret authored object, hidden override, secret seed/recipe or undisclosed routes in player payload. If seed is public, generated objects are public computable backdrop, not proof of discovered gameplay information. Hidden procedural facts require trusted projection or separate non-shared recipe; offline role selector isn't auth. Filter before counts, spatial queries, caches, labels, routes, export and accessible list. 

## 5. Existing Cosmos integration
R05 exact report: Multiversal.CosmosWorld.v3 project stores space, worlds, celestialGraph, active, build, preferences; v1/v2/v3 import and rollback; 1–50 worlds. Multiversal.CelestialGraph.v1 primary, mapped scenario planets and extras (moon/companionStar/other), 2–20 planets, total 101 records bound. Existing graphSeed retains by sourceName (rename risk), default primary ID primary-star repeats across systems. Scope system stable ID + native body ID, keep native IDs unchanged; world document ID separate, SSB.A06 observer worldId can be bodyId. LinkFresh and graphHydrate require age/physical snapshot/body/sourceName binding; no invented IDs based on render array or names. Preserve exact v3 and legacy import semantics and original graph data; M07 adapter links project ID/hash/revision to pinned system, no second system object authority or duplicated orbital elements. If user develops candidate, explicit promote then create or link native Cosmos project via supported workflow, not auto-generate a full world record for every dot. Source identity conflicts and renamed planets require reviewed rebind; supplemental body world development restrictions remain. Use existing getScene/renderSystem camera and compressed orbital visualization; physical orbit data/epoch from source native graph projection, not visual scale or fallback preview IDs. Galaxy layer opens existing explorer, local encounter anchors separately mapId/revision/feature/port, no implicit travel/docking. Geological age, orbital elapsed seconds and campaign time distinct. MSLR/D18 law/reality and F014 travel/operations owner, not route distance grants. R14 exact drive/cosmology semantics next.
Raw Cosmos retrieval failed in R04 and was not retried R13; before code M01/M02 obtain exact raw bytes and inspect embedded SSB/PWS/recovered material, compare existing galaxy/sector functions, extend rather than replace. No proof absence of preexisting galaxy support. This blocker is not closed by public research.

## 6. Candidate exchange and decisions
Proposed GalaxyDefinitionRef {galaxyId,definitionRevision,frameRef,epoch,recipeRef,version,seed,parametersHash,source,visibility}; ProceduralCandidateRef {recipeRef,cellAddress,index}; PinnedSystemRef {stableId,galaxyRef,position+units+frame+epoch,originCandidate/catalogRef,sourceSnapshot,nativeCosmosRef,revision}; NeighborhoodQuery {authorizedScope,bounds,detailBudget,frame,recipeRef}; TileProjection {tileRef,bounds,lod,aggregateOrSelectable,points,validity,budgetStatus}; native body/world/map references separately. Names illustrative, schema approved only I01/R16. Semantic route nodes stable and role-safe; display/prediction not authoritative time or route cost. M02–04 implementation decisions: exact generator and distribution, input canonicalization, tile bounds, sparse storage caps, frame precision budget, regeneration UI, migration/unknown fields, public vs restricted seed. No new native canon or license dependencies. 

## 7. Executed synthetic reference checks
Original dependency-free JS fixture, intentionally uniform 8 candidates per cell, simple 32-bit hash for position values, full tuple candidate key. 12/12 checks passed in isolated JS runtime. Checks verify basic independent cell order, boundaries, namespaces, version separation, pinned record retention, JSON save shape, promotion deduplication, string catalog IDs and cache cap. Important limits: pin object not mutated by fixture because generation is isolated, not proof real regeneration migration; last recomputation check compares two independent identical calls, not a real cache read-back; no statistical RNG quality, galaxy morphology, rendering, GPU, real data, cross-runtime, security, performance or native integration validation. Fixture save ASCII size 221 bytes for one pin plus recipe, not a production storage estimate. No test of native Cosmos file.
```json
{
  "passed": 12,
  "total": 12,
  "tests": [
    {
      "name": "independent cell traversal order",
      "pass": true
    },
    {
      "name": "half-open cell membership",
      "pass": true
    },
    {
      "name": "unique full tuple keys",
      "pass": true
    },
    {
      "name": "galaxy namespace separates same cell",
      "pass": true
    },
    {
      "name": "generation version changes candidate references",
      "pass": true
    },
    {
      "name": "pinned coordinates survive regeneration",
      "pass": true
    },
    {
      "name": "save/reopen preserves pinned record",
      "pass": true
    },
    {
      "name": "promoted candidate deduped",
      "pass": true
    },
    {
      "name": "procedural samples not in saved project",
      "pass": true
    },
    {
      "name": "catalog integer string round trip exact",
      "pass": true
    },
    {
      "name": "bounded fixture tile cache",
      "pass": true
    },
    {
      "name": "evicted cell recomputation identical",
      "pass": true
    }
  ],
  "fixture": {
    "cells": 3,
    "candidates": 24,
    "pinned": 1,
    "serializedSaveBytes": 221,
    "cacheTiles": 8,
    "cacheCandidates": 64
  },
  "scope": "synthetic uniform cells, not galaxy density model, security or production performance"
}
```
Reproduction (Node-compatible, no dependencies):
```javascript
function reference(){
 const tests=[];const check=(name,pass)=>tests.push({name,pass:Boolean(pass)});
 // Deliberately simple 32-bit fixture hash, NOT production RNG or secure identity.
 const hash=s=>{let h=2166136261;for(let i=0;i<s.length;i++)h=Math.imul(h^s.charCodeAt(i),16777619);return h>>>0};
 const key=(g,v,c,i)=>JSON.stringify([g,v,c,i]);
 const cell=(g,v,seed,c)=>Array.from({length:8},(_,i)=>({ref:key(g,v,c,i),xyz:c.map((n,a)=>n+hash(JSON.stringify([g,v,seed,c,i,a]))/4294967296)}));
 const cells=[[0,0,0],[-1,0,2],[4,1,-2]];
 const sample=(order,v=1)=>order.flatMap(c=>cell("g",v,"fixture",c)).sort((a,b)=>a.ref.localeCompare(b.ref));
 const baseline=sample(cells),again=sample([...cells].reverse());
 check("independent cell traversal order",JSON.stringify(baseline)===JSON.stringify(again));
 check("half-open cell membership",cells.every(c=>cell("g",1,"fixture",c).every(s=>s.xyz.every((x,i)=>x>=c[i]&&x<c[i]+1))));
 check("unique full tuple keys",new Set(baseline.map(s=>s.ref)).size===24);
 check("galaxy namespace separates same cell",cell("g",1,"fixture",cells[0])[0].ref!==cell("h",1,"fixture",cells[0])[0].ref);
 const pinned={id:"authored-1",sourceRef:baseline[0].ref,xyz:[...baseline[0].xyz],frame:"g-local",epoch:"fixture"};
 const snapshot=JSON.stringify(pinned),regenerated=sample(cells,2);
 check("generation version changes candidate references",regenerated.every(s=>!baseline.some(t=>t.ref===s.ref)));
 check("pinned coordinates survive regeneration",JSON.stringify(pinned)===snapshot);
 const save={generator:{galaxy:"g",version:2,seed:"fixture"},pins:[pinned]};
 check("save/reopen preserves pinned record",JSON.stringify(JSON.parse(JSON.stringify(save)).pins[0])===snapshot);
 const render=points=>points.filter(p=>p.ref!==pinned.sourceRef).concat([pinned]);
 check("promoted candidate deduped",render(baseline).length===24);
 check("procedural samples not in saved project",!Object.hasOwn(save,"points")&&save.pins.length===1);
 const catalogId="5853498713190525696";
 check("catalog integer string round trip exact",JSON.parse(JSON.stringify({catalogId})).catalogId===catalogId);
 const tiles=new Map();for(let i=0;i<100;i++){tiles.set(i,cell("g",1,"fixture",[i,0,0]));if(tiles.size>8)tiles.delete(tiles.keys().next().value)}
 check("bounded fixture tile cache",tiles.size===8);
 check("evicted cell recomputation identical",JSON.stringify(cell("g",1,"fixture",[0,0,0]))===JSON.stringify(cell("g",1,"fixture",[0,0,0])));
 return {passed:tests.filter(t=>t.pass).length,total:tests.length,tests,fixture:{cells:3,candidates:24,pinned:1,serializedSaveBytes:JSON.stringify(save).length,cacheTiles:tiles.size,cacheCandidates:tiles.size*8},scope:"synthetic uniform cells, not galaxy density model, security or production performance"};
}
const result=reference();
console.log(JSON.stringify(result,null,2));
if(result.passed!==result.total)throw Error("Reference fixture failed");
```

## 8. Later acceptance and disposition
M02 morphology controls and bounded density count statistical checks, M03 independent camera traversal/order/LOD seam and no duplicate canonical population, M04 exact promotion/seed changes/pin/route continuity and transaction rollback, M05 neighborhood distances and unknowns, M07 native Cosmos roundtrip and body/world identity/rename, M11 permissions and role-safe serialization, M12 precision and frame transforms, M13 legacy and version conflicts, M14 bounded visible points/cache/time under target hardware and accessible alternate list. Test actual generated density distribution and cross-engine deterministic reference vectors, large-coordinate local offsets, multi-galaxy scopes, stable pin after parameter edits, reload/invalid import, old recipe unavailable, no concealed seed/override leak. R05 raw blocker, R02 mechanics ambiguity and R03 station conflict remain. No HTML or production tests this research stage. Next R14 — Travel and Routing, including native drive/cosmology restrictions, road and stellar graph, costs/eligibility/time and route vs physical distance. R16 review and decisions before I01.
