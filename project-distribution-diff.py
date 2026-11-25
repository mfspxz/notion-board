#!/usr/bin/env python3
"""NOX-170: whole-board snapshot restore — Project distribution check.

Compares the per-Project row counts of a scratch restore (built from the
whole-board snapshot) against the live board's per-Project distribution
fetched via notion-cli QDS. Prints how many projects are equal
(x / total) and names every unequal project with both counts (restore
count and live count), including projects present on only one side.

Usage:
  project-distribution-diff.py <scratch.sqlite> [table]

The scratch database is expected to hold one TEXT column per property
with canonical-JSON values, as written by restore-rehearsal.py over the
board mirror union (column "Project").

CODE-ALL note: written under the CODE-ALL directive (2026-11-25); running
it is deferred to the compile/test phase (it needs a live QDS fetch,
which is allowance-gated).
"""
import collections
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


def main():
    if len(sys.argv) < 2:
        raise SystemExit(__doc__)
    scratch_path = sys.argv[1]
    table = sys.argv[2] if len(sys.argv) > 2 else "board"

    db = sqlite3.connect(f"file:{scratch_path}?mode=ro", uri=True)
    restore = collections.Counter()
    for (raw,) in db.execute(f'SELECT "Project" FROM "{table}"'):
        restore[json.loads(raw) if raw is not None else None] += 1
    db.close()

    live = {r["k"]: r["n"] for r in q(
        f'SELECT "Project" AS k, COUNT(*) AS n FROM "{DS}" '
        f'GROUP BY "Project"')}

    projects = sorted(set(restore) | set(live), key=lambda p: str(p))
    unequal = []
    for p in projects:
        if restore.get(p, 0) != live.get(p, 0):
            unequal.append(p)
            print(f"UNEQUAL {p}: restore {restore.get(p, 0)}, "
                  f"live {live.get(p, 0)}")
    print(f"projects equal: {len(projects) - len(unequal)}/{len(projects)}")
    print(f"restore total: {sum(restore.values())}")
    print(f"live total: {sum(live.values())}")


if __name__ == "__main__":
    main()
