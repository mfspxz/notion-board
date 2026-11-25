#!/usr/bin/env python3
"""Author FWX expansion rows (Fourthwheel 2 -> 200). Wave 20.
Gate: unique IDs FWX-001..198, no normalized-title dup vs WO-14/GPS-PRODUCER or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-FOURTHWHEEL.md found-state (WO-14 SEEK-REPORT, goal GOAL.md,
FOURTHWHEEL-ALIGNMENT-2026-11-20, organelle law, Launchpad draft v1, EXPANSION-C2)."""
import json, re, sys

PROJ = "Fourthwheel"
SRC = "Expansion Wave 20"
OWN_F = "Fourthwheel track (main chat)"
OWN_M = "main chat"
OWN_R = "drive-restoration programme (recovery chat)"
OWN_Z = "Zack (secret entry)"

EXISTING_TITLES = [
    "Fourthwheel — partial test-verify",
    "GPS producer — HEARTBEAT_SECRET entry (Fourthwheel uplink)",
]

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

SEEK = "WO-14 SEEK-REPORT (~/workspace/full-send/projects/fourthwheel/SEEK-REPORT.md, signed 2026-11-23)"
GOAL = "goal GOAL.md (goal_d440634048d2)"
ALIGN = "FOURTHWHEEL-ALIGNMENT-2026-11-20.md"
LAW = "the organelle law (FOURTHWHEEL-ORGANELLES-STUPID-SIMPLE)"

# ---- Theme A: Record & referent integrity (10) ----
A = OWN_M
add("SPECIFIED", A, "Define the Fourthwheel evidence standard: no app fact boards above UNKNOWN without a named primary source",
    f"Primary sources: {SEEK}, {GOAL}, {ALIGN}, {LAW}, ledger entries. Acceptance: the standard names the source classes and ternary labels (proven/claimed/unknown); zero FWX items assert a capability or test count the record does not carry.")
add("QUEUED", A, "Compile the Fourthwheel mention census across ledger, memory, workspace, Drive inventory and hypertimeline with per-source hit counts",
    "Baseline from WO-14 §1: hypertimeline FTS 'fourthwheel' = 0 hits (control 'shambhala' = 138, so the index answers), 'ponytrack' = 20, 'ctcc' = 203; Drive name-field = 0 hits for both spellings. Acceptance: the census table reconciles with re-run searches; any new source becomes a row, not a silent absorption.")
add("QUEUED", A, "Record the referent separation: the Fourthwheel app, the PonyTrack predecessor, the heartbeat-v1 APK and VanCan are four distinct records",
    "Fourthwheel app = ~/workspace/fourthwheel (sources byte-identical to ponytrack-android); heartbeat-v1.apk (729,515 B, ~/workspace/apk-build) is a separate minimal edge-heartbeat artifact; VanCan is a separate app under the locked Nov 20 separation rule. Acceptance: the record names each with path and owner; zero FWX items cite heartbeat-v1.apk or VanCan as Fourthwheel app evidence.")
add("QUEUED", A, "Verify the app-source identity claim: fourthwheel/app/src byte-identical to ponytrack-android/app/src",
    f"{SEEK} §2 records diff -rq with no differences (2,023 LOC across 11 files, package com.ponytrack.app). Acceptance: a re-run diff reports 0 differing files, or every difference is listed with its path.")
add("QUEUED", A, "Record the name-fork state: Fourthwheel in all docs, Forthwheel in Zack's Nov 20 naming, package com.ponytrack.app unchanged until he picks",
    f"{GOAL} constraints + {ALIGN} §4: the fork is UNDECIDED and spreads through code/docs/Matrix IDs if left. Acceptance: the record cites both usages and carries the pick as a Zack decision (FWX-196); zero FWX items rename anything.")
add("SPECIFIED", A, "Define the FWX four-state reporting rule: SPECIFIED, IMPLEMENTED, TEST-VERIFIED and OPERATIONALLY VERIFIED stay separate on every Fourthwheel status claim",
    f"{SEEK} keeps the four states separate throughout; its roll-up is OPERATIONALLY VERIFIED count 0 for WO-14. Acceptance: the rule states a local test pass is not operational closure, and the WO-14 roll-up is cited as the baseline every FWX roll-up compares against.")
add("QUEUED", A, "Inventory every Fourthwheel artifact on disk with path, byte size and sha256 in a signed artifact manifest",
    "Known set: fourthwheel-v1.apk (8,452,375 B, sha256 5e77c9fa23dcbeb0…, built 2026-11-20 22:49), ponytrack-v1.apk (8,419,607 B, Oct 9), heartbeat-v1.apk (729,515 B), the two app trees, rust/ponytrack-jni, rust/battery-truth, build-tools/. Acceptance: the manifest covers all three APKs plus both trees and both crates, every entry hash-verified at writing.")
add("QUEUED", A, "Record the privacy classification of the Fourthwheel surface from the 2026-10-06 privacy directive",
    "Everything tricycles is PRIVATE, fail-closed, access Zackary + Lucidota only; the ODIN console is secret-gated per the same directive. Acceptance: the record cites the directive and the GPS-PRODUCER row's evidence; zero FWX items propose a public surface.")
add("QUEUED", A, "Reconcile the two ctcc-router locations: Worker source in tentacle-corp/infra versus the ctcc-router doc-stub directory",
    f"{SEEK} §2: worker.js (1,287 lines) lives in ~/workspace/tentacle-corp/infra/worker/; ~/workspace/ctcc-router/ contains only PHONE-SETUP.md. Acceptance: the record states both facts with file listings; neither directory is deleted or treated as the other's duplicate.")
add("QUEUED", A, "Record the VanCan separation rule as a Fourthwheel boundary: separate apps, infra-level tie-ins only",
    f"{GOAL} locked rule (Nov 20): no cans in Fourthwheel, no rides in VanCan; allowed tie-ins are shared ledger, shared signing, shared organelle-law patterns. Acceptance: the record quotes the rule; zero FWX items specify a feature-level VanCan tie-in, and any future one names the required explicit override.")

# ---- Theme B: June–September restore verification, per month (28) ----
B = OWN_R
add("QUEUED", B, "Compile the June 2026 claim census from the recovery dossier and the PONYBOY RECOVERY LEDGER with per-claim ternary tags",
    "Sources: ~/workspace/recovery/technical-dev-world-dossier-2026-10-06.md and recovery-ledger.md (artifact table, FACT/RECONSTRUCTION/MEMORY labels). Acceptance: every June-dated claim sentence carries proven/claimed/unknown plus a source pointer; untagged claims number 0.")
add("QUEUED", B, "Verify the June 2026 artifact set against the diogenes git history with a commit-range coverage count",
    "Recovery ledger: diogenes repo, May 14–Jun 6 2026, 70 commits, 4,750 paths, 214 MB, full clone held. Acceptance: the census names the commit range and reconciles the path count against the clone; discrepancies are listed, never rounded.")
add("QUEUED", B, "Verify the GOAL_LOG temporal spine for June 2026: count the June handoffs inside the claimed 612",
    "Recovery ledger: GOAL_LOG holds 612 handoffs, May 29–Jun 6, the temporal spine of the lost period. Acceptance: the June handoff count is extracted and recorded; gaps in the date sequence are listed by day.")
add("QUEUED", B, "Record the June 2026 restore verdict per artifact class (code, docs, data) with recoverability grades",
    "Grades follow the recovery ledger's own scheme (High/Medium/Low/Unknown). Acceptance: the verdict table matches the ledger's FACT/RECONSTRUCTION/MEMORY labels or names each deviation with evidence.")
add("QUEUED", B, "Compile the July 2026 claim census from the recovery dossier and recovery ledger with per-claim ternary tags",
    "Known July anchor: mneme (Rust metacognitive agent), GitHub mfspx/mneme, Jul 5, 4 commits, graded FACT/High in the recovery ledger. Acceptance: every July-dated claim carries a ternary tag and source pointer; untagged claims number 0.")
add("QUEUED", B, "Verify the July 2026 artifact set: mneme repo history plus a July-dated Drive file census by name field",
    "Drive inventory = 97,106 files (master inventory). Acceptance: the mneme history (4 commits, Jul 5) is confirmed against the repo, and the July Drive count is recorded with its query — stated even if the count is 0.")
add("QUEUED", B, "Audit the July 2026 transcript evidence: search the Sept 13 ChatGPT export dump for July sessions with hit counts",
    f"{ALIGN} §1: the Sept 13 Drive cluster is a ChatGPT conversation export dump — transcript evidence for the rebuild programme, not bytes to restore. Acceptance: search coverage is stated (dump file count plus query terms); every hit is labelled transcript evidence, never code.")
add("QUEUED", B, "Record the July 2026 restore verdict per artifact class (code, docs, data) with recoverability grades",
    "Same scheme as the June verdict (FWX-014). Acceptance: the verdict table cites the July census and audit items; any class with no surviving artifact is graded lost-by-evidence, not assumed.")
add("QUEUED", B, "Compile the August 2026 claim census from the recovery dossier and recovery ledger with per-claim ternary tags",
    "Known August anchors: cute-city worker modified Aug 18 (recovery ledger, FACT). The saltspring-slasher-2026 Worker (deployed 2026-08-19) belongs to the Salt Spring Slasher board and is excluded here with the reason stated. Acceptance: every August claim is tagged; cross-board exclusions are named, not silently dropped.")
add("QUEUED", B, "Verify the August 2026 artifact set against deploy records and workspace trees with per-artifact receipts",
    "Acceptance: each August claim carries a deploy record, a file hash, or an UNKNOWN tag; the count of claims in each of the three classes is recorded.")
add("QUEUED", B, "Audit the August 2026 Drive census: count files created or modified in August 2026 in the 97,106-file inventory",
    "Acceptance: the count and the exact query are recorded together; the name-field limits of the inventory are stated on the result.")
add("QUEUED", B, "Record the August 2026 restore verdict per artifact class (code, docs, data) with recoverability grades",
    "Same scheme as the June verdict (FWX-014). Acceptance: the verdict cites the August census items; transcript-only survival is graded as evidence, not restoration.")
add("QUEUED", B, "Compile the September 2026 claim census from the recovery dossier and recovery ledger with per-claim ternary tags",
    "Known September anchors: the Sept 13 ChatGPT export dump; the GO-50 ontology claimed Sep–Oct with zero hits in full history content (recovery ledger: MEMORY, no artifact). Acceptance: every September claim is tagged; the GO-50 claim is carried as claimed, not fact.")
add("QUEUED", B, "Verify the September 2026 artifact set: inventory the Sept 13 ChatGPT export dump by file count and session count",
    "Acceptance: the inventory records file count, session count and a hash per dump file; the dump is labelled the month's primary surviving artifact only if the counts support it.")
add("QUEUED", B, "Audit the GO-50 ontology claim to a verdict: repeat the full-history content search with coverage numbers",
    "Recovery ledger: GO-50 claimed Sep–Oct, none — zero hits in full history content; GO-25 (May 29, locked) is FACT by contrast. Acceptance: the search covers the diogenes full history plus the dossier corpus with counts per surface; the verdict stays unknown unless an artifact is produced.")
add("QUEUED", B, "Record the September 2026 restore verdict per artifact class (code, docs, data) with recoverability grades",
    "Same scheme as the June verdict (FWX-014). Acceptance: the verdict cites the September census and the GO-50 audit; no September code is graded restored on transcript evidence alone.")
add("QUEUED", B, "Reconcile the PONYBOY RECOVERY LEDGER artifact table against the current estate: re-probe every row at its recorded path",
    "The ledger is a living table (updated 2026-10-06) of artifacts with source, date, evidence, status and recoverability. Acceptance: probed rows equal table rows; each row's status is confirmed, superseded or marked stale with the probe evidence.")
add("QUEUED", B, "Re-verify the Shambhala merge state in restored/shambhala: MANIFEST entry count versus tree file count, signatures checked",
    "Merge record (GOAL.md): 28 crates merged Nov 20 ~18:35 CST, MANIFEST 462 lines sha 348725b5…, MERGE-REPORT sha 3b9f5410…, both sigs verify. Acceptance: manifest entries and tree files reconcile exactly and both signatures verify with pl wsign. Scope: merge-state verification only — Shambhala feature completion is CuteCity C2's track (wave 19).")
add("QUEUED", B, "Re-run the restored Shambhala test suite and record the count against the merge baseline of 75 suites, 714 passed, 0 failed, 4 ignored",
    "Baseline from the coordinator-verified merge (GOAL.md, 2026-11-20). Acceptance: the dated cargo result is recorded; any delta from 714/0 is itemized per suite. Scope: restore verification of the merge receipt, not C2 feature work.")
add("QUEUED", B, "Hunt the missing ui-dashboard crate across Drive, GitHub and workspace with per-surface coverage numbers",
    f"Post-merge missing list ({GOAL}): ui-dashboard, pt-coin, go-ontology, GeoJSON data (4.2 MB), ModelConfig endpoints. Acceptance: hit counts are recorded per surface with queries; an absence claim carries its coverage, per the search protocol — exhaustion is the stopping rule.")
add("QUEUED", B, "Hunt the missing pt-coin crate across Drive, GitHub and workspace with per-surface coverage numbers",
    "Five crates sit excluded in-tree on missing pt-coin plus go-ontology (GOAL.md merge record). Acceptance: per-surface hit counts with queries; a located artifact is hashed before it counts as found.")
add("QUEUED", B, "Hunt the missing go-ontology crate across Drive, GitHub and workspace with per-surface coverage numbers",
    "Same exclusion pair as pt-coin (FWX-031). Acceptance: per-surface hit counts with queries; the GO-25 ontology (FACT, May 29) is not accepted as a substitute without a content match.")
add("QUEUED", B, "Hunt the missing Shambhala GeoJSON data (4.2 MB) by size-and-type census across Drive and the workspace",
    "Acceptance: candidate files are listed with byte sizes; a match requires content inspection of the GeoJSON structure, never size alone.")
add("QUEUED", B, "Record the ModelConfig endpoints gap: shambhala.toml endpoints UNKNOWN and the review zip's config.toml proven to be a Lucidota DSPy config",
    "GOAL.md merge record: the zip's config.toml is NOT shambhala values; shambhala.toml untouched; endpoints still unknown. Acceptance: the record cites the merge report; zero FWX items invent or guess an endpoint.")
add("QUEUED", B, "Close the ShiftScheduler question on the restore board: FOUND as the chainstay scheduler module, nothing to restore",
    f"{ALIGN} §1 + GOAL.md: scheduler.rs in ~/workspace/longtail/rust/chainstay, cargo test 35 passed / 0 failed (2026-11-20); the codename was forgotten, the code was not lost. Acceptance: the closure record cites both; any future scheduler work boards as Chainstay, not as restore.")
add("QUEUED", B, "Hunt the Fourthwheel scaffold zip to exhaustion across workspace, Drive name field and GitHub",
    f"{ALIGN} §1: full-tree find for both spellings plus all zips/APKs modified Nov 20 found nothing; the scaffold announcement ('Built. For real.') is unverified until the bytes land here. Acceptance: a coverage table per surface with queries; the announcement stays UNVERIFIED until a located zip is hashed and its claims checked.")
add("QUEUED", B, "Compile the June–September restore completeness table: claimed versus recovered versus reconstructed versus lost, per month, with counts",
    "Inputs: the four monthly verdicts (FWX-014/018/022/026) and the per-piece hunts (FWX-030..033). Acceptance: every cell of the 4×4 table traces to a census item; no cell is filled from memory.")
add("SPECIFIED", B, "Record the restore-verification boundary: forensic rebuild is the recovery path for what is LOST, and reconstruction never boards as restoration",
    f"{ALIGN} §1 states the rule for Shambhala; the spec source is the recovery dossier §SHAMBHALA (lines 204–280) plus the Sept 13 dump as transcript seed; the forensic brief sits with the lost-tech programme (wave 5). Acceptance: the record states the rule and cross-references the brief; zero FWX items relabel a reconstruction as a restore.")

# ---- Theme C: GPS loop & app verification (20) ----
C = OWN_F
add("QUEUED", C, "Re-run the zero-network proof on the current app source: grep for http, okhttp, retrofit, ktor, URLConnection, Socket, WebSocket and INTERNET with hit counts",
    f"{SEEK} §3.2 baseline: zero hits across Kotlin, XML and Rust. Acceptance: counts are recorded per pattern on the current tree; the baseline stands only if every count is still 0.")
add("QUEUED", C, "Re-dump the shipped APK's permissions with aapt2 and diff them against the source manifest's 8 permissions",
    f"{SEEK} §3.2: source manifest and shipped APK agree — 8 permissions, no INTERNET. Acceptance: the two lists match exactly or each delta is itemized; INTERNET is absent in both.")
add("QUEUED", C, "Re-measure the shipped APK's identity: byte size and sha256 against the WO-14 record",
    "Record: 8,452,375 B, sha256 5e77c9fa23dcbeb0…, built 2026-11-20 22:49, contains classes.dex + classes2.dex + lib/arm64-v8a/libponytrack.so, no assets/. Acceptance: size and hash match the record, or a differing binary is recorded as a new artifact — never silently substituted.")
add("QUEUED", C, "Audit TrackService.kt against its spec numbers line by line: DETECT 30s/20s, TRACK 5s/3s/4m, teleport guard 500m, accuracy gate",
    f"{SEEK} §3.1 read the 419-LOC service in full: START_STICKY foreground service, motion heuristic prompts but never auto-starts, points to local SQLite via PonyDb.insertPoint. Acceptance: each spec number is located in code with a line reference or flagged missing.")
add("QUEUED", C, "Build the first Kotlin unit-test tree for the GPS loop's mode-switch and motion-heuristic logic",
    f"{SEEK} §5 gap: no Android/Kotlin test tree exists on disk (app/src has only main/); the loop's Kotlin half is verified by reading, not by a suite. Acceptance: the new tests run green through the manual build chain and the test count is recorded.")
add("QUEUED", C, "Build a desktop replay harness that feeds recorded point fixtures through the leg-distance and accuracy-gate logic",
    "The Rust core exposes legDistanceM (haversine) and maxAccM via the JNI shim. Acceptance: fixture legs reproduce expected haversine distances within a stated tolerance, and the dropped-leg count matches the 500m teleport-guard rule.")
add("QUEUED", C, "Verify PonyDb's schema against every table the code writes: points, fares and the stats aggregation",
    f"{SEEK} §3.1/§3.6: insertPoint writes points; FareSheet writes fares (amount + tip + note + method string); PonyDb.stats aggregates per-ride totals. Acceptance: a schema dump reconciles with every insert call site; orphan columns are listed.")
add("QUEUED", C, "Audit the DETECT-mode motion heuristic against the code: over 3 m/s across 3 fixes prompts, and never auto-starts a ride",
    f"{SEEK} §3.1. Acceptance: the heuristic constants are located in code, and the never-auto-start rule is proven by a cited code path, not by the doc.")
add("QUEUED", C, "Verify the APK build chain end-to-end from a clean checkout: kotlinc, d8, aapt2, zipalign, apksigner",
    f"{SEEK} §2: the manual chain plus /home/hatch/android-sdk (build-tools 35.0.0, NDK) makes APK rebuilds possible on this VM. Acceptance: a rebuilt APK is produced and signed, and its permission dump equals the shipped APK's; any size delta is explained.")
add("QUEUED", C, "Record the build-chain constraint: the Gradle daemon is blocked by the sandbox and the manual chain is the proven path",
    f"{SEEK} §2. Acceptance: the record names the manual steps and the SDK location; zero FWX items assume Gradle works.")
add("QUEUED", C, "Inventory the app's 11 Kotlin files with per-file LOC and one-line roles reconciling to the 2,023 total",
    f"{SEEK} §2: 2,023 LOC across 11 files (TrackService.kt 419, FareSheet.kt 205 named). Acceptance: per-file counts sum to the recorded total or the delta is explained by a named change.")
add("QUEUED", C, "Audit the optional mic-recording and BLE crowd-count features in TrackService for permission and privacy posture",
    f"{SEEK} §3.1: both run optionally while rolling. Acceptance: each feature's permission and data path is recorded, and anything recording audio carries an explicit privacy verdict line under the tricycles-private directive.")
add("QUEUED", C, "Formalize the dogfood loop as a repeatable checklist: install, ride, export, verify, each step with an observable",
    "dogfood.sh is today a manual device loop; ledger records Fourthwheel dogfood #1 GREEN (2026-11-21). Acceptance: the checklist names an observable per step and enters the 2026-11-21 run as run 1 in the log format FWX-192 defines.")
add("QUEUED", C, "Run dogfood loop run 2 on the S23 with the current APK and record a ride locally end-to-end",
    "The S23 is the decided phone host (Nov 19). Acceptance: a ride exists in local SQLite with point count and accumulated distance, and the export file is hashed into the run log.")
add("QUEUED", C, "Verify the fare-totals path on a fixture ride: PonyDb.stats per-ride totals against the FareSheet entries that produced them",
    "Acceptance: totals reconcile to the cent on the fixture; any mismatch spawns a named defect item, not a rounding note.")
add("QUEUED", C, "Audit AtlasScreen.kt's claim boundary: Atlas v1 renders the City's 2003 pedicab routing rules as advisory blades, not a tile map",
    f"{SEEK} §3.7. Acceptance: the record states what the screen is and is not; zero FWX items cite AtlasScreen as map evidence (the map chain is Theme H).")
add("QUEUED", C, "Measure cold-start and GPS-lock behaviour of the shipped APK on the S23 against the organelle ship checklist",
    f"{LAW} ship checklist: S23 120fps map, under 1s cold start, no battery drain. Acceptance: measured numbers are recorded per checklist line with pass/fail stated — no rounding a miss into a pass.")
add("QUEUED", C, "Verify START_STICKY behaviour across a process kill mid-ride: service restarts and ride points reconcile",
    f"{SEEK} §3.1 specifies START_STICKY. Acceptance: the drill log shows the restart, and points recorded before and after the kill reconcile with no silent gap.")
add("QUEUED", C, "Compile the app verification roll-up in WO-14's four-state form with OPERATIONALLY VERIFIED still 0",
    "Inputs: FWX-039..056 receipts. Acceptance: the roll-up cites a receipt per state claim; OPERATIONALLY VERIFIED stays 0 until a point lands server-side (FWX-058's standard).")
add("SPECIFIED", C, "Define the live-ride proof standard: one authorized POST landing at least one point in heartbeat_points, visible in the ODIN console",
    "This is the only path to OPERATIONALLY VERIFIED for the loop (WO-14 §4). Acceptance: the standard names the exact D1 query and the console check, and states that nothing weaker — a build, a local ride, a 401 probe — substitutes.")

# ---- Theme D: Producer chain — organelle #7 build + secret seam (24) ----
D = OWN_F
add("SPECIFIED", D, "Record the /ingest contract as the producer's build spec from PHONE-SETUP Path B and PROTOCOL.md",
    "Contract: POST batch of 1–1000 points, x-heartbeat-secret header, client_batch_id idempotency; sources ~/workspace/ctcc-router/PHONE-SETUP.md and ~/workspace/tentacle-corp/infra/heartbeat/PROTOCOL.md. Acceptance: the spec text is filed with source citations; any contract ambiguity becomes a named question, never an assumption.")
add("QUEUED", D, "Probe the live /ingest endpoint unauthenticated and with a wrong secret, expecting the exact 401 body on both",
    "Specified body: 401 {\"ok\":false,\"error\":\"unauthorized\"} on every route (live probes 2026-11-22; WO-14 re-probed /health → 401). Acceptance: both responses are recorded verbatim with timestamps; a wrong-secret probe never uses the real value.")
add("SPECIFIED", D, "Specify organelle #7's module boundary: one file, one job (queue plus POST), fails alone, never blocks a ride",
    f"{LAW} stupid rules 1, 3 and 5 applied to matrix-send-location, TODO in the project's own README table ({SEEK} §3.2). Acceptance: the design names the single file, its queue store, its retry rule and its failure isolation, each tied to a numbered stupid rule.")
add("QUEUED", D, "Build organelle #7's local queue: ride points buffered in a SQLite outbox with client_batch_id minting",
    "Acceptance: fixture points enqueue and dequeue in order, and a batch_id stays stable across a process restart, proven by test.")
add("QUEUED", D, "Build organelle #7's batch assembler: oldest-first batches of 1 to 1000 points per the contract",
    "Acceptance: unit tests cover batch sizes 0, 1, 1000 and 1001, with the 1001 case proven to split rather than overflow.")
add("QUEUED", D, "Build organelle #7's POST client against a local stub server, headers matching the contract",
    "Acceptance: the client posts a fixture batch to the stub; captured headers show x-heartbeat-secret present with its value sourced only from the seam (FWX-066), and client_batch_id present.")
add("QUEUED", D, "Add the INTERNET permission to the app manifest as its own reviewed diff",
    "Today the manifest holds 8 permissions and no INTERNET (WO-14 §3.2) — the binary cannot post. Acceptance: the manifest diff is exactly +1 permission, and a rebuilt APK's permission dump shows 9 with INTERNET the only addition.")
add("QUEUED", D, "Build the secret seam: the app reads HEARTBEAT_SECRET from exactly one local vault/env slot, never from code or git",
    f"{LAW} stupid rule 6 (no secrets in code) applied to the one missing input. Acceptance: a source scan finds 0 secret literals, and the slot's read path is a single named function.")
add("QUEUED", D, "Test the seam's fail-closed behaviour: with no secret configured the uplink refuses to send and the ride continues",
    "Mirrors the server's fail-closed posture (no configured secret ⇒ deny all). Acceptance: the drill log shows 0 POST attempts with an empty slot and a complete local ride recording.")
add("QUEUED", D, "Test idempotency on the scratch rig: the same client_batch_id posted twice lands exactly once",
    "Scratch backend only (FWX-078) — production D1 is never a test target. Acceptance: the scratch count proves single application, and the replay response is recorded.")
add("QUEUED", D, "Run the send-location airplane-mode drill against the scratch rig: ride offline, reconnect, points arrive in order with no duplicates",
    f"{LAW} stupid test for matrix-send-location, executed against scratch state. Acceptance: the drill records ordered arrival and a dedup count equal to the sent count.")
add("QUEUED", D, "Wire the rate discipline into the producer queue: at most 1 update per 10s moving, 1 per 60s parked",
    f"Rates from {LAW} matrix-send-location spec. Acceptance: a fixture stream thins to the specified rates with counts recorded per mode.")
add("QUEUED", D, "Build the OwnTracks interim-producer configuration pack (Path A) with the secret field left blank for Zack",
    "PHONE-SETUP Path A works today modulo the secret: OwnTracks posts to /ot with the Oct 6 value entered on the S23. Acceptance: the pack contains 0 secret values and every other field pre-filled from PHONE-SETUP.")
add("QUEUED", OWN_Z, "Record the Path A completion gate: OwnTracks posts only after Zack enters the Oct 6 HEARTBEAT_SECRET value on the S23",
    "GPS-PRODUCER carries this gate on the board (BLOCKED, owner Zack). Acceptance: the gate names GPS-PRODUCER as the carrying row; zero FWX items attempt to obtain, hunt or guess the value.")
add("QUEUED", OWN_Z, "Record the Path B alternative: resetting the secret via wrangler secret put is Zack's call under the secret freeze",
    f"{SEEK} §3.3 names both of Zack's routes. Acceptance: the record states that a reset invalidates the old value everywhere it was entered, and that no FWX item executes a reset.")
add("QUEUED", D, "Verify the producer never becomes a third pipeline: one drain through ctcc-router, dedup key named",
    f"{ALIGN} §2: OwnTracks is already a second pipeline; a Matrix m.location path would be a third unless it bridges to ctcc-router or replaces an existing one. Acceptance: the review record names the single drain (ctcc-router into bike.db) and the dedup key that prevents double-materialization of the same point.")
add("QUEUED", D, "Build the producer's local observability: queue depth and last-ack counters visible in-app with no network needed",
    "Acceptance: counters match fixture enqueue and ack counts exactly across a restart.")
add("QUEUED", D, "Test producer crash isolation: kill the uplink mid-ride and prove GPS recording and fare entry are unaffected",
    f"{LAW} stupid rule 5 (fails alone). Acceptance: the drill log shows a complete ride point set and a saved fare from the same session as the kill.")
add("SPECIFIED", D, "Specify the first-live-POST ceremony: one S23 ride, OwnTracks or native, watched against heartbeat_points going 0 to N",
    "The ceremony is the FWX-058 proof standard executed. Acceptance: the steps name the D1 query, the expected row delta and the receipt that closes GPS-PRODUCER's producer leg.")
add("QUEUED", D, "Prepare the scratch-backend test rig: a local Worker stub plus scratch D1 so no producer test ever touches production D1",
    "Acceptance: the rig runs the contract fixtures green, and production D1 counts (heartbeat_log 2, heartbeat_points 0) are identical before and after the rig's test session.")
add("QUEUED", D, "Audit the producer design against the 7 stupid rules one by one with a pass/fail verdict per rule",
    f"{LAW}: one job, local first, one file to understand, one command to run, fails alone, no secrets in code, stupid obvious name. Acceptance: 7 verdicts are recorded; any fail spawns a fix item, not a waiver.")
add("QUEUED", D, "Record the producer chain's dependency order: seam, queue, assembler, client, permission, drills, ceremony",
    "Acceptance: the order is filed and each step names its predecessor's receipt; the ceremony (FWX-077) is last by construction.")
add("QUEUED", D, "Reconcile the heartbeat-v1 APK's role: a separate minimal edge-heartbeat artifact, not the Fourthwheel producer",
    "heartbeat-v1.apk: 729,515 B, Nov 20, ~/workspace/apk-build — a different artifact from the Fourthwheel app (WO-14 §2). Acceptance: the record states its size, date and non-role; zero producer items build on it.")
add("QUEUED", D, "Close the producer chain with a four-state verdict once the ceremony receipt exists",
    "Acceptance: the verdict cites the FWX-077 ceremony receipt, or states plainly that the chain still waits on the Zack-gated secret input, by name.")

# ---- Theme E: Server ingest & D1 truth (14) ----
E = OWN_F
add("QUEUED", E, "Re-verify the D1 counts with a dated query receipt: heartbeat_log equals 2 rows, heartbeat_points equals 0 rows",
    "WO-14 re-queried both on 2026-11-23 via the estate CF CLI (D1 heartbeat-log ccb25914-29b4-4b2d-96d7-52e899d074e1). Acceptance: query text and counts are filed with the date; any change from 2/0 is headline news in the record, not a footnote.")
add("QUEUED", E, "Verify the Worker's route table from worker.js source: /ingest, /ot, /positions, /root, /health, with auth behaviour per route",
    "worker.js is 1,287 lines in ~/workspace/tentacle-corp/infra/worker/. Acceptance: each route is located in source with its auth behaviour, and each is probed unauthenticated with the 401 set recorded.")
add("QUEUED", E, "Audit the auth implementation: the x-heartbeat-secret comparison is timing-safe and fails closed when no secret is configured",
    f"{SEEK} §3.3 records both properties as implemented. Acceptance: code citations for both; the configured secret's value is never read or printed by the audit.")
add("QUEUED", E, "Verify the Merkle batch chain over the 2 smoke-test rows in heartbeat_log",
    "The Oct 6 batches were Merkle-chained at ingest (heartbeat protocol, ~/workspace/tentacle-corp/infra/heartbeat/). Acceptance: the chain check result is recorded for both rows.")
add("QUEUED", E, "Audit the batch atomicity claim: a batch write lands all its points or none",
    f"{SEEK} §3.3 records atomic batch writes. Acceptance: the write path is cited in source, and a partial-write failure mode is either named or proven absent.")
add("QUEUED", E, "Verify the KV latest-pointer throttle in source: at most 1 write per 5 minutes",
    f"{SEEK} §3.3. Acceptance: the throttle constant is located in worker.js and its behaviour stated in one line.")
add("QUEUED", E, "Record the read-layer gap: what /positions and the ODIN console would show the day points exist, against the empty-table fact",
    "heartbeat_points = 0 rows ever; the console is live and gated and shows nothing because there is nothing (WO-14 §3.3). Acceptance: the gap record pairs each console expectation with the 0-row fact; the console's own verification stays CuteCity C2's (wave 19).")
add("QUEUED", E, "Record the cross-reference: the ctcc-router canonical revision is owned by CuteCity C2 wave 19 and this track consumes it",
    "Wave 19 Theme B determines the router's canonical revision from repo state and the ledger ship record. Acceptance: the record names the owning C2X item set; zero FWX items re-derive the revision.")
add("QUEUED", E, "Test the /ot OwnTracks receiver contract on the scratch rig: a location payload materializes the expected batch-row shape",
    "Scratch only (FWX-078). Acceptance: the fixture payload's row shape is recorded field by field against PROTOCOL.md.")
add("QUEUED", E, "Test /ingest malformed-batch handling on the scratch rig: empty batch, 1001 points, malformed JSON",
    "Contract bounds are 1–1000 points per batch (FWX-059). Acceptance: each case's response is recorded; production is untouched throughout.")
add("QUEUED", E, "Verify the Oct 6 smoke-test provenance: the 2 heartbeat_log rows are the 2026-10-06 batches by timestamp and batch id",
    "The gps-loop-proof record (2026-11-22) ties the rows to the Oct 6 end-to-end ingest proof. Acceptance: the rows' recorded metadata matches the Oct 6 proof, or the mismatch is stated plainly.")
add("SPECIFIED", E, "Specify the post-first-POST D1 watch: heartbeat_points row-count deltas as the loop's operational evidence feed",
    "Event-driven by design — the watch fires on the ceremony and on new batches, never on a timer cron. Acceptance: the watch definition names the query and its trigger; no polling interval appears anywhere in it.")
add("QUEUED", E, "Audit worker.js for secret-handling hygiene: the secret is compared, never logged",
    "Acceptance: every log/print call site in worker.js is enumerated with a verdict; any site that could emit the header value is a named defect.")
add("QUEUED", E, "Compile the server chain's four-state roll-up: IMPLEMENTED and TEST-VERIFIED, OPERATIONALLY VERIFIED no",
    "Inputs: FWX-083..095 receipts (live 401 set, D1 counts, chain check). Acceptance: the roll-up names the single missing input — a producer POST — and nothing else as the blocker.")

# ---- Theme F: battery-truth + core wiring (14) ----
F = OWN_F
add("QUEUED", F, "Re-run bike-app/core's cargo suite and record the result against the 20/20 baseline",
    "Baseline: 20 passed / 0 failed, run by the WO-14 lane 2026-11-23 (cargo test -j 1 --offline). Acceptance: the dated result is recorded; any delta is itemized per test.")
add("QUEUED", F, "Re-run battery-truth's cargo suite and record the result against the 7/7 baseline",
    "Baseline: 7 passed / 0 failed, run by the WO-14 lane 2026-11-23; the crate is 212 LOC. Acceptance: the dated result is recorded with any delta itemized.")
add("QUEUED", F, "Map bike-app/core's modules to app call sites: geo, revenue, zones, boundary, recommend, ledger, hotspots bin",
    f"{SEEK} §3.4: the APK reaches the core only through the 2-function JNI shim (legDistanceM, maxAccM). Acceptance: the coverage table carries one row per module with a wired/unwired verdict — baseline wired count is 2 functions.")
add("QUEUED", F, "Extend the JNI shim with a battery-truth binding (status plus range) as its own reviewed change",
    "The shim is a 33-line cdylib in ~/workspace/fourthwheel/rust/ponytrack-jni, identical in both trees. Acceptance: the export set grows by the named battery functions only, the Kotlin side compiles, and displayed values match the crate's unit-test fixtures.")
add("QUEUED", F, "Build the battery display in the app from the wired binding: GOOD, WATCH, SWAP NOW plus predicted range",
    f"{LAW} battery-truth: 'If it says SWAP NOW, do not send that trike up a hill.' Acceptance: display states driven by fixture inputs match the crate's verdicts one to one.")
add("QUEUED", F, "Verify the battery model numbers against the 150-task programme's spec: start 100%, −1%/km flat, −3%/km uphill, swap at 20%, DENY under 20% plus over 5km",
    f"{ALIGN} §2: the app-side display is new, the model must match the programme's numbers exactly. Acceptance: each programme number is located in the crate or flagged divergent with the delta stated.")
add("QUEUED", F, "Test the can-do-ride oracle against boundary fixtures: the 20% plus 5km edge and uphill variants",
    "battery-truth implements a can-do-ride oracle (worst-signal-wins status, usable %, range estimate, after-ride projection). Acceptance: oracle verdicts are recorded per fixture; edge behaviour is stated, not assumed.")
add("QUEUED", F, "Wire the revenue module's ShiftReport to the app's fare totals as a read path",
    f"{SEEK} §3.4/§3.6: revenue.rs aggregates shift reports; PonyDb.stats holds per-ride totals. Acceptance: a fixture shift's ShiftReport equals the stats totals for the same rides, to the cent.")
add("QUEUED", F, "Audit the zones and boundary modules for Vancouver coverage: what geography the core actually knows",
    f"{GOAL} P0-2: wire the Vancouver dataset in bike-app/gis/. Acceptance: coverage is stated from the data files themselves, not module names; the Vancouver dataset gap is named with its file evidence.")
add("QUEUED", F, "Wire the recommend module into the app or record the decision to leave it unwired this round, with the dependency reason",
    "Acceptance: a decision record either way — no silent skip; if wired, the call site is named.")
add("QUEUED", F, "Verify haversine legDistanceM against known-coordinate fixture pairs",
    "Acceptance: computed distances fall within a stated tolerance of reference values for every fixture pair.")
add("QUEUED", F, "Verify maxAccM's accuracy-gate semantics against the app's 50m fallback when the core is unavailable",
    f"{SEEK} §3.1: TrackService uses PonyCore.maxAccM with a 50m fallback. Acceptance: gate behaviour is identical in both paths across the fixture set.")
add("QUEUED", F, "Compile the wiring roll-up: proven crates versus app-reachable functions, counts before and after this chain",
    "Baseline: 2 app-reachable functions (WO-14 §3.4/§3.5). Acceptance: before/after counts are recorded; OPERATIONALLY VERIFIED stays no.")
add("SPECIFIED", F, "Define the wiring rule: a crate is 'in the app' only when a Kotlin call site and a device-visible effect both exist",
    "The rule answers WO-14's recurring pattern — proven crates that are not yet app features (battery-truth, routing, revenue). Acceptance: the rule is filed and FWX-099's coverage table is its first application.")

# ---- Theme G: PWYW ride & fare flow (20) ----
G = OWN_F
add("QUEUED", G, "Inventory the current fare path end-to-end: FareSheet.kt to the fares table to PonyDb.stats to revenue.rs",
    f"{SEEK} §3.6 read FareSheet.kt in full (205 LOC). Acceptance: the path record cites each artifact; no step rests on a doc claim alone.")
add("QUEUED", G, "Audit FareSheet's entry modes against the pwyw-pay spec: numpad freestyle, quick chips and fixed preset versus one keypad, no menu",
    f"{LAW} pwyw-pay: one keypad, no menu, $0 valid, 'Later' valid, no shame screen. Acceptance: a verdict per entry mode; divergences are listed as fix items.")
add("QUEUED", G, "Prove $0 fare entry works today: a fixture fare of 0 saves and totals correctly",
    "Acceptance: a drill on a scratch database shows the 0 row and correct totals; if the UI blocks 0, that is recorded as a named defect.")
add("QUEUED", G, "Prove the 'Later' path works as a deferral state with no shame screen anywhere in the flow",
    f"{LAW} pwyw-pay stupid test. Acceptance: the flow is walked end-to-end and any guilt-framed copy found is quoted verbatim as a defect.")
add("QUEUED", G, "Record the payment-processor absence as a standing fact: zero Square or Stripe references in the app source",
    f"{SEEK} §3.6: no Square/Stripe code, no payment queue, no rider-facing payment surface exists. Acceptance: grep counts are recorded per pattern so the fact is re-checkable.")
add("SPECIFIED", G, "Specify the payment queue: local queue to processor when online, QUEUED and SETTLED states, rides never block on payment",
    f"States from {LAW} matrix-payment-note; queue behaviour from pwyw-pay (local queue → Square/Stripe when online). Acceptance: the spec names the states and the offline rule; a payment failure can never block a ride, per stupid rule 5.")
add("QUEUED", G, "Build the local payment queue table and its QUEUED to SETTLED transitions, with no processor attached yet",
    "Acceptance: fixture fares — including $0 and Later fixtures — transition correctly and survive an app restart.")
add("SPECIFIED", G, "Record the processor decision for Zack: Square, Stripe or both, with the record's conflicting hints named as inputs",
    f"{LAW} pwyw-pay says Square/Stripe; qr-nfc-tip says money goes to his Stripe at 0% cut. Acceptance: the decision record names Zack as decider and both hints as inputs, not conclusions; zero FWX items pick a processor.")
add("QUEUED", G, "Inventory the rider-facing QR/NFC tip surface: components needed versus components existing",
    f"{LAW} qr-nfc-tip: rider taps the trike QR/NFC, pays in browser, no app download, 10 seconds. {SEEK} §3.6: no code located. Acceptance: the inventory lists each component with an exists/absent verdict — all absent today except the concept.")
add("QUEUED", G, "Verify fare math round-trips: amount plus tip plus note plus method through the fares table, losslessly",
    "Acceptance: a fixture set including decimals and a zero tip reconciles exactly after write and read-back.")
add("QUEUED", G, "Audit the fares table for PII posture against the payment-note never-send list: card number, full name, email, exact home address",
    f"{LAW} matrix-payment-note sets the list; {ALIGN} §2 notes the E2EE + no-PII rule is the direct fix for VanCan's proven plaintext-PII problem — not to be repeated here. Acceptance: a verdict per column; the method string's free-text risk is named.")
add("QUEUED", G, "Test per-ride totals across a multi-fare shift fixture: 10 fares including a $0 and a Later",
    "Acceptance: PonyDb.stats totals match hand-computed sums exactly for the whole fixture.")
add("SPECIFIED", G, "Specify the receipt artefact: ride ID, amount, method and status, stored locally until the ride-room exists",
    f"Field set from {LAW} matrix-ride-room (the room contains the receipt) and matrix-payment-note. Acceptance: the receipt fields are enumerated and the PII exclusions are cited from the never-send list.")
add("QUEUED", G, "Build the local receipt view in the app from the fares table",
    "Acceptance: the receipt renders for fixture rides with exactly the FWX-127 fields — no more, no fewer.")
add("QUEUED", G, "Reconcile the money truth chain: FareSheet totals versus revenue.rs ShiftReport on the same fixture shift",
    "Acceptance: both totals are equal, or the delta is recorded as a named defect with the differing ride identified.")
add("QUEUED", G, "Record the PWYW four-state verdict: SPECIFIED yes, IMPLEMENTED partial (fare accounting), TEST-VERIFIED core-only, OPERATIONALLY VERIFIED no",
    f"{SEEK} §3.6's verdict, restated against FWX-111..125 receipts. Acceptance: each state cites its receipt; no state is promoted on intention.")
add("QUEUED", G, "Design the rider-flow MVP sequence (goal P0-4): request, stage, ride, fare, receipt, each step marked existing or absent",
    f"{GOAL} P0 order ends at rider-flow MVP; {ALIGN} §2 scores the rider flow 0/10 — it exists nowhere. Acceptance: the sequence map marks each step with its owning theme (ride-room = Theme I, staging pin = Theme H).")
add("QUEUED", G, "Audit the quick-chip preset amounts in FareSheet: who chose them, and can the rider always override to any amount including 0",
    "PWYW principle: a preset that cannot be overridden is price-setting by the back door. Acceptance: presets are listed from code, and the override path is proven or the defect is named.")
add("QUEUED", G, "Measure fare-entry tap targets and the one-hand flow against gloved, fat-thumb use on the S23",
    "Acceptance: target sizes and the step count are recorded from the device; failures become fix items, not opinions.")
add("QUEUED", G, "Close the PWYW chain with a gap list to operational: processor decision, queue, receipt, ride-room link",
    "Acceptance: every remainder names its owning FWX item; the list is empty only when each owner reports a receipt.")

# ---- Theme H: Odin offline packs, app side (12) ----
H = OWN_F
add("QUEUED", H, "Record the app-side map baseline: the shipped APK contains zero assets and AtlasScreen is advisory blades, not tiles",
    f"{SEEK} §3.7: no .pmtiles exists in the app tree and the APK contains no assets/ at all. Acceptance: the aapt2 asset listing (empty) is recorded; every H item cites this baseline.")
add("QUEUED", H, "Inventory the Vancouver data in bike-app/gis available for a first offline pack (goal P0-2)",
    f"{ALIGN} §2: PMTiles must be built from the City of Vancouver data already in bike-app/gis/. Acceptance: dataset files are listed with sizes and formats; gaps are named, not glossed.")
add("SPECIFIED", H, "Specify the app-side pack contract: one file per area, one-tap download on WiFi, last-area fallback, never a blank map",
    f"From {LAW} odin-offline-pack. The pack FORMAT verdict (PMTiles versus the GIS stack's .gispack) stays CuteCity C2's — wave 19 owns the GIS suite. Acceptance: the contract names the format question as C2-owned and boards app-side consumption only.")
add("QUEUED", H, "Build the pack loader stub: reads a pack file from app storage and degrades to Atlas blades if the pack fails",
    f"{LAW} stupid rule 5 (fails alone). Acceptance: the loader opens a fixture pack, or fails alone with the map surface degrading to Atlas — never a crash or a blank screen.")
add("QUEUED", H, "Test the zero-network tile rule: scan the map code path for online tile fetches",
    f"{LAW} odin-load-tiles: 'If code tries to fetch a tile online, FAIL the build.' Acceptance: the scan returns 0 fetch call sites on the map path, or each one is named as a defect.")
add("QUEUED", H, "Measure the S23 render targets on a fixture pack: under 1s load and the 120fps pan/zoom claim",
    f"{LAW} ship checklist numbers, treated as claims to test. Acceptance: measured numbers are recorded per target with pass/fail stated.")
add("QUEUED", H, "Build the one-tap pack download and update flow: WiFi-only, resumable, last good pack never corrupted",
    f"{LAW} odin-offline-pack stupid test: delete pack, reinstall, download in one tap, no account. Acceptance: an interrupted-download drill resumes or restarts cleanly and the previous pack still loads.")
add("QUEUED", H, "Wire the staging pin's data input: a PulseEvent fixture renders with What, When, How far and How steep",
    f"{LAW} odin-staging-pin. The pulse source is Theme I's pulse room (or local pins before it exists). Acceptance: the fixture pin renders all four fields, and a manual pin beats an auto pin in the fixture.")
add("QUEUED", H, "Verify grade truth on a known Vancouver hill route: the elevation profile against the core's grade logic",
    f"{LAW} odin-3d-elevation: 'Grade is TRUTH, not decoration. If it says 8%, it's 8%.' Acceptance: profile grades match the reference within a stated tolerance.")
add("QUEUED", H, "Record the renderer decision input for Zack: MapLibre Native Android plus PMTiles (Oct 8 recommendation) versus the C2 pack format",
    f"{GOAL} constraints record the Oct 8 recommendation and that no Odin C2 SDK exists. Acceptance: the record states both options and which board owns the format; no renderer code precedes the decision.")
add("QUEUED", H, "Test the no-pack fallback: delete all packs and prove the map shows the last area or Atlas, never blank, never a crash",
    f"{LAW} odin-offline-pack: 'No pack? Map still shows last area. Never blank.' Acceptance: the drill log is recorded with the exact fallback surface shown.")
add("QUEUED", H, "Close the app-side map chain with a four-state verdict: SPECIFIED yes, IMPLEMENTED no today",
    "Inputs: FWX-131..141 receipts. Acceptance: the verdict cites the baseline (0 assets) and names each remainder with its owner.")

# ---- Theme I: Matrix app organelles (24) ----
I = OWN_F
add("QUEUED", I, "Record the Matrix app baseline: zero Matrix code in the app, zero rooms, zero trike identities, zero m.location events ever",
    f"{SEEK} §3.8: the zero-network proof covers Matrix too; the homeserver leg exists but no device has ever connected. Acceptance: the baseline cites WO-14 and a fresh source scan count of 0 Matrix references.")
add("SPECIFIED", I, "Specify matrix-identity: keys generated on device, stored in the local vault, restored from a backup phrase, never uploaded in plaintext",
    f"{LAW} matrix-identity stupid test: delete app data, restore from backup phrase, you're back — no email reset. Acceptance: the spec restates that drill as its acceptance test.")
add("QUEUED", I, "Build matrix-identity's key vault module: generation plus encrypted storage, no network involved",
    f"{LAW} stupid rule 6. Acceptance: keys generate and restore from phrase in a device drill, and a repo scan finds 0 keys.")
add("QUEUED", I, "Record the identity namespace gap: the organelle law plans @zach:cute.city and @trike-01:cute.city but the only homeserver is matrix.local",
    f"{SEEK} §3.8: matrix.local is permanent by design; a public server later means a fresh DB under the real domain, Zack-gated. Acceptance: the gap record states both namespaces and that public-domain identities wait on the host decision (FWX-175).")
add("SPECIFIED", I, "Specify the m.location event shape for matrix-send-location: lat, lng, battery percent, timestamp, Megolm verified devices only",
    f"Field set from {LAW} matrix-send-location, verbatim. Acceptance: the event schema is filed and matches the law's fields exactly — no added field without a named reason.")
add("QUEUED", I, "Build the Room-DB location queue: send-location's offline buffer, ordered, surviving app restart",
    f"{LAW}: 'Offline: Queues locally in Room. Sends when Matrix is reachable. Never blocks map.' Acceptance: an airplane-mode drill queues points locally in order and the queue survives a restart.")
add("QUEUED", I, "Test the send-location rate discipline inside the Matrix queue: 1 per 10s moving, 1 per 60s parked",
    "Same rates as the native producer queue (FWX-070) — one discipline, two carriers. Acceptance: a fixture stream thins to the specified rates with counts per mode.")
add("SPECIFIED", I, "Specify matrix-ride-room: one ride equals one room, a closed content list, auto-archive at ride end plus 24h",
    f"{LAW} closed list: vibe, start, route, PWYW amount, receipt — nothing else. Acceptance: the spec cites the closed list verbatim; anything outside it is out of scope by name.")
add("QUEUED", I, "Build ride-room creation on ride start: exactly one room intent per ride, queued locally when offline",
    f"{LAW} stupid test: start ride → room exists; end ride → receipt in room; no other rooms touched. Acceptance: a fixture ride creates exactly one room intent and ending it touches no other room.")
add("QUEUED", I, "Build the ride-receipt posting into the ride room, consuming the FWX-123 receipt artefact",
    "Acceptance: a fixture receipt lands in the fixture room with exactly the specified fields.")
add("QUEUED", I, "Test ride-room auto-archive at ride end plus 24h against the no-forever-history rule",
    f"{LAW}: 'Room auto-archives after ride ends + 24h. No forever history.' Acceptance: a shortened-clock drill proves the archive fires, and the retention verdict is recorded.")
add("SPECIFIED", I, "Specify matrix-pulse-room: #pulse-today contents and the precedence rule that a manual pin always beats an auto pin",
    f"Contents from {LAW}: concert let-outs, markets, ferry, holidays, manual pins; 'Manual = truth.' Acceptance: the precedence rule is stated as a testable assertion, not a slogan.")
add("QUEUED", I, "Build pulse pin posting, offline-first: a pin shows locally with no internet and syncs on WiFi",
    f"{LAW} stupid test, verbatim shape. Acceptance: the airplane-mode drill shows the pin locally first and synced after reconnect.")
add("QUEUED", I, "Wire pulse pins to the staging pin, consuming the FWX-138 input contract",
    "Acceptance: a fixture pulse event renders as a staging pin carrying What, When, How far and How steep.")
add("SPECIFIED", I, "Specify matrix-payment-note: fields ride ID, amount, method (CASH/SQUARE/STRIPE), status (QUEUED/SETTLED), plus the never-send list",
    f"Never-send list from {LAW}, verbatim: card number, full name, email, exact home address. Acceptance: the spec's forbidden-field list matches the law exactly.")
add("QUEUED", I, "Build the payment-note emitter from the payment queue's transitions (FWX-117)",
    "Acceptance: fixture transitions emit notes, and a field scan of the emitted JSON finds 0 forbidden fields.")
add("QUEUED", I, "Run the payment-note stupid test: read the emitted event JSON and hunt for PII patterns",
    f"{LAW}: 'Read the event JSON. If you can find a card number, FAIL.' Acceptance: the scan over fixture events returns 0 card, name, email and address patterns.")
add("SPECIFIED", I, "Specify matrix-sync-when-you-can triggers: WiFi plus charging, or a manual Refresh — never polling",
    f"{LAW}: 'Never: Poll every minute, drain battery, pop errors at driver.' Acceptance: the trigger list is closed, and the 3-day-offline stupid test is stated as the acceptance drill.")
add("QUEUED", I, "Build the sync worker skeleton: push queued locations, payments and events; pull rooms",
    "Acceptance: a 30-second WiFi drill syncs a fixture backlog completely, and the polling count during the drill is 0.")
add("QUEUED", I, "Run the compressed 3-day-offline scenario: queue everything, then sync in one window with zero duplicates",
    f"{LAW} stupid test: 'No internet for 3 days. App still perfect. Get WiFi for 30 sec. Everything syncs.' Acceptance: post-sync state equals local state and the duplicate count is 0.")
add("QUEUED", I, "Audit all six Matrix organelles against the 7 stupid rules: a 42-cell verdict matrix",
    "Acceptance: the matrix is filed with a verdict per cell; any fail spawns a fix item, not a waiver.")
add("QUEUED", I, "Record the Matrix app chain's two gates: the homeserver host decision (FWX-175) and the single-drain verdict (FWX-074)",
    "Acceptance: the record names both gates; zero Theme I items assume a public homeserver or a second drain.")
add("QUEUED", I, "Build the Matrix-free degradation proof: with Matrix unreachable, rides, fares and map all still work",
    f"The app side of {LAW} homeserver-off. Acceptance: the drill log covers a ride, a fare and the map surface with the server down.")
add("QUEUED", I, "Close the Matrix app chain with a four-state roll-up: SPECIFIED yes for all six, OPERATIONALLY VERIFIED no",
    "Inputs: FWX-143..165 receipts. Acceptance: the roll-up cites a receipt per organelle; no organelle is promoted past its evidence.")

# ---- Theme J: Homeserver operations (12) ----
J = OWN_M
add("QUEUED", J, "Record the homeserver baseline: Tuwunel 2.0.0 installed local-only, admin login proven 2026-11-22, currently down by design",
    f"{SEEK} §3.8: listener 127.0.0.1:8008 only, federation disabled, registration disabled, server name matrix.local; it stays down after a VM reboot until matrix-server.sh start is run. MEMORY.md's 'Matrix is UP locally' is the install state — this record reconciles install-state versus run-state. Acceptance: both states are stated with their dates.")
add("QUEUED", J, "Run the start drill: matrix-server.sh start, listener up, admin login re-proven",
    "Acceptance: a dated drill receipt records the port (8008) and the login result; the server is left in the state the drill specifies.")
add("QUEUED", J, "Verify the fail-closed posture by re-probing: registration returns 403, federation is off",
    "Re-run of the 2026-11-22 stand-up checks. Acceptance: both probes are recorded with their responses.")
add("QUEUED", J, "Build homeserver-rooms auto-create on first start: #fleet, #pulse-today, #dispatch, plus the one-invite-code join",
    f"{LAW} stupid test: new trike scans the invite and sees fleet plus pulse in 10 seconds. Acceptance: a fresh-state drill shows exactly the 3 rooms, and the join drill time is recorded. Room names land on matrix.local; the :cute.city namespace delta is FWX-146's record.")
add("QUEUED", J, "Build homeserver-backup's one-command backup: rooms, encrypted keys, events, config, no plaintext secrets",
    f"{LAW}: ./backup.sh produces fourthwheel-backup-YYYY-MM-DD.tar.gz. Acceptance: the artefact is produced and a content scan finds 0 plaintext secrets.")
add("QUEUED", J, "Run the restore drill: wipe a scratch instance, restore from backup, fleet rooms and history back",
    f"{LAW} stupid test: 'Wipe Pi. Restore backup. Fleet rooms + history back. No Matrix PhD needed.' Acceptance: the drill receipt records the room count and a sampled event present, and counts the steps a non-expert would follow.")
add("QUEUED", J, "Build homeserver-keys' vault discipline: one encrypted vault file for signing, E2EE and processor keys",
    "Rotation stays Zack-gated under the standing secret freeze — the one-command rotate in the law executes only on his say-so. Acceptance: the vault exists with its key classes named; zero FWX items rotate a key.")
add("QUEUED", J, "Run the homeserver-off drill paired with FWX-165: server down all day, fleet rides offline, sync on return",
    f"{LAW} stupid test: 'Unplug Pi. Ride all day. Plug Pi back. Everything syncs.' Acceptance: queued counts before and after reconcile exactly.")
add("SPECIFIED", J, "Record the homeserver host decision for Zack: local box versus a ~$5/mo VPS, with the NFA constraint stated",
    f"{GOAL}: no home-server hardware secured (Nov 20 searches found nothing free but a rejected 2007 iMac); Zack is NFA, so 'Pi in your shop' assumes a shop he doesn't have. Spend needs his explicit approval. Acceptance: the decision record names the decider, both options and the cost; nothing is purchased by any FWX item.")
add("QUEUED", J, "Record the public-server rule: a future public homeserver means a fresh database under the real domain; the matrix.local database is never promoted",
    f"{SEEK} §3.8 states the rule. Acceptance: the record cites it; zero FWX items migrate or expose the local database.")
add("QUEUED", J, "Audit the homeserver's local-only binding: loopback only, no LAN or public exposure",
    "Acceptance: a connection attempt from a non-loopback interface fails, and the binding configuration is cited.")
add("QUEUED", J, "Close the homeserver chain with a four-state roll-up: OPERATIONALLY VERIFIED stays no until a device connects",
    "Inputs: FWX-167..177 receipts. Acceptance: the roll-up states that no device has ever connected, as the standing fact the chain works against.")

# ---- Theme K: Richmond Launchpad submission chain (12) ----
K = OWN_M
add("QUEUED", K, "Verify the Launchpad draft's written answers against the program guidelines: word and character limits per answer",
    "Draft v1 (signed) tables all 13 answers PASS by script (verified 2026-11-18): S1 connection 50/50 words; Q1–Q11 and the video script each within limits. Acceptance: the counts are re-run or re-derived and the PASS table is re-issued against the current draft.")
add("QUEUED", K, "Record the submission checklist with the deadline as its acceptance: Friday Nov 27, 2026, 17:00 PT, visitrichmondbc.com/launchpad",
    "Program: Tourism Richmond Pacific. Authentic. Experiences Launchpad — $5,000 (25% upfront + 2 milestone installments) + 8 months mentorship Feb–Sep 2027. Acceptance: the checklist names every remaining step with an owner; the deadline appears verbatim, not paraphrased.")
add("QUEUED", K, "Prepare the video package: the ~130-word script, filming notes and the full-name filename rule",
    "Draft v1 §5: one minute, unedited, self-shot OK, must see and hear him clearly; file named with his full name. Acceptance: the package is filed complete; the video itself is Zack's to film and is named as the missing input.")
add("QUEUED", K, "Record the Q8 vehicle-rental flag decision for Zack: submit as written, or email FundingPrograms@TourismRichmond.com first",
    "Draft v1 flags Q8's pilot-period pedicab rental as the one gray budget line (testing cost, no asset acquired). Acceptance: the decision record states both paths and that the rest of the budget stands either way; this item sends no email.")
add("QUEUED", K, "Verify the application's honesty boundary: licensing, liability insurance, heritage partnerships and vehicle ownership are NOT claimed",
    "Draft v1's NOT-claimed list, verbatim scope. Acceptance: the draft is re-read against the list and overclaims found number 0, or each is corrected before submission.")
add("QUEUED", K, "Verify the Richmond-connection statement against the record: based in Richmond is a plan, not a current fact",
    "Draft S1 (50 words): he plans to be based in Richmond as the experience launches; the application nowhere claims a current Richmond address. Acceptance: the wording stays future-tense on re-read; a Richmond address is held ready in case the form asks (Zack's step).")
add("QUEUED", K, "Prepare the submission-day runbook: written form first, video upload link at the end, confirmation captured",
    "Draft v1 §'What Zack has to do', steps 1–4. Acceptance: each runbook step names an observable; the submission confirmation is the acceptance artefact.")
add("QUEUED", K, "Record the deadline collision: the Innovate BC microgrant submits Nov 26 and the Launchpad closes Nov 27",
    "Both land the same week (draft v1 status note). Acceptance: both dates sit on one calendar record; neither chain's items silently absorb the other's work.")
add("QUEUED", K, "Prepare the finalist path: hold Jan 21, 2027 for the in-person Richmond pitch; 5 finalists pitch, 3 selected, announced by Jan 29, 2027",
    "Program facts from draft v1. Acceptance: the hold is recorded with date and place; pitch-prep items spawn only on a finalist notice, not before.")
add("QUEUED", K, "Reconcile the Launchpad application with Fourthwheel's verified build state: the application sells a ride, not the app",
    "Q6 claims in place: vehicle spec settled (dual-motor, BC-legal 500W cap), route mapped, bylaws license pedicabs, founder rides daily. Acceptance: every technology-adjacent claim is checked against WO-14's verified state; claims of a live booking system number 0.")
add("QUEUED", K, "Define the post-submission evidence pack: submitted answers, the video file's hash, the confirmation record",
    "Acceptance: the pack definition is filed before submission day; its contents land as the submission happens, not reconstructed after.")
add("QUEUED", K, "Close the Launchpad chain at submission with a receipt: timestamp before Nov 27, 2026 17:00 PT, or the miss recorded plainly",
    "Acceptance: the receipt timestamp is compared against the deadline and the outcome stated either way — no silent slip.")

# ---- Theme L: Manual, dogfood & close-out (8) ----
L = OWN_M
add("QUEUED", L, "Author the Fourthwheel manual in the Manual Forge universal format with every capability claim four-state labelled",
    "The manual covers the app, the GPS loop, the producer seam, the server, the Matrix state and the restore verdicts. Acceptance: every capability claim in the manual carries a state label matching the FWX roll-ups (FWX-057/096/109/126/166/178).")
add("QUEUED", L, "Define the dogfood programme's run log: numbered runs, device, APK hash, ride evidence, verdict",
    "Run 1 is the 2026-11-21 GREEN run (ledger). Acceptance: the log format is defined and run 1 is entered with its evidence pointer.")
add("QUEUED", L, "Run the organelle ship-checklist audit against the current app: airplane mode, one job/file/command, fails alone, no secrets, 30-second comprehension, S23 performance",
    f"{LAW} BUILD CHECKLIST — 'If it fails ONE, it goes back. No exceptions.' Acceptance: 6 verdicts are recorded with evidence; fails are named, never waived.")
add("QUEUED", L, "Audit the project README's organelle table against reality: battery-truth DONE, #7 TODO, the rest as evidenced",
    f"{SEEK} §3.2 notes #7 is TODO in the README's own table; §3.9 lists 11+ organelles as SPECIFIED-only. Acceptance: every README row's status matches a WO-14 or FWX receipt, or the correction is recorded.")
add("QUEUED", L, "Reconcile FWX with the sibling boards: CuteCity C2, Salt Spring Slasher and the WO-200 Bundle cross-references",
    "WO-200 items WO-115 (build binding), WO-119 and WO-128 (Noter/Forthwheel compositions, BLOCKED on their own predecessors) stay on their board, cross-referenced not absorbed. Acceptance: the cross-reference table shows 0 duplicated items across the four boards.")
add("QUEUED", L, "Compile the Fourthwheel open-decisions register: name fork, homeserver host, processor pick, secret route",
    "Four decisions, all Zack's: FWX-005 (name), FWX-175 (host), FWX-118 (processor), FWX-072/073 (secret route). Acceptance: the register lists each with its carrying item; zero are decided by this wave.")
add("QUEUED", L, "Compile the wave-20 close-out: 2 existing rows plus 198 FWX items, verification state and owed SQL rechecks listed",
    "Acceptance: close-out numbers reconcile with the posting log, and the owed rechecks (waves 18, 19, 20) are listed with their expected counts.")
add("QUEUED", L, "Record the programme's next-executable order after this board: the P0-1 live loop (ceremony FWX-077) before rider-flow breadth",
    f"{GOAL} P0 order: (1) GPS loop live on the S23, (2) Vancouver dataset wired, (3) thin binaries, (4) rider-flow MVP — 'a ride UI with no live trikes is a demo, not a product.' Acceptance: the order cites the P0 list; the board's QUEUED items do not silently reorder it.")

# ---- Gate + emit ----
VERBS = set("""define compile record verify audit hunt close reconcile inventory map build test run
specify design prepare measure wire extend author formalize remeasure redump rerun prove add create
enumerate probe draft enumerate""".split()) | {
    "define","compile","record","verify","audit","hunt","close","reconcile","inventory","map","build",
    "test","run","specify","design","prepare","measure","wire","extend","author","formalize","add",
    "create","enumerate","probe","draft","re-verify","re-run","re-dump","re-measure",
}
def first_verb(t):
    w = t.strip().lower().split()[0].strip(",:;")
    return w

existing_norm = {norm(t) for t in EXISTING_TITLES}
seen = set()
rows = []
errors = []
for i, (status, owner, title, evidence) in enumerate(ITEMS, start=1):
    fid = f"FWX-{i:03d}"
    n = norm(title)
    if n in existing_norm:
        errors.append(f"{fid}: title dup vs existing: {title}")
    if n in seen:
        errors.append(f"{fid}: title dup within set: {title}")
    seen.add(n)
    if status not in ("SPECIFIED", "QUEUED"):
        errors.append(f"{fid}: bad status {status}")
    if "Acceptance:" not in evidence:
        errors.append(f"{fid}: evidence lacks Acceptance:")
    v = first_verb(title)
    if v not in VERBS:
        errors.append(f"{fid}: first word not in verb set: {v} :: {title}")
    rows.append({"Title": title, "ID": fid, "Project": PROJ, "Status": status,
                 "Owner": owner, "Evidence": evidence, "Source": SRC})

print(f"items: {len(rows)}")
from collections import Counter
print("statuses:", Counter(r["Status"] for r in rows))
print("owners:", Counter(r["Owner"] for r in rows))
if errors:
    print("GATE FAILURES:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
with open("/home/hatch/workspace/notion-board/extract/rows_fwx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("GATE PASS — rows_fwx.jsonl written")
