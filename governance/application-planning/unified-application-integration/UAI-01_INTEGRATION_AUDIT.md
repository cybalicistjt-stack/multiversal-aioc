# UAI-01 — Source comparison and service readiness

2026-12-09. Source-only audit; no app implementation, data restore or installed
certification. Candidate registration is effective only after protected-main
publication. Existing PCV-03F/MTLC/AXI selections are preserved.

## Observed position

| Boundary | Actual evidence | Result |
| --- | --- | --- |
| Service | GET `/health` on the configured Northflank HTTPS endpoint | HTTP200, `ok:true`, `databaseCanonical:true`, exact source head `1f31bfbcf994dcdf273ad83b433ee62032fa6234` |
| Accounts | GET `/v1/account`, no credentials | HTTP503, `account_identity_unavailable`, `Account sign-in is not configured.` |
| Target data | Neon project `orange-art-58983027`, branch `br-bitter-resonance-bdgdslze`, DB `multiversal_pcv03f_certification` | One service table `public.mv_pcv_records`; aggregate query returns no collections, zero records |
| Diagnostics | Health field and exact exporter source | `diagnosticsRepositoryReady:false`; server credential plus authorized subject/user scope required |
| Native target | `governance/application-planning/validation-core/PCV03F_SERVICE_TARGET.json` at deployed source | Still points to `https://multiversal-pcv03f-session.onrender.com` |
| Native CSP | `apps/desktop-tauri/src-tauri/tauri.conf.json` at deployed source | Network allowlist contains only Render HTTPS/WSS, not Northflank |
| Installed pair | No current packages installed or exercised in this audit | Not verified |

Raw bounded public HTTP responses and the non-personal aggregate database query
are in `UAI-01_READINESS_EVIDENCE.json`. No connection strings, passwords, account
records, private keys or user token material were collected.

### Database interpretation

`PostgresPersistencePort.open()` creates `mv_pcv_records` and its indexes before
the service starts. `/health` then checks `SELECT 1`. The table and health response
prove schema/connectivity, not restored campaigns/accounts/content. Zero records
is compatible with a newly initialized target. It does not establish what remains
in an offline backup, another branch or the former provider.

The known provider-continuity packet on
`ops/xtra-provider-continuity-backup-20261102` explicitly describes a redacted
configuration inventory and export helper, not a database dump or secret backup.
The inspected deployment branch contains no verified restore artifact. The owner
reported a backup; preserve that statement and locate its actual source/version
before deciding recovery is impossible. Do not overwrite or reset a source DB.

### Identity interpretation

At service startup, `MULTIVERSAL_ACCOUNT_ISSUER` controls whether the canonical
account service is created. Its configuration also needs the client ID, HTTPS
callback and private lifecycle client. The existing UADS admission documents admit
a reference Keycloak/PostgreSQL/mail/browser engine and retain installed/live
activation boundaries. Neon database access is not account-provider admission.
Do not substitute Neon Auth or a new provider without an explicitly reviewed
compatibility decision.

The next real identity step is an existing approved issuer/configuration or an
owner-reviewed hosting plan for that admitted engine. This audit creates neither
a provider nor a credential, and authorizes no new paid resource.

## Exact tester inspected

- Filename: `Multiversal_UXR_Final_Cumulative_Playtest.html`.
- Library ID: `libfile_45542b02e8e881918c8dd4e921074cc7`.
- Immutable file: `file_0000000085dc81f6a05cdd9d318b7937`.
- 68,473,861 bytes; SHA-256
  `f78139c2846e11429db5ce9f3490cd8c7f3d1e1e5cb6ff9de5868dd25b1769db`.
- 174 script elements; 129 base64/gzip embedded blocks decoded without error;
  41 executable script bodies passed `node --check`; 25 routes mapped.
- The executable bodies, embedded data and decoded block hashes are separately
  recorded. Two JSON blocks and two text/plain child-code templates account for
  the other script elements. The 41 syntax checks cover executable host blocks,
  not every script inside decoded child documents.

The source advertises eight older standalone owners through its SOURCES manifest.
This audit pins that manifest but does not independently reassemble their original
full files and certify its advertised byte equality. The attached conversation's
older gameplay/navigation/backup test counts were not rerun and are not adopted
as this audit's results.

Reproduce the static check with:

```sh
python governance/application-planning/unified-application-integration/audit_source.py \
  /path/to/Multiversal_UXR_Final_Cumulative_Playtest.html /tmp/uai-source-inventory.json
```

The auditor uses Python's standard library and Node. No browser environment or
third-party Python package is required. It never edits the input.

## Integration crosswalk

The complete machine-readable crosswalk has one row per route in
`UAI-01_ROUTE_CROSSWALK.csv`.

| Tool family | Existing product boundary to retain | Integration requirement |
| --- | --- | --- |
| Home and navigation | `App.tsx`, `ProductHome`, native account-first shell | Preserve presentation while retaining account gating and one route owner |
| Character/player sheet, NPC and creature authoring | A4 character identity, A3 membership and A5 submission/cast | Draft/approve/return adapters; source IDs and versions survive |
| Campaign/GM, actions and rules | A5 Session and canonical action/ruling/combat owners | Authenticated intent/projection flow, not local GM mode |
| Maps/Connected Scenes/spatial/timeline | Map geometry and A5 scene/time owners | Versioned references, controlled publication and scoped token/visibility commands |
| Inventory, facilities, materials, economy, FACS | Existing custody, wallet, recipe, property and production owners | One authoritative ledger and reviewed transactional receipts |
| Fleet, controller and salvage | Vehicle, crew/station and cargo owners | Distinguish independent rehearsal from station-authorized operational changes |
| Cosmos, NPC/Creature Studio and Timeline Studio | Their existing authoring owners | Local projects first, explicit source/rights-checked shared references |
| Corpus and research | A2 authorization and canonical content provenance | Permission filter before results, counts, suggestions and export |
| Identity and recovery | Native account client, account-scoped storage and secure credentials | Migration review only; a local reference cannot activate an account |
| Cozy Solo | Independent Personal practice owner | Keep isolated; never award connected progress from rehearsal |

## Concrete integration gaps

### Packaging and presentation

The installed app currently registers eight top-level routes: Home, Account,
Campaigns, Characters, Library, Sessions, People and Worlds. The tester registers
25 tools under eight groups. Keep a single installed shell and map the extra tools
under those product routes; do not paste a second complete application into it.

The tester decompresses embedded source, substitutes shared assets/tables, injects
presentation patches, constructs `iframe.srcdoc`, and accesses selected child
owners. Some workspaces allow scripts and same-origin access. The installed CSP
uses `script-src 'self'` and has no approved inline/script injection path. Therefore
drop-in embedding is not yet a working native integration recipe. UAI-02/03 must
extract pinned resources and introduce narrowly scoped adapters/capabilities;
opening CSP to arbitrary inline execution is not an accepted shortcut.

No combined APK has been built. The prior conversation's package size was an
illustrative compressed additive estimate, not a measured integrated package.

### Storage and migration

The tester's host uses IndexedDB `multiversal-consolidated-uht-v1` and a `saves`
store, with namespaces for character, GM, map, downtime, recovery, FACS, economy,
scenes, timeline, spatial, UI, vehicle-control, astral-mapping, NCCT and TCTS.
Additional private checkpoint slots and independent module exports exist. Some
live/transient owners are explicitly outside a host backup's coverage.

The installed account client delegates token, key, session and context operations
to native commands. App.tsx constructs account-scoped native document stores and
stops account work across generation changes. A raw browser backup must never be
written as a verified native account or membership. Migration needs explicit
format/version/size/source validation, preview, conflict handling, consent,
account assignment and recoverable commit. Preserve original exports separately.

### Visibility, rules and content

Tester `mode`/`mvAllowed` is local presentation state. Prototype player views do
not remove GM/private information from an already shipped HTML payload. Classify
embedded content, art provenance and restricted/private records before native
packaging. UI parity cannot replace server filtering or entitlement checks.

Use CURRENT's CORE26-CURRENT-01 before resolving species differences. Do not
equate raw catalog rows, source profiles, rehearsal controllers, native domain
owners and certified unique gameplay definitions. No rules or species canon was
changed by this audit. The owner has not yet reviewed/accepted the final UXR
visual delivery in the supplied exchange.

## Ordered next work

1. Locate the actual database backup and record provenance and isolated restore
   evidence; keep the empty target/source distinction explicit.
2. Recover approved identity-engine configuration or prepare its hosting decision;
   do not request account passwords in chat or issue new provider credentials.
3. Prepare the provider-neutral native endpoint/CSP/packaging-target change through
   PCV-03F. Require focused allowed-origin/rejected-origin tests and exact-head
   service/package verification. Existing packaging tooling already checks health
   source head against its expected candidate.
4. Re-enable repository diagnostics with a narrowly scoped server-held credential
   and authorized subjects after identity configuration; retain local exports.
5. Select UAI-02 explicitly for shell/resource/adaptor work. Start with local
   creation and clear synchronization status, retaining all native account gates.
6. Produce UAI-03 private packages only after relevant native build/acceptance
   gates; then verify the first GM plus player campaign scenario.

## Validation boundary

PASS here means source identity, decoding, syntax, complete route mapping and the
specified read-only HTTP/database observations. It does not mean working UAI
runtime integration, restored data, accounts, rights admission, native persistence,
physical devices, gameplay or public release. No live configuration, credentials,
data or application branch was changed in this audit.
