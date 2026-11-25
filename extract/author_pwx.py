#!/usr/bin/env python3
"""Author PWX expansion rows for Park Send Wreck (wave 22). Deterministic gate included."""
import json, re, sys

OWNER = "Park Send Wreck track (main chat)"
OWNER_FAM = "recovery chat a9484 / main chat (see REGISTER)"
SRC = "Expansion Wave 22"
items = []  # (title, status, evidence, owner)

def add(title, evidence, status="QUEUED", owner=OWNER):
    items.append((title, status, evidence, owner))

# ---------- Theme A — record & referent integrity (12) ----------
add("Record the three-referent verdict for the Park Send Wreck board: original codebase, reconstruction tree, PALANTOUR family",
    "Sources: ledger seq 265 (original's proven hashes), ~/workspace/park-send-wreck/PRESERVATION.md (reconstruction status), full-send REGISTER WO-10 (PALANTOUR family). Acceptance: the verdict file names each referent with its evidence source and epistemic label; no item in this set cites one referent's evidence for another.",
    "SPECIFIED")
add("Compile the name-tangle register: Park Send Wreck, Parks End Wreck, PARK.SEND.WRECK, ParkSendWreck, parkwreck-*, pw-*",
    "Variants traced to: board project name; the Aug 24 2026 ChatGPT chat title 'Recreate Parks End Wreck'; recovery dossier §PARK.SEND.WRECK; ledger 265's original crate names parkwreck-domain/grid/organelles/plugin; the reconstruction's pw-* crates. Acceptance: every variant carries a named source; the register normalises nothing silently.",
    "SPECIFIED")
add("Verify the board's two baseline rows against their sources: WO-10 against the REGISTER, NB-PARK-SEND-WRECK against the live page",
    "REGISTER.md line 33 (WO-10 text) and the fetched WO page 42198a9c-4d31-8104-8599-d7ae3dfd8f9d (PSW-001..010). Acceptance: both rows' ID, Status and Evidence match their source text, or each discrepancy is listed in the wave record.")
add("Freeze the PSW-001..010 tranche text from the work-order page as this set's decomposition seed",
    "Page fetched live 2026-11-23 (last edited 2026-11-23T17:50Z). Acceptance: the frozen copy's sha256 is recorded in the wave record and the tranche count is 10; Theme I items cite the frozen text, not a re-fetch.")
add("Adopt the PSW-CANON evidence ranking (HARNESS > USER > DOCS) as this board's claim standard",
    "docs/PSW-CANON.md (psw-18): harness output outranks Zack's records, which outrank docs; labels PROVEN / RECONSTRUCTION / DESIGNED / UNKNOWN are mandatory. Acceptance: the standard is recorded in the wave record and every PWX evidence text is checkable against one of the three sources.",
    "SPECIFIED")
add("Audit every factual claim in the wave-22 record against its cited source before the record is signed",
    "Sources: ledger 255/265, dossier §PARK.SEND.WRECK, PSW-CANON, AUDIT-APPLICATION.md, family.json, WHAT-IT-IS.md, PUSH-2026-11-23.md. Acceptance: a claim-by-claim table exists; any claim without a source is struck or relabelled UNKNOWN.")
add("Compile the filing evidence for WO-10's placement under Park Send Wreck: REGISTER assignment versus board import",
    "WO-10's row (Project 'Park Send Wreck', Source full-send/REGISTER.md) against REGISTER.md's own project framing. Acceptance: the evidence file quotes both records verbatim; a mismatch is preserved as a fork, never edited away on either side.")
add("Inventory every estate document naming Park Send Wreck or PARK.SEND.WRECK with path and line",
    "Known carriers: recovery dossier (ledger 255), PSW-CANON, cross-ai-report partials, PUSH-2026-11-23.md, EXPANSION-C2.md Theme L. Acceptance: the inventory states its grep patterns and coverage (workspace-wide); each hit lists path + line number.")
add("Record the Scout naming provenance for PALANTOUR from the people page and WHAT-IT-IS",
    "~/memory/people/scout.md + full-send/projects/palantour/WHAT-IT-IS.md §1 ('Pal on Tour', the pal going on tour, inverse of Palantir). Acceptance: the provenance record quotes both sources; no etymology beyond them is asserted.")
add("Verify the signatures on WO-10's three deliverables: SEEK-REPORT, ORGANELLE-MAP, PACK-RECOVERY",
    "full-send/projects/palantour/*.md.sig (signed 3b22f3d4…/5347a185…/3da381ae… per REGISTER). Acceptance: pl wsign verify returns OK for 3/3, or each failure is named with its file.")
add("Freeze family.json's recorded seal as the baseline for all wave-22 family items",
    "palantour-index seals family.json with pt-core Blake2b-256: 66c5af7ac2348d7554f41f04b53d67018c60fd193345f5002ebeb7184be2ff9d (WHAT-IT-IS). Acceptance: the on-disk family.json hash is compared to the seal claim; match recorded, or the drift is itemised before any family item proceeds.")
add("Open the board's open-questions register: canonical tree home, Kotlin and WebView existence, byte recovery, gate wiring",
    "Seeded from PSW-002, PSW-001, Theme B and the pt-oracle record. Acceptance: the register lists at least 6 questions, each with its owning PWX theme; no question is answered inside the register itself.",
    "SPECIFIED")

# ---------- Theme B — original-byte recovery hunt (16) ----------
add("Hunt the original source ZIP (sha256 a2d0524d…) across Drive by name field",
    "Target: ParkSendWreck_FULL_SOURCE_20260816T202218Z.zip, sha256 a2d0524d4dd22e19624fbfac3781505407f21d80abc716d8e322f7647d02b4bb (ledger 265). Acceptance: the Drive name-field pass states its coverage count; any candidate is byte-verified by sha256, and an absence verdict names only the surfaces actually searched.")
add("Hunt the original source ZIP across the workspace by content hash",
    "Same target hash (ledger 265). Acceptance: a sha256 pass over workspace archive files states how many files were hashed; a hit flips the byte-proof protocol (PWX-025), a miss is recorded with the count.")
add("Hunt the proven APK (sha256 a8c0aa02…) across Drive and the workspace",
    "Target sha256 a8c0aa026df270031a9427531a45cd222f3b218d7189c029f56b9d0eee7ff5a3 (ledger 265). Acceptance: per-surface coverage counts are stated; any candidate is byte-matched before the word 'recovered' is used.")
add("Hunt the proven Linux binary (sha256 0f024fe3…) across Drive and the workspace",
    "Target sha256 0f024fe398f5243e64f42fab00240bd94848046262e002ee12463624add07182 (ledger 265). Acceptance: per-surface coverage counts stated; byte-match required for any recovery claim.")
add("Probe every estate git repository for the proven HEAD object 4542dfd9",
    "Target commit 4542dfd937a0697f01b8ef70834aaf5e91b545f8 (ledger 265). Acceptance: git cat-file probes state the number of repositories probed; found/not-found is recorded per repository, not in aggregate.")
add("Hunt the branch feat/workbench-ontological-execution in every estate repository and on GitHub",
    "Branch name proven by ledger 265. Acceptance: local branch listings plus the mfspxz remote listing are both covered; the verdict names where the branch survives, if anywhere.")
add("Recover the research dossier PARKSENDWRECK_RTS_GIS_INTERACTION_DEEP_RESEARCH_20260822.md by name-field search",
    "Named in ledger 265 (Aug 22 2026). Surfaces: Drive name field, workspace find, hypertimeline FTS. Acceptance: a located copy is hashed and its path recorded; an absence verdict carries per-surface coverage.")
add("Hunt remnants of the original workspace path /home/mfspx/LUCIDOTA/S_H_A_M_B_A_L_A in restored and archive trees",
    "The original workspace path is recorded in ledger 265. Acceptance: find results are recorded per tree searched (restored/, drive-archive trees, .scratch/); a remnant's contents are inventoried before anything is moved.")
add("Extract the Aug 24 ChatGPT chat's ParkSendWreck record into a PSW-side provenance file",
    "The chat was read in full (ledger 265): ZIP/APK/binary hashes, HEAD, branch, crate names, SEL-BOX-ADD, the Aug 22 dossier name. Acceptance: every extracted value is cross-checked against ledger 265's detail; mismatches are named. The chat's own excavation remains owned by CAX-026 — this item extracts provenance only.")
add("Reconcile ledger 265's detail against PSW-CANON's USER-source summary, field by field",
    "PSW-CANON cites 'ledger seq 265 (proven hashes, branch, crate names, SEL-BOX-ADD name)'. Acceptance: a field-by-field table covers ZIP hash, HEAD, APK hash, binary hash, branch, crate names and the failure name; disagreements are listed, not harmonised.")
add("Hunt parkwreck-* crate sources (domain, grid, organelles, plugin) outside the reconstruction tree",
    "Original crate names proven by ledger 265; the reconstruction carries them as pw-*. Acceptance: filename and content searches state their coverage; any located original copy is hashed and preserved before analysis.")
add("Register the 974 MB GIS archive (sha 4cd37b13…) as a candidate carrier in the recovery-hunt log",
    "The archive is recorded in the Cross-AI pass-1 extraction of the 'Audit Park Send Wreck' conversation; its extraction and verdict are owned by CAX-018. Acceptance: the hunt log names the archive, its recorded sha prefix and its CAX-018 pointer; this board claims no verdict on it.",
    "SPECIFIED")
add("Specify the byte-proof protocol: what a candidate artifact must match before the reconstruction registry may flip",
    "PSW-CANON audit step 5: psw-reconstruction must report RECONSTRUCTION (never BYTE_PROVEN) until a found artifact's SHA-256 matches a proven hash. Acceptance: the protocol names all three proven hashes plus HEAD 4542dfd9 and states the flip procedure; it is recorded as a SPECIFIED design, not executed.",
    "SPECIFIED")
add("Record the recovery-hunt verdict per artifact: ZIP, APK, binary, HEAD, research dossier",
    "Verdicts derive from PWX-013..023 and PWX-019..021. Acceptance: 5 verdicts, each either PROVEN-found with a byte match or UNKNOWN with the searched coverage stated; the word 'lost' is used only with the coverage arithmetic attached.")
add("Preserve any located original artifact to git and Drive with hash receipts before any analysis",
    "Preservation-first rule (estate standing order). Acceptance: for each located artifact, a receipt names its sha256 and both preservation locations; analysis items may not start before the receipt exists.")
add("Run the ZIP name-field hunt against the 50-Archives subtree (59,704 items, no ingest record)",
    "The subtree is the estate's largest unsearched reservoir (Krampus wave 13, Theme A). Acceptance: the name-field pass states the item count actually scanned for the ZIP filename and its variants; cross-referenced to the KPX band, not duplicated with it.")

# ---------- Theme C — reconstruction-tree preservation & verification (16) ----------
add("Verify the reconstruction tree's preservation claim: the 2026-10-09 commit made no code modifications",
    "PRESERVATION.md: preservation placed the tree under version control 2026-10-09 (ledger 1404/1412) with NO code modifications. Acceptance: git log shows the preservation commit and its diff stat; any code change inside it is named.")
add("Verify the push landing of the reconstruction tree: local HEAD e2bc0855 against the GitHub remote",
    "Remote: mfspxz/lucidota-park-send-wreck. Acceptance: the remote HEAD is read back (GitHub MCP list_commits or equivalent); equal to e2bc08551caa1036429e0424fe9c6cb6ab55b2ed, or the unpushed commits are listed by hash.")
add("Reconcile the push lane's recorded commit 4dc97b3a against the reconstruction tree's history",
    "PUSH-2026-11-23.md records park-send-wreck pushed at 4dc97b3a. Acceptance: 4dc97b3a is located in the tree's history (ancestor of HEAD) or the discrepancy is recorded with both hashes.")
add("Build the reconstruction workspace at HEAD and record the result per crate",
    "cargo build --workspace in ~/workspace/park-send-wreck (-j 1, RAM gate applies). Acceptance: build exit status recorded; failures are listed per crate, never summarised as 'mostly builds'.")
add("Re-run the reconstruction workspace test suite and reconcile against the recorded 167/167",
    "AUDIT-APPLICATION.md records 167/167 at the recorded 2026-10-07 commit; HEAD has since advanced (GO-50 F5 fix at e2bc0855). Acceptance: a per-crate counts table from the fresh run; the total is reconciled to 167 with every difference itemised.")
add("Census the reconstruction tree's crates against PRESERVATION.md's '19 crates under crates/'",
    "crates/ as found: psw-* ×13 (archive, arts-crafts, cockpit, court, forge, lab, observatory, parity, pipeline, quarantine, reconstruction, redteam, workbench) + pw-* ×6 (domain, grid, host, manifest, organelles, plugin). Acceptance: the on-disk count is stated and matched to 19, or the discrepancy is named.")
add("Verify no build artifacts are tracked in the reconstruction tree",
    "PRESERVATION.md: target/ excluded via .gitignore. Acceptance: git ls-files shows 0 paths under target/; any tracked artifact is listed.")
add("Verify every signature file inside the reconstruction tree",
    "The tree carries .sig files on its docs and receipts. Acceptance: each .sig is verified with pl wsign; the count verified and any failure are recorded by path.")
add("Record the reconstruction tree's Drive-backup class from the DATA-MAP census",
    "DATA-MAP-2026-11-23.md classes: GIT-REMOTE / IN-DRIVE / IN-R2 / ONLY-HERE. Acceptance: the tree's class is named from the census; if ONLY-HERE, the gap is carried into the wave record as a preservation risk.")
add("Re-verify the codon-migration commit (ck→qk, ct→qt, pg→qp) against the organelle registry at HEAD",
    "Git history: 'organelle-migration: park-send-wreck codons ck->qk ct->qt pg->qp (collisions, earlier commits win)'. Acceptance: the registry at HEAD shows 0 live codon collisions; the migrated pairs are listed with their current codons.")
add("Audit the reconstruction crates for label drift: DESIGNED behaviour documented as RECONSTRUCTION",
    "PSW-CANON: subsystem semantics (court thresholds, quarantine signals, forge framing) are DESIGNED, not recovered. Acceptance: a per-crate label table is built from lib.rs headers and docs; each mislabel found is listed with its location.")
add("Verify pw-grid's SEL-BOX-ADD documentation against ledger 265's named failure",
    "pw-grid/src/lib.rs documents SEL-BOX-ADD from Zack's pasted records (name only; original semantics UNVERIFIED). Acceptance: the failure name and described semantics are quoted from both sources; any divergence is recorded.")
add("Re-run the GO-50 Phase 1 (F5) fix's affected tests at HEAD",
    "HEAD commit e2bc0855: 'GO-50 Phase 1 (F5): repair stale CallOk test access in Tier A organelle tests'. Acceptance: the F5-affected Tier A tests are run and their pass count stated; a failure reopens the fix as a defect item.")
add("Inventory receipts/ against its own numbering: org-001, org-002, psw-001..psw-18",
    "receipts/ as found holds org-001.json, org-002.json and a partial psw-* sequence. Acceptance: a present/missing table covers psw-001..psw-18 by number; gaps are named, never backfilled silently.")
add("Verify receipts/PROVENANCE.md's honestly-unsigned status is still accurate",
    "AUDIT-APPLICATION R-8: receipts/PROVENANCE.md is honestly unsigned. Acceptance: PROVENANCE.md's claims are matched against actual .sig presence per receipt; any change since the audit is recorded.")
add("Compile the canonical-home decision input for the reconstruction tree: every estate copy with its HEAD",
    "The tree was pushed to mfspxz/lucidota-park-send-wreck; scratch and restored copies may exist. Acceptance: a find pass lists every park-send-wreck tree copy with path + HEAD hash; the decision record states what declaring each copy canonical would preserve or strand.",
    "SPECIFIED")

# ---------- Theme D — PSW-CANON audit execution (12) ----------
add("Execute canon audit step 1 as a standalone record: workspace tests green with per-crate counts",
    "PSW-CANON audit step 1. Acceptance: the audit record carries the full per-crate counts from its own run (not copied from AUDIT-APPLICATION) and is signed.")
add("Execute canon audit step 2 as a standalone record: all 10 psw-redteam attacks fail closed",
    "PSW-CANON audit step 2. Acceptance: 10/10 attacks recorded fail-closed with per-attack evidence, or each failure is named with its attack.")
add("Execute canon audit step 3 as a standalone record: pipeline run with court verdict and receipt chain",
    "PSW-CANON audit step 3: PipelineReport must show all 8 stages ok, court verdict SUPPORTED, receipt chain valid. Acceptance: the PipelineReport is captured and all three checks are stated individually.")
add("Execute canon audit step 4: spot-check receipts' test_counts against a fresh harness run",
    "PSW-CANON audit step 4. Acceptance: at least 5 receipts are spot-checked; every test_counts value matches the fresh run, or each mismatch is listed by receipt id.")
add("Execute canon audit step 5: confirm psw-reconstruction reports RECONSTRUCTION, never BYTE_PROVEN",
    "PSW-CANON audit step 5. Acceptance: the registry's status string is captured verbatim from the run; any other value is a defect, recorded as such.")
add("Execute canon audit step 6: disposition every REDTEAM-REPORT finding",
    "PSW-CANON audit step 6: each finding is either fixed (fixing commit/test named) or a known limitation with a queued follow-up. Acceptance: a per-finding disposition table; undispositioned findings number 0, or each is named.")
add("Apply the four canon labels to every claim in PSW-CANON and the REDTEAM-REPORT (label census)",
    "Labels: PROVEN / RECONSTRUCTION / DESIGNED / UNKNOWN (PSW-CANON, mandatory on every claim). Acceptance: a claim count and label-distribution table; claims carrying no label are listed by location.")
add("Hunt DOCS-versus-HARNESS disagreements across the reconstruction tree",
    "PSW-CANON ranking: when docs and harness disagree, the harness is right and the docs are stale. Acceptance: each disagreement found is recorded with the harness evidence that overrules the doc; the stale doc is flagged, not silently rewritten.")
add("Verify AUDIT-APPLICATION R-1's PARTIAL scope: which fix claims are instance-only",
    "R-1: exact reproducers fixed; class scope UNKNOWN; no PROVEN/FIXED class claim without a new re-attack wave. Acceptance: R-1's claim list is reproduced with a per-claim scope label (instance vs class).")
add("Resolve AUDIT-APPLICATION R-7's PARTIAL: count the property versus change-detection test split",
    "R-7: 167/167 at the recorded commit; the split between property tests and change-detection tests is UNKNOWN and a labelling policy is now required. Acceptance: the split is counted from the test sources with the counting method stated, or the UNKNOWN stands with the method that failed.")
add("Transcribe AUDIT-APPLICATION's R-11 UNKNOWN list into the board's open-questions register",
    "R-11 is CONFORMANT: an explicit UNKNOWN list is included in AUDIT-APPLICATION.md. Acceptance: the count transcribed equals the count in the audit; no UNKNOWN is dropped or paraphrased into a guess.")
add("Record the canon-conformance verdict for the reconstruction tree as a whole",
    "Inputs: PWX-045..050 audit records. Acceptance: the verdict cites each step's record; nonconformances are named individually, never averaged into a score.",
    "SPECIFIED")

# ---------- Theme E — psw-* subsystem verification (26: 13 crates x 2) ----------
_PSW_CRATES = ["archive", "arts-crafts", "cockpit", "court", "forge", "lab", "observatory",
               "parity", "pipeline", "quarantine", "reconstruction", "redteam", "workbench"]
_PAIR = {"archive": "pair+manifest", "arts-crafts": "pair+manifest", "cockpit": "pair+manifest",
         "court": "pair+manifest", "forge": "pair+manifest", "lab": "pair+manifest",
         "observatory": "pair+manifest", "parity": "pair+manifest", "pipeline": "pair only",
         "quarantine": "pair+manifest", "reconstruction": "pair only",
         "redteam": "neither", "workbench": "pair+manifest"}
for _c in _PSW_CRATES:
    add(f"Build and test psw-{_c} at HEAD and record its per-crate counts",
        f"cargo test -p psw-{_c} in ~/workspace/park-send-wreck. Acceptance: exit status and test counts (passed/failed) are recorded for psw-{_c}; a failure is carried as a defect, not retried into silence.")
    if _PAIR[_c] == "pair+manifest":
        add(f"Verify psw-{_c}'s organelle manifest and execution pair against its code surface",
            f"organelles/psw-{_c}.manifest.json + psw-{_c}.execution.json and manifests/psw-{_c}.json against the crate's code. Acceptance: declared ops and inputs are matched against the code surface; every divergence is listed.")
    elif _PAIR[_c] == "pair only":
        add(f"Reconcile psw-{_c}'s organelle pair against its missing manifests/ entry",
            f"organelles/psw-{_c}.manifest.json + execution.json exist, but manifests/ holds no psw-{_c}.json (manifests/ covers 10 of 13 psw crates). Acceptance: the absence is verified on disk and recorded as by-design or as a gap, with the deciding evidence.")
    else:
        add("Record the psw-redteam organelle-surface absence as a surface verdict",
            "organelles/ holds no psw-redteam pair and manifests/ holds no psw-redteam.json — consistent with its canon role (audit step 2 runs it as a battery, not a hosted organelle). Acceptance: the absence is verified on disk and the verdict (by-design or gap) cites the canon role.")

# ---------- Theme F — pipeline, court & redteam deep verification (14) ----------
add("Enumerate the pipeline's 8 stages from psw-pipeline source as the stage register",
    "PSW-CANON audit step 3 requires all 8 stages ok. Acceptance: 8 stages are enumerated by name and order from the source; the register is the reference for PWX-084..088.")
add("Annotate each pipeline stage's ok-criterion from its source",
    "Acceptance: each of the 8 stages carries its ok-criterion quoted or paraphrased from code; a stage with no checkable criterion is flagged as such.")
add("Reproduce the court verdict SUPPORTED on the recorded pipeline fixture",
    "psw-court via the pipeline run. Acceptance: the verdict output is captured verbatim with the fixture identified.")
add("Probe the court with a tainted-evidence fixture and record the verdict",
    "Court thresholds are DESIGNED (PSW-CANON non-claims). Acceptance: the verdict on tainted evidence is recorded; a SUPPORTED verdict on tainted evidence is filed as a defect, not explained away.")
add("Validate the pipeline receipt chain end to end: every hash link verified",
    "Acceptance: the chain length is stated and each link's hash verification result is recorded; the first broken link, if any, is named by position.")
add("Break one receipt link in a scratch copy and verify chain validation refuses",
    "Scratch copy only — the tree itself is never mutated for drills. Acceptance: the refusal error is captured verbatim; the scratch copy is discarded or preserved as drill evidence, labelled.")
add("Re-run the redteam 10-attack battery with a per-attack record",
    "Extends PWX-046 (the canon step) with per-attack fixtures. Acceptance: 10 records, each naming the attack, the fixture and the fail-closed evidence.")
add("Specify the SEL-BOX-ADD regression attack as the redteam battery's 11th attack",
    "Fixture: a selection box covering quarantined and out-of-authority entities (the named failure class, ledger 265). Acceptance: the attack spec names the fixture, the expected refusal and the pass criterion; it is a SPECIFIED design until implemented.",
    "SPECIFIED")
add("Drill profile activation fail-closed: an unauthorised profile activation is refused",
    "Profile activation is a proven original feature (dossier §PARK.SEND.WRECK; commit 89bfde14 in the original's record). Acceptance: the refusal is captured from the reconstruction's host surface, or the surface's absence is recorded.")
add("Drill the capability refusal: a non-read-only organelle without a declared capability is refused",
    "The organelle contract's fail-closed rule (MutationClass/capability, family contract). Acceptance: the refusal error is captured from the reconstruction's registry/host, or the missing enforcement is filed as a defect.")
add("Verify quarantine exclusion: a quarantined entity is unreachable through every selection path",
    "psw-quarantine + pw-grid selection paths. Acceptance: each selection path is probed and its result recorded; one inclusive path fails the item and becomes a defect.")
add("Verify psw-parity's equivalence claim on one organelle call across its surfaces",
    "The original's target: an organelle invocable through different interfaces without silently changing semantics (dossier). Acceptance: the same call is executed through each surface psw-parity exposes and the outputs are byte-compared; differences are listed.")
add("Record the pipeline/court/redteam verification boundary",
    "Boundary discipline: TEST-VERIFIED is the ceiling for scratch and harness runs; OPERATIONALLY VERIFIED requires live use, which no PSW surface has. Acceptance: the boundary statement is written into the wave record with the drill evidence pointers.")
add("Rehearse the full canon audit as one timed drill, end to end",
    "All 6 PSW-CANON steps in sequence. Acceptance: a drill log with per-step results and elapsed time; every failure is carried to its Theme D item, not fixed inline.")

# ---------- Theme G — pw-* proven-name crates (14) ----------
add("Build the parkwreck-* to pw-* name-provenance register",
    "Proven original names (ledger 265): parkwreck-domain, parkwreck-grid, parkwreck-organelles, parkwreck-plugin. The reconstruction's pw-host and pw-manifest have no proven original counterpart. Acceptance: each of the 6 pw-* crates carries a provenance label (PROVEN name / DESIGNED addition) with its source.")
add("Verify pw-domain's trinary types against the canon labels",
    "pw-domain/src/lib.rs: EpistemicStatus (Proven/Disproven/Unknown), AuthorityTier, hash-chained receipts, claims and verdicts. Acceptance: the enum variants are enumerated from source and mapped to the canon labels; unmapped variants are listed.")
add("Reproduce SEL-BOX-ADD mode 1: add_unfiltered includes quarantined entities",
    "pw-grid preserves the historical buggy behaviour as a documented reproduction (lib.rs header). Acceptance: the reproduction output shows a quarantined entity entering the selection set via add_unfiltered.")
add("Reproduce SEL-BOX-ADD mode 2: add_unfiltered duplicates entries on repeat adds",
    "Second half of the named failure (ledger 265; pw-grid header). Acceptance: the reproduction output shows the duplicate entries after a repeat add over the same box.")
add("Verify the pw-grid fix, part 1: add is authority-filtered",
    "pw-grid's `add` is the fix: authority-filtered, quarantine-aware, deduplicated. Acceptance: test output shows an out-of-authority entity refused by `add`.")
add("Verify the pw-grid fix, part 2: add is quarantine-aware and deduplicated",
    "Acceptance: test output shows a quarantined entity excluded and a repeat add producing no duplicates via `add`.")
add("Verify pw-host's /api/organelles listing against the organelle registry",
    "The original's organelle API is dossier-proven (/api/organelles, /api/organelle/call; dossier §PARK.SEND.WRECK). Acceptance: the listing count from the reconstruction's host equals its registry count, or the host surface's absence is recorded as the verdict.")
add("Verify pw-host's /api/organelle/call round trip on one read-only organelle",
    "Acceptance: the call's output is captured and the receipt's presence or absence is stated; a failed round trip is recorded with its error.")
add("Census pw-manifest's schema fields against every organelles/*.manifest.json",
    "Acceptance: a field-by-field conformance count over all manifest files (expected 14 in organelles/); nonconforming files are named.")
add("Verify pw-organelles' registry behaviour: register, unregister, re-register",
    "Acceptance: behaviour evidence for all three operations from the crate's tests or a drill binary; re-register semantics (replace vs refuse) are stated from the run.")
add("Verify pw-plugin's loading boundary: what a plugin may and may not name",
    "Acceptance: the boundary is stated from source and confirmed by one refusal probe (a plugin naming a forbidden surface is refused), or the absence of enforcement is filed as a defect.")
add("Reconcile the pw-* count: 6 reconstruction crates against the original's 4 proven crates",
    "Acceptance: pw-host and pw-manifest are recorded as DESIGNED additions with their rationale pointers (host = the dossier's organelle-host surface; manifest = the manifest system); no item claims them as recovered.")
add("Test pw-domain's receipt hash chain: a tampered receipt is refused",
    "Acceptance: the tamper test's refusal is captured; the chain algorithm is named from source (Blake2b512 per pw-domain's imports).")
add("Record the pw-* verification boundary: RECONSTRUCTION, never byte-faithful",
    "pw-grid's own header: 'Trinary: RECONSTRUCTION, not a byte-faithful restore.' Acceptance: the boundary statement is written into the wave record; no pw-* item in this set claims PROVEN behaviour for reconstructed semantics.")

# ---------- Theme H — organelle surface & codons (14) ----------
add("Census every organelle manifest+execution pair in organelles/ with per-file hashes",
    "organelles/ as found: 14 pairs (psw-* ×12 + pw-grid + pw-plugin) plus MAPPING.md. Acceptance: the pair count is verified on disk and each file's sha256 is recorded in the surface register.")
add("Census manifests/ against organelles/ and name the deltas",
    "manifests/ holds 10 psw-*.json; organelles/ holds 14 pairs. Acceptance: the delta list names exactly which crates lack a manifests/ entry (expected: psw-pipeline, psw-reconstruction, pw-grid, pw-plugin), verified on disk; the wave record is corrected if the disk disagrees.")
add("Map receipts org-001 and org-002 to the organelle pair register",
    "receipts/org-001.json + org-002.json are the organelle system's own receipts. Acceptance: a receipt-to-pair mapping table; an unmappable receipt is recorded as such.")
add("Verify MAPPING.md's codon assignments against the registry at HEAD",
    "organelles/MAPPING.md is the codon's map. Acceptance: a per-codon match table against the live registry; collisions number 0 or each is named.")
add("Sweep for stale pre-migration codons (ck, ct, pg) in live code",
    "The migration commit renamed ck→qk, ct→qt, pg→qp. Acceptance: a grep over crates/ for the old codons returns 0 live references, or each survivor is listed with its file.")
add("Verify psw-workbench's manifest-to-execution conformance in full",
    "The workbench is the dossier's first-named subsystem. Acceptance: a declared-versus-actual ops table for psw-workbench; divergences listed, not smoothed.")
add("Extend manifest-to-execution conformance to all 14 organelle pairs",
    "Acceptance: 14/14 pairs checked with the PWX-116 method; the divergence list is complete or explicitly bounded.")
add("Verify execution files' test_counts against a fresh harness run for 3 sampled organelles",
    "Mirrors canon audit step 4 on the organelle surface. Acceptance: 3 sampled execution files checked; counts match or mismatches are named by organelle.")
add("Enumerate the Tier A organelle set from the HEAD commit's diff",
    "HEAD e2bc0855 repairs 'Tier A organelle tests'. Acceptance: the Tier A list is enumerated from the commit diff itself; the term is never used in this set without that list attached.")
add("Audit organelle capability declarations: every non-read-only organelle declares a capability",
    "The contract rule: a non-read-only tool that declares no capability is refused by default. Acceptance: the violation count across all manifests is stated; violations are named by organelle.")
add("Verify the organelle registry's rate-limit behaviour, or record its absence",
    "The family contract (pt-organelle-core) ships a leaky-bucket RateLimiter; whether the reconstruction's registry has one is unverified. Acceptance: a presence verdict from source, with the limiting parameters if present.")
add("Decide the missing manifests/ entries for psw-pipeline and psw-reconstruction: author them or record intentional surfacelessness",
    "Inputs: PWX-082's pair-only reconciliations. Acceptance: one decision record per crate, stating the evidence; the decision is recorded, not silently executed.",
    "SPECIFIED")
add("Record the psw-redteam surface verdict: no organelle pair, no manifest — by design or gap",
    "Inputs: PWX-082 (redteam pair). Acceptance: the verdict cites redteam's canon role (audit step 2's battery) as the deciding evidence either way.")
add("Freeze the organelle surface register as a signed file",
    "Register contents: pair census (PWX-111), manifests delta (PWX-112), receipt map (PWX-113), codon table (PWX-114). Acceptance: the register file's sha256 is recorded and it is signed with pl wsign by its executing lane.")

# ---------- Theme I — PSW-001..010 tranche decomposition (20: 10 x 2) ----------
add("Execute PSW-001: locate every candidate repository, branch and revision for Park Send Wreck",
    "PSW-001 (frozen tranche): 'Locate the canonical repository, branch, revision and runnable target.' Candidates: the reconstruction tree, the lost original (HEAD 4542dfd9), the GitHub remote. Acceptance: each candidate is listed with path/remote, branch and HEAD hash from direct probes.")
add("Record the PSW-001 canonical verdict as a decision input for Zack",
    "Inputs: PWX-125 plus PWX-044 (copies census) and PWX-030 (push landing). Acceptance: the decision record states what each candidate's canonisation preserves and strands; the decision itself is Zack's and stays unmade in this set.",
    "SPECIFIED")
add("Execute PSW-002, part 1: hunt Kotlin implementations of Park Send Wreck across the estate",
    "PSW-002: 'Compare Rust, Kotlin and older WebView implementations to identify the current authority.' Acceptance: filename and content searches state their coverage; a located Kotlin tree is inventoried, and an absence verdict names only searched surfaces.")
add("Execute PSW-002, part 2: hunt WebView-era implementations of Park Send Wreck across the estate",
    "Acceptance: the same coverage discipline as PWX-127; WebView markers (WebView, loadUrl, file:///android_asset) are the named search patterns.")
add("Execute PSW-003: reproduce offline startup of the reconstruction on a documented emulator",
    "PSW-003: 'Reproduce offline startup on the target phone or a documented emulator.' Acceptance: the emulator configuration is documented and the startup evidence (screen/log) is captured with networking disabled.")
add("Record the PSW-003 boundary: the original's phone startup cannot be reproduced while its APK bytes are lost",
    "The original ran on Zack's S22 (Aug 24 chat, ledger 265); its APK sha is known, its bytes are not. Acceptance: the boundary record names Theme B as the only unblocking path; no emulator result is presented as the original's behaviour.")
add("Execute PSW-004: inventory the reconstruction's local schema classes — site, road, bay, vehicle, geometric",
    "PSW-004: 'Inventory local schema for site, road, bay, vehicle and geometric records.' Acceptance: a presence verdict per class (5 classes) from the reconstruction's source; absent classes are recorded as absent, not inferred from the tranche.")
add("Map each PSW-004 schema class to its crate of residence",
    "Acceptance: each present class names its crate and type; classes with no residence are carried as gaps into the completion chain.")
add("Execute PSW-005, part 1: test the import round trip offline",
    "PSW-005: 'Test import and export round trips without network connectivity.' Acceptance: an import fixture round-trips with networking disabled; the before/after hashes are recorded.")
add("Execute PSW-005, part 2: test the export round trip offline with byte comparison",
    "Acceptance: the exported artifact is byte-compared against its source fixture; any difference is itemised, not normalised.")
add("Execute PSW-006, part 1: verify the coordinate system and units for grid geometry from pw-grid source",
    "PSW-006: 'Verify coordinate system, units and precision for site geometry.' Acceptance: the coordinate system and unit are quoted from source (grid units, entity coordinates); an undocumented choice is recorded as UNKNOWN.")
add("Execute PSW-006, part 2: probe coordinate precision with a drift test",
    "Acceptance: the probe states whether coordinates are integer or float from the types in source, and the drift result over repeated transforms is recorded.")
add("Execute PSW-007, part 1: exercise double-tap and box-select controls where present",
    "PSW-007: 'Exercise double-tap, angle parking and turning-radius controls where present.' Acceptance: a presence verdict per control from source and the running surface; box-select is exercised against the SEL-BOX-ADD fixtures.")
add("Execute PSW-007, part 2: record presence verdicts for angle-parking and turning-radius controls",
    "These controls are tranche language; whether the reconstruction (an RTS/GIS surface) carries them is unverified. Acceptance: per-control verdicts (present / absent / proposed) with the deciding source evidence; absence is a valid result.")
add("Execute PSW-008, part 1: classify GPS as existing or proposed, from source",
    "PSW-008: 'Distinguish existing features from proposed GPS, concurrent sync and swept-path simulation.' Acceptance: the GPS verdict cites the presence or absence of location code in the reconstruction's source.")
add("Execute PSW-008, part 2: classify concurrent sync and swept-path simulation as existing or proposed",
    "Acceptance: one verdict per feature with source evidence; a feature found only in docs is classified proposed (DESIGNED at best, per canon).")
add("Execute PSW-009, part 1: compile the PSW-side relationship evidence to CuteCity C2",
    "PSW-009: 'Reconcile the software's relationship to CuteCity C2 and SHAMBHALA using source references.' This is the PSW-side counterpart to C2X-179. Acceptance: the evidence file cites each source's own words; no verdict language appears in the evidence file (C2X-179's rule, mirrored).")
add("Execute PSW-009, part 2: compile the PSW-side relationship evidence to SHAMBHALA",
    "Evidence threads: the original's workspace path /home/mfspx/LUCIDOTA/S_H_A_M_B_A_L_A (ledger 265); SHAMBHALA as the family layer above PALANTOUR (WHAT-IT-IS). Acceptance: both threads are quoted with sources; the relationship verdict itself is left to PWX-181's reconciliation.")
add("Execute PSW-010: record the runnable build, test results and limitations for the reconstruction",
    "PSW-010: 'Record a runnable build, test results, limitations and recovery procedure.' Acceptance: the record carries the build command, the test counts from PWX-045's run and the limitation list; it is signed by its executing lane.")
add("Write the PSW-010 recovery procedure from PRESERVATION.md and PSW-CANON",
    "Acceptance: the procedure covers tree recovery from git + Drive and the canon audit as the re-verification path; every step names its source document.")

# ---------- Theme J — PALANTOUR family completion (28) ----------
add("Re-verify family.json against the palantour-index crate: 64 unique names, kernel present",
    "palantour-index tests assert the embedded map holds 64 uniquely named crates with pt-core as kernel. Acceptance: the index test output is captured; a count other than 64 fails the item into a defect.",
    "QUEUED", OWNER_FAM)
add("Re-run the app/ spine suites and reconcile counts against WHAT-IT-IS",
    "Recorded: pt-core 89 (88+1), pt-organelle-core 18 (14+4), palantour-index 5. Acceptance: fresh counts per crate; drift from the recorded counts is itemised, never overwritten silently.",
    "QUEUED", OWNER_FAM)
add("Verify pt-organelle-core's golden master still matches the live registry dump",
    "tests/golden_master.rs compares the live dump against the frozen document byte for byte. Acceptance: the golden-master test result is recorded; a mismatch names the changed schema or error form.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Kernel and C-Gate groups from the repomix pack",
    "family.json groups: C-Kernel 4, C-Gate 2; pack sha256 52d419e221c363b4ce018b55a94b70489794ad6804080f4ac7dc89efea2d0186 (verify via PWX-172 first). Acceptance: each pack-only member of these groups is extracted with its pack-span citation; members already in trees are excluded by name.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Work group from the repomix pack",
    "C-Work: 12 members in family.json. Acceptance: per-member extraction records with pack spans; the group's pack-only count is stated from family.json, not assumed to be 12.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Meaning group from the repomix pack",
    "C-Meaning: 10 members. Acceptance: same discipline as PWX-149 — per-member spans, group pack-only count from family.json.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Mesh group from the repomix pack",
    "C-Mesh: 6 members (bridges live here: pt-bridge-matrix, pt-bridge-odin, pt-bridge-google, pt-bridge-exodus per family.json names). Acceptance: per-member extraction records; bridge members' external surfaces are inventoried, not executed.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Agents group from the repomix pack",
    "C-Agents: 7 members. Acceptance: per-member extraction records with pack spans.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of the C-Trust group from the repomix pack",
    "C-Trust: 7 members. Acceptance: per-member extraction records with pack spans; trust-group members get their epistemic claims labelled per family.json verdicts.",
    "QUEUED", OWNER_FAM)
add("Extract the pack-only members of C-Other, C-Identity, C-OSINT and the ungrouped members",
    "C-Other 10, C-Identity 2, C-OSINT 1, ungrouped 3 (family.json). Acceptance: per-member extraction records; the ungrouped 3 are named explicitly so the group arithmetic reconciles to 64.",
    "QUEUED", OWNER_FAM)
add("Byte-compare the two treeA snapshot homes (13 crates) and record the canonical-home decision input",
    "WHAT-IT-IS: the same 13-crate snapshot exists in two folders, byte-for-byte the same size, and nobody declared which counts. Acceptance: 13/13 crates byte-compared; the decision record states what each choice preserves; the decision is Zack's.",
    "SPECIFIED", OWNER_FAM)
add("Reconstruct the dropped manifests for the 8 gis-restored crates",
    "The GIS restore dropped every manifest; its 8 crates cannot build as restored. Acceptance: 8 manifests authored from source; each crate then builds, or its build failure is named.",
    "QUEUED", OWNER_FAM)
add("Bring the four gis-restored-only crates (pt-oracle, pt-receipts, pt-cli, pt-mcp) to first build",
    "These four exist nowhere else (WHAT-IT-IS). Acceptance: a build verdict per crate in a scratch tree; originals are never modified in place.",
    "QUEUED", OWNER_FAM)
add("Wire pt-coin (recovered by WO-08) as pt-db's path dependency in a scratch tree",
    "WO-10's blocker: pt-coin + go-ontology missing path-deps gate pt-db/pt-absurd. pt-coin's own recovery is TEST-VERIFIED (82/82, fidelity 12/12). Acceptance: pt-db builds against the wired pt-coin in scratch, or the errors are itemised.",
    "QUEUED", OWNER_FAM)
add("Wire pt-absurd against pt-db and pt-coin in the scratch tree and run its tests",
    "pt-absurd is the Snowball DAG task engine on pt-db (recovery-chat record). Acceptance: build verdict plus test counts; the engine's run is scratch-only evidence, labelled as such.",
    "QUEUED", OWNER_FAM)
add("Extract go-ontology from the pack and verify the 50-term taxonomy",
    "family.json verdict PARTIAL: 50 OntologyTerm literals SUPPORTED; real taxonomy is 8 TermTypes (14+2+1+10+12+2+6+3=50). Acceptance: a test run shows all_terms().len() == 50 and the type distribution matches the recorded arithmetic.",
    "QUEUED", OWNER_FAM)
add("Record the go-ontology 25/25 DISPROVEN verdict wherever the claim appears in estate docs",
    "The claimed 25 ObjectTypes / 25 ClientFunctions are marked UNIMPLEMENTED in the code itself. Acceptance: a grep lists every estate document carrying the 25/25 claim; each is flagged with the correction pointer, not edited silently.",
    "QUEUED", OWNER_FAM)
add("Wire go-ontology as the second missing path dependency and re-run the pt-db/pt-absurd chain",
    "Completes the WO-10 blocker chain (PWX-158..162). Acceptance: the chain's build and test verdicts are recorded end to end; remaining failures are named per crate.",
    "QUEUED", OWNER_FAM)
add("Re-verify the pt-oracle dead-code verdict at current source: the gate assembly was never wired",
    "WHAT-IT-IS: the assembly file is dead code in the original, not restore damage. Acceptance: the lib.rs wiring absence is shown from the extracted source (PWX-157's build tree); the verdict cites file and line.",
    "QUEUED", OWNER_FAM)
add("Specify the pt-oracle gate-assembly wiring against pt-core's EpistemicGate contract",
    "Inputs: PWX-163's verdict + pt-core epistemic.rs (GateAuthority, receipt-backed justification). Acceptance: the design names the assembly file, the gate contract and the refusal semantics; it is a SPECIFIED design until built.",
    "SPECIFIED", OWNER_FAM)
add("Reproduce the fallback-gate defect in a scratch build: a merely non-empty claim passes",
    "WHAT-IT-IS: the fallback gate would pass any claim that is merely non-empty. Acceptance: the defect is reproduced with a named fixture before any fix is attempted (treatment standard step 1).",
    "QUEUED", OWNER_FAM)
add("Fix the fallback gate to refuse unproven claims and re-test both directions",
    "Treatment standard: smallest change, defect dead, legitimate behaviour intact. Acceptance: a non-empty-but-unproven claim is refused and a receipt-backed PROVEN claim passes, both in test output.",
    "QUEUED", OWNER_FAM)
add("Give pt-odin-viewer its first tests (currently compiled, zero tests)",
    "WO-10 scratch record: the map viewer compiled but contains no tests at all. Acceptance: the new test count is greater than 0 and green; the tests exercise the viewer's own surface, not a stub.",
    "QUEUED", OWNER_FAM)
add("Extend run evidence to the next 5 family members, in scratch copies, on the WO-10 pattern",
    "Current run-evidence set is 5/64 (pt-core, pt-organelle-core, pt-tracker, pt-bridge-odin, pt-snitch). Acceptance: 5 further members get build+test records in scratch; originals untouched; members chosen by dependency order and named in advance.",
    "QUEUED", OWNER_FAM)
add("Re-verify the palontour non-membership verdict: a descendant, not a 65th member",
    "WHAT-IT-IS: the gis crate 'palontour' is pt-core's hashing/storage idea rewritten for map tiles. Its ownership sits with the CuteCity C2 board (SSX-195 precedent). Acceptance: the verdict cites the family map (64) and the C2 ownership record; the family count stays 64.",
    "QUEUED", OWNER_FAM)
add("Compile the family completion ladder: every member's rung from evidence (located, extracted, building, tested)",
    "Acceptance: a 64-row register; each member's rung cites its evidence (family.json location, extraction record, build record, test record); no rung is promoted beyond its evidence.",
    "QUEUED", OWNER_FAM)
add("Record the family-map seal drift after any extraction wave changes family.json",
    "Baseline seal 66c5af7a… (PWX-011). Acceptance: any new seal is recorded alongside the baseline with the diff that caused it; a silent seal change fails the item.",
    "QUEUED", OWNER_FAM)
add("Verify the repomix pack's integrity before any further extraction",
    "Pack: ~/workspace/user/files/repomix-output_1__14_mh69.txt, recorded sha256 52d419e221c363b4ce018b55a94b70489794ad6804080f4ac7dc89efea2d0186 (family.json). Acceptance: the on-disk sha256 matches the recorded value; a mismatch halts Theme J extraction until resolved.",
    "QUEUED", OWNER_FAM)

# ---------- Theme K — purpose gap & GO-50 (8) ----------
add("Census pt-core schema.rs's music-world shapes and record the no-logic verdict",
    "schema.rs defines Artist, Festival, Venue, Event, Application — the original music-industry purpose (WHAT-IT-IS §1). Acceptance: a call-site grep over recovered code shows 0 search, route or contact logic using these shapes, or each found call site is listed.",
    "QUEUED", OWNER_FAM)
add("Record the purpose-gap disposition as a decision input for Zack: build the music layer, keep the plumbing, or retire the claim",
    "The family's name promises tour routing and musician contacts; the code is plumbing. Acceptance: the record states each option's cost in named crates and evidence; no option is pre-chosen by the lane.",
    "SPECIFIED", OWNER_FAM)
add("Verify GO-50's 50-term vocabulary conformance in the reconstruction tree (F5's Tier A scope)",
    "GO-50 is the shared vocabulary across PALANTOUR and the psw tree (HEAD commit e2bc0855 is a GO-50 Phase 1 fix). Acceptance: the term count is taken from source and reconciled to 50, or the drift is named per term.")
add("Reconcile GO-50's two homes: the family layer and the reconstruction tree's Phase 1 work",
    "Acceptance: a single-ownership verdict or a recorded fork, citing both homes' term lists; a silent divergence fails the item.")
add("Reconcile pt-coin's dual status: family member and WO-08 project",
    "pt-coin was pulled out and rebuilt as its own campaign project (WHAT-IT-IS) and still counts as a family member. Acceptance: ownership pointers exist both ways (family register ↔ WO-08 record); zero duplicated work items between the boards.")
add("Reconcile pt-ledger's and pt-decent's dual status: family members and the WO-06 project",
    "WO-06 (pt-ledger/DeCENT) is TEST-VERIFIED on its own record. Acceptance: the same two-way pointer discipline as PWX-177; the DeCENT seal-fix record is cited, not re-derived.")
add("Reconcile pt-percyphon's dual status: family member and the Percyphon projects",
    "Acceptance: two-way pointers between the family register and the Percyphon records (three-names-one-derivation, 49/49 on its own record); membership counted once in the family ladder (PWX-170).")
add("Record the SHAMBHALA-on-PALANTOUR layering from the family side",
    "WHAT-IT-IS: SHAMBHALA (festival logistics) sits on top of the family; its detail is owned by the CuteCity C2 board (wave 19, Theme H). Acceptance: the layering record cites both; no SHAMBHALA implementation item is duplicated onto this board.",
    "QUEUED", OWNER_FAM)

# ---------- Theme L — cross-references & neighbours (10) ----------
add("Complete the C2GIS-009 reconciliation from the PSW side against C2X-179..184",
    "C2X-184 (CuteCity C2 board): 'Reconcile the C2GIS-009 item against the Park Send Wreck board's own expansion set when it lands' — this set is that landing. Acceptance: a per-item counterpart table covers C2X-179..184; each shared surface names its single owning board.")
add("Map the shared components between the gis workspace and Park Send Wreck with single ownership",
    "Counterpart to C2X-181. The gis workspace holds palontour and the coombs/saltspring data the C2 board owns. Acceptance: each shared crate/organelle/dataset lists one owning board; double-owned surfaces number 0 or are listed as disputes.")
add("Verify whether Park Send Wreck consumes the gis offline pack format, from PSW source",
    "Counterpart to C2X-183. Acceptance: the verdict cites the consuming code in the reconstruction tree, or records no consumption; a shared format with divergent implementations is recorded as a format fork.")
add("Record the Cross-AI Park Send Wreck claims pointer: ratings, 'not yet a system', the 36-section prompt, temporal_graph.rs, c53fddc58, the 974 MB archive",
    "Verdicts are owned by CAX-015 (Build Evaluation Breakdown), CAX-017 (Engineering Assessment), CAX-018 (Audit conversation extraction) and CAX-026 (project interior). Acceptance: each claim is listed with its CAX owner ID; this board carries no verdict language on any of them.",
    "SPECIFIED")
add("Record the 'Wreck governs PALANTOUR' DISPROVEN verdict with its campaign evidence",
    "The full-send campaign record disproved the governance claim; the Wreck treatment standard (reproduce, preserve, smallest change, prove, record the boundary) is a method, not a governance relation. Acceptance: the record cites the SEEK-REPORT passage and states the relation in the record's own terms.")
add("Verify the GitHub repo surface for lucidota-park-send-wreck against the push-lane record",
    "PUSH-2026-11-23.md: repo created via the mirror fallback, pushed wave 1. Acceptance: the repo's visibility (PRIVATE), default branch and HEAD are read back; any mismatch with the lane record is named.")
add("Search the Diogenes and Full-Send boards for GO-50 items and record overlaps with this set",
    "GO-50 work appears in both the psw tree (Phase 1) and the family register. Acceptance: an overlap table across DGX/FSX items and PWX-175/176; double-owned surfaces number 0 or carry pointers.")
add("Register temporal_graph.rs as a recovery candidate with its CAX-018 pointer",
    "temporal_graph.rs was pasted into the 'Audit Park Send Wreck' ChatGPT conversation (pass-1 extraction). Acceptance: the candidate is registered with its provenance and owner; this board claims no extraction of it.",
    "SPECIFIED")
add("Freeze the neighbour-boundary register: CuteCity C2, SHAMBHALA, gis workspace, Cross-AI, WO-06, WO-08, Percyphon",
    "Acceptance: the register lists each neighbour and the surface where ownership was decided (wave record + item ID); a neighbour with no decided surface is listed as open.")
add("Record this board's source registers and snapshot date for the refresh pass",
    "Sources: full-send REGISTER.md, family.json, AUDIT-APPLICATION.md, PSW-CANON, BOARD.md. Acceptance: the source list carries the 2026-11-23 snapshot date and the staleness rule (reconcile by ID + Source on refresh).")

# ---------- Theme M — manual, ops & close-out (8) ----------
add("Author the Manual Forge manual for the reconstruction tree, with every command dogfooded",
    "Manual standard (Manual Forge): commands are executed or marked production-only. Acceptance: every command block in the manual was run against the tree or carries the production-only mark; the manual names the canon audit as its verification chapter.")
add("Author the Manual Forge chapter for the PALANTOUR family spine (app/ build, test, run)",
    "Commands per WHAT-IT-IS §How to run (cargo build/test -j 1; palantour-index binary; golden_master_gen). Acceptance: the chapter's commands match the WHAT-IT-IS text; divergences are flagged to the WO-10 record, not silently harmonised.")
add("Refresh REDTEAM-REPORT currency against the latest battery run",
    "Inputs: PWX-089's per-attack records. Acceptance: the report's date and counts match the run, or each drift is filed as a Theme F follow-up.")
add("Record the Drive-backup landing for full-send/projects/palantour/ from the DATA-MAP census",
    "Acceptance: the directory's backup class is named from DATA-MAP-2026-11-23.md; an ONLY-HERE class is carried into the wave record as a preservation risk with the BKX pointer.")
add("Specify the byte-recovery watch: any future ZIP, APK or binary candidate routes to the byte-proof protocol first",
    "Protocol: PWX-025. Acceptance: the watch spec names the three proven hashes and the flip procedure; it is a SPECIFIED standing rule for this board, not a one-off search.",
    "SPECIFIED")
add("Compile the wave-22 close-out evidence pack: posting log, gate output, verification record",
    "Acceptance: the pack is complete inside EXPANSION-PARKSEND.md (this file) — batches, counts, verification method and owed rechecks all present.")
add("Record the board's top remaining unknowns by name, reconciled to the open-questions register",
    "Inputs: PWX-012's register + PWX-055's transcribed UNKNOWN list. Acceptance: the unknowns list in the wave record reconciles count-for-count with the register; no unknown is silently dropped at close-out.")
add("Close the wave: reconcile the board count, 2 baseline + 198 new = 200",
    "Acceptance: the count is stated with its verification method — live SQL when the Query allowance allows, otherwise the fallback (batch acks + fetch + search) with the owed recheck named in the wave record.")

# ---------- deterministic gate + output ----------
VERBS = set("""Record Compile Verify Fetch Audit Inventory Hunt Extract Build Preserve Re-run Reconcile
Census Execute Apply Transcribe Test Exercise Classify Map Freeze Declare Wire Expose Specify Fix Give
Extend Re-seal Refresh Author Search Capture Fuzz Validate Break Drill Add Open Probe Decide Sweep Decide
Annotate Reproduce Probe Sweep Extend Extend Close Compile Complete Unblock Bring Resolve Decide""".split())
VERBS |= {"Re-run", "Re-verify", "Reconcile", "Byte-compare", "Re-seal", "Reproduce",
          "Adopt", "Enumerate", "Bring", "Recover", "Reconstruct", "Register", "Rehearse",
          "Run", "Write"}
BASELINE_TITLES = [
    "PALANTOUR — 64-member family mapping + test-verify",
    "Park Send Wreck — GIS and physical layout work order (EXISTING Notion page)",
]
def norm(t):
    return re.sub(r"[^a-z0-9 ]", "", t.lower()).split()

assert len(items) == 198, f"count {len(items)} != 198"
seen = set()
base_norm = {" ".join(norm(t)) for t in BASELINE_TITLES}
rows = []
for i, (title, status, evidence, owner) in enumerate(items, 1):
    first = title.split()[0].strip(",")
    assert first in VERBS, f"PWX-{i:03d} title not verb-first: {title}"
    assert "Acceptance:" in evidence, f"PWX-{i:03d} evidence lacks Acceptance:"
    n = " ".join(norm(title))
    assert n not in seen, f"dup title in set: {title}"
    assert n not in base_norm, f"dup vs baseline: {title}"
    seen.add(n)
    assert status in ("SPECIFIED", "QUEUED"), status
    rows.append({"Title": title, "ID": f"PWX-{i:03d}", "Project": "Park Send Wreck",
                 "Status": status, "Owner": owner, "Evidence": evidence, "Source": SRC})
spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
print(f"GATE PASS: {len(rows)} items, unique PWX-001..198, verb-first, Acceptance lines, "
      f"{spec} SPECIFIED + {len(rows)-spec} QUEUED")
with open("/home/hatch/workspace/notion-board/extract/rows_pwx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("wrote rows_pwx.jsonl")
