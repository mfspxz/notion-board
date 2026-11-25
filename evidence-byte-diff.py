#!/usr/bin/env python3
"""NOX-167: scratch-restore fidelity check on Evidence text.

Draws a deterministic sample of N rows (default 20, evenly spaced over
the restored board sorted by ID) from a scratch restore database built
from the board mirror, fetches the same rows' Evidence from the live
board via notion-cli QDS, and byte-diffs the two Evidence strings
(UTF-8 encoding, exact bytes). Prints the mismatch count and names any
mismatching row ID with both byte lengths.

Usage:
  evidence-byte-diff.py <scratch.sqlite> [table] [sample-size]

The scratch database is expected to hold one TEXT column per property
with canonical-JSON values, as written by restore-rehearsal.py over the
board mirror union (columns include "ID" and "Evidence").

CODE-ALL note: written under the CODE-ALL directive (2026-11-25); running
it is deferred to the compile/test phase (it needs a live QDS fetch,
which is allowance-gated).
"""
import json
import sqlite3
import subprocess
import sys

DS = "collection://42198a9c-4d31-816f-8497-000bb2be97b9"


def q(sql):
    args = json.dumps({"data": {"data_source_urls": [DS], "query": sql}})
    out = subprocess.run(
        ["notion-cli", "call-tool", "--name", "notion-query-data-sources",
         "--arguments-json", args],
        capture_output=True, text=True, timeout=120,
    )
    if out.returncode != 0:
        raise SystemExit(f"QDS failed: {out.stderr[:500]}")
    return json.loads(out.stdout)["structured_content"]["results"]


def uncanon(text):
    return json.loads(text) if text is not None else None


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    scratch_path = sys.argv[1]
    table = sys.argv[2] if len(sys.argv) > 2 else "board"
    sample_size = int(sys.argv[3]) if len(sys.argv) > 3 else 20

    db = sqlite3.connect(f"file:{scratch_path}?mode=ro", uri=True)
    ids = [r[0] for r in db.execute(
        f'SELECT "ID" FROM "{table}" ORDER BY "ID"')]
    if not ids:
        raise SystemExit("restore is empty")
    step = max(1, len(ids) // sample_size)
    sample_ids = [uncanon(i) for i in ids[::step][:sample_size]]

    restored = {}
    for rid in sample_ids:
        row = db.execute(
            f'SELECT "Evidence" FROM "{table}" WHERE "ID" = ?',
            (json.dumps(rid),),
        ).fetchone()
        restored[rid] = uncanon(row[0]) if row else None
    db.close()

    id_list = ", ".join("'" + i.replace("'", "''") + "'" for i in sample_ids)
    live = {r["ID"]: r["Evidence"] for r in q(
        f'SELECT "ID", "Evidence" FROM "{DS}" WHERE "ID" IN ({id_list})')}

    mismatches = 0
    for rid in sample_ids:
        live_bytes = (live.get(rid) or "").encode("utf-8")
        rest_bytes = (restored.get(rid) or "").encode("utf-8")
        if live_bytes != rest_bytes:
            mismatches += 1
            print(f"MISMATCH {rid}: live {len(live_bytes)} bytes, "
                  f"restored {len(rest_bytes)} bytes")
    print(f"sampled: {len(sample_ids)}")
    print(f"mismatches: {mismatches}")


if __name__ == "__main__":
    main()
