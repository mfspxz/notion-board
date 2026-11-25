#!/usr/bin/env python3
"""Author + gate the 95 Spec Reconciliation expansion rows (SRX-001..095).
Gate: unique IDs; no title dup vs existing 105 or within set (normalized);
verb-first title naming a concrete artifact; Evidence carries a checkable
acceptance; Status in {SPECIFIED, QUEUED}. Emits rows_srx.jsonl."""
import json, re

OWNER = "spec-reconciliation programme"
SRC = "Expansion Wave 4"
PROJ = "Spec Reconciliation"
ZACK = "Zack (decision) / spec-reconciliation programme"

# (title, status, evidence) — owner defaults to OWNER unless a 4th element overrides
ITEMS = [
# ---- A: M1-M10 receipt adapters — implementation + operational closure (10) ----
("Wrap factory done-receipts in R1 envelopes with the canonical receipt_hash (REQ-M1 closure)", "QUEUED", "Acceptance: one production factory wave's new done-receipts verify 100% under sha256-over-canonical-payload recompute; 0 raw-byte-hash receipts in the run; counts recorded against REQ-M1."),
("Add the receipts table DDL to Exchange migrate() and store verified envelopes on D1 rows (REQ-M2)", "QUEUED", "Acceptance: live D1 schema probe shows the receipts table; >=1 production row carries an envelope whose hash recomputes; REQ-M2 implementation status moves off NOT_IMPLEMENTED on that evidence."),
("Add envelope columns and the fb-durable cross-link to the drive-archive receipts table (REQ-M3)", "QUEUED", "Acceptance: schema probe shows the envelope columns; a sample of >=5 archived receipts cross-resolves to fb-durable records by hash with 0 unresolved."),
("R1-wrap all new full-send done receipts and hold the 136 bare historical files at integrity-only (REQ-M4)", "QUEUED", "Acceptance: the next full-send wave's receipts are 100% R1-wrapped; the 136-file historical set's sha256 manifest is byte-unchanged."),
("Export receipts in in-toto format with LCJ-1 canonicalization and blake2b-256 as the secondary digest (REQ-M5)", "QUEUED", "Acceptance: the exported bundle verifies with the in-toto verifier; both digests recompute on a sample of >=10 receipts with 0 mismatches."),
("Inventory local-ai receipt consumers and wrap or deprecate each consumer (REQ-M6)", "QUEUED", "Acceptance: the inventory lists every reader found by estate grep with a wrap/deprecate verdict per consumer; 0 unexamined consumers remain."),
("Converge organelle-contracts V2 into V1 and remove the 5 duplicate copies (REQ-M7)", "QUEUED", "Acceptance: exactly 1 canonical contracts source remains by tree count; the sha256 empty-fallback path greps to 0; dependent suites pass (U-C02 closed on this evidence)."),
("Converge canonicalization to LCJ-1 at the C2/C3/C4 call sites with recompute verification (REQ-M8)", "QUEUED", "Acceptance: all 3 call sites emit LCJ-1-canonical bytes; a cross-site recompute probe over >=20 payloads shows identical hashes, 0 divergences."),
("Fix the wsign manifest writer to emit exactly one newline per record (REQ-M10)", "QUEUED", "Acceptance: after a live signing run the manifest parses as strict JSONL with line count == record count; the glued-line repair count is 0 on the new tail."),
("Identify the second wsign key id 8f269d3a71c551de in the signature manifest (REQ-M10)", "QUEUED", "Acceptance: the key id is attributed to a named key + owner in the manifest audit note, or recorded as unattributable with the searched scopes listed."),
# ---- B: REQ-BC-SCH-01..16 contract assessment (8) ----
("Assess the execution-run and task-manifest contracts (REQ-BC-SCH-01/02) against compute/pipeline code", "QUEUED", "Acceptance: per-contract verdict (implemented/partial/absent) with file+line citations for both contracts; matrix NOT_ASSESSED count drops by exactly 2."),
("Assess the task-dependency and model-provider-profile contracts (REQ-BC-SCH-03/04) against compute/pipeline code", "QUEUED", "Acceptance: per-contract verdict with file+line citations for both; the provider-profile verdict separates measured vs declared provenance per SPEC 03 S4."),
("Assess the quota-pool and worker-request-envelope contracts (REQ-BC-SCH-05/06) against compute/pipeline code", "QUEUED", "Acceptance: per-contract verdict with file+line citations for both; matrix NOT_ASSESSED count drops by exactly 2."),
("Assess the worker-response-envelope and artifact-manifest contracts (REQ-BC-SCH-07/08) against compute/pipeline code", "QUEUED", "Acceptance: the response-envelope verdict includes a forbidden-field rejection probe result; the artifact-manifest verdict checks the 4-way binding by citation."),
("Assess the validation-result and retry/dead-letter contracts (REQ-BC-SCH-09/10) against compute/pipeline code", "QUEUED", "Acceptance: per-contract verdict with file+line citations for both; matrix NOT_ASSESSED count drops by exactly 2."),
("Assess the integration-result and patch-merge-request contracts (REQ-BC-SCH-11/12) against compute/pipeline code", "QUEUED", "Acceptance: the patch-merge verdict includes a destructive-git rejection probe (reset/force shapes refused) with the refusal recorded."),
("Assess the acceptance-decision and final-run-summary contracts (REQ-BC-SCH-13/14) against compute/pipeline code", "QUEUED", "Acceptance: the acceptance-decision verdict proves validator-only production (no worker-minted decision found); the summary verdict checks reconciled counts on one real run."),
("Assess the prompt-record and partitioner-rules contracts (REQ-BC-SCH-15/16) against compute/pipeline code", "QUEUED", "Acceptance: per-contract verdict with file+line citations for both; after this pass the BC-SCH family NOT_ASSESSED count is 0."),
# ---- C: BATCHCOMPILE-SCHED verification, observability, partials (7) ----
("Execute the hostile verification battery for BATCHCOMPILE-SCHED (REQ-BC-VERIFY-SUITE)", "QUEUED", "Acceptance: all 9 named suites (WO/PT/AL/WK/LG/RT/LD/TR/WM) run with artifacts; pass/fail per suite recorded; REQ-BC-VERIFY-SUITE moves off NOT_ASSESSED."),
("Wire the bc.* observability metrics and 17 alert rules from SPEC 09 (REQ-BC-OBS)", "QUEUED", "Acceptance: a live pipeline run emits >=1 reading per named metric family (probe count); 17/17 alert rules present in config with event-driven triggers only, 0 timer polls."),
("Complete the per-component rollback procedures for the pipeline migration flags (REQ-BC-MIG-ROLLBACK)", "QUEUED", "Acceptance: a rollback drill per component (flag-flip + archive, no deletion) executes with receipts; the row moves PARTIALLY_IMPLEMENTED -> IMPLEMENTED on drill evidence."),
("Close the R-WK-05 task queueing lifecycle verification in compute/pipeline", "QUEUED", "Acceptance: the lifecycle run claim -> execute -> receipt -> verify -> expire completes green; the verdict is recorded against R-WK-05 and cross-cited to UF-016."),
("Close the R-WK-06 negative-authority verification (no worker self-acceptance, budget raise, tool authorize, or policy change)", "QUEUED", "Acceptance: 4/4 negative properties probed, each refused with a receipt; any acceptance found is recorded as a defect with the probe transcript."),
("Close the R-WK-07 Tier-1 coherence ownership verification", "QUEUED", "Acceptance: one T1 integration run's coherence verdict artifact exists and its counts match the final-run-summary exactly (0 unreconciled)."),
("Close the R-LD-03 record-op coverage gap (every scheduler action emits a sealed receipt)", "QUEUED", "Acceptance: action-vs-receipt reconciliation over one full run shows 0 unreceipted actions; the reconciliation counts are recorded."),
# ---- D: implemented-family operational evidence bands (6) ----
("Gather production run evidence for the prompt registry family (REQ-R-PRM-01/02, REQ-R-WO-10)", "QUEUED", "Acceptance: a real dispatched run's prompt records resolve to registry versions by hash on a sample of >=5; 0 scheduler-authored prompts found in the sample."),
("Prove partition/group determinism on a live work order (REQ-R-PT-01..04)", "QUEUED", "Acceptance: partition_hash is identical across 2 runs of the same work order; both hashes recorded against REQ-R-PT-04."),
("Gather allocation and governor evidence from a live burn (REQ-R-AL-01..06)", "QUEUED", "Acceptance: reservation + TTL + reconcile + expiry artifacts exist from one real run; quota-math inputs are the measured ceilings (NVIDIA 39 / Gemini 10 RPM), with the UF-009 values caveat cited."),
("Gather worker-envelope containment evidence across all three tiers (REQ-R-WK-01..04)", "QUEUED", "Acceptance: one run per tier with >=1 allowlist-refusal probe per tier, each refusal receipted; 3/3 tiers evidenced."),
("Gather retry and terminal-state evidence from a forced-failure task (REQ-R-RT-01..04)", "QUEUED", "Acceptance: the forced-failure task exhausts at MAX_ATTEMPTS=5 and lands terminal with receipts; 0 tasks in the run fold are left non-terminal."),
("Gather check-op and ledger evidence from a live run (REQ-R-CK-01..08, REQ-R-LD-01/02/04)", "QUEUED", "Acceptance: tier-gate checks emit verdicts on the run; 100% of a sampled record set verifies as lucidota-receipt/1 with no second envelope shape found."),
# ---- E: the 8 programme rows decomposed (16) ----
("Commission the B-1 overlay-quota remediation specification from the OPERATIONAL-GAPS diagnosis (M-2)", "SPECIFIED", "Acceptance: a signed remediation spec exists mapping every diagnosed cause in OPERATIONAL-GAPS.md to a remediation step; the spec is flagged as Zack-authorized specification work per WO-R5's terms, not drafted under reconciliation authority."),
("Execute the B-1 overlay-quota remediation and prove write headroom on this VM", "QUEUED", "Acceptance: post-remediation probes pass both Nov 20-21 failure modes (new-file write + large append on /home) with df headroom recorded; 3 consecutive content-verified probes green."),
("Attribute the B-12 unknown database writer from connection and process evidence", "QUEUED", "Acceptance: every writer observed in a 24h window is named in DATABASE-RECOVERY-STATUS.md or flagged UNATTRIBUTED with a count; 0 writers left unexamined."),
("Run the B-12 database restore drill from backup into a scratch target", "QUEUED", "Acceptance: the restore completes; restored row counts and sha256 match the backup manifest on 100% of tables; the drill log names any mismatch by table."),
("Run the estate-wide VanCan security spec search (WO-R4: full-depth, name-field + content, transposition-tolerant)", "QUEUED", "Acceptance: the search closes or confirms M-1 with coverage numbers stated (trees searched / hits / reservoirs checked); absence claims carry the coverage, per the standing search protocol."),
("Write the VanCan security remediation contract (M-1)", "QUEUED", "Acceptance: the signed contract cites the located spec or the confirmed absence, and scopes the payout-path findings (69/21/10 lock, REAL_PAYOUTS=false) explicitly."),
("Extract the fragmentsOnly requirement and current enforcement behaviour from ai-router.js and test-router.mjs (WO-R8)", "SPECIFIED", "Acceptance: the requirement text is quoted with line citations; a behaviour table (keyed vs keyless lane outcomes) is derived from the test file; the gap row cites both."),
("Prove fragmentsOnly enforcement on the live ai-router (REQ-FRAG-1 closure)", "QUEUED", "Acceptance: a keyless-lane probe with sensitive-shaped input returns fragments-only or fails closed (probe receipt kept); a keyed-lane control succeeds; both outcomes recorded against REQ-FRAG-1."),
("Write the cutecity-worker admin-auth verification contract from SECURITY-BOUNDARIES.md", "QUEUED", "Acceptance: the contract names the trust boundary, the full admin surface list, and a pass/fail probe set with one probe per admin endpoint."),
("Run the admin-auth positive/negative probe set against cutecity-worker", "QUEUED", "Acceptance: 100% of the contract's probe set executed; valid-credential probes pass and invalid/absent-credential probes are refused, statuses recorded per endpoint."),
("Activate one Exchange reaction-loop cycle in production and capture its receipts (EXCHANGE-LOOP)", "QUEUED", "Acceptance: one full DISCOVER -> PROVE -> AUTHORIZE -> RESERVE -> EXECUTE -> VERIFY -> ACCOUNT -> LEARN -> REPLAN cycle's receipts exist in the live system for a real trigger; cycle count = 1 complete, 0 partial."),
("Probe the live Exchange ingest gate adversarially (UF-022 operational proof)", "QUEUED", "Acceptance: >=3 provenance-less or forged-provenance ingest attempts are refused with 503 receipts against the LIVE gate; 1 valid control is accepted; UF-022's operational gap closes on this evidence."),
("Write the Wreck verification + persistence execution spec for the durable-state gap (WRECK-VP)", "QUEUED", "Acceptance: the spec cites the wreck tree's architecture docs by path + sha256 and names the durable-state mechanism per component; no replacement system proposed (charter rule 3)."),
("Prove Wreck persistence across a worker restart", "QUEUED", "Acceptance: state written pre-restart reads back hash-identical post-restart for 100% of a >=20-record sample; mismatches, if any, are named by record id."),
("Produce the per-adapter implementation contracts for M1..M10 (charter deliverable 3)", "SPECIFIED", "Acceptance: 10 contract files exist, each citing RECEIPT-INTEROPERABILITY.md by section + lines or explicitly flagged MISSING-SPEC; count = 10/10."),
("Recompute the coverage matrix from row-level evidence and republish it", "QUEUED", "Acceptance: coverage-matrix.csv is regenerated with spec/impl/verified counts summing to 78 matrix rows + 8 programme rows; any estate-wide percentage is stated only where the denominator is measured."),
# ---- F: UF follow-through (18) ----
("Run the UF-003 cross-implementation verdict run (Python vs Rust canon::canonical vs JS) on the i64 boundary corpus", "QUEUED", "Acceptance: identical verdicts from all 3 implementations on 100% of the boundary corpus, or divergences listed by case id; UF-003's verification-level closure moves on the run's receipts."),
("Re-run the canon verifiers and date-stamp UF-018's last-run state", "QUEUED", "Acceptance: fresh verifier run artifacts exist dated today; UF-018's 'last known run 2026-10-08/09' is replaced by the new run's receipt ids."),
("Verify the pl_canon_verifier CANDIR constant still points at the canonical canon repo (UF-020 residual)", "QUEUED", "Acceptance: the CANDIR value is read from source and the target dir's identity is verified against a pinned file hash; verdict recorded either way."),
("Draft the court-to-envelope claim-mapping contract for UF-021", "QUEUED", "Acceptance: the mapping table covers every status string court.py emits (grep-complete count) with an envelope counterpart or an explicit no-counterpart flag per string."),
("Enumerate the 8 provenance-enforcement surfaces and prove the UF-005 rollout state per surface", "QUEUED", "Acceptance: 8/8 surfaces probed with enforced / not-enforced verdicts and evidence each; the 1/8 figure is confirmed or corrected with the per-surface table."),
("Execute the UF-007 TPM/concurrency measurement run across all providers", "QUEUED", "Acceptance: measured TPM + concurrency numbers recorded per provider with probe method; 0 providers left UNMEASURED in the provider matrix."),
("Execute the UF-010 NVIDIA provider limit measurement run", "QUEUED", "Acceptance: NVIDIA's effective limits (RPM/TPM/concurrency) measured with >=3 confirming probes; the measured values replace UNMEASURED against UF-010's board row."),
("Complete the UF-015 Gemini envelope measurement beyond the Oct 8 probe floor", "QUEUED", "Acceptance: the ceiling is probed to a number or a stated probe ceiling; the 10 RPM / 20-per-day floor is confirmed or superseded with method recorded."),
("Close UF-008's quota half with a measured-or-declared router quota statement per lane", "QUEUED", "Acceptance: every router lane carries a quota value that is either measured (probe cited) or declared-with-source (line cited); lane count reconciles with the router source."),
("Verify the UF-026 dispatches.jsonl file separation (burn fold vs supervision event log)", "QUEUED", "Acceptance: separate files exist; _fold_state() reads only the supervision log; the 2,599 synthetic records are dispositioned in place (append-only, 0 deleted) with the collision count recorded."),
("Dedupe the compute queue's duplicate task_ids and bound queue growth (UF-027)", "QUEUED", "Acceptance: duplicate task_id count = 0 in the live queue snapshot (task-99721824 x11 resolved); a growth bound is demonstrated over one trial window with start/end counts."),
("Exercise ledger rotation on a synthetic >=10 GB copy at the UF-023 trigger", "QUEUED", "Acceptance: rotation runs end-to-end on the copy; the rotated archive verifies with entry count and hash chain intact, 0 entries lost; the real ledger (24 MB, 0.24% of trigger) is untouched."),
("Rebuild the 5 LiteBox hostile-test fixtures from source and match UF-014's receipt sha256s", "QUEUED", "Acceptance: fixtures build from the Cargo project; 5/5 fixture hashes compared against the receipts with matches/mismatches listed by fixture name."),
("Verify the LiteBox hostile-tests git-trackedness and pin the repo root (UF-014 residual)", "QUEUED", "Acceptance: repo root path + tracked-file count for the hostile-tests tree recorded; the pass-4 'git errored at top level' gap closes."),
("Locate the PROVENANCE-ENFORCEMENT.md mandate document estate-wide (UF-024 adjacent gap)", "QUEUED", "Acceptance: the document is found and sha256-pinned, or absence is stated with searched scopes + counts per the exhaustion rule."),
("Probe whether any production lane executes through liteboxd (UF-024 operative claim)", "QUEUED", "Acceptance: production dispatch records searched with the scope named; execution count reported (0 = UF-024 stands confirmed, >0 = UF moves with the receipts cited)."),
("Cite the 9-stage lifecycle to BUILD-RECORD.md and WORKER-PROTOCOL-v1.md sections (UF-019 source pin)", "QUEUED", "Acceptance: all 9 stages (DISCOVER -> REPLAN) map to source sections by line; the mapping is recorded against UF-019, replacing its 'no source' framing."),
("Hash-pin all 27 UF disposition artifacts into a UF evidence index", "SPECIFIED", "Acceptance: the index lists 27/27 UFs with artifact path + sha256 + disposition; its STAND count (10) equals the WO-UF-EVIDENCE-4 register count."),
# ---- G: Zack-decision GATED items (4) — boarded, never executed ----
("Decide the key-custody model for record-level sealing (UF-004 / UF-025 FABRICATE-1)", "QUEUED", "Acceptance: a signed decision record names the custody holder + sealing key form. GATE: Zack's decision — boarded only, never executed by this programme; until it lands the PL adversarial gate stays FAIL by design (G-R9c-4).", ZACK),
("Decide the authorized-promotion producer (UF-006)", "QUEUED", "Acceptance: a signed decision record names who/what may produce promotions. GATE: Zack's decision — boarded only; acceptance-above-established stays blocked until it lands.", ZACK),
("Decide the M9 main-ledger chain model: hash-chain forward-only vs content-IDs-only (REQ-M9)", "QUEUED", "Acceptance: the decision is recorded in REQ-M9's matrix row with the chosen model + migration consequence. GATE: Zack's decision — boarded only; REQ-M9 stays NOT_ASSESSED until it lands.", ZACK),
("Decide the B-13/D-13 Drive OAuth authorization path for Drive-scope spec sources", "QUEUED", "Acceptance: a decision record names the OAuth route (existing connector grant vs new consent flow). GATE: Zack's decision — boarded only; the M-5 Drive scope remainder waits on it.", ZACK),
# ---- H: challenge-pass follow-ups (5) ----
("Run the evidence-level independent re-audit of the reconciliation package (WO-REVIEW-1 remainder)", "QUEUED", "Acceptance: the re-audit reads the underlying files for all 10 claims (not claims-only) and records a sustain/overturn verdict per claim; the claims-level DONE is not cited as evidence-level proof."),
("Independently re-run the source-reported test suites behind challenge claim 3", "QUEUED", "Acceptance: >=1 full independent rerun per upgraded implementation family with counts matching the source reports or deltas listed (answers WO-REVIEW-1 method-risk #1)."),
("Replace presence-based implementation proof with execution proof for the 9 snapshot-corrected BATCHCOMPILE rows", "QUEUED", "Acceptance: each of the 9 rows' modules is executed (import + dedicated test) with results recorded; presence-only citations are struck (answers method-risk #2)."),
("Probe deployed-Exchange behavioural parity beyond the version string (UF-011 residual)", "QUEUED", "Acceptance: a behaviour battery of >=20 endpoint probes matches local 0.7.3 or lists divergences by probe; the byte-parity limit is stated in the result (answers method-risk #3)."),
("Publish the one-page census arithmetic reconciliation (979 = 952 + 15 + 10 + 2)", "QUEUED", "Acceptance: one signed page states the breakdown + the exclusion basis (dispatched WO texts are not backlog); challenge claim 8's summary-compression gap closes."),
# ---- I: SPEC tree implementation mapping (6) ----
("Map batch-compile SPEC docs 01-05 to requirement-matrix rows at section level", "QUEUED", "Acceptance: every section of the 5 docs maps to a matrix row or a named gap; unmapped section count = 0 or each is listed as a gap with its doc + section."),
("Map batch-compile SPEC docs 06-10 to requirement-matrix rows at section level", "QUEUED", "Acceptance: every section of the 5 docs maps to a matrix row or a named gap; unmapped sections listed per doc."),
("Map batch-compile SPEC docs 11-15 to requirement-matrix rows, cross-linking SPEC 13's UFs", "QUEUED", "Acceptance: SPEC 13's 27 UFs each cross-link to their UF board rows (27/27); docs 11/12/14/15 sections mapped or gap-listed."),
("Map batch-compile SPEC docs 16-20 to requirement-matrix rows at section level", "QUEUED", "Acceptance: every section of the 5 docs maps to a matrix row or a named gap; the 20/20 doc coverage count is reached across the four mapping passes."),
("Rebuild SPEC/14-traceability from the four mapping passes", "QUEUED", "Acceptance: the rebuilt traceability covers 20/20 SPEC docs; every requirement traces spec -> matrix row -> implementation ref, or the break is listed as a named gap."),
("Adjudicate the SPEC snapshot-vs-live-tree drift register across all matrix absence claims", "QUEUED", "Acceptance: every absence claim in the matrix is re-checked against the live tree (the WO-UF-EVIDENCE-3 correction generalized); a drift list is published with a verdict per claim."),
# ---- J: backlog-census remainders (9) ----
("Reconcile the kanban 232-task Oct-11 snapshot against live state (WO-CENSUS remainder)", "QUEUED", "Acceptance: 232/232 snapshot tasks carry a live/stale/closed verdict with the snapshot's 39-day staleness stated; 0 tasks unexamined."),
("Resolve the lifecycle status of the 102 goal directories (WO-CENSUS remainder)", "QUEUED", "Acceptance: 102/102 dirs carry a lifecycle status from the goals DB, or an inaccessible-scope note per dir; the UNKNOWN count is replaced by the per-dir table."),
("Verify the idea register's 148-built claim against per-entry open_work (203 entries)", "QUEUED", "Acceptance: register.jsonl re-read at 203 lines; built/open counts recomputed and matched to the claim or deltas listed per entry class."),
("Disposition the hypertimeline audit's 39 gaps (3 critical / 12 high / 14 medium / 6 low / 4 info)", "QUEUED", "Acceptance: 39/39 gaps carry fill/closed/blocked dispositions; each of the 36 blocked names its blocker; 0 gaps left undispositioned."),
("Close GAP-033's dedupe question over 184,627 duplicate-content groups / 903,591 rows", "QUEUED", "Acceptance: a dedupe verdict per group class with hypertimeline counts recomputed; 0 rows deleted in the process (append-only rule holds)."),
("Populate or formally retire the empty semantic-debt claims-register template", "QUEUED", "Acceptance: the register holds >=1 real instance, or a signed retirement note ends the never-populated state; either outcome is recorded in the census file."),
("Extract content-level backlog from Drive-resident documents (census's uncovered scope)", "QUEUED", "Acceptance: Drive backlog docs content-read with counts (docs read / requirements found); new matrix rows proposed only for genuine gaps, each with its Drive source cited."),
("Inventory git-history-only backlogs in the top spec trees (WO-R2 remainder)", "QUEUED", "Acceptance: per-tree history inventory (branches/tags carrying spec docs) for the named top trees; the NOT_ASSESSED git-history scope closes or narrows with counts."),
("Cross-link the KNOWN-UNKNOWN register's U-01..U-24+ unknowns to matrix rows", "QUEUED", "Acceptance: every U-* item maps to a bottleneck row or carries an explicit no-home note; U-16 (ledger D1 mirror liveness) is verdicted by a live probe of the mirror + its cron state."),
# ---- K: M-3 / M-4 + missing-register searches (6) ----
("Search pre-Nov-20 chat exports and Google Takeout for the M-3 Oct 6 Exchange directive document", "QUEUED", "Acceptance: searched corpora listed with coverage dates; the document is found and sha256-pinned, or absence is stated per corpus (the search itself is the deliverable; M-3 stays UNPINNED-DOCUMENT until found)."),
("Diff the local vs zip-copy BUILD-RECORD.md and record the M-3 supersession datapoint", "QUEUED", "Acceptance: the diff is produced (local sha 19e49be9... vs zip sha 49f142cb...); every differing section is listed; the executed-directive reconstruction is updated accordingly."),
("Reconstruct the M-3 directive's executed content into a pinned citation pack", "SPECIFIED", "Acceptance: the pack cites all 4 executed directive threads to BUILD-RECORD.md lines; WORKER-PROTOCOL-v1.md's sha256 ea654196... verifies against the frozen 2026-10-06 copy."),
("Search all 5 Drive containers and the local corpus for the M-4 withdrawn reconstruction programme document", "QUEUED", "Acceptance: per-container coverage counts recorded; the document is found + pinned, or FORK-150-1 stands with the searched-scope record updated."),
("Close the M-5 unrecovered-scopes inventory (Drive / git-history / archive-contents / database spec sources)", "QUEUED", "Acceptance: each of the 4 scopes carries a recovery state + manifest-entry count; no scope remains unexamined."),
("Run the WO-R6 duplicate triage on the lucidota-ecosystem-map tree (sha + mtime supersession candidates)", "QUEUED", "Acceptance: the candidate list is published with fork flags; 0 silent choices — every candidate names its resolver (Zack or a recovered authoritative source)."),
]

VERBS = {"Wrap","Add","R1-wrap","Export","Inventory","Converge","Fix","Identify","Assess","Execute","Wire","Complete","Close","Gather","Prove","Commission","Attribute","Run","Write","Extract","Produce","Recompute","Re-run","Verify","Draft","Enumerate","Dedupe","Exercise","Rebuild","Locate","Cite","Hash-pin","Decide","Independently","Replace","Probe","Publish","Map","Reconcile","Resolve","Disposition","Populate","Cross-link","Search","Diff","Reconstruct","Activate","Adjudicate"}

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

existing = []
for fn in ("rows_abf.jsonl", "rows_cdeg.jsonl"):
    for line in open(f"/home/hatch/workspace/notion-board/extract/{fn}"):
        r = json.loads(line)
        if r.get("Project") == PROJ:
            existing.append(r)
assert len(existing) == 105, f"existing SR rows: {len(existing)}"
existing_titles = {norm(r["Title"]) for r in existing}
existing_ids = {r["ID"] for r in existing}

rows, seen = [], set()
for i, item in enumerate(ITEMS, 1):
    title, status, evidence = item[0], item[1], item[2]
    owner = item[3] if len(item) > 3 else OWNER
    rid = f"SRX-{i:03d}"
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
assert len(rows) == 95, f"authored {len(rows)} != 95"
with open("/home/hatch/workspace/notion-board/extract/rows_srx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print("GATE PASS:", len(rows), "items;", Counter(r["Status"] for r in rows))
