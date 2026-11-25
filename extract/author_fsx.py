#!/usr/bin/env python3
"""Author FSX expansion rows (Full-Send Campaign 12 -> 200) + deterministic quality gate.
Shape matches waves 1-2: Title, ID, Project, Status, Owner, Evidence, Source."""
import json, re, sys

PROJ = "Full-Send Campaign"
SRC = "Expansion Wave 3"
CAMP = "full-send campaign (recovery chat a9484)"
MAIN = "main chat"
ZACK = "Zack (gate) + full-send campaign (recovery chat a9484)"

# (Title, Status, Owner, Evidence) — ID assigned in order FSX-001..
ITEMS = []
def add(title, evidence, status="QUEUED", owner=CAMP):
    ITEMS.append({"Title": title, "Status": status, "Owner": owner, "Evidence": evidence})

# ---------- A. Per-project treatment chains (36) ----------
# Diogenes (WO-01)
add("Search the unread ChatGPT/Claude archive remainder for Diogenes RFC-001 graph-nav layer source",
    "Register gap: RFC-001 graph-nav layer unbuilt in diogenes-kernel; the archive remainder is the one unsearched reservoir (WO-02 precedent). Acceptance: remainder coverage stated (files + hypertimeline chunks read) and hits listed in projects/diogenes/SEEK-REPORT.md addendum, or absence recorded as UNKNOWN with the denominator.")
add("Commit the Diogenes canonical state (remote-repos/diogenes @ fa7a51c4) into projects/diogenes git with an as-found SHA256SUMS manifest",
    "Preserve stage, PRESERVE+FIX+GIT doctrine (ledger 17722). Acceptance: preserve commit present in projects/diogenes git log and sha256sum -c against the manifest passes 100%.")
add("Reproduce the Diogenes unsigned control-packet state with a failing-first test that accepts a forged packet in diogenes-kernel",
    "Register gap: control packets unsigned. Acceptance: test output shows the forged packet ACCEPTED on current code, preserved verbatim as before-evidence in projects/diogenes/.")
add("Sign Diogenes control packets in diogenes-kernel via the estate Ed25519 path so forged packets reject",
    "Fix stage for the unsigned-packet defect. Acceptance: the forged-packet repro test flips to REJECT and the kernel suite stays green at >=27 passed / 0 failed.",
    status="SPECIFIED")
add("Run the ckdog1 kernel suite (5,000 souls x 88 slots) in a copied tree and record the first execution evidence",
    "WO-01 record: ckdog1 TEST-VERIFIED is UNKNOWN — the zip tree drew an execution-risk flag and the suite never ran. Acceptance: cargo test output with pass/fail counts filed in projects/diogenes/, or the flag outcome recorded verbatim as the blocker.")
add("Map the Diogenes nurture-core slot scheduler as a named organelle candidate in projects/diogenes/ORGANELLE-MAP.md",
    "Harvest stage. Acceptance: map entry names the crate path, its contract, and >=1 consumer; candidate checked against the org-001..039 registry with 0 duplicates.")
# ODIN Coombs (WO-05)
add("Search Drive 50-Archives interiors for the 23 missing ODIN Coombs layers behind the disproven 28-layer claim",
    "SEEK-REPORT counted 5 layers on disk vs the claimed 28. Acceptance: archives-opened count + layer-file hits listed in projects/odin-coombs/SEEK-REPORT.md addendum, or absence recorded with coverage numbers (never bare absent).")
add("Commit the ODIN Coombs atlas app + gispack data package as-found in projects/odin-coombs git with SHA256SUMS",
    "Preserve stage. Acceptance: preserve commit present and sha256sum -c passes 100% over app/ + data package files.")
add("Reproduce the ODIN imagery_manifest digest gap with a probe asserting 337 tile slots and 0 digests filled",
    "SEEK-REPORT section 4: imagery_tiles layer = 337 slots z8..=z14, 0 digests. Acceptance: probe output shows 337 slots / 0 digests on current code, filed as before-evidence in projects/odin-coombs/.")
add("Fill ODIN imagery_manifest digest slots from licensed OGL-BC tile bytes or mark each unfilled slot's source-absent state explicitly",
    "Fix stage: no Coombs imagery exists on disk, so slots either gain real digests from acquired licensed bytes or carry an explicit absent reason — never silent blanks. Acceptance: manifest re-hashed; digest count >0 for acquired tiles and every remaining slot carries a reason string.",
    status="SPECIFIED")
add("Re-run the ODIN atlas proof suite plus the digest probe in the treated tree (5/5 baseline)",
    "Verify stage; coordinator baseline 5 passed / 0 failed (ledger 17553). Acceptance: cargo test totals >=5/0 and the digest probe green, output filed in projects/odin-coombs/.")
add("Register the ODIN gispack layers reader as an organelle candidate with the Coombs + Saltspring fixtures as its test corpus",
    "Harvest stage. Acceptance: ORGANELLE-MAP entry names the reader crate + the layers/*.geojson fixture paths; registry collision check = 0.")
# PALANTOUR (WO-10)
add("Recover go-ontology source from the Drive repomix pack span (30,269 B) into projects/go-ontology/app with byte-range provenance",
    "Seek stage: go-ontology is span-only and path-blocks pt-absurd. Acceptance: extracted file sha256 values match the pack span hashes in the recovery receipt; byte ranges recorded in projects/go-ontology/.")
add("Commit all four PALANTOUR source trees as-found into campaign git with per-tree SHA256SUMS manifests",
    "Preserve stage (Trees A/B + gis tree + derivative). Acceptance: 4 trees committed; sha256sum -c = 100% per tree.")
add("Reproduce the PALANTOUR Tree A root manifest build failure (shambhala_review) in a scratch workspace",
    "WO-10 section 8.6: Tree A root manifest is broken; members only build under an assembled root. Acceptance: build error captured verbatim as before-evidence; the build-check/cluster fix shape cited.")
add("Repair the PALANTOUR Tree A root manifest from the family's own [workspace.dependencies] so member crates build under one root",
    "Fix stage, scratch copy first (sources untouched until proven). Acceptance: cargo build of the cluster members (pt-core, pt-organelle-core, pt-tracker, pt-bridge-odin, pt-odin-viewer) exits 0.")
add("Run the PALANTOUR member suites for the 59 members without run evidence, in build-check scratch copies, and record per-member counts",
    "Verify stage: family TEST-VERIFIED stands at 5/64 by run evidence. Acceptance: 59 members each carry a pass/fail/blocked line with counts in a verification table under projects/palantour/; the family count updated from evidence only.")
add("Publish the PALANTOUR 64-member four-state matrix as the family's organelle candidate index in projects/palantour/ORGANELLE-MAP.md",
    "Harvest stage. Acceptance: 64 rows, each with SPECIFIED/IMPLEMENTED/TEST-VERIFIED/OPERATIONALLY fields + an evidence pointer; 0 rows promoted past their evidence.")
# Krampus Express / CHIMNEY (WO-20)
add("Locate the missing WO-20 Krampus/CHIMNEY treatment receipt or prove its absence across projects/krampus-chimney and the ledger",
    "Reconciliation record: TEST-VERIFIED claimed in the dispatch chain but UNPROVEN — no treatment receipt on disk, no ledger closure found. Acceptance: receipt path + sha256 filed, or absence proven with grep coverage counts + the ledger seq range searched.")
add("Verify the WO-20 as-found preservation (git d7d5cf2) by re-hashing krampus-express + chimney-etl + chimney-10x against AS-FOUND-SHA256SUMS.txt",
    "Preserve-stage audit. Acceptance: sha256sum -c output recorded with 100% OK count across the three trees.")
add("Reproduce one CHIMNEY ETL defect from the chimney-10x tree with a failing-first test on real ingest fixtures",
    "Reproduce stage, treatment standard step 1. Acceptance: failing test output preserved as before-evidence in projects/krampus-chimney/ and the defect named in one sentence.")
add("Apply the smallest fix for the reproduced CHIMNEY ETL defect in the campaign copy",
    "Fix stage, treatment standard step 3. Acceptance: the repro test flips green; diff line count recorded; no recovered file outside the defect touched.")
add("Run the Krampus Express 32/32 baseline plus the CHIMNEY suites in the treated tree and record counts",
    "Verify stage; Oct record: 32/32 tests, 144 scrapers live-verified (STATUS.md krampus-close row). Acceptance: cargo test totals >= baseline with 0 failures, output filed in projects/krampus-chimney/.")
add("Create projects/krampus-chimney/ORGANELLE-MAP.md mapping each CHIMNEY ingest stage to an organelle candidate",
    "Harvest stage: no ORGANELLE-MAP exists for this project yet. Acceptance: map file names each stage's crate, contract, and inputs/outputs; org-registry collision check = 0.")
# Indy_Reads (WO-21)
add("Search the estate for the five missing Workflow Wizard source docs cited by Indy_Reads polycareer",
    "Seek stage: WIZARD-RECORD.md proves the 5 docs absent on every surface searched; this item closes the remaining surfaces. Acceptance: per-doc coverage (Drive inventory rows, hypertimeline chunks, pack spans) with hits listed or UNKNOWN recorded in a WIZARD-RECORD addendum.")
add("Re-verify Indy_Reads campaign-copy fidelity: diff -rq against canonical ~/workspace/indy-reads @ 62acec3",
    "Preserve-stage audit; treatment baseline was zero differences at commit 159eec8. Acceptance: diff output = 0 differences excluding target/.git, result filed in projects/indy-reads/.")
add("Reproduce the Indy_Reads polycareer wrapper FileNotFoundError from the 12-line lucidota_indy_polycareer.py shim",
    "Reproduce stage: the shim's target scripts/legacy/lucidota_indy_polycareer.py exists nowhere. Acceptance: the traceback captured verbatim as before-evidence in projects/indy-reads/TREATMENT-2026-11-23-wo21.md addendum.")
add("Execute W21-T1: restore or retire the broken polycareer entrypoint so the shim target exists or the shim points at the surviving port",
    "Fix stage (W21-T1 verbatim from the WO-21 treatment): the substance survives as polycareer_intake_worker.py:292. Acceptance: the entrypoint runs to its first real behaviour (exit 0 or a domain error) — no FileNotFoundError for the shim target.")
add("Re-run the Indy_Reads full suite in the preserved copy after the W21 treatments (222 passed baseline)",
    "Verify stage: 222 passed / 0 failed across three agreeing runs (lib 191, main 10, equiv 2, governor-adv 10, rt6 9). Acceptance: cargo test -j 1 totals >=222/0 in projects/indy-reads/app.")
add("Specify the shared governor organelle candidate from Indy_Reads' 12-case failover matrix (ai::failover_tests)",
    "Harvest stage. Acceptance: candidate entry names all 12 failover cases + the crate path (indy-reads src/ai.rs) and is checked against the org registry with 0 collisions.")
# Arts & Crafts / Workbench (WO-ARTS)
add("Seek the City Hall Arts integration spec behind cutecity-production CC-13 in the park-send-wreck tree",
    "Seek stage: WO-ARTS receipt names City Hall Arts integration = CC-13 as the operational path. Acceptance: spec path + sha256 filed in projects/arts-crafts/, or absence recorded with grep coverage counts.")
add("Re-verify the Arts & Crafts completed layout file-for-file against park-send-wreck @ e2bc085",
    "Preserve-stage audit: the seek-lane snapshot was incomplete (missing pw-domain/pw-manifest/pw-organelles siblings); layout was completed from origin with zero recovered source edited. Acceptance: file-list diff = 0 unexplained entries, filed in the treatment addendum.")
add("Probe psw-workbench manifest loading with a malformed-manifest fixture and record the failure mode",
    "Reproduce stage. Acceptance: probe output filed in projects/arts-crafts/; the outcome is either fail-closed proof or a named defect.")
add("Fix the psw-workbench manifest failure mode found by the probe, or record fail-closed proof if none exists",
    "Fix stage. Acceptance: the malformed-manifest probe flips to a clean rejection (or passes as already fail-closed with the proof filed); diff recorded.")
add("Re-run the park-send-wreck workspace suite in the campaign copy (49 passed baseline)",
    "Verify stage: coordinator's own run was 49 passed / 0 failed. Acceptance: cargo test --workspace totals >=49/0.")
add("Register psw-arts-crafts + psw-workbench in the organelle harvest record with their compile-time manifest JSON contracts",
    "Harvest stage. Acceptance: 2 harvest entries (one per crate) name their contracts + the compile-time manifest JSON paths, verified against the harvest record count.")

# ---------- B. WO-02..WO-14 named remainders (7) ----------
add("Close the BriteIdeas absence UNKNOWN: read the unread ChatGPT/Claude archive remainder for BriteIdeas originals",
    "WO-02 record: original NOT LOCATED across 1.1M hypertimeline chunks, 97,106-file Drive denominator, 13,199 archive members, 5 containers — the unread archive remainder stays UNKNOWN, not absent. Acceptance: remainder coverage (files + chunks read) stated and hits listed, or the absence upgraded with the full denominator in projects/briteideas/SEEK-REPORT.md addendum.",
    owner="cross-AI excavation (main chat) + full-send campaign (recovery chat a9484)")
add("Apply the ESTATE-REGISTRY-V2.csv row updates for 'Shift Scheduler standalone' and 'shift-scheduler' listed in SCHEDULER-OCCURRENCES.md",
    "WO-03 correction remainder: the lane listed the registry changes for the coordinator and did not apply them. Acceptance: both rows updated in ESTATE-REGISTRY-V2.csv, the diff shown, and the application recorded in the ledger.")
add("Test-verify the recovered GEE OKAY rust_prototype (gee-okay-challenged-champions) in the wo-200/recovered tree",
    "Recovered standalone: actix-web + rusqlite server, scheduler.rs is a genuine greedy overlap-reassignment optimizer (payload hashes in wo-200/recovery-receipt.json). Acceptance: cargo build/test output filed with counts; the prototype's four-state updated in REGISTER.md from evidence.")
add("Search Drive 50-Archives + Takeout for the unrecovered scheduler files (web_app.py, algos/, luci_learning_slice.py, index.html)",
    "WO-03 correction: these four are referenced by the recovered code only. Acceptance: per-file search coverage stated and hits listed, or UNKNOWN recorded per file in a SCHEDULER-OCCURRENCES.md addendum.")
add("Write the failing-first probe for pt-contracts' caller-supplied kernel_signature_valid bool (the VM verifies NO signatures)",
    "Defect on record, pt-crypto-infra/SEEK-REPORT.md:51-52: ExecutionContext.kernel_signature_valid is caller-supplied; OP_CHECK_MULTISIG trusts it. Acceptance: probe test feeds an invalid signature with kernel_signature_valid=false and asserts rejection; its failure on current code is preserved as BEFORE evidence in projects/pt-crypto-infra/.")
add("Replace pt-contracts' caller-supplied kernel_signature_valid bool with real Ed25519 verification inside the VM",
    "Fix stage for the signature defect; ed25519-dalek 2.2.0 is already in the local cargo registry cache (DeCENT treatment precedent). Acceptance: the failing-first probe flips green; pt-contracts suite >=21/21 plus the new signature tests; a forged-signature regression test present.",
    status="SPECIFIED")
add("Run the 12 pt-truecrypto draft crates' suites (never coordinator re-run) and adjudicate the v1_deepseek_c doctest failure",
    "WO-06 remainder: 12 draft crates rest on lane evidence only, with 1 known doctest failure left unedited. Acceptance: per-crate pass/fail table filed in projects/pt-coin/; the doctest failure fixed or recorded as an operator decision with the reason.")

# ---------- C. PALANTOUR operational-verification path (8) ----------
add("Define the PALANTOUR operational-verification evidence standard: what live-use proof promotes one member past TEST-VERIFIED",
    "Family state: OPERATIONALLY VERIFIED = 0/64. Acceptance: the standard is written into projects/palantour/SEEK-REPORT.md addendum naming >=3 acceptable evidence forms; the definition itself promotes 0 members.")
add("Wire pt-db + pt-absurd against the recovered pt-coin + go-ontology path-deps and build the pair in a scratch workspace",
    "The two compile blockers named in WO-10 section 8. Acceptance: cargo build exits 0 for both crates in scratch; the blocker line struck from the family matrix with the build log cited.")
add("Run the pt-db TruthStore + pt-absurd Snowball suites in the assembled workspace (post roundtrip fixes)",
    "Baselines: truth_store_roundtrip 3/3 after the struct-id fix; SnowballQueue persistence 5/5 after wiring to SurrealStore. Acceptance: test counts filed in projects/pt-db-absurd/VERIFY addendum, >= baselines.")
add("Execute pt-oracle's signed-gate promote flow end-to-end with two real gate receipts",
    "pt-oracle FIX-REPORT: promote() now counts only Ed25519-signed receipts (domain-separated payload pt-oracle/gate-receipt/v1). Acceptance: end-to-end run log shows the quorum counting signed receipts only and the forgery test (tests/gate_receipt_signing.rs) staying green.")
add("Re-run pt-snitch's suite in a scratch copy and match the WO-10 evidence (8 + 11 tests)",
    "WO-10 ran pt-snitch as the first run-evidence for a non-WO-06/07/08 member. Acceptance: own-run counts match 8+11 exactly or the divergence is filed in projects/palantour/.")
add("Build the PALANTOUR gis-tree members (pt-oracle, pt-receipts, pt-cli, pt-mcp) under one scratch workspace root",
    "The gis tree is the sole home of these four members. Acceptance: 4 members build, or a per-member error filed verbatim in projects/palantour/.")
add("Commit the pt-db-absurd origin trees' as-found snapshot separately (the treatment copy entered git already treated)",
    "VERIFY-2026-11-23-remainder-close.md states the gap plainly: no as-found commit exists in the project repo; originals live at Tree A shambhala_review + span/extract sources. Acceptance: as-found snapshot committed with a provenance note; the VERIFY file updated to cite it.")
add("Reconcile the WO-07/WO-08 pt-percyphon overlap: name the canonical Percyphon tree and mark the decent/app copy derivative",
    "REGISTER known-overlap note: WO-08 recovered pt-percyphon inside decent/app; WO-07 owns the canonical project — reconcile at integration, never merge silently. Acceptance: reconciliation note present in both projects/percyphon/SEEK-REPORT.md and the decent record; one canonical path stated.")

# ---------- D. VanCan + Fourthwheel remainders (7) ----------
add("Re-run the VanCan test suites on Zack's plain-words go-ahead naming the VanCan trees (WO-13 gate)",
    "WO-13 rests on Nov 20-21 gate receipts + static counts because the lane hit the platform execution-risk flag; builds never ran. Acceptance: suite counts filed from real runs, or the row stays BLOCKED with the exact missing go-ahead quoted.",
    owner=ZACK)
add("Deploy the VanCan rebrand build after Zack's Vercel team-scope re-auth",
    "Live site still serves the pre-rename Canswer build (69/26/5); the rebrand was never deployed. Acceptance: the vancan Vercel URL returns 200 serving the 69/21/10 build and the old Canswer URL is regression-checked.",
    owner=ZACK)
add("Prove the VanCan split discrepancy closed: live serves the locked 69/21/10, not the pre-rename 69/26/5",
    "Locked rules proven in code: split {69,21,10}, oracle DENY when canner_pct != 69, REAL_PAYOUTS=false with flip-guard test, is_simulated default true. Acceptance: live-page probe records the served split values and the oracle DENY gate is exercised in a test run.")
add("Build Fourthwheel uplink organelle #7 (matrix-send-location) as a bridge to ctcc-router /ingest composing org-026 patterns",
    "ORGANELLE-MAP verdict: #7 is proven absent; the build is a bridge, never a third pipeline — Kotlin queue + poster behind the existing TrackService. Acceptance: the organelle crate builds and the queue+poster path is exercised against a local /ingest stub with a receipt.",
    status="SPECIFIED")
add("Add the INTERNET permission to the Fourthwheel APK manifest and prove it with an aapt2 probe of the rebuilt APK",
    "Uplink absence was proven 3 ways (source grep, manifest, shipped-APK aapt2: no INTERNET permission). Acceptance: aapt2 dump of the rebuilt APK shows android.permission.INTERNET present; before/after APK sha256 recorded.",
    status="SPECIFIED")
add("Land the first authorized Fourthwheel heartbeat point: POST with HEARTBEAT_SECRET and read the row back from D1 heartbeat_points",
    "Server path proven live (heartbeat_log 2 rows, heartbeat_points 0 ever); the missing input is the secret, Zack-side. Acceptance: heartbeat_points count moves 0 -> >=1 and the read-back row matches the posted payload.",
    owner=ZACK)
add("Bind battery-truth to the Fourthwheel app through the ponytrack-jni shim and re-run its 7/7 suite",
    "ORGANELLE-MAP: battery-truth exists and is proven (7/7) but reaches the app only via a JNI binding. Acceptance: the binding compiles into the app surface and battery-truth runs 7/7 through it.")

# ---------- E. Wave mechanics (12) ----------
add("Extend brief-lint.sh with the Nov 20-21 lesson checks (PIPESTATUS array capture, pkill full-binary-path, opencode stdin redirect)",
    "Current lint: 12 patterns + section check, 6 test cases. Acceptance: test cases grow to >=9; each new pattern fails a bad brief and passes a good one in the lint's own test run.")
add("Run brief-lint.sh over every brief under full-send/waves/ plus LANE-BRIEF-TEMPLATE.md and file the violation list",
    "Acceptance: a per-brief pass/fail table filed in full-send/; 0 unexamined briefs.")
add("Verify every waves/*.done.json receipt signature with verify-receipt.sh and reconcile against STATUS.md rows",
    "DRIVER.md protocol: unsigned receipts are rejected by the hook and never boarded. Acceptance: verified/rejected counts reconcile with the hook record; every rejected receipt named; 0 rejected receipts boarded.")
add("Reconcile the STATUS.md Oct 8-9 wave log against ledger seqs using the receipt-gap-sweep method",
    "Precedent: wave-8 receipt-gap-sweep boarded 24/24 receipts and closed 3 gaps with driver decisions. Acceptance: every STATUS.md row carries a ledger seq or a named gap; the gap count filed.")
add("Test the fullsend-wave-done hook with a planted unsigned receipt and prove rejection (RT-SWEEP-2026-10-08-002 regression)",
    "Acceptance: the planted receipt is rejected, a lane.alert lands in the eventd outbox, and no driver wake fires from it; the drill log filed.")
add("Test the next-wave.json fallback path by simulating a missed hook wake",
    "DRIVER.md: the driver writes next-wave.json as fallback on every wave. Acceptance: the driver recovers the wave plan from next-wave.json in the drill and the drill receipt is filed.")
add("Audit gm-pack-outcomes.jsonl: compute the first-try acceptance rate per wave and file the delta table",
    "DRIVER.md dispatch checklist step: log-outcome per lane close. Acceptance: per-wave rates computed from the file with its row count stated; waves under 50% first-try named.")
add("Exercise the git shim (~/workspace/bin/git) 11-case refusal matrix and record pass/fail per case",
    "The shim refuses reset --hard / stash / clean -fd / checkout --force / push --force / rebase / amend per GIT-SHIM-README.md. Acceptance: 11/11 cases behave as documented, including the clean-tree allowance and the /usr/bin/git escape check.")
add("Drill checkpoint-compute.sh: snapshot a dirtied scratch tree and prove the secret gate exits 3 on a planted secret",
    "Wave-12 record: dirty tree -> snapshot exit 2, clean tree no-op, keep-4 rotation, secret gate fail-closed exit 3 with snapshot deleted. Acceptance: drill reproduces all four behaviours with the snapshot MANIFEST shown.")
add("File falsification entries for the two section-13 demonstration defects (read-model divergence + duplicate veto) once FIX-6 lands",
    "Demo record: recall served a retired fact post-supersession; mneme-folders duplicate filing vetoed a decided supersession. Acceptance: falsification.jsonl entries cite the demo transcript paths + the FIX-6 receipt.",
    owner="memory-system track (main chat) + full-send campaign (recovery chat a9484)")
add("Re-run the receipt-gap-sweep across the Nov 23 campaign receipts and board every gap with a driver decision",
    "Acceptance: receipts counted against REGISTER.md project rows; every gap carries a driver decision line; no receipt invented.")
add("Prove the fullsend-wave-done watch survives an eventd restart: kill, watchdog restart, planted receipt still wakes the driver",
    "Acceptance: the drill log shows the eventd heartbeat advancing after restart and the wake delivered for the planted (signed) receipt.")

# ---------- F. 29 DIVERGED-repo reconciliations (10) ----------
add("Tree-diff DIVERGED band A (repos 1-5 in SYNC-STATUS-2026-11-22.md) against remote HEADs and record content-equal vs content-diverged per repo",
    "Context: most estate repos were pushed via the Contents API, creating a separate GitHub commit chain — DIVERGED means remote HEAD not in local history, not necessarily different content. The estate git-push lane owns today's pushes; this boards the reconciliation remainder. Acceptance: per-repo tree-hash comparison filed for 5 repos; 0 force-pushes.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Tree-diff DIVERGED band B (repos 6-10 in SYNC-STATUS-2026-11-22.md) against remote HEADs",
    "Acceptance: per-repo tree-hash comparison filed for 5 repos; each marked content-equal or content-diverged with the differing path count.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Tree-diff DIVERGED band C (repos 11-15 in SYNC-STATUS-2026-11-22.md) against remote HEADs",
    "Acceptance: per-repo tree-hash comparison filed for 5 repos; each marked content-equal or content-diverged with the differing path count.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Tree-diff DIVERGED band D (repos 16-20 in SYNC-STATUS-2026-11-22.md) against remote HEADs",
    "Acceptance: per-repo tree-hash comparison filed for 5 repos; each marked content-equal or content-diverged with the differing path count.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Tree-diff DIVERGED band E (repos 21-25 in SYNC-STATUS-2026-11-22.md) against remote HEADs",
    "Acceptance: per-repo tree-hash comparison filed for 5 repos; each marked content-equal or content-diverged with the differing path count.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Tree-diff DIVERGED band F (repos 26-29 in SYNC-STATUS-2026-11-22.md) against remote HEADs",
    "Acceptance: per-repo tree-hash comparison filed for the final 4 repos, completing 29/29 coverage.",
    owner="estate git-push lane (main chat) — remainder boarded by full-send campaign (recovery chat a9484)")
add("Reunify the content-equal DIVERGED repos onto one git chain via the Contents-API bridge without history rewriting",
    "Forbidden ops stand: no reset/stash/force-push/history rewriting (AGENTS.md, 20:51Z incident). Acceptance: per-repo, the remote HEAD becomes an ancestor of local HEAD, or the repo stays named-diverged with the reason recorded.")
add("Write the DIVERGED reconciliation method into github-sync/ as a repeatable script + report template",
    "Acceptance: the script runs end-to-end on one repo and its report matches the PUSH-2026-11-23.md shape (state found -> action -> remote HEAD proof).")
add("Verify PUSH-2026-11-23.md claims by re-reading 5 sampled remote HEADs independently",
    "Owner-verification, factory doctrine: a job is not complete because an agent says it is. Acceptance: 5/5 sampled remote HEADs match the push report, or each divergence is filed.",
    owner=MAIN)
add("Regenerate the GitHub SYNC-STATUS after the push + reconciliation waves and diff the counts against the Nov 22 baseline",
    "Baseline: IN SYNC 36 / AHEAD 3 / DIVERGED 29 / NO REMOTE 12 / third-party-only 14 / GitLab-only 2. Acceptance: new status file shows the DIVERGED count reduced from 29, or every survivor named with a reason.")

# ---------- G. ~1,300-app treatment queue banding (16) ----------
add("Freeze the treatment-queue denominator: reconcile ESTATE-REGISTRY-V2 (1,147 rows) vs REGISTRY-V3 (910) vs the 1,035-piece registry into one counted list",
    "Acceptance: one denominator number with the arithmetic shown; every delta row between the three lists explained in a reconciliation file under full-send/.",
    status="SPECIFIED")
add("Classify the 2 UNKNOWN rows in REGISTRY-V3-CLASSIFICATION.csv by direct tree inspection",
    "V3 bracket: LIBRARY 617 / VENDORED 147 / APPLICATION 84 / TOOL 60 / UNKNOWN 2. Acceptance: 2/2 rows carry a class + an evidence note citing the inspected tree; UNKNOWN count in the file goes to 0.")
add("Band the 84 APPLICATION rows of REGISTRY-V3 into treatment bands of <=12 by dependency order",
    "Directive section 6 priority: preservation -> critical infra -> foundational organelles -> high-dependency -> integrations -> applications. Acceptance: band table names every application; bands sum to 84.",
    status="SPECIFIED")
add("Band the 60 TOOL rows of REGISTRY-V3 into treatment bands of <=12",
    "Acceptance: band table names every tool; bands sum to 60.")
add("Band the 617 LIBRARY rows of REGISTRY-V3 into verification bands of <=50 (suite-run only; treatment only on red)",
    "Acceptance: band table covers all 617 rows; bands sum to 617.")
add("Disposition the 147 VENDORED rows of REGISTRY-V3: pin upstream + version, or mark replace-by-organelle",
    "Acceptance: 147/147 rows carry a disposition value; no row left blank.")
add("Dispatch treatment band APP-1 (first 12 applications) as factory work orders",
    "Acceptance: 12 work orders written from LANE-BRIEF-TEMPLATE.md and each passes brief-lint.sh before dispatch.")
add("Dispatch treatment band APP-2 (applications 13-24) as factory work orders",
    "Acceptance: 12 work orders written from LANE-BRIEF-TEMPLATE.md and each passes brief-lint.sh before dispatch.")
add("Run verification band LIB-1 (libraries 1-50): build + test each in scratch and record counts",
    "Acceptance: 50 rows each with a pass/fail line and test counts; reds converted to treatment items, not silently passed.")
add("Run verification band LIB-2 (libraries 51-100): build + test each in scratch and record counts",
    "Acceptance: 50 rows each with a pass/fail line and test counts; reds converted to treatment items.")
add("Harvest organelle candidates from CANDIDATE-PIECES-A.csv (77 rows): accept or reject each with a reason",
    "Acceptance: 77/77 dispositions filed; accepted candidates name their first consumer.")
add("Harvest organelle candidates from CANDIDATE-PIECES-B.csv (43 rows): accept or reject each with a reason",
    "Acceptance: 43/43 dispositions filed; accepted candidates name their first consumer.")
add("Reconcile the campaign register against the queue bands: every REGISTER project appears in exactly one band",
    "Acceptance: cross-check table over WO-01..WO-23 + WO-ARTS + WO-WSHOP; 0 orphans, 0 duplicates.")
add("Publish the queue burn-down counter recomputed from receipt files only (treated / verified / remaining)",
    "Acceptance: the counter file regenerates from receipts with 0 hand-entered counts; the regeneration command is recorded in the file header.")
add("Adjudicate the 8 duplicate/orphan flags in MASTER-INVENTORY section 6: merge or keep, each with a reason, none silently",
    "Acceptance: 8/8 dispositions filed in the inventory addendum.")
add("Close the 7 named gaps in MASTER-INVENTORY section 5: locate each or record UNKNOWN with search coverage",
    "Acceptance: 7/7 rows dispositioned; every UNKNOWN carries the surfaces searched + counts.")

# ---------- H. Falsification + ledger + signature hygiene (10) ----------
add("Commit compute/falsification.jsonl seq 71-75 by selective staging around the burn lane's live gemini edits",
    "Open since the Oct 8 reset-wipe close (STATUS.md): the entries sit uncommitted in a tree with live edits. Acceptance: a commit exists containing exactly those 5 entries (seq 71-75, verified by git show --stat count); the burn worktree edits untouched (no reset/stash, selective staging only).")
add("Add a pre-commit check: a fix commit touching compute/ must also stage its falsification entries",
    "AGENTS.md lesson: falsification entries are committed with the fix they record. Acceptance: hook test in a scratch repo — a fix-only commit is rejected, a paired commit passes.")
add("Resolve the Grok wave's 7 invalid signatures: re-verify each against the current manifest and file a verdict per signature",
    "AGENTS.md: the 7 invalid sigs are UNEXPLAINED; the 0-entry manifest gap is the strongest evidence and the rebuild explanation is weakened. Acceptance: 7 verdicts (valid / invalid / unexplained) with the manifest gap addressed in writing.")
add("Audit the signature manifest: reconcile manifest.jsonl entries against signed files on disk across full-send/",
    "Acceptance: counts both directions; every signed file has a manifest entry or is named in the audit output.")
add("Verify the proof-ledger production chain end-to-end and record envelope counts by tier",
    "Baseline class: 3,059 envelopes verified True post-recovery (667 signed/authentic vs 338 unsigned integrity-only in the wave-1 sample). Acceptance: verify returns True on the current chain; signed vs integrity-only counts filed.")
add("Close XCHECK-MALFORMED (LOW, still OPEN): harden compute/router.py feasible_sources parsing to fail closed",
    "Held since redteam-5 pending the burn gemini wiring settling. Acceptance: malformed-input probe passes fail-closed and a falsification entry is filed FIXED.")
add("Adjudicate the LEDGER-FLOAT-1 residual: repr-form user strings byte-identical to encoded floats — accept or design the encode-side escape",
    "Wave-21 record: the residual is documented, no lane; the escape would change the chained wire format. Acceptance: the decision is recorded in an ADR-FLOAT-1 addendum with the wire-format impact stated.")
add("Sweep all ledger-*.jsonl for glued/malformed lines (the Nov 22 repair class) and file repairs",
    "Acceptance: per-file line counts + parse-failure count = 0, or each repair filed with before/after line hashes; 0 entries altered in content.")
add("Re-verify the leave-in-place decision for the spoofed test record at executions.jsonl:472 against the chain",
    "Redteam-3 contamination record: removing it would invalidate 21 chained records. Acceptance: chain verify returns True with the record present; the decision note re-filed.")
add("File falsification entries for the pt-db TruthStore struct-id defect + the Snowball persistence gap, or cite the existing entries",
    "Both defects have before-fix logs preserved (before-fix-roundtrip.log, before-snowball-roundtrip.log). Acceptance: entries present in falsification.jsonl citing those logs, or pointers to existing entries recorded.")

# ---------- I. STATUS / REGISTER / backup reconciliation (14) ----------
add("Reconcile REGISTER.md wave-1 rows (WO-01..WO-08) against their signed receipts on disk, sha by sha",
    "Acceptance: 8 rows checked; every sha256 cited in REGISTER.md matches the .sig-verified file, or the divergence is filed in REGISTER-RECONCILIATION style.")
add("Reconcile REGISTER.md wave-2 rows (WO-09..WO-23 + WO-ARTS) against their signed receipts on disk, sha by sha",
    "Acceptance: 15 rows checked; mismatches named per row; no state field changed without a cited receipt.")
add("Re-run the WO-09 Wreck governor spot-check independently (19/19 claimed)",
    "Acceptance: own-run counts match 19/19 or the divergence is filed in a REGISTER.md addendum.")
add("Re-run the WO-11 pt-contracts owner spot-check independently (21/21 claimed)",
    "Acceptance: own-run counts filed in projects/pt-crypto-infra/; divergence from 21/21 named if any.")
add("Refresh REGISTER.md's WO-20 four-state fields from the Krampus/CHIMNEY treatment evidence when it lands",
    "Current record: TEST-VERIFIED UNKNOWN (claimed, unproven). Acceptance: the field cites a treatment receipt path + sha256, or stays UNKNOWN — never promoted on a dispatch claim.")
add("Reconcile the Oct thesis STATUS.md against the Nov campaign: list which Oct lanes carry forward as queue items",
    "Acceptance: a carry-forward list filed under full-send/; 0 Oct lanes silently dropped (each is closed, carried, or named dead with a reason).")
add("Verify BACKUP-RECEIPT.md's three legs by re-reading one object per leg (R2 + Drive + GitHub monorepo)",
    "Acceptance: 3 probes with byte counts + sha256 matches recorded against the receipt's claims.")
add("Complete the GitHub monorepo leg: push the remaining campaign trees into mfspxz/lucidota-workspace-mirror under the snapshot caps",
    "Zack's Nov 23 05:13 order: the monorepo carries the code itself; snapshot rules <=2,000 files / <=16 MiB UTF-8 text per push_files call. Acceptance: per-tree snapshot receipts filed and the mirror HEAD recorded.",
    status="SPECIFIED")
add("Verify the ledger split-push in the mirror: concatenated parts' sha256 equals the live ledger source sha256 at push time",
    "Zack's Nov 23 05:33 correction: the ledger is NOT excluded — it is split under the cap and pushed (2-part concat proof is the precedent). Acceptance: hash equality shown in the backup receipt addendum.")
add("Reconcile DATA-MAP-2026-11-23 ONLY-HERE trees against campaign projects: name every campaign tree's backup state",
    "Acceptance: per-project table with backup state in {Drive, R2, git, none}; every 'none' becomes a queued backup item.")
add("Re-disposition the 115 PARTIAL rows of wo-200/DISPOSITIONS.md after today's lanes land",
    "Dispositions at binding: CLOSED-BY 1 / READY 2 / PARTIAL 115 / BLOCKED 82 (ledger 17770). Acceptance: DISPOSITIONS.md counts updated; the PARTIAL count reduced or every survivor named with its remaining gap.",
    owner="recovery chat a9484 (WO-200 owner) + full-send campaign (recovery chat a9484)")
add("Re-disposition the 82 BLOCKED rows of wo-200/DISPOSITIONS.md against current gates",
    "Acceptance: per-row gate re-check recorded; unblocked rows moved to READY with the unblocking evidence cited.",
    owner="recovery chat a9484 (WO-200 owner) + full-send campaign (recovery chat a9484)")
add("Sign and ledger the campaign STATUS reconciliation pass (this I-group) as one receipt",
    "Acceptance: a signed receipt file under full-send/ with its sha256 recorded + its ledger seq cited in a REGISTER.md addendum; wsign verify passes on the file.")
add("Sync the Notion Factory Board Full-Send Campaign row statuses from the reconciled REGISTER (no state past evidence)",
    "Acceptance: a board query shows the 12 register rows' statuses matching REGISTER.md states 1:1 after the sync.")

# ---------- J. Verify ladders for treated-but-unboarded projects (12) ----------
add("Test-verify Chainstay's canonical app against the recovered 8-table schema fixtures (30/30 baseline)",
    "WO-04 record: originals LOST-proven; canonical app restores the exact 8-table schema; owner re-run was 30/30. Acceptance: own-run counts >=30/0 in the campaign copy.")
add("Prove Chainstay's July manual row fidelity: replay the hydrated manual's live rows through the app and diff",
    "The July hydrated manual carries the full schema + live rows + WO #4 andon record. Acceptance: row-level diff = 0, or each divergence filed in projects/chainstay/.")
add("Re-run pt-coin's fidelity + suite check in the preserved tree (12/12 fidelity, 82/82 suite baselines)",
    "WO-06 record: pt-coin 82/0 + pt-cmek 3/3, coordinator re-run, tree preserved as-found at commit 6752eaf. Acceptance: own-run counts match both baselines.")
add("Run pt-ledger's ledger_proof example and match the Merkle root a494249a against PROOF-ledger.txt",
    "WO-08 record: pt-ledger/app 109/0 (pt-core 88, pt-ledger 20, doc 1) + decent/app 57/0. Acceptance: the example prints ALL PROOFS PASS and the root equals the historical root prefix a494249a.")
add("Re-run DeCENT's closure suites in the treated app copy (pt-decent 33/33 + pt-percyphon 24/24)",
    "CRYPTO-CLOSURE baseline: workspace 57/0 under the coordinator's own cargo test -j 1. Acceptance: own-run counts match 33 + 24 with 0 failures.")
add("Neutralize the .backup-stage pre-fix DeCENT landmine: mark both monorepo mirror copies PRE-FIX and exclude them from build paths",
    "Proven landmine: the .backup-stage mirrors carry the forgeable seal (K = SHA256(pubkey)). Acceptance: marker files present in both copies; a build pointed at a mirror path fails closed or warns; a FIX-REPORT addendum filed.")
add("Re-run Percyphon's 49/49 suite three consecutive times for race stability (post test-lock fix)",
    "WO-07 fix: per-invocation AtomicU64 DB path suffix ended the redb 'Database already open' race. Acceptance: 3 consecutive runs at 49/0 (lib 43 + percy-mcp 6).")
add("Characterize regulator-router from its tree.json + sources into a full WHAT-IT-IS (only a signed stub exists)",
    "Acceptance: projects/regulator-router/WHAT-IT-IS.md names the purpose, inputs, outputs, and dependencies from cited code spans.")
add("Build + test the regulator-router app tree and record its first suite counts",
    "Acceptance: cargo test output filed in projects/regulator-router/; its four-state updated from the run.")
add("Run pt-core-family's app suites and record per-crate counts (WHAT-IT-IS exists; no treatment on record)",
    "Acceptance: per-crate pass/fail table filed in projects/pt-core-family/.")
add("File the main-track reconciliation call closing TriPartoken formally in REGISTER.md (GO-50 tool term, no code)",
    "WO-12: single occurrence in the whole pack (go-ontology lib.rs span 356) — a tokenization vocabulary, not a crate or product. Acceptance: the closure line in REGISTER.md cites SEEK-REPORT sha256 075f2776.")
add("Verify the BriteIdeas reconstruction against WHAT-IT-IS claims: run its 1 unit + 8 integration suites and file a claim-by-claim table",
    "WO-02 record: 1 unit + 8/8 integration, owner re-run. Acceptance: counts match and every WHAT-IT-IS claim is marked proven / disproven / unknown in projects/briteideas/.")

# ---------- K. Workflow Wizard build-out (8) ----------
add("Specify the conversational-orchestration Wizard build from Zack's Nov 23 intent record (WIZARD-INTENT.md) as a SPEC with acceptance tests",
    "Intent (his words in substance): no n8n, no repeating himself — ETL ingests, then search/steps/handoffs chain by conversation, SurrealDB holding job state. Acceptance: the SPEC names the ingest -> search -> handoff chain + the job-state schema; every requirement carries a test sketch.",
    status="SPECIFIED")
add("Extend the wizard crate's job-state store with the SurrealDB-shaped persistence the SPEC requires",
    "Current crate: wizard (1,844 LOC), SQLite WAL store, kill-and-resume proven vs the real binary. Acceptance: the kill-and-resume proof re-runs green against the new store shape.")
add("Add a search step-provider to the wizard crate (hypertimeline FTS5 query as a chain step)",
    "Acceptance: a 2-step chain (ingest -> search) runs end-to-end against the real hypertimeline index with per-step receipts.")
add("Add a handoff step-provider to the wizard crate that writes a lane brief from a chain step's output",
    "Acceptance: the generated brief passes brief-lint.sh with 0 violations.")
add("Prove say-it-once in the wizard crate: define a workflow once, re-run it by name in a fresh process",
    "Acceptance: the run log shows 2 distinct processes (define + re-run), the second executing with no re-definition, and the job state read back from the store with its record count.")
add("Run the wizard crate's full suite after the step-provider extensions (9/9 baseline)",
    "Acceptance: cargo test totals >=9/0 including new tests per provider.")
add("Wire Workflow Workshop as a wizard step-provider with its 7/7 validator as the acceptance gate",
    "Workshop record: 6 workflows generated, validator 7/7 CLEAN, dedupe + file-fallback registration proven; DB leg unproven (no Postgres on VM). Acceptance: a workshop-generated workflow executes through the wizard chain with the validator at 7/7 CLEAN on the run output.")
add("Record the Wizard's four-state honestly in REGISTER.md (SPECIFIED by intent / IMPLEMENTED partial / OPERATIONALLY no)",
    "Acceptance: the REGISTER line cites WIZARD-INTENT.md sha256 d6c1b139 and the wizard crate receipt sha 0ded9662.")

# ---------- L. SOTA / differential checks (13) ----------
add("Probe pt-contracts' OP_CHECK_MULTISIG path with a 2-of-3 fixture set and record accept/reject per combination",
    "Companion to the kernel_signature_valid defect (SEEK-REPORT:51-52). Acceptance: 4 combination outcomes filed in projects/pt-crypto-infra/; any accept-on-invalid named as a defect.")
add("Cross-check the campaign's signed receipts against the proof-ledger manifest key id d452a6b7bdefd1ac and name any foreign-key signatures",
    "Acceptance: per-project verified counts; any receipt signed under a different key id named with its path.")
add("Benchmark pt-ledger Merkle proof verification at 10k-entry scale against PROOF-ledger.txt's historical root",
    "Acceptance: timing + entry count filed in projects/pt-ledger/; no performance claim past the measured numbers.")
add("Compare the DeCENT seal closure against the SOTA session-attestation pattern and file the delta note",
    "Closure determination on record: PRIVATE-HOLDER verification, not public verifiability. Acceptance: the note names 3 concrete deltas vs the SOTA pattern or 0, each with a citation.")
add("Audit wreck's ranges_overlap textual-conflict classification against the R-WK-05 lifecycle test set (UF-016)",
    "Acceptance: the lifecycle tests run in the wreck tree; a drift-vs-defect verdict recorded per failing test in projects/wreck/FIX-REPORT.md addendum.")
add("Build wreck's canon court binary from the court v2 integration and run its e2e (13/13 baseline)",
    "Oct record: canon-wave-2 court v2 e2e 13/13 green, verdicts fail closed to UNKNOWN. Acceptance: the binary builds from the current tree and e2e counts match or the divergence is filed.")
add("Adjudicate wreck governor_tests 12/19: classify each of the 7 failures as drift vs defect",
    "Acceptance: a per-test verdict table filed in projects/wreck/FIX-REPORT.md addendum; defects converted to fix items.")
add("Run the ODIN atlas HTTP query surface against all 5 layers and record per-layer response hashes",
    "Acceptance: 5 layer responses hashed and matched against the app/data/layers.json registry entries.")
add("Probe the Krampus Express 144-scraper live-verification claim by re-running 10 sampled scrapers",
    "Oct record: 144 scrapers live-verified, 32/32 tests. Acceptance: 10/10 sampled scrapers return live results, or each failure named with its error text.")
add("Re-verify the Exchange res_scraper registration (krx-20) with a live health + resources probe",
    "Wave-26 record: res_scraper/krampus-express registered, evidence_state=DISCOVERED (a listing, never capacity). Acceptance: /v1/health returns 200 with the version recorded; the registration state stays DISCOVERED unless evidence promotes it.")
add("Probe the Fourthwheel server path post-Exchange-flip: an unauthenticated POST returns 401 fail-closed",
    "Acceptance: probe status codes filed in projects/fourthwheel/ (401 expected unauthenticated; the authenticated leg stays gated on HEARTBEAT_SECRET).")
add("Re-execute 10 of Safe-Free's 150 final-gate task checks as a programme sample",
    "WO-22 record: 150/150 + final gate passed (ledger 16463), R2 completion backup cryptcheck 255/255. Acceptance: 10/10 sampled checks pass, or failures filed; the programme state changes only on evidence.",
    owner="recovery chat a9484 (Safe-Free programme owner) + full-send campaign (recovery chat a9484)")
add("Verify the Arts & Crafts compile-time manifest JSONs load in psw-workbench at runtime, not only at compile time",
    "WO-ARTS record: the completed layout restored the compile-time manifest JSONs the seek snapshot missed. Acceptance: a runtime load probe output filed per manifest JSON in projects/arts-crafts/.")

# ---------- M. Campaign ops hardening (10) ----------
add("Write the per-project completion-record template (10-state ladder fields) next to LANE-BRIEF-TEMPLATE.md",
    "Directive section 7 ladder: DISCOVERED / SPECIFIED / IMPLEMENTED / BUILD-VERIFIED / TEST-VERIFIED / INTEGRATION-VERIFIED / SECURITY-VERIFIED / PERFORMANCE-VERIFIED / OPERATIONALLY-VERIFIED / COMPLETE. Acceptance: the template file carries all 10 ladder fields and one filled example (pt-oracle) validates field-by-field against its receipts.",
    status="SPECIFIED")
add("Backfill completion records for the 12 boarded campaign projects from their receipts",
    "Acceptance: 12 records; every state backed by a receipt path; nothing promoted past evidence.")
add("Backfill completion records for the 12 unboarded campaign projects (decent, go-ontology, pt-core-family, pt-db-absurd, regulator-router, workflow-wizard + 6 more)",
    "Acceptance: 12 records; UNKNOWN used wherever receipts are absent.")
add("Add a STATUS.md row-discipline check: every wave row names lane, evidence path, and state",
    "Acceptance: the checker script's output over STATUS.md names every row missing a field; the count filed.")
add("Reconcile the Oct thesis claims matrix (24 claims, STATUS-MATRIX) against current states",
    "Thesis-proof-pack record: 24 claims with LEDGER PRINT statuses + artifact citations; governor claim already flipped ESTABLISHED -> NOT_ESTABLISHED once. Acceptance: 24 claims re-stated with today's evidence or marked stale with a reason.")
add("Sweep compute/ for sibling bare-KeyError paths on unregistered sources (IV-UNREG-SRC-1 class)",
    "IV-UNREG-SRC-1 was fixed at bf3cf64 (router.py:797). Acceptance: grep + probe results filed; any sibling hit gets a falsification entry.")
add("Regenerate the governor benchmark on the settled compute tree and file the staleness delta",
    "BENCH-STALE-2 precedent: bench_results.json regenerated 22:23:47Z after 2b697dc. Acceptance: a new timestamped bench file + the delta vs the prior filed.")
add("Run the fresh 11-gate governor verifier on the settled tree (queued since wave-13)",
    "Last full verdict: ESTABLISHED 11/11 MEASURED at 3a122b9 with 4 hand adjudications. Acceptance: a verdict file with per-gate adjudications; NOT_ESTABLISHED is an acceptable result if that is what the gates return.")
add("Pin the cjson differential test in CI for proof-ledger (wave-21 option C decision) and commit the ADR",
    "Driver decision on record: option C (pin differential in CI), shared crate deferred. Acceptance: CI config runs the differential and the ADR is committed with the decision recorded (it is still uncommitted).")
add("Sweep ~/workspace/bin for remaining unversioned safety-critical tooling (post secret-scrub closure)",
    "Wave-25 closed the secret-scrub gap (commit 12b2286). Acceptance: a per-file versioned/unversioned table; every safety-critical file committed.")

# ---------- N. Second-cycle operational ladders (13) ----------
add("Resolve the Diogenes GitHub canonical-copy gap: push the canonical tree to mfspxz via the GitHub MCP or re-state the gap with the push error",
    "WO-01 gap on record: GitHub canonical copy unresolved. Acceptance: the repo exists under mfspxz with HEAD matching fa7a51c4-class state, or the gap is re-stated with the verbatim error.")
add("Build the BriteIdeas Flutter client (client-flutter/) and record its first compile evidence",
    "The reconstruction ships a Flutter client that has no build evidence on record. Acceptance: build output filed in projects/briteideas/ with the SDK version + error count (0 target).")
add("Extract Chainstay's 8-table schema as a versioned organelle contract file",
    "Acceptance: the contract file names all 8 tables + keys; the canonical app validates against it in a test run.")
add("Record the DeCENT seal-verification JNI export decision (holder-only by design — record, do not build)",
    "CRYPTO-CLOSURE finding: five JNI exports exist and there is NO seal-verification export, as found and still — consistent with the PRIVATE-HOLDER determination. Acceptance: the decision note is filed in an addendum citing the closure determination; no export added.")
add("Record the pt-truecrypto canonical-track decision (Zack's call) in REGISTER.md or name the gate",
    "WO-06 record: the canonical track for the 12 draft crates is an operator decision. Acceptance: exactly 1 decision line covering all 12 crates is in REGISTER.md, or the row records the gate as Zack's decision with no lane improvisation.",
    owner=ZACK)
add("Run wreck's full suite in the campaign copy and file the counts (123 Rust + 81 JS baselines)",
    "WO-09 record: 123 Rust + 81 node tests lane-run; governor 19/19 owner spot-check. Acceptance: own-run totals filed in projects/wreck/; divergences named per suite.")
add("Disposition PALANTOUR's shambhala_review orphan crates: per-crate keep / merge / retire table, none merged silently",
    "Acceptance: a per-crate disposition table in projects/palantour/; every merge cites its evidence.")
add("Register the CHIMNEY ETL as an Exchange resource via the register_exchange.py pattern (krx-20 precedent)",
    "Acceptance: the registration probe shows the CHIMNEY resource listed at evidence_state=DISCOVERED; no promotion past the listing.")
add("Execute W21-T2: stand up a local Postgres and run the ABSURD polycareer pipeline's DB leg end-to-end",
    "W21-T2 verbatim remainder: the 5-worker, 3,780-line pipeline's Postgres leg is unproven on this VM (no Postgres/psycopg). Acceptance: the pipeline completes one cycle with row counts filed, or the exact missing dependency named.")
add("Execute W21-T3: reconcile the Indy_Reads role-mode enumeration drift (12/11/11/15) to one enumeration",
    "W21-T3 verbatim remainder. Acceptance: a single count with the per-surface diff explained in projects/indy-reads/.")
add("Execute W21-T4: close the Indy_Reads MCP doc drift (docs say 12 tools, live serves 14)",
    "W21-T4 verbatim remainder. Acceptance: doc-vs-live tool diff = 0, proven by a tools/list probe against the live MCP surface.")
add("Execute W21-T5: regenerate the Indy_Reads GitHub bundle from canonical @ 62acec3 and record its hash",
    "W21-T5 verbatim remainder (bundle staleness). Acceptance: the bundle regenerated; its sha256 recorded in projects/indy-reads/.")
add("Execute W21-T6: probe the Indy_Reads server/MCP turn path with one governed turn and verify its receipt chain",
    "W21-T6 verbatim remainder: demo-UI serving is bounded evidence only; the turn path is unprobed. Acceptance: one governed turn completes and its receipt chain hash-verifies; the OPERATIONALLY field moves only if the probe warrants it.")

# ---------- O. Organelle harvest verification + composition (12) ----------
add("Verify ORGANELLE-HARVEST-1.md's harvested units against their source commits (sha match per unit)",
    "Acceptance: a per-unit match/mismatch table filed; every mismatch named with both shas.")
add("Verify ORGANELLE-HARVEST-2.md's harvested units against their source commits (sha match per unit)",
    "Acceptance: a per-unit match/mismatch table filed; every mismatch named with both shas.")
add("Run each harvested organelle's own test suite in isolation (independent build + test, directive section 3.5)",
    "Acceptance: per-organelle counts filed; any organelle that cannot build standalone is named.")
add("Write the missing contract docs for harvested organelles lacking one (inputs / outputs / error semantics)",
    "Directive section 3: every organelle carries a stable documented contract. Acceptance: contract-doc coverage reaches 100% of the harvested set, counted.")
add("Map the 24 campaign projects to their organelles: one composition map per project, gaps named as missing capabilities",
    "Directive section 5. Acceptance: 24 composition maps; every gap names the missing capability in one line.")
add("Extract Fourthwheel battery-truth as a named organelle (second consumer: Tricycle GIS) per its ORGANELLE-MAP recommendation",
    "Acceptance: the organelle crate exists in the organelles tree and its 7/7 suite runs green in isolation.",
    status="SPECIFIED")
add("Specify the Shift Scheduler optimizer organelle candidate: reconstruction least-loaded vs recovered greedy, one comparison fixture",
    "The WO-03 correction disproved the 'constant stub' framing for the real optimizer. Acceptance: the candidate spec names both algorithms + a shared fixture, and the fixture's run log shows both implementations executing (2 runs).")
add("Consolidate the duplicate pt-percyphon implementations into one canonical organelle, the other copy marked derivative with a pointer file",
    "Executes the C-group reconciliation. Acceptance: one canonical path stated; the derivative copy carries a pointer file; both suites still green (49/49 + 24/24 baselines).")
add("Register the campaign's finished organelles in the capability registry with honest states (advertised / installed / reachable / proven)",
    "Acceptance: a registry query lists each organelle with a state at or below its evidence; 0 states above proven-without-receipt.")
add("Prove one end-to-end composition: build the wizard crate against >=2 harvested organelles",
    "Acceptance: the build is green and the composition is recorded in the wizard receipt addendum.")
add("Sweep campaign projects for duplicated functionality the harvest should consolidate (uuid one-liner class)",
    "Wave-2 boarded the krampus-express uuid js one-liner as the type specimen. Acceptance: a per-duplicate disposition (consolidate / keep-specialized) filed for every hit.")
add("File 10-state completion records for every organelle in ORGANELLE-HARVEST-1/2",
    "Acceptance: record count == harvested unit count across both harvest files; no state past its evidence.")

# ---------- Gate + write ----------
rows = []
for i, it in enumerate(ITEMS, 1):
    rows.append({"Title": it["Title"], "ID": f"FSX-{i:03d}", "Project": PROJ,
                 "Status": it["Status"], "Owner": it["Owner"],
                 "Evidence": it["Evidence"], "Source": SRC})

existing = []
for fn in ("rows_abf.jsonl", "rows_cdeg.jsonl"):
    for line in open(f"/home/hatch/workspace/notion-board/extract/{fn}"):
        r = json.loads(line)
        if r.get("Project") == PROJ:
            existing.append(r)
assert len(existing) == 12, f"existing campaign rows = {len(existing)}, expected 12"

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

ext_titles = {norm(r["Title"]) for r in existing}
seen = {}
verbs = set()
for r in rows:
    n = norm(r["Title"])
    assert n not in ext_titles, f"DUP vs existing: {r['Title']}"
    assert n not in seen, f"DUP within set: {r['Title']} vs {seen.get(n)}"
    seen[n] = r["ID"]
    first = r["Title"].split()[0].lower()
    verbs.add(first)
    assert r["Status"] in ("SPECIFIED", "QUEUED"), r
    assert "Acceptance:" in r["Evidence"], f"no acceptance: {r['ID']}"
    tail = r["Evidence"].split("Acceptance:", 1)[1]
    assert re.search(r"\d|sha256|hash|probe|test|count|exit|diff|pass|green|verif|coverage|denominator|build|error|table|filed|recorded|listed|output|log|matrix|present|shown", tail, re.I), f"acceptance not checkable: {r['ID']}"
ids = [r["ID"] for r in rows]
assert ids == [f"FSX-{i:03d}" for i in range(1, len(rows) + 1)], "ID sequence broken"
print(f"items={len(rows)} existing={len(existing)} total={len(rows)+len(existing)}")
print(f"statuses: SPECIFIED={sum(1 for r in rows if r['Status']=='SPECIFIED')} QUEUED={sum(1 for r in rows if r['Status']=='QUEUED')}")
print(f"distinct first words ({len(verbs)}): {sorted(verbs)}")
assert len(rows) == 188, f"expected 188 items, got {len(rows)}"
with open("/home/hatch/workspace/notion-board/extract/rows_fsx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("WROTE rows_fsx.jsonl")
