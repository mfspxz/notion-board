#!/usr/bin/env python3
"""Author C2X expansion rows (CuteCity C2 1 -> 200). Wave 19.
Gate: unique IDs C2X-001..199, no normalized-title dup vs NB-CUTECITY-C2 or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-C2.md found-state section (WO page fetched live; ledger seqs
78/83/85/91/250; gis AUDIT-APPLICATION; shambhala trees; odin goal GOAL.md)."""
import json, re, sys

PROJ = "CuteCity C2"
SRC = "Expansion Wave 19"
OWN_F = "Website Dev & GIS — Project Factory (sibling Muse process)"
OWN_M = "main chat"
OWN_T = "Cute Tentacle Cloud City side chat (ODIN track)"

EXISTING_TITLES = ["CuteCity C2 — GIS software suite work order (EXISTING Notion page)"]

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

WO = "C2GIS WO page 42198a9c-4d31-8107-8158-c14a4d5bc542"
GIS = "~/workspace/gis"
SHAM = "~/workspace/shambhala"
RSHAM = "~/workspace/restored/shambhala"

# ---- Theme A: Record & referent integrity (12) ----
A = OWN_M
add("SPECIFIED", A, "Define the CuteCity C2 evidence standard: no suite fact boards above UNKNOWN without a named primary source",
    "Primary sources: the C2GIS WO page, the gis and shambhala trees at named revisions, ledger entries, the odin goal record, live Worker probes. Acceptance: the standard names the source classes and ternary labels (proven/claimed/unknown); zero C2X items assert a test count, revision or capability the record does not carry.")
add("QUEUED", A, "Fetch the full text of the CuteCity C2 work-order page and file the C2GIS-001..010 tranche verbatim in the programme record",
    f"Source: {WO}, fetched live by wave 19 on 2026-11-23. Acceptance: the filed copy contains all 10 tranche items verbatim plus the product separation statement, its sha256 is recorded, and Themes B–N map from this copy.")
add("QUEUED", A, "Verify the NB-CUTECITY-C2 pointer row's page id resolves to the CuteCity C2 GIS software suite work-order page",
    "NB-CUTECITY-C2 cites page 42198a9c-4d31-8107-8158-c14a4d5bc542. Wave 15 proved a sibling pointer row mis-cited a GIS page id. Acceptance: a fresh fetch returns the title 'CuteCity C2 — GIS software suite work order', or the defect is recorded and a correction item spawned.")
add("QUEUED", A, "Record the referent separation: the C2 GIS suite, the public Cute City website, the SkidZ game map and the Coombs client delivery are four distinct records",
    "The WO page states C2 'is distinct from the public Cute City website'; SkidZ is the game-dev chat's track; the Coombs Map board owns the client delivery for Nick. Acceptance: the record names all four with ids/paths/owners; no C2X item cites the website, the game or the Coombs delivery as C2 evidence.")
add("QUEUED", A, "Compile the CuteCity C2 mention census across ledger, memory, workspace, Notion and hypertimeline with per-source hit counts",
    "Wave 19 grounding baseline: ledger = the ODIN ship entries (seqs 78, 83, 85, 91) and the SHAMBHALA recovery entry (seq 250), no C2GIS execution entry; workspace = gis + shambhala + restored/shambhala + tentacle-corp/odin-map + ctcc-router; Notion = 1 WO page + NB-CUTECITY-C2. Acceptance: the census table reconciles with re-run searches; any new source becomes a row, not a silent absorption.")
add("QUEUED", A, "Inventory every factual claim in the recovery and audit records about CuteCity C2 and tag each proven, claimed or unknown in a claim register",
    "Sources: ledger seq 250 (SHAMBHALA '10 organelles, 218 tests'), gis AUDIT-APPLICATION.md (2026-10-10), recovery dossier references to the Shambhala parking/GIS system, tentacle-corp INTEGRATION-NOTES.md. Acceptance: the register covers every claim sentence with a ternary tag and source pointer; untagged claims number 0.")
add("QUEUED", A, "Record the tranche-status baseline: C2GIS-001..010 all stand open with zero completions evidenced anywhere in the estate",
    "The WO page's checkboxes are unchecked and no ledger, memory or workspace record evidences any tranche item done; component builds (ODIN backend, gis audit) predate or parallel the tranche without receipts against it. Acceptance: the baseline cites the fetched page and the mention census; a tranche item is only marked progressed by a named receipt.")
add("QUEUED", A, "Record the naming state: 'CuteCity C2' is the board's canonical project name and bare 'C2' is never expanded beyond the estate record",
    "The estate record uses C2 for this GIS suite (command-and-control map system); the same string is a generic industry term. Acceptance: the record lists the estate's own usages (CuteCity C2, ODIN C2 map, C2GIS tranche) and bars importing generic C2 product facts into any C2X evidence text.")
add("SPECIFIED", A, "Define the C2X probe evidence format: surface, query, hit count and retrieval date for every inventory search result",
    "Acceptance: the format is stated once and used identically by all Theme B inventory items; a search result missing any field does not count as inventory evidence.")
add("QUEUED", A, "Reconcile the two ODIN map directories (tentacle-corp/odin-map and tentacle-corp/infra/odin-map) into one component record",
    "tentacle-corp/odin-map holds BENCHMARK-2026-10-05.md only; tentacle-corp/infra/odin-map holds worker.js, wrangler.toml, build-inline.mjs, static/ and dogfood/. Acceptance: the record states which directory is the deployable component, what the other holds, and cites file listings for both; neither is deleted.")
add("QUEUED", A, "Record the privacy classification of the whole C2 suite from the 2026-10-06 privacy directive",
    "Ledger seq 83: all tentacle-city and tricycles deployments are PRIVATE, access only Zackary + Lucidota, private-by-default going forward; seq 91 records the ODIN lock-screen implementation. Acceptance: the record cites both seqs and lists every C2 surface the directive covers; no C2X item proposes a public surface.")
add("QUEUED", A, "Record the city-012 component claim and its owning verdict path on the Salt Spring Slasher board",
    "An Oct 2026 cutecity scaffold claims reuse of 'the Odin C2 map frontend component (city-012)'; SSX-111 owns the reuse verdict for Slasher. Acceptance: the record names SSX-111 as the verdict owner and states that C2 owns the component itself; no C2X item asserts the component exists before Theme B's inventory verdict.")

# ---- Theme B: Component inventory & canonical revisions — C2GIS-001/002 decomposed (20) ----
B = OWN_F
add("QUEUED", B, "Inventory every repository named or containing CuteCity C2 components with path, git state and HEAD revision",
    "Known candidates: ~/workspace/gis, ~/workspace/shambhala, ~/workspace/restored/shambhala, ~/workspace/ctcc-router, ~/workspace/tentacle-corp. Acceptance: the inventory covers every candidate with a HEAD hash or an explicit no-git verdict; probe format per C2X-009.")
add("QUEUED", B, "Inventory every binary and deployed Worker named for CuteCity C2, ODIN and SHAMBHALA with deploy evidence",
    "Candidates from the record: ctcc-router Worker (deployed, ledger seq 85), odin-map Worker, saltspring-slasher-2026 (Salt Spring board's component, excluded with reason). Acceptance: each entry carries a deploy receipt, a wrangler record or a not-deployed verdict; zero entries rest on a directory name alone.")
add("QUEUED", B, "Inventory every document named CuteCity C2, ODIN and SHAMBHALA in the workspace and Drive records",
    "Known: the C2GIS WO page, gis AUDIT-APPLICATION.md + REDTEAM.md, shambhala PRESERVATION.md / RECEIPTS.md / SPREE-SUMMARY-A1.md / SPREE-REDTEAM-A2.md, restored/shambhala MERGE-REPORT.md, odin BENCHMARK-2026-10-05.md, the recovery dossier. Acceptance: the inventory lists each with path, date and one-line role; documents claimed but not located are listed as missing, not dropped.")
add("QUEUED", B, "Determine the canonical revision of the gis workspace and record what changed since the 2026-10-10 audit",
    "Audit applied at 5840a9d, pass cc69b0f (2026-10-10); HEAD at wave 19 grounding was 2ca2713 ('cute-city-geospatial: city mapping outputs'). Acceptance: the record names HEAD, the commit count and subject list between cc69b0f and HEAD, and flags any audited file touched since the audit.")
add("QUEUED", B, "Determine the canonical revision of the shambhala live tree from its git state and RECEIPTS.md",
    f"Source tree: {SHAM} (13 crates, organelles/, PRESERVATION.md, RECEIPTS.md). Acceptance: the record names the HEAD hash or the no-git verdict, the working-tree state, and whether RECEIPTS.md's last receipt matches the tree as found.")
add("QUEUED", B, "Determine the canonical revision of the restored shambhala merge from its signed MANIFEST.jsonl",
    f"Source: {RSHAM} (MANIFEST.jsonl + .sig, MERGE-REPORT.md). Acceptance: the manifest signature verifies with pl wsign, the manifest's entry count and tree file count reconcile, and the merge's base revisions are named.")
add("QUEUED", B, "Determine the canonical revision of the ctcc-router Worker from its repo state and the ledger ship record",
    "Ledger seq 85 records the ship (migration 0002, /positions + /devices, 40/40 tests) and a HEARTBEAT_SECRET rotation. Acceptance: the record names the repo HEAD, whether the deployed script hash is recoverable, and the gap if it is not.")
add("QUEUED", B, "Determine the canonical revision of the odin-map frontend from the infra directory's wrangler and build records",
    "tentacle-corp/infra/odin-map: worker.js, wrangler.toml, build-inline.mjs, static/. Acceptance: the record names the source revision or the no-revision verdict, the build command the inline script performs, and the deployed bundle's hash if recoverable.")
add("QUEUED", B, "Inventory the shambhala-dig directory and record its relationship to the shambhala trees",
    "~/workspace/shambhala-dig exists beside the two shambhala trees with no board record. Acceptance: the inventory lists its top-level contents, dates and any manifest; the relationship verdict is one of source / dig-evidence / duplicate / unknown, with the evidence cited.")
add("QUEUED", B, "Inventory the shambhala-review2-17 directory and record its relationship to the shambhala trees",
    "~/workspace/shambhala-review2-17 exists with no board record. Acceptance: the inventory lists its contents and provenance evidence; the relationship verdict follows the same four-way scheme as the dig inventory, and review findings in it are routed to the claim register, not silently adopted.")
add("QUEUED", B, "Inventory the gis workspace's non-crate directories (cas, cute-city-geospatial, mirrors, organelles, packs, restored, sites) with roles",
    f"{GIS} root holds cas/, cute-city-geospatial/, mirrors/, organelles/, packs/, restored/, sites/ beside crates/. Acceptance: each directory gets a role line and a file count; any directory whose role cannot be evidenced is recorded UNKNOWN, not guessed.")
add("QUEUED", B, "Verify the gis workspace member list against the crates directory and record any crate missing from the workspace",
    "Workspace Cargo.toml declares members = [\"crates/*\"]; crates/ holds 18 directories at grounding. Acceptance: the member list from cargo metadata and the directory list reconcile exactly; a directory excluded from the build is named with the mechanism.")
add("QUEUED", B, "Record the canonical-revision table for all C2 components as the C2GIS-002 deliverable",
    "Acceptance: the table carries one row per component (gis, shambhala live, shambhala restored, ctcc-router, odin-map, plus dig/review dirs) with revision, evidence pointer and ternary confidence; rows that could not be determined say UNKNOWN with the missing input named.")
add("QUEUED", B, "Verify the odin-map BENCHMARK-2026-10-05 claims against the current frontend and record which still hold",
    "The benchmark predates the seq-85 backend ship by a day and the current frontend state is unverified. Acceptance: each benchmark claim is re-probed or marked stale with the reason; the record never carries a benchmark number as current state.")
add("QUEUED", B, "Inventory the gis organelles directory and record how gis organelles differ from shambhala organelles",
    "Both trees carry an organelles/ concept (gis/organelles vs shambhala/organelles with manifest+execution pairs). Acceptance: the inventory lists the gis organelles with their manifest state and states the relationship verdict (shared format / separate systems / unknown) from file evidence.")
add("QUEUED", B, "Inventory the gis cas directory and record the content-addressed store's role in the suite",
    "AUDIT-APPLICATION R-3: CAS digests are self-verifying (the digest IS the address). Acceptance: the inventory states the CAS's entry count, digest algorithm evidence and which crates read or write it; an unreferenced CAS is recorded as such.")
add("QUEUED", B, "Inventory the gis restored directory and record what was restored into the workspace and when",
    f"{GIS}/restored sits inside the workspace beside the crates it may duplicate. Acceptance: the inventory names its top-level contents and dates and states per-entry whether a crates/ counterpart exists; nothing is merged or deleted by this item.")
add("QUEUED", B, "Record the component-boundary verdict: which trees are CuteCity C2 components and which are neighbours",
    "Neighbours on the record: skidzontheblock (game), coombs client delivery, saltspring event applet, Park Send Wreck. Acceptance: the verdict lists every inventoried tree as component or neighbour with the deciding evidence; boundary disputes stay as preserved forks, per C2GIS-009's rule.")
add("QUEUED", B, "Verify the C2GIS-001 inventory completeness against the hypertimeline recovery manifest's GIS references",
    "The stolen-code recovery manifest (ledger seq 250) lists missing GeoJSON data among its gaps. Acceptance: every GIS-named gap in the recovery manifest is either located by the inventory or carried as an open missing entry; the count of each is stated.")
add("SPECIFIED", B, "Specify the C2 component register format: name, path, revision, role, owner track and verification state per component",
    "Acceptance: the format is stated once, the register is populated from Themes A–B verdicts only, and every entry's verification state uses the 10-state ladder vocabulary without promotion.")

# ---- Theme C: gis workspace core verification (24) ----
C = OWN_F
add("QUEUED", C, "Re-run the gis workspace build at HEAD and record the result against the audit-era build state",
    f"{GIS} HEAD 2ca2713 at grounding; audit era 5840a9d/cc69b0f. Acceptance: cargo build --workspace --offline completes or fails with the failing crate named; the result is recorded with the exact HEAD hash, never as a bare 'builds fine'.")
add("QUEUED", C, "Re-run the gis workspace test suite at HEAD and reconcile the count with any recorded baseline",
    "No test-count baseline for gis exists in the record (the 218 figure belongs to the SHAMBHALA recovery claim). Acceptance: the run reports passed/failed per crate; the total becomes the C2 baseline, and any failure is filed as a defect item, not edited away.")
add("QUEUED", C, "Verify geo_core's public surface (coordinates, tracks, ingest validators) against its crate documentation",
    "AUDIT-APPLICATION: geo_core = coordinates, tracks, ingest validators; gis_redteam runs geo_core::validate. Acceptance: every documented public item exists in the source at HEAD, and every validator named in REDTEAM.md maps to a source function; mismatches are listed, not smoothed.")
add("QUEUED", C, "Re-run the geo_core validator property tests and record the labelled invariants",
    "Audit R-7: geo_core::validate tests are labelled PROPERTY (ingest-boundary invariants). Acceptance: the property tests pass at HEAD with the invariant list restated from the test names; a relabelled or deleted invariant is flagged as a policy breach per the audit's own rule.")
add("QUEUED", C, "Re-run the gis_redteam battery and verify all ten fixed attack shapes are still rejected",
    "Audit R-1/R-7: the battery replays 10 fixed attack shapes against the production validators; results are class_scope: instance-only. Acceptance: 10/10 shapes rejected at HEAD, each result recorded instance-only; an accepted shape becomes a defect item with the shape named.")
add("QUEUED", C, "Verify the battery_covers_ten_cases change-detection guard still counts the battery at ten",
    "Audit R-7 names battery_covers_ten_cases as the guard against silent battery shrinkage. Acceptance: the guard test exists and passes at HEAD; if the battery has grown or shrunk, the guard's state and the new count are both recorded.")
add("QUEUED", C, "Audit the gis workspace for post-audit changes to REDTEAM.md's rigor-scope section",
    "Audit R-1/R-10: the rigor-scope section and SUPERSEDED-BY-BYPASS mirroring were written in the audit motion (cc69b0f). Acceptance: a diff of REDTEAM.md between cc69b0f and HEAD shows no silent rigor edits, or each edit is listed with its commit.")
add("QUEUED", C, "Verify the REDTEAM.md catch/can't-catch table for all seven defenses against the current validator source",
    "Audit R-2 added the table for 7 defenses (NaN/inf, region containment, teleport, timestamp monotonicity, pack digests, CAS verify, mirror log). Acceptance: each row is checked against the HEAD source; a row whose bound no longer matches the code is recorded as documentation drift with the correct bound stated.")
add("QUEUED", C, "Re-run the coombs validate_all gate tests and verify Reject verdicts still become errors",
    "Audit R-6: coombs::validate_all() gates place data; Reject verdicts become errors; detector, consumer and gate live in the same system. Acceptance: the gate tests pass at HEAD and a synthetic Reject case demonstrably errors; the consumer path is named.")
add("QUEUED", C, "Verify the gis_api crate's route surface against its consumers in the workspace",
    "gis_api is the workspace's API crate; its consumers are not recorded. Acceptance: the route list is extracted from source, each route is matched to a caller or marked uncalled, and uncalled routes are recorded as such — not removed.")
add("QUEUED", C, "Verify the route crate's routing outputs against a fixed origin-destination fixture set",
    "The route crate's correctness has no recorded fixture verdict. Acceptance: a named fixture set runs with per-pair results recorded (distance/time/path hash); fixtures live in the repo so the run is reproducible, and failures are defect items.")
add("QUEUED", C, "Verify the poi crate's point-of-interest records against the sites data they describe",
    "poi sits beside sites/ (coombs.svg, saltspring/) and the coombs/saltspring data crates. Acceptance: every poi record resolves to a source record or is listed as dangling; the dangling count is stated, not zeroed by deletion.")
add("QUEUED", C, "Verify the ortho crate's imagery inputs and record their provenance",
    "ortho's inputs are not described in the audit. Acceptance: the input inventory names each imagery source with its origin (open data, mirror, supplied) or marks provenance UNKNOWN per record; no imagery is treated as estate-owned without evidence.")
add("QUEUED", C, "Verify map_export's export formats by round-tripping one fixture per format",
    "map_export's format list is taken from its source, not assumed. Acceptance: each format round-trips a fixture with a hash comparison of the re-imported geometry; lossy steps are named per format.")
add("QUEUED", C, "Verify the open_data crate's datasets against their upstream sources and licences",
    "open_data feeds mirrors (BCGN bboxes) and site data. Acceptance: each dataset carries an upstream name, a retrieval date and a licence or an UNKNOWN licence verdict; datasets without provenance are quarantined in the record, not deleted.")
add("QUEUED", C, "Verify the client_template crate renders a working client from the template inputs",
    "client_template is the template the Coombs and Salt Spring deliveries derive from. Acceptance: a template instantiation builds and serves its map locally with the steps recorded; template inputs that are actually hard-coded are listed as defects of the template claim.")
add("QUEUED", C, "Verify the palontour gis crate's interface with the PALANTOUR application track",
    "SSX-195 records palontour's gis crate as C2-side while the PALANTOUR app is Full-Send's. Acceptance: the crate's public interface is listed and the app's consumption point is named or marked unverified; no app behaviour is boarded here.")
add("QUEUED", C, "Verify the gis-organelles crate's organelle set against the organelle registry",
    "gis-organelles is a workspace member distinct from shambhala's organelles. Acceptance: each organelle in the crate is matched to a registry entry at its measured state (advertised/installed/reachable/proven) or listed as unregistered; states are never promoted.")
add("QUEUED", C, "Verify the gis_docs crate's documents against the workspace they describe",
    "gis_docs holds REDTEAM.md and the suite's docs. Acceptance: every doc's named crates/paths are checked against HEAD; stale references are listed per doc with the current truth beside them.")
add("QUEUED", C, "Verify the repomix_mine crate's role and record whether it is suite infrastructure or a leftover",
    "repomix_mine is a workspace member with no audit mention. Acceptance: the verdict cites its source and any callers; a leftover verdict is recorded with the evidence, and the crate is preserved either way (archive-don't-delete).")
add("QUEUED", C, "Reconcile the gis Cargo.lock at HEAD with the workspace member set",
    "Acceptance: cargo metadata's package list and Cargo.lock reconcile exactly; a package in the lock with no member or source path is named with its origin (crates.io / git / path).")
add("QUEUED", C, "Record the audit-staleness verdict for the gis workspace: which AUDIT-APPLICATION findings still hold at HEAD",
    "The audit is dated 2026-10-10 at 5840a9d/cc69b0f; HEAD is 2ca2713. Acceptance: findings R-1..R-12 are each marked holds / superseded / unknown at HEAD with the checking evidence; the verdict never inherits the audit as current state.")
add("QUEUED", C, "Decompose the AUDIT-APPLICATION R-11 UNKNOWN list into individually tracked verdict items",
    "R-11 is the audit's explicit UNKNOWN list; its contents are not boarded anywhere. Acceptance: each R-11 entry becomes a named item in the C2 record with its resolution path (probe, document or Zack decision); the count of entries is stated.")
add("SPECIFIED", C, "Specify the gis regression gate: build, test suite, redteam battery and guard test as one named command sequence",
    "Acceptance: the gate is specified as an exact command sequence with expected counts from the C2 baseline; a future run reports pass/fail per stage against those counts, and threshold values are caller-supplied, never baked in.")

# ---- Theme D: Ingest boundary & validators (16) ----
D = OWN_F
add("QUEUED", D, "Test the NaN/inf rejection validator against malformed coordinate fixtures",
    "Audit R-2: NaN/inf rejection catches malformed input only. Acceptance: fixtures with NaN, +inf, -inf and missing coordinate fields are all rejected at the ingest boundary, and one honest fixture is accepted; results recorded per fixture class.")
add("QUEUED", D, "Test the region containment validator against in-region and out-of-region fixtures",
    "Audit R-2: region containment can't catch in-region lies. Acceptance: out-of-region fixtures are rejected, in-region fixtures pass the containment stage (and are recorded as passing containment only, not as truthful); the region definition's source is named.")
add("QUEUED", D, "Test the teleport detection validator at and around the 25 m/s threshold",
    "Audit R-2: teleport detection runs at the 25 m/s pedicab default, a tuning constant, not a measured adversary bound; sub-threshold drift is uncatchable by it. Acceptance: fixtures below, at and above the threshold produce the recorded verdicts, and the threshold's constant location in source is cited.")
add("SPECIFIED", D, "Specify the teleport threshold as a caller-supplied configuration value with no baked-in default verdict",
    "Per the estate policy directive (every policy value is a caller-supplied knob, no presets), the 25 m/s figure is a current constant, not a standard. Acceptance: the specification names the config path and the fail-closed behaviour when no threshold is supplied; the existing constant's behaviour is preserved until the change lands.")
add("QUEUED", D, "Test the timestamp monotonicity validator against fabricated-timeline fixtures",
    "Audit R-2: monotonicity can't catch consistent fabricated timelines. Acceptance: non-monotonic fixtures are rejected; a consistently fabricated monotonic timeline is recorded as passing this stage with the can't-catch bound restated — never reported as a detection success.")
add("QUEUED", D, "Verify the ingest validators the redteam battery exercises are the same functions production ingest calls",
    "Audit R-6/R-7: the battery runs the production validators (geo_core::validate). Acceptance: the call path from each ingest entry point to the validators is traced in source; any second, divergent validator implementation is filed as a defect with both paths named.")
add("QUEUED", D, "Inventory every ingest entry point into the gis workspace with its validator chain",
    "Entry points are taken from source (gis_api routes, crate ingest functions, pack loading), not from docs. Acceptance: each entry point lists the validators it runs in order; an entry point running no validators is named as an unguarded boundary.")
add("QUEUED", D, "Test track ingest with a synthetic GPS track containing one spoofed segment",
    "Threat model (REDTEAM.md): spoofed GPS tracks. Acceptance: the spoofed segment's verdict per validator is recorded (rejected, flagged or passed), and a passed verdict is written up as the measured bound of the boundary — not hidden.")
add("QUEUED", D, "Test forged map feature submissions against the place-data validation gate",
    "Threat model: forged map features; coombs::validate_all() is the recorded gate. Acceptance: forged fixtures (bad geometry, bad provenance, duplicate identity) each get a recorded verdict; a fixture that passes becomes a defect item naming the missing check.")
add("QUEUED", D, "Verify validator verdicts are ternary-safe: no validator emits an unlabelled pass for unexamined input",
    "The suite's epistemics are typed (proven/claimed/unknown). Acceptance: each validator's verdict type is inspected; inputs a validator does not examine are shown to yield an explicit unknown/unexamined verdict or are listed as silent-pass defects.")
add("QUEUED", D, "Measure validator throughput on a fixed track corpus and record the baseline",
    "No performance baseline exists for the ingest boundary. Acceptance: a named corpus runs with tracks/second and per-validator timing recorded at HEAD; the numbers are a baseline for comparison, not a pass/fail claim.")
add("QUEUED", D, "Test validator behaviour on empty, single-point and duplicate-point tracks",
    "Degenerate tracks are the classic ingest edge. Acceptance: each degenerate class gets a recorded verdict (accept/reject/error) and any panic or unwrap failure is filed as a defect with the fixture attached.")
add("QUEUED", D, "Test validator behaviour on tracks crossing the region boundary mid-track",
    "Region containment per-point vs per-track is not recorded. Acceptance: the fixture's verdict shows which semantics the code implements; the semantics are written into the boundary record so the behaviour is specified, not discovered by users.")
add("QUEUED", D, "Verify ingest rejects are logged with the validator name and reason in a queryable form",
    "A reject that leaves no record cannot be audited. Acceptance: a rejected fixture produces a log/record entry naming validator + reason; if rejects are silent, that is filed as an observability defect with the entry points listed.")
add("QUEUED", D, "Reconcile the validator set in REDTEAM.md with the validator set in geo_core source at HEAD",
    "REDTEAM.md describes the audit-era boundary. Acceptance: the two sets reconcile by name; validators in source but not in the doc (and vice versa) are listed as drift with the correct set stated.")
add("QUEUED", D, "Record the ingest-boundary verdict for C2GIS: which C2GIS-003/006 requirements the boundary demonstrably meets",
    "Acceptance: the verdict maps each demonstrated property to its test evidence in this theme; properties without a test stay UNKNOWN in the verdict, never promoted by the audit's age.")

# ---- Theme E: Offline packs, mirrors & provenance — C2GIS-006 decomposed (16) ----
E = OWN_F
add("QUEUED", E, "Verify the saltspring-demo-z10-12.gispack manifest against the pack contents by blake2b digest",
    f"Pack: {GIS}/packs/saltspring-demo-z10-12.gispack; audit R-8: digests detect accidental corruption and tampering by a party who can't rewrite the manifest. Acceptance: every manifest entry's digest recomputes and matches, or the mismatching entries are listed by name.")
add("QUEUED", E, "Test a whole-pack rewrite against the unsigned manifest and record the detection outcome",
    "Audit R-8: the manifest is UNSIGNED, so a whole-pack rewrite is silent; pack publisher authenticity is UNKNOWN. Acceptance: a scratch copy with a rewritten manifest + contents is presented to the read path and the outcome recorded verbatim (accepted silently or rejected, and by what check); the real pack is never modified.")
add("SPECIFIED", E, "Specify pack manifest signing for offline_packs with caller-supplied keys and fail-closed verification",
    "Closes the R-8 gap as a design: signature over the manifest, verification on the read path, no baked-in keys or trust defaults (policy values are caller-supplied). Acceptance: the specification names the signed bytes, the key custody options and the unsigned-pack behaviour; existing packs keep working under the recorded migration rule.")
add("QUEUED", E, "Verify the offline pack read path is the only verification point and record what happens on unverified paths",
    "Audit R-8: verification happens only on the read path. Acceptance: every code path that consumes pack contents is listed; a path that consumes without verifying is filed as a defect with the path named.")
add("QUEUED", E, "Correct and re-verify the offline_packs integrity wording in source docs at HEAD",
    "Audit R-8 fixed the docstring to 'INTEGRITY, NOT TAMPER-EVIDENCE' in the audit motion. Acceptance: the wording at HEAD still matches the corrected claim, or the regression is recorded with the commit that reintroduced the overclaim.")
add("QUEUED", E, "Verify the tileset.json pack descriptor against the tiles it references",
    f"{GIS}/packs/tileset.json sits beside the demo gispack. Acceptance: every referenced tile resolves (file or URL pattern) or is listed as dangling with the reference text; the descriptor's zoom range is checked against the pack's z10-12 claim.")
add("QUEUED", E, "Reconcile the mirror-log with the two BCGN bbox mirrors and record per-mirror provenance",
    f"{GIS}/mirrors/: bcgn_coombs_bbox.json, bcgn_saltspring_bbox.json, mirror-log.json. Acceptance: each mirror's log entries, retrieval date and upstream (BC Geographical Names) reconcile; a mirror with no log entry is recorded as unprovenanced.")
add("QUEUED", E, "Test poisoned mirror data against the mirror consumers and record the verdicts",
    "Threat model: poisoned mirror data; audit R-2: the mirror log can't catch wrong-but-well-formed mirror data. Acceptance: a well-formed-but-wrong fixture is fed through the mirror path in scratch and the consumer verdicts recorded; acceptance of the fixture is written up as the measured bound.")
add("QUEUED", E, "Inventory the coordinate reference system of every C2 layer and dataset in a CRS register",
    "C2GIS-006 asks for coordinate systems per layer. Sources: gis crates, sites data, packs, shambhala layers. Acceptance: the register names each layer/dataset with its CRS from file evidence (EPSG code, proj string or GeoJSON default); layers with no CRS evidence are UNKNOWN, never assumed WGS84.")
add("QUEUED", E, "Verify GeoJSON outputs honour the recorded CRS by round-tripping a known control point per dataset",
    "Acceptance: one named control point per dataset (a ferry terminal, a known intersection) round-trips within a stated tolerance; the tolerance is caller-supplied in the test invocation and the measured residuals are recorded per dataset.")
add("QUEUED", E, "Inventory data provenance for every layer in the saltspring site dataset",
    f"{GIS}/sites/saltspring holds the event-island dataset the Salt Spring board consumes (SSX found it island-general, event layer missing). Acceptance: each file carries a provenance line (source, date, licence) or an UNKNOWN verdict; the missing event layer is recorded as a gap owned by the SSX board, not filled here.")
add("QUEUED", E, "Inventory data provenance for the coombs site dataset and the coombs.svg artifact",
    f"{GIS}/sites/coombs.svg + the coombs/coombs_data crates. Acceptance: per-file provenance lines or UNKNOWN verdicts; the svg's generator (crate, hand-made, export) is determined from evidence or recorded UNKNOWN.")
add("QUEUED", E, "Verify CAS-stored artifacts cited by packs and mirrors still resolve to their digests",
    "Audit R-3: CAS digests are self-verifying. Acceptance: every CAS reference from packs/mirrors is resolved and re-digested; unresolvable or mismatching references are listed by digest prefix — the CAS itself is never pruned by this item.")
add("QUEUED", E, "Record the access boundary of every C2 dataset: who can read, who can write, what gate enforces it",
    "C2GIS-006 asks for access boundaries for layers; the privacy directive (ledger seq 83) sets the suite PRIVATE. Acceptance: the record lists per-dataset read/write paths and the enforcing mechanism (secret gate, filesystem, none); a dataset with no enforcing mechanism is named as an open boundary.")
add("QUEUED", E, "Test offline pack loading with a corrupted single tile and record the failure mode",
    "Acceptance: a scratch pack with one corrupted tile either fails with a named error at load or loads with the corruption surfaced; a silent partial render is filed as a defect with the tile named.")
add("QUEUED", E, "Record the C2GIS-006 verdict: coordinate systems, provenance and access boundaries as one signed inventory",
    "Acceptance: the inventory consolidates this theme's registers with per-entry ternary states; it is signed with pl wsign and its sha256 recorded; entries still UNKNOWN carry their missing input by name.")

# ---- Theme F: ODIN contract & CoT acceptance — C2GIS-004/005 decomposed (22) ----
F = OWN_T
add("SPECIFIED", F, "Specify the C2-side ODIN acceptance contract: what the odin goal must demonstrate for the C2 board to mark the map path proven",
    "Owner of the fix and proof: goal_a3ce043c0f26 (odin-map-screenshot-verification). Acceptance: the contract names the chain stages (synthetic heartbeat ingest, CoT materialization, ?format=cot response, rendered marker, screenshot evidence) and the artifact each stage must produce; the goal's own steps are not duplicated here.")
add("QUEUED", F, "Reproduce the recorded ODIN CoT-format gap against the current frontend and record the exact failure",
    "Goal record: the odin-map frontend never requests CoT format. C2GIS-005 asks reproduce-or-refute. Acceptance: the reproduction names the frontend revision, the request the frontend actually makes, and the response it renders; a refutation (gap already closed) is recorded with the same evidence standard.")
add("QUEUED", F, "Capture the ctcc-router /positions response contract as a fixture from a synthetic device set",
    "Ledger seq 85: migration 0002 added the heartbeat_points query layer with /positions + /devices (40/40 tests at ship). Acceptance: the fixture records the response shape for a named synthetic set in a scratch deployment; production data is never used as a fixture.")
add("QUEUED", F, "Capture the ctcc-router /devices response contract as a fixture from a synthetic device set",
    "Acceptance: the fixture records the /devices response shape for the same synthetic set as the /positions fixture, including the empty-set response; shape drift from the seq-85 record is listed, not patched over.")
add("QUEUED", F, "Verify the CoT materialization output schema against the frontend's parser expectations",
    "The gap is a format contract question: what ?format=cot emits vs what the frontend can consume. Acceptance: the emitted CoT document for a synthetic point is captured and each field the frontend reads is checked present and typed; missing fields are listed as the contract delta.")
add("QUEUED", F, "Verify a synthetic field event reaches a visible map marker in a local harness, stage by stage",
    "C2GIS-004's data path, run at the C2 boundary with the staged minimal fix applied in scratch only. Acceptance: each stage (ingest accepted, point stored, CoT emitted, marker rendered) is evidenced separately; the stage that breaks, if any, is the recorded result — the chain is never reported as a single pass/fail.")
add("QUEUED", F, "Drill the ODIN lock screen: verify zero pre-unlock DOM leakage of map data",
    "Ledger seq 91: the builder was instructed hard lock screen, zero pre-unlock DOM leakage, status panel behind unlock. Acceptance: the locked page's DOM/network record shows no position data, no tile requests carrying points and no status payload; any leak is a defect with the leaked node named.")
add("QUEUED", F, "Drill the ODIN secret gate: verify unauthenticated requests to every route fail closed",
    "Ledger seqs 83/85: router + heartbeat fail-closed secret-gated, ALL routes including /health tightened. Acceptance: a route census probes each route without credentials and records fail-closed responses; any route answering without the secret is a named defect.")
add("QUEUED", F, "Verify the ODIN frontend renders heartbeat positions on the Leaflet dark console from the fixture set",
    "Acceptance: the fixture positions render as markers at the fixture coordinates on the CARTO dark console, verified from the rendered DOM (marker count + positions), not from a screenshot impression.")
add("QUEUED", F, "Verify the ODIN frontend's device list against the /devices fixture",
    "Acceptance: every fixture device appears with its fixture identity and last-seen values; a device present in /positions but absent in the list (or vice versa) is recorded as a contract inconsistency.")
add("QUEUED", F, "Test the ODIN frontend with zero position rows and record the empty-state behaviour",
    "Production truth: heartbeat_points = 0 rows ever. Acceptance: the empty state renders without errors and states emptiness honestly (no fabricated demo points); demo data, if any exists, is inventoried as a separate defect-risk item.")
add("QUEUED", F, "Test the ODIN frontend with a stale position (old timestamp) and record the staleness presentation",
    "Acceptance: the stale fixture's presentation is recorded (greyed, labelled, or indistinguishable); if indistinguishable from live, that is recorded as an operator-safety defect with the fixture cited.")
add("QUEUED", F, "Verify the odin-map PWA offline behaviour: cached shell, tile absence and recovery on reconnect",
    "The seq-85 spec: brand system + Leaflet/CARTO dark console + PWA offline. Acceptance: offline load serves the shell, the no-tile state is explicit, and reconnect restores data without a manual reload — or each failure is recorded per leg.")
add("QUEUED", F, "Reconcile the odin-map wrangler configuration with the deployed Worker's recorded bindings",
    "wrangler.toml lives in tentacle-corp/infra/odin-map. Acceptance: bindings (D1, KV, routes, secrets by name only) reconcile between the file and the deploy record; a binding in one but not the other is listed as drift.")
add("QUEUED", F, "Verify the build-inline.mjs build produces the deployed bundle structure from source",
    "Acceptance: a local build runs and its output file set is diffed against the recorded deployed structure; unbuildable source is recorded as a source-recovery defect, feeding Theme B's canonical-revision table.")
add("QUEUED", F, "Record the frontend component inventory of the odin-map build, settling what the city-012 claim could refer to",
    "SSX-111 owns the Slasher reuse verdict; C2 owns the component. Acceptance: the inventory names the frontend's separable components (map console, lock screen, status panel, PWA shell) with file evidence; whether any is packaged for reuse is stated as proven or unknown.")
add("QUEUED", F, "Test the ODIN status panel behind unlock with synthetic device states",
    "Ledger seq 91: status panel behind unlock. Acceptance: each synthetic state (online, stale, never-seen) renders its recorded presentation; states the panel cannot represent are listed as panel gaps.")
add("QUEUED", F, "Verify heartbeat ingest rejects a malformed synthetic event at the router boundary",
    "Acceptance: malformed fixtures (bad coordinates, missing device id, stale/future timestamps) each get a recorded router verdict; an accepted malformed event is a defect naming the missing check — production ingest is never fed fixtures.")
add("QUEUED", F, "Verify heartbeat ingest rejects an unauthenticated synthetic event at the router boundary",
    "Acceptance: the same fixture set without the secret is refused on every ingest route; the refusal shape (status, body) is recorded per route for the contract file.")
add("QUEUED", F, "Record the ODIN map's tile-source dependency and its offline/privacy consequences",
    "CARTO tiles are an external dependency of a PRIVATE surface. Acceptance: the record names the tile endpoints the frontend calls, what data those calls disclose (viewport, zoom, IP) and the recorded mitigation or the explicit unmitigated verdict.")
add("QUEUED", F, "Reconcile the seq-85 '40/40 tests' router record with the ctcc-router test suite at HEAD",
    "Acceptance: the suite runs and the count is recorded; drift from 40 is explained per test (added/removed/renamed) — the ledger figure is never restated as current without the run.")
add("QUEUED", F, "Record the C2GIS-004/005 verdict: the synthetic-event-to-marker chain and the CoT gap, each stage ternary-tagged",
    "Acceptance: the verdict consolidates this theme stage by stage (proven/claimed/unknown) and names goal_a3ce043c0f26 as the owner of the remaining fix + screenshot proof; no stage is promoted on the strength of another stage's evidence.")

# ---- Theme G: Heartbeat ingest interface (10) ----
G = OWN_F
add("QUEUED", G, "Record the heartbeat ingest interface contract: endpoints, payload fields and auth, from the ctcc-router source",
    "Acceptance: the contract is extracted from source at the recorded HEAD and each field's type/optionality is cited to a source location; fields the source accepts but the contract record omits count as defects of the record.")
add("QUEUED", G, "Census the heartbeat D1 tables and record the live row counts without reading payload content",
    "Record baseline: heartbeat_log = 2 rows (Oct 6 smoke), heartbeat_points = 0 rows ever. Acceptance: a count-only probe (no payload read) confirms or corrects both figures with the probe date; the correction, if any, is ledgered by the owning track.")
add("QUEUED", G, "Record the producer-absence verdict: no C2 item treats the GPS producer or HEARTBEAT_SECRET as C2's to deliver",
    "The producer is the Fourthwheel/APK track's; HEARTBEAT_SECRET is Zack-side (GPS-PRODUCER board row). Acceptance: the verdict names both owning paths; C2's synthetic fixtures are specified to run against scratch state so the producer's absence never blocks C2 verification.")
add("QUEUED", G, "Build the synthetic heartbeat producer fixture for C2 testing with named device identities",
    "Acceptance: the fixture emits the contract's payload shape for at least two named synthetic devices at a caller-supplied rate; it is clearly labelled synthetic in every field that reaches a store, and it cannot target the production endpoint by default (fail-closed target config).")
add("QUEUED", G, "Verify migration 0002's heartbeat_points schema against the live D1 schema",
    "Ledger seq 85 records migration 0002 as the query layer's basis. Acceptance: the live schema and the migration file reconcile column by column; drift is listed with the migration that caused it or recorded as unexplained.")
add("QUEUED", G, "Test the /positions query layer's time-window behaviour with synthetic points at window edges",
    "Acceptance: points just inside, at and outside the window boundary produce the recorded inclusion verdicts; the window's default value is cited from source and treated as a caller-supplied knob in the record, not a standard.")
add("QUEUED", G, "Test the /devices query layer's last-seen aggregation with synthetic multi-point devices",
    "Acceptance: a device with several synthetic points reports the newest as last-seen; a device with points only outside the window gets the recorded verdict (listed stale or omitted), stated per the source's actual semantics.")
add("QUEUED", G, "Verify the heartbeat ingest's deduplication behaviour with a repeated synthetic event",
    "Acceptance: the same event submitted twice yields the recorded outcome (one row, two rows, or replace) with the mechanism cited from source; the outcome is written into the interface contract either way.")
add("QUEUED", G, "Record the heartbeat data-retention state: what accumulates, what is pruned, what is UNKNOWN",
    "Acceptance: the record names the retention behaviour per table from source or marks it UNKNOWN; no pruning is implemented by this item (append-only doctrine) — a retention gap is a decision record for Zack, not a silent cron.")
add("QUEUED", G, "Cross-reference the heartbeat interface with the Fourthwheel uplink organelle record and record the seam",
    "Fourthwheel's uplink (organelle #7) was proven absent in the WO-14 verification; the router side is live. Acceptance: the seam record states exactly what the uplink must send (contract version, auth, endpoint) from the router's side, so the Fourthwheel track builds against a named target.")

# ---- Theme H: SHAMBHALA festival-logistics C2 (22) ----
H = OWN_F
add("QUEUED", H, "Re-run the shambhala live tree's test suite and reconcile the count with the recovery record's 218 tests",
    "Ledger seq 250 records 'S.H.A.M.B.A.L.A. (festival logistics C2, 10 organelles, 218 tests)' from the stolen-code recovery manifest — a claim, never re-verified. Acceptance: the suite runs at the recorded tree state with passed/failed per crate; the 218 figure is confirmed, corrected or marked unverifiable with the reason.")
add("QUEUED", H, "Reconcile the organelle count: 11 manifest+execution pairs on disk against the claimed 10 organelles",
    f"{SHAM}/organelles holds pairs for astar, eta, gesture, layers, odin-svc, offline, ping, redteam, route, vehicles, zone = 11. Acceptance: each pair is listed; the eleventh is identified as (extra organelle / split / stale artifact) from MAPPING.md and manifest evidence, or the discrepancy stays recorded as unresolved.")
add("QUEUED", H, "Verify each shambhala organelle manifest against its execution record",
    "Acceptance: all 11 manifest+execution pairs are checked for mutual consistency (names, versions, hashes where present); pairs that disagree are listed with the disagreeing fields.")
add("QUEUED", H, "Compare the shambhala live tree with the restored merge file by file and record the divergence classes",
    f"Live: {SHAM}; restored: {RSHAM} (signed MANIFEST.jsonl, MERGE-REPORT.md). Acceptance: the comparison reports identical / live-only / restored-only / content-diverged counts with the diverged files named; neither tree is modified.")
add("SPECIFIED", H, "Specify the canonical-tree decision record for shambhala: live tree vs restored merge, with preservation of the loser",
    "The decision is Zack's or the owning track's; this item specifies the record, not the outcome. Acceptance: the record format names the deciding evidence (test runs, manifest verification, merge report) and the archive-don't-delete disposition of the non-canonical tree.")
add("QUEUED", H, "Verify the sham_odin and sham_odin_svc crates' relationship to the ODIN map system",
    "SHAMBHALA carries its own odin-named crates beside the tentacle ODIN map. Acceptance: the record states what sham_odin/sham_odin_svc implement and whether they share code, protocol or only a name with ODIN; a name-only verdict is a valid result and is stated as such.")
add("QUEUED", H, "Verify the sham_layers crate's layer model against the C2GIS-003 layer requirements record",
    "Acceptance: sham_layers' layer types are listed from source and mapped to the requirements record's layer catalogue; unmapped types and unimplemented requirement layers are both listed.")
add("QUEUED", H, "Verify the sham_vehicles and sham_routing crates against a synthetic festival movement fixture",
    "SHAMBHALA is a festival logistics C2 (parking/GIS per the recovery dossier). Acceptance: a synthetic vehicle set routes through sham_routing with per-vehicle results recorded; fixture data is synthetic only — no real event data exists in the record to use.")
add("QUEUED", H, "Verify the sham_offline crate's behaviour against the suite's offline requirements",
    "Acceptance: sham_offline's pack/cache mechanism is described from source and tested offline with a fixture; divergence from the gis offline_packs mechanism is recorded as two systems or one, with evidence.")
add("QUEUED", H, "Verify the sham_redteam battery's attack shapes against the gis_redteam battery's ten shapes",
    "Two redteam batteries exist in the suite. Acceptance: the shape lists are compared by name and target; overlap, shambhala-only and gis-only shapes are each listed — neither battery is assumed to subsume the other.")
add("QUEUED", H, "Verify the sham_rts crate's real-time claims against a synthetic event-rate fixture",
    "Acceptance: the fixture drives events at a caller-supplied rate and the crate's handling (ordering, drops, latency) is recorded per rate step; no real-time claim is carried beyond the measured rates.")
add("QUEUED", H, "Verify the sham_spatial crate's spatial primitives against the geo_core primitives for agreement",
    "Two spatial cores in one suite is a divergence risk. Acceptance: shared primitives (distance, containment, bearing) agree on a fixture set within a stated tolerance, or the disagreements are listed per primitive with both values.")
add("QUEUED", H, "Verify the sham_api crate's surface against its consumers (sham_webui and external callers)",
    "Acceptance: sham_api's routes/handlers are extracted from source and each is matched to a caller or marked uncalled; uncalled handlers are recorded, not removed.")
add("QUEUED", H, "Verify the sham_webui frontend's data path from sham_api to a rendered map element",
    "Acceptance: one synthetic record is traced from API response to rendered element in a local harness, stage by stage; the breaking stage, if any, is the recorded result.")
add("QUEUED", H, "Verify the sham_domain crate's festival-logistics entities against the recovery dossier's description",
    "The dossier describes Shambhala as a parking/GIS system. Acceptance: sham_domain's entity list is extracted and each entity is tagged dossier-supported or code-only; dossier concepts with no entity are listed as unimplemented concepts.")
add("QUEUED", H, "Verify the sham_organelles crate's runtime against the organelles/ manifest set",
    "Acceptance: the runtime loads each of the 11 manifests in a harness and the load verdict per organelle is recorded; a manifest the runtime cannot load is a defect naming the manifest.")
add("QUEUED", H, "Read the shambhala PRESERVATION.md and RECEIPTS.md and reconcile their claims with the tree as found",
    "Acceptance: every preservation/receipt claim is checked against the tree (files, hashes, dates); claims that no longer hold are listed as stale with the current truth beside them.")
add("QUEUED", H, "Read the SPREE-SUMMARY-A1 and SPREE-REDTEAM-A2 records and route their open findings into the claim register",
    f"{SHAM} root holds SPREE-SUMMARY-A1.md and SPREE-REDTEAM-A2.md. Acceptance: each open finding is either matched to a C2X item, entered in the claim register with a ternary tag, or recorded as closed with its closing evidence; zero findings are left unrouted.")
add("QUEUED", H, "Verify the shambhala AUDIT-APPLICATION findings against the live tree at its current revision",
    f"{SHAM} carries its own AUDIT-APPLICATION.md. Acceptance: its findings are each marked holds / superseded / unknown at the current tree state, mirroring the gis staleness verdict's standard; the audit is never inherited as current state.")
add("QUEUED", H, "Record the SHAMBHALA missing-data verdict from the recovery manifest's gap list",
    "Ledger seq 250: the recovery manifest lists missing GeoJSON data among the SHAMBHALA-era gaps. Acceptance: each GIS-data gap is checked against both trees and the gis workspace; located data is recorded with its path, still-missing data stays an open missing entry with the searched surfaces named.")
add("QUEUED", H, "Test shambhala's zone organelle (sham-zone) against a synthetic festival zone fixture",
    "Acceptance: a synthetic zone set (entry, parking, stage, restricted) is created and queried through the organelle's execution path; per-zone verdicts are recorded and a zone type the model cannot represent is listed as a model gap.")
add("QUEUED", H, "Record the SHAMBHALA verdict: what the festival-logistics C2 demonstrably does today, ternary-tagged per crate",
    "Acceptance: the verdict consolidates this theme per crate (proven/claimed/unknown) from the theme's own test evidence only; the recovery record's summary sentence is never restated as the verdict.")

# ---- Theme I: Zones, layers, events & operator roles — C2GIS-003 decomposed (14) ----
I = OWN_F
add("SPECIFIED", I, "Specify the C2GIS-003 requirements record format: zones, layers, events and operator roles as separately verifiable sections",
    "Acceptance: the format names the evidence each section requires (source document, code model, organizer input) and the ternary state each requirement carries; a requirement with no evidence path is recorded as an open question, not a spec.")
add("QUEUED", I, "Recover the zone requirements from every C2 source and record them per component",
    "Sources: sham-zone organelle + sham_layers, gis region containment, the WO page, the recovery dossier. Acceptance: each component's zone concept is recorded in its own terms; a unified zone model is NOT imposed — divergences are the record's content.")
add("QUEUED", I, "Recover the layer requirements and compile the layer catalogue across gis and shambhala",
    "Acceptance: the catalogue lists every layer type named in either tree with its owning crate and data source; layers named in docs but absent in code (and vice versa) are listed as gaps in both directions.")
add("QUEUED", I, "Recover the event requirements: what counts as a field event in each C2 component",
    "Sources: heartbeat ingest contract (ODIN), sham_rts event model, gis track ingest. Acceptance: each component's event definition is recorded with its required fields; the three definitions are compared field by field and the deltas listed.")
add("QUEUED", I, "Recover the operator role requirements from the privacy directive, the lock-screen design and the code",
    "Roles evidenced: the operator (Zackary), Lucidota, synthetic test roles (C2GIS-007). Acceptance: each role's capabilities are recorded from an evidence source; a role that exists only as a code constant is tagged as such, and no role is invented for completeness.")
add("QUEUED", I, "Record the requirements gaps that only an organizer or Zack can settle, as named decision items",
    "Festival-logistics requirements (SHAMBHALA's event specifics) have no surviving brief in the record. Acceptance: each gap is stated as a question with the artifact it blocks; the items are marked as decision inputs, and no C2X item fabricates the missing brief.")
add("QUEUED", I, "Verify the gis region-containment regions against the zone requirements record",
    "Acceptance: each containment region in geo_core configuration is mapped to a requirements zone or listed as an orphan region; orphan regions are recorded with their coordinates, not deleted.")
add("QUEUED", I, "Verify the sham_layers layer stack renders in the recorded order with a synthetic layer set",
    "Acceptance: the synthetic stack renders with per-layer presence and order recorded from the rendered output; a layer that renders out of order or not at all is a defect naming the layer.")
add("QUEUED", I, "Test zone-boundary events: a synthetic event on a zone edge gets the recorded verdict from each component",
    "Acceptance: edge, just-inside and just-outside fixtures run through the zone-owning components; differing verdicts between components are recorded as a semantic divergence item, not averaged away.")
add("QUEUED", I, "Record the event-schema crosswalk between heartbeat events, gis tracks and shambhala events",
    "Acceptance: the crosswalk maps fields across the three event models, marking unmapped fields on both sides; a field that loses meaning in translation (units, CRS, timestamp basis) is flagged per field.")
add("QUEUED", I, "Verify operator-role enforcement points exist in code for each recorded role capability",
    "Acceptance: each capability in the role record is traced to an enforcement point (gate, check, secret) or listed as unenforced; unenforced capabilities are defects against the role record, stated plainly.")
add("QUEUED", I, "Record the layer-provenance requirement: every served layer must carry its Theme E provenance entry",
    "Acceptance: the requirement is written into the C2GIS-003 record with the check that enforces it (a layer without a provenance entry fails the record's own gate); existing layers' compliance count is stated.")
add("QUEUED", I, "Verify the cute-city-geospatial outputs (districts inventory, homing framework) against the layer catalogue",
    f"{GIS} HEAD commit 2ca2713 added cute-city-geospatial outputs (geo + triples + districts inventory + homing framework, signed). Acceptance: the outputs' districts/layers are mapped to the catalogue; outputs with no catalogue entry are recorded as a new layer family with provenance UNKNOWN until evidenced.")
add("QUEUED", I, "Record the C2GIS-003 verdict: requirements recovered, requirements missing, per section",
    "Acceptance: the verdict states per section (zones/layers/events/roles) what is evidenced, what is code-only and what is missing, with counts; missing sections name their decision items from this theme.")

# ---- Theme J: Permission boundaries & privacy — C2GIS-007 decomposed (12) ----
J = OWN_F
add("SPECIFIED", J, "Specify the synthetic-role test matrix for C2GIS-007: roles, surfaces and expected verdicts, all data synthetic",
    "Acceptance: the matrix names each role (unauthenticated, wrong-secret, operator-secret, per-surface synthetic roles) against each C2 surface with the expected fail-closed verdict; no production data or real credentials appear anywhere in the matrix.")
add("QUEUED", J, "Test the unauthenticated role against every C2 network surface and record per-surface verdicts",
    "Surfaces: ctcc-router routes, odin-map, gis_api network surface if any. Acceptance: every route is probed and recorded; any surface answering with data is a named defect with the response class recorded (payloads themselves are not retained).")
add("QUEUED", J, "Test the wrong-secret role against every secret-gated C2 surface",
    "Acceptance: a well-formed but wrong secret is refused on every gated surface with the refusal shape recorded; a surface that distinguishes 'wrong secret' from 'no secret' in a way that leaks validity is noted as an oracle risk.")
add("QUEUED", J, "Test the operator role's full path on a scratch deployment: unlock, positions, devices, status panel",
    "Acceptance: the operator path completes on scratch/synthetic state with each stage evidenced; a stage that only works against production state is recorded as an untestable-surface defect.")
add("QUEUED", J, "Verify the odin-map lock screen cannot be bypassed by direct route or asset requests",
    "Ledger seq 91 records the lock-screen implementation. Acceptance: direct requests for the app's data-bearing routes/assets while locked return the recorded refusal; any asset that carries position data pre-unlock is a named defect.")
add("QUEUED", J, "Verify no C2 surface serves the suite's data over a public, ungated route",
    "Privacy directive (seq 83): PRIVATE, private-by-default. Acceptance: the surface census from Theme B is checked route by route for a gate; the verdict lists gated and ungated counts, and ungated data routes are defects, not surprises.")
add("QUEUED", J, "Verify C2 secrets are referenced by name only in every repo and record any plaintext exception as a defect",
    "Names in the record: HEARTBEAT_SECRET and the router/odin secrets. Acceptance: a scrub of the C2 trees for secret-shaped values reports per-tree clean or names the exception file (value never printed); exceptions route to the owning track's vault process.")
add("QUEUED", J, "Test synthetic role boundaries inside the gis workspace: pack loading and mirror writing as privileged operations",
    "Acceptance: the operations that mutate suite state (pack creation, mirror update, CAS writes) are listed with their enforcing mechanism or marked unenforced; unenforced mutators are recorded as boundary gaps with the operation named.")
add("QUEUED", J, "Verify the shambhala webui/api boundary with synthetic roles from the C2GIS-007 matrix",
    "Acceptance: sham_webui + sham_api are probed in a local harness with the matrix roles; per-role verdicts are recorded and any role reaching data it should not is a named defect.")
add("QUEUED", J, "Record the tile-provider disclosure as a standing privacy exception with its mitigation options",
    "The ODIN frontend's CARTO tile calls disclose viewport data to a third party (Theme F record). Acceptance: the exception is written into the boundary record with options (self-hosted tiles via offline_packs, proxy, accept) as a decision input for Zack; no option is silently chosen.")
add("QUEUED", J, "Verify C2 logs and receipts contain no position payloads beyond their stated purpose",
    "Acceptance: the suite's log/receipt formats are inspected; payload-bearing fields are listed per format with their purpose, and a field with no stated purpose is recorded as an over-collection defect.")
add("QUEUED", J, "Record the C2GIS-007 verdict: permission boundaries as tested, per surface and role",
    "Acceptance: the verdict consolidates the matrix results with counts (surfaces × roles tested, failures named); untested combinations are listed as untested, never implied passed.")

# ---- Theme K: Offline behavior & recovery — C2GIS-008 decomposed (10) ----
K = OWN_F
add("QUEUED", K, "Test the odin-map's offline behaviour without assuming live synchronization exists, per C2GIS-008's own caution",
    "Acceptance: the test protocol states its sync assumptions as UNKNOWN before running; observed behaviour (queued, dropped or stale-marked events) is recorded as the finding, whichever it is.")
add("QUEUED", K, "Test gis offline pack usage end to end offline: load, render, query with network disabled",
    "Acceptance: the demo gispack drives a local map render and a layer query with networking off; each stage's result is recorded and any stage silently requiring network is a named defect.")
add("QUEUED", K, "Test shambhala's offline path (sham_offline) with network disabled and a synthetic zone fixture",
    "Acceptance: the fixture's zones/vehicles remain queryable offline per the recorded results; divergence from the gis pack path is written into the two-systems record from Theme H.")
add("QUEUED", K, "Drill recovery from a killed map process mid-session and record what state survives",
    "Acceptance: the drill records per-state-class survival (rendered state, queued events, operator inputs) after a hard kill and restart; lost classes are recorded as the measured recovery bound.")
add("QUEUED", K, "Drill recovery from a corrupted local pack cache and record the failure and repair path",
    "Acceptance: a scratch cache with a corrupted pack either re-verifies and repairs from the manifest or fails closed with a named error; a silent degraded render is a defect.")
add("QUEUED", K, "Test the heartbeat client's offline queueing behaviour as specified, without the production producer",
    "The real producer is the Fourthwheel track's and has never run. Acceptance: the router-side expectation for queued-then-flushed events is specified from the ingest contract and tested with the synthetic fixture; the APK's actual behaviour stays UNKNOWN and is recorded as such.")
add("QUEUED", K, "Record the suite's offline tile strategy verdict: packs, cache or none, per surface",
    "Acceptance: each map surface (odin-map, sham_webui, client deliveries) gets a stated offline tile source from evidence; surfaces with none are recorded as online-only, plainly.")
add("QUEUED", K, "Test map behaviour at pack zoom limits (below z10, above z12) with the demo pack",
    "The demo pack is z10-12. Acceptance: out-of-range behaviour is recorded per surface (blank, stretched, error); a surface implying coverage it does not have is a truth-in-labelling defect.")
add("QUEUED", K, "Verify offline search/lookup over pack data (place names from the BCGN mirrors) without network",
    "Acceptance: named places from the mirrors resolve offline in the harness or the absence of offline lookup is recorded as the finding; no network call is made during the test, verified from the harness log.")
add("QUEUED", K, "Record the C2GIS-008 verdict: offline behaviour and recovery as measured, per surface",
    "Acceptance: the verdict consolidates this theme per surface with the sync-assumption question answered from evidence or left UNKNOWN per surface; nothing is promoted from the PWA spec alone.")

# ---- Theme L: Park Send Wreck reconciliation — C2GIS-009 decomposed (8) ----
L = OWN_M
add("QUEUED", L, "Compile the Park Send Wreck relationship evidence from both programmes' records before any verdict",
    "Sources: the PSW board + its GIS/physical-layout WO page (42198a9c-4d31-8104-8599-d7ae3dfd8f9d), the gis git record, the recovery dossier's PARK.SEND.WRECK methodology section. Acceptance: the evidence file cites each source's own words on the relationship; no verdict language appears in the evidence file.")
add("QUEUED", L, "Record the gis organelle-migration collision with park-send-wreck from the gis git history",
    "gis git log records 'organelle-migration: gis codon gr->gj (collision with park-send-wreck, earlier)'. Acceptance: the record states what collided (codon/namespace, from the commit evidence) and whether the collision is resolved at HEAD; an unresolved collision is a named defect.")
add("QUEUED", L, "Map the shared components between the gis workspace and Park Send Wreck with per-component ownership",
    "Acceptance: each shared crate/organelle/dataset is listed with a single owning board (C2 or PSW) per the SSX-195 precedent; double-owned surfaces number 0 in the map or are listed as disputes.")
add("QUEUED", L, "Record the unresolved forks in the C2/PSW relationship as preserved forks, per C2GIS-009's instruction",
    "C2GIS-009: reconcile 'using source evidence, preserving unresolved forks'. Acceptance: each fork is stated as the two (or more) evidenced positions with their sources; the record takes no side and no C2X item builds on a forked claim.")
add("QUEUED", L, "Verify whether Park Send Wreck consumes the gis offline pack format, from both sides' source",
    "Acceptance: the verdict cites the consuming code or records no consumption; a shared format with divergent implementations is recorded as a format-fork item.")
add("QUEUED", L, "Reconcile the C2GIS-009 item against the Park Send Wreck board's own expansion set when it lands",
    "Acceptance: the reconciliation names each C2/PSW shared surface and its single owning board across both sets; overlaps found later are resolved by pointer edits on the younger set, never by deleting rows.")
add("QUEUED", L, "Record the physical-layout data boundary: which C2 datasets describe physical sites PSW also models",
    "Acceptance: overlapping datasets are listed with their C2 provenance entries; PSW's physical-layout truth stays PSW's — this record covers only the dataset overlap and its provenance.")
add("QUEUED", L, "Record the C2GIS-009 verdict: the relationship as evidenced, forks preserved, in one signed record",
    "Acceptance: the verdict is signed with pl wsign, its sha256 recorded, and it cites the evidence file (not summaries) for every relationship claim; claims without evidence are marked UNKNOWN in the verdict itself.")

# ---- Theme M: Client deliveries on the shared core (8) ----
M = OWN_F
add("QUEUED", M, "Reconcile C2's ownership of the coombs core crates against the Coombs Map board's delivery ownership",
    "SSX-195 precedent: shared crates are C2-side; the Coombs Map board owns Nick's delivery. Acceptance: the reconciliation names the coombs/coombs_data crates as C2 core and the delivery artifacts as Coombs-board property; zero double-ownership is recorded or disputes are listed.")
add("QUEUED", M, "Verify the coombs place-data set passes the validate_all gate end to end at HEAD",
    "Acceptance: the full coombs dataset runs through coombs::validate_all() with accept/reject counts recorded; rejects are listed by record id with reasons — the dataset is evidence for the gate, and gate failures are data or validator defects, named as which.")
add("QUEUED", M, "Reconcile C2's ownership of the saltspring core against the Salt Spring board's event ownership",
    "SSX owns the event layer and site; C2 owns saltspring/saltspring_data core crates. Acceptance: the reconciliation names the boundary (core crates + island datasets C2-side; event points, site, applet delivery SSX-side) and records the missing event layer as SSX's gap, per SSX's own finding.")
add("QUEUED", M, "Fix the 'SALTSRING SLASHER GIS' header defect in the saltspring site source and record the fix",
    "SSX found site.rs renders the header 'SALTSRING SLASHER GIS' (missing P) in the C2-side gis tree. Acceptance: the fix lands as a commit on the gis tree with the before/after strings recorded; the SSX board is pointer-notified via the reconciliation record, and no other SSX-owned content is touched.")
add("QUEUED", M, "Verify a client_template instantiation for a synthetic third client and record the per-client work the template does not do",
    "Acceptance: the synthetic instantiation builds from the template; every manual step, hard-coded value or missing asset is listed as the template's true per-client cost — the list, not a demo screenshot, is the deliverable.")
add("QUEUED", M, "Record the self-host packaging state of the C2 client stack: what a client could run themselves today",
    "Self-host doctrine: users host their own, sovereign tenants, zero estate credentials. Acceptance: the record states per component what is packageable now, what is estate-bound (secrets, D1, domains) and what is missing; nothing is packaged by this item.")
add("QUEUED", M, "Verify the palontour crate's map surface against the PALANTOUR track's recorded needs",
    "Acceptance: the crate's exposed map functions are listed and each is tagged used-by-app / unused / unverified against the Full-Send PALANTOUR record; the app track's items are cross-referenced, not duplicated.")
add("QUEUED", M, "Record the client-delivery register: every delivery built on the C2 core, its board and its state",
    "Acceptance: the register covers Coombs, Salt Spring and any further delivery the inventory finds, each with owning board + state in ladder vocabulary; a delivery with no board is recorded as unboarded, not absorbed into C2.")

# ---- Theme N: Manual, receipts & close-out — C2GIS-010 decomposed (5) ----
N = OWN_M
add("QUEUED", N, "Author the Manual Forge manual for the CuteCity C2 suite with every command dogfooded or marked production-only",
    "Acceptance: the manual covers the gis workspace, the ODIN contract and SHAMBHALA at their recorded states; each command block was run by the author or carries a production-only mark; the manual states the suite's unknowns as unknowns.")
add("QUEUED", N, "Sign and file the C2GIS-010 receipt: revisions, commands, results and remaining blockers for the whole tranche",
    "C2GIS-010's own text: 'a receipt containing revision, commands, results and remaining blockers'. Acceptance: the receipt is signed with pl wsign, names the canonical-revision table (Theme B) as its revision source, and lists blockers with their owning gates; it claims no tranche item complete without its evidence.")
add("QUEUED", N, "Reconcile the C2X set against the C2GIS-001..010 tranche and record the mapping with zero unmapped tranche items",
    "Acceptance: each tranche item maps to the C2X themes that decompose it (001/002→B, 003→I, 004/005→F, 006→E, 007→J, 008→K, 009→L, 010→N) and the mapping is filed in the programme record; the tranche checkboxes themselves are updated only by the owning process with receipts.")
add("QUEUED", N, "Reconcile C2X ownership against the sibling boards (SSX, Coombs, PSW, Full-Send, Estate Infrastructure, Fourthwheel) and record zero-double-ownership",
    "Acceptance: the reconciliation names each shared surface and its single owning board across all six neighbours; disputes found are listed as preserved forks with both boards' item ids.")
add("QUEUED", N, "Write the wave-19 close-out record into EXPANSION-C2.md: counts, verification method and remaining unknowns",
    "Acceptance: the close-out states the posted count, the verification method actually used (live SQL or fallback), the owed rechecks if any, and the suite's top remaining unknowns by name; it is the file the parent signs.")

# ---- Deterministic gate ----
VERBS = set("""Define Record Fetch Verify Compile Inventory Reconcile Resolve Test Measure Audit Map Capture
Compare Determine Prove Reproduce Refute Exercise Drill Sign Specify Build Extract Classify Count Diff Freeze
Publish File Establish Confirm Probe Simulate Restore Export Register Draft Assemble Close Run Correct Read
Author Write Fix Decompose Cross-reference Re-run Census Recover""".split())

def main():
    assert len(ITEMS) == 199, f"count {len(ITEMS)} != 199"
    existing_norm = {norm(t) for t in EXISTING_TITLES}
    seen = {}
    rows = []
    spec = que = 0
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        rid = f"C2X-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (rid, status)
        if status == "SPECIFIED": spec += 1
        else: que += 1
        first = title.split(" ")[0].rstrip(":")
        assert first in VERBS, f"{rid}: title not verb-first: {title[:60]}"
        assert "Acceptance:" in evidence, f"{rid}: no Acceptance line"
        n = norm(title)
        assert n not in existing_norm, f"{rid}: dup vs existing: {title[:60]}"
        assert n not in seen, f"{rid}: dup within set vs {seen[n]}: {title[:60]}"
        seen[n] = rid
        rows.append({"Title": title, "ID": rid, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_c2x.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED + {que} QUEUED, unique IDs C2X-001..199, no title dups")

if __name__ == "__main__":
    main()
