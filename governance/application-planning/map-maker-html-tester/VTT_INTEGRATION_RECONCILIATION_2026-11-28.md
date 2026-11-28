# VTT integration reconciliation — source findings

28 November 2026. Owner-directed continuation after the six VTT component deliveries. Source review only: no new executable changes, test runs, device claims, selector changes or production deployment.

## Outcome and next implementation boundary

The six standalone component deliveries remain verified only at their recorded boundaries. The next product work belongs to the existing PCV-03F service-first implementation, followed by the already governed action/encounter owners. Do not create VTT-P07 or restart GM/map implementation programs merely to close an evidence gap.

The immediate focused check is consistency of the service destination used by native authenticated HTTP, WebSocket tickets/connections and the advisory-event polling fallback. Then exercise the existing campaign/session-to-scene handoff through the normal application route. This is a source-derived next check, not a reproduced installed failure.

## Current facts

| Source | Observed fact | Implication |
| --- | --- | --- |
| Live operations/CURRENT.json | PCV-03F is in progress on work/pcv-03f-service-first-certification; GM-00 is a read-only baseline and MMHT remains standalone scope | Preserve selectors and existing domain owners |
| Main App.tsx line 150 | Sessions passes null legacy presence/context | Main alone does not show the current service-first candidate integration |
| Candidate App.tsx lines 183–210 and 305–307 | Creates Pcv03ServiceConnectionController, observes current connection selection and passes profile/store/people/selectedContext/controller into Sessions | Existing connection wiring must be reused; null legacy presence/context is not by itself proof that the service-first candidate is disconnected |
| Candidate Pcv03eSessionWorkspace.tsx | Provides campaign/invitation/connection UI; its displayed legacy props.context session label is optional | Connection UI is not certification of a launched native map, accepted Character projection or action queue |
| Candidate Pcv03ServiceConnectionController interface | Public port exposes account/campaign/connection operations; accepted projection cache and current service session are private | A VTT handoff must compose existing accepted projection/authorization owners, not reconstruct session truth from UI labels |
| Candidate App.tsx line 185 | Explicitly passes https://multiversal-pcv03f-session.onrender.com to the client | This overrides the constructor's environment-default base |
| Candidate pcv03SessionServiceClient.ts lines 35–40, 77–80, 109 | Native JSON/group requests use native account.request; realtimeUrl derives WSS origin from the separately supplied base | The two destination authorities can diverge after a provider change. Current runtime divergence or service outage was not measured |

The hard-coded legacy address is a confirmed source fact. It is not proof that all installed HTTP traffic is sent there: native HTTP takes a different transport path. No service credentials, endpoints or deployment variables were changed by this review.

## First focused implementation/verification

1. Resolve a single approved session-service destination from the current account/native transport configuration and ensure the WebSocket destination agrees with that trusted origin. Do not invent a Northflank URL or change production configuration from this audit.
2. Verify both native HTTP and advisory WSS use that destination after a provider/configuration change. Verify a stale legacy origin is not used. Retain authenticated polling fallback when WSS is unavailable, with correct offline/retrying/connected UI states.
3. Keep the existing controller and account-generation guards. A saved profile, invitation or campaign label must not create an authenticated connected state.
4. After accepted campaign/session bootstrap, derive scene/map/source-binding/permission/Character projection from existing service owners. The VTT composition must invalidate private state on account, membership, scene, source or authority change.
5. Test the smallest real flow: two distinct accounts/devices; GM campaign and accepted player membership; accepted session/scene; native map and controlled actor projection; one versioned command; verified accepted state on both sides; interrupted response and one-result recovery; revocation clearing.
6. Do not declare PCV-03F complete or activate PCV-04 until its required installed proof passes. A6/A7 combat, turn-resource and region/travel acceptance remain with their existing later owners and gates.

## Acceptance reconciliation

| Existing phase | Remaining concrete boundary | Existing home |
| --- | --- | --- |
| P01 synchronization | Production native/Character/rights bindings, accepted projection, reconnect | PCV-03F A3/A5 service and installed-client composition |
| P02 visibility | Real per-account Character/light/privacy and authorized map lifecycle | Existing visibility, Character, rights/media and session owners |
| P03 movement | Remaining-turn/terrain/resource validation and accepted state | Existing action/encounter owners; no renderer budget ledger |
| P04 encounter | Real GM approval, same-sheet accepted changes and durable A6-to-A7 recovery | Existing A6/A7; respect PCV sequencing |
| P05 GM workspace | Online group operations, player portraits and polling/reconnect | Existing scene/action/media and service owners |
| P06 travel/regions | Accepted online cross-scene transition, destination media/session staging and snapshot-bound effects/audio | Existing lifecycle/action/encounter/media owners |
| Original 24-step debt | Real browser, installed Windows/Android, receiving-tool, storage/performance and long-session qualification | Original acceptance matrix and existing product gates |

The latest standalone source package contains the actual contracts/adapters, tests and explicit fixture boundaries. It does not supply a production rules engine or independently certify an external accepted-result ledger.

## Source evidence

Fresh reads in this continuation:

- AIOC CURRENT blob 84f137a2bcc0d27e3123b36c13e75ce829eecc42; state revision 684.
- AIOC LANES blob 1124c6634fb6218557d8582804bc1a5606aaa635.
- GM tracker blob 13d4c1a6803e085efa95c2f4385b11309c765b19.
- PCV-03F selected work record blob a0142b8c2c74483dee9f547cac70a4af14babe86.
- Application main App.tsx blob 3e7c8581d2aa2ef5649caec03ae1f00c885f82f5.
- Candidate App.tsx blob f33485e1252c4259fb1b06b90df8b8a594cbdd95.
- Candidate Pcv03eSessionWorkspace.tsx blob 76ddcfc68a58fa24765570042431da8c452ff06f.
- Candidate pcv03ServiceConnectionController.ts blob 33a05b846a660d585c9b117e392f740e3e89d9cd.
- Candidate pcv03SessionServiceClient.ts blob 6eb35914d149ffc22f500296ba1ab26d59c2f154.
- Saved VTT plan version 8 and step-6 report were read from their current saved versions.

Application source paths above are under apps/client-ui/src/, with product/ for the named session components. Candidate ref is work/pcv-03f-service-first-certification. Blob hashes pin the reviewed bytes, not a new build or installed artifact.

## Execution limitation

The execution environment is marked unavailable and a single command attempt returned “No usable execution environment is available.” Therefore no application patch, new HTML, compilation, runtime check, package or device proof was produced in this continuation. No unchanged tests were reported as freshly passed. This document preserves the source audit and the next bounded implementation/check rather than fabricating a seventh feature phase.

Latest delivered HTML remains Multiversal_Connected_Scenes_and_Regions.html (Library libfile_0cd2c60b9cac81918b9e5a65b8042197), source archive libfile_16c060a12a608191a51bd2f48720cfc8 and step-6 report libfile_926255f0c7a481918167643d279857b3. Their recorded 150 checks belong to the prior step-6 delivery and were not rerun here.
