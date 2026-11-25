#!/usr/bin/env python3
"""Author KPX expansion rows (Krampus / CHIMNEY 1 -> 200). Wave 13.
Gate: unique IDs KPX-001..199, no normalized-title dup vs WO-20 or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only."""
import json, re, sys

PROJ = "Krampus / CHIMNEY"
SRC = "Expansion Wave 13"
OWN_R = "recovery chat a9484 / main chat"
OWN_M = "main chat"
OWN_E = "estate lanes (main chat)"

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: 50-Archives subtree ingest (26) ----
A = OWN_R
add("QUEUED", A, "Census the Drive 50-Archives subtree into a signed item manifest with per-item size and format class",
    "Master-inventory coverage map: 59,704 items / 201.4 GB, name-field only, NO ingest record, contents never unpacked. Acceptance: manifest row count equals the Drive inventory count for the subtree, byte sum reconciles to the inventory total, and the manifest .sig verifies with pl wsign.")
add("QUEUED", A, "Partition the 50-Archives manifest into ingest bands of at most 5,000 items with a persisted band manifest",
    "Adapted from a DeepSeek draft pass, recast onto the estate's manifest machinery (no new SQL tables). Acceptance: band item counts sum to the census total with 0 overlap (set-intersection probe over band item ids).")
add("QUEUED", A, "Ingest 50-Archives band 1 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Pipeline: walk -> normalize -> chunk -> embed -> graph -> validate -> load (ingest-etl-chimney10x). Acceptance: run manifest exists, validate-stage coverage proof passes, and loaded chunk count equals the manifest's chunk count.")
add("QUEUED", A, "Ingest 50-Archives band 2 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, validate-stage coverage proof passes, and the band's source ids are disjoint from band 1's (probe prints intersection = 0).")
add("QUEUED", A, "Ingest 50-Archives band 3 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-3 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 4 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-4 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 5 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-5 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 6 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-6 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 7 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-7 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 8 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-8 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 9 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-9 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 10 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-10 manifest sums.")
add("QUEUED", A, "Ingest 50-Archives band 11 through CHIMNEY and record the run manifest with chunk and entity counts",
    "Acceptance: run manifest exists, coverage proof passes, cumulative source count equals bands 1-11 manifest sums.")
add("QUEUED", A, "Ingest the final partial 50-Archives band and close the subtree ingest with a reconciliation report",
    "Acceptance: report shows ingested + quarantined + refused counts summing exactly to the census total (59,704 per the coverage map, or the census item's corrected count); unexplained remainder = 0.")
add("QUEUED", A, "Classify every archive exception in the subtree ingest into a typed reason code in an exception register",
    "Adapted from a DeepSeek draft pass. COVERAGE.md baseline: archives_with_exceptions = 28 on the earlier pass. Acceptance: every exception carries exactly one typed code (corrupt / encrypted / zero-byte / unsupported-format / truncated); count of code 'unknown' = 0.")
add("QUEUED", A, "Retry the 41 pending archives from the COVERAGE.md checkpoint and record a terminal state per archive",
    "COVERAGE.md: archives_pending = 41. Acceptance: each of the 41 shows a terminal state (ingested or quarantined with reason code); pending count after the pass = 0.")
add("QUEUED", A, "Record a blocked-listing entry for each of the 7 blocked folder listings with its error signature",
    "Adapted from a DeepSeek draft pass. COVERAGE.md: folder_listings_blocked = 7. Acceptance: register holds exactly 7 entries, each with a non-empty error signature and the listing path.")
add("QUEUED", A, "Reconcile discovered Drive markdown (6,756) against indexed markdown (6,754) and name the 2 missing items",
    "Adapted from a DeepSeek draft pass onto COVERAGE.md's own numbers. Acceptance: the 2 unindexed items are named by path with the reason each was skipped (size cap, non-UTF-8, or other recorded skip class).")
add("QUEUED", A, "Audit the walk stage's skip classes over the 50-Archives bands and publish per-class counts",
    "Walk contract (README): files > 2 MiB or non-UTF-8 are recorded as skipped, never silently dropped. Acceptance: skipped + ingested = walked per band; every skip carries its class; silent drops = 0.")
add("QUEUED", A, "Verify band ingest idempotency by re-running one completed band and asserting zero new chunk rows",
    "Acceptance: chunk_id set after the re-run equals the set before it (probe prints set difference = 0).")
add("QUEUED", A, "Measure per-band ingest throughput and record items/hour and bytes/hour in the band manifest",
    "Acceptance: every completed band carries both rates; the subtree ETA is recomputed from measured rates, not estimates.")
add("QUEUED", A, "Extract archive-member sources from the subtree's archives and reconcile against the 13,199-member baseline",
    "COVERAGE.md baseline: archive_members 13,199 / archive_member_sources 5,305 from the earlier pass. Acceptance: post-ingest member count and member-source count printed beside the baseline with the delta explained per band.")
add("QUEUED", A, "Probe 10 sampled subtree items end-to-end from Drive bytes to hypertimeline chunk and verify content hashes",
    "Acceptance: 10/10 sampled items resolve Drive file -> source -> chunk with content_id == SHA-256 of normalized text, or each failure is named with its stage.")
add("SPECIFIED", A, "Record the 50-Archives ingest decision: full ingest, sampled ingest, or manifest-only, with the coverage arithmetic",
    "Decision record consuming Theme A census outputs. Acceptance: the record states one verdict, the item/byte totals behind it, and the residual unknown count; no band ingest starts before this record exists.")
add("QUEUED", A, "Write the signed 50-Archives ingest close-out report with band-by-band counts and the exception register hash",
    "Acceptance: report sums reconcile to the census manifest, the exception register's sha256 is cited, and the report .sig verifies with pl wsign.")

# ---- Theme B: Per-source-class ingest completion (22) ----
B = OWN_R
add("QUEUED", B, "Re-verify the Gmail ingest completeness claim (10,670 / 10,670) against the hypertimeline sources table",
    "Gmail is the only provably 100%-read source (master-inventory coverage map). Acceptance: probe prints Gmail-class source count in the DB and the denominator's source; the two numbers match or the gap is named.")
add("QUEUED", B, "Reconcile original Drive files (54,553) against hypertimeline sources and publish the per-class gap table",
    "COVERAGE.md: original_drive_files 54,553, original_drive_folders 6,536. Acceptance: table shows per-class discovered / ingested / skipped / missing counts summing to 54,553 with 0 unaccounted.")
add("QUEUED", B, "Ingest the remaining Drive markdown backlog beyond the 6,754 indexed and close the discovered/indexed delta",
    "Acceptance: indexed count after the pass equals discovered count, or each residual item is named with its skip class.")
add("QUEUED", B, "Ingest the conversation remainder: reconcile 558 conversations and 16,631 messages against their export sources",
    "COVERAGE.md checkpoint counts. Acceptance: per-export reconciliation shows conversation and message counts matching the DB, or deltas named per export.")
add("QUEUED", B, "Graph the remaining code files beyond the 4,399 already graphed and reconcile the symbol count",
    "COVERAGE.md: code_files_graphed 4,399, code_symbols 68,503. Acceptance: post-pass graphed-file count and symbol count printed; the file denominator comes from the estate census, not an estimate.")
add("QUEUED", B, "Ingest the Proton Drive exports into the hypertimeline as a named source class with its own coverage line",
    "Ouroboros source list includes Proton Drives. Acceptance: class denominator established from the export inventory; ingested / total printed; absence of an export is recorded with the search coverage, not assumed.")
add("QUEUED", B, "Ingest the Google Takeout March 2026 archive as a named source class with member-level reconciliation",
    "Cross-ref INX items (Takeout ingest boarded under Estate Infrastructure): this is the CHIMNEY-side load. Acceptance: archive member count == loaded source count for the class, or exceptions carry typed codes.")
add("QUEUED", B, "Ingest the ChatGPT and Claude archive remainders through CHIMNEY once the Cross-AI extraction lands them",
    "Cross-ref CAX items (extraction is the browser lane's); the coverage map flags both archives as not fully read. Acceptance: per-archive file count from the extraction manifest equals CHIMNEY loaded source count for the class.")
add("QUEUED", B, "Reconcile the 2 known GitLab mirror repos against their GitHub counterparts in the source census",
    "Coverage map: GitLab mirrors (2 repos known) are a NOT-covered surface. Acceptance: both mirrors are named, their HEADs compared to the GitHub counterparts, and any content delta is listed by path.")
add("QUEUED", B, "Ingest the Mem0 cloud store export as a named source class once an export exists, or record its absence with coverage",
    "Coverage map lists the Mem0 cloud store as NOT covered. Acceptance: export file count == loaded count, or the absence record cites the surfaces searched (account export path, Drive, workspace) with counts.")
add("QUEUED", B, "Close the 7 conversation-occurrences anomaly: reconcile conversation_occurrences (7) against archive_occurrences (13,746)",
    "COVERAGE.md prints both counters; the 7 is unexplained against 558 conversations. Acceptance: a written verdict states what the counter measures, with a probe query whose output matches the verdict.")
add("QUEUED", B, "Reconcile timestamps coverage: 164,697 timestamp rows against 66,395 sources and name the sources without temporal placement",
    "COVERAGE.md: timestamps 164,697. Acceptance: probe prints sources with zero timestamp rows by class; count stated, never estimated.")
add("QUEUED", B, "Ingest the side-chat export corpus (daily verbatim exports) as a named source class",
    "Standing order Nov 20: every open side chat exported verbatim daily to ~/workspace/chat-exports/. Acceptance: export file count == loaded source count for the class; per-chat counts printed.")
add("QUEUED", B, "Ingest the ledger itself (ledger-0001.jsonl) as a hypertimeline source class with entry-level provenance",
    "The ledger is the estate's shared brain (17,800+ entries). Acceptance: loaded source count and entry count printed; a 10-entry sample resolves entry -> chunk with matching hashes.")
add("QUEUED", B, "Verify the moves counter: audit that 0 source moves (COVERAGE.md moves = 0) is true, not unmeasured",
    "Acceptance: the audit states how moves are detected, runs the detection over the DB, and prints the count with the method; a counter that cannot be measured is recorded as UNKNOWN, not 0.")
add("QUEUED", B, "Publish the per-class coverage statement for every hypertimeline source class in one signed table",
    "Acceptance: every class carries discovered / ingested / skipped / unknown counts; class sums equal the sources total; the table .sig verifies.")
add("QUEUED", B, "Ingest the Drive folder-listing corpus (4,279 listings) as structural sources for the temporal map",
    "COVERAGE.md: folder_listings 4,279. Acceptance: listing count in DB == 4,279 or the delta is reconciled per folder.")
add("QUEUED", B, "Re-run the archive-candidate detection over the full Drive inventory and reconcile against the 233-candidate baseline",
    "COVERAGE.md: archive_candidates 233, archives_processed 164. Acceptance: candidate count printed beside 233 with every delta explained (new archive, reclass, or duplicate).")
add("QUEUED", B, "Process the residual archive candidates (233 - 164) to terminal states and update the coverage checkpoint",
    "Acceptance: processed + quarantined = 233; the updated COVERAGE checkpoint is written with the new counts and signed.")
add("SPECIFIED", B, "Define the source-class registry: every class CHIMNEY accepts, its denominator source, and its coverage owner",
    "Acceptance: registry artifact lists each class with where its denominator comes from (inventory, export manifest, DB probe); classes without a denominator source are marked UNKNOWN-denominator, never given an invented total.")
add("QUEUED", B, "Write the signed per-class ingest completion report feeding the restoration goal's coverage arithmetic",
    "Acceptance: report cites the Theme B coverage table hash and states the estate-wide read fraction as a computed number with its denominator named.")

# ---- Theme C: CHIMNEY pipeline hardening (30) ----
C = OWN_E
add("QUEUED", C, "Re-run the CHIMNEY determinism verification on the main tree and extend the 2026-11-19 log with a fresh byte-identity proof",
    "Baseline: docs/determinism-verification-2026-11-19.log (two --no-embed runs, byte-identical data files). Acceptance: two fresh runs over the standard fixture produce identical files.jsonl/chunks.jsonl/entities.jsonl/edges.jsonl sha256 values, recorded in a new signed log.")
add("QUEUED", C, "Reconcile the five CHIMNEY variant trees (-e3, -e4, -e8, -e10, -ebclose) against the main tree and record a disposition per tree",
    "DATA-MAP lists all five as ONLY-HERE trees. Acceptance: per-tree verdict (canonical / superseded-by-main / unique-content) with a diff summary; unique content is named by path, never silently dropped.")
add("QUEUED", C, "Reconcile the assemblies wire phases (etl-wire-phase-1..15, phase-2 absent) and record why phase 2 has no directory",
    "assemblies/ holds phases 1, 3-15. Acceptance: a phase map states each phase's content and the phase-2 gap is explained from the build record or recorded as UNKNOWN with the surfaces searched.")
add("QUEUED", C, "Verify the load stage's hash chain over a full CHIMNEY output set: every line's prev_hash matches the prior line_hash",
    "Load contract: hash-chained JSONL (SHA-256). Acceptance: verifier walks files/chunks/entities/edges JSONL of one complete run; broken links = 0, or each break is located by file + line.")
add("QUEUED", C, "Test the validate stage's coverage proof adversarially: delete one chunk body and assert the run aborts",
    "Validate contract: concatenation of chunk bodies must equal the normalized text exactly. Acceptance: the tampered fixture aborts at validate with the coverage error named; the untampered fixture passes.")
add("QUEUED", C, "Audit the normalize stage for idempotency: re-normalizing normalized output changes zero content_ids",
    "Adapted from a DeepSeek draft pass. Acceptance: probe over a >=100-file corpus sample prints 0 content_id changes (content_id = SHA-256 of normalized text).")
add("QUEUED", C, "Verify chunk_id derivation (SHA-256 of chunk + content_id + idx) by independent recomputation over one run",
    "Acceptance: recomputed ids match stored ids for 100% of chunks in the sampled run; mismatch count = 0 or each mismatch is printed with its chunk index.")
add("QUEUED", C, "Harden etl-scrub: run the secret-scrub gate over the CHIMNEY trees and record every hit's disposition",
    "Secret freeze holds; scrub-gate is the estate pattern. Acceptance: scan covers all six CHIMNEY trees (target/ excluded); each hit is listed with its disposition (false-positive class or quarantined path); no value is printed.")
add("QUEUED", C, "Exercise etl-guard's fail-closed paths: missing embedding, ragged dims, and empty chunk each abort with a typed error",
    "Embed contract is fail-closed (README). Acceptance: 3 fault fixtures each abort with distinct typed errors; 0 partial loads written.")
add("QUEUED", C, "Characterize etl-bounded-io under a >2 MiB file and a non-UTF-8 file and record the skip behaviour per contract",
    "Acceptance: both fixtures are recorded as skipped with their class in the run outputs; neither aborts the run; counts reconcile (walked = loaded + skipped).")
add("QUEUED", C, "Verify etl-lineage records stage-to-stage receipt hashes that recompute, never trust, per the sealed scaffold machinery",
    "Acceptance: lineage probe recomputes input/output hashes for every stage of one run; all match the manifest's sealed receipts, or mismatches are listed by stage.")
add("QUEUED", C, "Run etl-lint over the CHIMNEY workspace and disposition every finding as fixed or accepted-with-reason",
    "Acceptance: lint output count printed; every finding carries a disposition line; undispositioned findings = 0.")
add("QUEUED", C, "Verify etl-custody's handling of the corpus DB path: the live hypertimeline DB is never opened writable by an ingest run",
    "The M16 import reads the DB read-only; the drain writes to it under its own lane. Acceptance: a probe run with the DB path shows the file's mtime and sha256 unchanged across a --no-embed ingest; the custody rule is stated in the item's output.")
add("QUEUED", C, "Reconcile etl-schema against the hypertimeline DB's actual tables and record every drift",
    "Acceptance: schema diff lists tables/columns as match / drift / absent; drift count stated; each drift gets a follow-up line or an accepted note.")
add("QUEUED", C, "Test etl-parse on the corpus-inputs hypertimeline-sample.jsonl fixture and record field-level verdicts",
    "Fixture: corpus-inputs/hypertimeline-sample.jsonl in the main tree. Acceptance: parse output field counts equal the fixture's field counts; any dropped field is named.")
add("QUEUED", C, "Verify etl-digest's content digests against SHA-256 recomputation over one assembly's outputs",
    "Acceptance: digest match rate printed; mismatches = 0 or listed by artifact path.")
add("QUEUED", C, "Exercise etl-monitor's run accounting: stage input/output counts in the manifest equal the JSONL line counts on disk",
    "Acceptance: for one full run, every stage count in manifest.json equals its file's line count; discrepancies = 0 or listed by stage.")
add("QUEUED", C, "Reconcile ingest-etl (the 806M predecessor tree) against ingest-etl-chimney10x and record the fork delta",
    "Both trees are ONLY-HERE per DATA-MAP. Acceptance: a delta report names what the fork changed (crates added/removed, pipeline diffs) with file counts per side.")
add("QUEUED", C, "Reconcile chimney-10x (programme tree) against ingest-etl-chimney10x: BENCHMARK and E-B-CLOSER claims vs the built tree",
    "chimney-10x holds PROGRAMME.md, BENCHMARK.md, E-B-CLOSER-PLAN.md. Acceptance: each quantitative claim in the three docs is marked verified / stale / unproven with its probe; no claim is repeated without its verdict.")
add("QUEUED", C, "Run the full CHIMNEY test suites across the 25 etl-* crates and the chimney crate and record per-crate counts",
    "Acceptance: cargo test totals per crate printed with 0 failures, or failures named by crate + test; the run's total is stated beside the tree's own recorded baseline where one exists.")
add("QUEUED", C, "Add a regression fixture locking the standard 2-file determinism fixture's four output hashes",
    "Baseline hashes from the 2026-11-19 verification log. Acceptance: the fixture test fails when any of files/chunks/entities/edges sha256 changes without a fixture update.")
add("QUEUED", C, "Audit run-params.json completeness: every determinism parameter the README names is present in a real run's params file",
    "Parameters on record: chunk 2000/200, exclusions, model pin, seed, max-file-bytes. Acceptance: field-by-field checklist over one run's run-params.json; missing fields = 0 or named.")
add("QUEUED", C, "Verify the embed stage's model pin (nvidia/nemotron-3-embed-1b, 2048 dims) is what receipts record on a live run",
    "Cross-ref: the drain lane owns embedding throughput; this is the receipt-side pin check only. Acceptance: a sampled run receipt names the pinned model and dims; any other model string is a named finding.")
add("QUEUED", C, "Test the graph stage's 48-entity cap on a dense machine-output chunk and record the truncation behaviour",
    "Graph contract: max 48 entities/chunk bounds O(n^2) edges. Acceptance: fixture with >48 candidate entities yields exactly 48 recorded with the selection rule stated, or the deviation is documented with counts.")
add("QUEUED", C, "Verify etl-exchange's Exchange registration for the CHIMNEY pipeline matches the live Exchange resource record",
    "Cross-ref EXC items (Exchange owns its registry truth). Acceptance: resource id + capability list compared field-by-field; drift count stated.")
add("QUEUED", C, "Exercise etl-harness's end-to-end run over the sample fixture and file the transcript as a harness receipt",
    "Acceptance: harness transcript shows all 7 stages completing with receipt hashes; stage count = 7/7.")
add("QUEUED", C, "Audit etl-sources' source-spec registry against the corpora actually ingested and remove or justify stale specs",
    "Acceptance: spec count printed; each spec marked active / stale-with-reason; unjustified stale specs = 0.")
add("QUEUED", C, "Verify etl-stage's stage-boundary contracts: each stage's output schema is the next stage's input schema on one run",
    "Acceptance: schema comparison per boundary (6 boundaries) prints match/mismatch; mismatches named by boundary.")
add("SPECIFIED", C, "Define the CHIMNEY canonical-tree decision: which of the six trees is canonical and the archive path for the rest",
    "Archive-don't-delete governs the non-canonical trees. Acceptance: decision record names the canonical tree, cites the Theme C reconciliation outputs, and states the archive location per tree; no tree is deleted.")
add("QUEUED", C, "Write the signed CHIMNEY hardening close-out report with per-crate verdicts and the determinism proof hash",
    "Acceptance: report covers all 25 etl-* crates + chimney with a verdict each, cites the fresh determinism log's sha256, and its .sig verifies.")
add("QUEUED", C, "Reconcile rename-assemblies.sh against the assemblies directory: every rename the script records matches the current tree state",
    "The script and its .sig sit at the main tree root. Acceptance: script's rename pairs checked against the live directory names; mismatches = 0 or listed by pair; the script's .sig verifies.")

# ---- Theme D: Hypertimeline integrity (24) ----
D = OWN_M
add("QUEUED", D, "Run the observer's full integrity_check over the live hypertimeline DB and file the complete output",
    "The in-session integrity_check never completed (open item since Nov 23 morning). Acceptance: the check runs to completion; its output file's line count and verdict lines are recorded; any failure line is quoted, not summarized away.")
add("QUEUED", D, "Verify FTS5 index consistency: FTS row count equals chunks count (1,100,276) in the hypertimeline DB",
    "Acceptance: probe prints both counts; delta = 0 or each delinquent chunk id range is named.")
add("QUEUED", D, "Reconcile the four headline tables (sources 66,395 / chunks 1,100,276 / embeddings 474,338 / assertions 306) against the live DB",
    "Baseline: Nov 23 06:15 snapshot record (restored-DB sha256 9144cd45...). Acceptance: live counts printed beside the baseline with each delta attributed (M16 slices, drain progress, or unexplained — unexplained deltas are findings, not rounding).")
add("QUEUED", D, "Audit graph orphan nodes: count nodes in graph_nodes (152,519) with no edges and publish the orphan census",
    "Adapted from a DeepSeek draft pass onto COVERAGE.md counts. Acceptance: orphan count printed with a per-class breakdown; the audit query is saved with the report.")
add("QUEUED", D, "Audit dangling edges: verify both endpoints of all 210,137 graph_edges exist in graph_nodes",
    "Adapted from a DeepSeek draft pass. Acceptance: dangling count printed; each dangling edge's id is listed in the audit file; count = 0 is stated only if the probe proves it.")
add("QUEUED", D, "Verify provenance chains node -> chunk -> source for a 500-node sample and report broken hops by type",
    "Adapted from a DeepSeek draft pass. Acceptance: 500 sampled nodes walked; broken chains counted by missing hop (chunk / source / origin); the sample seed is recorded for reproducibility.")
add("QUEUED", D, "Verify temporal placement: every chunk's timestamps fall inside its source's [min, max] span",
    "Adapted from a DeepSeek draft pass. Acceptance: out-of-span chunk count printed (target 0) with offending chunk ids listed in the audit file.")
add("QUEUED", D, "Audit timestamp normalization: all stored timestamps parse as UTC with 0 out-of-range values",
    "Acceptance: scan over the timestamps table (164,697 rows at checkpoint) prints non-UTC / unparseable / out-of-range counts separately.")
add("QUEUED", D, "Reconcile the two state DBs (state.sqlite vs state-2026-11-18.sqlite) and record which is canonical",
    "drive-archive-embed/work holds both, plus a .pre-load-2026-11-19 snapshot. Acceptance: per-DB table counts printed; the canonical verdict cites which DB the M16 import and the drain actually use, proven by their configs, not by filename.")
add("QUEUED", D, "Verify the pre-load snapshot (state-2026-11-18.sqlite.pre-load-2026-11-19T0658Z) restores and matches its recorded counts",
    "Acceptance: restore into a scratch path, counts printed beside COVERAGE.md's checkpoint numbers; the scratch copy is removed after verification (the snapshot itself is never modified).")
add("QUEUED", D, "Refresh COVERAGE.md from the live DB and sign the new checkpoint",
    "Acceptance: every counter in the refreshed file comes from a probe run in the same session (query text saved); no counter is carried over unmeasured.")
add("QUEUED", D, "Audit assertions coverage: the 306 assertions against their source spans, with the >=200-assertion span audit executed on the DB side",
    "Cross-ref MSX items (the span audit is boarded under Memory System for the MNEME store): this is the corpus-DB side of the same audit. Acceptance: assertions with a verified source span counted; the unpromotable list (assertions whose spans cannot verify) is printed with reasons.")
add("QUEUED", D, "Run a hash spot-check: recompute content_id for 200 sampled sources from their stored text and compare",
    "Acceptance: 200/200 match, or each mismatch is printed with its source id and the recomputed hash.")
add("QUEUED", D, "Verify chunk coverage per source: concatenation of each sampled source's chunks equals its normalized text",
    "The validate stage's coverage proof, applied retroactively to the built DB. Acceptance: >=100 sampled sources checked; failures = 0 or named by source id.")
add("QUEUED", D, "Audit duplicate content: count distinct content_sha256 values shared by more than one source id",
    "Adapted from a DeepSeek draft pass. Acceptance: duplicate-group count and total duplicated sources printed; the top 10 groups are listed by hash with their source counts (dedup-by-design vs anomaly is adjudicated per group in the audit).")
add("QUEUED", D, "Verify the archive_member_sources linkage: all 5,305 member sources resolve to a parent archive record",
    "Acceptance: unresolved member sources = 0, or each is listed with its archive id.")
add("QUEUED", D, "Check hypertimeline DB page integrity with PRAGMA integrity_check and record the verbatim verdict",
    "Acceptance: the pragma's output is filed verbatim ('ok' or the exact corruption lines); a second run after a read-only remount confirms the same verdict.")
add("QUEUED", D, "Measure DB growth per table since the Nov 23 06:15 snapshot and attribute every table's delta",
    "Acceptance: per-table then/now counts with the delta attributed to a named process (drain, M16, ingest) or flagged unexplained.")
add("QUEUED", D, "Audit the embeddings table's model distribution: count rows per model and flag any non-nemotron rows",
    "Baseline: embeddings 474,338 at snapshot; the only servable model on record is nvidia/nemotron-3-embed-1b. Acceptance: per-model counts printed; rows under any other model string are counted and sampled for provenance.")
add("QUEUED", D, "Verify every embedding row's dimension equals the pinned 2048 or is recorded as a typed exception",
    "Acceptance: dimension histogram printed; non-2048 rows counted with their model string attached.")
add("QUEUED", D, "Reconcile graph_nodes (152,519) growth against code_files_graphed and conversation ingests since the checkpoint",
    "Acceptance: node delta decomposed by origin class with counts summing to the measured delta; residual = 0 or named.")
add("SPECIFIED", D, "Define the hypertimeline integrity cadence: which Theme D probes re-run per ingest band and their failure thresholds",
    "Adapted from a DeepSeek draft pass, recast as a load-stage gate (no timers). Acceptance: the cadence record names each probe, its threshold, and the halt behaviour; thresholds are caller-supplied knobs per the policy directive, not baked defaults.")
add("QUEUED", D, "Write the signed hypertimeline integrity report consolidating every Theme D probe verdict",
    "Acceptance: report lists each probe with its measured number (no adjectives without counts) and its .sig verifies with pl wsign.")
add("QUEUED", D, "Audit concurrent-access safety on the hypertimeline DB: the embedding drain writes while the M16 import reads",
    "Two processes share state-2026-11-18.sqlite (drain lane writes; M16 reads read-only). Acceptance: journal mode printed from PRAGMA journal_mode, a concurrent read-during-write probe completes without a locked error, and any lock event in the drain's receipts is counted and quoted.")

# ---- Theme E: Entity-graph construction, engine side (23) ----
E = OWN_E
add("QUEUED", E, "Verify the graph stage's email entity extraction against a fixture corpus and record precision on the fixture",
    "etl-graph extracts 8 deterministic classes (email, url, uuid, ipv4, date, hexhash, semver, filepath). Acceptance: fixture verdicts printed per class; every false positive in the fixture is named with its matched string.")
add("QUEUED", E, "Verify the graph stage's URL extraction against a fixture corpus including bare domains and URLs in prose",
    "Acceptance: fixture counts printed (true positives / false positives / misses); each miss is named with its source line.")
add("QUEUED", E, "Verify the graph stage's UUID and IPv4 extraction against a fixture corpus with near-miss strings",
    "Acceptance: near-miss strings (version strings resembling IPv4, hex strings resembling UUIDs) are adjudicated in the fixture output; misclassifications counted per class.")
add("QUEUED", E, "Verify the graph stage's date extraction against a fixture corpus spanning the estate's date formats",
    "Acceptance: per-format verdicts printed (ISO, RFC 2822, filename dates, prose dates); formats with misses are named — temporal placement depends on this class.")
add("QUEUED", E, "Verify the graph stage's hexhash, semver, and filepath extraction against a fixture corpus",
    "Acceptance: per-class counts printed; hexhash/semver confusions (a semver matched as hexhash or vice versa) counted separately.")
add("QUEUED", E, "Prove co-occurrence edge determinism: two graph-stage runs over one corpus emit byte-identical edges.jsonl",
    "Acceptance: both runs' edges.jsonl sha256 printed and equal; the run pair uses the standard fixture.")
add("QUEUED", E, "Reconcile DB graph edges (210,137) against a fresh etl-graph run over the same source set and explain the delta",
    "Acceptance: edge counts per type printed for both; delta decomposed by cause (cap truncation, dedup, source drift) with counts summing to the delta.")
add("QUEUED", E, "Build the case-graph feed for the SSSS/Scarlett matter: engine-side entity extraction over its evidence set",
    "Engine side only — Legal Library (LLX) owns the case library items. Acceptance: feed emits entities + edges JSONL for the case's evidence files with a manifest count; every entity carries its source chunk id.")
add("QUEUED", E, "Build the case-graph feed for the Wayne Wiens estate matter: engine-side entity extraction over its evidence set",
    "Engine side only (LLX owns the library side). Acceptance: feed manifest printed; entities resolve to source chunks 100% (probe prints unresolved = 0).")
add("QUEUED", E, "Build the case-graph feed for the Rickshaw Robbery matter: engine-side entity extraction over its evidence set",
    "Engine side only (LLX owns the library side). Acceptance: feed manifest printed; the Apr 27 2026 photo-evidence timestamps appear as date entities with their source pointers.")
add("QUEUED", E, "Scaffold the case-graph feed interface for investigative cases 4-13 so each case plugs in when its evidence set is enumerated",
    "Only 3 of 13 cases are named in the records (LLX-163 owns the enumeration). Acceptance: the interface accepts a case id + evidence dir and emits the standard feed shape; a dry run over a named case reproduces that case's feed counts.")
add("QUEUED", E, "Verify every entity in a case feed carries a provenance chain (entity -> chunk -> source -> origin) with zero asserted-string gaps",
    "Diogenes doctrine: provenance is resolved, not asserted. Acceptance: chain-walk probe over one full case feed prints complete chains / total entities; gaps listed by entity id.")
add("QUEUED", E, "Export typed triples (subject, predicate, object, state) from the graph stage for one corpus and verify the ternary state field on every triple",
    "Graph doctrine: proven / claimed / unknown, unknown stays unknown. Acceptance: triple count printed; triples missing a state = 0; unknown-state triples are counted, not dropped.")
add("QUEUED", E, "Audit entity dedup: the same real-world entity extracted from N sources collapses to one node with N provenance links",
    "Acceptance: a fixture with one email in 5 sources yields 1 node + 5 links; the live-DB probe prints the distribution of links per node for the email class.")
add("QUEUED", E, "Reconcile code-symbol graph counts (68,503 symbols / 4,399 files) against a fresh code-graph pass",
    "Acceptance: per-language symbol counts printed beside the baseline; delta explained per language.")
add("QUEUED", E, "Verify temporal edges: date entities link their chunks into the timeline with the source's validity interval attached",
    "Graph doctrine: every triple gets a validity interval. Acceptance: sample of 100 date-linked chunks shows interval start/end present on 100, or gaps listed by chunk id.")
add("QUEUED", E, "Measure entity-class distribution across the full hypertimeline graph and publish the census table",
    "Acceptance: counts per class (8 classes) sum to graph_nodes total or the non-entity node classes are named with their counts.")
add("QUEUED", E, "Test the graph stage against an entity-bomb fixture (dense machine output) and record cap + edge-count behaviour",
    "Cross-ref krx-redteam's entity-bomb cases (TINSEL side). Acceptance: the fixture's emitted edge count is printed with the O(n^2) bound arithmetic shown; run completes within the recorded time budget.")
add("SPECIFIED", E, "Define the graph-feed contract for investigative cases: feed shape, provenance requirements, and the LLX hand-off point",
    "Acceptance: contract artifact names the feed files, the required per-entity fields, and which side (KPX engine vs LLX library) owns each verification; both waves' item ids are cited.")
add("QUEUED", E, "Build a graph-diff tool run: compare graph output before/after a normalize-stage change and print node/edge deltas",
    "Acceptance: the diff run over the standard fixture prints added / removed / unchanged counts per class; a no-change control run prints all-zero deltas.")
add("QUEUED", E, "Verify filepath entities resolve to real paths or are marked as historical references with the distinction recorded",
    "Acceptance: sample of 200 filepath entities classified exists-now / historical / unresolved with counts; unresolved are listed, not silently passed.")
add("QUEUED", E, "Write the signed entity-graph construction report with per-class fixture verdicts and live census numbers",
    "Acceptance: report cites the fixture verdict counts and the Theme E census hash; its .sig verifies.")

# ---- Theme F: TINSEL scraper fleet (20) ----
F = OWN_R
add("QUEUED", F, "Census the 144-scraper registry (krampus-express krx-scrapers data/sources.json) and verify 12 batches x 12 with per-scraper specs",
    "Acceptance: census prints scraper count, batch count, and per-scraper field completeness (SourceSpec fields); incomplete specs named by id.")
add("QUEUED", F, "Verify every scraper's target is recorded with its throttle class and robots posture on its receipts",
    "Honest-boundary doctrine: Disallow is ignored in aggressive mode but recorded (robots_ok=false on the receipt). Acceptance: sample of 20 scrapers' receipts shows the posture fields present on 20/20.")
add("QUEUED", F, "Re-run the krx-redteam 11-case adversarial battery and record per-case verdicts against the original clean record",
    "Battery: entity bombs, deep nesting, sibling bombs, binary bodies (krx-21). Acceptance: 11/11 case verdicts printed beside the original record; any regression is named by case.")
add("QUEUED", F, "Verify krx-dedup's seen-set crash safety: kill a dedup run mid-write and assert the JSONL seen-set reloads without loss or corruption",
    "Acceptance: post-kill reload count equals the pre-kill durable count; corrupted lines = 0 or the recovery behaviour is documented with counts.")
add("QUEUED", F, "Exercise krx-health's auto-disable rule: 5 consecutive failures disable a scraper and only an operator re-enables it",
    "Acceptance: drill transcript shows the disable at exactly 5, a 6th run does not execute the scraper, and a non-operator re-enable attempt is refused.")
add("QUEUED", F, "Verify krx-health rejects a tampered receipt (blake2b-256 mismatch) and records the rejection",
    "Acceptance: tampered-receipt fixture is rejected with the hash error named; the rejection appears in the health log; the genuine receipt passes.")
add("QUEUED", F, "Test BanMath's AIMD behaviour on a fixture host: 2xx shrinks interval toward 50ms, 429/503 doubles toward 300s",
    "krx-core/src/banmath.rs. Acceptance: fixture run prints the interval sequence; each transition matches the AIMD rule or the deviation is named.")
add("QUEUED", F, "Characterize sneak-thru's honest boundary: challenge pages route to UA-rotate-and-retry, and JS-challenge execution is marked not-in-Rust",
    "Acceptance: fixture challenge page triggers the rotate path (transcript), and the code path that marks the JS boundary is cited by file + line in the characterization note.")
add("QUEUED", F, "Verify krx-scheduler's deterministic due order and per-scraper exponential backoff state across a restart",
    "Acceptance: state JSON before/after restart diff = 0 for due order; backoff counters persist per scraper (probe prints both).")
add("QUEUED", F, "Diff the krx-etl scaffold lineage: what CHIMNEY's fork changed relative to the sealed compute/etl-scaffold",
    "ingest-etl README records the fork origin. Acceptance: lineage report lists added/changed/removed components with counts; the sealed scaffold itself is untouched (its hashes verify).")
add("QUEUED", F, "Verify krx-provenance's verify_identity() over a sample of fleet outputs: item -> receipt -> content hash chains complete",
    "Acceptance: 50 sampled outputs walked; broken chains = 0 or listed by item id with the missing hop.")
add("QUEUED", F, "Run the kx (extract) and kn (normalize) native organelles over a fleet-output sample and compare against the in-process equivalents",
    "krx-organelles (krx-22). Acceptance: byte-equality verdict per sample printed; divergences listed by sample id.")
add("QUEUED", F, "Verify the throttle mode matrix (aggressive / standard / polite) against the recorded behaviours in a fixture run per mode",
    "Acceptance: per-mode transcript shows robots handling, delay floor, and backoff behaviour matching the README table; mismatches named by mode + behaviour.")
add("QUEUED", F, "Audit the fleet's Exchange registration (res_scraper, krx-20) against the live Exchange resource record",
    "Cross-ref EXC items. Acceptance: field-by-field comparison printed; drift count stated.")
add("QUEUED", F, "Measure fleet worker sizing against the RAM rule (clamp(MemAvailable_MB / 256, 1, 32)) on this VM and record the derived default",
    "Acceptance: the probe prints MemAvailable at run time, the derived worker count, and the krx-run default actually used; the three numbers are consistent or the inconsistency is named.")
add("QUEUED", F, "Reconcile the whitepaper's TINSEL count (25 scrapers) against the built fleet (144) in the naming reconciliation record",
    "Whitepaper v1.0 (2026-03-09) says 25; the built fleet is 144. Acceptance: the reconciliation states both numbers with their dates and sources; neither number is silently overwritten.")
add("QUEUED", F, "Verify the 25s timeout and 2MB body cap are enforced per fetch in a fixture run",
    "Acceptance: an over-cap fixture body is truncated/recorded per contract and a slow fixture times out at the recorded bound; both events appear on receipts.")
add("QUEUED", F, "Run the krampus-express workspace test suites (krx-* crates) and record per-crate counts against any recorded baseline",
    "Cross-ref FSX-023 (campaign owns the treated-tree baseline run): this item covers the canonical ~/workspace/krampus-express tree. Acceptance: per-crate totals printed, 0 failures or failures named by crate + test.")
add("SPECIFIED", F, "Define the fleet's live-run gate: what evidence a scraper needs before its output may feed CHIMNEY as evidence-grade input",
    "Acceptance: gate record names the required receipt fields, health state, and provenance completeness; the 122 ACCEPTED vs 4 VERIFIED gap (worklist G5) is cited as the motivating count.")
add("QUEUED", F, "Write the signed TINSEL fleet report with the registry census hash and battery verdicts",
    "Acceptance: report cites the sources.json census sha256 and the 11-case battery verdicts; its .sig verifies.")
add("QUEUED", F, "Probe the krx-run batch surface: every named batch in sources.json runs standalone and emits its own receipt set",
    "README run surface: --batch <name> runs one of the 12 batches. Acceptance: 12/12 batches execute against a fixture target set; each emits receipts; failures named by batch.")

# ---- Theme G: Krampus Express naming / registry reconciliation (12) ----
G = OWN_M
add("SPECIFIED", G, "Record the canonical naming map: Lucidota system = Krampus Express; CHIMNEY = its ETL pipe; TINSEL = scraper fleet; LUMP_OF_COAL = scoring; Lever Ledger / Pressure Model = downstream",
    "Zack's furious correction Nov 19: never call the system an 'ETL core'; the manual's terms are the terms. Acceptance: the map cites the whitepaper v1.0 (2026-03-09) sections per term and is signed; every later KPX item uses only these terms.")
add("QUEUED", G, "Audit estate documents for naming drift (system called 'ETL core' or CHIMNEY applied to the whole system) and list every occurrence",
    "Acceptance: grep over workspace docs (target/ excluded) prints occurrence count by file; each occurrence is dispositioned correct / drift / historical-quote.")
add("QUEUED", G, "Verify LUMP_OF_COAL's built state: locate the scoring implementation and record what exists vs what the whitepaper describes",
    "Whitepaper Part 2 describes the Naughty Score. Acceptance: located code paths listed with test counts, or absence proven with grep coverage counts over the krampus + compute trees.")
add("QUEUED", G, "Verify the Lever Ledger's built state: locate the implementation and record what exists vs the whitepaper's description",
    "Acceptance: located paths + counts, or absence proven with the same grep coverage standard as the LUMP_OF_COAL item.")
add("QUEUED", G, "Verify the Pressure Model's built state: locate the implementation and record what exists vs the whitepaper's description",
    "Acceptance: located paths + counts, or absence proven with grep coverage; the three Theme G verdicts together state the whitepaper-vs-built delta without adjectives.")
add("QUEUED", G, "Decompose the worklist G5 accept/verify gap (122 ACCEPTED vs 4 VERIFIED) into a per-unit verification queue",
    "G5 row (Estate Infrastructure) names the gap as the cluster's real work. Acceptance: the 122 accepted units are enumerated from the cluster record; each carries verified / unverified state; the queue sums to 122.")
add("QUEUED", G, "Reconcile the regulator-router recovery (Zack, Nov 23: 'WE had the regulator router; so much to the krampus express') against the Krampus trees",
    "A recovery lane runs in the recovery chat (ledger 17678 chain). Acceptance: the located router artifacts are named with paths; their relationship to krampus-express (component / caller / separate) is stated from code evidence, or the item records UNKNOWN with the surfaces searched.")
add("QUEUED", G, "Reconcile the ChatGPT-side 'Krampus Express' usage against the canonical naming map once the CAX-148 extraction lands",
    "Cross-ref CAX-148 (Cross-AI owns the extraction). Acceptance: quoted ChatGPT-side usage compared term-by-term against the map; divergences listed, neither side edited to match.")
add("QUEUED", G, "Inventory every Krampus-named tree in the workspace (krampus-express, full-send/projects/krampus-chimney, compute lineage) into one registry table",
    "Acceptance: table lists each tree with path, git state, and role (canonical / preserved / scaffold); tree count printed; DATA-MAP cross-checked.")
add("QUEUED", G, "Verify the preserved as-found copy (full-send/projects/krampus-chimney, git d7d5cf2) matches AS-FOUND-SHA256SUMS.txt",
    "Acceptance: sha256sum -c over the sums file passes 100%, or mismatches are listed by path.")
add("QUEUED", G, "Record the WO-20 four-state reconciliation inputs for FSX-111: preservation state, implementation state, and the unproven test claim's exact provenance",
    "Cross-ref FSX-019/023/111 (campaign owns the receipt hunt and REGISTER refresh). Acceptance: this item's record gives FSX-111 a citable input per state field; the TEST-VERIFIED field stays UNPROVEN unless a receipt path + sha256 exists.")
add("QUEUED", G, "Write the signed naming and registry reconciliation report",
    "Acceptance: report carries the naming map hash, the three whitepaper-delta verdicts, and the tree registry table; its .sig verifies.")

# ---- Theme H: Restoration verification — goal_fdcc14e28bb4 (23) ----
H = OWN_R
add("QUEUED", H, "Rebuild the restoration coverage arithmetic: Drive inventory total vs found vs placed vs restorable, per class",
    "Goal standard: DONE = verified (file counts + sha256 manifest) or an exact missing list. Baseline inventory: 97,106 Drive files (Nov 23 census). Acceptance: per-class table with the four counts; class sums equal the inventory total; unexplained remainder = 0 or named per class.")
add("QUEUED", H, "Verify the restored/ tree against its manifests with verify-manifests.py and record per-project verdicts",
    "restored/ holds indy-reads, northernstrike, shambhala, organelles + RESTORE-REPORT.md. Acceptance: verifier output filed per project; every manifest mismatch listed by path.")
add("QUEUED", H, "Audit the May-files temporal caveat: sample May-dated Drive files and check created vs modified times for Feb-Apr content",
    "GOAL.md baseline caveat: May files are often Feb-Apr content; both times must be reported. Acceptance: sample of >=50 May files shows created and modified distributions; the temporal map uses the rule the sample supports, stated in the audit.")
add("QUEUED", H, "Build the temporal map segment for 2026: every restored artifact placed by month with its evidence source",
    "Goal step 1: temporal map across Drive + workspace + ledger + git history. Acceptance: segment table counts sum to the restored artifact count for 2026; placements without evidence are marked unknown, never guessed.")
add("QUEUED", H, "Build the temporal map segment for 2025 with the same evidence rule",
    "Acceptance: segment counts printed; unknown placements counted and listed by artifact class.")
add("QUEUED", H, "Build the temporal map segment for pre-2025 material with the same evidence rule",
    "Acceptance: segment counts printed; the segment's denominator cites the inventory classes it draws from.")
add("QUEUED", H, "Run the gap analysis refresh: Drive vs workspace vs backups vs git remotes, per project class",
    "Goal step 2. Acceptance: four-surface presence matrix per class; classes present on exactly one surface are listed as risk items with their surface named (cross-ref BKX backup items for the remedy).")
add("QUEUED", H, "Verify the indy-reads restoration (wave 1) end-to-end: Drive originals vs restored tree, counts and hashes",
    "Cross-ref IRX items (Indy_Reads owns the build side): this is the restoration-side proof. Acceptance: file counts equal or deltas named; sha256 sample of >=50 files matches 100%.")
add("QUEUED", H, "Verify the northernstrike restoration end-to-end with the same standard",
    "Acceptance: counts + >=50-file hash sample verdicts printed; the May FINAL GAP COPY folders are accounted for by name.")
add("QUEUED", H, "Verify the shambhala restoration end-to-end with the same standard",
    "Acceptance: counts + hash sample verdicts printed; partial directories (_archive-partial) are dispositioned per entry.")
add("QUEUED", H, "Classify every entry in restored/_downloads and restored/_evidence as placed, duplicate, or unplaced-with-reason",
    "Acceptance: entry counts per class sum to the directory totals; unplaced entries are listed by name — nothing is silently left.")
add("QUEUED", H, "Enumerate tools discovered during restoration into the organelle-rebuild queue with per-tool provenance",
    "Goal step 4 + the goal's own rule: tools found get rebuilt as organelles, tools-that-build-tools first. Acceptance: queue lists each tool with its discovery source (goal record, restore report, or tree path); count printed; factory candidates cross-ref the organelle registry, not duplicated.")
add("QUEUED", H, "Verify the Oct 12 VM backup tarball (227MB) and Oct 11 tarball restore to scratch and match their listings",
    "Wave-1 Drive finds per GOAL.md. Acceptance: scratch restore file counts equal tar listings; a >=50-file hash sample matches; scratch is removed after the proof (originals untouched).")
add("QUEUED", H, "Reconcile the Drive inventory snapshots (96,825 rows Nov 18 vs 97,106 files Nov 23) and attribute the delta",
    "Acceptance: delta decomposed (new files, recount method, trash) with counts summing to the measured delta; method differences are stated, not hidden.")
add("QUEUED", H, "Prove restorability of the hypertimeline DB from its Drive snapshot: restore, integrity_check, count match",
    "Cross-ref BKX snapshot items (Backup owns the snapshot pipeline): this is the restoration-side verdict. Acceptance: restored DB passes PRAGMA integrity_check and its four headline counts equal the snapshot record (sources 66,395 / chunks 1,100,276 at Nov 23 06:15).")
add("QUEUED", H, "Audit canonical-location placement: every restored project sits at its canonical ~/workspace/restored/<project> path, never overwriting a live dir",
    "Goal step 3 rule. Acceptance: placement table per project; any restored copy found shadowing a live directory is named as a finding.")
add("QUEUED", H, "Verify the ledger's restoration entries reconcile with the restored tree state (goal Notion row + ledger seq chain)",
    "Acceptance: per-wave restoration claims in the ledger each resolve to a tree state probe; claims without a matching state are listed as unverified, not deleted.")
add("SPECIFIED", H, "Define 'restorable' per class: the exact proof (hash manifest, restore drill, count reconciliation) each class requires",
    "Acceptance: the standard names a proof type per class; classes whose proof is weaker than the standard are listed as the residual-risk set with counts.")
add("QUEUED", H, "Run a restore drill for one full project class from Drive alone, timed, with the workspace copy untouched",
    "Acceptance: drill restores to scratch, verifies counts + hashes, records elapsed time; the live tree's hashes before/after are identical (probe printed).")
add("QUEUED", H, "Publish the restoration missing-list: every artifact known-by-reference but not yet found, with last-seen evidence",
    "Goal standard: an exact missing list with last-seen evidence is a valid DONE shape. Acceptance: each entry carries its reference source (chat, ledger, inventory row) and last-seen pointer; entries without evidence are marked claimed-only.")
add("QUEUED", H, "Reconcile the goal's Notion tracking row (41e98a9c-4d31-8187-ac0f-e6bb8fba7897) against this wave's coverage numbers",
    "Acceptance: the row's stated progress equals the Theme H arithmetic or the discrepancy is recorded in the reconciliation note with both numbers.")
add("QUEUED", H, "Write the signed restoration verification report with the full coverage arithmetic and missing-list hash",
    "Acceptance: report's per-class sums equal the inventory total, the missing list's sha256 is cited, and the .sig verifies.")

# ---- Theme I: CHIMNEY <-> embedding / MNEME interface (10) ----
I = OWN_M
add("QUEUED", I, "Document the corpus-DB read interface the M16 import consumes: tables, query shapes, and the read-only guarantee",
    "Cross-ref MSX Theme C (Memory System owns the import). Acceptance: interface doc names each table read and the exact slice query shape (offset/limit); a probe confirms the import's DB handle is read-only (write attempt refused).")
add("QUEUED", I, "Audit the embeddings state columns: verify the born-blocked finding (indexers insert state='blocked') holds across all indexer paths",
    "Finding on record from the Nov 22-23 embedding attack. Acceptance: per-indexer-path verdicts printed; any path inserting a different initial state is named with its code location.")
add("QUEUED", I, "Reconcile the three embedding trees (cf-embed, fb-embed, nv-embed) plus merge-embeddings and etl-load-embeddings into one interface map",
    "All live inside ingest-etl-chimney10x. Acceptance: map states each component's role, inputs, outputs; overlapping functions are named with a canonical-side recommendation recorded as SPECIFIED input, not silently merged.")
add("SPECIFIED", I, "Define the CHIMNEY-to-drain hand-off contract: what state CHIMNEY guarantees the embedding drain may assume",
    "The drain is owned by the running lane + INX items; this defines the boundary only. Acceptance: contract names the state values, the dims invariant (2048), and the model pin; the drain lane's current assumptions are checked against it line by line.")
add("QUEUED", I, "Verify the post-drain hypertimeline snapshot inputs: the exact DB state the snapshot must capture once the drain completes",
    "Cross-ref BKX post-drain snapshot item. Acceptance: the input spec lists the tables and the count set the snapshot verification will compare; the 06:15 snapshot's set is the baseline.")
add("QUEUED", I, "Probe the etl-embed stage's surrogate-credential path: the raw key never enters the ingest process",
    "README contract: auth via dynamic-credential surrogate. Acceptance: process-environment and argv probes during a fixture run show no raw key material; the surrogate mechanism is cited by component.")
add("QUEUED", I, "Reconcile M16's receipted count (60,000) against the DB's chunk total and state the remaining-slices arithmetic",
    "Acceptance: remaining = 1,100,276 - 60,000 stated with the slice size; the arithmetic is printed, and any DB total change since the baseline is attributed per Theme D's growth audit.")
add("QUEUED", I, "Verify assertions written back to the corpus DB (306) carry MNEME-side provenance pointers that resolve",
    "Acceptance: all 306 assertions' pointers probed; unresolved = 0 or listed by assertion id.")
add("QUEUED", I, "Write the signed interface note consolidating Theme I verdicts for both tracks (CHIMNEY and Memory System)",
    "Acceptance: note cites the read-interface doc, the hand-off contract, and the born-blocked audit verdicts; its .sig verifies; both tracks' item ids cross-cited.")

# ---- Theme J: Ops, manuals, failure drills (13) ----
J = OWN_E
add("QUEUED", J, "Author the CHIMNEY manual through the Manual Forge: pipeline, stages, contracts, and failure behaviour",
    "Manual Forge standard: every organelle/app ships a manual. Acceptance: manual passes mf check, names all 7 stages with their contracts, and its section count is recorded; the manual file is signed.")
add("QUEUED", J, "Author the Krampus Express fleet manual through the Manual Forge: fleet operation, throttle doctrine, health rules",
    "Acceptance: manual passes mf check and states the aggressive-default doctrine with its recorded robots posture (honest boundary, not a paraphrase); signed.")
add("QUEUED", J, "Run the SIGKILL resume drill: kill a CHIMNEY ingest mid-band and verify clean resume with zero duplicate chunks",
    "Adapted from a DeepSeek draft pass. Acceptance: post-resume chunk count equals the uninterrupted control run's count; duplicate chunk_ids = 0 (set probe).")
add("QUEUED", J, "Run the corrupt-archive drill: inject a byte-corrupted archive into a fixture ingest and verify typed quarantine, not abort",
    "Adapted from a DeepSeek draft pass. Acceptance: the corrupted item lands in the exception register with a typed code; the run completes; all other fixture items load.")
add("QUEUED", J, "Run the truncated-scraper drill: one TINSEL scraper returns truncated output and its source is flagged while the fleet continues",
    "Adapted from a DeepSeek draft pass. Acceptance: the affected source carries the truncation flag on its receipt; the other fixture scrapers' counts are unchanged.")
add("QUEUED", J, "Add the load-stage integrity gate: load halts when orphan / dangling / provenance deltas from the Theme D probes exceed caller-set thresholds",
    "Adapted from a DeepSeek draft pass, recast per the policy directive (thresholds are caller-supplied knobs, no baked defaults). Acceptance: a seeded violation halts the load with the failing metric named; a clean run passes; the knob surface is exercised at two settings.")
add("QUEUED", J, "Measure CHIMNEY ingest throughput on the standard fixture and record items/hour as the sizing baseline for band planning",
    "Acceptance: baseline printed with fixture identity (file count + bytes + sha256 of the fixture manifest); the 50-Archives ETA is recomputed from it.")
add("QUEUED", J, "Audit disk risk on the ONLY-HERE CHIMNEY trees (49G main + variants) and record the backup cross-references per tree",
    "Cross-ref BKX per-tree backup items (Backup owns execution). Acceptance: per-tree table shows size, backup state from the BKX queue, and the residual risk line; no tree is claimed backed-up without a BKX item id.")
add("QUEUED", J, "Verify the signed-file discipline across the CHIMNEY trees: every .md/.toml/.log deliverable carries a verifying .sig or an exemption line",
    "The trees already carry many .sig sidecars. Acceptance: audit prints signed / unsigned / exempt counts per tree; unsigned-without-exemption = 0 after dispositions are recorded.")
add("QUEUED", J, "Reconcile release-build.log in the main CHIMNEY tree against the tree's current build state",
    "Acceptance: the log's final verdict is quoted; a fresh cargo build's result is printed beside it; divergence is explained or the log is marked historical with the date.")
add("QUEUED", J, "Exercise the full pipeline on the hypertimeline-sample fixture as a smoke gate and file the transcript",
    "Acceptance: smoke transcript shows 7/7 stages with receipt hashes; the transcript is stored with the tree's docs and signed.")
add("QUEUED", J, "Write the wave-13 close-out summary into EXPANSION-KRAMPUS.md with posting and verification counts",
    "Acceptance: the summary states items authored, gate verdict, batches posted, SQL verification numbers, and the DeepSeek curation record (adapted vs dropped with reasons).")

# ---- Deterministic gate + emit ----
EXISTING_TITLES = ["Krampus Express / CHIMNEY — preservation + reconstruction"]
def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft Census Partition Ingest Classify Retry Publish Enumerate Exercise Characterize Triage Halt Define Locate Decompose Prove Graph Close Document Enumerate Harden Process Refresh Retry Scaffold Build""".split())
VERBS |= {"Re-verify", "Re-run"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"KPX-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_kpx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
