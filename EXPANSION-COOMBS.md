# EXPANSION WAVE 21 — Coombs Map 2 → 200 (resume file)

Lane: notion-expansion-coombs subagent, started 2026-11-23 ~13:26 PST. Zack's order Nov 23 ~09:52 PST.
Board DB: 42198a9c-4d31-81a9-8530-e0ab69332d38; data source: 42198a9c-4d31-816f-8497-000bb2be97b9.
Rule: this file is the state. If the lane dies, resume from here.
RAM at start: 1,265 MB available (gate ≥800 OK). Disk: 86G free.

## Baseline (extract-verified)
- Existing Coombs Map rows on board: exactly **2**.
  - WO-05 "ODIN Coombs — boundary decision + Rust atlas app" (TEST-VERIFIED, Source full-send/REGISTER.md; Evidence: coordinator re-ran proof suite 5/5; ledger 17550/17552/17553; OPERATIONALLY VERIFIED NO).
  - NB-COOMBS-MAP "Coombs Map for Nick — GIS work order (EXISTING Notion page)" (SPECIFIED, pointer to page 42198a9c-4d31-8135-afe2-e9ee32e59cc2).
- Gap to 200 = **198 new items**. New ID scheme: **CBX-001..CBX-198** (no collision with WO-*/NB-*/COOMBS-* page tranche).
- Property shape: Title, ID, Project="Coombs Map", Status (SPECIFIED or QUEUED), Owner, Evidence (carries an "Acceptance:" line), Source="Expansion Wave 21".

## Found state (established BEFORE authoring, from the estate record)
Coombs Map carries two distinct-but-related records, never conflated:
1. **The client delivery for Nick** — Notion WO page "Coombs Map for Nick — GIS work order" (42198a9c-4d31-8135-afe2-e9ee32e59cc2, fetched live 2026-11-23). Formerly "Coombs Map GIS". Its own opening line: "Historical records describe 28+ reference layers; current scope and completeness are unverified." Tranche COOMBS-001..010 lives on the page as checkboxes (locate repo+bundle / confirm parcels+bounds+recipient / per-layer inventory provider-date-CRS-licence / reconcile 28-layer claim / missing-failed layers in viewer / parcel+utility CRS verification + accuracy labels / forestry legend legibility / toggles-popups-phone-blades test / offline startup test / review package export with not-a-survey note). This set DECOMPOSES that tranche; it does not duplicate it. Nick is the client: every client-facing step is a prep pack only — client contact belongs to main chat.
2. **WO-05 ODIN Coombs atlas** (full-send campaign, COMPLETE, TEST-VERIFIED) — ~/workspace/full-send/projects/odin-coombs/ (SEEK-REPORT.md signed sha 6468834e…; ORGANELLE-MAP.md; WHAT-IT-IS.md; graph.json 24 things / 30 triples; app/ std-only Rust crate `odin-coombs`, path deps on real geo_core/coombs/coombs_data — nothing copied). Coordinator re-ran proof suite: 5 passed / 0 failed. OPERATIONALLY VERIFIED: NO (local app; HTTP surface proven live then stopped).

### The layer count — counted, not claimed (SEEK-REPORT §4; app/data/layers.json, produced by code)
The audit's "28-layer data package" claim is **DISPROVEN as an on-disk fact**. Counted package = **5 layers**:
| # | Layer | Source | Features | State |
|---|---|---|---|---|
| 1 | coombs_places | gis-003 coombs::layers_geojson | 10 points | proven (curated real places, all offline_capable) |
| 2 | coombs_parcels | gis-004 parcel_fabric(10, 8) | 80 polygons | proven AS SYNTHETIC fabric (documented stand-in, ids COOMB-ix-iy; land use park 19 / forest 19 / agricultural 18 / residential 12 / commercial 12) |
| 3 | bcgn_geographical_names | gis-016 mirror, DataBC WFS WHSE_BASEMAPPING.GNS_GEOGRAPHICAL_NAMES_SP | 59 points | proven (real; OGL-BC; digest in gis/mirrors/mirror-log.json; mirror file 50,635 B) |
| 4 | coombs_region_extent | derived from gis-003 region() | 1 polygon | proven (bbox 49.22–49.38 / −124.65–−124.22) |
| 5 | imagery_tiles | gis-004 imagery_manifest | 337 tile slots z8–z14, **0 digests filled** | CLAIMED only — no Coombs imagery exists |
What "28" originally counted is UNKNOWN. Edge finding (kept honest by a test): the BCGN WFS fetch bbox overshoots the region — Bryn, Mistaken Island, Hidden Lake (3 of 59) fall just outside; in-region count = 56; the test asserts both numbers.

### gis stack facts (~/workspace/gis, HEAD 2ca2713)
- gis-003 `coombs` crate (79 LOC): region bbox; 10 curated places (Coombs Old Country Market "goats on the roof", Parksville, Errington, Rathtrevor Beach, Englishman River Falls, Little Qualicum Falls, French Creek, Coombs Fairgrounds, Butterfly World, Coombs Junction); one GeoJSON layer + offline manifest for gis-009.
- gis-004 `coombs_data` crate (145 LOC): parcel_fabric(nx, ny) deterministic grid, areas from real distances; doc states it is a synthetic stand-in until the DataBC parcel WFS mirror lands (gis-016); imagery_manifest() with all digest slots empty.
- gis-017 `gis_api` demo serves 4 named layers total (3 Saltspring + coombs_places), keyed, in-memory.
- gis-009 offline_packs: only pack on disk is saltspring-demo-z10-12.gispack — **no Coombs .gispack has been built**. Wave-19 record: offline pack manifests are UNSIGNED (whole-pack rewrite silent) — the signing design is CuteCity C2's (C2X, SPECIFIED); this board owns building the Coombs pack under it + delivery verification.
- sites/coombs.svg exists beside the saltspring site data.
- App surface: subcommands pack / query / serve; HTTP /, /v1/layers, /v1/layers/<name>, /v1/parcel/<id>, /v1/query?bbox= — proven live then stopped (SEEK-REPORT §5 quotes outputs: parcel COOMB-03-02 residential 6,928,353 m²; village bbox query → 6 parcels / 4 places / 1 BCGN name; near market 1 km → 4 places + BCGN "Coombs").

### Boundary decisions (on record, not re-decided here)
- "ODIN" names three OTHER products (ODIN C2 console / PALANTOUR tactical map / Shambhala ODIN); no source binds ODIN to Coombs — the bind is Zack's audit naming, recorded UNKNOWN in graph.json. Whether the Coombs atlas carries the ODIN brand is **Zack's decision** (SEEK-REPORT §7.4).
- CuteCity C2 (wave 19) owns the shared gis core suite verification (incl. C2X-041 coombs validate_all gate re-run, C2X-044 poi verification). This board owns: the Nick client delivery, the odin-coombs atlas app + data package, the layer-claim reconciliation, and the Coombs-specific completion chains (parcel mirror swap, imagery production, .gispack build, production serving of THIS package). Cross-referenced, not duplicated.
- ORGANELLE-MAP.md: 10 candidates — 2 new proven (layer registry, spatial query engine), 1 duplication to consolidate (two GeoJSON emitters: geo_core vs pt-bridge-odin), 6 existing organelles confirmed reused, 1 pipeline run owed (ortho imagery gis-007).

### Gaps carried as work (SEEK-REPORT §7, never smoothed over)
1. Real DataBC parcel WFS mirror (gis-016) never landed — parcel_fabric is the single swap point; today's parcel layer is synthetic and must be labelled as such in any delivery.
2. Imagery: 337 manifest slots, 0 digests — gis-007 ortho has never produced Coombs imagery.
3. No Coombs .gispack built (gis-009).
4. Production serving: pointing gis-017 (or the org-031 shell) at this package is the next step; nothing is deployed.
5. Recipient/parcels/bounds confirmation (COOMBS-002) rests on source records; Nick-facing confirmation is a prep pack for main chat.

## Plan
- [x] Read BOARD.md + EXPANSION-MS.md; baseline from extract (2 rows, above).
- [x] Grounding: SEEK-REPORT.md (full), WO page fetched live, layers.json read, gis tree + HEAD checked, ledger/memory greps.
- [x] SQL probe: allowance STILL exhausted (usage_limit_reached, ~13:26 PST) — NOT retried. Fallback verification used (batch acks + notion-fetch + notion-search). Owed rechecks now FOUR, batchable in one pass after reset: wave 18 (Salt Spring Slasher = 200, Source "Expansion Wave 18" = 199), wave 19 (CuteCity C2 = 200, Source "Expansion Wave 19" = 199), wave 20 (Fourthwheel = 200, Source "Expansion Wave 20" = 198), wave 21 (Coombs Map = 200, Source "Expansion Wave 21" = 198); board total expected 4,605.
- [x] Ledger start entry: seq 17923.
- [x] DeepSeek draft brainstorm (direct route, deepseek-flash via custom.legacy-deepseek/bin/deepseek-chat; ai-router pin avoided per brief), fed ONLY the found facts. It invented nothing — its 30-draft design converged with the chains below. Adapted as sharper framings (~7): the per-layer inventory export pack with provider/date/CRS/licence fields per row (Theme N), the BCGN digest + 59/56/3 count verification as one probe (Themes B/F), the imagery empty-digest baseline probe (CBX-089), the pack-absence probe (CBX-106), the gis_api 4-layer baseline probe (Theme L), the forestry-legend legibility check at phone width (Theme J), the not-a-survey review-package framing (Theme O). Dropped as coarse single titles (~23): "run the ortho pipeline" (Theme G splits it into census/gate/per-zoom/digest/state-flip items), "point gis_api at the package" (Theme L: baseline → load-path record → decision → staging → key probes → rollback), "consolidate the GeoJSON emitters" (that decision is CuteCity C2's; this board boards only the consumer-impact record + standing re-check), "sign the pack manifest" as a fresh design (C2X owns the design; Theme H applies it). Reasons: granularity + boundary discipline — the wave standard is per-artifact items with named acceptance, and cross-board ownership is cross-referenced, never duplicated.
- [x] Authored 198 items → extract/rows_cbx.jsonl (author_cbx.py). Deterministic gate PASS: unique CBX-001..198, zero normalized-title duplicates vs WO-05/NB-COOMBS-MAP or within the set, verb-first titles (53-verb set incl. hyphenated Cross-check/Re-run/Spot-check, the waves 9/10 fix), every Evidence carries an "Acceptance:" line with a test/count/hash/probe-class check (39 record/design items carry an appended concrete Verification clause — grep counts, field traces, byte diffs), statuses 16 SPECIFIED + 182 QUEUED — no state inflation.
- [x] Posted in 8 batches (25×7 + 23) via post_cbx.py: 198/198 created, zero errors, no 429. Progress: cbx_progress.json (198 done IDs, CBX-001..CBX-198).
- [x] Verification — FALLBACK (SQL allowance exhausted, see above): all 8 create batches ok:true matching cbx_progress.json's 198 done IDs; notion-fetch of CBX-001 (page 42198a9c-4d31-811c-ac9c-e93471806a3a) returned the exact property set (Project "Coombs Map", Source "Expansion Wave 21", Status SPECIFIED, Owner "main chat", Evidence intact); notion-search indexes CBX-001/009/043/050 under the Factory Board. Project total 200 = 2 (extract-verified baseline) + 198 created. SQL recheck OWED (expectations above).
- [x] Ledger completion entry written (see below). Nothing signed, per brief.

## Theme map (198 items, CBX-001..198)
A record & referent integrity (12) · B layer-claim reconciliation, COOMBS-004 decomposed (16) ·
C coombs_places verification — 10 places individually + schema/flags/containment/name checks (14) ·
D synthetic parcel fabric truth (18) · E real parcel mirror (gis-016) completion chain (16) ·
F BCGN mirror verification (12) · G imagery production chain, gis-007 (18) ·
H .gispack build chain, gis-009 (14) · I atlas app verification & hardening (16) ·
J viewer & phone testing, COOMBS-005/007/008 decomposed (13) ·
K offline behaviour, COOMBS-009 decomposed (6) · L production serving via gis-017/org-031 (12) ·
M COOMBS tranche cross-reference & recipient confirmation (8) ·
N per-layer inventory, COOMBS-003 decomposed (8) · O review package & delivery, COOMBS-010 decomposed (8) ·
P manual, organelles & close-out (7) = 198

## Posting log
- 2026-11-23 ~13:33 PST: batches @0/25/50/75/100/125/150 (25 each) + @175 (23) — all ok:true. Cumulative 198/198.
- Verification: fallback (above). Board URL: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38
