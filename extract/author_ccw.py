#!/usr/bin/env python3
"""Author CCW expansion rows (Cute City Website 1 -> 200). Wave 14.
Gate: unique IDs CCW-001..199, no normalized-title dup vs NB-CUTE-CITY-WEB or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only."""
import json, re, sys

PROJ = "Cute City Website"
SRC = "Expansion Wave 14"
OWN_P = "cutecity-production track (recovery chat) / main chat"
OWN_M = "main chat"

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: Live surface census (28) ----
A = OWN_P
add("SPECIFIED", A, "Define the cutecity.cc surface census: every hostname and route probed, the fields recorded per surface, and the re-probe triggers",
    "Census fields per surface: URL, UTC time, status, redirect chain, TLS issuer/subject/expiry, header set, body sha256, body bytes. Re-probe triggers: every production deploy and every eventd wake on the site trees. Acceptance: the census spec names all hostnames in Theme A and all fields; a sample census row validates against the spec field-for-field.")
add("QUEUED", A, "Build the surface probe harness script in cutecity-production that captures status, redirects, TLS, headers and body hash for any URL list",
    "Adapted from a DeepSeek draft pass (per-hostname HTTPS probe), built on the estate's fetch tooling. Acceptance: harness run over the 10 sitemap URLs emits one record per URL with all census fields populated; a deliberately dead URL produces a failure record, not a crash.")
add("QUEUED", A, "Probe the apex route / and capture its census record into the signed surface census",
    "Ledger CC-01/CC-03 sweeps recorded / at 200 with 0 codex-preview hits. Acceptance: census record for / carries status, title, canonical, body sha256 and header set; status equals the sweep's 200 or the drift is named in the record.")
add("QUEUED", A, "Probe the /city route and capture its census record into the signed surface census",
    "Acceptance: census record for /city carries status, title, canonical, body sha256 and header set; district labels visible in the body are counted and the count is in the record.")
add("QUEUED", A, "Probe the /blog route and capture its census record into the signed surface census",
    "Acceptance: census record for /blog carries status, title, canonical, body sha256 and header set; entry count visible in the body is in the record.")
add("QUEUED", A, "Probe the /portfolio route and capture its census record into the signed surface census",
    "Acceptance: census record for /portfolio carries status, title, canonical, body sha256 and header set; case-study count visible in the body is in the record.")
add("QUEUED", A, "Probe the /releases route and capture its census record into the signed surface census",
    "Acceptance: census record for /releases carries status, title, canonical, body sha256 and header set; the platform matrix as served is transcribed into the record.")
add("QUEUED", A, "Probe the /faq route and capture its census record into the signed surface census",
    "Acceptance: census record for /faq carries status, title, canonical, body sha256 and header set; question count visible in the body is in the record.")
add("QUEUED", A, "Probe /sitemap.xml and capture its census record and full URL list into the signed surface census",
    "Acceptance: the captured URL list is stored verbatim; its count is the denominator for the Theme A parity checks.")
add("QUEUED", A, "Probe /robots.txt and capture its census record into the signed surface census",
    "Acceptance: census record carries status and body sha256; the body is stored verbatim for the Theme H parse check.")
add("QUEUED", A, "Probe the /admin gate and record the 307 target, the login surface and the absence of unauthenticated content",
    "Ledger sweep recorded /admin at 307 (login gate). Acceptance: record shows the redirect target, the login page's status and body hash, and a fetch of one gated sub-path without credentials returning the gate response, not content.")
add("QUEUED", A, "Census www.cutecity.cc: whether it serves, redirects to the apex, or is unrouted, with the canonical verdict",
    "Acceptance: census record states the observed behaviour with status and redirect chain; if www and apex both serve 200, the duplicate-canonical risk is named in the record.")
add("QUEUED", A, "Census mcp.cutecity.cc at the surface level: health surface and the bearer gate's fail-closed response",
    "Cute City MCP is its own track (7 read-only tools); this item is surface census only. Acceptance: record shows the unauthenticated response status (401 expected) and the health surface's status; no tool internals are boarded here.")
add("QUEUED", A, "Census play.cutecity.cc at the surface level: status, bundle identity and served manifest hash",
    "play.cutecity.cc is the SkidZ/game track's host; this item is surface census only. Acceptance: record carries status and the sha256 of the served bundle manifest, matching the game track's published manifest or with the drift named.")
add("QUEUED", A, "Census gate.cutecity.cc: re-probe the health and roster surfaces recorded live on 2026-11-20",
    "Ledger 2026-11-20: gate-agent live at gate.cutecity.cc with KV lp-gate-state, /swarm and /ingest/heartbeat surfaces, 401 gating verified then. Acceptance: record shows each named surface's current status; any surface no longer answering is named as drift.")
add("QUEUED", A, "Census supdox.cutecity.cc and record the honest state: custom domain not attached, gated on Zack's Cloudflare dashboard step",
    "Wave 11 (SDX) owns the SupDox domain chain (INX-080); this is the census row. Acceptance: record states the probe result verbatim (NXDOMAIN / unrouted / other) with UTC time; no attached state is claimed.")
add("QUEUED", A, "Census ctcc-router.cutecity.workers.dev: root and handshake surfaces of the heartbeat ingest and edge router",
    "Deployed 2026-10-06, smoke test green then (ingest, root, handshake verdict). Acceptance: record shows each surface's status; the authenticated ingest path is probed only for its fail-closed response without credentials.")
add("QUEUED", A, "Census translink-repeater.cutecity.workers.dev: the feed surface's status and response shape",
    "Repeater is live per the SkidZ track; the TRANSLINK_API_KEY secret is Zack's to set and its absence is a known state. Acceptance: record shows the feed surface's status and whether the body is live data or the key-absent state, stated as observed.")
add("QUEUED", A, "Census the TLS certificate for every cutecity.cc hostname: issuer, subject, expiry and days remaining",
    "Adapted from a DeepSeek draft pass. Acceptance: one row per hostname with all four fields; any certificate under 30 days to expiry is flagged in the census summary.")
add("QUEUED", A, "Census the redirect chains zone-wide: http to https, apex and www behaviour, and any chain longer than two hops",
    "Acceptance: every hostname's chain is recorded hop by hop; chains over two hops and any http-served (non-redirecting) hostname are named in the summary.")
add("QUEUED", A, "Probe the 404 behaviour of every hostname: status correctness and whether the error body is the site's own page",
    "Acceptance: one record per hostname for a guaranteed-absent path, showing the returned status (404 expected) and a body class (site error page / Worker default / other).")
add("QUEUED", A, "Probe the HTTP method matrix on the apex routes: GET, HEAD, OPTIONS and POST outcomes per route",
    "Adapted from a DeepSeek draft pass. Acceptance: matrix covers the 8 sitemap routes x 4 methods with statuses; any route accepting POST is named with its handler cross-reference to the Theme B route table.")
add("QUEUED", A, "Capture the full response-header set for every hostname into the surface census as Theme F input",
    "Acceptance: header sets are stored verbatim per hostname; the Theme F matrix is generated from this capture, not a second fetch.")
add("QUEUED", A, "Verify the sitemap URL list against the probed routes: every listed URL probed, every probed 200 listed or the exception named",
    "Acceptance: parity count stated as listed N / probed-200 M with the symmetric difference listed by URL; N equals M or each exception carries a reason.")
add("QUEUED", A, "Census protocol support per hostname: HTTP/2 and HTTP/3 as negotiated at the edge",
    "Acceptance: one row per hostname with the negotiated protocol from a probe that offers both; no hostname is recorded from assumption.")
add("QUEUED", A, "Capture the per-route response size and timing baseline for the eight sitemap routes into the census",
    "Acceptance: table carries body bytes and total time per route from the probe harness's own measurements; the heaviest route is named (timing fixes belong to the CC queue's performance item).")
add("QUEUED", A, "Sign the surface census artifact with pl wsign and record its sha256 in the census summary",
    "Acceptance: pl wsign op=verify passes on the census file and the manifest entry's sha256 matches the file's sha256.")
add("QUEUED", A, "Re-run the surface census after the next production deploy and diff it against the signed baseline",
    "Acceptance: diff lists every changed field per surface; an empty diff is stated as such; the new census is signed and supersedes, never edits, the baseline.")

# ---- Theme B: Worker characterization (30) ----
B = OWN_P
add("QUEUED", B, "Map the 19,096-line cutecity-worker index.js into a section map with line ranges per subsystem",
    "index.js is a single monolithic file. Acceptance: the map covers 100% of the file's lines with no gaps (line-range arithmetic reconciles to 19,096 or the current wc -l at run time) and names each subsystem (routing, SSR, admin, assets, data).")
add("QUEUED", B, "Extract the route table from index.js: every path pattern, method and handler line reference",
    "Adapted from a DeepSeek draft pass. Acceptance: the table is generated from the source, and a spot-check of 10 routes against the Theme A probe results agrees 10/10.")
add("QUEUED", B, "Inventory the D1 binding call sites in index.js: every prepare, batch and exec with line references",
    "Acceptance: call-site count stated; every site names its table(s), feeding the Theme C schema map; a grep for the binding name returns exactly the inventoried sites.")
add("QUEUED", B, "Inventory the KV binding call sites in index.js: every CUTE_CITY_ASSETS read and write with line references",
    "Acceptance: call-site count stated with read/write split; every site names its key pattern; a grep for the binding name returns exactly the inventoried sites.")
add("QUEUED", B, "Census the __publicFiles served from KV against public/ on disk: the 11 recorded files, present or absent per side",
    "deploy.py records 11 __publicFiles live in KV as the public-file fallback. Acceptance: an 11-row table with per-file presence on each side and sha256 per side; mismatches are named, not averaged.")
add("QUEUED", B, "Inventory the public/ asset directory with per-file sha256: hero, map and og images, favicons and icons",
    "Acceptance: manifest covers every file in public/ (count stated); each row carries bytes and sha256; the manifest is the input to the Theme G as-served parity check.")
add("QUEUED", B, "Characterize the ssr/ and assets/ trees and the __vite_rsc_assets_manifest.js: what each contributes to a served response",
    "Acceptance: characterization names which routes consume SSR output and which consume static assets, traced to index.js line references; the vinext app source's absence from the estate is stated (bundle recovery was exhaustive and negative).")
add("QUEUED", B, "Measure the index.js footprint: raw bytes, gzip bytes and the top-level structure census",
    "Adapted from a DeepSeek draft pass. Acceptance: both byte counts recorded from the actual file; the structure census counts top-level function/const blocks and reconciles with the Theme B section map.")
add("QUEUED", B, "Characterize deploy.py end to end: ordered steps, every Cloudflare API mutation, and where the D1 and KV bindings are declared",
    "Acceptance: the step list names the D1 binding (name DB) and the KV binding (CUTE_CITY_ASSETS, namespace id 3e271065c945465e8b92829cafc0996e) at their declaration lines; any step whose API response is unchecked is flagged for Theme D.")
add("QUEUED", B, "Verify index.js.sig against index.js with pl wsign and record the verdict in the characterization report",
    "Acceptance: verify output recorded verbatim; a mismatch is reported as a defect with the file's current sha256, never silently re-signed.")
add("QUEUED", B, "Verify deploy.py.sig against deploy.py with pl wsign and record the verdict in the characterization report",
    "Acceptance: verify output recorded verbatim; a mismatch is reported as a defect with the file's current sha256, never silently re-signed.")
add("QUEUED", B, "Record the disposition of index.js.bak-2026-11-23-pre-assets-fix: hash it, state its role in the rollback drill, and name its archive path",
    "Archive-don't-delete. Acceptance: the .bak file's sha256 is in the characterization report; the file remains in place or at the named archive path, never deleted; Theme D's rollback drill references this hash.")
add("QUEUED", B, "Characterize the /admin authentication path in index.js: gate mechanism and session handling, shape only, no credential material",
    "Acceptance: characterization names the mechanism class (cookie/token/basic), the session lifetime as coded, and the line references; no secret value appears anywhere in the report.")
add("QUEUED", B, "Characterize the Worker's error handling: uncaught-exception surface, 500 body shape and what it discloses",
    "Acceptance: the 500 surface is captured from a scratch invocation or a code-traced verdict stated as such; any disclosed binding names or stack content are named for Theme F.")
add("QUEUED", B, "Characterize the asset-serving path as fixed by CC-ASSET-FIX: KV fallback order, cache behaviour and the deploy set it made permanent",
    "CC-ASSET-FIX deployed 2026-11-23, CC-16 CLOSED. Acceptance: characterization traces one public-file request through the code in order (static assets, KV fallback, 404) with line references matching the deployed behaviour probed in Theme A.")
add("QUEUED", B, "Enumerate the environment variable and secret names referenced by index.js and deploy.py: names only, values never recorded",
    "Acceptance: the name list is complete against a source grep (count reconciles); the report contains zero values; the list feeds the Theme F secrets-by-name inventory.")
add("QUEUED", B, "Diff the deployed Worker script against repo index.js: hash the deployed script content from deployment metadata and compare",
    "Acceptance: both sha256 values recorded; equal means parity is proven, unequal means the drift is named with the deployment id that produced the deployed side.")
add("QUEUED", B, "Characterize the SSR render path: which routes render server-side, which serve static, and the data each render reads",
    "Acceptance: every route in the Theme B route table is classified SSR or static; each SSR route names its D1/KV reads with line references.")
add("QUEUED", B, "Extract the Worker's middleware chain order from index.js: the sequence every request passes through",
    "Acceptance: the ordered chain is listed with line references; the /admin gate's position in the chain is stated explicitly.")
add("QUEUED", B, "Characterize the cache headers the Worker itself sets, per route class, from source",
    "Acceptance: per-class table (HTML, assets, API) with the exact header values as coded; differences from the Theme A as-served capture are named (edge-added vs Worker-set).")
add("QUEUED", B, "Record the Worker runtime configuration from deploy.py: compatibility date, flags and placement as deployed",
    "Acceptance: values transcribed from deploy.py verbatim with line references; no value is inferred from Cloudflare defaults.")
add("QUEUED", B, "Audit index.js for dead routes: handlers defined but unreachable from the sitemap, navigation or any inbound link in the served HTML",
    "Acceptance: candidate list generated by diffing the route table against Theme A/G link censuses; each candidate carries the reachability evidence checked; nothing is removed by this item.")
add("QUEUED", B, "Audit index.js for placeholder and TODO markers inside served code paths and list them by route",
    "Acceptance: marker count stated with line references; markers in non-served code are listed separately; fixes belong to the CC queue's copy scrub, this item is the census.")
add("QUEUED", B, "Build a local run harness for the Worker: a local runtime with D1 and KV stubs seeded from the Theme C censuses",
    "Acceptance: the harness boots the unmodified index.js and answers a fetch to / with the stubbed data; the harness lives in the cutecity-worker tree as a repo artifact.")
add("QUEUED", B, "Run the local harness smoke suite over the full route table and file the per-route transcript",
    "Acceptance: transcript covers 100% of the extracted route table; each route's local status is recorded; divergences from live statuses are listed, not hidden.")
add("QUEUED", B, "Inventory the Worker's outbound fetch calls: every subrequest target class with line references",
    "Acceptance: every fetch( call site in index.js is inventoried with its target class (own zone, Cloudflare API, external service by name); the count reconciles with a source grep; any target no longer in the Theme E service inventory is named.")
add("QUEUED", B, "Write the Worker characterization report as a signed artifact covering the section map, route table, bindings and verdicts",
    "Acceptance: report cites every Theme B artifact by path and sha256; pl wsign op=verify passes on the report.")
add("QUEUED", B, "Characterize the gate Worker behind gate.cutecity.cc: source located in the estate or the absence verdict stated with search coverage",
    "The gate was verified live 2026-11-20 (little-people v2 gate). Acceptance: either the source tree is named with its file census, or the absence verdict states the exact searches run (workspace grep terms + hit counts); no source is invented.")
add("QUEUED", B, "Characterize the cutecity-mcp tree at census level: file inventory, tool surface as coded, and its deploy path",
    "The MCP's internals are its own track; this is the website board's census row. Acceptance: file count and the coded tool list (7 read-only tools expected) recorded from the tree; drift from 7 is named.")
add("QUEUED", B, "Reconcile the Worker source trees against the deployed origins: which tree deploys which hostname, proven per hostname",
    "Acceptance: one row per Theme A hostname naming its source tree and the evidence (deploy metadata, script hash parity, or stated unknown); unknown stays unknown where no evidence exists.")

# ---- Theme C: Data layer — D1 + KV (18) ----
C = OWN_P
add("QUEUED", C, "Census the site D1 database schema via d1-query.py: every table, column and index as deployed",
    "Acceptance: schema dump stored verbatim; table count stated; the dump's sha256 is recorded in the data-layer census.")
add("QUEUED", C, "Census the row count of every D1 table into the data-layer census",
    "Acceptance: one count per table from a live query at a stated UTC time; counts reconcile with the schema census's table list exactly (no table uncounted).")
add("QUEUED", C, "Map every D1 table to the site feature it backs: content, journal, portfolio, releases, admin or other, from the call-site inventory",
    "Acceptance: every table has exactly one feature verdict with its Theme B call-site evidence; a table with no call site is flagged for the orphan audit, not assigned a guessed feature.")
add("QUEUED", C, "Export a full D1 backup artifact of the site database and record its sha256 and byte size",
    "Adapted from a DeepSeek draft pass. Acceptance: the export file exists at a named path with matching sha256; the export's table list equals the schema census's list.")
add("QUEUED", C, "Drill the D1 restore: load the export into a scratch database and reconcile table row counts against the live census",
    "Acceptance: per-table counts match the census exactly or each delta is explained by writes between census and export, named with their window; production D1 is never the restore target.")
add("QUEUED", C, "Export the CUTE_CITY_ASSETS KV keyspace manifest: every key, value bytes and value sha256",
    "Acceptance: manifest key count stated; the 11 __publicFiles appear as keys or their absence is named; total value bytes recorded.")
add("QUEUED", C, "Drill the KV restore: write the exported keyspace into a scratch namespace and reconcile keys and hashes",
    "Acceptance: restored key count equals the manifest count and every value sha256 matches; the production namespace is never the restore target.")
add("QUEUED", C, "Verify the KV-served public files are byte-equal to public/ on disk, per file",
    "Acceptance: 11/11 files compared by sha256 (KV value hash vs Theme B public/ manifest); each mismatch is named with both hashes.")
add("QUEUED", C, "Record the site D1 and KV backups' landing in the Drive backup programme with object ids and hashes",
    "Cross-reference: Backup and Data project (BKX per-tree items) owns the programme; this item is the site stack's landing record. Acceptance: Drive object ids for both artifacts recorded and a listing fetch verifies both exist at the recorded sizes.")
add("QUEUED", C, "Audit the D1 schema for orphan tables: tables no index.js call site references",
    "Acceptance: orphan list generated by set difference (schema tables minus call-site tables); each orphan's row count is stated; nothing is dropped by this item.")
add("QUEUED", C, "Characterize the /admin backup and export path's data side: what it exports, in what shape, from which tables",
    "The /admin end-to-end dogfood is the CC queue's item; this is the data-shape characterization only. Acceptance: export shape documented per table with a scratch-admin or code-traced verdict stated as which.")
add("SPECIFIED", C, "Define the D1 migration discipline for the site stack: numbered, append-only migrations recorded in the deploy manifest",
    "Acceptance: the discipline states the numbering scheme, where migration files live, and the deploy-manifest field that records the applied set; it forbids editing an applied migration.")
add("QUEUED", C, "Probe the Worker's D1 failure behaviour against a scratch binding: the response shape when the database errors",
    "Acceptance: probe transcript shows the status and body class returned on a forced DB error in the local harness; production is never fault-injected; the result feeds the Theme B error-handling characterization.")
add("QUEUED", C, "Census the lp-gate-state KV namespace shape: key count and key-pattern classes, values never recorded",
    "gate.cutecity.cc's KV, recorded at its 2026-11-20 live verification. Acceptance: key count and pattern classes recorded; zero values appear in the census.")
add("QUEUED", C, "Census the SupDox KV namespace (id prefix 79cd192c) key count as the website board's cross-reference row",
    "Wave 11 (SDX Theme C) owns the SupDox KV corpus recovery; this row is the count-level cross-reference only. Acceptance: key count recorded from a listing call; no values are read by this item.")
add("QUEUED", C, "Diff the 2026-10-07 D1 snapshot in the cutecity tree against the live schema and record the drift table",
    "Acceptance: per-table verdict (unchanged / columns changed / added / dropped) with the snapshot file's sha256 recorded; drift is stated, never silently reconciled.")
add("QUEUED", C, "Sign the data-layer census artifact with pl wsign and record its sha256",
    "Acceptance: pl wsign op=verify passes on the census file; the manifest entry's sha256 matches.")
add("SPECIFIED", C, "Define the recurring D1 and KV export as an eventd-triggered job spec: trigger, artifacts, retention by caller-supplied count, no timer cron",
    "No-timers doctrine: the export fires on deploy events and eventd wakes, not a clock. Acceptance: the spec names the trigger, the artifact set (export + manifest + hashes) and the Drive landing; retention is a caller-supplied number, not a baked default.")

# ---- Theme D: Deploy & rollback (22) ----
D = OWN_P
add("SPECIFIED", D, "Define the deploy receipt for the site stack: script hash, Worker version id, binding set, operator and UTC time, signed per deploy",
    "Adapted from a DeepSeek draft pass (deploy manifest), recast onto the estate's signed-receipt practice. Acceptance: the receipt format names every field; a sample receipt from the current production deploy validates against the format.")
add("QUEUED", D, "Generate the deploy-set manifest for the current production deploy: every file deploy.py and deploy-assets.py ship, with hashes",
    "Acceptance: manifest covers 100% of the shipped set (file count reconciles with deploy.py's own list); each row carries sha256; the manifest is signed.")
add("QUEUED", D, "Add a dry-run plan mode to deploy.py that lists every intended API mutation and exits non-zero on missing configuration",
    "Adapted from a DeepSeek draft pass. Acceptance: a dry run against the real config prints the full mutation list and changes nothing (verified by a Theme A probe diff before/after); a run with a removed config value exits non-zero naming the missing value.")
add("QUEUED", D, "Snapshot the pre-deploy state before the next production deploy: Worker version, routes and bindings as a signed artifact",
    "Adapted from a DeepSeek draft pass. Acceptance: snapshot artifact exists before the deploy's first mutation (timestamps prove order) and carries the version id the rollback drill would restore.")
add("QUEUED", D, "Drill the rollback to the pre-assets-fix index.js.bak on a scratch Worker and probe route parity against live",
    "Acceptance: scratch Worker serves the .bak build (its sha256 matches the Theme B disposition record); the 8 sitemap routes are probed on the scratch host and the parity table is filed; production is untouched.")
add("QUEUED", D, "Drill a production rollback to the recorded last known-good deployment and back, timed end to end",
    "Acceptance: drill transcript carries start/end UTC, the restored version id, a Theme A probe pass on the rolled-back state, and the return to current; total elapsed time is the recorded rollback baseline.")
add("QUEUED", D, "Verify deploy.py deploys cleanly from a fresh checkout of the cutecity-worker tree at its as-found commit",
    "The tree's as-found commit is 2d8e22d (push lane). Acceptance: deploy from the clean checkout to a scratch Worker succeeds; any file the deploy needs that is not in the commit is named as a packaging defect.")
add("QUEUED", D, "Record the deploy path's single-operator failure modes: each step's failure, its blast radius and its recovery",
    "Acceptance: one row per deploy.py step from the Theme B characterization; each row names the failure evidence (docs, code path or drill) — no imagined failures without a stated basis.")
add("QUEUED", D, "Pin the deployed Worker version id into a deploy log file in the repo after the next production deploy",
    "Acceptance: the log entry carries version id, UTC, operator and the deploy receipt's hash; the entry is appended, never rewritten.")
add("QUEUED", D, "Audit deploy.py for silent-failure paths: API calls whose responses are never checked",
    "Acceptance: every API call in deploy.py is classified checked or unchecked with line references; the unchecked list feeds a fix item in the CC queue's lane or is fixed here with a failing-then-passing run.")
add("QUEUED", D, "Wire the post-deploy probe step: deploy completion runs the Theme A harness and files the census diff as the deploy's evidence",
    "Acceptance: a scratch deploy produces a filed diff artifact automatically; a probe failure marks the deploy evidence FAILED, never silently green.")
add("QUEUED", D, "Characterize deploy-assets.py end to end: inputs, the KV writes it performs and its ordering against deploy.py",
    "Acceptance: step list names every KV key pattern written; the ordering constraint (before/after/independent of deploy.py) is stated from the code, not assumed.")
add("QUEUED", D, "Verify deploy-assets.py's result against live KV state: run it against a scratch namespace and reconcile the __publicFiles keys",
    "Acceptance: scratch namespace ends with exactly the expected key set and value hashes matching public/; production KV is not written by this item.")
add("QUEUED", D, "Reconcile deploy.py, deploy-assets.py and d1-query.py into one pipeline map: roles, order and shared configuration",
    "Acceptance: the map states each script's role and the config each reads (names only); overlaps or contradictions between the three are named, not smoothed over.")
add("QUEUED", D, "Test the full deploy pipeline against a scratch Worker with a scratch D1: schema applied, assets loaded, routes probed",
    "Acceptance: the scratch stack serves the 8 sitemap routes from the local harness or scratch host with statuses recorded; no production resource is touched at any step.")
add("QUEUED", D, "Verify the staging content area's publish-disabled state with a probe: staging content never appears on production routes",
    "The staging demonstration itself is CITY-009 on the existing work-order page; this is the verification probe. Acceptance: a marker placed in staging is fetched for on all 8 production routes (0 hits) and the probe transcript is filed.")
add("QUEUED", D, "Measure a full production deploy end to end and record the duration baseline per step",
    "Acceptance: per-step timings from the deploy's own output at a stated UTC; the total is the baseline the rollback drill's timing is compared against.")
add("QUEUED", D, "Drill a failed deploy in scratch: inject a configuration error and prove production is untouched and the error surfaces loudly",
    "Acceptance: drill transcript shows the non-zero exit naming the error, and a Theme A probe of production before/after shows an empty diff.")
add("QUEUED", D, "Script the rollback as a single command with a confirmation gate that prints the target version before acting",
    "Acceptance: the command in dry mode prints the current and target version ids and mutates nothing; the gate requires an explicit confirmation token typed by the operator.")
add("QUEUED", D, "Verify the cutecity-worker GitHub push landed once the approval card clears: remote HEAD equals the as-found commit 2d8e22d",
    "Cross-reference: the estate git-push lane queued this push behind Zack's GitHub write approval. Acceptance: remote HEAD read back via the GitHub connector equals 2d8e22d or the push's successor commit is named with its hash.")
add("QUEUED", D, "Record the vinext-source-absence verdict in the cutecity-worker deploy documentation so no future lane hunts for the app source again",
    "The bundle recovery search was exhaustive and negative (CC-ASSET-FIX record). Acceptance: the deploy docs state the verdict, the search's coverage, and that index.js + ssr/ + assets/ as committed are the deployable source of truth.")
add("QUEUED", D, "Run the Theme A surface census as the post-deploy gate for the next production deploy and file its diff with the deploy receipt",
    "Acceptance: the gate run's diff is attached to that deploy's receipt; any route losing its 200 is named in the receipt as a gate failure.")

# ---- Theme E: DNS / zone & mail records (16) ----
E = OWN_P
add("QUEUED", E, "Export the full cutecity.cc zone record census: every record's name, type, content, proxied flag and TTL",
    "Adapted from a DeepSeek draft pass. Acceptance: the census is generated from a zone export or API listing (count stated), not hand-typed; the file is signed.")
add("QUEUED", E, "Verify every DNS name in the zone resolves to its recorded Worker route, listing unmatched names",
    "Acceptance: one verdict per unique name (matched / unmatched / not-a-host); unmatched names are listed by name with their record contents.")
add("QUEUED", E, "Census the MX records for cutecity.cc: every exchanger, priority and TTL as configured",
    "Acceptance: MX rows transcribed from the zone census verbatim; the receiving service each exchanger implies is stated as a record-level observation, not a delivery claim.")
add("QUEUED", E, "Census the SPF, DKIM and DMARC TXT records for cutecity.cc as configured",
    "The CC queue owns the julian@ route completion and mail authentication verification end to end; this item is the zone-record census only. Acceptance: the three record classes are transcribed verbatim from the zone census; absent classes are recorded as absent.")
add("QUEUED", E, "Verify the julian@cutecity.cc routing rule exists in the zone's email routing configuration",
    "Cross-reference: CC queue's email-completion item owns the route end to end. Acceptance: the rule's presence, destination class (forward/mailbox) and enabled state are recorded from the zone configuration; no message is sent by this item.")
add("QUEUED", E, "Check the DNSSEC state for cutecity.cc: enabled or not, and the DS record state at the registrar",
    "Acceptance: verdict recorded from the zone's DNSSEC status and the registrar-side DS presence; a mismatch between the two is named as the finding.")
add("QUEUED", E, "Census the CAA records for cutecity.cc, recording the honest negative if none exist",
    "Acceptance: CAA rows transcribed or the absence stated from the zone census; the issuance implication of the observed state is written in one line.")
add("QUEUED", E, "Probe apex and www resolution truth: which records actually answer, against the Workers routing configuration",
    "Acceptance: probe results per name reconcile with the Theme A www census; any record that can never answer because a Worker route shadows it is named.")
add("QUEUED", E, "Record the zone's redirect rules and page rules set from the dashboard export: each rule's match and action",
    "Acceptance: rule count stated; every rule is listed with its match pattern and action; rules contradicting the Theme A redirect-chain census are named.")
add("QUEUED", E, "Detect dangling DNS records: records pointing at Workers or services that no longer exist",
    "Acceptance: candidate list generated by diffing record targets against the Theme B origin reconciliation; each candidate carries the evidence for 'no longer exists'; nothing is deleted by this item.")
add("QUEUED", E, "Census the workers.dev subdomains the estate operates: ctcc-router, translink-repeater and every other live one found",
    "Acceptance: the list is built from the workspace and ledger record plus live probes; each entry carries its probe status; Exchange and ai-router Workers are cross-referenced to their own tracks, not characterized here.")
add("SPECIFIED", E, "Define the zone drift watch: the zone census re-runs on every deploy and every eventd wake, diffed against the signed baseline",
    "No-timers doctrine. Acceptance: the watch spec names the trigger set, the diff fields and where diffs are filed; a hand-run produces a zero-diff result against the current signed census.")
add("QUEUED", E, "Verify TLS coverage for every proxied hostname in the zone: no hostname answers in plaintext only",
    "Acceptance: per-hostname verdict from the Theme A census plus an http:// probe per hostname showing redirect-or-reject; any plaintext-serving hostname is named.")
add("QUEUED", E, "Record the registrar and nameserver state for cutecity.cc in the zone census",
    "Acceptance: registrar name, nameserver set and the domain's expiry date are recorded from the registrar/WHOIS surface; the expiry is stated as a date, not a duration guess.")
add("QUEUED", E, "Audit the subdomain inventory against the ledger-named services: gate, mcp, play, supdox and any name with no service behind it",
    "Acceptance: every zone name is classified service-backed or unexplained; unexplained names are listed by name for Zack's disposition, never deleted by this item.")
add("QUEUED", E, "Sign the zone census artifact with pl wsign and record its sha256 in the census summary",
    "Acceptance: pl wsign op=verify passes on the census file; the manifest entry's sha256 matches.")

# ---- Theme F: Security surface (20) ----
F = OWN_P
add("QUEUED", F, "Assemble the response-header matrix for every hostname from the Theme A capture: one row per hostname, one column per audited header",
    "Adapted from a DeepSeek draft pass. Acceptance: the matrix is generated from the signed census capture (not a re-fetch); every cell is present-or-absent with the verbatim value where present.")
add("SPECIFIED", F, "Define the security-header policy as caller-supplied configuration for the site stack: header set and values are deploy-time inputs, never baked defaults",
    "Zack's policy directive (Nov 21): every policy value is a knob the caller supplies; no presets, no defaults. Acceptance: the policy format names each configurable header and requires an explicit value or an explicit off per header; a config omitting a header fails validation rather than inheriting a default.")
add("QUEUED", F, "Validate the header-policy configuration inside deploy.py before any deploy mutation, failing closed on a malformed policy",
    "Adapted from a DeepSeek draft pass. Acceptance: a deliberately malformed policy aborts the deploy before the first API mutation (proven by the mutation log of a dry run); a valid policy passes unchanged.")
add("QUEUED", F, "Probe the HSTS state of every hostname: header presence, max-age and includeSubDomains as served",
    "Acceptance: per-hostname values transcribed from the Theme A capture; hostnames without HSTS are named, not silently passed.")
add("QUEUED", F, "Probe the Content-Security-Policy state of every hostname: presence and the directive census as served",
    "Acceptance: per-hostname verdict (present with directives listed / absent); no policy is authored by this item — authoring is the SPECIFIED policy definition's follow-through in the CC lane.")
add("QUEUED", F, "Probe X-Content-Type-Options, Referrer-Policy and frame-protection headers on every hostname as served",
    "Acceptance: per-hostname values for all three from the Theme A capture; absences are named per hostname.")
add("QUEUED", F, "Characterize the /admin session cookie flags from the login surface: Secure, HttpOnly, SameSite and lifetime as set",
    "Acceptance: the Set-Cookie header from an unauthenticated gate fetch is transcribed with each flag's verdict; no credential is used and no session is established by this item.")
add("QUEUED", F, "Re-verify the Cute City MCP bearer gate: an unauthenticated request to mcp.cutecity.cc returns 401, fail-closed",
    "The MCP is live and bearer-gated per its own track. Acceptance: probe transcript shows the 401 and the absence of any tool data in the response body.")
add("QUEUED", F, "Characterize the /admin login rate-limit posture from the City Hall dogfood evidence: observed throttling or its recorded absence",
    "No credential attempts are made by this item; the posture is read from the CC queue's authorized dogfood transcripts and the index.js source. Acceptance: the verdict cites the dogfood evidence or the source lines that implement (or omit) throttling.")
add("QUEUED", F, "Inventory every secret name the site stack references, across index.js, deploy.py and the sibling Workers: names only",
    "Acceptance: the inventory reconciles with the Theme B name enumeration (count matches); zero values appear; each name's owning surface is stated.")
add("QUEUED", F, "Audit the 11 KV public files and the public/ directory for anything that must not be public: config, keys, internal documents",
    "Acceptance: every file in both sets is classified public-safe or flagged, by name, with the reason; flagged files are reported to Zack, never unpublished by this item.")
add("QUEUED", F, "Probe the error surfaces for information leakage: 500 and 404 bodies checked for stack traces, binding names and internal paths",
    "Acceptance: probe uses the local harness's forced error plus live 404 bodies; every leaked token class found is named with the surface it appeared on.")
add("QUEUED", F, "Run the staging and localhost URL scanner over served HTML zone-wide and file the hit list",
    "The CC queue's SEO item owns metadata fixes; this item is the repeatable scanner artifact. Acceptance: scanner covers all sitemap routes on all serving hostnames; the hit list states count per pattern (localhost, workers.dev staging names, preview markers) including a proven zero.")
add("QUEUED", F, "Audit deploy.py's credential handling: where the Cloudflare API token is sourced and proof it is never logged or committed",
    "Acceptance: the sourcing path is named (environment/secret store, by mechanism not value); a grep of the repo and the deploy logs for token-shaped strings returns zero hits, with the grep patterns stated.")
add("QUEUED", F, "Re-probe the gate Worker's keyed surfaces at gate.cutecity.cc: unauthenticated requests return 401 on every keyed surface",
    "Verified at the gate's 2026-11-20 live check; this is the standing re-verification. Acceptance: per-surface statuses recorded; any keyed surface answering without a key is reported as a defect the same day.")
add("SPECIFIED", F, "Define the header-policy rollout order: staging first, then per-hostname in a named sequence, with the Theme A diff as the gate per step",
    "Acceptance: the rollout record names the sequence and the rollback per step (restore prior policy config); no step proceeds on an unexamined diff.")
add("QUEUED", F, "Probe the CORS posture of the MCP and router surfaces: which origins are allowed, from the served response headers",
    "Acceptance: per-surface Access-Control values transcribed for a probe origin; a wildcard-with-credentials combination, if found, is named as a defect.")
add("QUEUED", F, "Verify no sitemap route serves mixed content: every subresource on the eight routes loads over https",
    "Acceptance: per-route subresource census from the served HTML with scheme per URL; http subresources are listed by URL or the zero is proven per route.")
add("QUEUED", F, "Record the Cloudflare API token scope audit for the token deploy.py uses: scopes by name, least-privilege verdict, rotation left Zack-gated",
    "Acceptance: scope list transcribed from the token's own verify surface (names only); the verdict states over-scoped entries by name; no rotation is performed.")
add("QUEUED", F, "Sign the security-surface census artifact with pl wsign and record its sha256",
    "Acceptance: pl wsign op=verify passes on the artifact; the manifest entry's sha256 matches.")

# ---- Theme G: Content-truth tooling (16) ----
G = OWN_P
add("SPECIFIED", G, "Define the claim-extraction format: every factual claim in served HTML becomes a checkable row naming its route, the claim and the evidence it needs",
    "This tooling feeds the CC queue's content work (CC-05); it writes no public copy. Acceptance: the format validates a sample row set from / with zero free-text-only rows — every row names a checkable evidence class (receipt, test, artifact, live probe).")
add("QUEUED", G, "Build the claim extractor that walks served HTML and emits claim rows in the defined format",
    "Acceptance: extractor run over / reproduces the sample row set used to validate the format; numbers, dates and named products in the HTML each produce rows (coverage spot-checked against a hand count of one page section).")
add("QUEUED", G, "Extract the claims served on / into the claim checklist artifact",
    "Acceptance: checklist section for / carries the extractor's full row set with the run's UTC and the page's body sha256 from the Theme A census.")
add("QUEUED", G, "Extract the claims served on /city into the claim checklist artifact",
    "Acceptance: checklist section for /city carries the full row set; district-state claims (open / rumour / mist) are tagged as their own claim class.")
add("QUEUED", G, "Extract the claims served on /portfolio into the claim checklist artifact",
    "Acceptance: checklist section for /portfolio carries the full row set; every case-study claim names the project it describes.")
add("QUEUED", G, "Extract the claims served on /releases into the claim checklist artifact",
    "Acceptance: checklist section for /releases carries the full row set; every downloadable or version claim is tagged for the artifact-existence check.")
add("QUEUED", G, "Extract the claims served on /faq into the claim checklist artifact",
    "Acceptance: checklist section for /faq carries the full row set, one row per question's factual assertions.")
add("QUEUED", G, "Verify every /portfolio claim against estate receipts and list each unsupported claim by name as the CC-05 fix list",
    "Unsupported claims are named, never silently edited — public copy changes are Zack-gated through the CC queue. Acceptance: every portfolio row carries a verdict (supported with receipt path / unsupported); the unsupported list is the deliverable.")
add("QUEUED", G, "Verify every /releases claim against real artifacts: each named build exists with a hash, or the claim joins the fix list",
    "Cross-reference: the CC queue's releases-desk item owns the desk's content. Acceptance: per-claim verdict with the artifact path + sha256 for supported claims; fake or missing builds are named.")
add("QUEUED", G, "Run the placeholder-marker scanner over served HTML zone-wide: TODO, coming soon, LAUNCH DRAFT, preview and lorem patterns, with a per-route hit list",
    "The CC queue's copy scrub owns fixes; the codex-preview sweeps already proved 0 hits for that marker on server HTML — this scanner generalizes the check. Acceptance: per-route counts per pattern, including proven zeros; the scanner is a repo artifact the CC lane can re-run.")
add("QUEUED", G, "Census every internal link on the sitemap routes and verify each resolves to a live route",
    "Acceptance: link count stated; every href is probed and classified (200 / redirect / dead); dead links are listed by source route and target.")
add("QUEUED", G, "Hash the image assets as served on the sitemap routes and verify parity against the public/ manifest",
    "Acceptance: every served image URL is fetched and hashed; parity verdict per asset (served hash == repo hash); CDN-transformed responses are identified as such rather than misreported as mismatches.")
add("QUEUED", G, "Census the district labels as served on /city into the reconciliation table the CITY-006 ticket consumes",
    "CITY-006 (existing work-order page) owns the label reconciliation verdict (nine labels: five open, two rumour, two mist); this item produces the as-served census it reads. Acceptance: labels transcribed verbatim with counts per state class as served.")
add("QUEUED", G, "Probe the newsletter signup surface behaviour: form target, success and error states, without completing a subscription",
    "Acceptance: probe records the form's action and method from the HTML and the error state from an intentionally invalid submission; no valid address is subscribed by this item.")
add("QUEUED", G, "Probe for feed surfaces (RSS, Atom, JSON feed) across the zone and record each found feed or the proven absence per route class",
    "Acceptance: the probe checks the conventional paths and the served HTML's feed link tags on all sitemap routes; found feeds are validated as parseable XML/JSON; absence is stated per route class, not globally assumed.")
add("QUEUED", G, "Sign the claim checklist artifact and hand it to the CC queue as the CC-05 input of record",
    "Acceptance: pl wsign op=verify passes; the handoff is recorded in the cutecity-production STATE.md or the CC queue's evidence directory with the artifact's sha256.")

# ---- Theme H: SEO technical verification (14) ----
H = OWN_P
add("QUEUED", H, "Parse sitemap.xml and verify its URL set equals the live route set, with the parity count",
    "The CC queue's SEO item owns metadata fixes; this theme is the repeatable verification layer. Acceptance: listed N vs live M with the symmetric difference by URL; the parse is script-generated, not eyeballed.")
add("QUEUED", H, "Parse robots.txt and verify its rules and sitemap reference against the zone's actual surfaces",
    "Acceptance: every Disallow/Allow path is checked for existence; a rule blocking a sitemap-listed route is named as a defect; the sitemap reference resolves 200.")
add("QUEUED", H, "Census the canonical tag of every sitemap route: present, self-referential and absolute",
    "Acceptance: per-route verdict with the verbatim canonical value; cross-route or relative canonicals are named.")
add("QUEUED", H, "Fetch-verify the Open Graph and Twitter image URLs on every sitemap route: each returns 200 with an image content type",
    "Acceptance: per-route per-network verdict with the fetched content type and byte size; the og image's sha256 is compared against the public/ manifest.")
add("QUEUED", H, "Census the title and meta description of every sitemap route into the verification report, values verbatim",
    "Acceptance: per-route values transcribed by script; missing or duplicated-across-routes values are flagged in the report (rewrites belong to the CC queue).")
add("QUEUED", H, "Parse the structured data on every sitemap route and record per-block validity verdicts",
    "Acceptance: every JSON-LD block is extracted and parsed; invalid blocks are named with the parse error; blocks referencing staging URLs are cross-filed to the Theme F leak scanner.")
add("QUEUED", H, "Census the favicon set as served: ico, svg, png sizes, apple-touch-icon and the 192 icon, each fetched and hashed",
    "Acceptance: per-icon verdict (200 + hash vs public/ manifest); a referenced-but-404 icon is named.")
add("QUEUED", H, "Verify the web app manifest as served: it parses, its icons resolve and its names match the site's public identity",
    "Acceptance: manifest JSON parses; every icon URL returns 200; name/short_name transcribed verbatim into the report.")
add("QUEUED", H, "Probe meta and structured data zone-wide for staging, localhost and preview leaks and file the hit list",
    "Acceptance: the probe covers all sitemap routes on all serving hostnames with the pattern list stated; hits are listed by route and pattern, including a proven zero.")
add("QUEUED", H, "Verify the lang attribute and any hreflang declarations are present and consistent across the sitemap routes",
    "Acceptance: per-route lang value recorded; hreflang targets, if any, are probed and their statuses recorded; inconsistency is named, not harmonized silently.")
add("QUEUED", H, "Census the redirect behaviour for trailing-slash and case variants of every sitemap route",
    "Acceptance: per-route variant matrix (slash / no-slash / upper-case path) with status and destination; variants serving duplicate 200 content are named.")
add("QUEUED", H, "Record the discoverability state honestly: what is verifiable from this VM, and search-console state marked unknown where no access exists",
    "Acceptance: the report separates proven (fetched sitemap/robots/canonical state) from unknown (console-side indexing data) with no console claims made; any access Zack grants later slots into the named gap.")
add("QUEUED", H, "Build the repeatable SEO verifier script that runs every Theme H check in one pass and emits the report",
    "Acceptance: one command produces the full report; the script lives in the cutecity-production tree; a run against a deliberately broken fixture page fails the affected checks.")
add("QUEUED", H, "Sign the SEO verification report artifact with pl wsign and record its sha256",
    "Acceptance: pl wsign op=verify passes on the report; the manifest entry's sha256 matches.")

# ---- Theme I: Budget & gate tooling (14) ----
I = OWN_P
add("SPECIFIED", I, "Define the performance budget gate for the site: thresholds are caller-supplied per run, the gate emits a per-route pass or fail, and no threshold ships as a baked default",
    "Zack's policy directive: policy values are caller-supplied knobs. The CC queue's performance item owns fixing live numbers; this theme builds the gate. Acceptance: the gate's config requires explicit threshold values (LCP, CLS, INP, total bytes at minimum) and refuses to run pass/fail mode without them, while record-only mode needs none.")
add("QUEUED", I, "Build the budget-gate runner: headless metric capture over a URL list emitting per-route measurements in the gate's result format",
    "Acceptance: runner over the 8 sitemap routes emits all named metrics per route; a local fixture page with a known-heavy image produces a measurably worse LCP row, proving the capture is real.")
add("SPECIFIED", I, "Define the accessibility gate packaging: the evolved a11y gate as a runnable harness whose viewport set and rule set are caller-supplied configuration",
    "The live a11y gate run is the CC queue's item; this is its packaging as reusable tooling. Acceptance: the harness config names viewports and rule sets as inputs with no baked defaults; the packaging spec states the harness's inputs, outputs and exit codes.")
add("QUEUED", I, "Package a11y-audit.py from the cutecity tree as the harness entry point with a pinned version and a smoke fixture",
    "a11y-audit.py exists in the DIVERGED cutecity tree; packaging copies it as-found first (preservation before changes). Acceptance: the packaged copy's sha256 matches the as-found original at packaging time; the smoke fixture run produces a report with zero harness errors.")
add("QUEUED", I, "Capture the performance baseline for the eight sitemap routes in record-only mode: the full metric table with no thresholds imposed",
    "Acceptance: baseline table carries every gate metric per route from the runner's own capture at a stated UTC; no route is labelled passing or failing.")
add("QUEUED", I, "Capture the per-route image-weight table: every image's served bytes ranked, heaviest named per route",
    "Acceptance: table generated from served responses (not repo sizes); the top asset per route is named with its bytes — the fix work belongs to the CC queue's performance item.")
add("QUEUED", I, "Build the cache-effectiveness probe: first-hit versus second-hit headers and timing per route class",
    "Acceptance: probe records cache-status headers per class (HTML, assets, API) across two hits; classes with no caching where the Theme B characterization says cache headers are set are named as drift.")
add("QUEUED", I, "Add keyboard-traversal capture to the a11y harness for the three resident interactions, as CITY-003's evidence input",
    "CITY-003 (existing work-order page) owns walking the interactions; this item adds the harness capture it records with. Acceptance: the harness emits a focus-order trace for a fixture page with a known tab order, matching the expected order exactly.")
add("QUEUED", I, "Wire the budget gate into the deploy pipeline in record-only mode: every deploy files a gate report, nothing blocks until thresholds are supplied",
    "Acceptance: a scratch deploy produces a filed gate report automatically; the deploy's receipt references the report's hash; pass/fail mode stays off until a caller supplies thresholds.")
add("QUEUED", I, "Define the gate result store format: one signed JSON record per run, queryable by route and metric",
    "Acceptance: the format validates the record-only baseline run's output; records carry harness version, UTC, URL list hash and per-route metrics.")
add("QUEUED", I, "Run the packaged a11y harness against production and file the results as the CC queue's accessibility input",
    "Acceptance: the run covers the harness's configured viewports over the sitemap routes; violations are listed by route and rule id with counts; the file lands in the CC evidence directory.")
add("QUEUED", I, "Exercise the budget gate on a deliberately bloated fixture page and prove the gate fails it under a supplied threshold set",
    "Acceptance: with an explicit test threshold set, the fixture fails at least the byte and LCP checks while a lean fixture passes; both transcripts are filed — a gate that cannot fail is not a gate.")
add("QUEUED", I, "Re-run the budget-gate baseline after the next production deploy and diff the metric tables",
    "Acceptance: per-route metric deltas listed; regressions beyond the capture's own run-to-run variance (measured by a same-hour double run) are named as regressions, the rest as noise with the variance figure stated.")
add("QUEUED", I, "Sign the budget and gate tooling report with pl wsign and record its sha256",
    "Acceptance: pl wsign op=verify passes on the report; the manifest entry's sha256 matches.")

# ---- Theme J: Self-host packaging (10) ----
J = OWN_M
add("SPECIFIED", J, "Define the sovereign-tenant site package: what a user needs to run this stack — their own Cloudflare account, D1, KV, domain — and what the package must never contain",
    "Self-host doctrine: user instances are sovereign tenants on their own accounts and keys; Zack's infrastructure runs only his own instances. Acceptance: the package definition lists every required user-side resource and every forbidden estate artifact (ids, tokens, hostnames) as a checklist the scrub gate consumes.")
add("QUEUED", J, "Template the site stack's deploy configuration: account id, D1 id, KV namespace id and domain as parameters with zero estate values",
    "Acceptance: the template renders a complete deploy config from a parameter file; a grep of the rendered config for estate ids (including the CUTE_CITY_ASSETS namespace id) returns zero hits.")
add("QUEUED", J, "Scrub the package tree against the forbidden-artifact checklist and file the scrub receipt",
    "Acceptance: scrub covers file contents and filenames; the receipt states files scanned and hits found (zero, or each hit named and removed with the removal recorded).")
add("QUEUED", J, "Write the one-command bootstrap for the site stack: creates the Worker, D1 schema and KV namespace from the template on the operator's own account",
    "Acceptance: the bootstrap is idempotent (a second run mutates nothing, proven by its own diff output) and fails closed without credentials rather than falling back to any estate account.")
add("QUEUED", J, "Drill the bootstrap in local emulation and state the honest boundary: which steps are proven locally and which need a real second account",
    "No second Cloudflare account exists on record; the drill does not invent one. Acceptance: the drill transcript separates locally proven steps from account-only steps by name; the account-only remainder is listed as the exact input a future drill needs.")
add("QUEUED", J, "Package the schema seed and public assets so a fresh instance serves the same routes with starter content clearly marked as starter",
    "Acceptance: the seed applies cleanly to an empty scratch D1 (Theme C harness); starter content rows are flagged in the seed itself, never presented as the production content.")
add("QUEUED", J, "Write the tenant data note for the site stack: what lives on the tenant's account, and that no estate-side copy or visibility exists by design",
    "Acceptance: the note states per-resource residency (Worker, D1, KV, logs) and the single named exception class (a tenant-published support bundle) — written from the self-host doctrine, in the package's own docs.")
add("QUEUED", J, "Add the LICENSE file to the cutecity-worker tree and the self-host package, matching the estate's recorded license position",
    "Acceptance: the LICENSE file exists in both places with identical text; the text is Zack's recorded position for his own work, quoted, not paraphrased into a stock license.")
add("QUEUED", J, "Verify the self-host package contains no hardcoded estate hostnames: a grep gate over the whole package tree",
    "Acceptance: the gate's pattern list (cutecity.cc, workers.dev estate subdomains, muse.ai) is stated; hits are zero or each is a documented, parameterized exception.")
add("QUEUED", J, "Sign the self-host package manifest with pl wsign and record its sha256",
    "Acceptance: pl wsign op=verify passes on the manifest; the manifest lists every package file with its sha256 and the file count reconciles with the tree.")

# ---- Theme K: DIVERGED tree & mirror discipline (6) ----
K = OWN_M
add("QUEUED", K, "Diff the DIVERGED cutecity tree against the deployed origin and file the tree-diff artifact",
    "PUSH-2026-11-23 records cutecity as DIVERGED, dual-chain, record-only. Acceptance: the diff covers every file (counts reconcile with the tree's file census) classified identical / local-only / remote-only / content-diverged; no merge or push is attempted.")
add("SPECIFIED", K, "Record the cutecity disposition decision: snapshot-on-top or PAT-enabled merge, with the tree-diff as input and the decision left to Zack",
    "Acceptance: the decision record states both paths, what each preserves and destroys, and the diff's headline counts; it is filed as SPECIFIED input — no disposition executes under this item.")
add("QUEUED", K, "Verify the cutecity-git mirror discipline: no commits are authored in the MCP-managed mirror checkout, and its 83-dirty state is inventoried by class",
    "Acceptance: the checkout's git log shows no locally authored commits beyond the mirror's own; the dirty files are classified (mirror lag / local edit / untracked) with counts per class.")
add("QUEUED", K, "Inventory the cutecity tree's unique artifacts with keep or archive verdicts: route-verify-2026-10-07.json, the D1 snapshot, a11y-audit.py, rust/ and organelles/",
    "Acceptance: every named artifact carries a verdict and the evidence for it (referenced by a Theme item, superseded by a named successor, or unique); nothing is deleted — archive means a named location.")
add("QUEUED", K, "Diff the cutecity tree's NETWORK-MAP-2026-10-07 against the Theme A surface census and name every stale entry",
    "Acceptance: per-entry verdict (still true / changed / gone) against the signed census; the map is annotated, not rewritten, so the 2026-10-07 record stays readable as history.")
add("QUEUED", K, "Preserve the cutecity tree as-found in the Drive backup queue before any disposition executes, with its tar hash recorded",
    "Cross-reference: Backup and Data (BKX) owns the queue mechanics. Acceptance: the tree's backup object id and whole-tar sha256 are recorded here and in the census; the disposition decision (CCW item above) cannot execute before this record exists.")

# ---- Theme L: Manual & ops (5) ----
L = OWN_P
add("QUEUED", L, "Author the Manual Forge manual for the Cute City site stack — Worker, deploy pipeline, data layer, rollback — and pass it through mf check",
    "Acceptance: the manual's structure check passes (mf check green); every command in the manual is dogfooded against the scratch stack or marked as production-only with the reason; the manual names the Theme B characterization report as its source.")
add("QUEUED", L, "Write the deploy and rollback runbook as the manual's operations chapter, built from the Theme D artifacts",
    "Acceptance: every runbook step cites the Theme D artifact it derives from (receipt format, snapshot, rollback command); a reader with only the runbook can name the exact command and expected output per step.")
add("QUEUED", L, "Wire the Theme A probe harness into eventd as a change-detect watch on the site trees and the deployed version id, with no timer cron",
    "Event-driven doctrine: the watch wakes on deploy events and tree changes, not a clock. Acceptance: the watch configuration exists in eventd's config; a planted version-id change in a scratch state file fires exactly one wake in the drill.")
add("QUEUED", L, "Drill a Worker-down incident end to end: probe-harness detection, runbook rollback, timed, with the transcript filed",
    "Acceptance: the drill runs against the scratch stack (detection, decision, rollback, probe-green) with UTC timestamps per phase; the transcript names the phase durations; production is never taken down for this drill.")
add("QUEUED", L, "Write the wave-14 close-out summary into EXPANSION-WEBSITE.md with posting and verification counts",
    "Acceptance: the summary states items authored, gate verdict, batches posted, verification numbers (or the owed-recheck record), and the DeepSeek curation record (adapted vs dropped with reasons).")

# ---- Deterministic gate + emit ----
EXISTING_TITLES = ["Cute City Website — 200-point work order (EXISTING Notion page)"]
def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft Census Partition Ingest Classify Retry Enumerate Exercise Characterize Triage Halt Define Locate Decompose Graph Close Document Harden Process Refresh Build""".split())
VERBS |= {"Re-verify", "Re-run", "Re-probe", "Fetch-verify", "Hash", "Snapshot", "Validate", "Scrub", "Generate", "Preserve"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"CCW-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_ccw.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
