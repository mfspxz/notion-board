# Manual chapter: Backups, mirrors and restore drills (NOX-054)

Chapter of the Notion manual (proposed — not adopted policy), landed under
CODE-ALL from the wave 55–56 lane B draft, with the last-drill line updated
from the drill report that has since been filed in this folder.

- **Mirror location:** `~/workspace/notion-board/extract/` — one
  `rows_<project>.jsonl` per import wave (27 files, 5,200 rows at chapter
  drafting, 2026-11-25), alongside the authoring scripts (author_*.py),
  posting scripts (post_*.py) and per-wave progress files. Signed EXPANSION
  records live one level up in `~/workspace/notion-board/` and are the second
  restore source.
- **Per-project count equality test:** a restore is verified by comparing
  per-project row counts between the restored scratch database and the
  mirror set (definition: BACKUP-RESTORE-DRILL-DEFINITION.md in this folder,
  per NOX-040 / NOM-028). Pass requires diff = 0 on every project; the
  baseline counts are frozen in MIRROR-COUNTS.json in this folder
  (e.g. Notion Organization 198, Noter 199).
- **Last drill's date and verdict:** 2026-11-25 — verdict EQUAL on both
  rehearsals (Tasks database: export 88 → restored 88; Factory Board:
  mirror 5,200 → restored 5,200, mirror-internal), per
  RESTORE-DRILL-REPORT-2026-11-25.md in this folder (NOX-160). Recorded
  caveat from that report: the live board total measured 5,203 by QDS
  COUNT(*) at 2026-11-25T22:33:01Z — the mirror trails live by 3 rows
  (live-only rows, not yet mirrored); the delta is recorded, not reconciled
  away.
