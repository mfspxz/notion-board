# CODE-ALL lane 3 landing record — NOX second half (2026-11-25)

Per the CODE-ALL directive (2026-11-25): code/artifacts written and
committed, no compile/test/verify this phase.

Concurrency note: this tree's as-found commit 2ddd7a7 was made by this
lane; a sibling CODE-ALL lane's follow-up commit 1942062 swept this
lane's new files into its tree-wide commit before this lane's per-order
commits ran. All files below are present in the tree at 1942062 on main;
this record is the per-order attribution.

| Order | Files | Outcome |
|---|---|---|
| NOX-144 | board-count-snapshot.py (as-found, 2ddd7a7); board-count-snapshot-output-2026-11-25.txt | CODE-LANDED |
| NOX-159 | restore-rehearsal.py | CODE-LANDED (run deferred to compile/test phase) |
| NOX-160 | RESTORE-DRILL-REPORT-2026-11-25.md (as-found, 2ddd7a7) | ARTIFACT-LANDED |
| NOX-161 | board-full-export.py; snapshots/board-export-2026-11-25.jsonl (5,200 lines, sha256 888e32d73835430c473d9c64dc02b17c98c91add76dc36c3dcc2d8d41ac85bb4, mirror-sourced; live total 5,203 per waves-55-56 lane D count) | CODE-LANDED + ARTIFACT-LANDED |
| NOX-162 | WAVE24-RECORD-SUPERSEDED-SNAPSHOT.md (as-found, 2ddd7a7); BOARD.md untouched | ARTIFACT-LANDED |
| NOX-163 | ARCHIVAL-PROCEDURE-SUPERSEDED-BOARDS.md (as-found, 2ddd7a7) | ARTIFACT-LANDED |
| NOX-165 | backups/extract-backup-2026-11-25.tar.gz (sha256 7ecb55d0f56d2ccc21f2bef5f62417b5e8f3339aefdc30d461a174d027ec0286); backups/extract-backup-2026-11-25.manifest.json (118 files) | ARTIFACT-LANDED locally; upload leg BLOCKED-DRIVE-GATE |
| NOX-166 | RESTORE-PRECEDENCE-RULE.md (as-found, 2ddd7a7) | ARTIFACT-LANDED |
| NOX-167 | evidence-byte-diff.py | CODE-LANDED (run deferred to compile/test phase) |
| NOX-170 | project-distribution-diff.py | CODE-LANDED (run deferred to compile/test phase) |
| NOX-171 | BACKUP-CADENCE-RECORD.md (as-found, 2ddd7a7) | ARTIFACT-LANDED |

Push: LOCAL-ONLY — notion-board has no git remote and none belongs
(local board mirror tree).
