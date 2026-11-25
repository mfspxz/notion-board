#!/usr/bin/env python3
"""Extract rows from (c) MASTER-WORKLIST, (d) BUILD-STATE, (e) SkidZ, (g) main-chat todos,
plus NB-* summary rows for already-boarded Notion project pages.
Output: rows_cdeg.jsonl. Uses latest verified states where later evidence supersedes the
Nov 22 worklist snapshot (overrides table, each cited)."""
import json, re

rows = []
def add(id_, title, project, status, owner, evidence, source):
    rows.append({"ID": id_, "Title": title.strip()[:240], "Project": project,
                 "Status": status, "Owner": owner, "Evidence": evidence.strip()[:900],
                 "Source": source})

# ---------- (c) MASTER-WORKLIST-2026-11-22 ----------
txt = open("/home/hatch/workspace/MASTER-WORKLIST-2026-11-22.md").read()
SEC_PROJ = {"A": "Estate Infrastructure", "B": "Estate Infrastructure", "C": "SkidZ",
            "D": "Estate Infrastructure", "E": "Estate Infrastructure",
            "F": "Estate Infrastructure", "G": "Estate Infrastructure"}
OVERRIDE = {  # id -> (status, note) where post-Nov-22 verified evidence supersedes
 "A2": ("TEST-VERIFIED", "DONE Nov 22: append-only logging added to all 8 estate provider files (provider-logging.md, ledger 17434). Gemini credential dead since Nov 20 (401) — separate Zack-side unblock."),
 "A3": ("TEST-VERIFIED", "DONE: D1 read-burn fix landed (schema-epoch gate + index); cold-isolate cost ~3,157 rows -> 2 (ledger 17461)."),
 "A4": ("IMPLEMENTED", "org-035 ref-model-call-live built + live-proven; ai-router Rust port built + staging-proven + streaming 50/50; production flip BLOCKED on Zack decisions D2-D13 (see AIROUTER-FLIP)."),
 "A5": ("TEST-VERIFIED", "DONE as org-026 ref-https-transport (ledger 17470): ureq 3 + PlatformVerifier; streaming extension 16/16."),
 "A6": ("TEST-VERIFIED", "DONE as org-027 ref-cf-storage (ledger 17471): 16/16 tests; live read-only SELECT 1 against production Exchange D1 correct."),
 "A7": ("TEST-VERIFIED", "DONE as org-038 ref-code-graph-parse (built by WO-09 lane): 8/8 tests; wreck-graph delegates; tree-sitter removed from working tree (uncommitted)."),
 "A8": ("TEST-VERIFIED", "DONE as org-025 ref-entropy-source (ledger 17465): getrandom wasm FAIL class cleared 11/11 graphs."),
 "A9": ("TEST-VERIFIED", "Ledger Rust port COMPLETE (~/workspace/ledger-rs/, verification 7/7 on copies); cutover NOT executed — ledger.py remains authoritative; call-site migration owed."),
 "A11": ("TEST-VERIFIED", "DONE as org-028 ref-credential-broker (ledger 17472): 12/12 tests; secret values never cross the API boundary."),
 "A12": ("TEST-VERIFIED", "DONE as org-030 ref-lease-queue (ledger 17474): exactly-one-winner proven at 16 threads/1 item, 32/8, two instances one SQLite file."),
 "A13": ("TEST-VERIFIED", "DONE as org-029 ref-policy-gate (ledger 17473): 10/10 tests; underspecified policy fails to deserialize."),
 "A14": ("TEST-VERIFIED", "DONE as org-032 ref-breaker-quota (ledger 17476): 3,200 racing consumes vs limit 1,000 grant exactly 1,000."),
 "A16": ("IMPLEMENTED", "Eventd patches applied Nov 23 (loud armor failure, durable bin updated, tests 17/17); eventd still dies silently under peak load (6 deaths by Nov 23 09:45 PST, cause unknown) — reliability NOT closed."),
 "B1": ("IMPLEMENTED", "Matrix stack UP local-only Nov 22 (Tuwunel 2.0.0, 127.0.0.1:8008, federation + registration disabled, server name matrix.local); any reachability beyond this VM is Zack-gated."),
}
n_c = 0
for m in re.finditer(r"\| ([A-G]\d+) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \| (.+?) \|", txt):
    wid, item, src, state, missing, mult = m.groups()
    if wid == "A15":
        continue  # deduped: boarded once as EMB-DRAIN under (g)
    st = state.strip().lower()
    if wid in OVERRIDE:
        status, note = OVERRIDE[wid]
        ev = f"Worklist state '{state.strip()}' SUPERSEDED by later verified evidence: {note} Missing input (worklist): {missing.strip()}"
    elif st.startswith("blocked"):
        status = "BLOCKED"; ev = f"Worklist state: {state.strip()}. Missing input: {missing.strip()}"
    elif st.startswith("done"):
        status = "IMPLEMENTED"; ev = f"Worklist state: {state.strip()} (unverified per worklist itself). Missing input: {missing.strip()}"
    elif st.startswith("open"):
        status = "QUEUED"; ev = f"Worklist state (2026-11-22 snapshot): open. Missing input: {missing.strip()}"
    else:
        status = "QUEUED"; ev = f"Worklist state (2026-11-22 snapshot): {state.strip()}. Missing input: {missing.strip()}"
    add(wid, item, SEC_PROJ[wid[0]], status, "main chat / estate lanes (see worklist source)",
        ev, f"MASTER-WORKLIST-2026-11-22.md §{wid[0]} (source: {src.strip()})")
    n_c += 1
print("worklist rows:", n_c)

# ---------- (d) memory-system BUILD-STATE (latest states incl. addendums + post-census receipts) ----------
SRC_D = "memory-system/BUILD-STATE.md (+ addendums 1-4 and signed unit receipts)"
OWN_D = "memory-system track (main chat)"
D = [
 ("WO-M01","Benchmark harness + frozen Blind-Estate v1","TEST-VERIFIED","343 statements / 154 pairs / 192 questions frozen 2026-11-23T10:32:04Z, test.json sha256 d84c6314…; floors sim top-1 35.3%, bm25 37.7%; receipt sha 9bf181f1…, ledger 17511. Operationally closed No."),
 ("WO-M02","Raw store + assertion spine (incl. WO-M02-FIX no-delete)","TEST-VERIFIED","mneme-raw + mneme-spine over org-033; erase() -> typed ErasureRefused; workspace guard proven by 2 live plants; receipts sha c0d4047d…/7823902b…, ledger 17509/17514."),
 ("WO-M03","Write filter (mneme-filter)","TEST-VERIFIED","12/12 tests; Blind-Estate v1 false-refusal 0.0000 (343/343); receipt sha 4b745beb…, ledger 17515. Known limit: topic None on 40.8%."),
 ("WO-M04","Hybrid retrieval v1 (mneme-index)","IMPLEMENTED","Headline verified: top-1 61.1 / top-3 78.4 / R@10 78.9 (BELOW both floors) / stale-first 6.0; wrong retirements 54. Scope partial per census D3: no enumerate-assertions API, session-only index, no prompt-block assembly — follow-up is WO-M04B. Receipt sha 4383c26f…, ledger 17526."),
 ("WO-M04C","NIM dense encoder run (nemotron-3.5-embed-1b)","TEST-VERIFIED","NIM top-1 63.5 / top-3 81.4 / R@10 82.8 / stale-first 6.0 vs hashed 61.1/78.4/78.9/6.0; McNemar p=0.3437 (no significance claimed); cache-only rerun byte-identical; receipt sha 1a5b3a4f…, ledger 17532."),
 ("WO-M05","Conflict engine (mneme-conflict)","IMPLEMENTED","23/23 tests; rules-only v1 recall 27/154 = 17.5% vs SPEC donor class ~55% — acceptance NOT met (census D13, stays open; attacked by WO-M09B). Wrong retirements 15 (beats bar 19). Receipt sha f12a3f18…, ledger 17527."),
 ("WO-M06","Extraction lanes + validation gate (mneme-write)","TEST-VERIFIED","21/21 tests; fabricated spans rejected 3/3; LME extraction-F1 gap closed by WO-M06B. Receipt sha 2056fef9…, ledger 17523."),
 ("WO-M06B","LongMemEval extraction-F1 measurement (closes WO-M06 gap)","TEST-VERIFIED","On donor derivative ONLY (136 scenarios / 2,147 statements / 1,219 turns): splitter F1 0.9972 (circular gold — named), model lane (deepseek-flash) F1 0.5074, 1,219/1,219 turns 0 errors. Full LME set ABSENT; missing input longmemeval_oracle.json. Receipt sha fb867415…, ledger 17746."),
 ("WO-M07","Reranker stage (proxy scorer behind seam)","IMPLEMENTED","Gate FAILED honestly: top-3 74.9 vs 78.4 and stale-first 14.3 vs 6.0 regress (p=0.0156). Ships opt-in, default OFF. Real cross-encoder behind the seam still owed. Receipt sha 9a9243a2…, ledger 17531."),
 ("WO-M08","Folders filing layer (mneme-folders)","TEST-VERIFIED","11/11 tests; Blind-Estate v1 343/343 filed; defs are data, membership derived. Limit: 140/343 catch-all-only. Receipt sha 5f19a538…, ledger 17530."),
 ("WO-M09","Change head (mneme-head) + Blind-Estate v2 freeze","TEST-VERIFIED","Gate passed on its letter (3/143 wrong-ish vs bound 4); absolute recall 2.1% v2 / 21.4% v1 — D13 STAYS OPEN. v2 spent for tuning. Receipt sha cb9172d2…, ledger 17537."),
 ("WO-M10","Verifier service (mneme-verify)","TEST-VERIFIED","Planted cases 7/7; zero faithful assertions flagged. Receipt sha 94484b6b…, ledger 17536."),
 ("WO-M11","Core blocks (mneme-blocks + boot-blocks)","TEST-VERIFIED","6/6 + 3/3 tests; rollback appends a new version; erase_block = typed refusal. Receipt sha 739d73eb…, ledger 17522."),
 ("WO-M12","Lessons & skills layer (mneme-lessons)","TEST-VERIFIED","Acceptance 5/5; lessons as spine assertions, no parallel store. Receipt sha 1d0fbc9f…, ledger 17538."),
 ("WO-M13","MCP surface (mneme-mcp, stdio JSON-RPC)","TEST-VERIFIED","Six tools behind mneme-gate presentations; Partition-S leakage exactly 0; no delete-class tool exists (tested absence). Receipt sha 9b83f004…, ledger 17535."),
 ("WO-M14","Consolidation pass (mneme-consolidate)","TEST-VERIFIED","6/6 tests; event-driven only; poisoning acceptance M17 #18 TESTED + HELD. Receipt sha 9621529f…, ledger 17543."),
 ("WO-M15","Mem0 comparator + mirror","TEST-VERIFIED","Blind-Estate v1: Mem0 top-1 44.9 / top-3 82.6 / R@10 91.8 / stale-first 46.4 vs MNEME hybrid 61.1/78.4/78.9/6.0. Verdict: Mem0 best recall depth, floor-class staleness. Report sha dd3a64d4…, ledger 17569. Mem0 claim REFUSED (existing account) — see MEM0-CLAIM."),
 ("WO-M16","Backfill: Ouroboros corpus import + hypertimeline promotion","IN-FLIGHT","Slices 1-4 done: 40,000 / 1,100,276 chunks, exact reconciliation each slice (slice 4 ledger 17740). Remaining: ~1.06M rows, hypertimeline promotion, >=200-assertion span audit, unpromotable listing. Anomaly: one unreported partial run found + absorbed (slice-4 addendum)."),
 ("WO-M17","Poisoning red-team + scope hardening (mneme-redteam)","TEST-VERIFIED","34 attack tests: HELD 8 / PARTIAL 9 / BROKEN 1 / UNTESTABLE 1 leg. BROKEN #1 fixed by WO-FIX-1. Report sha d8d9e9ab…, ledger 17539."),
 ("WO-FIX-1","Fix M17 #1 — MCP recall gate checked only scopes[0]","TEST-VERIFIED","Closed; workspace 240/240 at fix time. Receipt sha 8c25e4c1…, ledger 17540."),
 ("WO-FIX-2","Fix M17 #12 — chain-head witness (tail-truncation detection)","TEST-VERIFIED","PARTIAL -> HELD. Owner re-run mneme-spine+observer+redteam green; receipt sha 3ec4eed8…, ledger 17698. Residual: coordinated truncation of both files defeats same-store commitment (named)."),
 ("WO-FIX-4","Fix M17 #17 — rail redemption persistence across restarts","SECURITY-VERIFIED","PARTIAL -> HELD, scoped to the #17 property. Owner re-run: rail 9/9 + 3/3, redteam 13/13 + 23/23; receipt sha 54d5a9c0…, ledger 17705. PERFORMANCE + OPERATIONALLY: No."),
 ("WO-FIX-5","Fix M17 #13 — unreceipted raw records reconciled at open","TEST-VERIFIED","PARTIAL -> HELD. Owner re-run 57/57 across spine+observer+redteam; receipt sha 32f67d1b…, ledger 17715. Red-team FIX queue now EMPTY."),
 ("M17-PARTIALS-379","M17 remaining PARTIAL verdicts #3 / #7 / #8 / #9 — fix WOs not yet cut","QUEUED","Verdicts without fix work orders yet (BUILD-STATE addendum 2). #18 re-run owed separately (M17-RERUN-18)."),
 ("M17-RERUN-18","WO-M17 #18 consolidation-leg re-run (WO-M14 now exists)","QUEUED","Next-task #3 in BUILD-STATE addendums 2-4; still owed."),
 ("WO-A01","Grant & gate binding (mneme-gate)","TEST-VERIFIED","13/13 tests; composes org-028 + org-029 + org-034. Receipt sha c36e871c…, ledger 17509."),
 ("WO-A02","Perspective / projection engine (mneme-perspective)","TEST-VERIFIED","Built fresh per Amendment A2 (census D4: the cm-crate adoption framing was overstated). Queen pass-through: all 192 per-question records identical to unprojected run. Receipt sha 04ffc33c…, ledger 17529."),
 ("WO-A03","Contract rail interface — local adjudication mode (mneme-rail)","TEST-VERIFIED","9/9 tests; token jti = grant handle id; single-use redemption; FHE leg returns typed Unbuilt. Live-chain leg BLOCKED BY DECISION (see DEC-RAIL-* rows). Receipt sha 59436962…, ledger 17520."),
 ("WO-BOOT","Minimal agent bootstrap (mneme-boot)","TEST-VERIFIED","4 slots only, opaque sha256 handles, zero content. Receipt sha 223f23f0…, ledger 17515."),
 ("WO-BOOT-WIRE","Production manual resolver for boot","TEST-VERIFIED","Real boot for job 'mem0' -> bundle 5,405 B; tampered catalog hash -> typed refusal. Receipt sha 08016c54…, ledger 17518."),
 ("WO-MANUAL","Universal manual layer (mneme-manual)","TEST-VERIFIED","Catalog 6 manuals / 321 sections; fetch-and-forge proven live on example.com; 5/5 tests. Receipt sha 3af6d67e…, ledger 17516."),
 ("OBSERVER","Read-only observer component (mneme-observer)","TEST-VERIFIED","8/8 tests; planted tampering detected in copied receipt chain + raw record; hypertimeline counts reconcile exactly (66,395 sources / 1,100,276 chunks / 421,397 embeddings). OWED: full integrity_check over the 10 GB DB. Receipt sha 07798cb9…, ledger 17533."),
 ("WO-RETICULUM","Reticulum-derived inter-organelle comms (5 crates)","TEST-VERIFIED","Identity/destination/X25519 reproduce Python RNS 1.6.1 vectors byte-exactly; dogfood over TCP loopback (sandbox refuses UDP — D14). NOT built: public mesh, LXMF, Rust<->Python engine interop run (needs UDP-capable host, M75q named). Receipt sha 0b37564b…, ledger 17525."),
 ("CENSUS-NEXT","Fresh full BUILD-STATE census of all units","QUEUED","Next-task #1 in BUILD-STATE addendums 2-4 (the 11:05Z census + addendums are stale: workspace now 256 tests)."),
 ("DEMO-S13","Steering S13 final demonstration (15 steps, end-to-end)","QUEUED","No S13 integrated demonstration has run; operational closure No everywhere until it does (BUILD-STATE). Runs once M04B + M16 land."),
 ("DELIV-S14","Steering S14 deliverables bundle (manual, diagrams, receipts index, acceptance report)","QUEUED","Assembled after DEMO-S13: updated BUILD-STATE re-census, Lucidota manual via manual layer, architecture diagrams, signed-receipts index, open-decisions register, red-team + retrieval-comparison + backfill reports, release acceptance report."),
]
for id_, title, status, ev in D:
    add(id_, title, "Memory System", status, OWN_D, ev, SRC_D)
DEC = [
 ("DEC-RAIL-CUSTODY","Rail custody decision","Custody for the contract rail's live leg. Blocks WO-A03 live leg. Amendment A1.3; steering S11. Census D16: records conflict (open decision vs thrice-rejected on-chain RBAC, ledger 17521) — census takes no position."),
 ("DEC-RAIL-FORK","Rail contract fork decision","Which contract fork for the live rail leg. Blocks WO-A03 live leg. See D16 conflict note on DEC-RAIL-CUSTODY."),
 ("DEC-RAIL-TOKEN","Rail token form decision","Token form for the live rail leg. Blocks WO-A03 live leg / WO-M13 cross-scope shape."),
 ("DEC-RAIL-STDIO","Rail stdio transport decision","Stdio transport for the live rail leg. Blocks WO-A03 live leg / WO-M13."),
 ("DEC-RETICULUM-LICENSE","Reticulum license clause reading (vendoring / AI clause)","Gates vendoring only; the build used dependencies only. RETICULUM-FINDINGS S3/S5.7; steering S11."),
 ("DEC-GOLDEN-CHILD","Golden-child lane definition","Only documented use: 'SOPHIA SPEC IS THE GOLDEN CHILD' (2026-04-30). No golden-child lane exists anywhere; underdetermined, NOT invented (RETICULUM-FINDINGS)."),
 ("DEC-HEAD-MODEL","Change-head base model + training compute (SPEC S7.1)","Recorded as blocking WO-M09 training in the census snapshot; the head has since been trained (WO-M09) — decision recorded as-made-by-events; confirm or supersede."),
 ("DEC-RERANKER","Reranker candidate list / hosting (SPEC S7.2)","WO-M07 shipped a deterministic proxy behind the seam (gate failed, default OFF); a real cross-encoder candidate choice is Zack's if cost appears."),
]
for id_, title, ev in DEC:
    add(id_, title, "Memory System", "BLOCKED", "Zack (decision)", ev, "memory-system/BUILD-STATE.md — Open decisions register")
print("memory rows:", len([r for r in rows if r['Source'].startswith('memory-system')]))

# ---------- (e) SkidZ ----------
pkg = open("/home/hatch/workspace/skidzontheblock/docs/production-package/PRODUCTION-PACKAGE.md").read()
n_pkg = 0
for m in re.finditer(r"^(U-\d{3}) \[([^\]]+)\] (.+?) - files:", pkg, re.M):
    uid, cat, title = m.groups()
    add("SKZ-" + uid, title, "SkidZ", "SPECIFIED", "game-dev chat 88ee923e",
        f"Production package unit ({cat}), commit 3f4c3ce canon: 150 units U-001..U-150, 5 per WO-01..WO-30. Per-unit receipt accounting: 0/150 verifiably done by in-package receipts (MASTER-WORKLIST Appendix A) — state held at SPECIFIED until a per-unit receipt lands.",
        "skidzontheblock/docs/production-package/PRODUCTION-PACKAGE.md")
    n_pkg += 1
print("skidz package rows:", n_pkg)

fq = open("/home/hatch/workspace/skidzontheblock/FACTORY-QUEUE.md").read()
seen = {}
for m in re.finditer(r"(U-\d{3}[a-z]?)\b[^\n]{0,120}?\b(DONE|QUEUED|BLOCKED|RUNNING)\b", fq):
    uid, st = m.group(1), m.group(2)
    line = m.group(0)
    if uid not in seen:
        seen[uid] = (st, line)
for uid, (st, line) in sorted(seen.items()):
    status = {"DONE": "TEST-VERIFIED", "QUEUED": "QUEUED", "BLOCKED": "BLOCKED", "RUNNING": "IN-FLIGHT"}[st]
    title = re.sub(r"\s+", " ", line).strip(" -—")
    add("SKZQ-" + uid, title, "SkidZ", status, "game-dev chat 88ee923e",
        f"FACTORY-QUEUE status {st} (first mention captured; queue file is the live record). Queue rule: a unit is DONE only when its acceptance receipt exists.",
        "skidzontheblock/FACTORY-QUEUE.md")
print("skidz queue rows:", len(seen))
add("SKZ-RAG-INGAME", "RAG in-game — client/js/rag.js renders THE CUTE CITY RAG in the client", "SkidZ", "TEST-VERIFIED",
    "game-dev chat 88ee923e", "FACTORY-QUEUE: RAG IN-GAME DONE 2026-11-23 (client/js/rag.js).", "skidzontheblock/FACTORY-QUEUE.md")
add("SKZ-ITCH-REPACK", "Repack + upload current build to itch.io (Zack order 2026-11-23 06:52 PST)", "SkidZ", "IN-FLIGHT",
    "game-dev chat 88ee923e", "31.7 MB zip packaged from current tree; upload to existing itch page running in game-dev chat; confirmation pending there.", "main-chat todo set / game-dev chat")

# ---------- (g) main-chat todos ----------
G = [
 ("M09B","WO-M09B — D13 escalation widening (rules signals as head features)","Memory System","IN-FLIGHT","main chat lane (dispatched 2026-11-23 ~09:04 PST)","Attacks census D13: combined change recall far below SPEC donor class. Follows WO-M09 (gate passed on letter, D13 open).","main-chat todo set"),
 ("M04B","WO-M04B — spine enumerate-assertions API + persistent index reopen","Memory System","IN-FLIGHT","main chat lane (dispatched 2026-11-23 ~09:04 PST)","Closes WO-M04 missing implementations (1): session-only index, no enumeration API. Unblocks WO-M16 full run + DEMO-S13.","main-chat todo set"),
 ("WIZARD-LAYER","Workflow Wizard — conversational-orchestration layer (NEVER BUILT)","Workflow Wizard","QUEUED","unassigned (queued behind fix queue, which is now empty)","Intent excavation (ledger 17708/17710): 0 verbatim pre-Nov-23 intent records; never built: conversational orchestration layer, SurrealDB job state, say-it-once capture, ingest->chain integration. Zack's purpose (2026-11-23 06:48 PST): NOT n8n, never repeat himself — conversational chaining over an ETL ingest, SurrealDB job state.","main-chat todo set + WIZARD-INTENT.md sha d6c1b139…"),
 ("XAI-CHATGPT-P3","Cross-AI excavation — ChatGPT Part 3 (remaining chats, projects, Library, settings)","Cross-AI Excavation","BLOCKED","browser task (cloud)","Parts 1-2 complete + signed (CHATGPT-EXTRACTION-PARTIAL.md sha e00f7d1e…, ledger 17718). Part 3 resume window closed: Google sign-in never landed (Zack forgot ChatGPT password; Google-continue path offered). Relaunch on Zack's word.","main-chat todo set"),
 ("XAI-GEMINI-REST","Cross-AI excavation — Gemini remainder (~120 conversations + interview + Gems/saved-info)","Cross-AI Excavation","QUEUED","browser task (fresh pass)","Introduction sent (do NOT re-send); 122 conversations enumerated, 2 read in full before the pass terminated (GEMINI-EXTRACTION-PARTIAL.md sha 48d5d2f7…, ledger 17719).","main-chat todo set"),
 ("XAI-FULL-REPORT","Cross-AI FULL REPORT — reconcile ChatGPT + Gemini records vs ledger/hypertimeline/memory","Cross-AI Excavation","QUEUED","main chat","Built only when both excavations complete. Open flags: kids conflict (Jax/Scarlet vs Rowyn/Scarlett records), B/P/A rating scale, Park Send Wreck registry candidacy, ORNAMENT/Phosphorae named-but-unverified.","main-chat todo set"),
 ("EMB-DRAIN","Embedding drain — blocked-chunk backlog (618,945 at attack close)","Estate Infrastructure","IN-FLIGHT","main chat lane e67c72f0 (running since 2026-11-23 ~02:02 PST)","Attack report EMBEDDING-BACKLOG-2026-11-22.md sha 1f0dc5ca…, ledger 17492: blocked 722,306 -> 618,945; embedded 421,397 (38.3%). Queue is born blocked (state='blocked', config='pending-model'); drain is pure throughput (~55-60 h single-worker measured). Same item as MASTER-WORKLIST A15 (deduped to this row).","main-chat todo set + ouroboros/EMBEDDING-BACKLOG-2026-11-22.md"),
 ("BACKUP-DRIVE-FULL","Full workspace data backup to Drive (census + ONLY-HERE trees)","Backup and Data","IN-FLIGHT","backup lane (dispatched 2026-11-23 ~09:12 PST)","Zack's correction: FULL backup = full workspace data (~141 GB real), not just the irreplaceable core. Census -> DATA-MAP-2026-11-23.md; every ONLY-HERE tree tarballed to Drive folder 1I8HfQhF9piDl3fS0ZRqzV-EiAMnsoG4f, split <100 MB, verified by listing. Disk guard: delete staging after verification, 20 GB floor (ledger 17794).","main-chat todo set + full-send/DATA-MAP-2026-11-23.md"),
 ("BACKUP-HT-SNAPSHOT","Post-drain hypertimeline snapshot to Drive","Backup and Data","QUEUED","backup lane (after EMB-DRAIN)","Current Drive snapshot is 2026-11-23 06:15 PST (4 parts + RESTORE.md + sha256 9144cd45…, recovery folder); live DB (10,991,980,544 B) keeps advancing while the drain writes. Fresh snapshot owed when the drain finishes.","main-chat todo set + full-send/BACKUP-INVENTORY-2026-11-23.md"),
 ("BACKUP-MONOREPO","Estate backup — R2 mirror + GitHub monorepo legs (mfspxz/lucidota-workspace-mirror)","Backup and Data","IN-FLIGHT","recovery chat a9484 backup lane","Zack's order 2026-11-23 05:13 PST (ledger 17585), corrected 05:33 (ledger in scope, split; monorepo carries THE CODE). R2 leg PROVEN 05:16 PST (r2crypt:cold/campaign-backup-2026-11-23/). GitHub leg via chunked snapshots <=2000 files / <=16 MiB.","full-send/REGISTER.md — BACKUP + MONOREPO section"),
 ("AIROUTER-FLIP","ai-router — flip production JS -> Rust port","Estate Infrastructure","BLOCKED","Zack (decisions D2-D13)","Rust port built, staging-proven, streaming 50/50. Flip blocked on Zack: accept-or-fix 12 divergences D2-D13 + flip procedure (fresh parity baseline, fresh source backup, deploy WITH LANES_KV binding 12bdef850f…). Production JS sha 771c3c21…","main-chat todo set"),
 ("KAI-PKG","Kai weekly package — send email with 51 presigned R2 links","Estate Infrastructure","BLOCKED","Zack (tap to send)","Bundle v2.1 verified 44/44 sha256; 51 presigned GET URLs lapse ~2026-11-30 04:32 UTC. Final text ~/workspace/ecosystem-package/EMAIL-FINAL-2026-11-22.md -> kitthemenace@pm.me. Send on Zack's tap only.","main-chat todo set"),
 ("GPS-PRODUCER","GPS producer — HEARTBEAT_SECRET entry (Fourthwheel uplink)","Fourthwheel","BLOCKED","Zack (secret entry)","Server path proven live (ctcc-router fail-closed 401; D1 heartbeat_log 2 rows, heartbeat_points 0 ever). Missing input is the HEARTBEAT_SECRET value (write-only in Cloudflare; not hunted/guessed). Pairs with WO-14 producer leg.","main-chat todo set"),
 ("MEM0-CLAIM","Mem0 account claim — onto Seeker mailbox once roster email is live","Memory System","BLOCKED","Zack (Purelymail signup + $10)","Claim onto maroonedpilot@gmail.com REFUSED (existing account since Jul 2026; ledger 17611). Path: claim onto the Percyphon Seeker mailbox once provisioned. Trial ends ~2026-11-25.","main-chat todo set"),
 ("ROSTER-EMAIL","Percyphon roster email — 8 agent mailboxes (Purelymail)","Full-Send Campaign","BLOCKED","Zack (Purelymail signup + $10, domain pick)","Identities minted + vaulted (ROSTER.md sha fb1700ee…, ledger 17633); closure tests per agent: credentials PASS, binding PASS, send/receive OPEN, read-back OPEN. Gate: Zack's Purelymail signup on a domain he picks. No agent is closed.","main-chat todo set"),
 ("NOTION-BOARD","Notion factory board — this board's build + import","Notion Organization","IN-FLIGHT","notion-board lane (this lane)","Zack's order 2026-11-23 ~09:52 PST (ledger 17797): one board, every known work order, kept up to date. Progress file ~/workspace/notion-board/BOARD.md; ledger start 17801.","main-chat todo set"),
 ("MICROGRANT","Innovate BC microgrant (Noter) — budget lock Nov 23 18:00Z, assembly Nov 24, submit Nov 26-27","Estate Infrastructure","IN-FLIGHT","main chat + Zack","Deadline Fri Nov 27 2026; decisions Dec 15. Hard gate: incorporation (real BC registered-office address + filing payment card). Pairs with worklist B8.","main-chat todo set"),
]
for id_, title, proj, status, owner, ev, src in G:
    add(id_, title, proj, status, owner, ev, src)

# ---------- NB-* summary rows: already-boarded Notion project pages ----------
NB = [
 ("NB-CUTE-CITY-WEB","Cute City Website — 200-point work order (EXISTING Notion page)","Cute City Website","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-817b-8d54-f68a753d8108: 200 items in 20 sections. Boarded there; this row is the pointer — do not duplicate its items here."),
 ("NB-NOTION-ORG","Notion Manual & Organization — work order (EXISTING Notion page)","Notion Organization","SPECIFIED","another Muse process (2026-11-23)","Existing pages 42198a9c-4d31-81bf-b2fd-d0c9f38bb708 + child WO page 42198a9c-4d31-81c0-aaa9-cc1b0b206f4e. Pointer row only."),
 ("NB-SOLEITA","Soleita Festival — website + GIS map applet work orders (EXISTING Notion pages)","Soleita Festival","SPECIFIED","another Muse process (2026-11-23)","Existing pages: website 42198a9c-4d31-8113-b0db-d1eb25f49f84; GIS 42198a9c4d3181e8b353d1fa4c4fd7c9 (initial tranches). Pointer row only."),
 ("NB-KTCP","Kickin The Can Pants (KTCP) — website work order (EXISTING Notion page)","KTCP","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-8160-9dd3-fda0e2aaa763 (initial tranche). Pointer row only."),
 ("NB-CLEO-IRIS","Cleo Iris Art — website work order (EXISTING Notion page)","Cleo Iris Art","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-81e8-95e3-c67ab549b921 (initial tranche). Pointer row only."),
 ("NB-SALTSRING","Salt Spring Slasher — website + GIS map applet work orders (EXISTING Notion pages)","Salt Spring Slasher","SPECIFIED","another Muse process (2026-11-23)","Existing pages: website 42198a9c-4d31-81ed-a5bf-d5428487e39f; GIS 42198a9c-4d31-81e8-b353-d1fa4c4fd7c9. Pointer rows only. NOTE: existing records titled Soleita/Saltspring contain unrelated text per the factory page — preserved, not evidence."),
 ("NB-COOMBS-MAP","Coombs Map for Nick — GIS work order (EXISTING Notion page)","Coombs Map","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-8135-afe2-e9ee32e59cc2. Distinct from WO-05 ODIN Coombs atlas (register boundary decision). Pointer row only."),
 ("NB-PARK-SEND-WRECK","Park Send Wreck — GIS and physical layout work order (EXISTING Notion page)","Park Send Wreck","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-8104-8599-d7ae3dfd8f9d. Pointer row only. (PALANTOUR family mapping is WO-10.)"),
 ("NB-CUTECITY-C2","CuteCity C2 — GIS software suite work order (EXISTING Notion page)","CuteCity C2","SPECIFIED","another Muse process (2026-11-23)","Existing page 42198a9c-4d31-8107-8158-c14a4d5bc542. Pointer row only."),
]
for id_, title, proj, status, owner, ev in NB:
    add(id_, title, proj, status, owner, ev, "Notion — Website Dev & GIS — Project Factory (existing pages, inventoried 2026-11-23)")

with open("/home/hatch/workspace/notion-board/extract/rows_cdeg.jsonl", "w") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
import collections
print("total cdeg+NB:", len(rows))
print(collections.Counter(r["Project"] for r in rows))
