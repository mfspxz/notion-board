# EXPANSION WAVE 19 — CuteCity C2 1 → 200 (resume file)

Lane: notion-expansion-c2 subagent, started 2026-11-23 ~13:11 PST. Zack's order Nov 23 ~09:52 PST.
Ledger start: seq 17917. Board DB: 42198a9c-4d31-81a9-8530-e0ab69332d38; data source: 42198a9c-4d31-816f-8497-000bb2be97b9.
Rule: this file is the state. If the lane dies, resume from here.

## Baseline
- Existing CuteCity C2 rows on board: exactly 1 — NB-CUTECITY-C2 (SPECIFIED, pointer row; Owner "another Muse process (2026-11-23)"; Evidence: "Existing page 42198a9c-4d31-8107-8158-c14a4d5bc542. Pointer row only.").
- New ID scheme: C2X-001..C2X-199 (expansion namespace, no collision with WO-* / C2GIS-* registers).
- Property shape: Title, ID, Project="CuteCity C2", Status (SPECIFIED or QUEUED), Owner, Evidence=<checkable acceptance text>, Source="Expansion Wave 19".
- RAM at start: 1955 MB available (gate ≥800 OK). Disk: 86G free.

## Found state (established BEFORE authoring, from the estate record)
CuteCity C2 is the estate's **GIS software suite** — an operator map / command-and-control GIS system,
explicitly "distinct from the public Cute City website" (WO page). Three component families:

1. **ODIN** — the C2 map + heartbeat path. Backend: ctcc-router Worker (~/workspace/ctcc-router;
   heartbeat ingest, migration 0002 heartbeat_points query layer, /positions + /devices, 40/40 tests
   at ship, ledger seq 85). Frontend: odin-map Worker (tentacle-corp/odin-map +
   tentacle-corp/infra/odin-map: worker.js, wrangler.toml, build-inline.mjs; Leaflet/CARTO dark
   console, PWA offline, hard lock screen, secret-gated fail-closed per privacy directive ledger 83).
   KNOWN GAP (goal_a3ce043c0f26, odin-map-screenshot-verification): the odin-map frontend never
   requests ?format=cot — the synthetic heartbeat → CoT materialization → rendered marker chain is
   UNPROVEN end to end; a minimal fix is staged. The fix and the screenshot proof are OWNED by that
   goal / the tentacle track — wave 19 boards C2-side contract + acceptance items only.
   Producer state: heartbeat_points = 0 rows ever (GPS producer never ran; HEARTBEAT_SECRET is
   Zack-side — GPS-PRODUCER board row owns that gate; C2 items never treat it as C2's to clear).
2. **SHAMBHALA (S.H.A.M.B.A.L.A.)** — festival logistics C2 (parking/GIS system). Recovery record
   (ledger seq 250): "festival logistics C2, 10 organelles, 218 tests" — a CLAIM from the recovery
   manifest, not re-verified since. Trees: ~/workspace/shambhala (13 crates: sham_api, sham_domain,
   sham_layers, sham_odin, sham_odin_svc, sham_offline, sham_organelles, sham_redteam, sham_routing,
   sham_rts, sham_spatial, sham_vehicles, sham_webui; organelles/ holds 11 manifest+execution pairs:
   astar, eta, gesture, layers, odin-svc, offline, ping, redteam, route, vehicles, zone — 11 on disk
   vs 10 claimed, a count reconciliation item) and ~/workspace/restored/shambhala (merged restore,
   signed MANIFEST.jsonl + MERGE-REPORT). Plus shambhala-dig and shambhala-review2-17 dirs.
   Canonical-tree question (live tree vs restored merge) is OPEN and boarded, never assumed.
3. **The gis Rust workspace** (~/workspace/gis) — the shared GIS core. 18 crates: geo_core
   (coordinates, tracks, ingest validators), gis_redteam (adversarial battery, 10 fixed attack
   shapes), offline_packs (.gispack packs, blake2b manifests — manifest UNSIGNED, whole-pack
   rewrite is silent; AUDIT-APPLICATION R-8), coombs + coombs_data (validate_all gates place data),
   saltspring + saltspring_data, route, map_export, ortho, poi, gis_api, palontour, client_template,
   open_data, gis-organelles, gis_docs, repomix_mine. Data: mirrors/ (bcgn_coombs_bbox.json,
   bcgn_saltspring_bbox.json, mirror-log.json), packs/ (saltspring-demo-z10-12.gispack, tileset.json),
   sites/ (coombs.svg, saltspring/). Brutal-audit applied 2026-10-10 at 5840a9d / pass cc69b0f;
   current HEAD is 2ca2713 — the audit predates HEAD, staleness boarded. Threat model (REDTEAM.md):
   spoofed GPS tracks, forged map features, tampered offline packs, poisoned mirror data.
   R-11 UNKNOWN list stands in AUDIT-APPLICATION.md.

Tranche seed: the WO page's C2GIS-001..010 (inventory C2/SHAMBHALA/ODIN; canonical revisions;
zones/layers/events/roles requirements; synthetic event → marker path; ODIN CoT gap reproduce/refute;
CRS/provenance/access inventory; permission boundaries with synthetic roles; offline behavior;
Park Send Wreck reconciliation; receipt). Wave 19 decomposes these — it does not duplicate them
(they live on the page as checkboxes, not board rows).

Cross-references (owning tracks, not duplicated): odin goal_a3ce043c0f26 (CoT fix + screenshot proof);
SSX-111 (Slasher board owns the *verdict* on reusing "the Odin C2 map frontend component (city-012)";
C2 owns the component itself); SSX-195 (gis shared crates geo_core/coombs/palontour are C2-side);
Coombs Map board (client delivery for Nick — C2 owns the coombs core crates); Park Send Wreck board
(its own GIS/layout; C2GIS-009 reconciliation is C2-side); PALANTOUR (Full-Send owns the app;
palontour gis crate is C2-side); GPS-PRODUCER / Fourthwheel (producer + HEARTBEAT_SECRET gate);
Estate Infrastructure (ctcc-router Worker ops).

## Plan
- [x] Read BOARD.md, EXPANSION-MS.md, extracts; establish baseline (1 row).
- [x] Fetch the C2GIS WO page live; ground in ledger/memory/workspace (ODIN seqs 78/83/85/91, SHAMBHALA seq 250, gis AUDIT-APPLICATION, goal GOAL.md).
- [x] DeepSeek draft pass against found facts only → curated (record below).
- [x] Author C2X-001..199 → extract/rows_c2x.jsonl (authoring script: extract/author_c2x.py).
- [x] Deterministic gate PASS: 199 items, unique C2X-001..199, no title dup vs NB-CUTECITY-C2 or within set (normalized), every title verb-first naming a concrete artifact, every Evidence carries an "Acceptance:" line, statuses 10 SPECIFIED + 189 QUEUED (no state inflation).
- [x] Posted in 8 batches (25×7 + 24) via extract/post_c2x.py (progress extract/c2x_progress.json): 199/199 created, zero errors, no 429.
- [x] Verified by fallback (batch acks + notion-fetch + notion-search); live SQL attempted once and refused (usage_limit_reached, not retried) — SQL rechecks OWED for waves 18 + 19 with expected counts recorded below.
- [x] Ledger completion entry: seq 17918 (start seq 17917).

## Theme map (target counts)
A Record & referent integrity (12) · B Component inventory & canonical revisions — C2GIS-001/002 (20) ·
C gis workspace core verification (24) · D Ingest boundary & validators (16) ·
E Offline packs, mirrors & provenance — C2GIS-006 (16) · F ODIN contract & CoT acceptance — C2GIS-004/005 (22) ·
G Heartbeat ingest interface (10) · H SHAMBHALA festival-logistics C2 (22) ·
I Zones, layers, events & operator roles — C2GIS-003 (14) · J Permission boundaries & privacy — C2GIS-007 (12) ·
K Offline behavior & recovery — C2GIS-008 (10) · L Park Send Wreck reconciliation — C2GIS-009 (8) ·
M Client deliveries on the shared core (8) · N Manual, receipts & close-out — C2GIS-010 (5) = 199

## DeepSeek curation record
One direct-route pass (deepseek-flash via custom.legacy-deepseek/bin/deepseek-chat; ai-router pin avoided per brief), fed ONLY the found facts. It returned a reasoning trace with ~28 draft titles embedded and invented nothing — no features, dates or people beyond the brief. Adapted as sharper framings (~6): the lock-screen drill and secret-gate drill on the ODIN frontend (Theme F), the whole-pack rewrite attack test against the unsigned manifest (Theme E), the security-audit re-run at HEAD vs the audited revision (Theme C), the organelle-manifest count reconciliation (Theme H), the live-tree vs restored-merge comparison (Theme H). Dropped (~22) as coarse restatements of chains this set decomposes more finely: per-validator titles (Theme D carries them per validator with the audit's own catch/can't-catch bounds), per-endpoint titles (Themes F/G split /positions and /devices into contract fixtures, gate probes and census items), the single "inventory 13 crates" title (Theme H does per-crate verification), the single "distinct from public website" title (Theme A records the separation once, as a record item). Reasons: granularity — the wave standard is per-artifact items with named acceptance, not theme-level titles.

## Posting log
- 2026-11-23 ~13:16 PST: batches @0/25/50/75/100/125/150 (25 each) + @175 (24) — all ok:true. Cumulative 199/199. Progress: extract/c2x_progress.json (199 done IDs). Rows: extract/rows_c2x.jsonl; scripts extract/author_c2x.py / extract/post_c2x.py.

## Verification
**Caveat — the closing SQL verification could not run.** One live SQL attempt (project counts) was refused with `usage_limit_reached` (~13:19 PST; the Query Data Source allowance had not reset — wave 18 exhausted it ~13:04 PST; per the response's own guidance and the brief, it was NOT retried). This also means the still-owed **wave-18 recheck could not be run in this pass either — it remains owed.**

Fallback verification, same standard as waves 4–8/13/14/15/18:
- All 8 create batches ok:true, matching c2x_progress.json's 199 done IDs (C2X-001..199).
- notion-fetch of C2X-009 (page 42198a9c-4d31-811c-a6a9-f0721faad6b1) returned the exact property set: Project "CuteCity C2", Source "Expansion Wave 19", Status SPECIFIED, Evidence intact.
- notion-search indexes C2X rows under the Factory Board (C2X-009, C2X-031, C2X-072 confirmed with correct titles).
- Project total 200 = 1 (extract-verified baseline NB-CUTECITY-C2) + 199 created.

**SQL rechecks OWED after the allowance resets (batch both in one pass):**
- Wave 18: Project "Salt Spring Slasher" = 200, Source "Expansion Wave 18" = 199.
- Wave 19: Project "CuteCity C2" = 200, Source "Expansion Wave 19" = 199, board total = 4,209.

## Close-out (C2X-199)
- Posted: 199 new items C2X-001..199 (10 SPECIFIED + 189 QUEUED), 14 themes: A record & referent integrity (12) · B component inventory & canonical revisions, C2GIS-001/002 (20) · C gis workspace core verification (24) · D ingest boundary & validators (16) · E offline packs, mirrors & provenance, C2GIS-006 (16) · F ODIN contract & CoT acceptance, C2GIS-004/005 (22) · G heartbeat ingest interface (10) · H SHAMBHALA festival-logistics C2 (22) · I zones/layers/events/roles, C2GIS-003 (14) · J permission boundaries & privacy, C2GIS-007 (12) · K offline behavior & recovery, C2GIS-008 (10) · L Park Send Wreck reconciliation, C2GIS-009 (8) · M client deliveries on the shared core (8) · N manual, receipts & close-out, C2GIS-010 (5).
- The C2GIS-001..010 tranche is decomposed, not duplicated; the ODIN CoT fix + screenshot proof stay owned by goal_a3ce043c0f26 (Theme F boards C2-side contract/acceptance only); the GPS producer + HEARTBEAT_SECRET stay with the Fourthwheel/GPS-PRODUCER track (Theme G records the seam).
- Top remaining unknowns, by name: the canonical shambhala tree (live vs restored merge); the SHAMBHALA recovery claims (10 organelles vs 11 on disk; 218 tests unverified); the gis audit's staleness at HEAD 2ca2713 and its R-11 UNKNOWN list; the ODIN CoT chain (unproven end to end); whether sham_odin shares anything but a name with ODIN; the C2/PSW forks.
- Board: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38
