#!/usr/bin/env python3
"""Extract work-order rows from sources (a) REGISTER, (b) WO-200, (f) spec-reconciliation.
Output: rows_abf.jsonl with fields ID, Title, Project, Status, Owner, Evidence, Source."""
import json, csv, re, io

rows = []
def add(id_, title, project, status, owner, evidence, source):
    rows.append({"ID": id_, "Title": title.strip()[:240], "Project": project,
                 "Status": status, "Owner": owner, "Evidence": evidence.strip()[:900],
                 "Source": source})

# ---------- (a) full-send REGISTER.md campaign WOs ----------
SRC_A = "full-send/REGISTER.md"
OWN_A = "recovery chat a9484 / main chat (see REGISTER)"
A = [
 ("WO-01","Diogenes — seek + kernel reconstruction (ckdog1)","Diogenes","TEST-VERIFIED","coordinator re-ran suite 27/27; ledger 17593; deliverables signed 6c8d7001…/2d9cd5dd…/9dda172c…; OPERATIONALLY VERIFIED unknown"),
 ("WO-02","BriteIdeas — seek (original NOT LOCATED) + labelled reconstruction","Full-Send Campaign","TEST-VERIFIED","owner re-run 1 unit + 8/8 integration; ledger 17575; OPERATIONALLY VERIFIED no; archive remainder UNKNOWN"),
 ("WO-03","Shift Scheduler / GEE OKAY — canonical Rust app from surviving implementations","Full-Send Campaign","TEST-VERIFIED","coordinator re-ran 15/15; ledger 17551/17556; signed sha ed497780…; covers 0/46 BATCHCOMPILE-SCHED (R-A correction); standalone rust_prototype later recovered (WO-051/055 lane, ledger 17775)"),
 ("WO-04","Chainstay / WrenchOS / Freehub — reconstruction (originals LOST, proven)","Full-Send Campaign","TEST-VERIFIED","owner re-run 30/30; ledger 17567; OPERATIONALLY VERIFIED no"),
 ("WO-05","ODIN Coombs — boundary decision + Rust atlas app","Coombs Map","TEST-VERIFIED","coordinator re-ran proof suite 5/5; ledger 17550/17552/17553; OPERATIONALLY VERIFIED NO"),
 ("WO-06","pt-coin recovery — preserve as-found + test-verify","Full-Send Campaign","TEST-VERIFIED","pt-coin 82/82 + pt-cmek 3/3 coordinator re-run; receipt projects/pt-coin/TREATMENT-2026-11-23-wo06-test-verify.md signed sha 11e85bfa…; git 6752eaf; OPERATIONALLY VERIFIED NO"),
 ("WO-07","Percyphon — preserve + test-verify (mcp test-lock fix)","Full-Send Campaign","TEST-VERIFIED","49/49 after per-invocation DB-path fix, re-run 3x stable; receipt projects/percyphon/TREATMENT-2026-11-23-mcp-test-lock.md signed sha 58cc220f…; OPERATIONALLY VERIFIED NO"),
 ("WO-08","pt-ledger + DeCENT — recovery + test-verify","Full-Send Campaign","TEST-VERIFIED","pt-ledger suite 109/109 + ledger_proof ALL PROOFS PASS; decent 57/57; receipt projects/pt-ledger/TREATMENT-2026-11-23-wo08-test-verify.md signed sha 8df0075f…; OPERATIONALLY VERIFIED NO"),
 ("WO-09","Wreck — test-verify","Full-Send Campaign","TEST-VERIFIED","123 Rust + 81 node tests lane-run; governor 19/19 owner spot-check; OPERATIONALLY VERIFIED NO on all rows"),
 ("WO-10","PALANTOUR — 64-member family mapping + test-verify","Park Send Wreck","TEST-VERIFIED","run-evidence 5/64 coordinator-verified (ledger 17600); family 63/64 implemented; OPERATIONALLY VERIFIED 0/64; signed 3b22f3d4…/5347a185…/3da381ae…"),
 ("WO-11","pt crypto infra — test-verify (4 crates)","Full-Send Campaign","TEST-VERIFIED","59/59 lane-run; pt-contracts 21/21 owner spot-check; OPERATIONALLY VERIFIED NO all four"),
 ("WO-12","TriPartoken — seek-only determination","Full-Send Campaign","COMPLETE","RESOLVED + signed: SEEK-REPORT projects/tripartoken/SEEK-REPORT.md sha 075f2776…; ledger 17600; a GO-50 ontology term, not a product; OPERATIONALLY VERIFIED n/a (seek-only)"),
 ("WO-13","VanCan / Canswer — read-only verification","Full-Send Campaign","IMPLEMENTED","READ-ONLY VERIFIED + signed: SEEK-REPORT projects/vancan/SEEK-REPORT.md sha afd3f630…; ledger 17666/17667; lane hit platform execution-risk flag, no builds run; live site still serves pre-rename Canswer build; OPERATIONALLY VERIFIED NO"),
 ("WO-14","Fourthwheel — partial test-verify","Fourthwheel","TEST-VERIFIED","partial: bike-app/core 20/20, battery-truth 7/7; SEEK-REPORT sha 17975ca5…; ledger 17672/17673; producer leg BLOCKED on HEARTBEAT_SECRET (Zack-side); OPERATIONALLY VERIFIED NO"),
 ("WO-15","SkidZ — campaign seek/build (ownership: game-dev chat)","SkidZ","QUEUED","ownership transferred to game-dev chat (see SkidZ production units, source e); WO-15-scoped state UNKNOWN from REGISTER"),
 ("WO-16","Noter — campaign WO (ownership: side chat 311cc241)","Noter","QUEUED","owned by side chat 311cc241; campaign-scope state UNKNOWN from REGISTER; no receipt under projects/"),
 ("WO-17","legallibrary — campaign WO (ownership: side chat 311cc241)","Legal Library","QUEUED","owned by side chat 311cc241; campaign-scope state UNKNOWN from REGISTER"),
 ("WO-18","SupDox — worker source recovery (ownership: side chat 311cc241)","SupDox","QUEUED","owned by side chat 311cc241; campaign-scope state UNKNOWN from REGISTER"),
 ("WO-19","Exchange — Rust flip to production","Exchange","OPERATIONALLY-VERIFIED","FLIPPED live 2026-11-23T05:56:31Z; ledger 17466; receipt ~/workspace/exchange/FLIP-EXECUTED-2026-11-22.md sha 80c7c08e…; health 0.7.3 / 42 resources / 656 capabilities; UF-022 stays OPEN (carried caveat)"),
 ("WO-20","Krampus Express / CHIMNEY — preservation + reconstruction","Krampus / CHIMNEY","SPECIFIED","preserved as-found 2026-11-23 git d7d5cf2; four-state SPECIFIED partial / IMPLEMENTED partial (preservation only) / TEST-VERIFIED UNPROVEN (no treatment receipt on disk) / OPERATIONALLY VERIFIED NO"),
 ("WO-21","Indy_Reads — locate + treat + test-verify","Indy_Reads","TEST-VERIFIED","222/222 cargo tests, third agreeing run; receipt projects/indy-reads/TREATMENT-2026-11-23-wo21.md signed sha db29e346…; ledger 17707/17712; OPERATIONALLY VERIFIED NO"),
 ("WO-22","Safe-Free — 150-task programme","Full-Send Campaign","COMPLETE","programme scope COMPLETE: 150/150 + final gate passed; ledger 16463; R2 backup cryptcheck 255/255 (ledger 16465); OPERATIONALLY VERIFIED NO (no production deployment)"),
 ("WO-23","MNEME standalone — resurrection + reconciliation","Memory System","TEST-VERIFIED","resurrected + owner-verified, bounded; ledger 17502; canonical tree remote-repos/mneme @4a77aeb; owned by memory-system track; OPERATIONALLY VERIFIED NO"),
 ("WO-WSHOP","Workflow Workshop — locate + run + verify (bounded)","Workflow Wizard","TEST-VERIFIED","workflow_workshop.py 1,102 lines fidelity-proven vs pack span; 6 workflows generated, validator 7/7 CLEAN; DB leg unproven (no Postgres on VM); no Rust port exists; OPERATIONALLY VERIFIED NO"),
]
for id_, title, proj, status, ev in A:
    add(id_, title, proj, status, OWN_A, ev, SRC_A)

# ---------- (b) WO-200 bundle ----------
wo = json.load(open("/home/hatch/workspace/notion-board/extract/wo200zip/work-orders.json"))
disp = {}
disp_txt = open("/home/hatch/workspace/full-send/wo-200/DISPOSITIONS.md").read()
for m in re.finditer(r"\| (WO-\d{3}) \| (CLOSED-BY|READY|PARTIAL|BLOCKED-ON) \| (.+?) \|\n", disp_txt):
    disp[m.group(1)] = (m.group(2), re.sub(r"\s+", " ", m.group(3)))
MAP = {"CLOSED-BY": "TEST-VERIFIED", "READY": "QUEUED", "PARTIAL": "IN-FLIGHT", "BLOCKED-ON": "BLOCKED"}
for t in wo["tasks"]:
    d, ev = disp.get(t["id"], ("PARTIAL", "disposition not parsed; see DISPOSITIONS.md"))
    title = t["action"]
    add(t["id"], title, "WO-200 Bundle", MAP[d],
        "recovery chat a9484 (execution owner)",
        f"Disposition {d} (DISPOSITIONS.md, mapped 2026-11-23, ledger 17763/17770/17773). {ev} Acceptance: {t['acceptance']}",
        f"wo-200/work-orders.json §{t['section']} + DISPOSITIONS.md")

# ---------- (f) spec-reconciliation requirement matrix ----------
with open("/home/hatch/workspace/spec-reconciliation/requirement-matrix.csv") as fh:
    for r in csv.DictReader(fh):
        impl = (r["implementation_status"] or "").strip()
        oper = (r["operational_status"] or "").strip()
        if oper == "OPERATIONALLY_VERIFIED":
            status = "OPERATIONALLY-VERIFIED"
        elif impl == "IMPLEMENTED":
            status = "IMPLEMENTED"
        elif impl == "PARTIALLY_IMPLEMENTED":
            status = "IMPLEMENTED"
        elif impl == "NOT_IMPLEMENTED":
            status = "SPECIFIED"
        else:
            status = "DISCOVERED"
        ev = f"spec={r['specification_status']}; impl={impl}; operational={oper}; spec refs: {r['authoritative_spec_refs']}"
        if r["gap_refs"]: ev += f"; gaps: {r['gap_refs']}"
        if r["exception_refs"]: ev += f"; exceptions: {r['exception_refs']}"
        ev += f"; last_verified {r['last_verified_at']}"
        add(r["requirement_id"], r["requirement_text"], "Spec Reconciliation", status,
            "reconciliation programme (recovery chat a9484)", ev,
            "spec-reconciliation/requirement-matrix.csv")

# ---------- (f) UF register ----------
UF = [
 ("UF-001","Cap'n Maps — no contract; production-role decision","BLOCKED","DECISION-OWNED (Zack): waits on a production-role decision, not evidence (WO-UF-EVIDENCE-3)"),
 ("UF-002","FalkorDB production role","BLOCKED","DECISION-OWNED (Zack): production-role decision (WO-UF-EVIDENCE-3)"),
 ("UF-003","XIMPL-2 bigint defect","IMPLEMENTED","SUPERSEDED-in-code; cross-impl run outstanding (WO-UF-EVIDENCE-4)"),
 ("UF-004","Key custody decision (incl. FABRICATE-1 rail)","BLOCKED","DECISION-OWNED (Zack): custody decision; evidence cannot resolve (WO-UF-EVIDENCE-1/4)"),
 ("UF-005","Provenance enforcement rollout at 1/8","DISCOVERED","STANDS as stated: needs estate-side build evidence (WO-UF-EVIDENCE-4)"),
 ("UF-006","Promotion producer decision","BLOCKED","DECISION-OWNED (Zack): promotion-producer decision (WO-UF-EVIDENCE-4)"),
 ("UF-007","Token/concurrency interaction UNMEASURED","DISCOVERED","STANDS: measurement is execution, not reconciliation (WO-UF-EVIDENCE-4)"),
 ("UF-008","Router quota (stands) / codegen (superseded 2026-11-22)","DISCOVERED","SPLIT: codegen half superseded 2026-11-22; quota half stands (WO-UF-EVIDENCE-4)"),
 ("UF-009","Router rpmLimit DECLARED_ONLY claim","SPECIFIED","DISPROVEN-in-part / reframed: mechanism proven in code, values unmeasured (WO-UF-EVIDENCE-1/4)"),
 ("UF-010","Unresolved fact UF-010 (per 13-unresolved-facts register)","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4); title per UF register"),
 ("UF-011","Exchange live-deploy parity","COMPLETE","RESOLVED: live Exchange 0.7.3 == local (WO-UF-EVIDENCE-1)"),
 ("UF-012","Unresolved fact UF-012 (per 13-unresolved-facts register)","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4)"),
 ("UF-013","Unresolved fact UF-013 (per 13-unresolved-facts register)","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4)"),
 ("UF-014","Unresolved fact UF-014","SPECIFIED","DISPROVEN-in-part / reframed (WO-UF-EVIDENCE-4 final state)"),
 ("UF-015","Unresolved fact UF-015 — partially measured","DISCOVERED","PARTIALLY-MEASURED (WO-UF-EVIDENCE-4)"),
 ("UF-016","Queue lifecycle tests missing (R-WK-05)","DISCOVERED","STANDS: R-WK-05 lifecycle tests still missing (R-A input; WO-UF-EVIDENCE-4)"),
 ("UF-017","Unresolved fact UF-017 (per 13-unresolved-facts register)","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4)"),
 ("UF-018","Verifier last-run states UNKNOWN","DISCOVERED","NARROWED/MOVED: negative search recorded; citing old verdict artifacts as current stays blocked (WO-UF-EVIDENCE-1/4)"),
 ("UF-019","9-stage lifecycle — no single state machine","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4)"),
 ("UF-020","pl_canon_verifier stale target","DISCOVERED","NARROWED to a CANDIR question (WO-UF-EVIDENCE-2/4)"),
 ("UF-021","Court ↔ envelope claim mapping","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4)"),
 ("UF-022","Exchange ingest gate — live enforcement proof","IMPLEMENTED","NARROWED/MOVED: implementation upgraded; live adversarial proof outstanding (WO-UF-EVIDENCE-2/4); carried caveat on WO-19"),
 ("UF-023","Ledger rotation never exercised","DISCOVERED","NARROWED/MOVED: risk recharacterized with a measured number (WO-UF-EVIDENCE-1/4)"),
 ("UF-024","Unresolved fact UF-024 (per 13-unresolved-facts register)","DISCOVERED","STANDS as stated (WO-UF-EVIDENCE-4 final state)"),
 ("UF-025","FABRICATE-1 — HIGH, custody-gated","BLOCKED","HIGH severity; gated on key-custody decision UF-004 (WO-R9C-FINDINGS; WO-UF-EVIDENCE-4)"),
 ("UF-026","dispatches.jsonl cross-lane collision","DISCOVERED","Recorded at R9c: trial engine wrote 2,599 synthetic records into shared compute/dispatches.jsonl (WO-R9C-FINDINGS)"),
 ("UF-027","Queue hygiene — duplicate task_ids + unbounded growth","DISCOVERED","Recorded at R9c: task-99721824 x11 duplicates; queue 839 -> 3,269 across Oct 9 trials (WO-R9C-FINDINGS)"),
]
for id_, title, status, ev in UF:
    add(id_, title, "Spec Reconciliation", status,
        "reconciliation programme (recovery chat a9484)", ev,
        "spec-reconciliation/WO-UF-EVIDENCE-1..4 + WO-R9C-FINDINGS")

with open("/home/hatch/workspace/notion-board/extract/rows_abf.jsonl", "w") as fh:
    for r in rows:
        fh.write(json.dumps(r, ensure_ascii=False) + "\n")
import collections
print("total", len(rows))
print(collections.Counter(r["Source"].split(" ")[0] for r in rows))
print("dispositions parsed:", len(disp))
