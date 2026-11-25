# NOX-109 — Older-DB Freeze Procedure (record only; NO freeze executed by this item)
Freezing = archive-don't-delete: content stays fetchable, editing stops by convention.
Step 1 — Full row export to JSONL: query the database's data source via notion-query-data-sources (SELECT * FROM "collection://<data-source-id>", paginate LIMIT/OFFSET until has_more=false); write one JSON object per row to ~/workspace/notion-board/extract/snapshot-<db>-<date>.jsonl; verify line count = live COUNT(*).
Step 2 — Signed snapshot record: sha256sum the export; sign it (~/workspace/proof-ledger/pl wsign op=sign file=<export> desc=<db freeze snapshot>); record db id, data-source id, line count, sha256 and signature in the freeze record.
Step 3 — Banner line on the frozen surface: prepend to the database description / surface page exactly: "FROZEN <date> — archived, do not edit. Snapshot: extract/snapshot-<db>-<date>.jsonl (sha256 <hash>, signed)."
All 3/3 steps named. No freeze is executed by this item.
