#!/usr/bin/env python3
"""Author SDX expansion rows (SupDox 1 -> 200). Wave 11.
Gate: unique IDs SDX-001..199, no normalized-title dup vs WO-18 or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only."""
import json, re, sys

PROJ = "SupDox"
SRC = "Expansion Wave 11"
OWN = "side chat 311cc241 (SupDox programme)"
OWN_Z = "side chat 311cc241 (SupDox programme) / Zack - Cloudflare dashboard"

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: Source-recovery per-surface decomposition (14) ----
# Parent: WO-18 (board baseline) + INX-077 (Estate Infrastructure). These are the granular surfaces.
A = OWN
add("QUEUED", A, "Fetch the deployed supdox Worker script through the Cloudflare API script-content endpoint and save the raw multipart response",
    "Cross-ref WO-18 + INX-077 (parent recovery items); this is the recorded recovery path from the Nov 21 build record. Acceptance: the raw response file exists with its sha256 recorded, and the script part is extracted with its byte count stated.")
add("QUEUED", A, "Parse the recovered Worker script into source files and inventory every route pattern and binding it declares",
    "Acceptance: inventory lists each route pattern, the KV binding name, and every environment variable referenced; route count in the inventory equals the count from a grep of the extracted script.")
add("QUEUED", A, "Search Drive for the supdox Worker source by name field with transposition-tolerant matching",
    "Surfaces: Drive name-field search per the estate search protocol. Acceptance: coverage statement lists every query variant run and the hit count; any hit is exported with its Drive id, or absence is recorded with the coverage numbers.")
add("QUEUED", A, "Search all mfspxz GitHub repositories for a supdox Worker repo or wrangler configuration",
    "Acceptance: the searched repo count equals the mfspxz repo count on record (66); hits are named with repo + path, or absence is recorded per repo class.")
add("QUEUED", A, "Grep the estate workspace for wrangler configs or Worker JS referencing the supdox KV namespace id 79cd192c28ba4550bf4e5e71316568f1",
    "Acceptance: grep coverage statement names the trees searched (target/ excluded); every hit is listed by path, or the zero-hit result is recorded with the tree count.")
add("QUEUED", A, "Excavate the side chat 311cc241 build transcript for Worker and publisher code blocks from the SupDox build session",
    "Intent and code live in chats (Wizard lesson). Acceptance: the transcript is read in full (message count stated); every code block is inventoried with its message pointer, and recovered fragments are saved with sha256 each.")
add("QUEUED", A, "Excavate the main-chat Nov 21 SupDox build thread for Worker or publisher fragments handed off in chat",
    "Acceptance: the thread is read in full; fragments found are saved with sha256 and message pointers, or the zero-fragment result is recorded with the messages-read count.")
add("QUEUED", A, "Check surviving /tmp and VM-replacement remnants for the ephemeral publisher script supdox-publish.py",
    "The publisher existed only at /tmp/supdox-publish.py (Nov 21 record); /tmp does not survive VM replacement. Acceptance: searched paths are listed with present/absent per path; an absent verdict states the ephemerality reason instead of implying the script never existed.")
add("QUEUED", A, "Inventory R2 objects for the three manuals recorded as shipped to R2 on Nov 21 (VanCan A0-A3, Safe-Free v1.0, MCP Vending Machine v1.0)",
    "MEMORY.md records the shipment; the MCP v1.0 file was separately proven absent on disk, so R2 presence must be probed, not assumed. Acceptance: object listing shows size + count per manual, with a present/absent verdict per manual.")
add("QUEUED", A, "Search the hypertimeline corpus for supdox mentions and extract every code or config fragment they carry",
    "Acceptance: mention count is printed; each fragment is saved with its source pointer and sha256, or the zero-fragment verdict is recorded with the mention count.")
add("QUEUED", A, "Reconstruct the publisher KV key schema from a live namespace key listing",
    "Live namespace supdox holds 481 keys (Nov 21 record). Acceptance: key census by prefix class sums to the live key count at probe time; the schema doc names every prefix class with an example key shape (no values printed).")
add("SPECIFIED", A, "Record the source-path decision: recovered source, reconstructed source, or still-missing, with per-surface coverage",
    "Decision record consuming SDX Theme A outputs. Acceptance: the record states one ternary verdict, cites the coverage count from every Theme A surface item, and names the fallback (Theme B characterization + Theme H port) when the verdict is not 'recovered'.")
add("QUEUED", A, "Probe staging parity of the recovered or reconstructed Worker against the live characterization fixtures",
    "Distinct from INX-078 (repatriation + section-count build proof): this is route-level response-hash parity. Acceptance: parity report covers every route in the Theme B contract file; mismatches are listed by route with both hashes.")
add("QUEUED", A, "Write the signed source-recovery report with the verdict and the full surface-coverage table",
    "Acceptance: report lists all Theme A surfaces with counts, carries the ternary verdict, and its .sig verifies with pl wsign.")

# ---- Theme B: Live-Worker black-box characterization (16) ----
B = OWN
add("QUEUED", B, "Capture canonical responses (status, headers, body sha256) for all 456 live section URLs into a characterization corpus",
    "Adapted from a DeepSeek draft pass. Live ground truth: 5 manuals / 456 sections (Nov 21 verified). Acceptance: corpus holds 456 records; a re-probe of 10 sampled URLs reproduces their recorded hashes.")
add("QUEUED", B, "Probe the index route and record its manual listing against the five-manual ground truth",
    "Acceptance: probe transcript shows exactly the 5 known manuals (legallibrary, Noter, eventd, Exchange, MCP vending machine) with their live section counts 65/76/127/102/86.")
add("QUEUED", B, "Pin the /health JSON contract as a regression fixture",
    "Live contract recorded Nov 21: {\"ok\":true,\"manuals\":5,\"kv\":\"ok\"}. Acceptance: fixture file holds the exact body + sha256; a probe diff against live returns 0 differing bytes.")
add("QUEUED", B, "Probe the full-text markdown route for all five slugs and hash each body",
    "Route /<slug>.md was added Nov 21 (KV manual:<slug>:md keys). Acceptance: 5 bodies captured with sha256 each; each body's section-heading count equals its manual's live section count.")
add("QUEUED", B, "Probe /llms-full.txt and verify it concatenates all five manuals completely",
    "Acceptance: the captured body contains all 456 section addresses exactly once (script-asserted count printed).")
add("QUEUED", B, "Characterize site search with a fixed query set and record the expected section hits per query",
    "Acceptance: fixture holds >=10 queries with their hit section ids; a repeat run reproduces the identical hit sets.")
add("QUEUED", B, "Characterize the 404 surface for unknown slug, unknown section address, and malformed address",
    "Acceptance: 3 probe transcripts record status + body shape per case; the three shapes are distinguished in the contract file (or recorded as identical, with hashes).")
add("QUEUED", B, "Characterize trailing-slash and case-sensitivity behaviour on section URLs",
    "Acceptance: probe matrix covers >=6 URL variants of one section address with status + redirect target recorded per variant.")
add("QUEUED", B, "Characterize redirect behaviour for http, www, and bare-path variants of the workers.dev URL",
    "Acceptance: each variant's status chain is recorded ending at the canonical URL; any variant not redirecting is named.")
add("QUEUED", B, "Record response headers per route class (index, section, markdown, search, health) as contract fixtures",
    "Acceptance: fixture lists cache, content-type, and CORS headers per class; a re-probe matches on all 5 classes.")
add("QUEUED", B, "Probe conditional-request behaviour (ETag, If-None-Match, Last-Modified) per route class",
    "Adapted from a DeepSeek draft pass. Acceptance: per-class verdict states whether a 304 is obtainable; the probe transcripts are filed with the contract.")
add("QUEUED", B, "Verify every live section page exposes its numbered address as a deep-link anchor",
    "Deep links were verified at build (Nov 21); this pins them as a regression count. Acceptance: anchor census prints 456/456 section addresses present as anchors, misses listed by address.")
add("QUEUED", B, "Crawl rendered section pages and verify every cross-reference link target resolves with HTTP 200",
    "Adapted from a DeepSeek draft pass. Acceptance: crawl report prints links-checked count and zero unresolved targets, or lists each unresolved target by source address.")
add("QUEUED", B, "Characterize method behaviour (HEAD, POST, PUT, DELETE) on read-only routes",
    "Acceptance: probe table records the status per method per route class; any method that mutates or errors unexpectedly is named in the contract file.")
add("QUEUED", B, "Assemble the characterization corpus into a signed versioned Worker contract file",
    "Acceptance: contract file covers every Theme B probe with its fixture hash; the file's .sig verifies with pl wsign.")
add("QUEUED", B, "Diff a second full capture run against the first and record live-surface drift",
    "Acceptance: drift report states the changed-record count between the two 456-record captures; zero drift is a valid verdict when the counts match.")

# ---- Theme C: KV corpus recovery & integrity (12) ----
C = OWN
add("QUEUED", C, "Export all keys and values of the supdox KV namespace into a versioned backup manifest",
    "Adapted from a DeepSeek draft pass. Acceptance: manifest holds one row per key (key, byte size, sha256 of value); row count equals the live namespace key count at export time.")
add("QUEUED", C, "Verify backup coverage by reconciling the export manifest against a fresh live key listing",
    "Acceptance: reconciliation prints manifest count, live count, and the symmetric difference (expected 0 keys, or each differing key named).")
add("QUEUED", C, "Recover the five manual:<slug>:md full-text values from KV into hashed files",
    "These values are the recovery source for the repo MANUAL.md restorations (Theme D). Acceptance: 5 files exist, each sha256 recorded, and each file's section-heading count equals its manual's live count (65/76/127/102/86).")
add("QUEUED", C, "Map the full KV key schema by prefix class with per-class key counts",
    "Acceptance: schema map's per-class counts sum to the live key count; every key in the export matches exactly one class (unmatched count printed, expected 0).")
add("QUEUED", C, "Reconcile KV section keys against each manual's graph section count",
    "Acceptance: per-manual table shows graph sections vs KV section keys for all 5 manuals; discrepancies listed by manual, expected 0.")
add("QUEUED", C, "Detect orphan KV keys not reachable from any manual graph and list them",
    "Acceptance: orphan report prints the orphan count and each orphan key name; a zero count is recorded as the verdict when none exist.")
add("QUEUED", C, "Verify each exported manual graph satisfies the Law offline (unique addresses, parents exist, xrefs resolve)",
    "ManualForge law per SPEC.md, run against the KV export instead of repo files. Acceptance: 5/5 manuals pass with per-manual section counts printed, or each violation is listed by address.")
add("QUEUED", C, "Sign the exported corpus manifest and verify the signature",
    "Acceptance: manifest .sig verifies with pl wsign against WSIG_PUBKEY; the verdict line is recorded in the wave file.")
add("QUEUED", C, "Restore the KV export into a staging namespace and verify byte-for-byte equality per key",
    "Adapted from a DeepSeek draft pass. Acceptance: equality probe compares every key's value hash between export and staging; mismatches = 0 or listed by key.")
add("QUEUED", C, "Drill single-manual KV deletion recovery in staging using the eventd manual's keys",
    "Adapted from a DeepSeek draft pass. Acceptance: after delete + restore, the staging eventd section count returns to 127 and the /health-equivalent probe on staging reports manuals=5.")
add("QUEUED", C, "Record KV storage metrics (total bytes, largest keys, per-manual bytes) in a corpus capacity file",
    "Acceptance: capacity file lists all 5 manuals' byte totals summing to the namespace total, plus the 10 largest keys by name and size.")
add("QUEUED", C, "Script the KV export as a repeatable artifact emitting a signed run receipt per execution",
    "Acceptance: the script runs end-to-end producing a manifest whose row count matches a live listing, and the run receipt carries the manifest sha256 + a verifying .sig.")

# ---- Theme D: Per-manual repo restoration + verification (25 = 5 manuals x 5) ----
D = OWN
MANUALS = [
    ("legallibrary", 65, "the legallibrary-organelle tree"),
    ("Noter", 76, "the Noter repo tree"),
    ("eventd", 127, "~/workspace/eventd"),
    ("Exchange", 102, "~/workspace/exchange"),
    ("MCP vending machine", 86, "its estate home repo, located and named by the item"),
]
for slug, n, home in MANUALS:
    add("QUEUED", D, f"Place the recovered {slug} full text as MANUAL.md in {home}",
        f"Source text: the KV manual:<slug>:md recovery (Theme C). Owed since Nov 21. Acceptance: MANUAL.md exists in the named tree and its sha256 equals the recovered KV value's hash.")
    add("QUEUED", D, f"Run mf check on the restored {slug} MANUAL.md and record the law verdict",
        f"Law per manualforge SPEC.md. Acceptance: mf check exits 0 with the section count printed, or each violation is listed by address in the verdict record.")
    add("QUEUED", D, f"Sign the restored {slug} MANUAL.md with pl wsign and verify the signature",
        "Acceptance: MANUAL.md.sig exists and pl wsign verify exits 0 against WSIG_PUBKEY.")
    add("QUEUED", D, f"Verify the restored {slug} manual's section count equals the live count of {n}",
        f"Live count recorded Nov 21. Acceptance: restored count == {n} exactly, or the difference is explained per section (added/superseded) in the count record.")
    add("QUEUED", D, f"Audit the {slug} manual's honesty labels and record a per-manual label verdict",
        "Known label cases: eventd tutorial outputs are code-derived not run; MCP gateway/governor test counts never ran green in-session (Nov 21 record). Acceptance: every claim in the manual that asserts a run/result is listed with label-present or label-missing; missing labels are named by section address.")

# ---- Theme E: Manual quality gaps from the Nov 21 audit (12) ----
E = OWN
add("QUEUED", E, "Add version, date, and changelog front-matter to the legallibrary manual as the pilot",
    "Nov 21 audit gap: no version/date/changelog in any manual. Acceptance: the flagship manual carries all three fields; mf check still exits 0 after the change.")
add("QUEUED", E, "Add version, date, and changelog front-matter to the remaining four live manuals",
    "Acceptance: Noter, eventd, Exchange, and MCP vending machine manuals each carry the three fields; 4/4 mf check verdicts recorded.")
add("QUEUED", E, "Author a troubleshooting section for the legallibrary manual from its recorded failure modes",
    "Nov 21 audit gap: no troubleshooting in any manual. Acceptance: the section exists with >=3 entries, each citing the failure it answers; mf check exits 0.")
add("QUEUED", E, "Author troubleshooting sections for the remaining four live manuals",
    "Acceptance: 4 manuals gain a troubleshooting section with >=2 entries each; mf check verdicts recorded per manual.")
add("QUEUED", E, "Author a worked tutorial section for the flagship legallibrary manual",
    "Nov 21 audit gap: no tutorial in any manual. Acceptance: the tutorial walks one real task end-to-end with its commands shown; every command in it is run and its output verified before the section ships.")
add("QUEUED", E, "Run the eventd manual's tutorial commands and replace its code-derived outputs with real captured outputs",
    "The live eventd manual labels its tutorial outputs as code-derived, not run (Nov 21 record). Acceptance: each tutorial output block is either replaced with a captured real output (command + exit code recorded) or the label is re-verified and dated.")
add("QUEUED", E, "Run the MCP gateway and governor test suites named in the MCP manual and correct its test counts to the measured results",
    "The live MCP manual's counts never ran green in-session (Nov 21 record). Acceptance: measured pass/fail counts are recorded per suite; the manual's numbers equal the measured numbers or carry the dated not-run label.")
add("QUEUED", E, "Write the mf install doc covering build from ~/workspace/manualforge and PATH setup",
    "Nov 21 audit gap: mf binary not on PATH, no install docs. Acceptance: doc exists; a fresh shell following it reaches `mf check` on a fixture manual with exit 0.")
add("QUEUED", E, "Rebuild manualforge from current source and diff mf behaviour against the stale Oct 12 build output",
    "Nov 21 audit: build output stale vs rewritten source. Acceptance: both binaries run mf check over the same 3 fixture manuals; behavioural diffs are listed or the zero-diff verdict is recorded.")
add("QUEUED", E, "Add a staleness probe flagging any live manual older than its source repo's latest change",
    "Acceptance: probe prints per-manual manual-date vs repo-change-date for all 5 manuals; stale manuals are named (a zero-stale verdict is recorded when none are stale).")
add("QUEUED", E, "Audit the six notion-org research manuals inventoried on Nov 21 for Law-of-Root conformance",
    "They were inventoried, never audited. Acceptance: per-manual conformance verdict (numbered addresses, xrefs, one-claim sections) for 6/6, with the gap list per manual.")
add("QUEUED", E, "Add a disk-presence gate to the manual pipeline: a manual counts as delivered only when its file exists and hashes",
    "Lesson of audit finding G1: a chat-claimed MCP manual v1.0 had no file on disk anywhere. Acceptance: the gate script fails on a fixture manual whose file is absent and passes on the 5 restored manuals; the failure names the missing path.")

# ---- Theme F: Publish-pipeline rebuild (12) ----
F = OWN
add("QUEUED", F, "Rebuild the publisher as a repo artifact (supdox-publish) in ~/workspace from the recovered KV schema and mf build outputs",
    "The original publisher was an ephemeral /tmp script. Distinct from INX-078 (Worker repatriation): this is the publish tool. Acceptance: the artifact exists in a named repo path, runs --help, and its source is signed.")
add("QUEUED", F, "Add a dry-run mode to the rebuilt publisher listing planned KV writes and deletes with hashes",
    "Adapted from a DeepSeek draft pass. Acceptance: dry-run against the current corpus prints a plan whose write count for unchanged manuals is 0; the plan file is saved with its sha256.")
add("QUEUED", F, "Enforce idempotent publish in the rebuilt publisher: unchanged section hashes are skipped",
    "Adapted from a DeepSeek draft pass. Acceptance: republishing the current 5-manual corpus performs 0 KV mutations (mutation count from the publish receipt); a one-section edit produces exactly the delta writes for that section.")
add("QUEUED", F, "Gate every publish on mf check passing for the manual being published",
    "Adapted from a DeepSeek draft pass. Acceptance: a fixture manual with a broken xref is refused at the gate with the violation named; the 5 restored manuals pass the gate.")
add("QUEUED", F, "Emit a signed publish receipt per publisher run (manual, section count, keys written, keys skipped, timestamp)",
    "Adapted from a DeepSeek draft pass (operator-identity logging recast as the estate's signing discipline). Acceptance: a real run's receipt carries all five fields and its .sig verifies.")
add("QUEUED", F, "Add publisher rollback restoring a manual's prior KV snapshot after a simulated partial publish failure",
    "Adapted from a DeepSeek draft pass. Acceptance: drill record shows the partial failure injected, rollback executed, and the staging section count returned to the pre-publish count.")
add("QUEUED", F, "Verify the rebuilt publisher reproduces the current live KV state for the legallibrary manual (dry-run diff equals zero)",
    "Acceptance: dry-run plan for legallibrary against live KV lists 0 writes and 0 deletes; any nonzero entry is explained per key.")
add("QUEUED", F, "Prove a full five-manual staging publish with the rebuilt publisher matches live hashes",
    "Acceptance: staging namespace value hashes equal live hashes for all keys of all 5 manuals (mismatch count printed, expected 0).")
add("QUEUED", F, "Re-verify the Mem0 manual COVERAGE (251/251 sitemap pages) against its pinned sources snapshot as publish preparation",
    "Mem0 manual forged Nov 23 (105 sections) at ~/workspace/mem0-manual/; publish is gated on this pipeline. Acceptance: coverage script re-asserts 251/251 mapped pages and 0 gaps against sources/ as pinned.")
add("QUEUED", F, "Re-run mf build and mf check on the Mem0 manual at publish time and record the verdict in its publish receipt",
    "Acceptance: check output line (105 sections, addresses unique, xrefs resolve) is quoted in the receipt; a non-zero check blocks the publish.")
add("QUEUED", F, "Verify the Mem0 manual graph (105 nodes, 381 edges) survives the publisher KV encoding by round-trip count",
    "Acceptance: sections read back from staging KV equal 105 and every address from graph.json resolves; round-trip losses = 0 or listed by address.")
add("QUEUED", F, "Author the publisher runbook as a Manual Forge manual and publish it to staging",
    "The publisher gets the Law-of-Root treatment itself. Acceptance: runbook manual passes mf check and appears in the staging index with its section count recorded.")

# ---- Theme G: Cross-manual xref schema (6) ----
G = OWN
add("SPECIFIED", G, "Design the cross-manual cross-reference address scheme (manual-qualified addresses) in a design note",
    "Known schema gap (Nov 21): the publisher treats every cross-reference as same-manual. Acceptance: the note states the qualified-address syntax, the resolution rule, and the backward-compatibility rule for existing same-manual references; marked SPECIFIED pending the owning chat's adoption.")
add("QUEUED", G, "Extend the graph.json schema with manual-qualified xref edges while keeping same-manual behaviour unchanged",
    "Acceptance: a fixture manual with one qualified xref builds a graph whose edge carries the target manual id; existing 5 manuals' graphs rebuild byte-identical.")
add("QUEUED", G, "Extend mf check to verify cross-manual xrefs resolve across the corpus graph set",
    "Acceptance: check over the two-manual fixture passes with the qualified xref present and fails naming the address when the target section is removed.")
add("QUEUED", G, "Update the publisher to resolve cross-manual xrefs at publish time and restore the MCP manual's prose-rewritten xref as a real link",
    "One MCP vending machine xref was rewritten in prose at build because cross-manual links were unsupported (Nov 21 record). Acceptance: the restored link renders on the live page and a crawl probe returns 200 for its target.")
add("QUEUED", G, "Migrate the five live manuals' graphs to the extended schema and re-verify the Law per manual",
    "Acceptance: 5/5 manuals pass the extended mf check; per-manual section counts still equal 65/76/127/102/86.")
add("QUEUED", G, "Add a two-manual mini-corpus regression fixture with a cross-manual xref that must resolve end-to-end",
    "Acceptance: fixture builds, checks, publishes to staging, and the rendered link resolves; the fixture lives in the manualforge test fixtures with its expected graph hash.")

# ---- Theme H: Rust port chain (20) ----
H = OWN
add("SPECIFIED", H, "Record the Rust port gate: the port starts only with the signed Worker contract and the source-path verdict on record",
    "Estate rule: new development is Rust. Gate inputs: Theme B contract file (signed) + Theme A decision record. Acceptance: the gate record names both input artifacts with their sha256 and states go/no-go; no port code is accepted before it exists.")
add("QUEUED", H, "Check the estate organelle candidates for the port (ref-graph-store org-033 and peers) and record a reuse verdict per candidate",
    "Factory doctrine: check candidates before building. Acceptance: each candidate checked is listed with reuse / adapt / reject and the one-line reason grounded in its crate surface.")
add("QUEUED", H, "Scaffold the Rust Worker (workers-rs) binding the same KV namespace name as the live Worker",
    "Acceptance: the scaffold builds and its staging /health returns the pinned contract body shape with manuals count read from KV.")
add("QUEUED", H, "Port the /health route to the Rust Worker and prove byte parity against the live fixture",
    "Acceptance: staging /health body sha256 equals the Theme B fixture hash.")
add("QUEUED", H, "Port the index route and prove body-hash parity against the captured fixture",
    "Acceptance: staging index body matches the fixture after only the recorded dynamic fields are normalized; the normalization list is stated in the parity record.")
add("QUEUED", H, "Port the section-page route for the legallibrary manual with anchor parity across its 65 sections",
    "Acceptance: all 65 staging section pages carry their numbered anchors; body-hash parity per section is reported with mismatches listed.")
add("QUEUED", H, "Port the section-page route for the remaining four manuals (391 sections) with parity reporting",
    "Acceptance: parity report covers 391 sections across Noter/eventd/Exchange/MCP vending machine; mismatches listed by address, expected 0 unexplained.")
add("QUEUED", H, "Port the full-text markdown route with body-hash parity for all five slugs",
    "Acceptance: 5/5 staging bodies hash-equal the Theme B captures.")
add("QUEUED", H, "Port the /llms-full.txt route and prove byte parity",
    "Acceptance: staging body sha256 equals the live capture hash; section-address census in the body equals 456.")
add("QUEUED", H, "Port the search route and verify the fixed query set returns identical hit sets",
    "Acceptance: for every query in the Theme B search fixture, staging hit ids equal live hit ids as sets.")
add("QUEUED", H, "Port the 404 and method-error surfaces to match the characterized shapes",
    "Acceptance: the Theme B 404/method probe tables replay against staging with 0 shape differences.")
add("QUEUED", H, "Port response headers per route class to fixture parity (cache, content-type, CORS)",
    "Acceptance: header diff per class is empty or each difference is recorded with its reason.")
add("QUEUED", H, "Deploy the Rust Worker to a staging workers.dev subdomain and run the full characterization corpus against it",
    "Acceptance: corpus replay covers 456 section records plus all route-class fixtures; parity percentage and every diff are recorded.")
add("QUEUED", H, "Measure staging Rust Worker latency against live per route class (p50 and p95)",
    "Acceptance: latency table records p50/p95 for >=4 route classes on both deployments with the run count stated.")
add("QUEUED", H, "Extract the section resolver into an organelle crate with its own test suite",
    "Acceptance: the crate builds standalone; its tests cover address parsing, parent lookup, and xref resolution with the fixture corpus; test count printed.")
add("QUEUED", H, "Extract the search ranker into an organelle crate with fixture tests from the characterized query set",
    "Acceptance: crate tests replay the Theme B search fixture and pass with identical hit sets.")
add("QUEUED", H, "Cut the workers.dev subdomain over to the Rust Worker with the JS Worker retained as rollback",
    "GATE: characterization parity must be 456/456 with all diffs explained (gate named here; execution by the owning chat). Acceptance: post-cutover /health and 5 sampled section probes match the fixtures; the rollback target is named in the cutover record.")
add("QUEUED", H, "Run the rollback drill: revert staging to the JS Worker and re-verify health plus five section probes",
    "Acceptance: drill record shows the revert command path, /health contract body, and 5/5 section probes passing on the JS build.")
add("QUEUED", H, "Author the wrangler config and deploy script for the Rust Worker as repo artifacts with a dry-run deploy check",
    "Acceptance: both artifacts exist in the repo; the dry-run deploy validates config and bindings without mutating the live Worker (dry-run output saved).")
add("QUEUED", H, "Write and sign the port parity report (routes x fixtures x verdicts) as the cutover evidence pack",
    "Acceptance: report covers every Theme B fixture with a parity verdict; its .sig verifies with pl wsign.")

# ---- Theme I: Self-host packaging (10) ----
I = OWN
add("QUEUED", I, "Package mf serve as the one-command self-host path (binary plus manuals bundle) with a clean-dir smoke test",
    "Self-host doctrine: users run their own instances at zero estate cost. Acceptance: smoke run in a fresh directory serves a fixture manual and answers 3 probe queries; the run receipt is recorded.")
add("QUEUED", I, "Write the self-host quickstart as a Manual Forge manual (install, build, serve in at most three commands)",
    "Acceptance: the quickstart manual passes mf check; a reader following it literally reaches a serving instance (dogfood receipt from Theme I's smoke test).")
add("QUEUED", I, "Template the wrangler config so a user deploys the Worker to their own Cloudflare account",
    "Acceptance: template contains 0 estate account ids or namespace ids (grep receipt); every estate-specific value is a named placeholder with a fill-in note.")
add("QUEUED", I, "Run the credential scrub gate over the self-host package and record the zero-secrets verdict",
    "Acceptance: scrub output lists files scanned and 0 credential hits, or each hit is named and removed with the re-scan verdict recorded.")
add("QUEUED", I, "Prove offline self-host behaviour: mf serve answers section and search queries with networking disabled",
    "Acceptance: probe transcript shows load/section/search succeeding with the network down; attempted network calls = 0 in the harness record.")
add("QUEUED", I, "Bundle the five estate manuals as the example corpus in the self-host package with their signatures",
    "Acceptance: bundle lists the 5 MANUAL.md files with their .sig files; pl wsign verify passes 5/5 inside the bundle.")
add("QUEUED", I, "Write the sovereign-tenant data note for self-hosters (own KV, own keys, own manuals; the estate sees nothing)",
    "Self-host doctrine (mesh nodes are sovereign tenants). Acceptance: the note ships in the package and states the data boundary in plain terms; a grep of the package finds no phone-home endpoint.")
add("QUEUED", I, "Test the self-host package with relocated manuals (no absolute /home paths anywhere in config)",
    "Acceptance: config grep finds 0 absolute estate paths; the relocated instance serves the fixture manual and passes the 3 probe queries.")
add("QUEUED", I, "Write the self-host upgrade path doc: replace the mf binary, re-check manuals, re-serve",
    "Acceptance: doc exists; the upgrade drill on the smoke instance completes with mf check green on the bundled manuals.")
add("QUEUED", I, "Record a full self-host dogfood run (fresh dir to serving to three probes) as a signed receipt",
    "Acceptance: receipt lists each step with pass/fail and the probe answers' section ids; its .sig verifies.")

# ---- Theme J: Integrations (12) ----
J = OWN
add("SPECIFIED", J, "Design the Cute City MCP manual-tools binding (mf mcp tool shapes over the live KV corpus) in a design note",
    "mf mcp already declares get_section, list_sections, search_sections, get_children (SPEC.md). Acceptance: the note maps each mf mcp tool to its Cute City MCP counterpart with auth posture stated; marked SPECIFIED pending the owning chat's adoption.")
add("QUEUED", J, "Implement the MCP manual tools against the KV corpus and verify get_section returns the live section body",
    "Acceptance: get_section on 5 sampled addresses (one per manual) returns bodies whose hashes equal the Theme B captures.")
add("QUEUED", J, "Verify MCP search_sections ranking matches the site search hit sets on the fixed query set",
    "Acceptance: per-query set equality against the Theme B search fixture for >=10 queries; differences listed by query.")
add("QUEUED", J, "Reconcile the mneme-manual catalog (6 manuals, 321 sections) with the SupDox corpus (5 manuals, 456 sections) into one catalog record",
    "The two catalogs count different corpora (WO-028/WO-117 records). Acceptance: the record names both corpora, their manual lists, and the exact overlap/difference per manual; no count is silently merged.")
add("QUEUED", J, "Wire the weekly ecosystem package to pull manual counts from live /health plus the corpus manifest",
    "Manual Forge standing goal: manuals feed the weekly ecosystem package. Acceptance: a package build records manuals=5 and sections=456 sourced from the probe + manifest, with the source hashes cited.")
add("SPECIFIED", J, "Design metered manual-section reads through the Exchange as a capability (SPECIFIED design only)",
    "Cross-ref the Exchange expansion's monetization items; this is the SupDox-side design. Acceptance: the design names the capability id shape, the metering point, and the org-037 payout barrier as Zack's decision, implementing nothing.")
add("QUEUED", J, "Characterize the SupDox side of the composed Noter/Fourthwheel/Document Forge manual view (multi-manual composed reads)",
    "Cross-ref WO-128 (WO-200 Bundle, BLOCKED on its predecessor). SupDox-side only. Acceptance: characterization states which composed reads the current corpus supports (per-manual section fetch by id) with probe transcripts for the three named manuals.")
add("QUEUED", J, "Publish stable section ids for the five named workflows (restore, ingest resume, source lookup, lease denial, control restoration) in the corpus index",
    "Cross-ref WO-188 (WO-200 Bundle). SupDox-side only. Acceptance: the corpus index lists a stable section id per workflow; each id resolves on the live site with HTTP 200.")
add("QUEUED", J, "Add flagship capability-revision links to their manual section ids in the corpus index",
    "Cross-ref WO-117 (WO-200 Bundle). Acceptance: index rows link each flagship binding on record to a section id that resolves live; unresolved bindings are listed, not dropped.")
add("QUEUED", J, "Publish the corpus index (manuals x sections x ids x hashes) as a machine-readable artifact on the site",
    "Acceptance: the index artifact is reachable, parses as JSON, and its per-manual section counts equal 65/76/127/102/86 with the total 456.")
add("QUEUED", J, "Probe the Noter manual-view resolution of a SupDox section id to the live body",
    "Cross-ref the legallibrary/Noter plugin work (wave 10 Theme E). Acceptance: probe transcript shows a section id resolving to a body whose hash equals the Theme B capture for that address.")
add("QUEUED", J, "Write the signed SupDox integration map (MCP, Exchange, ecosystem package, Noter) with the live status of each surface",
    "Acceptance: each surface carries a probed status (live / designed / blocked-with-reason) with its probe date; the map's .sig verifies.")

# ---- Theme K: New-manuals queue (30) ----
K = OWN
NEW_MANUALS = [
    ("VanCan", "the vancan repo", "the B0-B3 manual update owed since Nov 21 (v0.1 A0-A3 slice shipped to R2)"),
    ("Diogenes", "the Diogenes tree", "the graph-agent system's first manual"),
    ("Fourthwheel", "the Fourthwheel tree", "the GPS heartbeat system's first manual"),
    ("SkidZ", "the skidzontheblock repo", "the shipped game's first manual"),
    ("KTCP", "the KTCP tree", "the KTCP project's first manual"),
    ("ai-router", "the ai-router tree", "the production router's first manual (pin semantics + lane headers as built)"),
    ("ledger-rs", "the ledger tree", "the Rust ledger port's first manual (ledger.py remains authoritative until cutover)"),
    ("proof-ledger", "~/workspace/proof-ledger", "the receipt/wsign system's first manual"),
    ("Workflow Wizard", "the workflow-wizard tree", "the conversational orchestrator's first manual, sourced from WIZARD-INTENT"),
    ("capability-registry", "~/workspace/capability-registry", "the registry's first manual (advertised/installed/reachable/proven states)"),
]
for name, home, note in NEW_MANUALS:
    add("QUEUED", K, f"Author the {name} MANUAL.md in {home} and pass mf check",
        f"Context: {note}. Manual Forge standing goal: every flagship ships a manual. Acceptance: MANUAL.md exists, mf check exits 0, and the section count is recorded.")
    add("QUEUED", K, f"Sign the {name} MANUAL.md with pl wsign and file it in the manual corpus index",
        "Acceptance: .sig verifies; the corpus index gains the manual's row (slug, sections, sha256).")
    add("QUEUED", K, f"Publish the {name} manual through the rebuilt SupDox pipeline and verify its live section count",
        "Depends on the Theme F pipeline. Acceptance: the manual appears in the live index; live section count equals the repo MANUAL.md count; the publish receipt is filed.")
add("QUEUED", K, "Verify the Safe-Free manual v1.0 state (R2 shipment record vs disk vs live) before any new authoring",
    "Safe-Free v1.0 was recorded as shipped to R2 Nov 21; programme WO-22 completed Nov 21. Acceptance: a three-surface verdict (R2 / disk / live SupDox) with the manual's section count per surface, or absence proven per surface with coverage.")
add("QUEUED", K, "Prepare the SupDox-side publish packet for the Lucidota (MNEME) manual the memory-system track delivers under its S14 deliverables",
    "Cross-ref Memory System DELIV-S14 + MSX manual-layer items; the authoring is theirs, the publish packet is SupDox-side. Acceptance: packet lists the intake checks (mf check verdict, coverage file, signature) the delivered manual must pass, each with its probe.")
add("QUEUED", K, "Verify the VanCan manual's split figures against the locked payout facts before its B0-B3 update ships",
    "Locked facts on record: live 69/26/5, current locked 69/21/10 in payout.rs, demo 80/10/10 labelled simulated. Acceptance: every split figure in the updated manual matches one locked source with its label; mismatches listed by section.")

# ---- Theme L: Intent & product-definition recovery (9) ----
L = OWN
add("QUEUED", L, "Read the side chat 311cc241 SupDox transcript in full and extract every product decision into an intent record",
    "Intent lives in chats (Wizard lesson). Acceptance: the record cites a decision count with a message pointer per decision; the transcript's total message count is stated as the coverage denominator.")
add("QUEUED", L, "Read the main-chat Nov 20-21 SupDox threads and extract Zack's verbatim product statements into the intent record",
    "Acceptance: each statement is quoted verbatim with its timestamp; paraphrases are marked as paraphrase, never presented as quotes.")
add("QUEUED", L, "Record the naming decision chain (UpDox decided 05:08 CST, replaced by SupDox 05:10 CST, Nov 21) with the no-tagline rule",
    "No tagline was ever stated for SupDox; the 'Whats Updox?' line belonged to UpDox only. Acceptance: the record states the chain with both timestamps and carries the explicit line that no SupDox tagline exists.")
add("QUEUED", L, "Record the supdox.com collision facts as the domain rationale in the product record",
    "Facts on record: supdox.com registered 2026-04-08 via Cloudflare, live sign-in page by 'Lightning in a Brain', no SupDox trademark in USPTO/CIPO. Acceptance: the record carries all three facts with their check date (Nov 21) and the conclusion that the name works but the .com does not.")
add("SPECIFIED", L, "Draft the SupDox product definition (what it is, who it serves, what it is not) sourced only from the recovered intent record",
    "GATE: wording is Zack's to confirm; nothing ships publicly without his voice pass. Acceptance: every sentence in the draft traces to an intent-record entry (trace table included); untraceable sentences = 0.")
add("QUEUED", L, "Reconcile the product definition draft against the live site, probing every claimed property",
    "Acceptance: per-claim probe table (claim, probe, verdict); any claim that probes false is struck from the draft with the strike recorded.")
add("QUEUED", L, "Extract the Manual Forge standing requirements (every organelle ships a manual; manuals feed the weekly package) into the product record as standing requirements",
    "Sources: Zack's Nov 20 Manual Forge order + goal_a1e0543ff29a. Acceptance: each requirement is quoted with its source pointer; requirement count printed.")
add("QUEUED", L, "Record the Forge SYSTEM (Summoner greenfield, Noter chat) versus SupDox site relationship as an open question with searched surfaces",
    "Do not invent the relationship. Acceptance: the record states the relationship from a located source, or marks it unknown and lists the surfaces searched (chats, ledger, workspace) with counts.")
add("QUEUED", L, "Sign the intent record and file it as the SupDox product source of truth",
    "Acceptance: the record's .sig verifies with pl wsign; the file path is cited from the wave record.")

# ---- Theme M: Ops, monitoring, disaster recovery (10) ----
M = OWN
add("QUEUED", M, "Add an eventd watch probing live /health against the pinned contract with the verdict written to the eventd outbox",
    "Acceptance: the watch fires on a planted contract mismatch in staging and stays silent on a matching probe; both outcomes are recorded from the outbox.")
add("QUEUED", M, "Script the KV export as the recurring backup job artifact emitting dated manifests",
    "Acceptance: the job artifact exists in a repo path; its first run produces a manifest whose row count matches a live key listing.")
add("QUEUED", M, "Land the KV backup in Drive and R2 with hash verification on both copies",
    "Cross-ref Backup and Data BKX items for the estate backup leg. Acceptance: both copies' manifest sha256 equal the local manifest hash; the verification lines are recorded.")
add("QUEUED", M, "Run a timed full-site disaster-recovery drill: rebuild the site in staging from the KV export and restored manuals",
    "Acceptance: drill record states restore duration, staging /health contract match, and 456/456 section parity, or lists every shortfall.")
add("QUEUED", M, "Audit the Cloudflare API token scopes used for SupDox and record the least-privilege verdict",
    "Evidence on record: the same token class could not attach custom domains (10405/10000 errors, Nov 21). Acceptance: the audit lists each scope the token holds vs each operation SupDox needs; excess scopes are named for Zack's rotation decision (rotation itself is Zack-gated, not performed).")
add("QUEUED", M, "Add the LICENSE clarifying line queued since Nov 21 to the manualforge repo and record the exact text",
    "Acceptance: the line is present in the LICENSE file (diff shown) and the recorded text matches the diff byte-for-byte.")
add("QUEUED", M, "Reconcile the manualforge repo state: current source versus the stale Oct 12 build output",
    "Acceptance: reconciliation lists the build output's provenance and either rebuilds it from source (hash recorded) or removes it from the repo tree with the reason recorded (archive, not delete).")
add("QUEUED", M, "Verify the manualforge MANUAL.md signature currency against its current bytes",
    "Acceptance: pl wsign verify verdict is recorded; if stale, the manual is re-signed after an mf check pass and the new sha256 is recorded.")
add("QUEUED", M, "Record a KV capacity probe: key count and total bytes against namespace limits with thresholds documented",
    "Acceptance: probe prints current keys/bytes and the namespace limit figures from Cloudflare docs; the headroom percentage is stated.")
add("QUEUED", M, "Start the SupDox incident log with the two founding incidents (Worker source loss; custom-domain API block) as dated entries",
    "Acceptance: the log exists with both entries carrying date, impact, and resolution state; new incidents append in the same format.")

# ---- Theme N: Custom-domain completion chain (8) ----
# INX-080 (Estate Infrastructure) is the dashboard action itself. These are the SupDox-side prep + verification items around it.
N = OWN
add("QUEUED", N, "Record the pre-attach DNS state for supdox.cutecity.cc as before-evidence",
    "Acceptance: the record lists the current DNS answers for the name (or their absence) with the probe timestamp, saved before any dashboard change.")
add("QUEUED", OWN_Z, "Prepare the Zack dashboard step card for supdox.cutecity.cc (Workers & Pages, supdox, Domains, add domain) as a filed artifact",
    "Cross-ref INX-080 (the action itself, Zack-gated). This item prepares the ask; it does not send it. Acceptance: the card artifact states the exact click path from the Nov 21 record and the expected result; it is filed, not sent.")
add("QUEUED", OWN_Z, "Verify the custom domain serves the index with a valid cert after the dashboard attach",
    "GATE: runs only after INX-080/Zack's dashboard step lands. Acceptance: https://supdox.cutecity.cc/ returns 200 with a valid cert chain (issuer + expiry recorded) and the index body lists the 5 manuals.")
add("QUEUED", N, "Verify /health on the custom domain matches the pinned contract body",
    "GATE: after the domain attach. Acceptance: body sha256 on the custom domain equals the Theme B fixture hash.")
add("QUEUED", N, "Verify deep links and search on the custom domain against the characterization fixtures",
    "GATE: after the domain attach. Acceptance: 5 sampled section URLs (one per manual) return their fixture hashes and the fixed search set reproduces its hit sets on the custom domain.")
add("QUEUED", N, "Verify the workers.dev URL keeps serving the full corpus after the domain attach",
    "Acceptance: post-attach probes of /, /health, and 5 section URLs on workers.dev all match fixtures; any break is named by route.")
add("QUEUED", N, "Update estate references to the canonical custom domain and record the grep receipt",
    "Acceptance: grep over the estate docs/manuals shows 0 stale canonical references to workers.dev as the primary URL; workers.dev remains only where labelled as the fallback.")
add("QUEUED", N, "Write the signed domain-completion close-out note (before/after DNS, cert, probe verdicts)",
    "Acceptance: the note cites the Theme N before-evidence and all post-attach verdicts; its .sig verifies with pl wsign.")

# ---- Deterministic gate + emit ----
EXISTING_TITLES = ["SupDox - worker source recovery (ownership: side chat 311cc241)"]
def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft""".split())
VERBS |= {"Re-verify", "Re-run"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"SDX-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_sdx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
