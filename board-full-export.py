#!/usr/bin/env python3
"""NOX-161: snapshot the board's full row set to a dated JSONL export.

Live mode pulls every row of the Factory Board data source through
notion-cli QDS in pages and writes one JSON object per line to
snapshots/board-export-<date>.jsonl, then prints the line count and the
file's sha256 (the pair the wave record carries).

--mirror mode builds the same export from the local mirror union
(extract/rows_*.jsonl) for when the QDS allowance is exhausted; the
output header line on stderr names the source so a mirror export is
never mistaken for a live pull.

Usage:
  board-full-export.py [--mirror] [--out PATH]

CODE-ALL note: written under the CODE-ALL directive (2026-11-25); running
it is deferred to the compile/test phase.
"""
import datetime
import glob
import hashlib
import json
import os
import subprocess
import sys

DS = "collection://42198a9c-4d31-816f-8497-000bb2be97b9"
PAGE = 500
HERE = os.path.dirname(os.path.abspath(__file__))


def q(sql):
    args = json.dumps({"data": {"data_source_urls": [DS], "query": sql}})
    out = subprocess.run(
        ["notion-cli", "call-tool", "--name", "notion-query-data-sources",
         "--arguments-json", args],
        capture_output=True, text=True, timeout=300,
    )
    if out.returncode != 0:
        raise SystemExit(f"QDS failed: {out.stderr[:500]}")
    return json.loads(out.stdout)["structured_content"]["results"]


def live_rows():
    total = q(f'SELECT COUNT(*) AS n FROM "{DS}"')[0]["n"]
    rows = []
    offset = 0
    while len(rows) < total:
        rows += q(f'SELECT * FROM "{DS}" LIMIT {PAGE} OFFSET {offset}')
        offset += PAGE
    return rows, "live QDS"


def mirror_rows():
    rows = []
    for f in sorted(glob.glob(os.path.join(HERE, "extract", "rows_*.jsonl"))):
        with open(f, encoding="utf-8") as fh:
            rows += [json.loads(line) for line in fh if line.strip()]
    return rows, "local mirror union of extract/rows_*.jsonl"


def main():
    mirror = "--mirror" in sys.argv
    today = datetime.date.today().isoformat()
    out_path = os.path.join(HERE, "snapshots", f"board-export-{today}.jsonl")
    if "--out" in sys.argv:
        out_path = sys.argv[sys.argv.index("--out") + 1]

    rows, source = mirror_rows() if mirror else live_rows()
    print(f"source: {source}", file=sys.stderr)

    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    digest = hashlib.sha256()
    with open(out_path, "wb") as f:
        for row in rows:
            line = (json.dumps(row, ensure_ascii=False) + "\n").encode("utf-8")
            digest.update(line)
            f.write(line)

    print(f"export: {out_path}")
    print(f"lines: {len(rows)}")
    print(f"sha256: {digest.hexdigest()}")


if __name__ == "__main__":
    main()
