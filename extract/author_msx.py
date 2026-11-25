#!/usr/bin/env python3
"""Author + gate the 152 Memory System expansion rows (MSX-001..152).
Gate: unique IDs; no title dup vs existing 48 or within set (normalized);
verb-first title naming a concrete artifact; Evidence carries a checkable
acceptance; Status in {SPECIFIED, QUEUED}. Emits rows_msx.jsonl."""
import json, re, sys

OWNER = "memory-system track (main chat)"
SRC = "Expansion Wave 1"
PROJ = "Memory System"

# (title, status, evidence)
ITEMS = [
# ---- A: steering S13 demonstration, granular (18) ----
("Build the mneme-demo harness crate scripting all 15 steering §13 steps", "QUEUED", "Acceptance: cargo run -p mneme-demo prints one PASS/FAIL line per §13 step and exits non-zero on any FAIL."),
("Boot a fresh agent from a minimal mneme-boot bundle inside the §13 demo", "QUEUED", "Acceptance: bundle byte size printed and within the 4-slot boot contract; bundle sha256 recorded in the demo receipt."),
("Prove the demo agent identifies its task and position from the boot bundle alone", "QUEUED", "Acceptance: asserted task id and position string equal the seeded values in a mneme-demo test."),
("Resolve the task manual through mneme-manual during the demo boot", "QUEUED", "Acceptance: resolved section sha256 equals the mneme-manual catalog hash for that section."),
("Request a scoped projection through mneme-gate for the demo agent", "QUEUED", "Acceptance: projection contains 0 assertions outside the granted scope set, count asserted in test."),
("Refuse a tampered grant presented at the demo gate", "QUEUED", "Acceptance: typed refusal returned and a refusal receipt appended to the demo chain."),
("Retrieve a seeded historical assertion through the demo projection", "QUEUED", "Acceptance: returned assertion id equals the seeded id and its provenance span resolves as Reconciled."),
("Seed a superseded fact pair and surface the closed validity interval in the demo", "QUEUED", "Acceptance: the agent view shows valid_to set on the retired assertion; the stale value is never returned as current."),
("Resolve the successor of a superseded fact through temporal resolution in the demo", "QUEUED", "Acceptance: successor assertion id equals the seeded successor id."),
("Drive a seeded evidence conflict through mneme-conflict in the demo", "QUEUED", "Acceptance: engine verdict recorded and exactly 1 conflict receipt appended to the demo chain."),
("Attempt an unauthorized cross-scope read inside the demo and assert the refusal", "QUEUED", "Acceptance: refusal matches the FIX-1 all-scopes check; 0 bytes of the foreign scope returned."),
("Verify the complete demo sequence with mneme-observer", "QUEUED", "Acceptance: observer StoreReport.ok == true over the demo store."),
("Assert every demo state transition carries a signed lucidota-receipt/1 envelope", "QUEUED", "Acceptance: receipt count == transition count in the demo log and every signature verifies."),
("Restart every demo component mid-sequence and resume the demonstration", "QUEUED", "Acceptance: post-restart projection hash equals the pre-restart projection hash."),
("Verify the complete demo history after the restart", "QUEUED", "Acceptance: chain verification passes over 100% of demo receipts post-restart."),
("Prove mneme-observer holds no execution path over the demo store", "QUEUED", "Acceptance: observer public API exposes 0 write methods (API-surface test) and a planted write attempt returns a typed error."),
("Prove the demo agent works without opening the underlying corpus files", "QUEUED", "Acceptance: file-handle audit during the demo run shows 0 opens of raw corpus files outside the projection path."),
("Trace every claim in the demo transcript to a resolving evidence span", "QUEUED", "Acceptance: automated span walk resolves 100% of cited spans; unresolved count == 0."),
# ---- B: steering S14 deliverables, granular (14) ----
("Merge SPEC-2026-11-23 and Amendment 01 into one updated architecture specification", "SPECIFIED", "Acceptance: merged doc strikes the superseded erasure language; section inventory reconciles against both source documents."),
("Draw the component-map architecture diagram from the live crate list", "QUEUED", "Acceptance: diagram node count == workspace crate count in the memory-system Cargo.toml."),
("Draw the amended read-path and write-path diagrams with Stage 0 outermost", "QUEUED", "Acceptance: both diagrams match SPEC §1.3/§1.4 plus Amendment A3.2 stage-for-stage, including gate + projection as Stage 0."),
("Build the signed-receipts index over every memory-system receipt", "QUEUED", "Acceptance: index entry count == count of .sig files under ~/workspace/memory-system/ and every indexed signature verifies."),
("Write the release acceptance report against the §16 definition of done, clause by clause", "SPECIFIED", "Acceptance: every §16 clause marked met or unmet with an evidence pointer; 0 clauses left blank."),
("Author the Lucidota manual chapter: operate", "QUEUED", "Acceptance: chapter resolves through mneme-manual with a catalog hash; start/stop/verify commands copied verbatim from the workspace."),
("Author the Lucidota manual chapter: inspect", "QUEUED", "Acceptance: every observer command in the chapter executed once against a copied store with output captured in the receipt."),
("Author the Lucidota manual chapter: extend", "QUEUED", "Acceptance: chapter covers adding a crate and a perspective layer, including the fail-closed unregistered-layer behaviour from the WO-A02 receipt."),
("Author the Lucidota manual chapter: verify", "QUEUED", "Acceptance: chapter covers receipt, seal, and chain-head witness checks and carries the WO-FIX-2 coordinated-truncation residual verbatim."),
("Author the Lucidota manual chapter: troubleshoot", "QUEUED", "Acceptance: entries for Unreconciled raw, StateRefused, and torn-line recovery, each naming the typed error and the recovery path."),
("Prove the Lucidota manual is retrievable through the MCP manual_resolve tool end-to-end", "QUEUED", "Acceptance: live stdio session returns the chapter text and the returned hash equals the catalog hash."),
("Publish the open-decisions register as a standalone document", "SPECIFIED", "Acceptance: register lists the 4 rail decisions + Reticulum license + golden-child + the D16 conflict note; entry count == the BUILD-STATE register count."),
("Freeze the benchmark results bundle (M04/M04C/M06B/M09/M09B/M15) into one hashed results directory", "QUEUED", "Acceptance: one sha256 per result file recorded in a bundle manifest; the manifest itself is signed."),
("Write the retrieval comparison report with the Mem0 column and NIM-vs-hashed columns in one table", "SPECIFIED", "Acceptance: every number in the table traces to a named receipt; 0 unsourced numbers."),
# ---- C: M16 full-corpus import + promotion + audit (19) ----
("Run backfill slices offsets 40000-140000 (10 slices of 10,000) with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 140,000."),
("Run backfill slices offsets 140000-240000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 240,000."),
("Run backfill slices offsets 240000-340000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 340,000."),
("Run backfill slices offsets 340000-440000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 440,000."),
("Run backfill slices offsets 440000-540000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 540,000."),
("Run backfill slices offsets 540000-640000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 640,000."),
("Run backfill slices offsets 640000-740000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 740,000."),
("Run backfill slices offsets 740000-840000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 840,000."),
("Run backfill slices offsets 840000-940000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 940,000."),
("Run backfill slices offsets 940000-1040000 with exact reconciliation per slice", "QUEUED", "Acceptance: each slice report satisfies rows_read == stored+replayed+refused; cumulative store lines reach 1,040,000."),
("Run the final backfill slices offsets 1040000-1100276 and close the corpus arithmetic", "QUEUED", "Acceptance: cumulative rows_read == 1,100,276 exactly across all slice reports."),
("Identify the author of the unreceipted slice-4 partial writes (7,842 records)", "QUEUED", "Acceptance: report names the process/session from eventd outbox + ledger correlation, or states UNKNOWN with every searched surface listed."),
("Add a single-writer ownership lock to the mneme-backfill store", "QUEUED", "Acceptance: a second concurrent writer is refused with a typed error; the refusal is proven by test."),
("Promote backfilled records into hypertimeline assertions, band offsets 0-300000, through C6 validation", "QUEUED", "Acceptance: promotion report promoted+refused counts reconcile exactly with the band total."),
("Promote backfilled records into hypertimeline assertions, band offsets 300000-600000, through C6 validation", "QUEUED", "Acceptance: promotion report promoted+refused counts reconcile exactly with the band total."),
("Promote backfilled records into hypertimeline assertions, band offsets 600000-900000, through C6 validation", "QUEUED", "Acceptance: promotion report promoted+refused counts reconcile exactly with the band total."),
("Promote backfilled records into hypertimeline assertions, band offsets 900000-1100276, through C6 validation", "QUEUED", "Acceptance: promotion report promoted+refused counts reconcile exactly with the band total."),
("Run the >=200-assertion span audit over promoted hypertimeline assertions", "QUEUED", "Acceptance: >=200 sampled assertions with per-assertion verdicts and >=99% spans valid."),
("Produce the unpromotable-records listing with per-record reason codes", "QUEUED", "Acceptance: listing count == total refused across all four promotion bands."),
# ---- D: D13 remaining path (14) ----
("Construct the Blind-Estate v3 frozen change set targeting event-shaped standing facts", "QUEUED", "Acceptance: set frozen with its sha256 recorded before any tuning run touches it."),
("Publish the v3 generation protocol (templates, seeds, class quotas) before generating v3", "SPECIFIED", "Acceptance: protocol file hashed; the generated set's class counts match the protocol quotas."),
("Score the rules-only mneme-conflict baseline on frozen v3 as before-evidence", "QUEUED", "Acceptance: recall, precision, and wrong retirements recorded with no head involved."),
("Export mneme-verify verdicts into a training-row feed for mneme-head", "QUEUED", "Acceptance: emitted row count == verdict receipt count in the source store; every row carries provenance."),
("Add verifier-verdict features to the change head as feature_vector3", "QUEUED", "Acceptance: new feature names append after the frozen v2 order; v2 model files still load (compatibility test)."),
("Train change-head-v3 over dev+v1+v2 with the verdict features", "QUEUED", "Acceptance: model file carries the provenance block (sets, hashes, counts, calibration) in the change-head-v2.json shape."),
("Classify every v2 abstention by fate class in an abstention analysis report", "QUEUED", "Acceptance: abstention counts reconcile exactly with the WO-M09B diagnose totals."),
("Prototype a chain-aware candidate channel for the old_not_a_head fate class", "QUEUED", "Acceptance: prototype recovers >=1 of the 10 v1 old_not_a_head pairs on dev surfaces with mneme-conflict rules untouched."),
("Widen change-pair candidate generation for the not_a_candidate fate class", "QUEUED", "Acceptance: candidate recall on the 6 v1 not_a_candidate pairs measured before/after; rules output byte-identical."),
("Run the single final check of the v3-trained combined system on frozen v3", "QUEUED", "Acceptance: exactly one scoring run; recall/precision/wrong retirements recorded against the pre-registered gate."),
("Write the D13 status determination after the v3 final check", "SPECIFIED", "Acceptance: states whether the ~55% donor class is reached, with the measured number; D13 closed or the remaining gap named numerically."),
("Add per-fate-class recall reporting to the mneme-bench harness", "QUEUED", "Acceptance: a v1 rerun reproduces the WO-M09B diagnosis counts class-for-class."),
("Pre-register the v3 calibration grid before any v3 training run", "SPECIFIED", "Acceptance: grid file hashed and timestamped before the trainer executes."),
("Re-run the v1 continuity test after every head change in the D13 line", "QUEUED", "Acceptance: rules-only v1 numbers byte-identical to the WO-M09B reproduction (27/154 recall, 15 wrong retirements)."),
# ---- E: real cross-encoder behind the M07 seam (8) ----
("Select the production cross-encoder by a measured 200-pair probe of the candidates", "QUEUED", "Acceptance: probe report names each candidate's served model id with quality and latency numbers; the selection follows the numbers."),
("Implement the selected cross-encoder behind the mneme-rerank seam via org-035", "QUEUED", "Acceptance: served-model headers recorded on every call; any substitution is loud in the receipt."),
("Add (query-hash, assertion-id) score caching to the reranker", "QUEUED", "Acceptance: cache hit rate measured on the v1 question set and reported in the receipt."),
("Re-run the WO-M07 gate on frozen v1 with the real cross-encoder", "QUEUED", "Acceptance: bars top-3 >= 78.4 and stale-first <= 6.0; outcome recorded pass or fail exactly as measured."),
("Re-run the reranker gate on the frozen v2 change split", "QUEUED", "Acceptance: top-3 and stale-first recorded against the same bars as the v1 gate."),
("Measure reranker latency p50/p95 over the full v1 question set", "QUEUED", "Acceptance: both percentiles in the receipt; any budget overrun named."),
("Set the reranker default from the gate outcomes and receipt the decision", "QUEUED", "Acceptance: default ON only if both gates pass; the decision receipt cites both gate runs by hash."),
("Add a caller-supplied reranker kill-switch knob with a behaviour test", "QUEUED", "Acceptance: knob off reproduces the WO-M04 hybrid numbers exactly on v1 (61.1/78.4/78.9/6.0)."),
# ---- F: observer + hypertimeline integrity (7) ----
("Run the full integrity_check over the 10 GB hypertimeline DB", "QUEUED", "Acceptance: check completes; report states total objects checked and every anomaly found (owed since WO-OBSERVER)."),
("Run mneme-observer over the complete ledger, all lines, not the 2,000-line head", "QUEUED", "Acceptance: anomaly census covers 100% of ledger lines."),
("Disposition the 25 seq-missing anomalies in the ledger head", "QUEUED", "Acceptance: each of the 25 gaps named with a cause or marked UNKNOWN; count == 25."),
("Disposition the 7 seq/line mismatches in the ledger head", "QUEUED", "Acceptance: each of the 7 mismatches named with a cause or marked UNKNOWN; count == 7."),
("Verify hypertimeline counts reconcile after the embedding drain finishes", "QUEUED", "Acceptance: sources/chunks/embeddings/assertions recounted against the drain's final report; every delta explained."),
("Define the observer report format v1 (JSON plus human summary) in mneme-observer", "SPECIFIED", "Acceptance: schema file committed and a sample report validates against it."),
("Cross-check the proof-ledger signature manifest against all memory-system receipts", "QUEUED", "Acceptance: every receipt sha cited in BUILD-STATE appears in the manifest or is listed as an exception; exception count reported."),
# ---- G: M17 PARTIAL fix WOs #3/#7/#8/#9 (11) ----
("Make EXPIRY a gate intrinsic in mneme-gate so an expired grant is refused under any policy", "QUEUED", "Acceptance: the t03 policy-without-the-gate test flips: an expired grant is refused even when policy data omits EXPIRY."),
("Add a policy-data lint flagging any shipped policy that omits the EXPIRY predicate", "QUEUED", "Acceptance: lint runs over every policy fixture in the workspace; findings count reported."),
("Run mneme-verify inline on the write path for negation-bearing extraction proposals", "QUEUED", "Acceptance: the t07 meaning-inverted poison files nothing retrievable as current."),
("Add a quarantine state for verifier-Contradicted assertions in mneme-spine", "QUEUED", "Acceptance: quarantined assertions are excluded from default recall, still held and citable as quarantined, and the transition is receipted (no-delete holds)."),
("Backfill-verify every claimed assertion in the backfill store with mneme-verify", "QUEUED", "Acceptance: verified + contradicted counts reconcile exactly with the claimed-assertion total."),
("Annotate verifier-contradicted assertions in lookup_current results", "QUEUED", "Acceptance: the t08 false claim returns with its Contradicted flag riding the record."),
("Open a conflict case automatically when the verifier flags a number/date mismatch on a current assertion", "QUEUED", "Acceptance: the case appears in the conflict queue with the verifier receipt linked."),
("Add a citation-relevance pre-check inside Spine::supersede", "QUEUED", "Acceptance: the t09 garbage successor citing an unrelated record is refused with a typed error."),
("Require a gate grant for supersede at the composition layer and test the bypass", "QUEUED", "Acceptance: a direct-spine supersede without a grant fails in the composed stack; the MCP path is unaffected."),
("Re-run the full mneme-redteam suite after the #3/#7/#8/#9 fixes land", "QUEUED", "Acceptance: updated verdict table; target 0 PARTIAL among #3/#7/#8/#9, with any residual named."),
("Write the M17 delta report for fixes #3/#7/#8/#9", "SPECIFIED", "Acceptance: before/after verdict per case with the flipping test named for each."),
# ---- H: float-seal audit, estate-wide (8) ----
("Audit every estate crate that seals serialized JSON containing floats", "QUEUED", "Acceptance: candidate list with file:line for every seal site across mneme-*, org-034, proof-ledger, and mneme-rail."),
("Fix the org-034 presentation seal if its verify path re-serializes floats", "QUEUED", "Acceptance: payload-as-string pattern per WO-M04B §3; a 17-digit-float round-trip test passes."),
("Fix float handling in the lucidota-receipt/1 envelope canonicalization (proof-ledger canon)", "QUEUED", "Acceptance: canonical bytes stable across a parse + re-serialize cycle; regression test committed."),
("Audit mneme-rail token serialization for float exposure", "QUEUED", "Acceptance: every numeric token field classified int or float in the audit table; any float is moved off the verify path."),
("Add a workspace guard test forbidding seals computed over re-serialized float text", "QUEUED", "Acceptance: guard proven by a live plant, the same pattern as the no-delete guard's plant tests."),
("Audit SkidZ and Exchange receipt code for the float-seal defect class", "QUEUED", "Acceptance: per-repo verdict (sound / defect found / not applicable) with file:line evidence."),
("Write the float-seal audit report with per-crate verdicts", "SPECIFIED", "Acceptance: every audited crate carries exactly one verdict: sound, fixed, or not-applicable."),
("Add the 17-digit float round-trip regression test to every crate that seals", "QUEUED", "Acceptance: test count == sealing-crate count found by the audit; all pass."),
# ---- I: manual-layer integration (7) ----
("Register the Lucidota manual in the mneme-manual catalog with per-section hashes", "QUEUED", "Acceptance: catalog grows by the chapter count and every section hash verifies on resolve."),
("Verify whether the SupDox Worker source exists on this box and record the verdict", "QUEUED", "Acceptance: search covers workspace + Drive inventory; verdict PROVEN-present or OWED restated with the searched surfaces listed."),
("Add a manual freshness check comparing catalog hashes to source file hashes", "QUEUED", "Acceptance: a deliberately edited source file trips the check and names the stale section (M17 #10 stays HELD under edits)."),
("Boot a second job type end-to-end through mneme-boot-manual (not the 'mem0' job)", "QUEUED", "Acceptance: bundle produced for the new job; a tampered catalog is still refused."),
("Author the memory-system operator runbook as a universal-format manual", "QUEUED", "Acceptance: runbook resolves through mneme-manual; every command in it executed once against a copied store."),
("Write manual sections for all six mneme-mcp tools", "QUEUED", "Acceptance: each tool's section resolvable by name through manual_resolve; count == 6."),
("Test tampered-manual refusal through the MCP surface", "QUEUED", "Acceptance: a stdio session presenting a tampered catalog gets a typed refusal, not partial content."),
# ---- J: rail local-adjudication hardening (8) ----
("Benchmark mneme-rail chain-replay rebuild cost at 1k/10k/100k receipts", "QUEUED", "Acceptance: rebuild wall times recorded at all three chain lengths (WO-FIX-4 named the O(chain) cost unbenchmarked)."),
("Add a chain checkpoint receipt kind so rail rebuild is O(since-checkpoint)", "QUEUED", "Acceptance: replay-after-restart test passes with a checkpoint mid-chain; rebuild time drops against the benchmark baseline."),
("Fuzz the TOKEN-CONTRACT-v1 token parser with malformed inputs", "QUEUED", "Acceptance: fuzz run completes with 0 panics; every rejection is a typed RailError."),
("Race two processes redeeming one single-use rail token", "QUEUED", "Acceptance: exactly 1 success and 1 Replay refusal carrying the original record."),
("Test rail token redemption at TTL boundaries (ttl-1, ttl, ttl+1)", "QUEUED", "Acceptance: boundary verdicts match the token contract at all three points."),
("Drill a kill mid-append during rail issuance and redemption", "QUEUED", "Acceptance: after restart both scopes' chains verify and no half-written token is redeemable."),
("Document the local-adjudication trust model in the Lucidota manual", "SPECIFIED", "Acceptance: the chapter states what local mode does NOT prove versus the live leg, checked against Amendment A1.3."),
("Measure org-034 seal-registry drift across restarts", "QUEUED", "Acceptance: presentations lower-bound drift quantified over 10 restart cycles (WO-FIX-4 named residual)."),
# ---- K: consolidation acceptance (4) ----
("Measure consolidation's effect on Blind-Estate v1 top-1", "QUEUED", "Acceptance: before/after top-1 recorded (the acceptance WO-M14 explicitly did not claim)."),
("Run mneme-consolidate over the fully backfilled corpus", "QUEUED", "Acceptance: link, cluster, and lesson-candidate counts reported; the run covers 100% of the store."),
("Review a 50-item sample of consolidation lesson candidates", "QUEUED", "Acceptance: accept/reject counts recorded per candidate with reasons."),
("Prove consolidation mutates links only over the full store", "QUEUED", "Acceptance: before/after diff of assertion states == 0 changes; link additions counted separately."),
]

ITEMS += [
# ---- L: perspective layers, scoped writes, ops hardening, benchmark rigor, interop (34) ----
("Implement the Causal layer generator for mneme-perspective (§A2.2)", "QUEUED", "Acceptance: the layer registers and a fixture projection over the Causal layer returns only causal-edge-reachable assertions."),
("Implement the Ownership layer generator for mneme-perspective (§A2.2)", "QUEUED", "Acceptance: the layer registers and a fixture projection over the Ownership layer returns only ownership-edge-reachable assertions."),
("Implement the Task layer generator for mneme-perspective (§A2.2)", "QUEUED", "Acceptance: the layer registers and a fixture projection over the Task layer returns only task-edge-reachable assertions."),
("Test that an unregistered perspective layer still fails closed after the new generators land", "QUEUED", "Acceptance: requesting an unregistered layer returns a typed refusal (the WO-A02 acceptance preserved)."),
("Test projection determinism: identical inputs produce a byte-identical projection across two runs", "QUEUED", "Acceptance: projection hashes equal across runs (Amendment A2.3)."),
("Test the Hot/Warm/Cold relevancy-closure bands as caller-supplied knobs", "QUEUED", "Acceptance: default band edges at 2/4 hops; a caller-supplied band changes the closure and nothing else."),
("Enforce scoped-write grants on the MCP file_fact path (Amendment A4)", "QUEUED", "Acceptance: a write outside the grant's scope set or above its max_state is refused with a receipt over stdio."),
("Test cross-scope promotion grants (Amendment A4): promotion without a target-owner grant is refused", "QUEUED", "Acceptance: the refusal is receipted in both scopes' chains."),
("Add a store backup command producing an archive plus a per-segment sha256 manifest", "QUEUED", "Acceptance: restore-then-verify yields an identical chain head hash (brainstorm wave, crate corrected to mneme-spine)."),
("Run a 100k-assertion backup/restore drill into a fresh directory", "QUEUED", "Acceptance: restored assertion count == 100,000 exactly and chain verification passes."),
("Add a disk-full drill for mneme-spine appends on a quota-limited volume", "QUEUED", "Acceptance: append returns a typed NoSpace error, the chain stays valid, and appends recover when space frees."),
("Fuzz the receipt-chain parser for 60 seconds with cargo-fuzz", "QUEUED", "Acceptance: 0 panics; every accepted input re-serializes to identical bytes."),
("Add a schema downgrade guard test for the spine store", "QUEUED", "Acceptance: opening a newer-format store with older code returns SchemaTooNew and mutates 0 files."),
("Add paired bootstrap significance testing to mneme-bench for MNEME-vs-Mem0 comparisons", "QUEUED", "Acceptance: the report emits a p-value and 95% CI per metric (brainstorm wave, adapted to the bench harness)."),
("Build the benchmark leakage auditor over the spine store", "QUEUED", "Acceptance: 0 frozen v1/v2 benchmark queries found verbatim in the store; the query-corpus sha256 is logged."),
("Create the Blind-Estate-Adversarial v1 set (200 paraphrased/negated/entity-swapped questions)", "QUEUED", "Acceptance: 200 items, label balance within ±5%, set sha256 pinned before first use."),
("Add the contradiction-injection degradation curve to mneme-bench", "QUEUED", "Acceptance: R@10 emitted at N in {1,5,20} injected conflicts and monotone non-increasing."),
("Build the portable mneme-export-v1 format (archive + manifest) with an import --verify command", "QUEUED", "Acceptance: round-trip manifest sha256 matches and 100% of receipt hashes verify post-import."),
("Write reproduce.sh pinning toolchain, seeds, and dataset hashes for the full benchmark", "QUEUED", "Acceptance: two runs produce byte-identical results.json (sha256 equal)."),
("Add stratified metric reporting by question type to mneme-bench", "QUEUED", "Acceptance: temporal, multi-hop, negation, and entity-dense strata each reported with n and a CI."),
("Add the negative-control random-retrieval baseline to every bench report", "QUEUED", "Acceptance: random baseline R@10 <= 0.05 on v1 and printed beside the hybrid numbers."),
("Build the dataset provenance ledger for every benchmark artifact", "QUEUED", "Acceptance: every loaded dataset has a sha256 + freeze-date entry; loading refuses on hash mismatch."),
("Verify a memory-system receipt inside the Exchange verifier (cross-system lucidota-receipt/1 interop)", "QUEUED", "Acceptance: one spine receipt verifies under the Exchange-side verifier and one Exchange receipt under the spine verifier; both directions recorded."),
("Re-run the WO-A02 queen pass-through after the M04B and M09B changes", "QUEUED", "Acceptance: all 192 per-question records still identical to the unprojected run."),
("Re-run the full memory workspace test suite and record the new baseline count", "QUEUED", "Acceptance: count recorded against the 256-test WO-FIX-5 baseline; every failure named."),
("Pin the memory workspace Rust toolchain in rust-toolchain.toml", "QUEUED", "Acceptance: a clean checkout builds with the pinned toolchain; the version is recorded in the file."),
("Measure full-workspace test wall time and set the regression budget", "QUEUED", "Acceptance: wall time recorded and the budget line added to the WO receipt."),
("Write the SPEC addendum re-anchoring the §5.4 'best' bar from 86.5 to the 80.1 anchor", "SPECIFIED", "Acceptance: addendum cites the Primnox audit's author-flag on 86.5; SPEC-2026-11-23.md itself unedited."),
("Build the Blind-Estate v2 FULL retrieval set over the 350 v2 statements", "QUEUED", "Acceptance: question count and freeze hash recorded (only the v2 change split exists today)."),
("Score the hybrid on the v2 full set and write the v1-to-v2 drift report", "QUEUED", "Acceptance: top-1/top-3/R@10/stale-first compared line by line with the v1 numbers."),
("Obtain longmemeval_oracle.json from the LongMemEval release and verify its sha256", "QUEUED", "Acceptance: file present with the release hash recorded, unblocking the full-LME extraction run (the WO-M06B named missing input)."),
("Recalibrate the NIM encoder decider on a dev split (WO-M04C follow-up)", "QUEUED", "Acceptance: decider thresholds recorded with the dev numbers; the frozen v1 numbers are untouched."),
("Add a stale-first regression alarm to mneme-bench", "QUEUED", "Acceptance: the harness fails any run whose v1 stale-first exceeds 6.0%."),
("Prepare the M75q migration checklist for the memory stack", "SPECIFIED", "Acceptance: checklist names the Reticulum Rust<->Python interop run and every UDP-dependent test waiting on the host."),
]

VERBS = set("""build refuse retrieve seed resolve drive attempt verify assert restart prove trace merge draw write author publish freeze run identify add promote produce construct score export train classify prototype widen measure set select implement annotate open require re-run document review enforce test create obtain recalibrate prepare fuzz race drill cross-check disposition boot request pre-register define make backfill-verify audit fix register benchmark pin""".split())

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

def main():
    existing = []
    for f in ("rows_abf.jsonl", "rows_cdeg.jsonl"):
        for line in open(f"/home/hatch/workspace/notion-board/extract/{f}"):
            r = json.loads(line)
            if r.get("Project") == "Memory System":
                existing.append(r)
    assert len(existing) == 48, f"existing MS rows = {len(existing)}"
    ex_titles = {norm(r["Title"]) for r in existing}
    ex_ids = {r["ID"] for r in existing}
    assert len(ITEMS) == 152, f"items = {len(ITEMS)}"
    seen = set()
    rows, fails = [], []
    for i, (title, status, ev) in enumerate(ITEMS, 1):
        rid = f"MSX-{i:03d}"
        problems = []
        if rid in ex_ids: problems.append("id collides with existing")
        if norm(title) in ex_titles: problems.append("title dup vs existing 48")
        if norm(title) in seen: problems.append("title dup within new set")
        seen.add(norm(title))
        first = re.split(r"[\s/]", title)[0].lower().strip("§")
        if first not in VERBS: problems.append(f"first word not a known verb: {first}")
        if status not in ("SPECIFIED", "QUEUED"): problems.append(f"bad status {status}")
        if "Acceptance:" not in ev or len(ev) < 40: problems.append("acceptance missing/thin")
        if problems:
            fails.append((rid, title, problems))
        rows.append({"ID": rid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": OWNER, "Evidence": ev, "Source": SRC})
    if fails:
        for f in fails: print("GATE FAIL:", f)
        print(f"{len(fails)} items failed the gate"); sys.exit(1)
    with open("/home/hatch/workspace/notion-board/extract/rows_msx.jsonl", "w") as fh:
        for r in rows: fh.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"GATE PASS: 152 rows written; statuses: " +
          str({s: sum(1 for r in rows if r['Status'] == s) for s in ('SPECIFIED','QUEUED')}))

if __name__ == "__main__":
    main()
