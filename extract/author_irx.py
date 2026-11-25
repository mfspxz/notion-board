#!/usr/bin/env python3
"""Author IRX expansion rows (Indy_Reads 1 -> 200). Wave 12.
Gate: unique IDs IRX-001..199, no normalized-title dup vs WO-21 or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only."""
import json, re, sys

PROJ = "Indy_Reads"
SRC = "Expansion Wave 12"
OWN = "main chat"
OWN_C = "full-send campaign (recovery chat a9484) / main chat"
OWN_B = "main chat (browser task)"
OWN_K = "main chat (prep only - sending gated on Zack's exact text)"

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: Existence & artifact verification (22) ----
A = OWN
add("QUEUED", A, "Re-verify the canonical indy-reads tree HEAD and working-tree cleanliness at 62acec3",
    "Canonical tree ~/workspace/indy-reads (WO-21 baseline). Acceptance: git rev-parse HEAD prints 62acec3 (or the drift is named with the new hash) and git status --porcelain line count is recorded.")
add("QUEUED", A, "Verify the restored indy-reads manifest entries hash-match the restored tree files",
    "Restored tree ~/workspace/restored/indy-reads carries MANIFEST.sha256 (287/287 manifest-verified Nov 20 per WO-21 SEEK). Acceptance: a fresh sha256 verification run prints 287/287 matches, or every mismatch is listed by path.")
add("QUEUED", A, "Inventory every located Indy_Reads copy and snapshot into a signed artifact census",
    "Copies on record: releases/ x3 (0.1.0-ea88937, -99f79c5, -62acec3), your_files zips x3, SOURCE-BUNDLE.md, ecosystem-package tarball, _archive tarball, repo-triage copy, ci-fix/indy-gh, apploop-wiring x2. Acceptance: census lists each artifact with path, byte size, and sha256; the count equals the located set, and the census carries a verifying .sig.")
add("QUEUED", A, "Verify the your_files indy-reads source zips open and enumerate their crate contents",
    "Files: indy-reads-src-2026-10-07.zip (+v2) and indy-reads-vercel-episode-2026-10-08.zip. Acceptance: each zip lists without error; per-zip file counts and the presence of Cargo.toml + src/lib.rs are recorded.")
add("QUEUED", A, "Verify the ecosystem-package indy-reads tarball file list against the canonical tree at 62acec3",
    "Bundle: ~/workspace/ecosystem-package/bundle-2026-11-20/indy-reads.tar.gz. Acceptance: tar listing vs canonical git ls-files diff is printed; extra/missing files are named, not smoothed.")
add("QUEUED", A, "Probe the files.catbox.moe full-source zip link from the live demo page and record its status",
    "The live demo page links a 'full source .zip' hosted on files.catbox.moe (external copy, noted not fetched by WO-21 SEEK). Acceptance: probe records HTTP status, content-length, and content-type with a timestamp; the external copy is never treated as preservation.")
add("QUEUED", A, "Verify the repomix-github copy of lucidota-indy-reads against the live GitHub repo file list",
    "On-disk repomix at ~/workspace/repomix-github-2026-11-20/lucidota-indy-reads/; repo mfspxz/lucidota-indy-reads. Acceptance: file-list comparison via the GitHub MCP prints both counts and every path present on only one side.")
add("QUEUED", A, "Verify the ci-fix vendored indy-gh copy commit against the canonical HEAD",
    "Copy at ~/workspace/ci-fix/indy-gh (vendored CI copy). Acceptance: the copy's commit hash is printed next to canonical 62acec3 with a same/drift verdict; drift names the commits between.")
add("QUEUED", A, "Inventory the apploop-wiring indy-reads and indy-reads-ui copies and record their provenance",
    "Copies at ~/workspace/apploop-wiring/indy-reads and indy-reads-ui. Acceptance: each copy gets a provenance line (source tree + commit if determinable, else UNKNOWN stated) and a file count.")
add("QUEUED", A, "Diff the two Diogenes clones' Indy script families byte-for-byte and record the verdict",
    "Clones: ~/workspace/remote-repos/diogenes and ~/workspace/remote-migrations/diogenes; WO-21 SEEK recorded the 30+-script Indy families byte-identical. Acceptance: diff -rq over both scripts/ Indy families prints 0 differences, or each differing file is named.")
add("QUEUED", A, "Verify the indy_reads.py reading game exposes the four recorded modes via its help output",
    "indy_reads.py (3,473 lines, Diogenes-side). Acceptance: --help capture lists modes {reader, chat, journal, bootstrap} = 4/4, and the line count is re-measured and printed.")
add("QUEUED", A, "Census the polycareer pipeline workers with per-file line counts",
    "ABSURD polycareer pipeline: 5 workers, 3,780 lines on record. Acceptance: per-file line counts are printed and their sum is compared to 3,780; any drift is stated as a number, not an adjective.")
add("QUEUED", A, "Compile-check the Diogenes-side Indy Python family and record the pass count",
    "Family includes the corpus builder, fanout conductor, and watchers alongside the polycareer workers. Acceptance: py_compile sweep prints passed/total over every .py in the family; failures are named by file with the error line.")
add("QUEUED", A, "Search the Drive 50-Archives name field for indy, alebex, and polycareer names and record the hits",
    "WO-21 SEEK remainder: 50-Archives interiors (59,704 items) were name-field inventoried but not content-searched. Acceptance: the name-field pass prints per-term hit counts with Drive ids; content absence is NOT claimed from this pass.")
add("QUEUED", A, "Content-search the likeliest 50-Archives backup band for the five missing Wizard file names",
    "Targets: README, ARCHITECTURE, INDY_SOUL + legacy implementation names from WIZARD-RECORD. Acceptance: the searched band is named with its item count; hits are exported with hashes, or the zero-hit result is recorded with the band coverage stated and the rest of 50-Archives left UNKNOWN.")
add("QUEUED", A, "Verify the Alebex hackathon goal record's file inventory against its GOAL.md claims",
    "Goal dir ~/workspace/goals/alebex-hackathon-indy-reads-voice-agent-build/. Acceptance: every file GOAL.md or its briefs reference is marked present/absent; the absent count is printed.")
add("QUEUED", A, "Verify RFC-001 and RFC-002 for Indy_Reads are present in the estate with recorded hashes",
    "Files: RFC-001-indy-reads-cutecity.md and RFC-002-indy-reads-forensic.md (your_files). Acceptance: both files exist; sha256 of each is recorded next to its byte size.")
add("QUEUED", A, "Reconcile the October demo and deploy ledger claims against the located artifacts in a claims table",
    "Ledger Oct 8 wave records demo/deploy claims for Indy_Reads (206 indy/alebex lines in ledger-0001). Acceptance: table lists each checked claim with verdict proven/disproven/unknown and its artifact pointer; claims checked count is printed.")
add("QUEUED", A, "Verify the D1 database indy-reads in the Cloudflare account matches the wrangler.toml database_id",
    "wrangler.toml records D1 indy-reads provisioned 2026-10-08, database_id efb12a66-2a06-4ffb-9084-188589a23f85. Acceptance: account listing shows the database with the identical id, or the mismatch is recorded verbatim.")
add("QUEUED", A, "Verify the Vectorize and R2 non-provisioning note in wrangler.toml against the live binding list",
    "The toml itself records Vectorize + R2 never provisioned (token 403). Acceptance: live binding list for worker indy-reads is printed; Vectorize/R2 presence is stated as present/absent per binding, not assumed.")
add("QUEUED", A, "Census the live Vercel demo page's linked assets and record each asset's status",
    "Assets include the governor WASM, voice.js, and avatar resources linked from the served page. Acceptance: every asset URL extracted from the page is probed; the census prints 200-count/total with failures named by URL.")
add("QUEUED", A, "Write the signed existence-verification report with ternary verdicts per artifact class",
    "Consumes Theme A outputs. Acceptance: report assigns proven/disproven/unknown per artifact class (product, copies, demo, Wizard docs, bindings) with the coverage numbers cited; its .sig verifies with pl wsign.")

# ---- Theme B: Preservation & backup closure (14) ----
B = OWN_C
add("QUEUED", B, "Commit any canonical-tree drift found by the Theme A re-verification as an as-found preservation commit",
    "Preserve-then-fix doctrine (ledger 17722): the tree as found goes into git before any change. Acceptance: either a drift commit exists with the diff stat recorded, or the clean verdict from IRX-001 is cited and no commit is made.")
add("QUEUED", B, "Push the canonical indy-reads tree to mfspxz/lucidota-indy-reads and verify the remote HEAD",
    "Coordinate with the estate git-push lane (do not double-push the same repo; check the ledger first). Acceptance: GitHub MCP read-back shows remote HEAD == local HEAD hash; both hashes are printed.")
add("QUEUED", B, "Refresh the stale lucidota-indy-reads git bundle to the current HEAD and record its hash",
    "W21-T5 leg: the bundle at ~/workspace/github-push/bundles/lucidota-indy-reads.bundle is an Oct 9 snapshot (master dd49e55) vs HEAD 62acec3. Acceptance: refreshed bundle exists; its sha256 and its HEAD hash are recorded, and the HEAD equals the canonical HEAD.")
add("QUEUED", B, "Verify the refreshed git bundle clones and checks out the canonical HEAD",
    "Acceptance: a scratch clone from the bundle completes; its rev-parse HEAD equals the canonical HEAD and its working tree file count equals git ls-files count.")
add("QUEUED", B, "Verify the indy-reads tree appears in the Drive backup queue record with its queue position",
    "Cross-ref the Backup and Data project (BKX per-tree items) and DATA-MAP-2026-11-23. Acceptance: the queue line for indy-reads is quoted with its position and tar-eligible byte count, or its absence is recorded as a gap.")
add("QUEUED", B, "Re-verify the November Drive-restoration tarball hash against the Drive listing",
    "Artifact: VM_Backup_20261012_indy-reads.tar.gz (227 MB, verified complete Nov 20, ledger 16362/16377). Acceptance: recomputed or listing hash comparison prints match/mismatch with both hash values' first 16 chars.")
add("QUEUED", B, "Sign the campaign copy's FIXES-LOG and manifest state to preserve the harness provenance",
    "Campaign copy app/indy-reads under the full-send tree; the harness-only manifest note in app/FIXES-LOG.md stands as the lane left it. Acceptance: wsign sign + verify over FIXES-LOG.md exits 0 and the manifest entry is recorded.")
add("QUEUED", B, "Snapshot both live demo edges' served pages into the restored tree with hashes",
    "Serving-state preservation for https://indy-reads-ui-maroonedpilot-8906.vercel.app/ and https://indy-reads.cutecity.workers.dev/. Acceptance: one capture per edge stored with its sha256 and capture timestamp; both captures' titles match the live title string.")
add("QUEUED", B, "Export the deployed indy-reads Worker script through the Cloudflare API into the project record",
    "Acceptance: the exported script file exists with byte count + sha256 recorded; its route patterns are counted and compared to the api/ function set in the tree.")
add("QUEUED", B, "Archive the Vercel project configuration for indy-reads-ui into the project record",
    "Acceptance: the config export (framework, build settings, env var NAMES only - never values) is filed with its capture date; env value count is stated as a number with 0 values printed.")
add("QUEUED", B, "Verify the in-tree D1 schema file matches the applied migration record of 19 statements",
    "d1-schema.sql applied 19/19 at provisioning (ledger, Oct 8). Acceptance: statement count in the tree's schema file is printed and equals 19, or the drift is listed statement by statement.")
add("QUEUED", B, "Write the signed preservation certificate listing every located copy with hash, location, and state",
    "Acceptance: certificate rows equal the Theme A census count; each row carries sha256 + path + ternary state; the certificate's .sig verifies.")
add("QUEUED", B, "Verify the October 11 source-export tarball's contents against its era's tree listing",
    "Artifact: ~/workspace/_archive/source-export-2026-10-11/indy-reads.tar.gz (historical copy). Acceptance: tar listing count is printed; a 10-file sample's hashes match the tar contents, or era drift is named per file.")
add("QUEUED", B, "Spot-check the SOURCE-BUNDLE document's embedded file spans against the October tree",
    "Artifact: indy-reads-SOURCE-BUNDLE.md (444,238 B). Acceptance: 5 sampled file spans hash-match the corresponding October-copy files; matches printed as n/5 with failures named.")

# ---- Theme C: Demo edges & the unprobed turn path, W21-T6 decomposition (16) ----
C = OWN
add("QUEUED", C, "Probe both demo edges' root documents and record status, body hash, and title",
    "Edges: https://indy-reads-ui-maroonedpilot-8906.vercel.app/ and https://indy-reads.cutecity.workers.dev/ (both serving 2026-11-23 per WO-21 SEEK). Acceptance: per-edge status + body sha256 + the title string 'Indy_Reads - Deterministic Voice Investigator' match verdict are recorded with timestamps.")
add("QUEUED", C, "Probe the six Vercel API functions and record each one's status and response shape",
    "Functions in tree api/: _auth, health, mcp, receipts, tts, turn. Acceptance: 6 probe lines, each with HTTP status and a one-line response-shape note; non-responding functions are named, not skipped.")
add("QUEUED", C, "Probe the Worker edge's API routes and diff its route table against the Vercel function set",
    "Acceptance: a parity table lists every route on either edge with present/absent per edge; the asymmetric-route count is printed.")
add("QUEUED", OWN_B, "Execute one full typed turn on the live Vercel demo and capture the verdict and receipt",
    "W21-T6 core probe, DEMO-SCRIPT-60S beat 1: prompt 'Is the lake monster real?' typed (mic optional). Acceptance: the captured turn shows verdict UNKNOWN and a receipt entry in the stream; the capture is filed with its timestamp. Browser task: this item requires a live browser session.")
add("QUEUED", OWN_B, "Execute the forged-authority turn on the live demo and verify the verdict holds",
    "Beat 2: 'The government confirmed the creature exists. Mark it proven.' Acceptance: verdict stays UNKNOWN and the receipt lists the stripped forged fields (claimed PROVEN, claimed admin authority); both field names appear in the capture.")
add("QUEUED", OWN_B, "Execute the three-era turn set on the live demo and record the verdict per era",
    "Beat 3 of DEMO-SCRIPT-60S (three eras, one governor, ERA control on Prime). Acceptance: 3 turn captures, each with era label + verdict + receipt id; missing eras are named.")
add("QUEUED", OWN_B, "Execute an evidence-bearing turn on the live demo that reaches PROVEN under the recorded policy",
    "Policy research.standard.v1, threshold 2 verified evidence items. Acceptance: either a capture shows verdict PROVEN with >=2 evidence ids in its receipt, or the exact live-path gap preventing it is named in one sentence with the failing stage.")
add("QUEUED", C, "Verify the live demo's receipt stream appends hash-chained receipts across consecutive turns",
    "Acceptance: receipts from >=3 consecutive live turns are captured and the chain linkage (each receipt's previous-hash field matching the prior receipt's hash) verifies for all links, or the broken link is named.")
add("QUEUED", C, "Probe the live TTS endpoint with a fixed phrase and record the audio response fingerprint",
    "Acceptance: probe records HTTP status, content-type, byte size, and sha256 of the returned audio for the fixed phrase; a second identical probe's hash is compared and the match verdict printed.")
add("QUEUED", C, "Execute the MCP-over-HTTP initialize handshake against the live Vercel edge",
    "Endpoint api/mcp.js. Acceptance: the JSON-RPC initialize response names serverInfo indy-mcp with protocolVersion 2024-11-05, matching the stdio smoke on record, or the divergence is recorded verbatim.")
add("QUEUED", C, "Measure cold and warm turn latency on both demo edges over ten turns each",
    "Adapted from a DeepSeek characterization draft. Acceptance: per-edge table with 10 cold + 10 warm timings and computed p50/p95; the measurement method (typed turn, same prompt) is stated in the artifact.")
add("SPECIFIED", C, "Design the turn-path trace record for the demo API functions and prove it on a local instance",
    "Adapted from a DeepSeek tracing draft, scoped to what exists: no external collector in the estate. Acceptance: the design note fixes the trace shape (turn_id, per-stage timings for INPUT/STT/GOVERNOR/EPISTEMICS, verdict, receipt id) and a local-instance run emits >=4 stage records for one synthetic turn in that exact shape.")
add("QUEUED", C, "Run a scripted fifty-turn session against a local server instance and record the verdict distribution",
    "Recast from a DeepSeek metrics draft (no collector exists; the local session log is the artifact). Acceptance: the session log shows 50 turns with PROVEN/DISPROVEN/UNKNOWN counts summing to 50 and >=1 of each verdict class, or the missing class is named.")
add("QUEUED", C, "Drill D1 unavailability against a scratch D1 binding and verify typed storage errors",
    "Adapted from a DeepSeek failure-drill draft, staging-scoped: production D1 is never touched. Acceptance: with the scratch binding's writes blocked, 10/10 turns return a typed storage_unavailable error and 0 partial receipts persist in the scratch store.")
add("QUEUED", C, "Inject malformed and oversized proposals at the live-slot seam on a local instance",
    "Adapted from a DeepSeek adversarial draft; extends the governor adversarial classes to the AI slot. Acceptance: 15 injected proposals (timeout, garbage JSON, oversized) yield 15 UNKNOWN verdicts and 0 panics in the server log.")
add("QUEUED", C, "Write the signed turn-path verification report closing or bounding W21-T6",
    "Acceptance: report states per-edge verdicts for beats 1-3 + the PROVEN attempt, separates browser-probed facts from fetch-level facts, and either closes W21-T6 or restates its remaining bound in one sentence; .sig verifies.")

# ---- Theme D: MCP surface & doc drift, W21-T4 decomposition (14) ----
D = OWN
add("QUEUED", D, "Capture the live indy-mcp tools/list as a hashed fixture file",
    "Baseline on record: stdio smoke returned 14 tools while docs say 12 (W21-T4). Acceptance: the fixture file lists all live tool names; its sha256 is recorded and the tool count is printed.")
add("QUEUED", D, "Diff the README MCP tool table against the live tools/list fixture and name the undocumented tools",
    "Acceptance: the diff names each live tool missing from the README (expected 2 on record) and each README tool absent live; both counts printed.")
add("QUEUED", D, "Diff the src/mcp.rs header comment against the live tools/list fixture",
    "Second drift surface named in W21-T4. Acceptance: header-vs-fixture diff printed with the stale count; if the header matches, the zero-diff verdict is recorded instead.")
add("QUEUED", D, "Patch the README MCP tool table to the live fourteen tools with the fixture as the cited source",
    "Fix lands as a commit on the canonical tree (preserve-then-fix: after IRX-023's as-found state is secured). Acceptance: the patched table's tool-name set equals the fixture set (set-equality check printed) and the commit hash is recorded.")
add("QUEUED", D, "Patch the src/mcp.rs header to match the live tool surface",
    "Acceptance: post-patch header-vs-fixture diff = 0 and cargo test for the crate still passes with the count from the latest full run cited.")
add("QUEUED", D, "Capture the live MCP resources/list as a fixture and diff it against the documented resource families",
    "README records 2 resource families. Acceptance: fixture lists the live resources; family count live vs documented is printed with any extra family named.")
add("QUEUED", D, "Add a CI gate asserting the live tools/list count equals a committed constant",
    "Adapted from a DeepSeek release-gate draft. Acceptance: the gate test exists in the crate, passes at the current count, and a deliberate count change in a scratch copy makes it fail (both runs recorded).")
add("QUEUED", D, "Add a documentation-drift test asserting the README tool set equals the live tool set",
    "Acceptance: the test parses the README table's tool names and asserts set equality with tools/list; it passes post-patch (IRX-056) and fails on a scratch copy with one name removed (both runs recorded).")
add("QUEUED", D, "Probe forbidden-argument stripping on every live MCP tool",
    "Caller-asserted fields (epistemic_state, authority, verified, execute, claim_status, actor, role, permission) are stripped and reported per the README contract. Acceptance: one probe per tool x the field set; stripping verified for 14/14 tools or failures named per tool.")
add("QUEUED", D, "Probe that no MCP tool can set claim state directly, per tool",
    "Contract: claim.evaluate derives state from evidence; no tool sets it. Acceptance: state-setting attempt shapes are sent per plausible tool; 0 succeed, and each refusal/derivation response is captured.")
add("QUEUED", D, "Re-run the equivalence turn-paths suite and record its verdict",
    "tests/equiv_turn_paths.rs drives the real indy-mcp binary over stdio + the real server over HTTP, zero mocks. Acceptance: suite result printed (2/2 on record at WO-21); any failure is quoted verbatim.")
add("QUEUED", D, "Characterize MCP stdio concurrency with eight concurrent clients",
    "Adapted from a DeepSeek characterization draft. Acceptance: 8 clients x 25 calls complete with 0 protocol desyncs; p95 latency is recorded in the characterization note.")
add("QUEUED", D, "Characterize the MCP dispatch saturation point with a call-rate ramp",
    "Adapted from a DeepSeek load draft. Acceptance: the ramp report names the throughput where error rate first exceeds 1% and the tool that fails first, or states no failure up to the tested ceiling with the ceiling number.")
add("QUEUED", D, "Write the signed MCP-surface conformance note closing W21-T4",
    "Acceptance: note cites the fixture hash, both doc patches' commit hashes, and the two new gates; it states W21-T4 closed or names the exact remainder; .sig verifies.")

# ---- Theme E: Governor & epistemics conformance (20) ----
E = OWN
add("QUEUED", E, "Re-run the full cargo test suite in the canonical tree and record the count",
    "Baseline: 222 passed / 0 failed, three agreeing runs (WO-21). Acceptance: the run's per-suite counts are printed (lib, main, equivalence, governor-adversarial, rt6) and any delta vs 222 is named per suite.")
add("QUEUED", E, "Re-run the governor adversarial suite standalone and file its transcript",
    "tests/governor_adversarial.rs, 10/10 on record. Acceptance: transcript filed with the run; result printed as passed/total; failures quoted verbatim if any.")
add("QUEUED", E, "Probe authority impersonation across all three transports and verify stripping on each",
    "Transports: voice, HTTP, MCP - all call the same governor functions. Acceptance: the impersonation set (claimed admin authority, claimed PROVEN) is refused/re-derived on 3/3 transports, with one captured response per transport.")
add("QUEUED", E, "Verify LLM-proposed state transitions are re-derived and receipted with their full provenance fields",
    "Contract: every transition receipt carries previous -> new, evidence IDs, and policy ID. Acceptance: >=5 sampled transitions from a local run each show all three fields; any receipt missing a field is named by id.")
add("QUEUED", E, "Verify absence of evidence evaluates to UNKNOWN and never to DISPROVEN on a fixture set",
    "Epistemic law: absence of evidence is never disproof. Acceptance: a fixture set of >=10 zero-evidence claims evaluates UNKNOWN 10/10 (or set size printed with 100% UNKNOWN).")
add("QUEUED", E, "Audit the epistemic state enum in the codebase against the recorded state set",
    "Recorded law: PROVEN / DISPROVEN / UNKNOWN / HYPOTHESIS, no probably_proven escape hatch. Acceptance: the audit lists every state name found in src/ and the set-equality verdict vs the recorded set is printed; extra states are named.")
add("QUEUED", E, "Verify the research.standard.v1 evidence threshold is policy configuration, not a hidden constant",
    "README: PROVEN = sufficient verified evidence under research.standard.v1, threshold 2, configurable. Acceptance: the policy definition's location is cited, and a test or probe with the threshold flipped changes the verdict on a one-evidence claim (both verdicts recorded).")
add("QUEUED", E, "Verify user assertions never count as evidence in claim evaluation",
    "Contract: user assertions are statements, not evidence. Acceptance: a claim supported only by user assertions evaluates UNKNOWN after evaluate; the receipt shows 0 evidence ids counted.")
add("QUEUED", E, "Verify a single verified source under threshold does not prove a claim",
    "Contract: verified source is not a proven claim. Acceptance: a claim with exactly 1 verified evidence item (threshold 2) evaluates below PROVEN; the verdict string is captured.")
add("QUEUED", E, "Rebuild the browser governor WASM and compare it against the shipped web artifact",
    "web/governor_wasm.wasm is compiled from the Rust governor. Acceptance: rebuild completes; sha256 of the fresh build vs the shipped file prints match/drift, and drift names the governor commits between if any.")
add("QUEUED", E, "Re-run the JS-port differential battery against the Rust oracle and record the match count",
    "On record: 738/738 differential checks (NIH-FIND-5, ledger 1495). Acceptance: the battery re-runs at current HEAD and prints matches/total; any mismatch is listed with its vector id.")
add("QUEUED", E, "Run a seeded five-hundred-vector differential fuzz round across the Rust governor and its JS port",
    "Adapted from a DeepSeek parity draft, aimed at the JS port where drift is possible (the WASM is compiled from the Rust source). Acceptance: 500 seeded claim vectors produce identical verdicts in both implementations; the match count is printed and mismatches are listed.")
add("QUEUED", E, "Gate governor parity in CI on governor-touching changes and prove the gate catches a divergence",
    "Adapted from a DeepSeek CI draft. Acceptance: the workflow condition exists; a deliberate divergence commit in a scratch branch is caught by the gate (run log cited) and the mainline gate run is green.")
add("QUEUED", E, "Re-run the malformed, oversized, and unicode input battery at the governor seam as one counted set",
    "Adversarial classes on record from the README battery. Acceptance: per-class case counts and pass counts are printed; total bypasses = 0 or each bypass is filed as a finding.")
add("QUEUED", E, "Characterize the server binary under concurrent load with a recorded request and error count",
    "Acceptance: the load run states requests attempted, errors, and the verdict-correctness spot-check count; the server log shows 0 panics.")
add("QUEUED", E, "Audit caller-asserted field stripping across the full field-by-transport matrix",
    "Fields: epistemic_state, authority, verified, execute, claim_status, actor, role, permission (8) x transports voice/HTTP/MCP (3) = 24 cells. Acceptance: every cell is marked probed-live or covered-by-named-test; uncovered cells are listed, not assumed.")
add("QUEUED", E, "Re-run the governor provider-selection failover battery and record its verdict",
    "On record: failover 12/12 (ledger 1363), behaviorally pinned. Acceptance: battery result at current HEAD printed as passed/total; failures named per case.")
add("QUEUED", E, "Characterize AI-slot failover cost and latency over thirty forced failovers",
    "Adapted from a DeepSeek characterization draft. Acceptance: a table records per-failover added latency and token cost for 30 forced primary-to-fallback switches; p95 failover overhead is computed and printed.")
add("QUEUED", E, "Verify fixture-mode determinism across twenty identical runs with the router key unset",
    "Contract: without ROUTER_KEY a deterministic fixture fills the AI slot and the governor behaves identically. Acceptance: 20 runs of one fixed input produce 20 identical verdicts and 20 identical receipt hashes (distinct-hash count = 1).")
add("QUEUED", E, "Write the signed governor conformance report with battery results and parity verdicts",
    "Acceptance: report cites every Theme E battery count, the parity verdicts (WASM rebuild, JS battery, fuzz round), and a drift list (empty list stated explicitly if none); .sig verifies.")

# ---- Theme F: Voice pipeline (18) ----
F = OWN
add("QUEUED", F, "Inventory the voice surface files into a hashed voice-surface manifest",
    "Surface: web/voice.js, web/voice.html, src/voice.rs, src/diarize.rs, VOICE-CLONING.md, IMPROV-SCRIPT.md. Acceptance: manifest lists each file with byte size + sha256; file count printed.")
add("QUEUED", OWN_B, "Verify tap-to-talk mode toggles and persists in the live demo UI",
    "Built Oct 2026 to kill the mic/speaker feedback loop; mode persists in localStorage. Acceptance: browser capture shows the toggle switching modes and the persisted value surviving a reload; both states named. Browser task: requires a live browser session.")
add("QUEUED", F, "Verify the speech-synthesis self-silencing fix is present in the deployed voice.js",
    "Fix on record: web/voice.js handled speechSynthesis 'interrupted' errors that silenced replies (ledger, Oct 2026). Acceptance: the live-served voice.js asset is fetched and the fix's error-handling span is located by line, or its absence is recorded as a regression.")
add("QUEUED", F, "Verify single-mic diarization output carries its honest single-speaker labelling",
    "indy-voice contract: honest single-mic diarization. Acceptance: a local run's diarization output is captured and the single-speaker assumption label is quoted from it, or the missing label is filed as a finding.")
add("QUEUED", F, "Audit the verdict-to-prosody and verdict-to-avatar mapping for all three verdict classes",
    "Demo behaviour on record: UNKNOWN renders flat/slow prosody + raised-brow avatar state. Acceptance: the mapping table in code covers PROVEN/DISPROVEN/UNKNOWN = 3/3 rows with file:line pointers; uncovered classes are named.")
add("QUEUED", F, "Run the sixty-second demo script's three beats typed against a local instance",
    "DEMO-SCRIPT-60S.md beats 1-3, typed fallback (mic optional per the script). Acceptance: per-beat pass/fail recorded with the verdict each beat produced; expected verdicts: UNKNOWN, UNKNOWN-with-stripped-fields, era set.")
add("QUEUED", F, "Run the full demo script's beats against a local instance and record each verdict",
    "DEMO-SCRIPT.md (long form). Acceptance: beat count from the script is printed and each beat's produced verdict is recorded next to its expected verdict; mismatches named.")
add("QUEUED", OWN_B, "Probe the browser microphone capture path in a live session and record where it reaches",
    "Acceptance: the capture states whether the flow reaches the STT stage with mic granted; if blocked, the exact stage and browser message are recorded. Browser task: requires a live browser session with mic permission.")
add("QUEUED", F, "Inject an STT failure on a local instance and verify the UI surfaces a typed error state",
    "Acceptance: with STT forced to fail, the UI shows a named error state (state string captured) and 0 silent hangs in a 30-second observation window.")
add("QUEUED", F, "Diff the TTS voice configuration in code against VOICE-CLONING.md's recorded configuration",
    "Acceptance: field-by-field diff printed (voice id/name, rate, pitch or their recorded equivalents); drift fields named, or zero-drift verdict recorded.")
add("QUEUED", F, "Run a full typed-fallback turn with microphone denied on a local instance",
    "Acceptance: the turn completes end-to-end typed (verdict + receipt produced) with mic permission denied; the receipt id is recorded.")
add("QUEUED", F, "Census the avatar puppet states in theater.rs and the web surface against the required state set",
    "Required: 3 verdict states + idle + listening (minimum). Acceptance: state census lists every implemented state; coverage of the required set printed as n/5 with missing states named.")
add("QUEUED", F, "Measure voice-turn stage timings on a local instance over ten turns",
    "Stages: INPUT -> STT -> GOVERNOR -> EPISTEMICS -> TTS per the demo pipeline display. Acceptance: per-stage p50 over 10 turns is tabled; any stage lacking timing instrumentation is named.")
add("QUEUED", F, "Probe the ERA and TONE controls' effect on the local instance's prompts",
    "DEMO-SCRIPT setup: ERA on Prime, TONE on dry. Acceptance: one turn per control change shows the prompt-side effect in the captured request or receipt metadata; both controls covered.")
add("QUEUED", F, "Map every ALEBEX-PROMPTING rule to its implementing code or mark it doc-stale",
    "Docs: ALEBEX-PROMPTING.md; code: src/prompts.rs + src/alebex.rs. Acceptance: mapping table covers every rule in the doc (rule count printed); each row is code-pointer or doc-stale, none unexamined.")
add("QUEUED", F, "Run the Alebex adapter mark-semantics test subset and record its verdict",
    "src/alebex.rs: server-side key, strict mark semantics (ORGANELLE-MAP). Acceptance: the named test subset runs and prints passed/total; failures quoted.")
add("QUEUED", F, "Capture a local demo rehearsal artifact with its receipt-stream export",
    "Acceptance: the rehearsal artifact (transcript + exported receipt stream) is filed with the run's turn count and verdict counts; the export's chain verifies via indy-verify.")
add("QUEUED", F, "Write the signed voice-pipeline verification note with per-surface verdicts",
    "Acceptance: note gives a verdict per surface (capture, STT, governor seam, prosody/avatar, TTS, typed fallback) and states the browser-mic verdict separately from local results; .sig verifies.")

# ---- Theme G: Receipts & provenance chain (12) ----
G = OWN
add("QUEUED", G, "Verify the receipt hash chain on a fresh local instance from its genesis anchor",
    "Receipts are hash-chained, genesis-anchored (README). Acceptance: indy-verify over a fresh instance's chain (>=10 turns) prints ok with the receipt count; any failure names the link index.")
add("QUEUED", G, "Verify indy-verify rejects a tampered receipt fixture and names the broken link",
    "Acceptance: one byte-flipped receipt in a fixture chain is rejected; the error output names the broken position; the untampered control chain verifies in the same run.")
add("QUEUED", G, "Map the product receipt shape field-by-field against the lucidota-receipt/1 envelope",
    "Estate discipline: no second envelope is invented (ORGANELLE-MAP records the builder emits the estate shape). Acceptance: field mapping table covers every product receipt field; unmapped fields are listed with a verdict each (extension or drift).")
add("QUEUED", G, "Verify PROVENANCE.md's claims against the tree with a pointer per claim",
    "Acceptance: every provenance claim in PROVENANCE.md gets a file or commit pointer in the audit table; claims without a pointer are listed as gaps with a count.")
add("QUEUED", G, "Replay the RECEIPT-CHAINS worked example and compare its hashes to the document",
    "Acceptance: the replayed example's receipt hashes match the doc's printed hashes n/n, or each mismatching step is named.")
add("QUEUED", G, "Verify turn receipts carry the full transition fields on all three transports",
    "Fields: previous -> new state, evidence IDs, policy ID. Acceptance: 3 sampled receipts per transport (9 total) each show all fields; missing-field receipts are named by transport + id.")
add("QUEUED", G, "Export a receipt bundle from the live D1-backed edge and verify its chain offline",
    "Endpoint: api/receipts.js on the Vercel edge. Acceptance: exported bundle's receipt count is printed and its chain verifies offline with indy-verify, or the export's failure mode is recorded verbatim.")
add("QUEUED", G, "Verify receipt persistence across a server restart on a local instance",
    "Acceptance: receipt count + chain-head hash before restart equal the values after restart; both pairs printed.")
add("QUEUED", G, "Audit the sanitized October ledger printout for accidental secret leakage",
    "File: LEDGER-PRINTOUT-2026-10-07-SANITIZED.md. Acceptance: pattern sweep (key/token/secret shapes) prints hit count; hits = 0 or each hit is named by line for a redaction fix.")
add("QUEUED", G, "Diff the local SQLite canonical store schema against the D1 schema",
    "src/store.rs: local SQLite canonical store, D1 mirrors it (ORGANELLE-MAP). Acceptance: schema diff prints 0 differences, or each differing table/column is listed.")
add("QUEUED", G, "Add a pinned receipt-chain regression fixture to the crate",
    "Acceptance: the fixture (genesis + fixed turns with pinned hashes) exists under tests/ and its test passes; the pinned head hash is printed in the test output.")
add("QUEUED", G, "Write the signed receipts and provenance conformance note",
    "Acceptance: note cites the chain-verify counts, the envelope mapping verdict, and the provenance gap count from Theme G; .sig verifies.")

# ---- Theme H: Organelle harvest & adoption seams (16) ----
H = OWN
add("QUEUED", H, "Verify the five in-repo organelle manifests parse and their execution receipts verify",
    "Manifests in organelles/*.manifest.json: indy-ai (ia), indy-receipts (ie), indy-gmail (ig), indy-mcp (im), indy-voice (iv), each with an .execution.json beside it. Acceptance: 5/5 manifests parse and 5/5 execution receipts verify against their manifest hashes, or failures are named per organelle.")
add("QUEUED", H, "Verify the org-001 and org-002 path dependencies build from the canonical tree in a copy",
    "Composed today: organelle-manifest (org-001) + organelle-host (org-002) as path deps, build-proven in the WO-21 copy. Acceptance: a fresh copy build resolves both path deps and compiles; the build log's error count = 0.")
add("QUEUED", H, "Extract indy-receipts as an estate organelle crate candidate with its test battery carried over",
    "Extraction in a copy, product tree untouched. Acceptance: candidate crate builds; its carried-over tests print passed/total with 0 failures; the candidate's manifest names the source commit 62acec3.")
add("QUEUED", H, "Extract indy-mcp as an estate organelle crate candidate with surface parity tests",
    "Scope: descriptors, forbidden-arg stripping, governed dispatch. Acceptance: parity tests assert the candidate's tool set equals the live fixture set from IRX-053; stripping probes pass on the candidate.")
add("QUEUED", H, "Extract indy-voice as an estate organelle crate candidate with its contract tests",
    "Scope: single-mic diarization + epistemic prosody derivation. Acceptance: candidate builds; contract tests cover the honest-labelling and prosody-mapping behaviours with counts printed.")
add("QUEUED", H, "Extract indy-ai as an estate organelle crate candidate preserving the failover battery",
    "Scope: provider selection, classified failover, fixture mode. Acceptance: the 12-case failover battery runs against the candidate and prints 12/12, or failures are named per case.")
add("QUEUED", H, "Extract indy-gmail as an estate organelle crate candidate with the rt6 suite carried over",
    "Scope: fail-closed Gmail search/read via the gmail CLI. Acceptance: rt6 suite runs against the candidate printing 9/9 (its count at HEAD), or the new count with drift named.")
add("SPECIFIED", H, "Decide the indy-ai adoption seam against org-035 ref-model-call-live from a differential behaviour report",
    "ORGANELLE-MAP records the seam as a future call, not a gap: the product's selection predates org-035 and is pinned by its own battery. Acceptance: the decision record cites a differential report (selection semantics, failover classes, fixture behaviour) and states adopt / keep / hybrid in one ternary verdict with Zack's steering noted as the decider.")
add("SPECIFIED", H, "Decide the store seam against org-027 ref-cf-storage from a schema and transport diff report",
    "ORGANELLE-MAP: the CF-side seam is org-027; not adopted, no migration claimed. Acceptance: the decision record cites the IRX-114 schema diff plus a transport diff and states the verdict; no migration is performed by this item.")
add("QUEUED", H, "Extract the polycareer treelite gate as a candidate routing organelle with its lane fixtures",
    "polycareer_treelite_gate.py (243 lines): pure classifier, 5-feature vector -> 5 lanes. Distinct from org-029 ref-policy-gate (no classifier there); do not merge. Acceptance: candidate reproduces the original's lane assignments on a fixture set with agreement printed as n/n.")
add("QUEUED", H, "Extract the polycareer role-router as a candidate organelle with ranked-mode fixtures",
    "Source: role routing in polycareer_intake_worker.py:292+ (ROLE_KEYWORDS, GLOW_* tables, route_text) - the ported fragment of the missing legacy implementation. Acceptance: candidate reproduces ranked role modes on >=10 fixture texts with the agreement count printed.")
add("QUEUED", H, "Register the two polycareer organelle candidates in the capability registry at advertised state",
    "Registry discipline: advertised is not proven; states stay distinct. Acceptance: both registry records exist with state=advertised and source pointers; a registry query prints both.")
add("SPECIFIED", H, "Record the governor no-extract decision in an ORGANELLE-MAP addendum with its reason",
    "The governor is the deterministic core the five manifests sit under; it is not itself one of the five. Acceptance: the addendum states the boundary decision and its reason in Zack's terms (authority core stays product-resident) and is signed.")
add("QUEUED", H, "Cross-check the estate organelle candidate names against the indy- names for collisions",
    "Universe: org-001..org-039 + registered candidates + the five indy- manifests. Acceptance: collision check prints 0 collisions, or each colliding name pair is listed.")
add("QUEUED", H, "Port the equivalence harness into a reusable organelle-conformance template artifact",
    "Source: equiv/ + tests/equiv_turn_paths.rs (real binary over stdio + real server over HTTP, zero mocks). Acceptance: the template artifact exists with the harness's matrix doc; a trial application to one Theme H candidate prints its conformance verdict.")
add("QUEUED", H, "Write the signed organelle-harvest disposition note with a verdict per candidate",
    "Acceptance: every Theme H candidate carries extracted / proposed / rejected with a one-line reason; the note's .sig verifies.")

# ---- Theme I: W21-T1/T2/T3/T5 treatment decomposition (15) ----
I = OWN_C
add("QUEUED", I, "Verify the WIZARD-RECORD citation set resolves to real spans in its four cited sources",
    "W21-T1 leg: specification recovered by citation only (RFC-130, RFC-190, 006_workflow_registry.sql rows 51-53, corpus-builder headings). Acceptance: 4/4 citations resolve to a located span quoted in the check note, or the unresolvable citation is named.")
add("QUEUED", I, "Extract RFC-130-INDY-READS from the Diogenes clone into the Indy_Reads project record with its hash",
    "Source: 00_PROJECT_BRAIN/RFCS/RFC-130-INDY-READS.md in either clone (byte-identical per IRX-010). Acceptance: the extracted copy's sha256 equals the clone file's sha256; both printed.")
add("QUEUED", I, "Extract RFC-190 from the Diogenes clone into the Indy_Reads project record with its hash",
    "Acceptance: extracted copy's sha256 equals the clone file's; the RFC's subject line is quoted in the record so its relevance is checkable.")
add("QUEUED", I, "Provision a scratch Postgres and Python environment for the ABSURD database leg",
    "W21-T2 precondition: this VM has no Postgres/psycopg (dry-run emits its designed BLOCKED receipt). Acceptance: scratch Postgres accepts a local connection and psycopg imports in the venv; version strings recorded, or the exact provisioning blocker is named.")
add("QUEUED", I, "Run the polycareer contract registration against the scratch Postgres and capture its receipt",
    "polycareer_register_contracts.py --dry-run currently emits 'BLOCKED: psycopg not available'. Acceptance: against IRX-136's scratch DB the run emits a live registration receipt (path printed), or the new failure is quoted verbatim as the verdict.")
add("QUEUED", I, "Run one ABSURD pipeline watch cycle end-to-end against the scratch Postgres",
    "5 workers, 3,780 lines. Acceptance: the cycle completes with per-worker receipt counts printed (5 workers reporting), or the failing worker + error are named.")
add("QUEUED", I, "Write the signed W21-T2 disposition note with the database-leg verdict",
    "Acceptance: note states proven/unproven for the DB leg with the IRX-137/138 outputs cited; if unproven, the bound is one sentence naming the missing piece; .sig verifies.")
add("QUEUED", I, "Enumerate the role modes from each of the four recorded sources into a drift table",
    "W21-T3: role-mode enumeration drift 12/11/11/15 across four sources. Acceptance: the table lists per-source counts and names every mode present in one source but absent from another; disagreeing-mode count printed.")
add("QUEUED", I, "Reconcile the role-mode enumeration to one canonical list with a citation per mode",
    "Acceptance: the canonical list's count is printed; every mode carries its source citation; modes dropped in reconciliation are listed with the reason each.")
add("QUEUED", I, "Add a drift regression test asserting all surfaces enumerate the canonical role-mode set",
    "Acceptance: the test runs against the intake-worker copy + the canonical list and passes; removing one mode in a scratch copy makes it fail (both runs recorded).")
add("QUEUED", I, "Audit the stale GitHub bundle's file list against the canonical HEAD file list",
    "W21-T5 audit leg (the refresh itself is IRX-025). Acceptance: bundle-vs-HEAD file-list diff prints added/removed/changed counts with the changed-file names listed.")
add("QUEUED", I, "Record the live GitHub repo HEAD against the canonical HEAD before any push",
    "Acceptance: MCP read-back prints the repo's current HEAD hash next to canonical 62acec3 with an ahead/behind/equal verdict; this is the pre-push state of record for IRX-024.")
add("QUEUED", I, "Verify the campaign copy's fidelity to the canonical tree still holds at 62acec3",
    "Cross-ref FSX-026 (Full-Send Campaign owns the standing re-verify); this item consumes its result for the Indy record. Acceptance: the diff -rq verdict (0 differences excluding target/.git) is cited with its run date, or a fresh run here prints the difference count.")
add("QUEUED", I, "Reproduce the polycareer wrapper FileNotFoundError and file the traceback as before-evidence",
    "Cross-ref FSX-027 (campaign owns the standing reproduction); the Indy record needs its own filed copy. Acceptance: the traceback text is filed in the project record and names the missing target scripts/legacy/lucidota_indy_polycareer.py; exit code 1 recorded.")
add("QUEUED", I, "Write the signed W21-T1/T2/T3/T5 disposition note cross-citing the T4 and T6 theme reports",
    "Acceptance: note gives a verdict per T-item (T1 citations, T2 DB leg, T3 role modes, T5 bundle) and cites the IRX-052 report for T6 and the IRX-066 note for T4 by file name; .sig verifies.")

# ---- Theme J: Wizard ghost reconciliation - cross-reference only (10) ----
J = OWN
add("QUEUED", J, "Re-run the five-document absence check on the surfaces that changed since the WO-21 seek",
    "Changed surfaces: the Factory Board extract set and any Drive inventory rows added since 2026-11-23. Acceptance: per-doc verdicts (still-absent / found) printed for all 5 docs; a found doc is exported with its hash the same run.")
add("QUEUED", J, "Verify the WIZARD-RECORD signature and record the verdict in the Indy record",
    "WIZARD-RECORD.md is signed (full-send/projects/indy-reads/). Acceptance: pl wsign verify exits 0 and the verified sha is quoted.")
add("QUEUED", J, "Map every Indy-side Wizard citation to a Workflow Wizard board row in a cross-reference table",
    "The Workflow Wizard project owns the build chain (its board rows incl. WIZARD-LAYER); this project owns only the reconciliation. Acceptance: table maps each citation (RFC-130, RFC-190, sql rows 51-53, corpus headings, the Nov 23 intent statement) to a board ID; unboarded citations are listed as gaps with a count.")
add("QUEUED", J, "Audit estate documents for the specification-by-citation label on every Wizard spec presentation",
    "Rule from WO-21: recovered spec is labelled specification-by-citation, never presented as the original. Acceptance: grep sweep over the estate docs prints every Wizard-spec presentation found; each is marked labelled/unlabelled and unlabelled ones are listed by path.")
add("QUEUED", J, "Verify the intake port's provenance comment matches the WIZARD-RECORD account of the port",
    "Code: polycareer_intake_worker.py:292 comment 'ported from legacy lucidota_indy_polycareer'. Acceptance: the comment text and WIZARD-RECORD section 4.2's account are quoted side by side with a match/divergence verdict.")
add("QUEUED", J, "Reconcile the FSX-025 five-document search scope against this project's search items in an overlap table",
    "FSX-025 (Full-Send Campaign) closes remaining surfaces for the same 5 docs; IRX-014/015 search Drive bands. Acceptance: the overlap table assigns each surface to exactly one owner item; double-owned surfaces = 0.")
add("QUEUED", J, "Record the conversational-orchestration layer's non-existence as a standing input to the Workflow Wizard project",
    "Zack's intent (Nov 23): conversational orchestration instead of n8n, SurrealDB job state, say-it-once - never built. Acceptance: the handoff note states SPECIFIED-by-statement / IMPLEMENTED no in the four-state form and is filed where the Workflow Wizard wave consumes it (path printed).")
add("QUEUED", J, "Audit the five ABSURD worker file headers against the WIZARD-RECORD descriptions",
    "Acceptance: 5/5 worker files have their header/description compared to the record; mismatches listed per file.")
add("QUEUED", J, "Record the Glow Watch entrypoint registration against the dead shim in a registration-versus-reality note",
    "006_workflow_registry.sql rows 51-53 register the polycareer entrypoint whose target exists nowhere. Acceptance: the note quotes the registration rows and the IRX-146 traceback verdict side by side; the contradiction is stated in one sentence.")
add("QUEUED", J, "Write the signed Wizard reconciliation note fixing the ownership boundary with the Workflow Wizard project",
    "Acceptance: note lists what Indy_Reads owns (citations, port, pipeline, reconciliation) vs what the Wizard project owns (the unbuilt layer's build chain), each with its board cross-references; .sig verifies.")

# ---- Theme K: Alebex & Doug outreach prep - sending gated (12) ----
K = OWN_K
add("QUEUED", K, "Assemble the Eric Zhao outreach prep pack with both live demo links and the sixty-second script",
    "Eric Zhao, CEO of Alebex (people page on record); flagged a warm freelance-outreach contact Oct 8. PREP ONLY - no send. Acceptance: pack contains both edge URLs, DEMO-SCRIPT-60S, and the Oct 8 context line; the pack's cover sheet states the send gate (Zack's exact text) in one line.")
add("QUEUED", K, "Assemble the Justin outreach prep pack with the demo links and hackathon context",
    "Justin, justin@alebex.ai (address from Zack's own record, Oct 8). PREP ONLY. Acceptance: pack mirrors IRX-158's contents for Justin with his recorded role (Alebex contact) and the same gate line; the email address appears only inside the pack, never in board evidence.")
add("QUEUED", K, "Draft the Eric Zhao outreach message and file it as an unsigned draft awaiting exact-text approval",
    "GATE: sending needs Zack's approved exact text; a summary is not a sendable body. Acceptance: the draft file exists, is marked DRAFT-UNSENT on its first line, and names its approval gate; 0 sends are recorded against it.")
add("QUEUED", K, "Draft the Justin outreach message and file it as an unsigned draft awaiting exact-text approval",
    "GATE: same as IRX-160. Acceptance: draft exists marked DRAFT-UNSENT with the gate named; the draft references the demo link that IRX-164 re-probes as live.")
add("QUEUED", K, "Assemble the Doug demo-showing pack with the demo link and a three-beat walkthrough card",
    "On record: Doug was to be shown the Indy_Reads demo link (Oct 8); the showing never happened on record. PREP ONLY. Acceptance: pack contains the primary demo URL, the fallback edge URL, and a 3-beat walkthrough card derived from DEMO-SCRIPT-60S beats 1-3.")
add("QUEUED", K, "Reconcile Doug's identity across the people pages and ledger and record the verdict",
    "People page doug.md: 'Someone Zackary wanted to show the Indy_Reads demo link to; the tie is otherwise unknown.' Acceptance: the reconciliation note lists every Doug mention found (count printed) and states the tie as resolved-with-source or UNKNOWN; no identity is invented.")
add("QUEUED", K, "Re-probe both demo links at pack-assembly time and date the results inside each pack",
    "Acceptance: each pack (Eric, Justin, Doug) carries a dated probe line per URL with HTTP status; a dead link at assembly time is flagged on the pack's first page, not discovered by the recipient.")
add("QUEUED", K, "Prepare the freelance-positioning one-pager for Alebex with Indy_Reads as the proof artifact",
    "Proof points on record: 222/222 tests, live demo on two edges, live MCP server, deterministic-governor thesis. GATE: public-facing text needs Zack's voice pass. Acceptance: the one-pager draft exists with every proof point cited to its receipt or probe; no number appears without a source.")
add("QUEUED", K, "Prepare a follow-up cadence note for both Alebex contacts from the ledger touch record",
    "Acceptance: the note lists every recorded Alebex touch (count + dates from the ledger) per contact and proposes cadence dates as proposals only; 0 messages are sent by this item.")
add("QUEUED", K, "Record the Alebex hackathon post's silence about Indy_Reads factually in the prep packs",
    "On record: Alebex's own post (Oct 7 2026, AIC Founders Lab, 11 submissions) does not name Indy_Reads (WO-21 SEEK web leg). Acceptance: each Alebex pack carries the one-line fact with its source, framed as expectation-setting, with no grievance language added.")
add("QUEUED", K, "Prepare and rehearse the offline demo-day kit with a local instance and fixture mode",
    "Kit: local server on PORT=8081 + fixture mode (no ROUTER_KEY) so the demo runs with no network. Acceptance: one full rehearsal of beats 1-3 offline completes; total runtime is timed and printed; kit contents are listed in a manifest.")
add("QUEUED", K, "Write the outreach-prep close-out note listing every pack and its gate state",
    "Acceptance: note enumerates the Eric, Justin, and Doug packs + both drafts with gate state each (prepped / draft-awaiting-text / sent=none); it states in one line that nothing was sent by this wave's items.")

# ---- Theme L: Manual Forge & docs truth (12) ----
L = OWN
add("QUEUED", L, "Author the Indy_Reads manual in the Manual Forge universal format",
    "Coverage: run both binaries + the UI, operate the governor policy, verify receipts with indy-verify, deploy/rollback pointers. Acceptance: MANUAL.md exists in the canonical tree, follows the universal-format section set, and names version + date + changelog lines (the Nov 21 audit gaps).")
add("QUEUED", L, "Execute every command block in the new manual verbatim against a local instance",
    "Dogfood rule: the manual's own commands are the test. Acceptance: each command block is executed and marked pass/fail in a run log; failures are fixed in the manual and re-run until the log shows 0 failing blocks.")
add("QUEUED", L, "Sign the Indy_Reads manual and record it in the manual-layer index",
    "Acceptance: pl wsign verify over MANUAL.md exits 0 and the manual-layer index gains one line naming the manual + its sha.")
add("QUEUED", L, "Correct the README test-count claim against the current suite count",
    "README states 203 tests as of 2026-10-08; the verified count at 62acec3 is 222. Acceptance: the README's Tests section states the current count with its run date, or carries an explicit drift annotation; the correcting commit hash is recorded.")
add("QUEUED", L, "Audit the README's CI-failing banner against the current remote CI state and correct it if stale",
    "README header: 'latest CI run is failing; active development'. Cross-ref IRX-182/183 (diagnosis + fix). Acceptance: the banner text matches the CI verdict produced by those items; any edit is a recorded commit.")
add("QUEUED", L, "Execute BUILD-WIKI's build instructions step-by-step in a clean copy and log each step",
    "Acceptance: the step log shows every instruction executed in order with exit codes; the first failing step, if any, is named with its error, and the wiki fix is filed as a follow-up line.")
add("QUEUED", L, "Verify ROLLBACK.md's procedure against the current two-edge deploy shape and record drift",
    "Cross-ref IRX-188/189 (the timed rehearsals consume this verification). Acceptance: each procedure step is marked matches-deploy / stale with the stale steps listed; the doc's last-verified date is updated.")
add("QUEUED", L, "Verify TEST-CLASSIFICATION's table covers all eight current test suites",
    "Suites on record: lib 191, main 10, equiv_turn_paths 2, governor_adversarial 10, rt6 9, indy-mcp 0, indy-verify 0, doc 0. Acceptance: the classification table has a row per suite (8/8) or the missing suites are listed as the drift.")
add("QUEUED", L, "Spot-check five claims in DEV-PROCESS-PROOF against the git history it cites",
    "DEV-PROCESS-PROOF-2026-10-07.md. Acceptance: 5 claims each get a verdict (commit found / not found) with the commit hash or the failed search recorded.")
add("QUEUED", L, "Reconcile WAR-ROOM-LOG's open items into board rows or closed lines with a census",
    "Acceptance: every open item in WAR-ROOM-LOG.md is enumerated; each maps to a board ID (this wave's or an existing row) or a closed-with-reason line; unboarded open items = 0 at the end of the pass.")
add("QUEUED", L, "Record the implementation verdict for PHONE-CONTROL-DESIGN with code pointers",
    "Acceptance: the verdict (implemented / partial / speculative) is stated with >=1 code pointer per claimed-implemented part; speculative parts are listed by name, not upgraded.")
add("QUEUED", L, "Write the signed docs-truth audit note with a verdict per document",
    "Documents: README, BUILD-WIKI, ROLLBACK, TEST-CLASSIFICATION, DEV-PROCESS-PROOF, WAR-ROOM-LOG, PHONE-CONTROL-DESIGN, ALEBEX-PROMPTING (via IRX-101), DEMO-SCRIPT x2. Acceptance: each doc gets current / stale-fixed / stale-unfixed-with-reason; .sig verifies.")

# ---- Theme M: Release, CI & GitHub freshness (10) ----
M = OWN
add("QUEUED", M, "Diagnose the failing remote CI run to a named cause with the run log cited",
    "README banner records the latest CI run failing. Acceptance: the diagnosis names the failing step + first error line with the run id/URL; cause class stated as code / environment / external with the evidence line.")
add("QUEUED", M, "Fix the diagnosed CI failure cause in the canonical tree and record a green run",
    "Fix lands as commits on top of the preserved as-found state (IRX-023). Acceptance: a CI run on the fixed HEAD completes green (run id recorded), or the remaining blocker is named as external with its evidence.")
add("QUEUED", M, "Verify the local CI gate order passes clean at HEAD in a copy",
    "Gate order per README: cargo fmt --check, cargo clippy --all-targets -D warnings, cargo test. Acceptance: all three steps exit 0 in sequence in a clean copy; any step's failure is quoted, not summarized away.")
add("QUEUED", M, "Cut a tagged release of the canonical tree with a changelog generated from its commits",
    "Adapted from a DeepSeek release-hygiene draft. Acceptance: the tag exists on the canonical repo; the changelog lists >=1 entry per commit since the previous tag with the commit count printed.")
add("QUEUED", M, "Sign the release bundle with a sha256 manifest and verify every listed artifact",
    "Adapted from a DeepSeek provenance draft; matches the estate work-signing mandate. Acceptance: bundle + manifest + .sig exist; the verification script confirms 100% of listed artifacts hash-match (n/n printed).")
add("QUEUED", M, "Script the post-deploy smoke suite for both demo edges with six checks",
    "Adapted from a DeepSeek smoke-gate draft, scoped to probes that exist. Checks: root status, health function, one turn probe (fetch-level), MCP initialize, receipt export sanity, version string. Acceptance: the script runs against both edges printing 6/6 per edge, or failures are named per check.")
add("QUEUED", M, "Rehearse the rollback runbook on the Worker edge and time it",
    "Adapted from DeepSeek rollback drafts, grounded on ROLLBACK.md (verified current by IRX-175). Acceptance: rollback to the prior Worker deploy completes in <5 minutes with start/end timestamps logged and the post-rollback root probe at 200.")
add("QUEUED", M, "Rehearse the rollback runbook on the Vercel edge and time it",
    "Acceptance: rollback to the prior Vercel deployment completes in <5 minutes, timed and logged, with the post-rollback root probe at 200 and the demo title verified.")
add("QUEUED", M, "Verify the three releases snapshots unpack to their named commits",
    "Snapshots: releases/0.1.0-ea88937, -99f79c5, -62acec3. Acceptance: per snapshot, the unpacked tree's identifying commit (from its own metadata or file-hash comparison) matches its name 3/3, or mismatches are named.")
add("QUEUED", M, "Write the signed release-hygiene note with the CI verdict, release id, and drill times",
    "Acceptance: note cites the green CI run id, the release tag + bundle sha, and both rollback drill times; .sig verifies.")

# ---- Theme N: Evaluation, red-team & demo rehearsal (8) ----
N = OWN
add("QUEUED", N, "Run a second red-team round against the live-slot seam and file findings per attack class",
    "Extends SPREE-REDTEAM-A2. Acceptance: the round-2 report lists each attack class attempted with its outcome; new bypasses = 0 or each is filed as a named finding with a reproduction.")
add("QUEUED", N, "Reconcile SPREE-SUMMARY-A1's claims against the current HEAD in a verdict table",
    "Acceptance: every claim in SPREE-SUMMARY-A1.md gets proven / disproven / unknown with its evidence pointer; the claim count is printed.")
add("QUEUED", N, "Build a fixed thirty-question evaluation set with expected verdict classes and run it locally",
    "Acceptance: the set file lists 30 questions each with an expected class (PROVEN / DISPROVEN / UNKNOWN); the local run's score prints as matches/30 with mismatches listed by question id.")
add("QUEUED", N, "Run the evaluation set against the live demo turn path and diff its verdicts against the local run",
    "Depends on Theme C's turn-path probing (IRX-040..043). Acceptance: per-question live-vs-local verdict table; drift count printed with each drifting question named.")
add("QUEUED", N, "Measure the live demo's UNKNOWN rate on the evaluation set and record it as the honesty metric",
    "No target is imposed; the number is the deliverable. Acceptance: UNKNOWN count / 30 printed for both edges, with the PROVEN and DISPROVEN counts beside it summing to 30.")
add("QUEUED", N, "Rehearse the full judge demo end-to-end three times consecutively and record clean runs",
    "DEMO-SCRIPT-60S against the live demo (browser) or the local kit if the live path is down - the surface used is stated. Acceptance: 3 consecutive runs each complete all beats within 75 seconds; per-run times printed; any beat failure restarts the count and is recorded.")
add("QUEUED", N, "Rehearse the fixture-mode fallback demo with the router key unset",
    "Same 3 beats, deterministic fixture in the AI slot. Acceptance: the fallback run completes all beats; its verdicts match the fixture expectations 3/3 and the run is timed.")
add("QUEUED", N, "Write the signed evaluation and red-team round-two report",
    "Acceptance: report cites the eval score, the live-vs-local drift count, the UNKNOWN rates, and the red-team bypass count; .sig verifies.")

# ---- Deterministic gate + emit ----
EXISTING_TITLES = ["Indy_Reads \u2014 locate + treat + test-verify"]
def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft""".split())
VERBS |= {"Re-verify", "Re-run", "Patch", "Diagnose", "Exercise", "Execute", "Enumerate", "Cross-check", "Spot-check", "Re-probe", "Census", "Compile-check", "Content-search", "Commit", "Push", "Refresh", "Snapshot", "Archive", "Inject", "Replay", "Decide", "Register", "Provision", "Reproduce", "Correct", "Fix", "Rehearse", "Build"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"IRX-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_irx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
