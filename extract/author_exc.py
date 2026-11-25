#!/usr/bin/env python3
"""Author EXC expansion rows (Exchange, wave 9). Deterministic gate at the end.
Cross-refs owned elsewhere (never duplicated): SRX-001/002/042/043/073, INX-031/032/033/034/036/051/056, MSX-097/141."""
import json, re, sys

OWNER = "exchange track (recovery chat a9484 / main chat)"
SRC = "Expansion Wave 9"
rows = []
def add(title, status, evidence):
    rows.append({"Title": title, "Status": status, "Evidence": evidence})

A = "Acceptance: "
# ---- A. Reaction loop + 9-stage lifecycle conformance (20) ----
add("Map the DISCOVER stage of the Oct 6 lifecycle to live Exchange routes in a conformance table", "QUEUED",
    "BUILD-RECORD.md L2 pins the 9-stage lifecycle DISCOVER>PROVE>AUTHORIZE>RESERVE>EXECUTE>VERIFY>ACCOUNT>LEARN>REPLAN. " + A + "a conformance table in ~/workspace/exchange/docs/ names the route/function implementing DISCOVER (or records it absent); every cell cites a file:line in rs/exchange-core/src/.")
add("Map the PROVE stage of the Oct 6 lifecycle to the Exchange envelope gate in a conformance table", "QUEUED",
    "Cross-ref ENVELOPE-DEFECT-2026-11-22 (serde preserve_order root cause, fixed). " + A + "the table cell for PROVE cites the verify path in rs/exchange-core and the torture_envelope.rs test names that prove fail-closed behaviour; count of cited tests >= 3.")
add("Map the AUTHORIZE stage of the Oct 6 lifecycle to policy.rs checks in a conformance table", "QUEUED",
    A + "the AUTHORIZE cell cites policy.rs entry points and the allow_paid=0 production config value re-read from /v1/config; probe output hash recorded.")
add("Map the RESERVE stage of the Oct 6 lifecycle to the claim path in claims.rs in a conformance table", "QUEUED",
    A + "the RESERVE cell cites the claim transaction in claims.rs and one live claim receipt id from a staging cycle; receipt verifies under lucidota-receipt/1.")
add("Map the EXECUTE stage of the Oct 6 lifecycle to worker dispatch in a conformance table", "QUEUED",
    A + "the EXECUTE cell cites the dispatch code path and one executed job id whose completion receipt exists in D1 (queried via d1q-full.py, count >= 1).")
add("Map the VERIFY stage of the Oct 6 lifecycle to governor ternary extraction in a conformance table", "QUEUED",
    "WORKER-PROTOCOL-v1 amendment A1 (governor-side ternary extraction into receipts.ternary_verdict). " + A + "the VERIFY cell cites govern.rs extraction code and a D1 query showing ternary_verdict populated on >= 1 production receipt.")
add("Map the ACCOUNT stage of the Oct 6 lifecycle to ballot-cost-rollup.py inputs in a conformance table", "QUEUED",
    A + "the ACCOUNT cell cites ballot-cost-rollup.py and one ballot whose summed vote costs equal its ballot receipt total (diff = 0, both numbers recorded).")
add("Map the LEARN stage of the Oct 6 lifecycle to the needs_evidence minting path in a conformance table", "QUEUED",
    "WORKER-PROTOCOL-v1 amendment A3 (0-verdict mints needs_evidence, evidence_depth < 2). " + A + "the LEARN cell cites the minting code and a staging run where a 0 verdict produced exactly 1 needs_evidence job and no depth-2 mint.")
add("Map the REPLAN stage of the Oct 6 lifecycle to the DISPROVEN_DEPENDENCY prune in a conformance table", "QUEUED",
    "WORKER-PROTOCOL-v1 amendment A2 (auto-prune on -1). " + A + "the REPLAN cell cites the prune code and torture_prune.rs passing in the workspace suite (test count recorded).")
add("Stream the claim-execute-receipt-verify loop as one pipeline trace in observe.rs", "QUEUED",
    "Cross-ref SRX-042 (single production cycle activation, Spec Reconciliation). This item is the Exchange-side instrumentation. " + A + "one job id traces all four stages in observe.rs output with monotonic timestamps; trace captured from staging and attached to the work record.")
add("Instrument per-stage latency counters for claim, execute, receipt, verify in observe.rs", "QUEUED",
    A + "staging emits per-stage latency samples for >= 20 jobs; histogram percentiles p50/p95 computed and recorded; no route shape changes (protocol frozen).")
add("Prove the needs_evidence chain terminates at evidence_depth 2 in a staging drill", "QUEUED",
    A + "a forced-unknown job chain in staging mints depth-1 evidence jobs only; D1 count of depth>=2 evidence jobs = 0 after the drill.")
add("Prove DISPROVEN_DEPENDENCY pruning marks only dependent jobs in a staging drill", "QUEUED",
    A + "in staging, a -1 verdict prunes exactly the jobs sharing input_hash or depends_on (count recorded) and leaves >= 1 unrelated job claimable.")
add("Audit 48 consecutive production cron cycles for completed claim-receipt pairs", "QUEUED",
    "Cron is */30, so 48 cycles = 24h. " + A + "an audit table lists each cycle with claims issued vs receipts stored; any cycle with claims but zero receipts is named with its D1 query output.")
add("Verify queue backpressure returns 429 before the queue cap is breached in a load drill", "QUEUED",
    "WORKER-PROTOCOL-v1 voting A1: ballot fan-out is all-or-nothing under backpressure. " + A + "staging drill records the queue depth at first 429 and shows zero partially-fanned ballots (count = 0).")
add("Close the claim path unit-test gap in claims.rs (0 tests at wave-9 baseline)", "QUEUED",
    "Baseline: govern.rs 2 tests, ballot.rs 6, policy.rs 1, claims.rs 0 (grep #\\[test\\] 2026-11-23). " + A + "claims.rs carries >= 6 unit tests covering claim, complete, and expiry paths; cargo test -p exchange-core green.")
add("Add expiry-path tests for unclaimed jobs in claims.rs", "QUEUED",
    A + "tests prove an expired claim returns the job to the queue exactly once (double-claim probe count = 0 successes) and the expiry is receipted.")
add("Add idempotency tests for duplicate claim-complete submissions in claims.rs", "QUEUED",
    "Cross-ref rt2-dup-replay findings. " + A + "duplicate complete submissions produce exactly 1 stored receipt (D1 count check in test) and the second returns the recorded duplicate verdict.")
add("Record the reaction-loop conformance verdict against R-WK-05 lifecycle semantics", "SPECIFIED",
    "Cross-ref INX-032 / SRX-022 (lifecycle tests live in compute/pipeline). " + A + "a verdict note states per-stage (claim/execute/receipt/verify/expire) whether Exchange semantics match R-WK-05, each with a test or probe citation; no uncited stages.")
add("Build a loop-health summary query over D1 receipts in d1q-full.py", "QUEUED",
    A + "d1q-full.py gains a loop summary (claims, completions, verdict mix +1/0/-1, prune count) for a caller-supplied window; output on production data recorded with the query hash.")

# ---- B. M1-M10 Exchange-side execution (12) ----
add("Verify migrate() idempotence for the receipts DDL against a scratch D1 copy", "QUEUED",
    "Cross-ref SRX-002 (DDL addition itself, Spec Reconciliation, REQ-M2). Exchange-side execution proof. " + A + "migrate() run twice on a scratch copy yields identical schema (sqlite_master dump hash equal) and zero errors on the second run.")
add("Store the verified envelope on Exchange receipts rows for one production wave", "QUEUED",
    "Depends on SRX-002 landing the DDL. " + A + ">= 10 consecutive production receipts carry their full verified envelope; a sample of 3 re-verifies from the stored envelope bytes alone.")
add("Accept factory R1-wrapped receipts at the Exchange ingest gate for one full-send wave", "QUEUED",
    "Cross-ref SRX-001 (REQ-M1 wrap itself, Spec Reconciliation). " + A + "one full-send wave's new done-receipts are accepted at ingest with 0 sig failures; rejected-count and accepted-count both recorded.")
add("Export Exchange receipts as an in-toto bundle with LCJ-1 canonical payloads (REQ-M5)", "QUEUED",
    A + "an export of >= 100 receipts verifies end-to-end: every payload canonicalizes under LCJ-1 and blake2b-256 secondary digests match the export manifest (mismatch count = 0).")
add("Converge the Exchange organelle-contracts call site onto the canonical crate (REQ-M7)", "QUEUED",
    A + "the Exchange build graph contains exactly 1 organelle-contracts copy (cargo tree count) and the sha256 empty-fallback path is unreachable in tests (negative probe recorded).")
add("Recompute-verify LCJ-1 canonicalization at the Exchange envelope call site (REQ-M8)", "QUEUED",
    A + ">= 50 production envelopes recompute to their stored receipt_hash under LCJ-1 (mismatch count = 0); the cutover record names the call site file:line.")
add("Verify wsign manifests carrying the second key id 8f269d3a71c551de at the Exchange gate (REQ-M10)", "QUEUED",
    "REQ-M10: second key id provenance UNKNOWN in the spec matrix. " + A + "the gate's verdict on a manifest signed by key 8f269d3a71c551de is recorded as accept-or-reject with the code path cited; no silent acceptance.")
add("Cross-link one Drive-archive receipt into the Exchange receipts table (REQ-M3 consumer side)", "QUEUED",
    "Cross-ref SRX wave-4 items for the archive-side table. " + A + "one archive receipt resolves through the fb-durable cross-link to its Exchange row (join probe returns exactly 1 row) and both hashes match.")
add("Intake one full-send done-receipt batch through the R1 path without backfilling history (REQ-M4)", "QUEUED",
    "REQ-M4: 136 bare historical files stay integrity-only, never backfilled. " + A + "the batch intakes >= 5 new receipts; the historical bare-file count in the intake scope is unchanged (before/after counts recorded).")
add("Decide the local-ai receipts intake from the consumer search evidence (REQ-M6)", "SPECIFIED",
    A + "a decision note cites the consumer search results (files grepped, hit count) and states wrap-or-deprecate for local-ai receipts; the note is filed in ~/workspace/exchange/docs/.")
add("Prepare the Exchange side of the M9 ledger-chain decision for Zack's ruling", "SPECIFIED",
    "REQ-M9 is AUTHORITY_UNRESOLVED (Zack decides: hash-chain forward-only vs content-IDs-only). Boarded as preparation only, never executed. " + A + "a one-page brief states both options' Exchange-side costs with D1 row counts; no code changes made.")
add("Pin the envelope wire format with cross-language vectors in envelope-vectors.test.mjs", "QUEUED",
    "Cross-ref the Nov 22 preserve_order defect (wire order vs sorted order). " + A + "vectors cover >= 3 key orderings of the same envelope; JS and Rust verifiers agree on every vector (agreement count = vector count).")

# ---- C. F10 claim-path transport fault — root cause only (10) ----
add("Reproduce the F10 IncompleteRead truncation matrix across urllib, curl, and ureq clients", "QUEUED",
    "F10 per FLIP-STAGING/FINAL-PREP records: Python urllib reads truncate (IncompleteRead) while curl reads succeed; server-side execution completes. Root-cause work only — no status reporting items. " + A + "a matrix of >= 3 clients x >= 3 routes records bytes-expected vs bytes-received per cell; truncating cells named exactly.")
add("Correlate F10 truncation with response size across the capabilities payload classes", "QUEUED",
    A + "probe results over >= 5 payload sizes state the truncation threshold (or prove no size threshold) with byte counts per probe.")
add("Audit routes.rs response framing for chunked vs content-length mismatches", "QUEUED",
    A + "every route's framing is listed from routes.rs; any route whose framing differs between the Rust worker and the worker.js rollback is named with file:line on both sides.")
add("Test the proxy session-init hypothesis for F10 with fresh-connection probes", "QUEUED",
    "Estate fact: this VM has no direct egress; all traffic rides a TLS-intercepting proxy. " + A + ">= 20 fresh-connection urllib probes record success/truncation per attempt; the first-request-vs-pooled-request rates are stated separately.")
add("Extract F10 byte-count forensics from the flip-weekend harness records", "QUEUED",
    A + "FLIP-STAGING-2026-11-22.md, FLIP-FINAL-PREP-2026-11-22.md and FLIP-EXECUTED-2026-11-22.md yield a table of every recorded truncated attempt (route, expected bytes, received bytes); table row count matches the documents' disclosure counts.")
add("Prove server-side completion for truncated claim responses with D1 attestation", "QUEUED",
    A + "for >= 3 deliberately truncated claim calls, D1 shows the claim executed server-side (receipt present) while the client saw IncompleteRead; the asymmetry is the recorded proof.")
add("Swap estate harness scripts from urllib to the org-026 transport for Exchange calls", "QUEUED",
    "org-026 ref-https-transport is the estate standard (ureq 3); ureq 2 rewrites request targets under proxy and is the known-broken class. " + A + "harness scripts (submit-proof-jobs.py class) call the Exchange through the org-026-shaped client; a 50-call soak truncates 0 times.")
add("Add an F10 regression harness to the Exchange tests directory", "QUEUED",
    A + "tests/ gains a runnable harness reproducing the client matrix; it fails loudly (nonzero exit) if any cell truncates after the fix lands.")
add("Adjudicate the F10 hypotheses in a root-cause closure report", "QUEUED",
    A + "~/workspace/exchange/F10-ROOT-CAUSE.md states each hypothesis (framing, size, proxy session, client) as PROVEN or DISPROVEN with its probe counts; no hypothesis left unadjudicated.")
add("Verify the F10 fix against the production claim path with a bounded soak", "QUEUED",
    "Bounded and quiet by standing decision: this is fix verification, not a health-check report. " + A + ">= 200 production claim-path reads via the fixed client truncate 0 times; soak log hash recorded.")

# ---- D. Capability proof programme (30) ----
add("Sweep-prove every NVIDIA NIM capability and record proof receipts", "QUEUED",
    "Baseline (capability-enumeration-2026-11-20): 656 capabilities, only 9 proven, 0 usable. " + A + "every NIM-keyed capability carries a probe verdict (proven/disproven/unknown) with a receipt id; verdict counts sum to the NIM capability count in /v1/capabilities.")
add("Sweep-prove every DeepSeek capability and record proof receipts", "QUEUED",
    A + "every DeepSeek-keyed capability carries a probe verdict with receipt id; DeepSeek is the paid/priority key, so any paid probe spend is itemized per call in the sweep record.")
add("Sweep-prove every Groq capability and record proof receipts", "QUEUED",
    A + "every Groq-keyed capability carries a probe verdict with receipt id; verdict counts sum to the Groq capability count.")
add("Sweep-prove every Cerebras capability and record proof receipts", "QUEUED",
    A + "every Cerebras-keyed capability carries a probe verdict with receipt id; verdict counts sum to the Cerebras capability count.")
add("Sweep-prove every Mistral capability and record proof receipts", "QUEUED",
    "Enumeration note: Mistral is 429-gated on the free tier. " + A + "every Mistral capability carries a verdict; 429-blocked probes are recorded as unknown with the 429 evidence, never as disproven.")
add("Sweep-prove every Cohere capability inside the trial key's 1000 calls/mo cap", "QUEUED",
    A + "the sweep plan shows the probe count fits the Cohere trial cap before running; every Cohere capability ends with a verdict and the calls-used count is recorded.")
add("Sweep-prove every OpenRouter capability and record proof receipts", "QUEUED",
    A + "every OpenRouter-keyed capability carries a probe verdict with receipt id; paid probes itemized per call.")
add("Sweep-prove every Cloudflare AI capability and record proof receipts", "QUEUED",
    "Enumeration status was ok-partial (6 capabilities). " + A + "all Cloudflare-AI capabilities carry verdicts and the partial-enumeration gap is either closed or named with its cause.")
add("Sweep-prove every Friendli capability and disposition the unfunded entries", "QUEUED",
    A + "every Friendli capability carries a verdict and the verdict counts sum to the Friendli capability count; each unfunded-cost entry is dispositioned (fund, drop, or keep-unfunded) in the sweep record.")
add("Sweep-prove every Zen (opencode) capability and record proof receipts", "QUEUED",
    A + "every Zen-keyed capability carries a probe verdict with receipt id; verdict counts sum to the Zen capability count.")
add("Prove the ai-router failover-pool key resolves to live lanes through the Exchange", "QUEUED",
    "Enumeration: ai-router key status failover-pool, 0 models registered directly. " + A + ">= 3 claims routed via the ai-router key complete with receipts, each naming the lane that actually served it.")
add("Prove the 25 embedding capabilities in one band with dimension checks", "QUEUED",
    A + "each of the 25 embedding capabilities returns a vector of its declared dimension (mismatch count = 0) or is marked disproven with the probe receipt.")
add("Prove the 42 'other' capabilities in one band with shape checks", "QUEUED",
    A + "each of the 42 other-class capabilities returns its declared response shape (shape-failure count recorded per capability) or is marked disproven.")
add("Band-prove NIM inference capabilities 1-100 with probe receipts", "QUEUED",
    A + "band members each carry a verdict; band verdict counts sum to the band size (100 or the recorded remainder).")
add("Band-prove NIM inference capabilities 101-200 with probe receipts", "QUEUED",
    A + "band members each carry a verdict; band verdict counts sum to the band size.")
add("Band-prove the remaining NIM inference capabilities with probe receipts", "QUEUED",
    A + "the final NIM inference band closes the family: cumulative proven+disproven+unknown across all NIM bands equals the /v1/capabilities NIM inference count.")
add("Band-prove Groq inference capabilities with probe receipts", "QUEUED",
    A + "Groq inference band verdicts sum to the Groq inference count in the live enumeration.")
add("Band-prove OpenRouter inference capabilities with probe receipts", "QUEUED",
    A + "OpenRouter inference band verdicts sum to the OpenRouter inference count; paid probe spend itemized.")
add("Band-prove Zen inference capabilities with probe receipts", "QUEUED",
    A + "Zen inference band verdicts sum to the Zen inference count in the live enumeration.")
add("Lock the 9 proven capabilities into a regression fixture set", "QUEUED",
    "Flip baseline: proven 9, usable 0. " + A + "a fixture file names the 9 proven capability ids with their proof receipt ids; a regression run re-probes all 9 and any regression flips the fixture verdict loudly (nonzero exit).")
add("Define the proven-to-usable promotion criteria in the Exchange config record", "SPECIFIED",
    A + "a written criteria record states the exact conditions (proof age, success rate, cost class) for usable promotion; the record is filed in ~/workspace/exchange/docs/ and cites the /v1/config fields it governs.")
add("Run the first proven-to-usable promotion pass over the proven set", "QUEUED",
    "Depends on the promotion-criteria item. " + A + "/v1/capabilities usable count moves from 0 to the number meeting criteria; the before/after counts and the promoted id list are recorded.")
add("Verify the free-cost class across all 102 free capabilities", "QUEUED",
    A + "each free-class capability is probed once; any that demands payment is reclassified with the probe receipt as evidence (reclass count recorded, expected small).")
add("Verify the paid-cost class across the 550 paid capabilities by metadata audit", "QUEUED",
    A + "a metadata audit (no paid calls) confirms each paid capability's cost fields against its provider listing; field-mismatch count recorded per key.")
add("Disposition the 4 unfunded capabilities (fund, drop, or formally defer)", "QUEUED",
    A + "each of the 4 carries a written disposition; funding any of them is Zack's spend decision and is NOT executed by this item.")
add("Re-probe the dead Gemini key slot and record the key-replacement gate", "QUEUED",
    "Enumeration: gemini key dead (service account deleted Nov 20; unblock is Zack's new key). " + A + "one probe records the current failure shape; the item closes as gate-named (waiting on Zack's key), not as a fix.")
add("Record the no-key disposition for EXAONE and Inception in the capability register", "QUEUED",
    "Enumeration: EXAONE_API_KEY never received; Mercury sign-ups blocked. " + A + "both slots (count = 2) carry a written no-key disposition in the register record so future sweeps skip them deliberately, not by omission; the next enumeration diff shows both as dispositioned.")
add("Refresh the capability enumeration and diff it against the 2026-11-20 baseline", "QUEUED",
    A + "a new enumeration JSON is produced; the diff lists added/removed/changed capabilities per key with counts that reconcile (baseline 656 + adds - removes = new total).")
add("Prune capabilities disproven in two consecutive sweeps from the register", "QUEUED",
    A + "the prune list names each capability with both disproving receipt ids; register count before/after recorded; pruning is a register change only, no provider accounts touched.")
add("Link every proof verdict to its receipt in the capabilities response", "QUEUED",
    A + "for a sample of 20 proven capabilities, /v1/capabilities proof fields resolve to stored receipts that verify (verify-failure count = 0).")

# ---- E. Governor + Worker Protocol conformance (18) ----
add("Prove ternary extraction writes receipts.ternary_verdict as a first-class column (protocol A1)", "QUEUED",
    A + "a D1 query over >= 50 production receipts shows ternary_verdict populated from the column (not parsed from JSON) with the +1/0/-1 distribution recorded.")
add("Prove auto-prune fires exactly one prune receipt per pruned job (protocol A2)", "QUEUED",
    A + "in staging, one -1 verdict produces prune receipts whose count equals the pruned-job count (diff = 0) and each carries taxonomy DISPROVEN_DEPENDENCY.")
add("Prove needs_evidence jobs never mint further evidence jobs (protocol A3 bound)", "QUEUED",
    A + "a staging chain of forced unknowns shows evidence jobs at depth 1 only; attempts to complete an evidence job with 0 mint nothing (mint count = 0).")
add("Prove ballot fan-out is all-or-nothing under queue backpressure (voting A1)", "QUEUED",
    A + "a ballot sized beyond remaining queue capacity returns 429 and creates 0 jobs (D1 count check), matching the frozen protocol text.")
add("Prove the ballot tally is a deterministic reduction over receipts (voting A2/A3)", "QUEUED",
    A + "replaying one completed ballot's receipts through the tally code reproduces its recorded result exactly (hash of tally output equal across 3 replays).")
add("Prove tie and below-quorum ballots resolve INCONCLUSIVE/EXPIRED, never fail-open (quorum policy)", "QUEUED",
    A + "staging ballots engineered for tie and for below-quorum-at-deadline record INCONCLUSIVE and EXPIRED respectively; neither produces a winning verdict (count = 0).")
add("Regression-test the REDTEAM-2 deadline validation fixes in the Rust governor", "QUEUED",
    "REDTEAM-2 (2026-10-07): non-finite/non-positive deadline_s reached an unhandled 500; fixed v0.6.7 in JS. " + A + "Rust tests cover NaN, negative, zero, and >30-day deadlines, each asserting a clean 400; suite green.")
add("Regression-test the ballot job_id sentinel fix in the Rust governor", "QUEUED",
    "REDTEAM-2 CRITICAL: ballot receipt INSERT omitted job_id (NOT NULL) and 500'd every terminal transition. " + A + "a Rust test drives a ballot to a terminal state and asserts the receipt row exists with job_id = ballot:<id>.")
add("Regression-test voter slug dedup and duplicate-voter rejection in ballot.rs", "QUEUED",
    "REDTEAM-2 HIGH: [V1,V1] voters and aa/bb vs aa_bb slug collisions 500'd. " + A + "tests assert 400s for duplicate voters and colliding slugs, and 0 orphan jobs created (count check).")
add("Run the full torture suite against the Rust worker on staging", "QUEUED",
    "Suites: torture_complete, torture_prune, torture_seal, torture_envelope (rs/exchange-core/tests/). " + A + "all four suites pass against the staging deployment; pass counts recorded per suite.")
add("Run the v07 parity suite against the production worker and record drift", "QUEUED",
    "v07_parity.rs: 21 tests at port time (PORT-GAPS-CLOSED-2026-11-22). " + A + "the parity run's pass/fail per test is recorded; any drift from 21/21 is named with its route.")
add("Build govern.rs unit coverage for the verdict-extraction edge cases", "QUEUED",
    "Baseline govern.rs: 2 tests. " + A + "tests cover missing ternary field, malformed verdict, and verdict on a failed execution; govern.rs test count >= 6 and green.")
add("Build ballot.rs quorum-edge unit coverage (exact-half, single-voter, all-abstain)", "QUEUED",
    "Baseline ballot.rs: 6 tests. " + A + "the three edge cases each assert the protocol outcome (strict >50% rule); ballot.rs test count >= 9 and green.")
add("Build policy.rs coverage for the allow_paid gate and key-scope checks", "QUEUED",
    "Baseline policy.rs: 1 test. Production allow_paid=0. " + A + "tests prove a paid capability claim is denied with allow_paid=0 and allowed in a test config with it set; policy.rs test count >= 5.")
add("Verify dissent is preserved in full on ballot receipts", "QUEUED",
    "Frozen protocol: dissent is kept on the ballot receipt in full. " + A + "one completed minority-dissent ballot's receipt contains every dissenting vote's model id and verdict (count matches the tally's dissent count).")
add("Verify vote extraction stays mechanical with an adversarial-output fixture set", "QUEUED",
    "Frozen protocol: extraction is regex/normalized exact-match, no LLM judging. " + A + "fixtures with prose-wrapped, negated, and contradictory outputs extract the recorded verdicts; any fixture needing judgement is classified unknown (misclassification count = 0).")
add("Audit WORKER-PROTOCOL-v1 amendment conformance in a single evidence table", "QUEUED",
    A + "one table maps amendments A1-A3 + voting A1-A3 to their proof items on this board; every amendment has >= 1 closed proof or a named open item.")
add("Draft the protocol v1.1 amendment for streaming loop traces for Zack's approval", "SPECIFIED",
    "WORKER-PROTOCOL-v1 is FROZEN; changes require Zack's explicit approval. Draft only. " + A + "a draft amendment text exists in ~/workspace/exchange/docs/ and is marked UNAPPROVED; no code or config changes made.")

# ---- F. D1 operations (14) ----
add("Verify the d1-mirror snapshot signature and freshness against production D1", "QUEUED",
    A + "d1-mirror.db.sig verifies; mirror row counts per table are compared to production via d1q-full.py and every delta is explained by writes after the snapshot timestamp (unexplained delta = 0).")
add("Run a D1 export-and-restore drill into a scratch database", "QUEUED",
    A + "production EXCHANGE_DB exports and restores into a scratch D1; restored table counts and the receipts-chain sample verify (3 sampled envelopes re-verify from restored bytes).")
add("Diff the live D1 schema against migrate.rs DDL and record drift", "QUEUED",
    A + "a schema diff lists every table/column/index present in one and not the other; drift count recorded (target 0 after SRX-002 lands; pre-existing drift named).")
add("Baseline D1 rows-read per cron cycle after the A3 gated ensure_migrated path", "QUEUED",
    "Cross-ref INX-036 (the 7-day A3 production proof, Estate Infrastructure). This item baselines the per-cycle number it judges against. " + A + "rows-read per cycle is recorded for >= 14 cycles with the cold-isolate cycles identified; median and max stated.")
add("Add a rows-read budget check to the loop-health query in d1q-full.py", "QUEUED",
    A + "the check flags any cycle above the recorded budget with cycle timestamp and rows-read; run over the baseline window it flags exactly the cycles above budget (count matches hand count).")
add("Audit the config_log table for unexplained configuration changes", "QUEUED",
    A + "every config_log row in the audit window maps to a ledger entry or a named operator action; unexplained rows = 0 or are listed individually.")
add("Drill an EXCHANGE_KEY rotation on staging with receipt continuity proof", "QUEUED",
    "Procedure drill only; no production secret is rotated (secret freeze holds). " + A + "staging receipts minted pre-rotation still verify post-rotation under the recorded key-handling path, and new receipts verify under the new key (failure count = 0).")
add("Verify evidence-graph.db sync against D1 receipts for one window", "QUEUED",
    A + "for a 24h window, evidence-graph.db node count for receipts equals the D1 receipts count (diff = 0) or each missing node is named.")
add("Set a receipts-table growth record with weekly row counts", "QUEUED",
    A + "a growth record lists receipts rows per week since the flip (2026-11-23) from D1 counts; the series has no gaps (week count matches calendar).")
add("Verify the d1-mirror refresh path (refresh-mirror.py) end to end", "QUEUED",
    A + "one refresh run completes; the new mirror's .sig verifies and its snapshot timestamp is newer than the previous mirror's.")
add("Test D1 busy-error behaviour on the claim path with an injection drill", "QUEUED",
    A + "under injected SQLite busy errors in staging, claims either succeed after retry or fail with a recorded error; zero claims end in an ambiguous state (D1 audit count = 0 ambiguous).")
add("Record the EXCHANGE_DB backup cadence and restore owner in a runbook page", "QUEUED",
    A + "the runbook page names the backup artifact, its location, the restore command sequence, and the last drill date; the named artifact exists and its hash verifies.")
add("Audit key_config rows against the 11 live keys without reading secret values", "QUEUED",
    A + "key_config row count and key names match /v1/config (11 keys); the audit output contains names and counts only (secret-value strings present = 0).")
add("Prove the A3 epoch-PK lookup path executes once per cold isolate", "QUEUED",
    "FLIP-EXECUTED: the Rust worker runs the A3 gated ensure_migrated() path, epoch PK lookup per cold isolate. " + A + "staging cold-start probes show exactly 1 epoch lookup per fresh isolate across >= 5 cold starts.")

# ---- G. Rollback + deploy discipline (10) ----
add("Drill the rollback to the worker.js copy in backups/2026-11-22-flip on staging", "QUEUED",
    "Rollback target: worker.js sha256 57026745503f2f29016c78ea46682a98aebdfad406df77f9d5914d307919acf8 (A3-patched production JS). " + A + "staging serves the JS copy with health 200 / version 0.7.3 and the drill log records the artifact hash actually deployed.")
add("Regenerate PARITY-BASELINE.json against the live Rust worker", "QUEUED",
    A + "a fresh baseline captures health, /v1/capabilities totals (656 expected), and /v1/config; every field either matches the pre-flip baseline or its delta is explained in the file.")
add("Script the post-deploy cron-cycle confirmation the flip record left manual", "QUEUED",
    "FLIP-EXECUTED §5.3 left the first-cycle health/claim/D1-burn confirmation as an owner's manual pass. " + A + "a script performs the three checks against a caller-supplied deploy timestamp and exits nonzero on any failure; dry-run output recorded.")
add("Audit deploy-exchange-070.py for secret handling and idempotence", "QUEUED",
    A + "the audit records that the script never prints secret values (grep-verified, hits = 0) and that a second run against the same target is a no-op or fails safe.")
add("Gate the next Exchange version behind a staging parity run", "SPECIFIED",
    A + "a written gate record states the required staging evidence (parity suite, torture suite, envelope vectors) before any production PUT; the checklist carries >= 3 named evidence gates each with a pass count, and names the FLIP-READINESS precedent sections it follows.")
add("Verify wrangler.toml field parity between the Rust tree and production settings", "QUEUED",
    A + "name, account, compatibility_date, D1 id (0ea89801-9b0a-4efa-9d2f-170d7d285e69), and cron [*/30] match the live settings readback field by field (mismatch count = 0).")
add("Record the rollback decision criteria as a checklist in the Exchange runbook", "QUEUED",
    A + "the checklist names the observable triggers (claim failure rate, envelope rejection rate, D1 error rate) with thresholds traceable to the flip record's verification set.")
add("Prove the worker.js rollback copy still passes node --check and its own battery", "QUEUED",
    A + "node --check passes on the backup copy and the JS-side battery subset runs green against a staging deploy of the copy (pass counts recorded).")
add("Snapshot production D1 immediately before the next deploy as a standing step", "SPECIFIED",
    A + "the deploy procedure record adds a pre-deploy D1 snapshot step with artifact naming and hash verification, following the 2026-11-22-flip backup precedent.")
add("Verify both production secrets persisted across the next upload without re-provisioning", "QUEUED",
    "Names/types only — secret values are never read or printed (flip precedent). " + A + "post-upload settings readback lists exactly 2 secret_text bindings (EXCHANGE_KEY and PL_SIG_KEY); absence of either (count < 2) fails the check loudly.")

# ---- H. Load, throughput, latency characterization (16) ----
add("Benchmark claim throughput at the cron boundary in a staging load run", "QUEUED",
    A + "the run reports sustained claims/sec over >= 10 minutes at the staging queue cap with the 429 onset depth recorded.")
add("Build the stage-latency histogram for the full 656-capability probe sweep", "QUEUED",
    A + "the sweep records per-capability probe latency; the histogram reports p50/p95/p99 and the 10 slowest capabilities by name.")
add("Benchmark D1 receipt-insert batches at 1k envelopes in staging", "QUEUED",
    A + "insert latency for 1,000 envelope rows is reported as total and per-row median; the batch either commits atomically or the partial-failure behaviour is recorded.")
add("Characterize ballot fan-out latency against voter count (2, 5, 10, 25 voters)", "QUEUED",
    A + "each voter count's fan-out completes with latency recorded; any count hitting backpressure 429 is named with the queue depth at refusal.")
add("Measure the cold-isolate penalty on the first claim after idle", "QUEUED",
    A + ">= 10 cold starts record first-claim latency vs warm-claim latency; the penalty median is stated with both distributions.")
add("Audit swarm-status.py output against live D1 queue counts", "QUEUED",
    A + "for 5 sampled moments, swarm-status queue numbers equal d1q-full.py counts (diff = 0) or each differing field is named.")
add("Compare Exchange-mediated claim rate against the direct NIM-era throughput record", "QUEUED",
    "Reference: recovery chat measured NIM-era sustained 59.2 RPM direct (ledger 17808). " + A + "a characterization note states the Exchange-mediated sustained RPM under the same job shape, with both numbers and the overhead delta.")
add("Curve queue depth against claim latency in a staged ramp", "QUEUED",
    A + ">= 5 queue depths each report claim latency p50/p95; the depth at which p95 doubles the empty-queue p95 is named.")
add("Measure governor verdict latency for the ternary extraction path", "QUEUED",
    A + ">= 100 completions record extraction latency; p95 stated and any completion exceeding 2x p95 is counted and sampled for cause.")
add("Measure envelope verification cost per receipt at production volume shape", "QUEUED",
    A + "verification time per envelope is reported for >= 500 receipts; the LCJ-1 canonicalization share of that time is stated separately.")
add("Characterize the 30-minute cron cycle's work distribution across its window", "QUEUED",
    A + "one production cycle's claims/completions are bucketed per minute from D1 timestamps; the peak minute and its share of cycle work are stated.")
add("Load-test the capabilities endpoint under concurrent proof sweeps", "QUEUED",
    A + "concurrent sweep load records /v1/capabilities latency and error rate; the concurrency level at which errors exceed 1% is named (or stated as beyond the tested cap).")
add("Measure D1 rows-read growth per 100 claims for the burn budget", "QUEUED",
    A + "rows-read per 100 claims is computed for >= 5 windows from analytics; the figure feeds the budget check with its variance stated.")
add("Benchmark the tally reduction over a 25-voter ballot's receipts", "QUEUED",
    A + "tally wall-time for the largest ballot class is recorded; replay determinism (3 identical hashes) is asserted in the same run.")
add("Profile the proof-sweep wall time per provider key for sweep scheduling", "QUEUED",
    A + "each of the 11 keys reports its last sweep duration; the schedule derived from them fits a full sweep inside one caller-chosen window (window size recorded).")
add("Record a throughput baseline pack for the Rust worker's first month", "QUEUED",
    A + "the pack assembles claims/day, completion rate, verdict mix, and rows-read/day for 2026-11-23 to 2026-12-23 from D1 counts; every figure cites its query.")

# ---- I. Cost accounting (10) ----
add("Verify ballot-cost-rollup.py totals against stored ballot receipts for 10 ballots", "QUEUED",
    A + "for 10 completed ballots, rollup totals equal the sum of vote-job costs on the receipts (diff = 0 for all 10) or each differing ballot is named.")
add("Audit cost_basis values on vote receipts for completeness", "QUEUED",
    A + "a D1 sample of >= 100 vote receipts shows cost_basis present on all (missing count = 0) or the missing set is listed by job id.")
add("Reconcile the ACCOUNT stage totals against provider usage for one key for one week", "QUEUED",
    A + "for one provider key and one week, Exchange-recorded cost totals and the provider's own usage figure are both stated; unexplained receipt ids in the delta = 0 or each is listed by id.")
add("Prove the allow_paid=0 gate blocks paid capability claims in production config", "QUEUED",
    "Read-only probe against live config; no paid call is executed. " + A + "the probe records allow_paid=0 from /v1/config and a denied paid-claim attempt's error shape from staging with the same config.")
add("Itemize the proof-sweep spend per paid key in a sweep cost record", "QUEUED",
    A + "each paid key's sweep lists calls made and cost per call; the record total equals the sum of per-key totals.")
add("Price the ballot quorum path per voter count in a cost table", "QUEUED",
    A + "the table states measured cost per ballot at 2/5/10/25 voters from completed ballot receipts (no new paid spend beyond one small ballot if needed, itemized).")
add("Flag negative or duplicate cost entries in the receipts store with an audit query", "QUEUED",
    A + "the query runs over production receipts; negative-cost rows and duplicate (job_id, cost) pairs are counted (expected 0; any hit listed by id).")
add("Verify unfunded capabilities never execute a paid call through the claim path", "QUEUED",
    A + "staging claims against an unfunded capability terminate without a provider charge (provider-side usage delta = 0) and the refusal is receipted.")
add("Record per-claim average cost by capability family for the monetization pack", "QUEUED",
    A + "inference/embedding/other family averages are computed from >= 200 receipts each or the shortfall is stated; figures cite their D1 query.")
add("Audit register-batch.jsonl cost fields before the next capability registration batch", "QUEUED",
    A + "every row in register-batch.jsonl carries a cost class in {free, paid, unfunded} (invalid count = 0) before register-capabilities.py runs.")

# ---- J. Security + red-team follow-through (20) ----
add("Close the battery-v5 late-vote injection UNKNOWN with a staging verdict", "QUEUED",
    "battery-v5 (2026-10-07) left late-vote injection UNKNOWN (declined to flood the shared governor). " + A + "a staging run injects a vote after ballot close and records PROVEN or DISPROVEN for tally contamination (tally unchanged = disproven).")
add("Close the battery-v5 expired-ballot re-decision UNKNOWN with a staging verdict", "QUEUED",
    A + "a staging run attempts to re-decide an EXPIRED ballot; the verdict (accepted = proven defect, refused = disproven) is recorded with the response codes and the ballot tally hash compared before/after (changed = defect).")
add("Close the rt2-dup-replay findings against the Rust worker", "QUEUED",
    "rt2-dup-replay-REPORT.md + log in ~/workspace/exchange/. " + A + "each finding in the report is re-run against staging Rust and marked closed-fixed or still-open with its probe output.")
add("Promote the redteam2 ballot-forgery suite into the workspace test set", "QUEUED",
    "rs/exchange-core/src/redteam2-ballot-forgery exists as a harness path. " + A + "the forgery cases run in cargo test and pass; the case count is recorded and forged ballots accepted = 0.")
add("Run the SPREE red-team A2 follow-up probes against the Rust worker", "QUEUED",
    "SPREE-REDTEAM-A2.md + SPREE-SUMMARY-A1.md in ~/workspace/exchange/. " + A + "every A2 follow-up probe has a recorded verdict against staging; open items are listed individually, not summarized away.")
add("Extend the envelope tamper suite with the preserve_order wire-order case", "QUEUED",
    "Root cause class of the Nov 22 defect: canonical bytes differ by key order. " + A + "torture_envelope gains a case where the same envelope arrives in 3 key orderings; valid orderings verify and tampered ones reject (counts recorded).")
add("Probe the ingest gate with malformed envelopes across every gated route", "QUEUED",
    "Cross-ref SRX-043 (the UF-022 operational proof itself, Spec Reconciliation). This item is the Exchange-side fixture build. " + A + "fixtures cover bad sig, wrong env version, missing fields, and oversized payload per gated route; every fixture is rejected (accept count = 0).")
add("Probe authentication fail-closed behaviour on the claim route family", "QUEUED",
    A + "missing, malformed, and wrong-key auth each return 401/403 on the claim routes in staging (any 200 = a named defect).")
add("Probe authentication fail-closed behaviour on the ballots route family", "QUEUED",
    A + "missing, malformed, and wrong-key auth each return 401/403 on ballot create/read routes in staging (any 200 = a named defect).")
add("Probe authentication fail-closed behaviour on the config route family", "QUEUED",
    A + "unauthenticated /v1/config and /v1/config/log writes are refused in staging (refusal codes recorded); reads follow the recorded policy exactly.")
add("Probe authentication fail-closed behaviour on the capabilities write path", "QUEUED",
    A + "unauthenticated capability registration attempts (3 auth classes probed) are refused in staging; the register-batch path with valid auth succeeds exactly once per batch row (success count = row count).")
add("Audit deploy and probe scripts for secret-value printing", "QUEUED",
    A + "grep over deploy-*.py, d1q-full.py, swarm-status.py, test-exchange-key.py and harness scripts finds 0 lines that print a secret value; the audit lists the files checked (names only).")
add("Verify PL_SIG_KEY handling never logs envelope secrets in worker logs", "QUEUED",
    A + "a staging run with debug logging exercises valid and tampered envelopes; log output is grepped for key material patterns (hits = 0).")
add("Test queue-cap exhaustion behaviour for non-ballot job submissions", "QUEUED",
    A + "staging fills the queue with ordinary jobs; submissions past the cap are refused with the recorded code and 0 jobs are silently dropped (D1 count reconciliation).")
add("Test the governor's behaviour when D1 writes fail mid-completion", "QUEUED",
    A + "with writes fault-injected in staging, a completion either fully lands (receipt + state) or fully rolls back; ambiguous half-states found = 0.")
add("Fuzz the ballot creation payload against the REDTEAM-2 input classes", "QUEUED",
    A + "the fuzz set covers the 13 DISPROVEN classes from battery-v5 plus type-confusion variants; every case returns a clean 400/401 (500 count = 0).")
add("Verify the 30-day ballot deadline cap holds in the Rust governor", "QUEUED",
    A + "deadline_s above the 30-day cap is rejected or clamped per the frozen protocol, with the observed behaviour recorded against the protocol text.")
add("Audit the evidence-graph sync for receipt-to-node forgery resistance", "QUEUED",
    A + "a forged receipt injected into the sync input is rejected (node created = 0) or the gap is recorded as a named defect with the probe output.")
add("Re-run the worker-battery v4 integrity suite against the Rust worker", "QUEUED",
    "worker-battery-v4-integrity.py in ~/workspace/exchange/. " + A + "the suite's checks pass against staging Rust or each failure is mapped to a JS-vs-Rust behaviour note (counts recorded).")
add("Record the Exchange security posture against the fail-closed seed in migrate.rs", "QUEUED",
    "PORT-GAPS-CLOSED: migrate() carries a fail-closed seed. " + A + "a fresh scratch deployment boots with the seed defaults; probes confirm paid access denied and unconfigured routes closed (open-by-default findings = 0).")

# ---- K. Monetization gateway (SPECIFIED designs) (10) ----
add("Specify per-call pricing metadata on the capability register for buyer-facing sale", "SPECIFIED",
    "Zack's Nov 22 direction: sell organelles/microservices per-call through a Cloudflare monetization gateway. Design only. " + A + "a spec names the price fields, currency, and per-call unit for capability rows; it cites the existing cost-class fields it extends.")
add("Specify the Exchange metering export a buyer's invoice is built from", "SPECIFIED",
    A + "the spec defines the export (receipt ids, capability, cost, timestamp) and proves the fields exist in current receipts by a sample query over >= 50 receipts.")
add("Specify org-037 payout-split integration for Exchange-mediated sales", "SPECIFIED",
    "org-037 is the estate payout-split organelle (simulation type-level; real-money path deliberately unbuilt). " + A + "the spec maps a sale receipt to a split input and names the type-level barrier that must be lifted deliberately, by Zack's decision, before any real payout.")
add("Specify the buyer-facing capability catalogue generated from /v1/capabilities", "SPECIFIED",
    A + "the spec defines the catalogue projection (proven/usable only, prices, families) and a sample projection over live data contains 0 unproven entries.")
add("Specify tenant isolation for a self-hosted Exchange instance", "SPECIFIED",
    "Self-host doctrine: user instances are sovereign nodes with their own keys and data. " + A + "the spec lists every production-specific value (D1 id, key names, account id) a tenant replaces, verified against wrangler.toml and the settings readback.")
add("Specify the RBAC gate for buyer API keys on the Exchange", "SPECIFIED",
    "Cross-ref the MCP vending-machine decisions (custody, contract fork, token form — Zack's to decide). " + A + "the spec states the key scopes needed for buyer access as a counted scope list and marks every undecided point as a named Zack decision (decision count recorded); nothing is implemented.")
add("Specify Stripe linkage for Exchange per-call charges", "SPECIFIED",
    A + "the spec maps a metered export batch to a Stripe charge object field by field; mapped-field count and gap count are both recorded, and any field with no Exchange source is named as a gap.")
add("Specify rate and quota tiers for buyer keys derived from measured throughput", "SPECIFIED",
    A + "tier numbers in the spec cite the wave-9 throughput characterization items as their source (no invented limits); unsourced numbers = 0.")
add("Specify the refund and dispute path for a failed paid call", "SPECIFIED",
    A + "the spec traces one failed-call scenario end to end (claim, provider failure, receipt, refund trigger — 4 steps) and names the receipt state each of the 4 steps requires.")
add("Specify a public status and proof page for the Exchange as a sellable service", "SPECIFIED",
    A + "the spec lists the page's data sources (health, proven counts, throughput pack) and confirms each is producible from existing endpoints or queries (gap count recorded).")

# ---- L. Interop + consumers (14) ----
add("Run the Exchange-side half of the MNEME receipt interop in a joint staging flow", "QUEUED",
    "Cross-ref MSX-141 (the Memory System-side item). " + A + "one MNEME-minted receipt verifies at the Exchange gate and one Exchange receipt verifies in the MNEME verifier, both directions logged with receipt ids.")
add("Feed Exchange verdicts into MNEME as provenance-carrying assertions for one batch", "QUEUED",
    A + ">= 20 verdicts land as MNEME assertions whose provenance resolves to Exchange receipt ids (unresolvable count = 0).")
add("Verify the ai-router's Exchange consumption path after the Rust flip", "QUEUED",
    "ai-router is a registered consumer and a failover-pool key. " + A + ">= 5 ai-router-submitted jobs complete through the Rust worker with receipts; failures, if any, are named per job.")
add("Verify SkidZ-minted receipts at the Exchange gate for one game batch", "QUEUED",
    A + "one batch of SkidZ receipts verifies at ingest (failure count = 0) or each failure is named with its envelope defect.")
add("Route one org-035 live model call through the Exchange claim path", "QUEUED",
    "org-035 ref-model-call-live is the estate live-call organelle. " + A + "the call completes via claim/complete with a stored receipt whose capability matches the requested model.")
add("Drive one full-send wave's claims through the Exchange from the wave driver", "QUEUED",
    A + "one wave's jobs are claimed and completed via the Exchange; the wave's done-receipts reconcile 1:1 with Exchange receipts (diff = 0).")
add("Verify the Exchange MCP server's tools against the Rust worker after INX-051", "QUEUED",
    "Cross-ref INX-051 (the Python-to-Rust MCP port itself, Estate Infrastructure). " + A + "every tool in the ported server's tools/list executes once against production with a recorded verdict (failure count itemized).")
add("Verify the governor MCP server's tools against the Rust worker after INX-056", "QUEUED",
    "Cross-ref INX-056 (governor MCP port, Estate Infrastructure). " + A + "every governor tool executes once against staging with a recorded verdict.")
add("Register one new organelle as an Exchange resource with capabilities", "QUEUED",
    A + "the resource count moves 42 -> 43 with the new resource's capabilities enumerated; the registration batch record and its hash are filed.")
add("Verify evidence-graph-sync consumes Rust-worker receipts without loss", "QUEUED",
    A + "for one post-flip day, synced receipt nodes equal D1 receipts written that day (diff = 0) or each loss is named.")
add("Prove a second estate consumer (pattern10x worker) registers and claims cleanly", "QUEUED",
    "register-pattern10x-worker.py is the existing registration path. " + A + "the pattern10x worker claims and completes >= 3 jobs with receipts on the Rust worker.")
add("Cross-verify one Exchange receipt in the proof-ledger verifier (pl)", "QUEUED",
    A + "pl verifies the sampled production receipt's envelope and the verification output is recorded; a tampered copy of the same receipt is rejected in the same run.")
add("Specify the Exchange as the metering point for organelle composition calls", "SPECIFIED",
    A + "the spec traces a two-organelle composition through claim receipts and shows the metering points; the unmetered-hop count is recorded and any unmetered hop is named.")
add("Audit registered consumers against the 42 resources for stale entries", "QUEUED",
    A + "each of the 42 resources is marked active or stale with its last-claim timestamp from D1; the stale list is the deliverable (count recorded).")

# ---- M. Docs, manual, ops (15) ----
add("Write the Exchange manual in the universal Manual Forge format", "QUEUED",
    "Manual Forge standard (Nov 20): every system ships a manual in the universal format. " + A + "the manual covers claim/complete/ballots/capabilities/config from the frozen protocol and passes the forge structure check; section count recorded.")
add("Diff the local BUILD-RECORD.md against the recovered zip copy and record supersession", "QUEUED",
    "WO-M3-NOTE: local sha 19e49be9... differs from the zip copy sha 49f142cbb962...; diff not run in that pass. " + A + "the diff is produced and each differing section is classified (post-snapshot evolution vs contradiction); the classification table is filed with both hashes.")
add("Keep the M-3 directive watch as a standing search item over new surfaces", "QUEUED",
    "M-3 state: UNPINNED-DOCUMENT / PINNED-EXECUTION-RECORD (WO-M3-NOTE). " + A + "each new estate surface (Takeout, older chat exports) gets one recorded search pass with hit counts; the item closes only when the document itself surfaces.")
add("Write the cron-failure runbook for a missed */30 cycle", "QUEUED",
    A + "the runbook's detection query and recovery steps are executed once against a simulated gap of exactly 1 missed cycle in staging (drill log recorded with the cycle count).")
add("Consolidate the operator probe scripts into one documented index", "QUEUED",
    A + "d1q-full.py, swarm-status.py, test-exchange-key.py, submit-proof-jobs.py and ballot-cost-rollup.py are indexed with purpose and last-run verdict; every indexed script runs once read-only (failure count itemized).")
add("Record the flip-week verification set as the standing release checklist", "QUEUED",
    A + "FLIP-EXECUTED + FLIP-FINAL-PREP checks are extracted into a checklist file; the checklist entry count equals the number of distinct checks extracted, and each entry names its source document and section.")
add("Audit the exchange tree for stale pre-flip JS-era documents", "QUEUED",
    A + "every .md in ~/workspace/exchange/ is classified current, historical, or superseded in an index; the three class counts sum to the tree's .md file count, and superseded files name their successor document.")
add("Verify worker.js and the Rust worker agree on the health payload shape", "QUEUED",
    A + "health responses from staging deployments of both implementations diff to 0 unexplained fields (field list recorded).")
add("Record the v070 stage-review open items as tracked Exchange work", "QUEUED",
    "v070-stage-review.md in ~/workspace/exchange/. " + A + "each open item in the review maps to a board row id or a new EXC item; unmapped count = 0.")
add("Index the redteam2 artifacts into the Exchange security record", "QUEUED",
    A + "redteam2-quorum-REPORT, rt2-dup-replay, battery-v3/v4/v5 and SPREE reports are indexed with dates and verdict summaries; every artifact file exists at its indexed path (missing = 0).")
add("Write the operator page for reading verdict mix shifts in production", "QUEUED",
    A + "the page defines the +1/0/-1 mix queries and one worked example computed from production D1 with the numbers recorded.")
add("Verify the LICENSE and attribution files match the Rust tree's vendored crates", "QUEUED",
    A + "the vendored-dependency list from cargo metadata is compared to the attribution record; unlisted vendored crates = 0.")
add("Record the Exchange D1 identifier and bindings in the estate infrastructure register", "QUEUED",
    A + "the register entry names EXCHANGE_DB 0ea89801-9b0a-4efa-9d2f-170d7d285e69, the two secret binding names (names only), and the cron trigger; a readback probe confirms each field.")
add("Schedule the first-month flip anniversary verification pack", "SPECIFIED",
    A + "a dated checklist for 2026-12-23 lists the re-verifications (parity, proof counts, burn, rollback readiness) with the queries each needs; no results are pre-claimed.")
add("Close the wave-9 board with a SQL-verified Exchange project count", "QUEUED",
    A + "a live board query returns Project = Exchange count = 200 and Source = Expansion Wave 9 count = 199 (or the shortfall is named exactly).")

VERBS = set("""store adjudicate draft baseline load-test reconcile probe re-run drive register cross-verify map stream instrument prove audit verify close add record build accept export converge recompute-verify cross-link intake decide prepare pin reproduce correlate test extract swap sweep-prove band-prove lock define run disposition re-probe prune link regression-test fuzz schedule write diff keep consolidate index price flag itemize specify feed route drill regenerate script gate snapshot extend promote measure curve compare profile set assemble benchmark characterize stage enumerate refresh""".split())

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

def main():
    existing = []
    for f in ("rows_abf.jsonl", "rows_cdeg.jsonl"):
        for line in open(f"/home/hatch/workspace/notion-board/extract/{f}"):
            r = json.loads(line)
            if r.get("Project") == "Exchange":
                existing.append(r)
    assert len(existing) == 1, f"existing Exchange rows = {len(existing)}"
    ex_titles = {norm(r["Title"]) for r in existing}
    ex_ids = {r["ID"] for r in existing}
    assert len(rows) == 199, f"items = {len(rows)}"
    seen = set()
    out, fails = [], []
    for i, r in enumerate(rows, 1):
        rid = f"EXC-{i:03d}"
        title, status, ev = r["Title"], r["Status"], r["Evidence"]
        problems = []
        if rid in ex_ids: problems.append("id collides with existing")
        if norm(title) in ex_titles: problems.append("title dup vs existing WO-19")
        if norm(title) in seen: problems.append("title dup within new set")
        seen.add(norm(title))
        first = re.split(r"[\s/]", title)[0].lower().strip("§")
        if first not in VERBS: problems.append(f"first word not a known verb: {first}")
        if status not in ("SPECIFIED", "QUEUED"): problems.append(f"bad status {status}")
        if "Acceptance:" not in ev or len(ev) < 40: problems.append("acceptance missing/thin")
        if not re.search(r"\d|hash|sha256|count|probe|test|verify|verifies|diff|equal|sum", ev): problems.append("acceptance has no test/count/hash/probe element")
        if problems:
            fails.append((rid, title, problems))
        out.append({"ID": rid, "Title": title, "Project": "Exchange", "Status": status,
                    "Owner": OWNER, "Evidence": ev, "Source": SRC})
    if fails:
        for f in fails: print("GATE FAIL:", f)
        print(f"{len(fails)} items failed the gate"); sys.exit(1)
    with open("/home/hatch/workspace/notion-board/extract/rows_exc.jsonl", "w") as fh:
        for r in out: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print("GATE PASS: 199 rows written; statuses: " +
          str({s: sum(1 for r in out if r['Status'] == s) for s in ('SPECIFIED', 'QUEUED')}))

if __name__ == "__main__":
    main()


