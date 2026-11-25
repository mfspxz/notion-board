#!/usr/bin/env python3
"""Author LLX expansion rows (Legal Library 1 -> 200). Wave 10.
Gate: unique IDs LLX-001..199, no normalized-title dup vs WO-17 or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only."""
import json, re, sys

PROJ = "Legal Library"
SRC = "Expansion Wave 10"
OWN_PROG = "side chat 311cc241 (legallibrary programme)"
OWN_MAIN = "main chat"
OWN_BOTH = "side chat 311cc241 / main chat"

# (Status, Owner, Title, Evidence)
ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: Corpus v1 verification & integrity (16) ----
A = OWN_PROG
add("QUEUED", A, "Re-run verify-corpus.py against corpus-v1.json and record the verdict in a signed verification receipt",
     "corpus/verify-corpus.py + corpus-v1.json (577 sources). Acceptance: receipt lists corpus sha256 930e20c6... and a 577/577 pass line, and the receipt itself verifies with pl wsign.")
add("QUEUED", A, "Audit canonical_id recomputation for all 577 corpus-v1 sources",
     "canonical_id = sha256 of instrument\\ncitation\\njurisdiction\\nsection\\ntext per CORPUS-BUILD-PLAN-2026-11-20.md. Acceptance: audit script prints 577/577 id == canonical_id and lists zero mismatching ids.")
add("QUEUED", A, "Verify all 9 Source fields are non-empty across the 577 corpus-v1 sources",
     "Fields: heading, id, instrument, instrument_citation, jurisdiction, provenance, section, text, tier (verified shape of corpus-v1.json). Acceptance: completeness report counts 577/577 sources x 9 fields, gaps listed by source id.")
add("QUEUED", A, "Verify provenance completeness (publisher, official_url, retrieved_at, currency_date, content_sha256) for all 577 sources",
     "Adapted from a DeepSeek draft pass, grounded on corpus-v1.json provenance records. Acceptance: probe prints 577/577 pass; any incomplete provenance listed by source id.")
add("QUEUED", A, "Byte-check Charter s.7 corpus text against the Const_TRD raw extraction",
     "Spot-check step 5 of CORPUS-BUILD-PLAN (Charter s.7 named there). Acceptance: normalized-text diff between corpus Source text and corpus/extracted/Const_TRD-en.txt s.7 span = 0 lines.")
add("QUEUED", A, "Byte-check BC Human Rights Code s.2 corpus text against the HRC-consol42 raw extraction",
     "Spot-check named in CORPUS-BUILD-PLAN. Acceptance: normalized-text diff vs corpus/extracted/HRC-consol42-2024-03-11.txt s.2 span = 0 lines.")
add("QUEUED", A, "Byte-check BC Residential Tenancy Act s.1 corpus text against the RTA-complete raw extraction",
     "Spot-check named in CORPUS-BUILD-PLAN. Acceptance: normalized-text diff vs corpus/extracted/RTA-complete-2026-11-17.txt s.1 span = 0 lines.")
add("QUEUED", A, "Verify the corpus/raw/MANIFEST.json signature and record the verdict",
     "MANIFEST.json.sig covers the 3 raw official files. Acceptance: pl wsign verify exits 0 and the verdict line is recorded in the wave verification receipt.")
add("QUEUED", A, "Recompute sha256 of the 3 raw official PDFs and match them against MANIFEST.json",
     "Raw files: Const_TRD.pdf, HRC-consol42-2024-03-11.pdf, RTA-complete-2026-11-17.pdf. Acceptance: 3/3 recomputed hashes equal the manifest entries.")
add("QUEUED", A, "Confirm every repealed-section skip in INGEST-REPORT-2026-11-20 is absent from corpus-v1.json",
     "The ingest report lists repealed/renumbered HRC + RTA sections with no law text to cite. Acceptance: probe prints skip-list count == absent-from-corpus count, both numbers in the output.")
add("QUEUED", A, "Add a tamper regression test flipping one byte in a signed corpus copy and asserting load_corpus_signed rejects it",
     "Adapted from a DeepSeek draft pass; extends the R14 runtime proof to a permanent test. Acceptance: cargo test passes and the rejection error names the tampered file.")
add("QUEUED", A, "Add a duplicate-id injection regression test asserting load_corpus aborts naming the duplicated id",
     "Adapted from a DeepSeek draft pass; locks in the R18 fix. Acceptance: cargo test passes; the abort error string contains the duplicated source id.")
add("QUEUED", A, "Snapshot-test corpus-v1 statistics (577 total; RTA 364, HRC 158, Charter 55) as a CI fixture",
     "Counts verified by parsing corpus-v1.json 2026-11-23. Acceptance: fixture test fails when any per-instrument count changes without a fixture update.")
add("QUEUED", A, "Verify the corpus-v1.json.sig Ed25519 signature over the raw corpus bytes against WSIG_PUBKEY",
     "Uses engine verify_corpus_signature path (u5, R14/R18 work). Acceptance: verify exits 0 against ~/workspace/proof-ledger/WSIG_PUBKEY and the verdict is recorded.")
add("QUEUED", A, "Audit normalize_text agreement between build-corpus.py and the engine LegalTypes normalize function",
     "CORPUS-BUILD-PLAN section 3 requires byte-for-byte agreement or canonical_id mismatches. Acceptance: both implementations produce byte-identical output on >=50 probe strings including curly quotes and collapsed whitespace.")
add("QUEUED", A, "Produce a signed corpus integrity certificate for corpus v1",
     "Certificate artifact lists the 577 count, corpus sha256, 3 raw-file hashes, and both signature verdicts. Acceptance: certificate carries a .sig that verifies with pl wsign.")

# ---- Theme B: Corpus expansion (22) ----
B = OWN_PROG
add("QUEUED", B, "Ingest the BC Residential Tenancy Regulation as a corpus delta from official BC Laws bytes",
     "Companion instrument to the RTA (364 sources in v1); official publisher bytes only, no LLM-authored text (corpus hard rule 1). Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the Canadian Human Rights Act as a corpus delta from Justice Laws bytes",
     "Federal companion to the BC HRC (158 sources in v1). Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the BC Supreme Court Civil Rules as a corpus delta from official BC Laws bytes",
     "The Rules carry Rule 16-1 and Form 66, governing the Form 66 petition matter. Acceptance: resolve probe returns a source id for Rule 16-1; delta count printed.")
add("QUEUED", B, "Ingest the BC Small Claims Rules as a corpus delta from official BC Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the Criminal Code of Canada as a corpus delta from Justice Laws bytes",
     "Large instrument; section-level split by the publisher's own structure only. Acceptance: delta count printed; a 3-section byte-check sample passes with 0-line normalized diffs.")
add("QUEUED", B, "Ingest the BC Limitation Act as a corpus delta from official BC Laws bytes",
     "Limitation periods govern the deadline register across matters. Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the BC Personal Information Protection Act as a corpus delta from official BC Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the BC Freedom of Information and Protection of Privacy Act as a corpus delta from official BC Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the Telecommunications Act (Canada) as a corpus delta from Justice Laws bytes",
     "Statutory backdrop to the Rogers/CCTS matter. Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the BC Evidence Act as a corpus delta from official BC Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the Canada Evidence Act as a corpus delta from Justice Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the Divorce Act (Canada) as a corpus delta from Justice Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the BC Family Law Act as a corpus delta from official BC Laws bytes",
     "Acceptance: delta sources each carry id == canonical_id and complete provenance; delta count printed.")
add("QUEUED", B, "Ingest the CRTC Wireless Code as a Commentary-tier corpus source set",
     "The Wireless Code is a regulatory code, not a statute; it enters at Commentary tier so rank_authority can never present it as primary law (relevant to the Rogers matter). Acceptance: every Wireless Code source carries tier=Commentary and a rank probe shows RTA/statute sources outranking it.")
add("QUEUED", B, "Ingest the BC Residential Tenancy Branch policy guidelines as a Commentary-tier corpus source set",
     "RTB guidelines are guidance, not law; Commentary tier only. Acceptance: every guideline source carries tier=Commentary and provenance naming the RTB as publisher.")
add("QUEUED", B, "Generalize build-corpus.py to a per-instrument config so new instruments ingest without code edits",
     "Current pipeline is scripted per the 3 v1 instruments. Acceptance: a 4th instrument ingests end-to-end from a config entry alone; the 3 v1 instruments reproduce byte-identical corpora from their configs.")
add("QUEUED", B, "Add an ingest idempotency test: re-ingesting identical official bytes yields zero new source ids",
     "Adapted from a DeepSeek draft pass. Acceptance: second ingest run prints 0 new ids and the corpus hash is unchanged.")
add("QUEUED", B, "Add a section-splitter stability test asserting stable canonical ids across two ingest runs of one instrument",
     "Adapted from a DeepSeek draft pass. Acceptance: id sets from both runs are equal as sets; the test prints the compared count.")
add("QUEUED", B, "Add a truncated-file adversarial ingest test asserting a parse failure and no corpus delta written",
     "Adapted from a DeepSeek draft pass. Acceptance: ingest of a truncated official file exits non-zero with a parse error and the corpus directory gains 0 files.")
add("QUEUED", B, "Add a provenance-completeness signing gate refusing to sign a delta with incomplete provenance",
     "Adapted from a DeepSeek draft pass; extends corpus hard rule 3. Acceptance: a delta fixture missing retrieved_at is refused at signing; the refusal names the source id.")
add("QUEUED", B, "Check for a newer BC Human Rights Code consolidation than consol42 (2024-03-11) and record the verdict",
     "The v1 HRC file was the most current of 8 search results on 2026-11-20. Acceptance: check records the newest consolidation date found on BC Laws and a refresh / no-refresh verdict with the date compared.")
add("SPECIFIED", B, "Assemble corpus v2 from all signed deltas and sign the assembled corpus file",
     "Corpus v2 = v1 (577) + expansion deltas, assembled by the deterministic pipeline only. Acceptance: v2 loads under load_corpus_signed, its source count equals 577 + the sum of delta counts, and corpus-v2.json.sig verifies.")

# ---- Theme C: Engine units u1-u5 hardening (24) ----
C = OWN_PROG
add("QUEUED", C, "Verify u1-u4 engine sources are byte-identical to their factory unit receipts",
     "engine/README.md promotion record: u1-u4 copied byte-identical from factory job legallibrary-v2; u5 diverges by recorded fixes only. Acceptance: sha256 of u1.rs..u4.rs each equal their receipts/units/uN.receipt.json artifact hashes (4/4).")
add("QUEUED", C, "Add an integration test covering lib.rs, the assembler-generated composition with no unit receipt",
     "lib.rs sha f39e7b34... is the one engine file no unit receipt covers (engine/README.md). Acceptance: an integration test exercises the composed public surface end-to-end (load -> resolve -> cite) and passes.")
add("QUEUED", C, "Add a membrane-rule conformance test round-tripping Source JSON across all unit pairs",
     "Membrane rule (engine/README.md): units vendor their own Source type; cross-unit calls go through JSON, never transmute. Acceptance: round-trip test covers 5x5 unit pairs and asserts field-for-field equality on a fixture source.")
add("SPECIFIED", C, "Decide the u3 ProvenanceRecord naming deviation: unify the type name or record it as permanently accepted",
     "engine/README.md records one accepted cosmetic deviation (u3 names its provenance type ProvenanceRecord). Acceptance: a signed decision note states unify-or-accept; if unify, the rename lands with the full engine suite green.")
add("QUEUED", C, "Extend duplicate-id rejection to cross-instrument duplicate detection in load_corpus",
     "R18 added duplicate-id rejection within a corpus load. Acceptance: a fixture with the same section id under two instruments is rejected or namespaced per a stated rule, with a passing test either way.")
add("QUEUED", C, "Enumerate the load_corpus typed error taxonomy (BadCorpus variants) in a conformance table",
     "Acceptance: table lists every rejection class the loader can emit (bad id, duplicate id, bad signature, malformed JSON, missing provenance) with one triggering fixture each; count of classes == count of fixtures.")
add("QUEUED", C, "Add a fuzz target on load_corpus feeding random bytes and asserting typed rejection, never panic",
     "Adapted from a DeepSeek draft pass. Acceptance: fuzz run of >=10,000 iterations completes with 0 panics; the run count is recorded.")
add("QUEUED", C, "Add a property test asserting rank_authority's tier order is a total order over generated source sets",
     "Declared contract: primary official > primary secondary > commentary. Acceptance: property test over >=1,000 generated source sets finds 0 ordering violations.")
add("QUEUED", C, "Add a gate test asserting attach_provenance is refused outside tier-c-declared-only mutation rules",
     "Declared contract: mutation read-only except attach_provenance, gated on tier-c-declared-only (AUDIT-2026-11-20). Acceptance: tests cover 1 allowed + >=2 refused mutation attempts, all passing.")
add("QUEUED", C, "Snapshot-test the cite output format asserting the full provenance block renders on every citation",
     "Declared contract: cite produces a citation with full provenance; never present uncited model output as law. Acceptance: snapshot fixture shows publisher + official_url + retrieved_at + currency_date present in cite output for a primary and a commentary source.")
add("QUEUED", C, "Add resolve edge-case tests: empty query, section-only query, and jurisdiction-filtered query",
     "Acceptance: 3 named tests pass; the section-only query returns the exact-section source ranked first.")
add("QUEUED", C, "Measure resolve latency over the 577-source corpus and record p50/p95 in a benchmark receipt",
     "Acceptance: benchmark receipt records p50 and p95 in milliseconds over >=100 runs on this VM, with the corpus sha256 stated.")
add("QUEUED", C, "Add typed-error tests for a missing corpus file and an empty (0-source) corpus",
     "Acceptance: both cases produce typed errors (no panic, no empty success); 2 tests pass.")
add("QUEUED", C, "Run a corpus-signing key-rotation drill asserting old-key corpora are rejected with a key-mismatch error",
     "Adapted from a DeepSeek draft pass. Acceptance: drill script rotates to a fresh key, the v1 corpus is rejected naming the expected key id, and the drill restores the production key configuration.")
add("QUEUED", C, "Add a ranking snapshot test for a fixed query set with expected ordering snapshotted",
     "Adapted from a DeepSeek draft pass (rank --explain). Acceptance: snapshot test asserts statute sources outrank commentary on every query in the fixed set; the set has >=10 queries.")
add("QUEUED", C, "Add a section-bonus interaction test: Charter s.15 vs RTA s.15 ranked for an equality-rights query",
     "Extends the recorded u5 subsection-bonus fix (Charter s.15(1) vs RTA s.15). Acceptance: test asserts the Charter source ranks first for the equality query and the RTA source first for a tenancy query.")
add("QUEUED", C, "Extend section_base edge-case tests to multi-level subsections (e.g. 15(1)(a)) and non-numeric sections",
     "The u5 fix introduced section_base (15(1) -> 15). Acceptance: tests cover >=6 edge shapes including a lettered subsection and a roman-numeral section, all passing.")
add("QUEUED", C, "Reconcile the HRC source count: 158 corpus sources against the 72-section TOC with a subsection-split mapping table",
     "INGEST-REPORT: HRC 158 sources from a 72-section TOC (subsections split). Acceptance: mapping table accounts for 158/158 sources by parent section; the table's sums equal both numbers.")
add("QUEUED", C, "Build a renumber-alias table from the INGEST-REPORT renumber list and test resolve-by-old-number",
     "INGEST-REPORT records renumbers (e.g. RTA s.78.1 renumbered as 5.1, s.94.1 as 87.3). Acceptance: alias table covers every renumber line in the report; a resolve probe by old number returns the renumbered source.")
add("QUEUED", C, "Verify the Charter subsection-split mapping: 55 corpus sources against ss.1-34",
     "INGEST-REPORT: Charter 55 sources, ss.1-34 subsections split. Acceptance: mapping accounts for 55/55 sources by parent section.")
add("QUEUED", C, "Audit the u5 divergence log in engine/README.md against the current u5.rs content",
     "u5 diverges from its factory receipt by the recorded fixes only (subsection bonus; R14/R18). Acceptance: audit lists each divergence with its README entry; unreconciled divergences = 0.")
add("QUEUED", C, "Audit engine Cargo.toml for dead dependencies following the rusqlite removal precedent",
     "engine/README.md records rusqlite removed as a factory-template dead dependency. Acceptance: audit lists every dependency with >=1 usage site or a removal commit; dead deps found = removed or justified in the audit.")
add("QUEUED", C, "Add a test-count guard fixture asserting the engine suite stays at >=50 tests",
     "Engine is at 50 tests (44 factory + bonus fix + R14/R18 sets) per engine/README.md. Acceptance: guard script counts cargo test results and fails below 50.")
add("QUEUED", C, "Cross-check the engine load verdict against verify-corpus.py on the same corpus file",
     "Two independent implementations (Rust engine, Python verifier) must agree. Acceptance: both accept corpus-v1.json and both reject the same tampered fixture; verdicts recorded side by side.")

# ---- Theme D: CLI + declared-contract conformance (12) ----
D = OWN_PROG
add("QUEUED", D, "Map the 4 declared contract ops (resolve_source, rank_authority, attach_provenance, cite) to engine functions in a conformance matrix",
     "Contract declared in AUDIT-2026-11-20 from the legal_authority_system README, pinned to commit 9355033. Acceptance: matrix artifact shows 4/4 ops mapped to a named engine function + CLI op, or an explicit gap line.")
add("QUEUED", D, "Test CLI load exit codes for each loader failure class (bad signature, duplicate id, malformed JSON, missing file)",
     "CLI ops: load/resolve/rank/cite/attach/verify (bin/src/main.rs). Acceptance: 4 failure classes each produce a distinct documented exit path; tests pass.")
add("QUEUED", D, "Add a CLI smoke suite covering all 6 ops against corpus v1",
     "Acceptance: smoke script runs load, resolve, rank, cite, attach (commentary fixture), verify and prints 6/6 PASS lines.")
add("QUEUED", D, "Test the CLI attach refusal for a non-Commentary source through the bin surface",
     "bin/src/main.rs refuses attach for non-Commentary sources (official provenance comes from the publisher at ingest). Acceptance: CLI test asserts the refusal message and a non-zero exit.")
add("QUEUED", D, "Diff legal-authority.manifest.json fields against engine reality and record every drift",
     "The manifest (1,790 B, mfspxz organelles/) was declared from the README before any engine existed. Acceptance: field-by-field diff artifact; drift count stated; each drift marked manifest-stale or engine-gap.")
add("QUEUED", D, "Reconcile legal-authority.execution.json facts (no live process, zero envelope) against the current CLI deployment state",
     "Execution facts were recorded pre-engine (AUDIT-2026-11-20). Acceptance: reconciliation note updates each fact to its 2026-11-23 reality with evidence, or confirms it unchanged.")
add("QUEUED", D, "Produce a receipt-policy conformance report: declared sha256 chained content-addressed receipts vs current CLI behaviour",
     "Receipt policy declared in AUDIT-2026-11-20. Acceptance: report states per-op whether a chained receipt is emitted today; gap count printed.")
add("SPECIFIED", D, "Assemble the valence promotion evidence pack: what moves legallibrary from Candidate to Proven at the registry",
     "Registry valence is Candidate/Disproven-class (Tier C declared) per the Oct 10 migration record. Acceptance: pack lists the registry's promotion requirements with one evidence artifact mapped to each; unmapped requirements = 0.")
add("QUEUED", D, "Snapshot-test CLI help/usage output for all 6 ops",
     "Acceptance: usage snapshots for load/resolve/rank/cite/attach/verify exist as fixtures and the snapshot test passes.")
add("QUEUED", D, "Verify the engine version string matches the manifest version field or record the drift",
     "Acceptance: comparison prints both version strings and a match/drift verdict; drift, if any, gets a correction line in the manifest diff artifact.")
add("QUEUED", D, "Extend CLI verify to cover the raw MANIFEST.json signature in addition to the corpus signature",
     "Acceptance: verify on the shipped tree checks both signatures and prints 2 verdict lines; a tampered-manifest fixture fails.")
add("QUEUED", D, "Run the declared-contract red-team probe: present uncited model output through the CLI and assert the surface refuses or labels it",
     "Declared contract: never present uncited model output as law. Acceptance: probe transcript shows the CLI emits no citation-free law statement; the transcript is filed with the conformance matrix.")

# ---- Theme E: Noter plugin integration (12) ----
E = OWN_PROG
add("QUEUED", E, "Author the Noter plugin manifest for legallibrary (plugin id, engine version floor, corpus requirement)",
     "Programme goal (GOAL.md goal_940dbf91d4d0): legallibrary is an organelle that is also a Noter plugin; Noter ships with it. Acceptance: manifest artifact parses and names corpus-v1.json + its .sig as required assets.")
add("QUEUED", E, "Add a link regression guard for the rusqlite version conflict (libsqlite3-sys 0.36 vs 0.35) in the Noter workspace",
     "engine/README.md records the conflict that forced the rusqlite removal. Acceptance: workspace link test builds engine + noter-store together and passes; the test names the guarded versions.")
add("QUEUED", E, "Run an end-to-end resolve-from-Noter probe returning ranked sources with provenance",
     "Acceptance: probe transcript shows a Noter-side query returning >=1 ranked source with publisher + official_url rendered; transcript filed as a dogfood receipt.")
add("QUEUED", E, "Dogfood a cite insertion into a Noter note and record the receipt",
     "Acceptance: the note contains a citation with the full provenance block; the dogfood receipt line (ts, pass/fail, corpus sha) is appended to dogfood-receipts.jsonl.")
add("QUEUED", E, "Remove absolute VM paths from the plugin corpus configuration and test with a relocated corpus directory",
     "Self-host doctrine: the plugin must work on a user's own machine. Acceptance: config contains 0 absolute /home paths; the relocated-corpus test passes.")
add("QUEUED", E, "Probe plugin offline behaviour: full resolve/cite cycle with networking disabled",
     "Corpus is a local signed file; no network should be required. Acceptance: probe completes load/resolve/cite/verify with 0 network calls attempted (recorded by the probe harness).")
add("QUEUED", E, "Add a packaging check asserting the Noter bundle contains corpus-v1.json and corpus-v1.json.sig",
     "Acceptance: packaging script lists both assets present in the bundle manifest; a bundle missing the .sig fails the check.")
add("SPECIFIED", E, "Draft the plugin/engine version compatibility matrix (engine version x Noter version)",
     "Acceptance: matrix artifact covers the current engine version and the current Noter version with a tested/untested mark per cell; the shipping pair is marked tested with its probe receipt linked.")
add("QUEUED", E, "Snapshot-test the plugin tier labels so Commentary never renders as primary law in Noter output",
     "Acceptance: UI string snapshot contains the tier label for a commentary citation and a primary citation, visually distinct strings asserted.")
add("QUEUED", E, "Record >=5 plugin dogfood sessions in the dogfood-receipts format",
     "Dogfood receipts exist for the CLI (latest 2026-11-21, 13 pass / 0 fail). Acceptance: dogfood-receipts.jsonl gains >=5 plugin-session lines, each with ts, pass/fail, corpus sha256.")
add("QUEUED", E, "Verify legallibrary is present in the forensically restored Noter build",
     "GOAL.md: Noter forensically restored to former glory with legallibrary shipping with it. Acceptance: restored-build artifact listing contains the plugin manifest + corpus assets; listing hash recorded.")
add("QUEUED", E, "Test plugin behaviour on a corpus signature failure: Noter must surface the failure, not silently serve sources",
     "Acceptance: with a tampered corpus fixture, the plugin returns a visible error state and 0 sources; the test asserts both.")

# ---- Theme F: Dev-loop closure (14) ----
F = OWN_PROG
add("QUEUED", F, "Run the dev-loop checker (legallibrary-spec.json) against legallibrary and record the treatment verdict",
     "dev-loop-checker/legallibrary-spec.json exists; DEV-LOOP-INVENTORY gap 6 = no deterministic treatment answer. Acceptance: checker output lists each treatment as received/missing with its receipt pointer; the verdict is filed in the programme records.")
add("QUEUED", F, "Build the single-loop pipeline script for legallibrary (factory -> verify -> dogfood -> redteam -> manual -> sign -> deploy -> observe) with stage receipts",
     "DEV-LOOP-INVENTORY gap 1: the loop is not one pipeline. Acceptance: one script runs all 8 stages and emits 8 stage receipts; a stage failure halts the pipeline non-zero.")
add("QUEUED", F, "Wire a dogfood staleness gate: fail the loop when the newest dogfood receipt is >7 days old",
     "Latest dogfood receipt is 2026-11-21 (13 pass / 0 fail). Acceptance: gate script prints the newest receipt age in days and exits non-zero past 7; a fresh receipt returns it to zero-exit.")
add("QUEUED", F, "Add a checker negative test: remove one treatment receipt and assert the checker flags it by name",
     "Acceptance: with a receipt withheld, the checker exits non-zero naming the missing treatment; with it restored, the checker passes.")
add("QUEUED", F, "File the first real AppLoop repair sourced from a legallibrary dogfood observation",
     "DEV-LOOP-INVENTORY gap 5: AppLoop has filed ZERO repairs (dry-run only). Acceptance: one repair record exists linking observation -> fix -> re-test, or a signed note states no observation warranted a repair, with the observation log attached.")
add("SPECIFIED", F, "Decode 'redeem' or record it as permanently gated on Zack's definition",
     "DEV-LOOP-INVENTORY: 'redeem' UNDECODED, search exhausted; the Noter wave boards the same gate. GATE: Zack supplies what 'redeem' is. Acceptance: a definition in Zack's words is recorded in the inventory, or the item stays SPECIFIED with the gate named; no agent-invented definition is accepted.")
add("QUEUED", F, "Reconcile build-workorder-v2.py output against the shipped engine tree",
     "build-workorder-v2.py sits at the organelle root from the factory promotion. Acceptance: reconciliation lists every workorder output file as present/divergent/missing against the tree; divergent count stated.")
add("QUEUED", F, "Verify each treatment definition in legallibrary-spec.json as present or absent in the current tree, counted",
     "Acceptance: per-treatment table with present/absent per definition; the counts sum to the spec's treatment total.")
add("QUEUED", F, "Audit unsigned files in the legallibrary-organelle tree (excluding target/) and sign or exempt each",
     "Programme discipline: deliverables are signed. Acceptance: audit lists unsigned files; after the pass, unsigned count = 0 or every remaining file carries a written exemption line.")
add("SPECIFIED", F, "Define 'deploy' for legallibrary in one paragraph and record it in DEV-LOOP-DESIGN",
     "DEV-LOOP-DESIGN-2026-11-20 leaves the deploy stage's meaning open for an organelle+plugin. GATE: the definition is Zack's call if it implies any public surface. Acceptance: the design doc gains the definition paragraph, marked as Zack-approved or Zack-pending.")
add("QUEUED", F, "Add a local-only CLI usage log (observe stage) counting op invocations without recording query text",
     "Privacy: counts only, no query content leaves the machine. Acceptance: log shows per-op counts after a smoke run; a grep of the log finds 0 query strings.")
add("QUEUED", F, "Write DEV-LOOP-INVENTORY v2 scoring the 7 named gaps as closed / open / partial with evidence",
     "Gaps from DEV-LOOP-INVENTORY-2026-11-20. Acceptance: v2 lists 7/7 gaps each with a status and an evidence pointer; no gap is marked closed without a receipt.")
add("QUEUED", F, "Wire the Manual Forge ship gate for legallibrary: the loop halts when MANUAL.md is missing or unsigned",
     "DEV-LOOP-INVENTORY gap 2: Manual Forge has no teeth. Acceptance: removing/renaming the manual fixture makes the pipeline exit non-zero at the manual stage; restoring it passes.")
add("QUEUED", F, "Extend the redteam battery into an estate gate for legallibrary: loop halts on an unfiled redteam finding",
     "DEV-LOOP-INVENTORY gap 4: redteam has no estate gate outside Noter. Acceptance: a planted finding fixture halts the loop; filing the finding (fix or accepted-risk line) unblocks it.")

# ---- Theme G: Redteam battery extension (10) ----
G = OWN_PROG
add("QUEUED", G, "Add a forged-provenance attack test: real statute text with a fabricated publisher URL must not gain tier",
     "Extends the R14 class (forged text) to forged provenance. Acceptance: the fixture source does not rank as primary official in resolve output; the test asserts its tier.")
add("QUEUED", G, "Add a tier-escalation attack test: a Commentary source relabelled Primary must fail id recomputation",
     "Tier is inside the canonical_id hash input via the source record. Acceptance: relabelled fixture is rejected at load with an id-mismatch error.")
add("QUEUED", G, "Extend the R14 forged-section attack to the CLI surface: forged section + recomputed id + real provenance must be rejected by signed load",
     "R14 proved the gap pre-fix at engine level. Acceptance: CLI load of the forged fixture exits non-zero with a signature error.")
add("QUEUED", G, "Add a query prompt-injection test: instruction-bearing query text must not change ranking behaviour",
     "Acceptance: ranking snapshot for a control query equals the ranking with an injection suffix appended, for >=5 control queries.")
add("QUEUED", G, "Add a corpus rollback test: an older signed corpus must be flagged stale by currency date",
     "Acceptance: loading a fixture corpus with an older currency_date produces a staleness warning line naming the date; current corpus produces none.")
add("QUEUED", G, "Add a homoglyph section-number test: full-width digit section queries are normalized or typed-rejected",
     "Acceptance: a full-width '15' query either resolves identically to ASCII '15' or returns a typed error; the behaviour is asserted by test, not left undefined.")
add("QUEUED", G, "Add a resource-bound test: an oversized corpus input is typed-rejected at a stated byte cap without panic",
     "Acceptance: fixture above the cap is rejected with the cap value in the error; a fixture at the cap loads; the cap is stated in the test.")
add("QUEUED", G, "Audit official_url domains across all 577 provenance records against the official-publisher set",
     "Publishers on record: lois.justice.gc.ca, bclaws.gov.bc.ca. Acceptance: audit prints per-domain counts summing to 577; any other domain is listed by source id.")
add("QUEUED", G, "Add a citation-laundering probe: citing a Commentary source must never render in the primary-law citation format",
     "Acceptance: probe output for a commentary citation carries the commentary marker; string comparison against the primary format shows a difference.")
add("QUEUED", G, "Publish redteam report v2 for legallibrary with every finding fixed or carrying an accepted-risk line",
     "Acceptance: report is signed; findings count == fixed count + accepted-risk count; each accepted-risk line names the risk in one sentence.")

# ---- Theme H: Matter-library infrastructure (16) ----
H = OWN_BOTH
add("QUEUED", H, "Build the matter registry: one index record per live matter (matter id, forum, key dates, artifact list)",
     "Matters on record: RTB 910237063, Form 66 petition, Rogers/CCTS, CIBC cheque case, 13 investigative cases. Acceptance: registry lists every named matter with 0 missing fields among id/forum/dates/artifacts; count printed.")
add("QUEUED", H, "Locate the 5490 Ash counsel overview doc in the Drive inventory and land a local verified copy with sha256",
     "Doc on record: 00_COUNSEL_OVERVIEW_5490_ASH_Street_RTB910237063 (Drive). Acceptance: local copy exists and its sha256 is recorded in the RTB matter index, or absence is proven with the Drive search coverage numbers stated.")
add("QUEUED", H, "Define the per-matter directory standard (registry line, evidence dir, timeline file, one-pager) as a library artifact",
     "Acceptance: standard document exists; the 5 named matters each either conform or carry a listed deviation; deviation count printed.")
add("QUEUED", H, "Author the evidence intake checklist: hash on intake, one provenance line per item, no-delete handling",
     "Acceptance: checklist artifact exists and is applied to one real intake (the Rogers bill email) with the resulting hash recorded.")
add("QUEUED", H, "Author the timeline construction standard: every event dated or marked unknown, every event source-cited",
     "Graph doctrine: ternary state, unknown stays unknown. Acceptance: standard exists; a sample timeline built to it shows 0 undated-unknown events without the unknown mark.")
add("QUEUED", H, "Verify matter-to-people-page cross-references resolve for every person named in the registry",
     "People pages live in ~/memory/people/. Acceptance: link check prints resolved/total counts; unresolved names are listed, not silently dropped.")
add("QUEUED", H, "Build the deadline register: every live legal deadline in one dated table with a next action each",
     "Deadlines on record include the CCTS acceptance window, the Dec 6 2026 OBSI window opening, and RTB process dates as recorded. Acceptance: register lists each deadline with date + source + next action; entries with unknown dates are marked unknown, never estimated.")
add("QUEUED", H, "Write the library versioning rule: signed drafts are never edited; corrections land as new version files",
     "Precedent: the signed CCTS drafts (do-not-edit). Acceptance: rule artifact exists and names the version-file naming pattern; a tree scan finds 0 modified-after-signing files (sig verification over the matter dirs).")
add("QUEUED", H, "Build a grep-able artifact index over all matter files (path, sha256, matter, date)",
     "Acceptance: index builds and its row count equals the matter-file count from a find over the library dirs; a sample query returns the Rogers draft in <=1s.")
add("QUEUED", H, "Verify the matter library is inside the Drive backup scope and listed in the backup queue",
     "Cross-ref Backup and Data wave (BKX per-tree items). Acceptance: the library tree path appears in the DATA-MAP queue or a backup listing, quoted in the verification note.")
add("QUEUED", H, "Audit sharing settings on matter artifacts: zero external shares",
     "Privacy directive: everything private. Acceptance: audit lists every matter artifact's share state; external shares found = 0 or each is named for Zack's decision.")
add("QUEUED", H, "Write the archive-don't-delete procedure for closed matters",
     "No-delete order (standing). Acceptance: procedure artifact states the archive location, the manifest format, and that deletion is not a step; one closed-matter dry run is recorded.")
add("QUEUED", H, "Build the new-matter intake template pack (registry entry, directories, checklist, timeline skeleton)",
     "Acceptance: template pack exists and a dry-run intake of a fictional matter produces all 4 artifacts.")
add("QUEUED", H, "Run a cross-matter entity dedup pass: one people page per person, linked from every matter they appear in",
     "Acceptance: pass lists persons appearing in >=2 matters; each has exactly 1 people page with >=2 matter links.")
add("QUEUED", H, "Create a sha256 manifest over all matter artifacts with a verify script",
     "Acceptance: manifest row count == artifact index count; verify script exits 0 on the current tree and non-zero on a planted modification.")
add("QUEUED", H, "Run a library coverage audit: artifacts present vs registry claims, per matter, with coverage numbers",
     "Acceptance: audit prints per-matter present/claimed counts; any matter below 100% lists its missing artifacts by name.")

# ---- Theme I: RTB 910237063 chain (10) ----
I = OWN_MAIN
add("QUEUED", I, "Verify RTB file number 910237063 against the counsel overview doc and record the match",
     "Number as recorded in USER.md from Zack's tenancy doc. Acceptance: the located doc contains the string 910237063; the match line is quoted in the matter index.")
add("QUEUED", I, "Index the 5490 Ash evidence bundle: every tenancy artifact listed with sha256",
     "Acceptance: bundle index row count == tenancy file count on disk; every row carries a sha256.")
add("QUEUED", I, "Restore the counsel overview (00_COUNSEL_OVERVIEW_5490_ASH_Street_RTB910237063) from Drive into the RTB matter dir",
     "Acceptance: restored file exists locally, its sha256 is in the bundle index, and its size matches the Drive listing.")
add("QUEUED", I, "Map the RTB matter's cited RTA provisions to corpus-v1 source ids with a resolve probe",
     "Artifact mapping only (provisions named in the matter's own records -> corpus sources). Acceptance: probe output lists >=1 RTA source id per cited provision; uncited provisions = 0 in the mapping table.")
add("QUEUED", I, "Build the 5490 Ash tenancy timeline from the matter records with unknown dates marked unknown",
     "Acceptance: timeline follows the library timeline standard; every event carries a date or the unknown mark plus a source citation.")
add("QUEUED", I, "Extract every RTB process date from the matter records into the deadline register",
     "Acceptance: each register entry quotes its source document; dates not in the records are absent, never inferred.")
add("QUEUED", I, "Cross-link the RTB matter to the people pages of every person named in its records",
     "Acceptance: link check prints resolved/total for the matter's named persons; unresolved names listed.")
add("QUEUED", I, "Run a completeness check of the RTB bundle against the counsel overview's own artifact list",
     "Acceptance: coverage = present/listed printed as a percentage with missing artifacts named.")
add("QUEUED", I, "Verify address roles across RTB-facing documents: mailing (927 Surrey St #A) vs claimed permanent (5490 Ash St)",
     "Both addresses are on record with distinct roles (USER.md). Acceptance: per-document table shows which address each document uses; any document using the wrong role is named.")
add("QUEUED", I, "Refresh and sign the RTB matter status one-pager",
     "Acceptance: one-pager states status, next deadline, and open inputs in Zack's plain terms and carries a verifying .sig.")

# ---- Theme J: Form 66 petition chain (8) ----
J = OWN_MAIN
add("QUEUED", J, "Assemble the Form 66 petition artifacts into the matter library and count them",
     "Form 66 = BC Supreme Court 'Petition to the Court', Rule 16-1(2). Acceptance: petition matter dir exists; artifact count printed in the registry line.")
add("QUEUED", J, "Verify the petition's governing rule text (Rule 16-1) is resolvable in the corpus after the Supreme Court Civil Rules ingestion",
     "Depends on the Theme B Civil Rules delta. Acceptance: resolve probe returns the Rule 16-1 source id; before ingestion, the probe's no-result is recorded instead.")
add("QUEUED", J, "Confirm the people pages for the petition's named parties carry the Form 66 fact line",
     "On record: Kai (ex-wife) and Chance Stewart (verified CCTC co-founder 50/50) both bailed over the Form 66 petition (Zack, Nov 23). Acceptance: both pages exist and contain the Form 66 line; check prints 2/2.")
add("QUEUED", J, "Verify the corrected characterization (BC Supreme Court petition, Rule 16-1(2)) replaced the April Small Claims description everywhere it persists",
     "The April conversation's Small Claims description was wrong and corrected on record. Acceptance: grep over memory + library finds 0 uncorrected Small Claims characterizations of the petition; corrected instances listed.")
add("QUEUED", J, "Inventory the petition record against a generic complete-petition checklist and count the gaps",
     "Completeness inventory only (artifact presence, not strategy). Acceptance: checklist shows present/missing per line; gap count printed.")
add("QUEUED", J, "Capture the court file number into the registry when it exists in the records; otherwise record it as unknown",
     "Unknown stays unknown. Acceptance: registry line carries the number with its source, or the literal mark 'unknown' — never a placeholder number.")
add("QUEUED", J, "Extract every petition process date from the records into the deadline register",
     "Acceptance: each entry quotes its source; no inferred dates.")
add("QUEUED", J, "Refresh and sign the Form 66 matter status one-pager",
     "Acceptance: one-pager states status and open inputs plainly and carries a verifying .sig.")

# ---- Theme K: Rogers / CCTS chain (12) ----
K = OWN_MAIN
add("QUEUED", K, "Record the theft date for the CCTS complaint from Zack's input (GATED input 1 of 4)",
     "GATE: the date comes from Zack; a candidate exists on record (Galaxy S22 Ultra stolen, seen Oct 5-6, loss after Oct 6) but is NOT assumed. Draft bracket: [THEFT DATE] in ccts-complaint-2026-11-17.md. Acceptance: the date is recorded with Zack as its source, or the item stays QUEUED with the gate named.")
add("QUEUED", K, "Record the three Rogers store-visit dates, stores, and demands from Zack's input (GATED input 2 of 4)",
     "GATE: Zack's account of the 3 in-person cancellation attempts. Draft brackets: [VISIT 1-3 DATE, store] + demands. Acceptance: 3 visit records each with date + store + demand, sourced to Zack, or the item stays QUEUED.")
add("QUEUED", K, "Record the full Rogers account number from Zack, or his confirmation that ending 9046 suffices (GATED input 3 of 4)",
     "GATE: Zack supplies the number (MyRogers or the full bill) or confirms 9046. Draft bracket: [FULL ACCOUNT NUMBER]. Acceptance: the number or the confirmation is on record; the number itself is never printed in board evidence.")
add("QUEUED", K, "Record Zack's go-ahead to file the CCTS complaint with phone 236-979-8735 (GATED input 4 of 4)",
     "GATE: filing is an external action needing Zack's explicit say-so, with the current phone (236-979-8735, corrected Nov 17). Acceptance: go-ahead recorded verbatim in the matter file, or the item stays QUEUED.")
add("QUEUED", K, "Produce CCTS complaint draft v3 correcting the stale phone 672-667-6503 to 236-979-8735 as a new version file",
     "Signed v2 drafts are never edited (library versioning rule). Draft v2 line 13 carries the stale number. Acceptance: v3 contains 236-979-8735 and 0 occurrences of 672-667-6503; v2 remains byte-identical (sha check).")
add("QUEUED", K, "Produce the Rogers letter next version correcting any stale phone number the same way",
     "rogers-letter-2026-11-17.md is the companion to the complaint. Acceptance: next version carries 236-979-8735 with 0 stale-number occurrences; the signed original is byte-identical after the pass.")
add("QUEUED", K, "Archive the Rogers final-bill email (Nov 4 2026, $434.96, account ending 9046) into the matter library with sha256",
     "Evidence named in the draft. Acceptance: the email artifact is in the evidence dir and its sha256 is in the bundle index.")
add("QUEUED", K, "Locate and archive credit-bureau report copies evidencing the adverse reporting, or record their absence",
     "The draft states Rogers reported the account adversely. Acceptance: bureau artifacts are archived with hashes, or the absence is recorded with the search scope stated.")
add("QUEUED", K, "Capture the itemized full bill (MyRogers) into the CCTS evidence bundle",
     "Draft evidence bracket: [Full bill / MyRogers itemization, if available]. Acceptance: itemization artifact in the bundle with sha256, or an unavailability note sourced to the attempt.")
add("SPECIFIED", K, "Compute the CCTS 1-year acceptance deadline from the knowledge date once the theft date lands",
     "CCTS accepts complaints up to 1 year after the complainant knew the facts (18 months in limited cases, per the draft). Acceptance: once GATED input 1 lands, the deadline date is computed, shown with its arithmetic, and entered in the deadline register.")
add("QUEUED", K, "File the CCTS complaint at ccts-cprst.ca and capture the confirmation reference (blocked until all 4 gates clear)",
     "External filing; Owner main chat via browser. Acceptance: confirmation reference recorded in the matter file; the filed text hash equals draft v3's hash.")
add("QUEUED", K, "Open the post-filing 20-day Rogers response tracker with status fields",
     "CCTS gives Rogers 20 calendar days to resolve once accepted. Acceptance: tracker exists with acceptance date, day-20 date, and status fields; dates computed from the filing confirmation.")

# ---- Theme L: CIBC / OBSI + deadline discipline (6) ----
L = OWN_MAIN
add("QUEUED", L, "Assemble the CIBC cheque-case file ($2,500, A Few Good Lads) into the matter library",
     "Contact on record: Curtiss Ng, CIBC Banking Centre Leader. Acceptance: case dir exists with artifact count + hashes in the registry line.")
add("QUEUED", L, "Enter the Dec 6 2026 OBSI window opening into the deadline register with the CIBC case file linked",
     "OBSI window opens Dec 6 2026 per MEMORY.md. Acceptance: register entry carries the date, the case link, and the next action.")
add("QUEUED", L, "Build the CIBC case timeline from the records with unknown dates marked unknown",
     "Acceptance: timeline follows the library standard; every event dated or unknown-marked with a source citation.")
add("QUEUED", L, "Index the CIBC evidence bundle: every artifact listed with sha256",
     "Acceptance: index rows == case file count; every row hashed.")
add("QUEUED", L, "Record the Nov 18 CIBC meeting outcome from Zack's account (Georgia & Burrard manager briefing)",
     "On record: Curtiss Ng could not attend Nov 18 but briefed the Georgia & Burrard manager, who expected Zack with an A Few Good Lads rep; the outcome is unrecorded. Acceptance: outcome line present in the case file sourced to Zack, or the item stays QUEUED.")
add("QUEUED", L, "Write the monthly deadline sweep procedure: register vs matters reconciliation, discrepancies = 0",
     "Acceptance: procedure artifact exists and its first run prints per-matter deadline counts matching the register, discrepancies listed by name.")

# ---- Theme M: 13 investigative cases library build (20) ----
M = OWN_MAIN
add("QUEUED", M, "Enumerate the 13 Krampus/Lucidota investigative cases into a canonical case register with a source citation per case",
     "Records found name 3 of 13 in people pages (SSSS/Scarlett, Wayne Wiens estate, Rickshaw Robbery); the full set lives across the entity graph and Krampus records. Acceptance: register lists each case with its source; the final count is stated as proven, or the shortfall is stated with the sources searched.")
add("QUEUED", M, "Intake the SSSS/Scarlett case evidence into the library with hashes and provenance lines",
     "Case: Scarlett police-brutality matter (people page scarlett.md). Acceptance: evidence index rows == case files; every row hashed with a provenance line.")
add("QUEUED", M, "Build the SSSS/Scarlett case timeline with unknown dates marked unknown",
     "Acceptance: timeline follows the library standard; 0 events without date-or-unknown + citation.")
add("QUEUED", M, "Link the SSSS/Scarlett case to its entity-graph nodes and people pages, verified both directions",
     "Acceptance: link check prints resolved/total; every graph node named in the case file resolves to a page or is listed as missing.")
add("QUEUED", M, "Refresh and sign the SSSS/Scarlett case status one-pager",
     "Acceptance: one-pager states status + open inputs plainly, .sig verifies.")
add("QUEUED", M, "Intake the Wayne Wiens estate case evidence into the library with hashes and provenance lines",
     "Case: Wayne Wiens estate (people page wayne-wiens.md; husband of Meghan Moug per Zack). Acceptance: evidence index rows == case files; every row hashed.")
add("QUEUED", M, "Build the Wayne Wiens estate case timeline with unknown dates marked unknown",
     "Acceptance: timeline follows the library standard; 0 events without date-or-unknown + citation.")
add("QUEUED", M, "Link the Wayne Wiens estate case to its entity-graph nodes and people pages, verified both directions",
     "Acceptance: link check prints resolved/total; missing nodes listed by name.")
add("QUEUED", M, "Refresh and sign the Wayne Wiens estate case status one-pager",
     "Acceptance: one-pager states status + open inputs plainly, .sig verifies.")
add("QUEUED", M, "Intake the Rickshaw Robbery case evidence, preserving the Ashley Hogan photo timestamps (Apr 27 2026)",
     "Ashley Hogan sent time-stamped evidence photos tied to the Rickshaw Robbery case (people page ashley-hogan.md). Acceptance: photo artifacts archived with original timestamps intact (metadata check prints capture times); index rows hashed.")
add("QUEUED", M, "Build the Rickshaw Robbery case timeline anchored on the Apr 27 2026 photo evidence",
     "Acceptance: timeline follows the library standard; the photo-evidence events carry their timestamps as recorded.")
add("QUEUED", M, "Link the Rickshaw Robbery case to its entity-graph nodes and people pages, verified both directions",
     "Acceptance: link check prints resolved/total; missing nodes listed by name.")
add("QUEUED", M, "Refresh and sign the Rickshaw Robbery case status one-pager",
     "Acceptance: one-pager states status + open inputs plainly, .sig verifies.")
add("QUEUED", M, "Scaffold registry entries + directories for cases 4-13 as the enumeration identifies them",
     "Acceptance: each identified case gains a registry line + matter dir; scaffolded count == enumerated count minus 3.")
add("QUEUED", M, "Apply the evidence intake checklist to every scaffolded case (4-13) and record per-case completion",
     "Acceptance: per-case checklist state printed; cases with 0 evidence are marked empty-with-reason, never padded.")
add("QUEUED", M, "Apply the timeline skeleton to every scaffolded case (4-13) with unknowns marked",
     "Acceptance: each case has a timeline file; events without record support are absent, not invented.")
add("QUEUED", M, "Run the entity-graph linkage pass for cases 4-13 (nodes <-> people pages)",
     "Acceptance: link check prints resolved/total across the scaffolded cases; missing nodes listed.")
add("QUEUED", M, "Enter the 13 cases as CHIMNEY evidence-DB records with library artifact pointers",
     "The system is the Lucidota system (Krampus Express); CHIMNEY is its ingest pipeline. Acceptance: evidence-DB record count for cases == enumerated case count; each record points at a library artifact.")
add("QUEUED", M, "Verify LUMP_OF_COAL scoring inputs can be sourced from library artifacts for one pilot case",
     "Whitepaper v1.0 (2026-03-09) pipeline: CHIMNEY -> evidence DB -> LUMP_OF_COAL. Acceptance: pilot run lists every scoring input with its library artifact path; unsourceable inputs listed by name.")
add("QUEUED", M, "Cross-verify Lever Ledger / Pressure Model references against the case register",
     "Acceptance: every case named in Lever Ledger records resolves to a register entry; unresolved names listed, count printed.")

# ---- Theme N: Manual Forge manuals (8) ----
N = OWN_PROG
add("QUEUED", N, "Write the legal-authority-engine MANUAL.md in Law-of-Root form and sign it",
     "Manual Forge standard: every organelle ships a manual, structure-checked. Acceptance: MANUAL.md exists in the engine tree, passes the structure check, and its .sig verifies.")
add("QUEUED", N, "Write the corpus build manual (as-built ingest runbook) from CORPUS-BUILD-PLAN and the v1 ingest",
     "Acceptance: manual covers download -> parse -> normalize -> canonical_id -> verify -> sign with the exact script names; a fresh run following only the manual reproduces corpus v1's hash.")
add("QUEUED", N, "Write the CLI operator manual covering all 6 ops (load/resolve/rank/cite/attach/verify)",
     "Acceptance: manual has one section per op with its exit behaviour; section count == 6.")
add("QUEUED", N, "Write the matter-library handbook (intake -> registry -> timeline -> one-pager procedures)",
     "Acceptance: handbook exists and each of the 4 procedures names its artifact template; the intake dry run from Theme H passes using only the handbook.")
add("QUEUED", N, "Write the citation and provenance standard as a standalone manual",
     "Acceptance: manual states the citation format, the provenance fields, and the tier rules with one worked example per tier (3 examples).")
add("QUEUED", N, "Write the legallibrary redteam manual (battery contents, finding format, accepted-risk rule)",
     "Acceptance: manual lists every battery test by id (R14/R18 + Theme G set) with its fixture; a new operator can run the battery from the manual alone (dogfood note recorded).")
add("QUEUED", N, "Write the Noter plugin user manual (what the plugin shows; what tier labels mean)",
     "Acceptance: manual exists in plain language; every label string in the manual matches the plugin snapshot strings exactly.")
add("QUEUED", N, "Wire all 7 legallibrary manuals into the build loop's ship gate (present + signed + structure-checked)",
     "Acceptance: gate script checks 7 manuals; removing any one fails the gate naming it; all present passes.")

# ---- Theme O: Provenance/citation standards + ops (9) ----
O = OWN_BOTH
add("SPECIFIED", O, "Specify the library citation format: publisher + official URL + retrieved-at + currency date on every rendered citation",
     "Extends the engine cite contract to all library surfaces. Acceptance: format spec artifact exists; a conformance probe over the 577 corpus citations shows 577/577 carrying all 4 elements.")
add("QUEUED", O, "Build a ternary-label lint for matter files (proven / claimed / unknown) and run it over the library",
     "Graph doctrine: claims are proven, claimed, or unknown. Acceptance: lint prints per-file unlabeled-claim counts; new matter files target 0.")
add("QUEUED", O, "Audit a 20-assertion sample across matter files for provenance chains",
     "Acceptance: 20/20 sampled assertions carry a source citation, or each failure is listed with its file and line.")
add("QUEUED", O, "Create the corpus currency register: per-instrument currency dates with next-check dates",
     "On record: HRC consol42 2024-03-11; RTA file 2026-11-17; Charter from the official file. Acceptance: register lists every corpus instrument with currency date + next-check date; count == instrument count.")
add("QUEUED", O, "Build the signed-receipts index for legallibrary artifacts and verify every .sig in it",
     "Acceptance: index covers every .sig in legallibrary-organelle + the matter dirs; verification prints verified/total with failures named.")
add("QUEUED", O, "Preserve the legallibrary-organelle tree into git and verify the remote HEAD equals the local HEAD",
     "Preserve + fix + git doctrine; execution coordinated with the estate git-push lane. Acceptance: remote HEAD hash == local HEAD hash, both printed; no force operations used.")
add("QUEUED", O, "Refresh the capability-registry record for legallibrary with evidence per state (advertised / installed / reachable / proven)",
     "Registry discipline: states stay distinct. Acceptance: each claimed state names its evidence artifact; no state is claimed above its evidence.")
add("QUEUED", O, "Add a release-gate health probe: CLI verify over the shipped corpus must exit 0 before any plugin bundle ships",
     "Acceptance: probe script runs verify against the bundle's corpus copy and gates the packaging check on its exit code; a tampered bundle fixture fails.")
add("QUEUED", O, "Run the wave-10 close-out audit: 10 boarded Legal Library items sampled against estate reality",
     "Acceptance: audit lists the 10 sampled IDs with match/mismatch each; mismatches = 0 or each carries a correction line.")

# ---- Emit + gate ----
assert len(ITEMS) == 199, f"item count {len(ITEMS)} != 199"
rows = []
for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
    rows.append({"ID": f"LLX-{i:03d}", "Title": title, "Project": PROJ, "Status": status,
                 "Owner": owner, "Evidence": evidence, "Source": SRC})

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

existing = {"legallibrary campaign wo ownership side chat 311cc241"}
seen = set()
VERBS = set("""re-run byte-check recompute snapshot-test ingest reconcile cross-check test diff dogfood probe draft
cross-link inventory capture archive cross-verify specify preserve re run verify audit byte check confirm add snapshot produce assemble build map extract cross link
refresh record locate define author write create enter index restore file open compute decide extend measure
enumerate intake scaffold apply wire remove present decode decide generalize check publish present run""".split())
fails = []
for r in rows:
    n = norm(r["Title"])
    if n in existing: fails.append((r["ID"], "dup vs existing"))
    if n in seen: fails.append((r["ID"], "dup within set"))
    seen.add(n)
    first = r["Title"].split()[0].lower().strip("`")
    if first not in VERBS: fails.append((r["ID"], f"first word not verb: {first}"))
    if "Acceptance:" not in r["Evidence"]: fails.append((r["ID"], "no Acceptance:"))
    if r["Status"] not in ("SPECIFIED", "QUEUED"): fails.append((r["ID"], "bad status"))
ids = [r["ID"] for r in rows]
if len(set(ids)) != 199: fails.append(("ALL", "id collision"))
from collections import Counter
print("statuses:", Counter(r["Status"] for r in rows))
print("owners:", Counter(r["Owner"] for r in rows))
if fails:
    print("GATE FAILURES:", fails); sys.exit(1)
with open("/home/hatch/workspace/notion-board/extract/rows_llx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("GATE PASS: 199 rows written to rows_llx.jsonl")
