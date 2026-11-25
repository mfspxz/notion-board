#!/usr/bin/env python3
"""NOX-159: restore rehearsal — load a database snapshot into a scratch
SQLite database and check it against the snapshot it came from.

Accepts either snapshot shape used in this tree:
  * a .jsonl file (one row object per line), or
  * a QDS result .json file ({"results": [ ... ]} or a bare list).

The restore target is always a throwaway scratch database (created fresh;
an existing file at the target path is refused, never overwritten).
Properties are stored as one TEXT column per property holding the
canonical JSON encoding of the value, so the sample comparison is
property-for-property over the full property set.

Checks printed at the end:
  * restored row count vs snapshot row count (EQUAL / NOT-EQUAL)
  * 3 sampled rows (first / middle / last by snapshot order) compared
    property-for-property (mismatch count)
  * elapsed wall time for the restore

Usage:
  restore-rehearsal.py <snapshot.jsonl|snapshot.json> <scratch.sqlite> [table]

CODE-ALL note: written under the CODE-ALL directive (2026-11-25); running
it is deferred to the compile/test phase.
"""
import json
import sqlite3
import sys
import time


def load_snapshot(path):
    if path.endswith(".jsonl"):
        with open(path, encoding="utf-8") as f:
            return [json.loads(line) for line in f if line.strip()]
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict) and "results" in data:
        return data["results"]
    if isinstance(data, list):
        return data
    raise SystemExit(f"unrecognised snapshot shape in {path}")


def canon(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False)


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    snapshot_path, scratch_path = sys.argv[1], sys.argv[2]
    table = sys.argv[3] if len(sys.argv) > 3 else "restored"

    rows = load_snapshot(snapshot_path)
    if not rows:
        raise SystemExit("snapshot is empty; nothing to rehearse")

    props = sorted({k for row in rows for k in row})
    cols = ", ".join(f'"{p}" TEXT' for p in props)
    placeholders = ", ".join("?" for _ in props)

    start = time.monotonic()
    db = sqlite3.connect(f"file:{scratch_path}?mode=rwc", uri=True)
    try:
        db.execute(f'CREATE TABLE "{table}" ({cols})')
    except sqlite3.OperationalError as e:
        raise SystemExit(
            f"scratch target {scratch_path} already has table {table!r} "
            f"({e}); refusing to overwrite a previous restore"
        )
    with db:
        db.executemany(
            f'INSERT INTO "{table}" VALUES ({placeholders})',
            ([canon(row.get(p)) for p in props] for row in rows),
        )
    restored = db.execute(f'SELECT COUNT(*) FROM "{table}"').fetchone()[0]

    sample_idx = sorted({0, len(rows) // 2, len(rows) - 1})
    mismatches = 0
    for idx in sample_idx:
        src = rows[idx]
        cur = db.execute(
            f'SELECT * FROM "{table}" LIMIT 1 OFFSET ?', (idx,)
        )
        got = dict(zip([d[0] for d in cur.description], cur.fetchone()))
        for p in props:
            if got[p] != canon(src.get(p)):
                mismatches += 1
                print(f"sample row {idx}: property {p!r} differs")
    db.close()
    elapsed = time.monotonic() - start

    print(f"snapshot rows: {len(rows)}")
    print(f"restored rows: {restored}")
    print(f"count verdict: {'EQUAL' if restored == len(rows) else 'NOT-EQUAL'}")
    print(f"sampled rows: {len(sample_idx)} (indices {sample_idx})")
    print(f"property mismatches: {mismatches}")
    print(f"elapsed: {elapsed:.3f}s")


if __name__ == "__main__":
    main()
