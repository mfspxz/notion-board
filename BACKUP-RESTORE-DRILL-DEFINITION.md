# NOX-040 — Backup and restore drill definition for the manual and project index (per NOM-028)

NOM-028's own text was recovered from the authoring source
(~/workspace/notion-board/extract/author_nox.py, Theme B NOM-028 entry); the IR's
board-store lookup for "NOM-028" returned absent because NOM tickets live on the
WO page, not as board rows — reported, not worked around silently.

## The definition (all 3 required elements, stated BEFORE any drill runs)

1. **Restore source:** the JSONL mirror files `~/workspace/notion-board/extract/rows_*.jsonl`
   (27 files, 5,200 rows total at definition time — per-file counts in
   evidence/mirror-counts.json) PLUS the signed EXPANSION records
   (~/workspace/notion-board/EXPANSION-*.md with .sig sidecars, signatures chained
   in ~/workspace/proof-ledger/signatures/manifest.jsonl).
2. **Equality test:** per-project counts — the restored scratch database's
   per-project row counts must equal the mirror's per-project counts, computed
   from the same rows_*.jsonl set (baseline: rows_nox.jsonl = 198 Notion
   Organization rows; rows_ntx.jsonl = 199 Noter rows; full table in
   evidence/mirror-counts.json).
3. **Pass bar:** per-project count diff = 0 for every project AND 0 mirror-only
   IDs in the restored set AND the EXPANSION signature pass reports 0 failures.
   Any single miss = drill FAIL, reported with the unequal project/file named.

**No drill was run under this order** — the acceptance demands the definition be
stated before any drill runs; drill execution belongs to the Theme H items
(NOM-079..081 as filed under NOX-046).
