# FACTORY BOARD — build progress (resume file)

Lane: notion-board subagent, started 2026-11-23 ~09:57 PST. Zack's order: main chat Nov 23 ~09:52 PST.
Rule: this file is the state. If the lane dies, resume from here.

## Database
- Status: CREATED 2026-11-23 (this lane)
- Database id: 42198a9c-4d31-81a9-8530-e0ab69332d38
- Data source id: 42198a9c-4d31-816f-8497-000bb2be97b9
- URL: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38
- Parent: Exocortex — Command Centre (3f598a9c-4d31-81ae-815b-db2f1359e4dc)
- Properties: Title (title), ID (text), Project (select, 19 options), Status (select, 13 options: 10-state ladder + QUEUED/IN-FLIGHT/BLOCKED), Owner (text), Evidence (text), Source (text)

## Existing Notion pages inventoried (do NOT duplicate/overwrite)
Root "Exocortex — Command Centre" (3f598a9c-4d31-81ae-815b-db2f1359e4dc) children include older DBs: Projects (021bbf00…, 65 rows per Oct 26 timeline page), Tasks (9dae13ad…, 42 rows), Decisions (68c23367…), Daily Notes (2a84800a…), Dogfood Loop — Live Task Board (3f598a9c-4d31-8123-8ad5-deb08ce29c65).
"Website Dev & GIS — Project Factory" (42198a9c-4d31-8175-84fa-fd2f949d9303), children:
- Website Dev (42198a9c-4d31-8168-9d2c-fd8f67d6a7d8):
  - Cute City Website — 200-point work order (42198a9c-4d31-817b-8d54-f68a753d8108) — 200 items in 20 sections
  - Kickin The Can Pants — website work order (42198a9c-4d31-8160-9dd3-fda0e2aaa763) — initial tranche
  - Salt Spring Slasher — website work order (42198a9c-4d31-81ed-a5bf-d5428487e39f) — initial tranche
  - Soleita Festival — website work order (42198a9c-4d31-8113-b0db-d1eb25f49f84) — initial tranche
  - Cleo Iris Art — website work order (42198a9c-4d31-81e8-95e3-c67ab549b921) — initial tranche
- GIS Projects (42198a9c-4d31-816f-b116-f9f334acb21a):
  - Coombs Map for Nick — GIS work order (42198a9c-4d31-8135-afe2-e9ee32e59cc2)
  - Salt Spring Slasher — GIS map applet work order (42198a9c-4d31-81e8-b353-d1fa4c4fd7c9)
  - Soleita Festival — GIS map applet work order (42198a9c-4d31-81e8-b353-d1fa4c4fd7c9) [id as returned: 42198a9c4d3181e8b353d1fa4c4fd7c9]
  - Park Send Wreck — GIS and physical layout work order (42198a9c-4d31-8104-8599-d7ae3dfd8f9d)
  - CuteCity C2 — GIS software suite work order (42198a9c-4d31-8107-8158-c14a4d5bc542)
- Products & Project Index (42198a9c-4d31-81ca-a376-c6772d9e6da6)
- Notion Manual & Organization (42198a9c-4d31-81bf-b2fd-d0c9f38bb708) + child "Notion manual and organization — work order" (42198a9c-4d31-81c0-aaa9-cc1b0b206f4e)
"Work Order Log" page (3f698a9c-4d31-8154-a3ec-fddbe0d84c84) under Dogfood Loop — 14 dated entries, Oct 10–26. Historical log, not boarded as rows.
Already-boarded projects (summary rows only in Factory Board, pointing at these pages): Cute City Website, Notion Organization, Soleita Festival, KTCP, Cleo Iris Art, Salt Spring Slasher, Coombs Map, Park Send Wreck, CuteCity C2.

## Per-source import counts (all SQL-verified against the live board 2026-11-23)
- (a) full-send REGISTER.md: 24 rows (WO-01..WO-23 + WO-WSHOP) + 1 REGISTER-sourced row in (g) (BACKUP-MONOREPO) = 25
- (b) WO-200 bundle: 200 rows (WO-001..WO-200; dispositions parsed 200/200 from DISPOSITIONS.md)
- (c) MASTER-WORKLIST-2026-11-22.md: 92 rows imported (A17+B12+C11+D16+E11+F13+G12) + A15 deduped (see below) = 93 accounted
- (d) memory-system BUILD-STATE.md: 44 rows (36 unit rows incl. FIX-1/2/4/5, M04C, M06B, OBSERVER, RETICULUM, census/demo/deliverables + 8 open-decision rows DEC-*)
- (e) SkidZ: 187 rows (150 production-package units SKZ-U-* + 35 FACTORY-QUEUE units SKZQ-U-* + SKZ-RAG-INGAME + SKZ-ITCH-REPACK)
- (f) spec-reconciliation: 105 rows (78 requirement-matrix REQ-* + 27 UF-*)
- (g) main-chat todos: 17 rows (M09B, M04B, WIZARD-LAYER, XAI-×3, EMB-DRAIN, BACKUP-×3, AIROUTER-FLIP, KAI-PKG, GPS-PRODUCER, MEM0-CLAIM, ROSTER-EMAIL, NOTION-BOARD, MICROGRANT)
- NB-* pointer rows for already-boarded Notion pages: 9
- **TOTAL ROWS ON BOARD: 678** (SQL COUNT(*) verified; status distribution at close, after the two close-out updates below: SPECIFIED 171, BLOCKED 128, IN-FLIGHT 125, TEST-VERIFIED 87, QUEUED 63, IMPLEMENTED 61, DISCOVERED 36, COMPLETE 4, SECURITY-VERIFIED 1, OPERATIONALLY-VERIFIED 2 — sums to 678. Close-out updates: NOTION-BOARD row IN-FLIGHT → TEST-VERIFIED; worklist D1 row QUEUED → OPERATIONALLY-VERIFIED with evidence superseded by WO-19.)
- Verification method: create echoes carried full properties; rows WO-01/02/03 + WO-200 fetched individually and checked; aggregate SQL counts per Project/Status/Source reconcile exactly with extraction counts. NOTION-BOARD row updated to TEST-VERIFIED at close.

## Dedup decisions
- MASTER-WORKLIST A15 (embedding-queue unblock) == main-chat embedding drain → boarded ONCE as EMB-DRAIN (source g). A15 not separately rowed.
- WO-200 queue ids WO-001..WO-200 vs campaign register WO-01..WO-23 are DIFFERENT items (register's own collision warning) → both boarded; register rows keep WO-0x ids, bundle rows keep WO-0xx ids, projects differ (bundle = "WO-200 Bundle").
- Workflow Wizard: the REGISTER's spec-ghost finding rides on WO-21's evidence; the never-built conversational layer is its own row (WIZARD-LAYER, source g). Workflow Workshop is a separate real tool (WO-WSHOP, source a).
- SkidZ production-package units (SKZ-U-*) vs FACTORY-QUEUE units (SKZQ-U-*) are two different unit sets sharing U-numbers → separate ID namespaces, both boarded.
- VanCan: campaign WO-13 + worklist B7 are the same programme from two registers → both boarded (different scopes: read-only verification vs redeploy-blocked); cross-referenced in evidence text.
- Exchange: WO-19 (flip, OPERATIONALLY-VERIFIED) vs worklist D1 (same flip, snapshot said "open") → D1 boarded as written from the worklist with the WO-19 evidence taking precedence in its row state (TEST-VERIFIED was NOT applied to D1; it carries worklist state mapped QUEUED→ see row; WO-19 is the canonical flip row). NOTE: D1 row state = QUEUED per raw worklist mapping; the flip's verified state lives on WO-19.
- Already-boarded website/GIS projects: NOT re-imported item-by-item; one NB-* pointer row each (9 rows).

## Rate limits
- None hit. 27 bulk batches of 25 + ~15 single calls, zero errors after the initial select-option validation fix (added 7 Project options via update-data-source: Diogenes, Noter, Legal Library, SupDox, Fourthwheel, Indy_Reads, Krampus / CHIMNEY → 26 Project options total).

## Canonical project list (derived, with board counts) — gap to 200 items each
| Project | Rows now | Gap to 200 |
|---|---|---|
| WO-200 Bundle | 200 | 0 (at target) |
| SkidZ | 199 | 1 |
| Spec Reconciliation | 105 | 95 |
| Estate Infrastructure | 85 | 115 |
| Memory System | 48 | 152 |
| Full-Send Campaign | 12 | 188 |
| Cross-AI Excavation | 3 | 197 |
| Backup and Data | 3 | 194 |
| Workflow Wizard | 2 | 198 |
| Park Send Wreck | 2 | 198 |
| Notion Organization | 2 | 198 |
| Fourthwheel | 2 | 198 |
| Coombs Map | 2 | 198 |
| Diogenes | 1 | 199 |
| Noter | 1 | 199 |
| Legal Library | 1 | 199 |
| SupDox | 1 | 199 |
| Indy_Reads | 1 | 199 |
| Krampus / CHIMNEY | 1 | 199 |
| Exchange | 1 | 199 |
| Cute City Website | 1 (+200 items on its own existing page) | 199 on this board |
| Soleita Festival | 1 | 199 |
| KTCP | 1 | 199 |
| Cleo Iris Art | 1 | 199 |
| Salt Spring Slasher | 1 | 199 |
| CuteCity C2 | 1 | 199 |
| **TOTAL** | **678** | — |

## Remaining
- The 200-per-project expansion is the NEXT lane (parent's): this board + the project list above is its input.
- Board states are a 2026-11-23 snapshot of fast-moving registers (REGISTER.md, DISPOSITIONS.md, BUILD-STATE addendums, FACTORY-QUEUE.md all update daily) — a refresh pass should re-run the extractors in ~/workspace/notion-board/extract/ and reconcile by (ID, Source).
- UF-010/012/013/017/024 titles are register-generic ("Unresolved fact UF-0xx") — the UF register's own short titles were not in the files grepped; patch from the 13-unresolved-facts register when located.
- Extraction scripts + row files kept in ~/workspace/notion-board/extract/ (rows_abf.jsonl, rows_cdeg.jsonl, create_progress.json).
