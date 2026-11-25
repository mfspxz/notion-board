# EXPANSION WAVE 13 — Krampus / CHIMNEY 1 → 200 (resume file)

Lane: notion-expansion-krampus subagent, started 2026-11-23 ~12:22 PST. Zack's order Nov 23 ~09:52 PST.
Board DB: 42198a9c-4d31-81a9-8530-e0ab69332d38; data source: 42198a9c-4d31-816f-8497-000bb2be97b9.
Rule: this file is the state. If the lane dies, resume from here.

## Baseline
- Existing Krampus / CHIMNEY rows on board: exactly **1** — WO-20 "Krampus Express / CHIMNEY — preservation + reconstruction" (SPECIFIED, Source full-send/REGISTER.md). Verified in extract/rows_abf.jsonl.
- New ID scheme: KPX-001..KPX-199 (expansion namespace).
- Property shape: Title, ID, Project="Krampus / CHIMNEY", Status (SPECIFIED or QUEUED), Owner, Evidence=<checkable acceptance text>, Source="Expansion Wave 13".
- RAM at start: 2868 MB available (gate ≥800 OK). Disk: ~82G free.

## Grounding facts (estate record, verified this lane)
- Naming: the Lucidota system aka Krampus Express; ETL is CHIMNEY, one pipe inside it (whitepaper v1.0, 2026-03-09: TINSEL scrapers → CHIMNEY → evidence DB → LUMP_OF_COAL scoring → Lever Ledger / Pressure Model).
- krampus-express tree (~/workspace/krampus-express): krx-core/provenance/scheduler/dedup/scrapers (144 scrapers, data/sources.json, 12×12)/health/hardening/exchange/redteam/organelles + etl scaffold origin. WO-20 preserved as-found 2026-11-23 git d7d5cf2; TEST-VERIFIED claim UNPROVEN (no treatment receipt on disk; FSX-019/023/111/149 own the reconciliation probes — cross-ref, not duplicated).
- CHIMNEY tree (~/workspace/ingest-etl-chimney10x, 49G du, ONLY-HERE): 25 etl-* crates + chimney crate; pipeline walk → normalize → chunk → embed → graph → validate → load; determinism re-verified 2026-11-19 (byte-identical data files, log docs/determinism-verification-2026-11-19.log). Sibling trees: ingest-etl (806M), chimney-10x (programme docs), variant trees -e3/-e4/-e8/-e10/-ebclose.
- Hypertimeline DB (~/workspace/drive-archive-embed/work/state-2026-11-18.sqlite): sources 66,395 / chunks 1,100,276 / embeddings 474,338 (Nov 23 06:15 snapshot record); COVERAGE.md checkpoint: graph_nodes 152,519, graph_edges 210,137, archive_members 13,199, archives_processed 164, archives_pending 41, archives_with_exceptions 28, drive_markdown_discovered 6,756 / indexed 6,754, folder_listings_blocked 7, code_files_graphed 4,399, code_symbols 68,503, conversations 558, messages 16,631.
- Coverage honesty: Gmail is the only provably 100%-read source (10,670/10,670). Drive 50-Archives subtree = 59,704 items / 201.4 GB with NO ingest record (master-inventory coverage map: name-field only, contents never unpacked).
- M16 import (Memory System track): 60,000 / 1,100,276 receipted into MNEME store — cross-ref MSX items; CHIMNEY-side items here cover the corpus DB the import reads from.
- Embedding drain: owned by running lane + INX/MSX items — cross-ref only.
- 13 investigative cases: Legal Library wave 10 owns case-library items (LLX-163/180); KPX items are ENGINE side only (intake pipeline, graph feeds, temporal placement).
- Restoration goal: goal_fdcc14e28bb4 (100% Drive restoration, GOAL.md) — found/placed/restorable per class with coverage arithmetic; tools found get rebuilt as organelles (the goal's own rule).
- Worklist G5 row (Estate Infrastructure) carries the "122 ACCEPTED vs 4 VERIFIED" cluster gap — accept/verify gap is real work, cross-ref.

## Plan
- [x] Read BOARD.md, EXPANSION-MS.md, extracts, krampus/chimney trees, GOAL.md, DATA-MAP, COVERAGE.md, ledger grep.
- [x] DeepSeek draft brainstorm → curated. One direct-route pass (deepseek-chat; ai-router pin avoided) returned 25 drafts. Adapted onto real artifacts (~14): 50-Archives banding manifest + band partition (KPX-002), exception classifier (KPX-015), blocked-listing register (KPX-017), markdown 6,756/6,754 reconciliation (KPX-018), normalize idempotency (Theme C), duplicate-content audit (Theme D), orphan/dangling audits (KPX-081/082), provenance-chain sample walk (KPX-083), temporal span check (KPX-084), SIGKILL/corrupt-archive/truncated-scraper drills (Theme J), source three-bucket reconciliation (Theme B), load-stage gate recast (KPX-197 — thresholds as caller knobs per the policy directive, no 'nightly' timer framing). Dropped/recast with reasons: DeepSeek's new SQL tables (band_progress / archive_attempts / dangling_edges tables — CHIMNEY's load stage is hash-chained JSONL + sealed manifests, so items name those artifacts instead); the 'nightly reconciliation gate' (timer framing violates the event-driven doctrine — recast as a load-stage gate); per-band checkpoint table (recast as band-manifest + idempotency probe, the estate's actual machinery).
- [x] Author 199 items → extract/rows_kpx.jsonl (extract/author_kpx.py). GATE PASS: 199 rows, 9 SPECIFIED + 190 QUEUED, unique KPX-001..199, zero normalized-title dups vs WO-20 or within set, verb-first (verb set extended with genuine verbs only: Graph, Close, Document, Enumerate, Harden, Process, Refresh, Build — same fix as waves 9/10; one title reworded out of a noun-first 'Disposition' start), every Evidence carries an 'Acceptance:' line with a test/count/hash/probe.
- [x] Posted in 8 batches (25×7 + 24) via notion-create-pages (extract/post_kpx.py, progress extract/kpx_progress.json): 199/199 created, zero errors, no 429.
- [x] Fallback verification done (see caveat): batch ok counts 199/199 matching kpx_progress.json done IDs; notion-fetch of KPX-001 (page 42198a9c-4d31-813b-81c4-c5ddcda8c6bd) returned the exact property set (Project "Krampus / CHIMNEY", Source "Expansion Wave 13", Owner "recovery chat a9484 / main chat", Evidence intact); notion-search indexes KPX-001 and KPX-199 under the Factory Board.
- [ ] **SQL RECHECK OWED**: closing COUNT queries could NOT run — Query Data Source allowance exhausted again at ~12:28 PST (usage_limit_reached; resets within ~60 min). Owed: COUNT Project="Krampus / CHIMNEY" = 200, COUNT Source="Expansion Wave 13" = 199, board total = 3,015 (= 2,816 verified after wave 12 + 199). Project total 200 = 1 (extract-verified baseline WO-20) + 199 created, pending that recheck.
- [x] Ledger completion entry (seq 17883; start was seq 17881). Sign nothing — parent signs.

## Posting log
- 2026-11-23 ~12:27 PST: batches @0/25/50/75/100/125/150 (25 each) + @175 (24) — all ok:true. Cumulative 199/199.
- Board URL: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38

## Theme map (as authored)
A 50-Archives ingest (26) · B per-source-class ingest completion (21) · C CHIMNEY pipeline hardening (31) ·
D hypertimeline integrity (25) · E entity-graph construction, engine side (22) · F TINSEL fleet (21) ·
G naming/registry reconciliation (12) · H restoration verification, goal_fdcc14e28bb4 (22) ·
I CHIMNEY<->embedding/MNEME interface (9) · J ops/manuals/failure drills (10) = 199
