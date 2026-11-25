# Backup and Restore Drill Report — 2026-11-25 (NOX-160)

Filed beside the EXPANSION records in ~/workspace/notion-board/. Unsigned by the lane (main signs). All outcomes are proposals until a verify pass flips them.

## Rehearsal 1 — Tasks database (NOX-159, this lane)
- Source snapshot: ~/workspace/notion-board/rows-after-sync.json — the Nov 20 sync QDS result set for the Tasks DB (9dae13ad-d06e-491d-b684-22c321db1c08), 88 results (42 pre-existing + 46 created at sync, per EXPANSION-NOTIONORG.md).
- Scratch target: scratch-w55-56/lane-D-artifacts/scratch-tasks-restore.sqlite (table `tasks`, 7 properties: Name, Status, Project, Summary, url, date:Due:start, date:Due:is_datetime). Scratch only — no live surface written.
- Counts: export 88 → restored 88. **Equality verdict: EQUAL.**
- Sample check: 3 rows sampled (seeded), property-for-property match 3/3, 0 mismatches. Sampled: "N. Park.Send.Wreck / Shambhala domain validation", "Google Workspace case #76389035", "B5. Concurrency hardening".
- Elapsed: 0.299 s (single batch insert, sqlite native).

## Rehearsal 2 — Factory Board (NOX-157 sibling item; measured here from the same mirror for this report)
- Source: union of ~/workspace/notion-board/extract/rows_*.jsonl (27 files).
- Scratch target: scratch-w55-56/lane-D-artifacts/scratch-factory-restore.sqlite (table `board`, 7 properties: Title, ID, Project, Status, Owner, Evidence, Source). Scratch only.
- Counts: mirror 5,200 → restored 5,200. **Equality verdict: EQUAL (mirror-internal).**
- Sample check: 3 rows (WZX-009, NTX-109, CLX-174), property-for-property 3/3, 0 mismatches.
- Elapsed: 0.580 s.
- Caveat: live board total measured 5,203 by QDS COUNT(*) at 2026-11-25T22:33:01Z — the mirror trails live by 3 rows (live-only rows, not yet mirrored). Per-project live equality (NOX-157's full acceptance) was not re-run here: QDS allowance exhausted (`usage_limit_reached`) after the count query under multi-lane load. Mirror-vs-live delta is recorded, not reconciled away.

## Method note (Operation Boring Computer Science)
Native DB capability (sqlite3) + stdlib only; batch inserts, no per-record fsync loop, no agent-managed retries. One QDS attempt per query; on allowance refusal the lane fell back to the local mirror and labelled the source.
