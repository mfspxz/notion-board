#!/usr/bin/env python3
"""NOX-144: board-count snapshot — totals by Project, Status, Source via live QDS.
Glue only: shells to notion-cli (the estate's Notion MCP CLI), parses its JSON.
Sums of the 3 groupings must agree with each other and with COUNT(*)."""
import json, subprocess, sys

DS = "collection://42198a9c-4d31-816f-8497-000bb2be97b9"

def q(sql):
    args = json.dumps({"data": {"data_source_urls": [DS], "query": sql}})
    out = subprocess.run(["notion-cli", "call-tool", "--name", "notion-query-data-sources",
                          "--arguments-json", args], capture_output=True, text=True, timeout=120)
    if out.returncode != 0:
        raise SystemExit(f"QDS failed: {out.stderr[:500]}")
    return json.loads(out.stdout)["structured_content"]["results"]

def grouped(col):
    rows = q(f'SELECT "{col}" AS k, COUNT(*) AS n FROM "{DS}" GROUP BY "{col}" ORDER BY n DESC')
    return [(r["k"], r["n"]) for r in rows]

if "--mirror" in sys.argv:  # fallback when QDS allowance is exhausted: local mirror union
    import collections, glob
    rows = []
    for f in sorted(glob.glob("/home/hatch/workspace/notion-board/extract/rows_*.jsonl")):
        rows += [json.loads(l) for l in open(f) if l.strip()]
    total = len(rows)
    print(f"BOARD TOTAL (LOCAL MIRROR union of rows_*.jsonl): {total}")
    sums = {}
    for col in ("Project", "Status", "Source"):
        c = collections.Counter(r.get(col) for r in rows)
        sums[col] = sum(c.values())
        print(f"\n== BY {col.upper()} ({len(c)} groups, sum={sums[col]}) ==")
        for k, n in c.most_common():
            print(f"{n}\t{k}")
    ok = len(set(sums.values())) == 1 and sums["Project"] == total
    print(f"\nAGREEMENT: project_sum={sums['Project']} status_sum={sums['Status']} "
          f"source_sum={sums['Source']} board_total={total} -> {'AGREE' if ok else 'DISAGREE'}")
    sys.exit(0 if ok else 1)

total = q(f'SELECT COUNT(*) AS total FROM "{DS}"')[0]["total"]
print(f"BOARD TOTAL (live QDS): {total}")
sums = {}
for col in ("Project", "Status", "Source"):
    g = grouped(col)
    sums[col] = sum(n for _, n in g)
    print(f"\n== BY {col.upper()} ({len(g)} groups, sum={sums[col]}) ==")
    for k, n in g:
        print(f"{n}\t{k}")
ok = len(set(sums.values())) == 1 and sums["Project"] == total
print(f"\nAGREEMENT: project_sum={sums['Project']} status_sum={sums['Status']} "
      f"source_sum={sums['Source']} board_total={total} -> {'AGREE' if ok else 'DISAGREE'}")
sys.exit(0 if ok else 1)
