#!/usr/bin/env python3
"""Author + gate the 115 Estate Infrastructure expansion rows (INX-001..115).
Gate: unique IDs; no title dup vs existing 85 or within set (normalized);
verb-first title naming a concrete artifact; Evidence carries a checkable
acceptance; Status in {SPECIFIED, QUEUED}. Emits rows_inx.jsonl."""
import json, re, sys

OWNER = "main chat / estate lanes"
SRC = "Expansion Wave 2"
PROJ = "Estate Infrastructure"

# (title, status, evidence) — owner defaults to OWNER unless a 4th element overrides
ITEMS = [
# ---- A: organelle remainders + adoptions (13) ----
("Swap SkidZ fetch-osm's curl subprocess to org-026 ref-https-transport send_blocking", "QUEUED", "Acceptance: fetch-osm output byte-identical to the curl golden on the U-001 OSM extract; zero curl invocations in the tool's process trace."),
("Swap SkidZ nim-package's HTTP calls to org-026 ref-https-transport", "QUEUED", "Acceptance: nim-package output byte-identical to its pre-swap golden on a fixed package manifest; cargo test green in tools/rust."),
("Swap SkidZ estate-demo's HTTP calls to org-026 ref-https-transport", "QUEUED", "Acceptance: all 3 RFC-002 estate-demo proofs still PASS after the swap (wsign, federation envelope, ai-router NPC line)."),
("Add the getrandom js feature one-liner to krampus-express's uuid dependency (org-025 follow-up)", "QUEUED", "Acceptance: krampus-express checks clean for wasm32-unknown-unknown; the wasm-slice FAIL entry for krampus-express uuid is struck with the check log as evidence."),
("Commit the org-038 ref-code-graph-parse delegation and tree-sitter removal in the wreck working tree", "QUEUED", "Acceptance: git status in ~/workspace/wreck is clean for the delegation paths; wreck-graph tests pass from the committed tree (owner re-run)."),
("Migrate wreck-worker storage access to org-027 ref-cf-storage traits", "QUEUED", "Acceptance: wreck-worker JS suite stays 81/81 with the Rust core reading KV/D1 through org-027; no direct binding calls remain in the migrated paths (grep count 0)."),
("Adopt org-037 ref-payout-split in the briteideas-server credit payout path (WO-02 reuse seam)", "QUEUED", "Acceptance: the WO-02 smoke case reproduces exactly through org-037 (fund 10,001c -> ana 5,455c / bo 3,636c / pool 910c, chain_valid true)."),
("Adopt org-037 ref-payout-split in the WO-13 VanCan app copy at the locked 69/21/10 split", "SPECIFIED", "Acceptance: the 999c remainder case yields 689/210/100 through org-037 and SplitLedger::<Real> still fails to compile (compile_fail doctest green)."),
("Wire pt-percyphon-mcp against the WO-08 recovered pt-ledger crate", "QUEUED", "Acceptance: an MCP tools/call round-trip appends one pt-ledger entry and reads it back with a verifying inclusion proof."),
("Adopt org-030 ref-lease-queue CAS claim in the compute pipeline dispatch path", "QUEUED", "Acceptance: the 16-thread/1-item exactly-one-winner proof runs against pipeline dispatch; dispatch_tests stay 27/27."),
("Wire org-028 ref-credential-broker grant ops into the MCP gateway minter (TOKEN-CONTRACT-v1)", "QUEUED", "Acceptance: the gateway demo harness passes 5/5 with grants minted through org-028; no raw key material crosses the broker API in a debug dump."),
("Harvest the recovery chat's pt-db truth-store fix into a named organelle candidate crate", "QUEUED", "Acceptance: candidate crate builds standalone in ~/workspace/organelles/crates/ and its TruthStore upsert/read round-trip test passes (the test the shipped 33 never ran)."),
("Prove org-039 ref-mem0-client's v3 promotion run (MEM0_API_VERSION=v3) against the trial account", "QUEUED", "Acceptance: v3 run completes with per-call receipts; served API version recorded per response; needs the trial key re-supplied by Zack."),
# ---- B: ai-router flip — divergences D2-D13, gate 0, flip steps (16) ----
("Implement the D2 hedging primitive in org-035 (parallel race of the next keyed lane after x-hedge-after-ms)", "QUEUED", "Acceptance: parity battery scenario asserts x-hedge-winner on the winning lane and the loser recorded as hedged, not failed; hedged health counter non-zero in the test."),
("Surface provider response headers in org-035 receipts and honor retry-after/ratelimit-reset in the D3 cooldown", "QUEUED", "Acceptance: a stubbed 429 with retry-after: 120 produces a 120s (clamped <=600s) cooldown in the sink, matching the JS computation on the same headers."),
("Implement the D4 walk-level shrinking deadline budget in org-035 with the JS 504 shape", "QUEUED", "Acceptance: a multi-lane walk exceeding x-deadline-ms returns 504 'request deadline exceeded before any lane succeeded' with attempts+failures fields; total walk time <= deadline + one attempt bound."),
("Read org-032 incident records back into the D5 repeat-offender backoff escalation", "QUEUED", "Acceptance: a lane tripping 3x with the same failure signature inside one hour backs off exactly one extra schedule step vs its open-count-only baseline, proven by test."),
("Add a per-lane headers field to org-035 lanes and send KV registry lane headers on the wire (D6)", "QUEUED", "Acceptance: a KV lane with stored headers produces an outbound request carrying them, captured by the battery stub; registry round-trip still preserves the headers."),
("Record pacing skips as a skips trace in lane stats (D7)", "QUEUED", "Acceptance: a paced lane denied by the guard shows skip reason 'pacing' in /health lane stats after the walk."),
("Ratify the D8 negative-delta saturation as the port contract and pin it with a regression test", "SPECIFIED", "Acceptance: state.rs documents the saturation decision; a test feeding a negative delta asserts the merged doc counter stays 0 and never wraps."),
("Move ai-router-rs state persistence off the response path via the org-031 waitUntil equivalent (D9)", "QUEUED", "Acceptance: chat response latency excludes the KV persist round trip in the staging probe; persisted doc hash after the request equals the inline-persist baseline."),
("Normalize org-035 transport failure tails to the JS wording shapes (D10)", "QUEUED", "Acceptance: battery transport-failure scenarios produce 'timeout after {ms}ms' / 'network: {msg}' tails byte-identical to the JS worker on identical stubs."),
("Re-read the shared doc from KV at /admin/debug time in ai-router-rs (D11)", "QUEUED", "Acceptance: a doc mutated mid-request renders the mutated docLanes in /admin/debug; a corrupt doc renders null, matching JS."),
("Preserve fractional KV lane priority end-to-end in ai-router-rs (D12)", "QUEUED", "Acceptance: a lane with priority 50.5 renders 50.5 in /health and /admin and tiebreaks at 50.5, proven by battery scenario."),
("Pin the D13 integer-like key ordering behaviour in passthrough bodies with a parity test", "SPECIFIED", "Acceptance: a passthrough body with integer-like keys documents the chosen wire order; the battery asserts the port and JS agree on the normalized comparison."),
("Build the gate-0 async transport bridge for org-035 (block-on-fetch adapter) and prove it on Workers staging", "QUEUED", "Acceptance: the staging worker answers a real provider call on a keyless lane with HTTP 200 (FLIP-PROCEDURE step 0 evidence); native battery stays 50/50."),
("Capture the fresh production parity baseline for the ai-router flip (health, lanes, debug, pinned + unpinned probes)", "QUEUED", "Acceptance: all five baseline artifacts saved within the flip hour; the pinned probe shows x-model-pinned with no x-model-substituted."),
("Replace the ai-router.backup-2026-11-23.js rollback trap with a fresh verified source backup of production ai-router.js", "QUEUED", "Acceptance: backup file sha256 equals the deployed production source hash recorded in the flip log; the multipart-capture file is renamed .TRAP and never used."),
("Deploy ai-router-rs to production with the LANES_KV binding preserved and run the post-flip probe battery", "QUEUED", "Acceptance: post-flip /health shows 42-resource-equivalent lane table parity vs baseline; pinned + unpinned probes match baseline verdicts; rollback command rehearsed in the flip log."),
# ---- C: Exchange remainders (7) ----
("Root-cause the F10 claim-path transport fault (RemoteDisconnected on claim POSTs)", "QUEUED", "Acceptance: a claim POST sequence of >=50 completes with 0 RemoteDisconnected, or the fault is isolated to a named layer with a packet-level receipt; claimant self-heal no longer fires for one full cron day."),
("Isolate the W6 staging-battery crash root cause in the Exchange worker", "QUEUED", "Acceptance: the staging battery runs to completion 3 consecutive times, or the crashing scenario is named with a minimal reproduction file."),
("Write the missing R-WK-05 queue lifecycle tests for the compute pipeline (UF-016)", "QUEUED", "Acceptance: lifecycle tests cover claim -> execute -> receipt -> verify -> expire and pass in the pipeline suite; UF-016 closes with the test file path as evidence."),
("Adjudicate the governor_tests 12/19 drift in compute/pipeline (drift vs defect)", "QUEUED", "Acceptance: each of the 7 failing tests is verdicted DRIFT or DEFECT with a one-line basis; defects get a named fix item; the suite result is recorded either way."),
("Build the canon court binary and run canon_court_e2e for R-CK-06", "QUEUED", "Acceptance: canon binary builds from ~/workspace/compute sources and canon_court_e2e executes end-to-end with its verdict recorded (pass or fail, not cannot-run)."),
("Run compute/pipeline driver_test.py to completion past the 8-minute UNKNOWN", "QUEUED", "Acceptance: driver_test.py finishes with a recorded exit code and pass/fail counts, or a named hang point with a stack dump."),
("Prove the A3 D1 read-burn fix holds in production Exchange over 7 cron days", "QUEUED", "Acceptance: D1 rows-read per day stays under the free-tier threshold for 7 consecutive days in the cf.py d1q metrics; the ~09:20Z exhaustion pattern does not recur."),
# ---- D: ledger-rs cutover (7) ----
("Inventory every ledger.py import call site estate-wide into a cutover manifest", "QUEUED", "Acceptance: manifest lists every file importing ledger (grep-verified count) with its cmd_write call shape; count reconciles with a fresh grep."),
("Migrate hook and script ledger call sites to the ledger-rs CLI (cutover batch 1)", "QUEUED", "Acceptance: migrated scripts append entries whose ids verify under the ledger-rs hash rule; old import path removed from those files (grep count 0)."),
("Migrate lane and connector ledger call sites to the ledger-rs CLI (cutover batch 2)", "QUEUED", "Acceptance: every manifest entry from the inventory item is verdicted migrated or named-exempt; a live append through a migrated connector verifies in the chain."),
("Run the ledger dual-write shadow period with per-entry hash comparison", "QUEUED", "Acceptance: >=1,000 consecutive entries written by both implementations carry identical ids; any mismatch halts the cutover with the entry named."),
("Exercise ledger rotation to ledger-NNNN on a synthetic copy (UF-023)", "QUEUED", "Acceptance: a >=10 GiB synthetic ledger rotates at the threshold; seq continuity and id verification pass across the rotation boundary."),
("Flip the authoritative ledger writer to ledger-rs and rehearse the rollback to ledger.py", "QUEUED", "Acceptance: post-flip appends verify under one chain head; the rollback drill restores ledger.py writing with 0 lost entries (seq delta reconciles)."),
("Close the ledger-rs search/embed-backfill gap by wiring the ONNX embedder (exit-3 path)", "QUEUED", "Acceptance: ledger-rs search returns embedding-ranked results on a copied ledger; the exit-3 stub path is removed or the gap is re-documented with the embedder's measured load cost."),
# ---- E: eventd (7) ----
("Capture the oom_score_adj armor errno and test whether armor can be set from any context on this box", "QUEUED", "Acceptance: the errno is named in the eventd log on the armor write; either a context is found where the write succeeds (adj reads -1000) or the loud failure is recorded as the standing control."),
("Install signal handlers in eventd that log the signal and sender pid before terminating", "QUEUED", "Acceptance: a deliberate SIGTERM to a test instance produces a log line naming signal + sender pid; the handler ships in the durable bin/eventd build."),
("Hunt the SIGTERM source behind eventd deaths #1/#3/#4/#5 with the sender-pid evidence", "QUEUED", "Acceptance: the next termination event names its sender, or a 14-day watch with handlers installed records 0 unexplained terminations; verdict recorded either way."),
("Excise the mid-file probe line from eventd's events.jsonl without breaking the append chain", "QUEUED", "Acceptance: events.jsonl line count drops by exactly the probe lines removed; a full parse of the file passes and the watchdog reads the cleaned file without error."),
("Fix the eventd watchdog's stale-wake and pid_alive false-negative defects", "QUEUED", "Acceptance: a planted stale heartbeat with a live pid produces 0 restart calls; a dead pid with a fresh heartbeat produces exactly 1."),
("Cap the eventd watchdog restart loop with a give-up alert (DeepSeek drill draft, curated)", "QUEUED", "Acceptance: feeding the watchdog a permanently crashing binary stops restarts at the cap, emits the give-up alert line, and leaves the state file intact."),
("Inject SIGKILL into eventd mid-append during a synthetic event burst (failure-injection drill)", "QUEUED", "Acceptance: watchdog restarts eventd within 30s of the kill and the post-restart chain audit reports 0 truncated or orphaned entries over the burst."),
# ---- F: MCP server Rust ports x12 (12) ----
("Port the exchange MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity with the Python server (name-for-name) and one live call per tool returns the same shape; TOKEN-CONTRACT-v1 auth surface preserved."),
("Port the experiment-desk MCP server (3,358 lines) from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; one live call per tool matches the Python server's response shape on a fixture desk."),
("Port the failure-shape MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name and one live call per tool returns the same shape as the Python server."),
("Port the filesystem MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; a read/write round-trip in a sandbox dir matches the Python server byte-for-byte."),
("Port the github MCP bridge from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; one read-only live call per tool class returns the same shape (MCP-first doctrine preserved)."),
("Port the governor MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; a governor verdict call returns the identical verdict to the Python server on the same envelope."),
("Port the graph MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; a node+edge query returns the identical result set to the Python server on a fixture graph."),
("Port the owntracks MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; a fixture OwnTracks payload ingests to the identical record shape as the Python server."),
("Port the project-shape MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name and one live call per tool returns the same shape as the Python server."),
("Port the receipt MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; a receipt issued by the Rust server verifies under pl wsign and the Python server's verifier."),
("Port the shell MCP server from Python to Rust over stdio with the command allowlist intact", "QUEUED", "Acceptance: tools/list parity name-for-name; an allowlisted command runs and a non-allowlisted command is refused with the same typed error as the Python server."),
("Port the web MCP server from Python to Rust over stdio", "QUEUED", "Acceptance: tools/list parity name-for-name; one fetch call returns the same extracted text as the Python server on a fixed page."),
# ---- G: JS Worker ports, granular (8) ----
("Port the ctcc-router Worker (1,287 lines JS) to Rust on the org-031 shell", "QUEUED", "Acceptance: staging deploy answers /health fail-closed (401 unauthenticated) and the heartbeat ingest smoke reproduces the Oct 6 D1 rows shape; byte-diff vs the JS worker on the probe set is clean."),
("Port the workers-ai-proxy Worker to Rust on the org-031 shell", "QUEUED", "Acceptance: staging probe set (one call per route) matches the JS worker's responses; deploy.py retired or reduced to the Rust deploy path."),
("Port the tentacle status Worker (76 lines JS) to Rust on the org-031 shell", "QUEUED", "Acceptance: status responses byte-identical to the JS worker over a 24h sampled window."),
("Port the odin-map Worker shell (122 lines JS) to Rust on the org-031 shell", "QUEUED", "Acceptance: the ODIN C2 console loads against the Rust shell and stays correctly gated (401 unauthenticated); PWA client untouched."),
("Port the indy-reads Cloudflare Worker (api/mcp.js) to Rust on the org-031 shell", "QUEUED", "Acceptance: the demo UI on indy-reads.cutecity.workers.dev serves identically from the Rust worker; MCP tool surface returns the same 14 tools."),
("Port the tricycle splash Worker (108 lines JS) to Rust on the org-031 shell", "QUEUED", "Acceptance: splash responses byte-identical to the JS worker on the probe set."),
("Port the jco Worker to Rust on the org-031 shell", "QUEUED", "Acceptance: probe set responses match the JS worker; the JS source is archived, not deleted."),
("Replace the cutecity-worker 19,070-line compiled JS bundle with the Rust crates in cutecity/rust/ behind the deploy", "QUEUED", "Acceptance: the deployed worker is built from cutecity/rust (cms/feed/guard/pub/routes/backup); the game-web-surfaces probe set matches the bundle's responses route-for-route."),
# ---- H: TransLink repeater Rust port steps (org-036 APPLICATION.md sequence) (6) ----
("Build the translink-repeater worker crate on the org-031 shell with the four routes (port step 2)", "QUEUED", "Acceptance: the crate serves GET /health, /v1/vehicles, /v1/trips, /v1/alerts locally with handlers calling org-036 in-process (default-features = false)."),
("Implement handler-side freshness fields in the repeater port byte-matching the incumbent (port step 3)", "QUEUED", "Acceptance: every response carries feed_ts, fetched_at, age_s, served_at, stale, count; a fixture feed produces field values identical to worker-main.js on the same bytes."),
("Wire the repeater port's snapshots into the same SNAP KV namespace and keys via org-027 (port step 4)", "QUEUED", "Acceptance: the ported worker reads a snapshot written by the incumbent JS worker (snap:vehicles) and serves it; keys and namespace id unchanged."),
("Configure the repeater's 5s refresh floor as an org-032 limit-1 quota per feed with single-flight (port step 5)", "QUEUED", "Acceptance: two concurrent refresh triggers inside 5s produce exactly 1 upstream fetch in the test; the floor is caller configuration, not a constant in the worker."),
("Implement route and bbox filters handler-side in the repeater port with ref-geo-point (port step 6)", "QUEUED", "Acceptance: filter outputs on a captured live feed match the incumbent's outputs item-for-item for 3 routes and 2 bboxes."),
("Run the staging byte-diff cutover gate for the repeater port against the live JS worker (port step 8)", "QUEUED", "Acceptance: /v1/* responses diff clean over one shared upstream window; the JS worker stays live until the diff is recorded clean; TRANSLINK_API_KEY untouched (step 7)."),
# ---- I: SupDox source recovery + domain (4) ----
("Recover the SupDox Worker source from Drive, GitHub, and workspace remnants (OWED + UNVERIFIED SOURCE)", "QUEUED", "Acceptance: the source is located with a named provenance, or every searched surface is listed with coverage counts and the absence is recorded as proven-at-those-surfaces."),
("Repatriate the recovered SupDox Worker source into ~/workspace with a build proof", "QUEUED", "Acceptance: the source tree builds/deploys to a staging worker that serves the 5 existing manuals with section counts matching live (456 sections)."),
("Publish one new manual end-to-end through the recovered SupDox pipeline", "QUEUED", "Acceptance: the new manual is live on the SupDox site with its section count in the corpus index; publish path uses the recovered source, not a workaround."),
("Add the supdox.cutecity.cc custom domain in the Cloudflare dashboard (Zack-gated)", "QUEUED", "Acceptance: https://supdox.cutecity.cc serves the SupDox corpus with a valid cert; the workers.dev URL keeps working."),
# ---- J: CI vendoring + gates (2) ----
("Push the CI vendoring fix from ~/workspace/ci-fix into the wreck and indy-reads repos", "QUEUED", "Acceptance: wreck clippy exit 0 + 75 tests and indy clippy exit 0 + 222 tests in the vendored trees; the fix commits are on mfspxz with remote HEADs verified."),
("Add CI gates (clippy + test) for the five estate core repos on mfspxz", "QUEUED", "Acceptance: wreck, indy-reads, organelles, memory-system, and ledger-rs each show a green-or-red CI run on their latest push; a deliberately broken test branch turns one gate red."),
# ---- K: M75q server stand-up (6) ----
("Confirm the M75q's 4TB drive form factor and prepare the Debian 13 install media", "QUEUED", "Acceptance: form factor recorded (2.5in vs 3.5in) with the install media built and checksummed; the stand-up plan's open hardware question is closed."),
("Install Debian 13 minimal headless on the M75q with SSH key-only access", "QUEUED", "Acceptance: SSH login with the estate key succeeds; password auth refused; no desktop packages installed (package count recorded)."),
("Enroll the M75q in the tailnet and verify reachability from this VM", "QUEUED", "Acceptance: tailscale ping + SSH over the tailnet address succeed from the VM; the node appears in the tailnet listing."),
("Install the Rust + clang/C toolchains on the M75q", "QUEUED", "Acceptance: cargo and clang versions recorded on the M75q; a hello-world crate builds natively and for wasm32 with the C toolchain engaged."),
("Move one clang-blocked wasm crate build to the M75q and prove the slice-3 clang class clears there", "QUEUED", "Acceptance: a named slice-3 clang-class FAIL crate (ring/libsqlite3-sys class) builds for wasm32 on the M75q with the build log as evidence."),
("Provision the M75q as the estate's UDP-capable host for the Reticulum Rust-Python interop run", "QUEUED", "Acceptance: a UDP loopback + LAN probe succeeds on the M75q (the VM sandbox refuses UDP); the interop run's host prerequisite is recorded met."),
# ---- L: backup programme (11) ----
("Verify the drive-archive-embed 96-part Drive upload completes and spot-recheck its whole-tarball hash", "QUEUED", "Acceptance: the backup_tree.sh driver prints its VERIFY line for all 96 parts; 3 re-downloaded parts hash-match the whole-tarball sha256 92373ba6... record; DATA-MAP row flips to VERIFIED."),
("Back up and verify workspace/organelle to Drive (backup queue #2, 23.0G eligible)", "QUEUED", "Acceptance: whole-tarball sha256 recorded in DATA-MAP; every part verified by Drive listing at 94,371,840 B (final part excepted); staging deleted after verification."),
("Back up and verify workspace/pattern-analysis-10x to Drive (backup queue #3, 17.0G eligible)", "QUEUED", "Acceptance: whole-tarball sha256 recorded in DATA-MAP; every part verified by Drive listing; staging deleted after verification."),
("Back up and verify workspace/restored to Drive (backup queue #4, 12.3G eligible)", "QUEUED", "Acceptance: whole-tarball sha256 recorded in DATA-MAP; every part verified by Drive listing; staging deleted after verification."),
("Back up and verify workspace/lucidota-boot to Drive (backup queue #5, 9.2G eligible)", "QUEUED", "Acceptance: whole-tarball sha256 recorded in DATA-MAP; every part verified by Drive listing; staging deleted after verification."),
("Back up and verify workspace/full-send to Drive (backup queue #6, 6.3G eligible)", "QUEUED", "Acceptance: whole-tarball sha256 recorded in DATA-MAP; every part verified by Drive listing; staging deleted after verification."),
("Back up and verify backup queue band #7-#16 (drive-restoration through shambhala-dig) to Drive", "QUEUED", "Acceptance: each of the 10 trees carries a DATA-MAP row with whole-tarball sha256 + VERIFIED status; band total bytes reconcile with the queue table."),
("Back up and verify backup queue band #17-#59 (tiny-moe through drive-zipscan) to Drive", "QUEUED", "Acceptance: each tree in the band carries a DATA-MAP row with whole-tarball sha256 + VERIFIED status; band total bytes reconcile with the queue table."),
("Run r2crypt cryptcheck over the organelle offload prefix (13.895 GiB / 33,516 objects) and record the verdict", "QUEUED", "Acceptance: cryptcheck completes over cold/offload-2026-11-22/workspace/organelle with a per-object pass/fail count; the partial-copy finding is verdicted complete, partial, or corrupt with numbers."),
("Take the post-drain hypertimeline snapshot to Drive once the embedding drain finishes", "QUEUED", "Acceptance: sqlite3.backup snapshot split into <100MB parts in Drive with the restored-DB sha256 recorded; snapshot counts (sources/chunks/embeddings/assertions) exceed the 06:15Z snapshot's 474,338 embeddings."),
("Corrupt one Drive backup part and prove the restore path flags it by name and aborts (DR drill)", "QUEUED", "Acceptance: the verifier names the corrupted part and the restore aborts before touching live state; the drill is recorded with the part id and the abort log."),
# ---- M: embedding drain + hypertimeline ingest (6) ----
("Complete the embedding drain to blocked = 0 in the state DB", "QUEUED", "Acceptance: state-2026-11-18.sqlite reports blocked 0; the drain's per-cycle DB verification entries reconcile with the attack report's continuation sections."),
("Verify the drain arithmetic over the full chunk queue", "QUEUED", "Acceptance: embedded + skipped + blocked == 1,100,276 exactly in the state DB; the reconciliation is recorded with the three counts."),
("Triage the 50-Archives subtree (59,704 items) into named ingest bands by name-field census", "QUEUED", "Acceptance: band counts sum to 59,704; every item is in exactly one band; the band table is recorded with per-band byte totals."),
("Ingest 50-Archives band 1 content into the hypertimeline with chunk counts recorded", "QUEUED", "Acceptance: sources and chunks added reconcile with the band's item count; the ingest run is recorded (the first Drive ingest run since 2026-11-19)."),
("Ingest the March 2026 Google Takeout export (parts 5/7/9 + extracted trees) into the hypertimeline", "QUEUED", "Acceptance: per-part source/chunk counts recorded; the Takeout leg of the master-inventory coverage statement flips from UNKNOWN to counted."),
("Run mneme-observer's full integrity_check over the 10GB hypertimeline DB to completion", "QUEUED", "Acceptance: integrity_check finishes (not terminated) with its verdict recorded; DB counts reconcile with the bounded counts (sources 66,395 / chunks 1,100,276 at last check)."),
# ---- N: Matrix (2) ----
("Wire Matrix (Tuwunel) backups into Drive/R2 with a restore proof", "QUEUED", "Acceptance: a backup of the matrix.local DB lands in Drive with its sha256; a restore into a scratch instance answers the admin login probe."),
("Add opt-in auto-start for matrix-server on VM boot behind a config flag, default off", "SPECIFIED", "Acceptance: the flag exists in matrix-server.sh config; with the flag off a reboot leaves Matrix down (current deliberate posture); with it on, the listener answers on 127.0.0.1:8008 post-boot."),
# ---- O: throughput monitor (1) — Owner = recovery chat, board only, do not execute ----
("Operate the estate throughput monitor (jobs/hour per claimant, receipt-validation rate, queue depth 35-38 band)", "QUEUED", "Acceptance: the monitor emits a per-hour claimant throughput reading with receipt-validation counts; a reading exists for 24 consecutive hours.", "recovery chat (a9484)"),
# ---- P: estate remainders (7) ----
("Reconcile the 29 DIVERGED mfspxz repos by tree-diff (Contents-API dual-chain artifact)", "QUEUED", "Acceptance: each of the 29 carries a tree-diff verdict (identical / local-ahead / remote-ahead / true-fork) in PUSH-2026-11-23.md or its successor; 0 repos force-pushed."),
("Add an eventd watch on /home free space firing at the 20G floor (disk/OOM watch order)", "QUEUED", "Acceptance: a planted low-space condition in a test watch config fires exactly one alert event into the outbox; the production watch is armed in eventd.toml."),
("Stand up rclone with the Drive OAuth path so single-file uploads replace the 90MiB split workaround", "SPECIFIED", "Acceptance: one >100MB file uploads to Drive via rclone and verifies by hash; the B-13/D-13 decision dependency is named in the setup record."),
("Give the capability registry a service endpoint on the org-031 shell (GAP-BOOT-001)", "QUEUED", "Acceptance: register/list/query/audit answer over HTTP against the hash-chained store; the chain audit passes through the endpoint."),
("Verify 38-organelle production liveness with one probe per organelle (GAP-BOOT-004)", "QUEUED", "Acceptance: 38/38 organelles carry a liveness verdict (probe response or named non-networked proof); any dead organelle is named with its failure."),
("Scrub the plaintext x-agent-key from eventd's log and events.jsonl and record the rotation decision as Zack-gated", "QUEUED", "Acceptance: grep for the key pattern over both files returns 0 hits post-scrub; the rotation decision is recorded as pending-Zack under the secret freeze, never rotated unilaterally."),
("Diagnose why NVIDIA calls from inside the ai-router Worker run ~50x slower or fail (pre-flip UNKNOWN)", "QUEUED", "Acceptance: the cause is named with a timing receipt (in-Worker vs direct call latencies on the same model), or the UNKNOWN is narrowed to a named layer with the probes listed."),
]

VERBS = {"Swap","Add","Commit","Migrate","Adopt","Wire","Harvest","Prove","Implement","Surface","Read","Record","Ratify","Move","Normalize","Re-read","Preserve","Pin","Build","Capture","Replace","Deploy","Root-cause","Isolate","Write","Adjudicate","Run","Inventory","Exercise","Flip","Close","Install","Hunt","Excise","Fix","Cap","Inject","Port","Replace","Triage","Ingest","Verify","Complete","Stand","Give","Scrub","Diagnose","Operate","Publish","Recover","Repatriate","Take","Corrupt","Confirm","Enroll","Back","Configure","Push","Provision","Reconcile"}

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

existing = []
for fn in ("rows_abf.jsonl", "rows_cdeg.jsonl"):
    for line in open(f"/home/hatch/workspace/notion-board/extract/{fn}"):
        r = json.loads(line)
        if r.get("Project") == PROJ:
            existing.append(r)
assert len(existing) == 85, f"existing EI rows: {len(existing)}"
existing_titles = {norm(r["Title"]) for r in existing}
existing_ids = {r["ID"] for r in existing}

rows, seen = [], set()
for i, item in enumerate(ITEMS, 1):
    title, status, evidence = item[0], item[1], item[2]
    owner = item[3] if len(item) > 3 else OWNER
    rid = f"INX-{i:03d}"
    assert rid not in existing_ids, rid
    assert status in ("SPECIFIED", "QUEUED"), (rid, status)
    first = title.split(" ")[0].strip("—-")
    assert first in VERBS, f"{rid}: title not verb-first: {title[:60]}"
    assert norm(title) not in existing_titles, f"{rid}: dup vs existing: {title[:60]}"
    assert norm(title) not in seen, f"{rid}: dup within set: {title[:60]}"
    seen.add(norm(title))
    assert evidence.startswith("Acceptance:"), f"{rid}: evidence lacks Acceptance:"
    rows.append({"ID": rid, "Title": title, "Project": PROJ, "Status": status,
                 "Owner": owner, "Evidence": evidence, "Source": SRC})
assert len(rows) == 115, f"authored {len(rows)} != 115"
with open("/home/hatch/workspace/notion-board/extract/rows_inx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print("GATE PASS:", len(rows), "items;", Counter(r["Status"] for r in rows))
