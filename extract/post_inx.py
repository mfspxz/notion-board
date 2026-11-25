#!/usr/bin/env python3
"""Post INX expansion rows to the Factory Board. Resumable via inx_progress.json.
Stops on 429 or repeated errors. Batches of 25, same shape as bulk_create.py."""
import json, subprocess, sys, os, time

BASE = "/home/hatch/workspace/notion-board/extract"
DS = "42198a9c-4d31-816f-8497-000bb2be97b9"
PROG = os.path.join(BASE, "inx_progress.json")

rows = [json.loads(l) for l in open(os.path.join(BASE, "rows_inx.jsonl"))]
done = set()
if os.path.exists(PROG):
    done = set(json.load(open(PROG))["done_ids"])
todo = [r for r in rows if r["ID"] not in done]
print(f"total {len(rows)} already {len(done)} todo {len(todo)}", flush=True)

B = 25
for i in range(0, len(todo), B):
    batch = todo[i:i+B]
    pages = [{"properties": {"Title": r["Title"], "ID": r["ID"], "Project": r["Project"],
                              "Status": r["Status"], "Owner": r["Owner"],
                              "Evidence": r["Evidence"], "Source": r["Source"]}} for r in batch]
    payload = {"parent": {"data_source_id": DS}, "pages": pages, "allow_async": False}
    p = subprocess.run(["/opt/hatch/bin/notion-cli", "call-tool", "--name", "notion-create-pages",
                        "--arguments-json", json.dumps(payload, ensure_ascii=False)],
                       capture_output=True, text=True, timeout=300)
    try:
        d = json.loads(p.stdout)
    except Exception:
        print("BATCH", i, "unparseable:", p.stdout[:300], p.stderr[:300], flush=True); sys.exit(2)
    if not d.get("ok"):
        msg = json.dumps(d)[:600]
        print("BATCH", i, "FAILED:", msg, flush=True)
        if "429" in msg or "rate" in msg.lower():
            print("RATE_LIMIT_STOP", flush=True)
        sys.exit(3)
    for r in batch:
        done.add(r["ID"])
    json.dump({"done_ids": sorted(done)}, open(PROG, "w"))
    print(f"batch @{i}: created {len(batch)} rows; cumulative done {len(done)}", flush=True)
    time.sleep(0.5)
print("ALL DONE", len(done), flush=True)
