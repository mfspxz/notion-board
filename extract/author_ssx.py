#!/usr/bin/env python3
"""Author SSX expansion rows (Salt Spring Slasher 1 -> 200). Wave 18.
Gate: unique IDs SSX-001..199, no normalized-title dup vs NB-SALTSRING or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-SLASHER.md found-state section (both WO pages fetched live;
ledger/memory/workspace/hypertimeline/people searches run by this lane)."""
import json, re, sys

PROJ = "Salt Spring Slasher"
SRC = "Expansion Wave 18"
OWN_M = "main chat"
OWN_F = "Website Dev & GIS — Project Factory (sibling Muse process)"
OWN_X = "Cross-AI Excavation (browser task)"

EXISTING_TITLES = ["Salt Spring Slasher — website + GIS map applet work orders (EXISTING Notion pages)"]

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

WEB = "website WO page 42198a9c-4d31-81ed-a5bf-d5428487e39f"
GIS = "GIS WO page 42198a9c-4d31-81e8-b353-d1fa4c4fd7c9"
LIVE = "saltspringslasher.cutecity.cc"

# ---- Theme A: Record & referent integrity (12) ----
A = OWN_M
add("SPECIFIED", A, "Define the Salt Spring Slasher evidence standard: no event fact boards above UNKNOWN without a named primary source",
    "Primary sources: the organizer's supplied schedule/venues/dates/permissions (SLW-002 inputs, not yet in hand), the two WO pages, the live deployed bundle, Cloudflare recon records, authoritative geographic sources. Acceptance: the standard names the source classes and ternary labels (proven/claimed/unknown); zero SSX items assert an event-year, date, venue, price or sponsor fact the record does not carry.")
add("QUEUED", A, "Fetch the full text of both Salt Spring Slasher work-order pages and file the SLW-001..010 and SLG-001..010 tranches verbatim in the programme record",
    f"Sources: {WEB} and {GIS}, both fetched live by wave 18 on 2026-11-23. Acceptance: the filed copy contains all 20 tranche items verbatim plus both pages' separation statements, its sha256 is recorded, and Themes C–L map from this copy.")
add("QUEUED", A, "Verify the NB-SALTSRING pointer row's two page ids resolve to the Salt Spring Slasher website and GIS work-order pages",
    "NB-SALTSRING cites website 42198a9c-4d31-81ed-a5bf-d5428487e39f and GIS 42198a9c-4d31-81e8-b353-d1fa4c4fd7c9. Wave 15 proved a sibling pointer row mis-cited this same GIS id as Soleita's. Acceptance: fresh fetches return the titles 'Salt Spring Slasher — website work order' and 'Salt Spring Slasher — GIS map applet work order', or the defect is recorded and a correction item spawned.")
add("QUEUED", A, "Record the referent separation: the Salt Spring Slasher event programme, the cutecity staging scaffold and the older Saltspring Slasher project page are three distinct records",
    "The WO pages state the older project page (mention 3f598a9c-4d31-8170-a5a5-e520ddff1416) 'contains unrelated content; do not rely on it'; the cutecity scaffold is an Oct 2026 staging layer over the live subdomain. Acceptance: the record names all three with ids/paths; no SSX item cites the old project page or the scaffold as event evidence.")
add("QUEUED", A, "Compile the Salt Spring Slasher mention census across ledger, memory, workspace, Notion and hypertimeline with per-source hit counts",
    "Wave 18 grounding baseline: ledger = deploy/recon entries only (seqs 61, 257, 260, 301, 472), no project or fee entry; hypertimeline FTS 'slasher' = 42 chunks, 'saltspring' = 177 of 1,100,276; workspace filenames = staging/voice-pass dirs + panopticon bodies + 1 apploop run dir, no source tree; Notion = 2 WO pages + NB-SALTSRING. Acceptance: the census table reconciles with re-run searches; any new source becomes a row, not a silent absorption.")
add("QUEUED", A, "Inventory every factual claim in the recovery and infrastructure records about Salt Spring Slasher and tag each proven, claimed or unknown in a claim register",
    "Sources: recovery/FORMER-WORK-MAP.md §A13, recovery/phase1-report-2026-10-06.md, state/infra-inventory.md, tentacle-corp/infra/workers/DELEGATION.md. Acceptance: the register covers every claim sentence (event identity, dates, venue, liveness, source state, client status) with a ternary tag and source pointer; untagged claims number 0.")
add("QUEUED", A, "Record the naming state: 'Salt Spring Slasher' is the board's canonical project name and the 'SaltSpring Slasher' variant is owned by the CAX reconciliation item",
    "CAX-183 owns reconciling 'SaltSpring Slasher' vs 'Salt Spring Slasher' across sources; the subdomain and Worker name use the fused form (saltspringslasher, saltspring-slasher-2026). Acceptance: the record cites CAX-183 as the owning path and lists the fused forms as identifiers, not name variants to correct.")
add("QUEUED", A, "Record the ChatGPT project entry 'SaltSpring Slasher' as an unverified external source owned by the CAX excavation items",
    "CAX-091 owns verifying ChatGPT's Q2 claim of a project 'SaltSpring Slasher' against estate records. Acceptance: the record names CAX-091 as the owning path; zero ChatGPT claims appear as facts in any SSX evidence text.")
add("SPECIFIED", A, "Define the SSX probe evidence format: surface, query, hit count and retrieval date for every recovery search result",
    "Acceptance: the format is stated once and used identically by all Theme B search items; a search result missing any field does not count as recovery evidence.")
add("QUEUED", A, "Record the tranche-status baseline: SLW-001..010 and SLG-001..010 all stand open with zero completions evidenced anywhere in the estate",
    "Both pages' checkboxes are unchecked and no ledger, memory or workspace record evidences any tranche item done; the live site predates the tranches (deployed 2026-08-19). Acceptance: the baseline cites the fetched pages and the mention census; a tranche item is only marked progressed by a named receipt, never by the site's existence.")
add("QUEUED", A, "Resolve the ownership question: record whether Salt Spring Slasher is Zack's own project or a client/friend event, from the DELEGATION record and the organizer chain",
    "tentacle-corp/infra/workers/DELEGATION.md records the Worker as '(pre-existing) | Client/friend site | LIVE, untouched | UNKNOWN (not ours)'; the cutecity scaffold calls it 'Zackary's project (per recovery dossier)'; the WO pages route content authority through organizer Julian. Acceptance: the verdict cites the strongest operational source, states the losing claim as claimed-not-proven, and is ternary — if the record cannot settle it, the verdict is UNKNOWN with the missing input named.")
add("QUEUED", A, "Record the non-link verdict: Morgan Kirk and the Salt Spring pedicab build have no proven connection to the Salt Spring Slasher event",
    "Morgan Kirk's people page ties him to solar/battery/controller supply for the Salt Spring vehicle resurrection build (Scenario B), Nov 18 2026; no Slasher record names him and no pedicab record names the event. Acceptance: the record states the shared-geography-only basis; no SSX item routes Slasher work, supply or contact through Morgan Kirk.")

# ---- Theme B: Recovery searches & deployed-bundle preservation (24) ----
B = OWN_M
add("QUEUED", B, "Capture the deployed saltspring-slasher-2026 Worker bundle through the Cloudflare API script-content path and record its sha256 and byte size",
    "state/infra-inventory.md flags this Worker PROVEN-LIVE with source UNKNOWN — the highest-priority backup gap: if the deploy is deleted it cannot be rebuilt. Recorded bundle size ~1.5 MB (Oct 2026 recon). Acceptance: the captured artifact's sha256 and byte count are recorded; a size mismatch against the recorded ~1.5 MB is reported as drift, not silently accepted.")
add("QUEUED", B, "Snapshot the live event website at saltspringslasher.cutecity.cc as a full-response capture set with per-response hashes",
    f"The site is the only surviving copy of the event site's served form. Acceptance: the snapshot covers the root document and every asset the root references, each with status, content type and sha256; the manifest count equals the reference count, with misses listed by URL.")
add("QUEUED", B, "Extract the map point set from the deployed Leaflet bundle and file it as the as-deployed coordinate register",
    "The bundle carries Leaflet map content (infra-inventory). Acceptance: every point in the bundle appears in the register with its as-deployed coordinates and label; the register is labelled AS-DEPLOYED (unverified) and feeds Theme H — no coordinate in it is treated as verified.")
add("QUEUED", B, "Extract the served text content of the live site into a section-by-section transcript keyed to the SLW-005 section names",
    "SLW-005 names the long-scroll sections: What to Bring, Ferry Logistics, fishing tournament, Health & Safety. Acceptance: the transcript covers every served section; a named section absent from the live site is recorded as absent, and served sections the WO page does not name are listed as extras.")
add("QUEUED", B, "Reconcile the panopticon exposure captures of saltspringslasher.cutecity.cc across rounds 4–19 into a response-drift table",
    "Captured bodies exist at ~/workspace/panopticon/evidence/round-4..19 (round-18 body = 23,232 B). Acceptance: the table lists each round's body hash and byte size; identical-hash runs are collapsed with their round ranges stated; any content change between rounds is named by round pair.")
add("QUEUED", B, "Search the hypertimeline's 42 'slasher' chunks and file every event-bearing chunk with its source id in a recovery register",
    "FTS count run by wave 18: 'slasher' = 42 chunks of 1,100,276. Acceptance: the register covers 42/42 chunks, each tagged event-bearing or incidental with a one-line basis; event-bearing chunks feed Themes C/E/H as claimed-source material, never as proven fact.")
add("QUEUED", B, "Search Drive by name field for Slasher source, poster and sponsor-asset files with coverage numbers stated",
    "Search protocol: name-field, transposition-tolerant, exhaustion is the stopping rule. Acceptance: the log records the inventory size searched, the query variants and per-variant hit counts; any located file is filed with its Drive id and sha256; a zero result is recorded as zero with the coverage denominator.")
add("QUEUED", B, "Search Gmail for the SaltSpring Slasher artist/gallery correspondence noted in the Oct 8 2026 sweep and file the thread ids",
    "The Oct 8 2026 memory record notes 'SaltSpring Slasher artist/gallery mail' existed in Gmail; its content was never read into the programme record. Acceptance: the search log records variants and hit counts; located threads are cited by message id only — content enters the record only through main chat's client-contact handling.")
add("QUEUED", B, "Search Gmail for organizer correspondence about the Slasher schedule, venues or permissions under the name variants",
    "SLW-002's inputs (Julian's schedule, venue names, dates, publication permissions) may already exist in mail. Acceptance: the log records variants, hit counts and message ids; any permission-bearing thread is flagged to main chat, and the permission state stays UNKNOWN until main chat confirms it.")
add("QUEUED", B, "Search the workspace content for 'saltspring-slasher-2026' and 'saltspringslasher' outside the known record files and file any new hit with its path",
    "Wave 18 targeted greps covered cutecity/, tentacle-corp/, recovery/, state/ and the notion-board records. Acceptance: the full-workspace pass reports files searched and hits by path; hits already in the mention census are marked as such; new hits join the census as rows.")
add("QUEUED", B, "Hunt for the Worker source in the cutecity git history and the .backup-stage monorepo mirror by path and by content marker",
    "The cutecity repo is DIVERGED per the push-lane record; the .backup-stage monorepo mirrors the staging/voice-pass dirs. Acceptance: the hunt names the refs and paths searched and the markers used; a located source tree is preserved as-found before any other handling; a negative result is recorded with its coverage, not as proof of global absence.")
add("QUEUED", B, "Hunt for Slasher map layer data (GeoJSON, KML or tile configuration) in Drive, the workspace and the hypertimeline chunk set",
    "SLG-001 presupposes layer data exists somewhere; the deployed bundle embeds one copy (Theme B extraction). Acceptance: each surface's result is recorded with coverage; any located layer file is hashed and compared against the bundle-extracted point set, with differences listed.")
add("QUEUED", B, "Recover the apploop run record for apploop-saltspring-slasher-2026 and file what the factory run produced and its verdict",
    "The run dir exists at ~/workspace/organelle/factory/jobs/apploop/runs/apploop-saltspring-slasher-2026-1795189784-38745. Acceptance: the filed record names the run's inputs, outputs and any verdict/receipt it carries; an empty or partial run is recorded as such.")
add("QUEUED", B, "Verify the captured Worker bundle and the live snapshot against the current live site and record any deployment drift",
    "Gate: the bundle capture and snapshot items above. Acceptance: the comparison lists per-asset hash matches and mismatches; a mismatch count above 0 spawns a drift record naming the changed assets — the live site is never assumed static.")
add("SPECIFIED", B, "Define the Slasher preservation rule: the captured bundle, the live snapshot and the extracted registers are preserved in Drive and git before any rebuild work begins",
    "infra-inventory names this the estate's highest-priority backup gap; the estate rule is preserve-first, archive-don't-delete. Acceptance: the rule names the artifact set and both destinations; Theme F build items cite it as a precondition.")
add("QUEUED", B, "Export the preservation set to Drive and record the Drive object ids and sha256 values as the backup receipt",
    "Gate: preservation rule defined. Acceptance: every artifact in the set has a Drive object id and a matching sha256 on read-back; the receipt lists the set count and the verified count, and they are equal.")
add("QUEUED", B, "Commit the preservation set to git as-found and record the commit hash and remote read-back",
    "Gate: preservation rule defined. Acceptance: the commit contains the set unmodified; the remote HEAD read-back equals the local commit hash; any file excluded by the secret-scan gate is named with its reason.")
add("QUEUED", B, "Probe the live site's HTTP surface (status, redirects, TLS, headers) and file the probe transcript as the current-state record",
    "Prior probes: HTTP 200 on 2026-10-06/07/08; SHIP-REPORT-2026-10-07 lists the subdomain 200. Acceptance: the transcript records status per path probed, the redirect chain and the TLS certificate subject/expiry as served on the probe date.")
add("QUEUED", B, "Probe the saltspringslasher subdomain's DNS and certificate state through authoritative resolution and record it against the Oct 2026 NETWORK-MAP baseline",
    "Ledger seq 472 (CITY-1 B): authoritative DoH probing found apex + saltspringslasher as the zone's live subdomains, no wildcard DNS. Acceptance: the new probe either confirms that state or names the exact records that changed; local-resolver answers are not used as evidence (the Oct record proved local DNS fabrication).")
add("QUEUED", B, "Inventory the Worker's Cloudflare bindings and configuration by name only (D1, KV, routes, secrets-by-name) from the account records",
    "The Oct 2026 recon verified the Worker and its custom domain; its bindings were never inventoried. Acceptance: the inventory names each binding and route; secret values are never read or recorded — names only; an inaccessible surface is recorded as UNKNOWN with the access error named.")
add("QUEUED", B, "Record the source-verdict for the Salt Spring Slasher Worker: source located, bundle-only, or still missing, with the searches run as its evidence",
    "Consumes every Theme B hunt. Acceptance: the verdict is one of the three states with the search log cited; 'bundle-only' is stated plainly if that is the outcome — the programme does not describe the site as rebuildable until source exists.")
add("QUEUED", B, "File the wave 18 found-state record as the programme's grounding document with its search receipts",
    "EXPANSION-SLASHER.md carries the searches run and their counts. Acceptance: the filed record names every surface searched (ledger, MEMORY.md, memory bank, people index, workspace filenames + content, hypertimeline FTS, Notion, Drive protocol) with its hit count, so a later lane can re-run the identical census.")
add("QUEUED", B, "Re-run the live-site availability probe on the event-anniversary boundary and record whether the deployed site still serves",
    "The deployment is the only copy; silent deletion is the named risk in infra-inventory. Acceptance: the probe transcript (status + root hash) is filed with its date; a non-200 or hash change raises a drift record, not a quiet note.")
add("QUEUED", B, "Characterize the deployed bundle's structure (framework, asset inventory, embedded data) into a bundle anatomy record",
    "Recorded shape: ~1.5 MB bundle, Leaflet map content, served as a single Worker. Acceptance: the anatomy lists asset classes with counts and byte sizes summing to the captured bundle size; embedded data sets are named; no source structure is claimed beyond what the bundle shows.")

# ---- Theme C: Organizer-input prep packs — the Julian chain (18) ----
C = OWN_M
add("QUEUED", C, "Prepare the organizer-input request pack: the full SLW-002 input list as one checklist with a named slot per input",
    "SLW-002: 'Obtain Julian's current schedule, venue names, dates and publication permissions.' Client/organizer contact belongs to main chat; this pack is prep only. Acceptance: the pack lists every input with its slot and its downstream consumer items; the pack itself sends nothing.")
add("QUEUED", C, "Prepare the schedule input pack: event-year schedule entries with per-entry venue, date and time slots",
    "Gate: none — prep. The schedule is the input SLW-002 names first and SLW-005's long-scroll order presupposes. Acceptance: the pack's slot table covers every schedule field the site sections need; no date or time is pre-filled from the 2026 edition or any other source.")
add("QUEUED", C, "Prepare the venue-names input pack: every event place name as a confirmable list with the as-deployed spellings shown for correction",
    "SLW-009 requires place names verified against authoritative sources AND organizer confirmation. Acceptance: the pack lists each name from the as-deployed register with a confirm/correct slot; the pack asserts no spelling as final.")
add("QUEUED", C, "Prepare the event-dates input pack: the next edition's dates as an explicit unconfirmed slot, with the Aug 22–23 2026 edition recorded as history only",
    "FORMER-WORK-MAP §A13 records Slasher 15 on Aug 22–23, 2026 — a past edition. Acceptance: the pack marks those dates HISTORICAL; the next-edition slot is empty until the organizer fills it; no SSX item publishes a future date from inference.")
add("QUEUED", C, "Prepare the publication-permissions input pack: per-asset permission slots for the poster, logos, schedule and map data",
    "SLW-002 names publication permissions as an organizer input; SLW-004 requires missing approvals marked. Acceptance: the pack has one slot per asset class with granted/denied/unanswered states; the default state is unanswered, and unanswered counts as not permitted.")
add("QUEUED", C, "Prepare the organizer identity resolution pack: who Julian is, their role and their contact route, as questions for main chat to settle",
    "Julian is named only in SLW-002; no people page exists and the people index has no Julian entry. Acceptance: the pack lists the exact unknowns (full name, role, contact route, authority scope); the programme record keeps Julian's identity UNKNOWN until main chat files the answer.")
add("QUEUED", C, "Prepare the event-year and scope confirmation pack for SLW-001: latest site revision, event year and organizer-approved scope as three separate slots",
    "SLW-001: 'Find the latest event site, source revision, event year and organizer-approved scope.' Acceptance: the pack separates the three questions so a partial answer still lands; each slot names the items it unblocks (Themes E/F/K).")
add("QUEUED", C, "Prepare the ferry-information approval pack: the terminal mini-view content and popup texts as organizer-approvable items",
    "SLW-007 and SLG-006 both require organizer-provided/approved travel information with retrieval dates. Acceptance: the pack lists each mini-view and popup text with an approve/correct slot and a retrieval-date field; unapproved text is marked as such.")
add("QUEUED", C, "Prepare the location-list approval pack for SLG-010: the map's full point list as the organizer's pre-release review artifact",
    "SLG-010: 'Review the geographic map with organizer-provided location list before release.' Acceptance: the pack renders the point list in text form (names + as-deployed coordinates) with confirm/move/remove slots per point; the release gate in Theme K consumes the completed pack.")
add("QUEUED", C, "Prepare the camping-information input pack: Phil's camping details (host, capacity, cost, booking route) as unconfirmed slots",
    "SLG-003 names 'Phil's camping' as a map point; no camping details exist anywhere in the record. Acceptance: the pack lists each detail as an empty slot; nothing about Phil's camping is published from inference, and Phil's identity stays UNKNOWN unless the organizer supplies it.")
add("QUEUED", C, "Prepare the fishing-tournament input pack: tournament name, waters, rules and schedule slots for the SLW-005 section",
    "The fishing tournament is a named site section (SLW-005) and a map point (SLG-003); zero tournament facts are in the record. Acceptance: the pack's slots cover the section's needs; the section build item stays gated until the pack returns filled.")
add("QUEUED", C, "Prepare the health-and-safety input pack: the event's H&S content as organizer-supplied slots, including emergency and water-safety items",
    "Health & Safety is a named long-scroll section (SLW-005) for a downhill longboard event. Acceptance: the pack lists the content slots; no safety guidance is authored by the programme — supplied text only, with the supplier and date recorded per item.")
add("QUEUED", C, "Prepare the what-to-bring input pack: the gear and preparation list as an organizer-supplied slot set",
    "What to Bring is the first named section in SLW-005's order. Acceptance: the pack is a slot set only; the programme authors no list items of its own.")
add("SPECIFIED", C, "Define the input-arrival rule: organizer inputs land as versioned files with supplier and date, and every consuming item cites the version it used",
    "Acceptance: the rule names the landing format and citation form; Themes E/F/G/H/J items that consume an input cite its version; an input with no version record does not satisfy a gate.")
add("QUEUED", C, "Record the input-state summary: which SLW-002 inputs have arrived, which are outstanding, and which items each outstanding input blocks",
    "Acceptance: the summary is a table over the four SLW-002 inputs plus the SLW-001 scope triple; every blocked item id is listed per input; the summary is re-issued on each arrival, superseding, never stacking.")
add("QUEUED", C, "Prepare the sponsor-commitment confirmation pack: the placement commitments list for organizer confirmation alongside the asset inventory",
    "SLW-004 pairs logo inventory with placement commitments. Acceptance: the pack lists commitments as confirmable rows sourced from any recovered agreement; commitments with no source are listed as UNKNOWN, not reconstructed from the poster's layout.")
add("QUEUED", C, "Prepare the disputed-location evidence pack for Kanaka Skatepark: both candidate positions with their sources, for organizer adjudication",
    "SLG-004 calls the Kanaka Skatepark location 'previously disputed' without recording either position. Acceptance: the pack states each candidate with its source class (deployed bundle, authoritative map, prior schedule); if only one candidate can be sourced, the pack says so and the dispute itself is recorded as partially unrecoverable.")
add("QUEUED", C, "Close the organizer-input theme with a readiness verdict: inputs complete, partial with named gaps, or not started",
    "Acceptance: the verdict cites the input-state summary; a 'partial' verdict names the exact missing inputs; Themes E/F/K gates read this verdict and cannot pass on an unnamed gap.")

# ---- Theme D: Sponsor assets & commitments (16) ----
D = OWN_F
add("QUEUED", D, "Recover the approved sponsor poster from Drive, mail attachments and the live site's served assets, and file the best copy with its sha256",
    "SLW-003: 'Recover the approved sponsor poster and display it without cropping sponsor marks.' Acceptance: every located copy is listed with source and hash; the copy designated approved is the one the organizer's permission pack confirms — until then all copies are CLAIMED-approved, labelled as such.")
add("QUEUED", D, "Verify the poster's sponsor-mark completeness: every mark on the approved poster is legible and uncropped in the site's display version",
    "Gate: an approved poster copy designated. Acceptance: a mark-by-mark checklist compares poster vs display version; cropped or missing marks count is 0, or each exception is named with its reason.")
add("QUEUED", D, "Inventory the sponsor logos as individual asset records with source, format, dimensions and sha256",
    "SLW-004: 'Inventory sponsor logos and placement commitments; mark any missing approval.' Acceptance: one record per logo; the inventory count reconciles with the poster's mark checklist — a logo on the poster with no asset record is listed as missing-source, and vice versa.")
add("QUEUED", D, "Record each sponsor logo's approval state (approved, unapproved, unanswered) in the inventory with the evidence for each state",
    "Acceptance: every inventory row carries a state and its evidence pointer (permission pack slot, mail thread id, or 'no evidence'); unanswered is the default and is never displayed as approved.")
add("QUEUED", D, "Record each sponsor's placement commitment (poster, site section, map, social) as a row sourced from a named agreement or marked UNKNOWN",
    "Acceptance: the commitment table covers every inventoried sponsor; rows without a source document are UNKNOWN; the table is the input the site build's sponsor strip consumes.")
add("QUEUED", D, "Extract the sponsor assets served by the live site and reconcile them against the recovered inventory",
    "The live snapshot (Theme B) carries the as-served sponsor set. Acceptance: served-vs-inventory differences are listed both ways (served but not inventoried; inventoried but not served); no difference is silently resolved.")
add("QUEUED", D, "Verify the grayscale rendering of every sponsor logo against the approved grayscale visual direction",
    "SLW-006 recovers the approved grayscale direction; logos are the assets most likely to violate it. Acceptance: per-logo verdict (conforms / exception-approved / violates); violations are listed by logo, not averaged away.")
add("QUEUED", D, "Recover any sponsor agreement or rate document from Drive and Gmail and file it as the commitment table's source",
    "Acceptance: located documents are cited by id; if none are located, the search log with coverage is filed and every commitment row stays UNKNOWN — the absence is recorded, not filled from the poster's appearance.")
add("QUEUED", D, "Build the sponsor strip component specification: order, sizing and link behaviour driven by the commitment table, never hard-coded",
    "Acceptance: the spec names the commitment table as its only ordering source; a sponsor with state unapproved or unanswered is excluded by construction, with the exclusion visible in a build report.")
add("QUEUED", D, "Test the sponsor strip against a fixture commitment table with one unapproved sponsor and verify the exclusion fires",
    "Acceptance: the test fixture and result are filed; the unapproved sponsor appears 0 times in the rendered output; the approved sponsors render in table order.")
add("QUEUED", D, "Record the poster display rule: the poster displays whole, at legible size, with no crop, overlay or grayscale conversion beyond the approved direction",
    "SLW-003's 'without cropping sponsor marks' generalized. Acceptance: the rule is cited by the build chain; any responsive variant that would crop the poster is listed as a defect class in the phone walkthrough.")
add("QUEUED", D, "Audit the live site's current sponsor display against the poster rule and file per-mark verdicts",
    "Acceptance: the audit covers every mark visible on the live site; verdicts are per mark (whole/cropped/missing); the audit is evidence about the deployed site only, not about approvals.")
add("QUEUED", D, "Prepare the missing-approval chase list: every sponsor asset with state unanswered, as a prep pack for main chat",
    "Client contact belongs to main chat. Acceptance: the list names each asset, its state evidence and the exact permission needed; the pack sends nothing.")
add("QUEUED", D, "File the sponsor asset register as a signed programme record: poster, logos, approvals and commitments in one index",
    "Acceptance: the register's counts reconcile with the inventory and commitment table; every row carries its state; the register is the single source Themes F and K cite.")
add("QUEUED", D, "Re-verify the sponsor register against the live site after any rebuild deploy and record the drift",
    "Gate: a rebuild deploy has occurred. Acceptance: served-vs-register comparison is filed; new drift is listed by asset; the register is superseded, not edited in place.")
add("QUEUED", D, "Close the sponsor theme with a completeness verdict: assets recovered / named, approvals granted / total, commitments sourced / total",
    "Acceptance: the verdict is three fractions with their denominators named; any fraction below 1 lists the missing items by id — the theme does not report 'sponsors done' as a binary.")

# ---- Theme E: Website content truth — SLW-005 sections decomposed (22) ----
E = OWN_F
add("QUEUED", E, "Verify the live site's long-scroll section order against SLW-005's named order and file the as-deployed order",
    "SLW-005: 'Rebuild or verify the long-scroll order for What to Bring, Ferry Logistics, fishing tournament and Health & Safety.' Acceptance: the filed order lists every served section in sequence; the four named sections' relative order is stated as match or mismatch, per pair.")
add("QUEUED", E, "Transcribe the live What to Bring section verbatim and file it as the as-deployed content record",
    "Source: the Theme B section transcript. Acceptance: the transcription is verbatim with its snapshot hash cited; paraphrase count is 0.")
add("QUEUED", E, "Audit the What to Bring section's claims against the organizer-supplied input version and list every divergence",
    "Gate: the Theme C what-to-bring pack returned. Acceptance: divergences are listed per claim (deployed-only, input-only, differing); a section with no returned input is reported as UNAUDITED, not passed.")
add("QUEUED", E, "Transcribe the live Ferry Logistics section verbatim and file it as the as-deployed content record",
    "Acceptance: verbatim transcription with snapshot hash; ferry claims (terminals, routes, times) are extracted into a claim list for Theme J, not verified inside this item.")
add("QUEUED", E, "Audit the Ferry Logistics section against the approved ferry information and list every divergence with retrieval dates",
    "Gate: the Theme C ferry-approval pack returned. Acceptance: per-claim divergence list; every retained ferry fact carries its retrieval date; undated facts are flagged as such.")
add("QUEUED", E, "Transcribe the live fishing tournament section verbatim and file it as the as-deployed content record",
    "Acceptance: verbatim transcription with snapshot hash; tournament claims are listed for the input-pack audit; zero facts are added by the transcription.")
add("QUEUED", E, "Audit the fishing tournament section against the organizer-supplied tournament input and list every divergence",
    "Gate: the Theme C tournament pack returned. Acceptance: per-claim divergence list; an unreturned pack leaves the section UNAUDITED with the blocking input named.")
add("QUEUED", E, "Transcribe the live Health & Safety section verbatim and file it as the as-deployed content record",
    "Acceptance: verbatim transcription with snapshot hash; the record notes the section's supplier if the site states one, and states 'supplier unstated' if it does not.")
add("QUEUED", E, "Audit the Health & Safety section against the organizer-supplied H&S input and list every divergence",
    "Gate: the Theme C H&S pack returned. Acceptance: per-claim divergence list; safety text present on the site but absent from the supplied input is flagged as unauthored-source text, never quietly kept.")
add("QUEUED", E, "Inventory every additional served section the WO page does not name and record each as keep, remove or organizer-decision",
    "Source: the Theme B transcript's extras list. Acceptance: every extra section has a disposition slot; dispositions are organizer decisions — the programme records them, it does not choose.")
add("QUEUED", E, "Verify every event place name on the live site against the organizer-confirmed venue list and list mismatches",
    "SLW-009 (site half): 'Verify skatepark and all event place names against authoritative sources and organizer confirmation.' Gate: the Theme C venue-names pack returned. Acceptance: per-name verdicts (match / mismatch / unconfirmed); unconfirmed names are listed, not passed over.")
add("QUEUED", E, "Verify the skatepark's name and description on the live site against the authoritative-source result from the Kanaka verification chain",
    "Cross-ref Theme H's Kanaka items. Acceptance: the site text's name form matches the verified form or the difference is filed as a content defect with the correct form cited.")
add("QUEUED", E, "Check every date and time string on the live site and classify each as current-edition, historical or undated",
    "The live site was built for the Aug 2026 edition. Acceptance: the classification covers 100% of date/time strings found in the transcript; any string presenting a past date as upcoming is flagged as a stale-content defect.")
add("QUEUED", E, "Check every external link on the live site for liveness and destination match and file the link census",
    "Acceptance: one row per link (href, anchor text, status, final destination); dead or redirected links are listed by URL; the census count equals the transcript's link count.")
add("QUEUED", E, "Verify the site's map link points at the separately tracked Salt Spring GIS applet surface as SLW-008 requires",
    "SLW-008: 'Link the site's map to the separately tracked Salt Spring GIS applet.' Acceptance: the link target is recorded and probed; if site and applet are the same deployed bundle, that fact is recorded plainly and the link's purpose is re-stated from evidence, not assumed.")
add("QUEUED", E, "Compile the content-truth certificate: per-section states (verified / divergent / unaudited) with the input versions each audit consumed",
    "Acceptance: the certificate covers every served section; unaudited sections name their blocking input; Theme K's launch gate consumes this certificate and cannot pass with an unnamed unaudited section.")
add("QUEUED", E, "Record the stale-edition risk register: every place the live site presents 2026-edition content as if current, with severity by section",
    "Acceptance: the register is built from the date classification and section audits; each entry names the section and the string; the register feeds the next-edition gate in Theme K.")
add("QUEUED", E, "Verify the site's title, meta description and social-share text against the confirmed event name and edition state",
    "Acceptance: the served values are recorded verbatim; any edition or date claim in them is classified like the body dates; mismatches with the canonical name record are listed.")
add("QUEUED", E, "Audit the live site for placeholder, lorem or scaffold text and file every occurrence by section",
    "The cutecity scaffold was never voice-passed (manifest voice_passed: false); scaffold text reaching the public site would be a defect. Acceptance: the audit covers the full transcript; occurrences are quoted with locations; a zero result is recorded as zero with the transcript hash cited.")
add("QUEUED", E, "Verify image alt text coverage across the live site's served images and list every missing or empty alt",
    "Acceptance: image count and alt coverage count are both stated; missing alts are listed by image URL; alt text is audited for presence only — quality verdicts belong to the rebuild's accessibility battery.")
add("QUEUED", E, "Record the content freeze rule: after organizer sign-off, section content changes only through a new input version, never by direct edit",
    "Acceptance: the rule names the freeze point (the content-truth certificate) and the change path; Theme F build items cite it.")
add("QUEUED", E, "Close the content theme with a section-state report: verified / divergent / unaudited counts against the full section list",
    "Acceptance: the three counts sum to the transcript's section count; divergent and unaudited sections are listed by name — the theme does not report the site 'content-verified' as a binary.")

# ---- Theme F: Visual direction & build chain (20) ----
F = OWN_F
add("QUEUED", F, "Recover the approved grayscale visual direction assets (type, graphic, palette tokens) from Drive, mail and the live bundle and file the asset register",
    "SLW-006: 'Recover the approved grayscale visual direction and type/graphic assets.' Acceptance: every located asset is registered with source and sha256; the approval evidence for the direction itself is cited or its state recorded as CLAIMED-approved; a surface searched with zero hits is logged with coverage.")
add("QUEUED", F, "Extract the live site's as-deployed visual tokens (fonts, colours, graphic assets) and reconcile them against the recovered direction",
    "Acceptance: token-by-token comparison table; divergences listed per token; the deployed site is evidence of what shipped, not of what was approved — the table keeps those columns separate.")
add("QUEUED", F, "Record the visual-direction verdict: recovered and approved, recovered unapproved, or unrecovered, with the build consequence of each state",
    "Acceptance: one verdict with its evidence; the rebuild items below cite it; an 'unrecovered' verdict converts the rebuild to structure-only until the direction or a new approval lands.")
add("SPECIFIED", F, "Define the rebuild source-layout: a new source tree for the event site, seeded from recovered artifacts, with the deployed bundle kept as the reference oracle",
    "Gate: Theme B preservation set exported (bundle + snapshot + registers in Drive and git). Acceptance: the layout names where content, assets, map data and build scripts live; the bundle itself is never edited as if it were source.")
add("QUEUED", F, "Reconcile the rebuilt site against the deployed bundle section by section and file the parity report",
    "DeepSeek-adapted framing. Acceptance: every section in the Theme B transcript has a parity verdict (match / intentional change with input citation / unexplained difference); unexplained differences count is stated and blocks the launch gate until resolved or accepted by the organizer.")
add("QUEUED", F, "Build the site generator harness: content files plus asset register in, static site out, with a deterministic build receipt",
    "Acceptance: two consecutive builds from identical inputs produce identical output hashes; the receipt records input hashes and the output hash; a changed input changes the receipt.")
add("QUEUED", F, "Wire the content-freeze check into the build: the build fails when a section's content hash differs from its frozen input version",
    "Consumes Theme C's input-arrival rule and Theme E's freeze rule. Acceptance: a fixture with one altered section fails the build naming that section; the frozen set builds clean.")
add("QUEUED", F, "Wire the sponsor gate into the build: the build fails when an unapproved sponsor asset is referenced",
    "Consumes Theme D's register states. Acceptance: the Theme D fixture test passes inside the full build; the build report lists excluded assets by id.")
add("QUEUED", F, "Wire the permission gate into the build: the build fails when any publishable asset lacks a granted permission state",
    "Acceptance: a fixture asset with permission unanswered fails the build naming the asset; the gate reads the permission register only — no manual override exists in the build path.")
add("QUEUED", F, "Run the phone walkthrough leg 1: arrival and landing — first paint, event identity and next-step clarity on a small phone",
    "SLW-010 decomposed per leg. Acceptance: the walkthrough transcript records device class, timings and per-check verdicts; failures are filed as defects with screenshots or DOM evidence, not impressions.")
add("QUEUED", F, "Run the phone walkthrough leg 2: ferry information — terminal mini-views and schedule reachability within two taps from landing",
    "Acceptance: tap counts and timings recorded per terminal; a mini-view showing unapproved or undated ferry info is a defect (cross-ref Theme J).")
add("QUEUED", F, "Run the phone walkthrough leg 3: camping and what-to-bring — the arrival-to-camp journey end to end",
    "Acceptance: the leg transcript covers landing → camping info → what-to-bring; missing or unaudited content (Theme E states) is reported as the leg's finding, not smoothed over.")
add("QUEUED", F, "Run the phone walkthrough leg 4: schedule — finding a named event session from the landing page",
    "Gate: a schedule input version exists. Acceptance: the leg is either run with timings filed, or recorded as BLOCKED naming the missing schedule input — never simulated with invented sessions.")
add("QUEUED", F, "Run the slow-connection battery: the rebuilt site on a throttled profile with per-section render verdicts",
    "Thresholds are caller-supplied (estate policy directive: no baked defaults). Acceptance: the battery records the profile used and per-section results; without supplied thresholds the run is record-only and says so.")
add("QUEUED", F, "Run the accessibility battery on the rebuilt site: keyboard traversal, focus order, contrast pairs and text alternatives",
    "Acceptance: per-check results filed; the grayscale direction's contrast pairs are measured, not eyeballed; failures list the element and the measured value.")
add("QUEUED", F, "Prepare the deploy plan for the rebuilt site: staging-first, bundle-preserving rollback, and the exact Cloudflare steps as a runbook",
    "The current deploy is the only copy of the old site; the rollback target is the Theme B captured bundle. Acceptance: the runbook names the snapshot step before any deploy step; executing it is a separate gated item, not this one.")
add("QUEUED", F, "Rehearse the rollback on a scratch Worker: deploy the rebuild, roll back to the captured bundle, and verify route parity",
    "Acceptance: the rehearsal transcript shows both deploys and the parity probe results; production is untouched by the rehearsal.")
add("QUEUED", F, "Record the staging-scaffold disposition: the cutecity CONTENT-PLAN scaffold and its voice-pass state against the rebuild's content chain",
    "The scaffold (sha256 9d19ebc7…) has voice_passed: false since 2026-10-07 and proposes reusing 'the Odin C2 map frontend component (city-012)'. Acceptance: the disposition states whether the rebuild supersedes, absorbs or ignores the scaffold, with the voice-pass consequence named; the scaffold itself is preserved either way.")
add("QUEUED", F, "Verify the 'Odin C2 map frontend component (city-012)' reuse claim against the gis workspace and record whether a reusable component exists",
    "The scaffold's reuse line is a claim from Oct 2026. Acceptance: the verdict cites the gis workspace's actual component inventory (crates and their roles); CuteCity C2's board owns the component itself — this item records only the reuse verdict for Slasher.")
add("QUEUED", F, "Close the build theme with a build-state report: what is built, what is structure-only, and which gates never opened",
    "Acceptance: the report is ternary per chain (visual, content, sponsor, permission, walkthrough); a gate that never opened is reported as such — the theme does not report a rebuild that did not happen.")

# ---- Theme G: GIS source & layer recovery — SLG-001/002 (14) ----
G = OWN_F
add("QUEUED", G, "Inventory the gis workspace's Salt Spring crates (saltspring, saltspring_data) with file counts, test counts and build state",
    "Located at ~/workspace/gis/crates/saltspring (lib.rs: 'gis-001: Saltspring Slasher GIS core') and saltspring_data. Acceptance: the inventory names every source file; the crates' own test suite result is recorded as-run, not as-claimed.")
add("QUEUED", G, "Run the saltspring crate test suite and record the result against its tests/core.rs expectations",
    "Acceptance: the run output is filed with pass/fail counts; a red suite is recorded as the crate's state — this item verifies, it does not fix.")
add("QUEUED", G, "Reconcile the Rust GIS core against the deployed Leaflet bundle: same product, predecessor, or parallel build, with the evidence for the verdict",
    "The deployed bundle is Leaflet/JS (~1.5 MB); the crate generates a site from Rust. Acceptance: the verdict cites bundle anatomy (Theme B) and crate outputs; if the evidence cannot settle it, the verdict is UNKNOWN with the missing evidence named — the two are never merged by assumption.")
add("QUEUED", G, "Inventory the sites/saltspring data files (places, ferry_routes, roads GeoJSON) with feature counts, property schemas and sha256 values",
    "Measured by wave 18: places.geojson 14 features / 2,519 B; ferry_routes.geojson 785 B; roads.geojson 982 B; index.html 2,648 B. Acceptance: the inventory reconciles with a fresh count; schema differences between the three files are listed.")
add("QUEUED", G, "Record the layer-scope verdict: the estate's Salt Spring layers are island-general and contain none of SLG-003's event points",
    "places.geojson's 14 features are island places (Ganges, the three harbour/bay terminals' localities, parks, lakes, the airstrip, Mouat Park); the Hill, Phil's camping, the tournament site and Kanaka Skatepark are absent. Acceptance: the verdict lists the 14 features and the 4+ absent event points by name; Theme H starts from this verdict, not from a hope the points are somewhere in the file.")
add("QUEUED", G, "Characterize the bcgn_saltspring_bbox.json mirror: record count, fields, retrieval provenance and its coverage bbox",
    "The mirror (415,698 B) is the estate's BC Geographical Names surface — the authoritative name/coordinate source class for Theme H. Acceptance: the characterization states what the mirror can and cannot adjudicate (names and official positions inside its bbox); provenance gaps are recorded as gaps.")
add("QUEUED", G, "Characterize the saltspring-demo-z10-12.gispack: contents manifest, zoom range and the data it packages",
    "The pack is 1,787,904 B, named for zooms 10–12. Acceptance: the manifest lists packaged layers with hashes; whether the pack derives from the sites/saltspring data is stated from evidence (hash or content match), not from the name.")
add("QUEUED", G, "Render the saltspring site from the crate example and compare its output against sites/saltspring/index.html",
    "examples/render_site.rs is the crate's own render path. Acceptance: the comparison is filed (identical / differing with the differences listed); the render is run locally only — nothing deploys.")
add("QUEUED", G, "Fix the rendered header typo 'SALTSRING SLASHER GIS' in the saltspring crate's site template and add a title/header consistency check",
    "Defect located by wave 18: crates/saltspring/src/site.rs renders header 'SALTSRING SLASHER GIS' while its <title> reads 'Saltspring Slasher GIS'. Acceptance: the fix is a minimal commit on the preserved as-found tree; a check comparing title and header strings exists and passes; the crate suite stays green.")
add("QUEUED", G, "Record the source-date register for every Salt Spring layer: when each data file's content was captured or authored, or UNKNOWN per file",
    "SLG-001: 'Recover existing island map source, layer data and source dates.' Acceptance: one row per layer file with a date and its source, or UNKNOWN; file mtimes are recorded as mtimes, never dressed up as content dates.")
add("SPECIFIED", G, "Define the event-layer specification: the event point set as its own layer file, separate from the island layers, with per-point provenance fields",
    "SLG-002 forbids inferring event positions from old schedules; the island layers must not absorb event points silently. Acceptance: the spec names the layer's fields (name, coordinates, source class, source date, organizer-confirmation state); Theme H produces data to this spec.")
add("QUEUED", G, "Verify the gis workspace's Salt Spring trees against their .backup-stage monorepo mirrors and record any divergence",
    "Acceptance: per-file hash comparison over the saltspring crates, site data, mirror and pack; divergences are listed by path with both hashes; neither copy is overwritten by this item.")
add("QUEUED", G, "Record the GIS recovery verdict for SLG-001: what was recovered, what was already in the estate, and what remains missing",
    "Acceptance: the verdict separates the three classes with counts (recovered from outside the estate / located inside it / still missing); the event layer's absence is stated in the missing class by name.")
add("QUEUED", G, "Close the GIS-source theme with a layer register: every layer, its location, hash, scope (island/event) and date state in one index",
    "Acceptance: the register covers the GeoJSON files, the BCGN mirror, the gispack and the bundle-extracted point set; Themes H and I cite it as their data source of record.")

# ---- Theme H: Coordinate verification per point (24) ----
H = OWN_F
add("SPECIFIED", H, "Define the coordinate-verification standard: authoritative source classes, residual reporting and the ternary verdict per point",
    "Source classes: the BCGN mirror, official ferry/terminal sources, municipal/CRD park records, organizer confirmation (SLG-002). Acceptance: the standard states the verdict rule — a point is verified only when an authoritative source and the organizer list agree, or the disagreement is the recorded verdict.")
add("QUEUED", H, "Verify the Hill point: locate the downhill course's authoritative position and record the as-deployed coordinate's residual",
    "Gate: the Theme B as-deployed register. Acceptance: the record gives the authoritative coordinate with its source, the deployed coordinate and the distance between them; if no authoritative source names the course, the verdict is UNKNOWN with the surfaces searched listed.")
add("QUEUED", H, "Verify the Phil's camping point against the organizer-provided location list and record the residual",
    "Gate: the Theme C location-list pack returned. Acceptance: deployed vs organizer coordinates with the residual distance; an unreturned pack leaves the point UNVERIFIED with the blocking input named — the deployed coordinate is never promoted by default.")
add("QUEUED", H, "Verify the fishing tournament point against the organizer list and any authoritative waters/venue record",
    "Acceptance: per-point record in the Theme G event-layer format; source classes cited; verdict ternary.")
add("QUEUED", H, "Verify the Skatepark/Bike Park point (SLG-003's combined entry) and record whether it is one point or two",
    "SLG-003 lists 'Skatepark/Bike Park' as one entry. Acceptance: the record states the facility count from an authoritative source; if two facilities exist, the event layer gains two points and the WO wording difference is noted, not silently split.")
add("QUEUED", H, "Recover both candidate positions for Kanaka Skatepark from the deployed bundle, prior schedules and map sources, each with its provenance",
    "SLG-004 calls the location 'previously disputed'. Acceptance: each candidate has coordinates plus a named source; a candidate that cannot be sourced is recorded as unsourced-claim, not dropped quietly.")
add("QUEUED", H, "Check Kanaka Skatepark's position against the BCGN mirror and municipal park records and record the authoritative result",
    "Acceptance: the check names the records consulted and their positions; if the authoritative sources disagree with each other, that disagreement is the filed result.")
add("QUEUED", H, "Adjudicate the Kanaka Skatepark dispute through the organizer evidence pack and record the settled coordinate or the standing dispute",
    "Gate: the Theme C disputed-location pack returned. Acceptance: the record states the settled coordinate with the organizer's confirmation, or states DISPUTED with both candidates and their sources — the map ships neither candidate as verified while disputed.")
add("QUEUED", H, "Verify the Fulford terminal marker against the authoritative ferry-terminal position and record the residual",
    "SLG-005 names Fulford, Vesuvius and Long Harbour for verification against authoritative sources. Acceptance: per-terminal record with source, deployed coordinate and residual; the terminal's official name form is recorded alongside.")
add("QUEUED", H, "Verify the Vesuvius terminal marker against the authoritative ferry-terminal position and record the residual",
    "Acceptance: same per-terminal record shape as Fulford; residuals are reported per terminal, never averaged across the three.")
add("QUEUED", H, "Verify the Long Harbour terminal marker against the authoritative ferry-terminal position and record the residual",
    "Acceptance: same per-terminal record shape; the three-terminal set is complete only when all three records exist.")
add("QUEUED", H, "Reconcile the three terminal markers against the gis ferry_routes.geojson layer and record layer-vs-deployed differences",
    "Acceptance: per-terminal comparison between the estate layer and the deployed bundle; differences listed by terminal with both coordinates; which surface is newer is stated from the source-date register or as UNKNOWN.")
add("QUEUED", H, "Verify the Juniper Place venue position (the recorded Slasher 15 site) against an authoritative source and file it as the historical-edition point",
    "FORMER-WORK-MAP §A13 records the Aug 22–23 2026 edition at Juniper Place. Acceptance: the point is filed in the event layer labelled HISTORICAL-EDITION with its source; it is not presented as the next edition's venue.")
add("QUEUED", H, "Verify each of the 14 island places in places.geojson against the BCGN mirror and file per-feature verdicts",
    "Acceptance: 14 verdicts, one per feature (Ganges, Fulford Harbour, Long Harbour, Vesuvius Bay, Ruckle Provincial Park, Mount Maxwell, Beddis Beach, Burgoyne Bay, St. Mary Lake, Cusheon Lake, Fernwood, Fulford Village, Salt Spring Island Airstrip, Mouat Park); name-form differences are listed separately from position differences.")
add("QUEUED", H, "Measure and record the coordinate precision of the deployed bundle's points (decimal places, rounding behaviour) as the as-deployed precision statement",
    "Acceptance: the statement is derived from the extracted register's actual values; verification residuals are interpreted against this precision — a residual inside the rounding grain is reported as such, not as an error.")
add("QUEUED", H, "Build the event-layer data file to the Theme G specification from the verified and organizer-confirmed points only",
    "Gate: per-point verifications above. Acceptance: the file contains only points whose state is verified or organizer-confirmed; disputed and unverified points are excluded and listed in the build report by name.")
add("QUEUED", H, "Record the per-point verification register: every named point, its state (verified / disputed / unverified / unknown) and its evidence pointers",
    "Acceptance: the register covers the Hill, Phil's camping, the tournament point, Skatepark/Bike Park, Kanaka, the three terminals and Juniper Place; states sum to the full point list; Theme K's release gate consumes this register.")
add("QUEUED", H, "Verify the map's label placement for every point at phone zoom levels and file collisions or clipped labels by point",
    "Cross-ref SLG-008 (map-side half lives in Theme I; this is the data-side check). Acceptance: per-point label verdicts at the recorded zoom set; collisions listed by point pair.")
add("QUEUED", H, "Check the event layer against the island layers for duplicate or near-duplicate points and record merge candidates",
    "Acceptance: pairs within the stated distance grain are listed with both sources; merges are proposed, not executed — the organizer list adjudicates.")
add("QUEUED", H, "Re-run the terminal verifications against a fresh authoritative pull and record whether any terminal position has changed",
    "Acceptance: the re-run names its retrieval date and source version; changes are filed as new verdicts superseding the old, with the old retained.")
add("QUEUED", H, "Record the ferry-popup coordinate basis: each popup's text is tied to the verified terminal point and its retrieval date",
    "SLG-006 (data half). Acceptance: per-popup record (point, text version, retrieval date); a popup whose text predates the current verification is flagged stale.")
add("QUEUED", H, "Verify the roads.geojson layer's coverage of the event access routes (terminal-to-venue) and record gaps",
    "Acceptance: the routes a visitor needs (three terminals → venue/camping) are traced against the layer; gaps are listed by segment; the layer is evidence about roads data only, not about the event.")
add("QUEUED", H, "Close the coordinate theme with a point-state report: verified / disputed / unverified counts against the full named-point list",
    "Acceptance: the counts sum to the register's point total; disputed and unverified points are listed by name — the theme does not report 'coordinates verified' as a binary.")
add("QUEUED", H, "File the coordinate evidence pack: authoritative-source excerpts, residuals and verdicts as one signed programme record",
    "Acceptance: every verdict in the register traces to an excerpt in the pack; a verdict without an excerpt is downgraded to UNKNOWN in the pack's own reconciliation note.")

# ---- Theme I: Map applet quality — text list, phone, offline (18) ----
I = OWN_F
add("QUEUED", I, "Build the text-list equivalent of the map: every point reachable as a text list with the same names and order as the map",
    "SLG-007: 'Make each point accessible through a text list as well as the map.' Acceptance: list-vs-map point counts are equal; a point present in one and not the other is a build defect listed by name.")
add("QUEUED", I, "Verify the text list carries the same verification states as the register (disputed points are marked, not hidden)",
    "Acceptance: per-point state comparison between list and register; a disputed point rendered as settled in the list is a defect; unverified points carry their state visibly.")
add("QUEUED", I, "Test map gestures on a small phone: pan, pinch-zoom and tap-target sizes across the full point set",
    "SLG-008 (gesture half). Acceptance: per-gesture results with the device class recorded; tap targets that fail are listed by point.")
add("QUEUED", I, "Test map popups on a small phone: every point's popup opens, fits and closes, with content matching the verified record",
    "SLG-008 (popup half). Acceptance: per-point popup verdicts; popup text is compared against the Theme H popup basis records; stale popups are listed by point.")
add("QUEUED", I, "Test label legibility on a small phone at the recorded zoom set and file per-point verdicts",
    "Acceptance: the zoom set is recorded; illegible or clipped labels are listed by point and zoom; the data-side label check (Theme H) and this render-side check are filed separately and reconciled.")
add("QUEUED", I, "Characterize the deployed map's offline behaviour: which tiles and data fail without a connection, as the as-deployed fallback record",
    "SLG-009 (deployed half): 'Check offline or failed-tile fallback and clearly mark its limits.' Acceptance: the record states per-layer behaviour offline (renders / degrades / blank) from an actual disconnected test; untested layers are marked untested.")
add("QUEUED", I, "Build the offline fallback for the rebuilt map: cached island layer plus the event layer, with a visible offline indicator",
    "DeepSeek-adapted framing (build half of its offline draft). Acceptance: the fallback renders both layers from cache in a disconnected test; the indicator is present in every offline screenshot; data staleness is shown with the layer's source date.")
add("QUEUED", I, "Test the offline fallback on a phone in airplane mode through the full arrival journey (terminal → venue → camping)",
    "DeepSeek-adapted framing (test half). Acceptance: the journey transcript records each leg's map state; a leg that fails offline is a defect with the layer named.")
add("QUEUED", I, "Mark the fallback's limits in the product: a limits note naming what offline mode cannot do (live ferry state, updates, search beyond cache)",
    "SLG-009's 'clearly mark its limits' as a shipped artifact. Acceptance: the note's text is filed; each limit corresponds to a characterized behaviour from the offline record — no limit is claimed that was not tested, and no tested failure is omitted.")
add("QUEUED", I, "Test failed-tile behaviour: block tile requests mid-session and record the map's degradation path",
    "Acceptance: the transcript shows the state before, during and after tile failure; the point layer's survival (or not) is stated separately from the basemap's.")
add("QUEUED", I, "Verify the map's behaviour with location permission denied: no crash, no false position, points still reachable via the text list",
    "Acceptance: the denied-state transcript is filed; any rendered position marker in the denied state is a defect.")
add("QUEUED", I, "Measure the map's data weight on a phone connection: tiles, GeoJSON and bundle bytes for the arrival journey, recorded per layer",
    "Record-only; thresholds are caller-supplied per estate policy. Acceptance: byte counts per layer sum to the session total; the measurement names its route and zoom set.")
add("QUEUED", I, "Reconcile the gis-demo gispack's zoom range (z10–12) against the applet's needed zooms and record the coverage verdict",
    "Acceptance: the needed zoom set is derived from the point spread (island overview vs venue detail); zooms the pack cannot serve are listed; the pack is not described as sufficient beyond its range.")
add("QUEUED", I, "Run the applet-vs-site consistency check: the map embedded or linked from the site shows the same point set as the standalone applet",
    "Cross-ref SLW-008's link verification (Theme E). Acceptance: point-set comparison filed; differences listed by point; the check runs against the rebuilt pair, with the deployed pair's result recorded separately.")
add("QUEUED", I, "Test the map with the event layer empty (no confirmed points) and verify it degrades to the island map with an honest empty state",
    "Acceptance: the empty-state rendering is captured; the island layer remains usable; no placeholder or stale-edition points appear.")
add("QUEUED", I, "Test the map with a disputed point present in the data and verify the dispute marking renders in map and list alike",
    "Acceptance: the fixture uses the Kanaka record shape; both surfaces show the dispute state; an unmarked disputed point on either surface is a defect.")
add("QUEUED", I, "File the map-quality certificate: text-list parity, phone battery, offline behaviour and limits note in one record",
    "Acceptance: the certificate cites each battery's transcript; any battery not run is listed as not run with its blocker — the certificate does not average over missing tests.")
add("QUEUED", I, "Close the map-quality theme with a state report per surface (map, list, offline) against the certificate",
    "Acceptance: three surface states, each ternary; the theme does not report 'map done' as a binary.")

# ---- Theme J: Ferry information chain (12) ----
J = OWN_F
add("QUEUED", J, "Extract every ferry claim from the live site (routes, terminals, times, booking notes) into the ferry claim register",
    "Source: Theme E's Ferry Logistics transcript plus the map popups. Acceptance: one row per claim with its location on the site; the register count equals the extracted claim count; no claim is verified inside this item.")
add("QUEUED", J, "Verify the Fulford route claims (Swartz Bay connection) against the authoritative ferry source and record verdicts with retrieval dates",
    "SLG-006/SLW-007 chain. Acceptance: per-claim verdicts (current / stale / contradicted) with the source and retrieval date; schedule times are verified as of the retrieval date and labelled as such.")
add("QUEUED", J, "Verify the Vesuvius route claims (Crofton connection) against the authoritative ferry source and record verdicts with retrieval dates",
    "Acceptance: same per-claim shape as Fulford; the two routes' verdicts are never merged into one ferry verdict.")
add("QUEUED", J, "Verify the Long Harbour route claims (Tsawwassen and Gulf Islands connections) against the authoritative ferry source",
    "Acceptance: per-claim verdicts with retrieval dates; route variants (direct vs via-islands) are separate rows.")
add("QUEUED", J, "Reconcile the ferry popups with the approved travel information and file per-popup verdicts",
    "SLG-006: 'Reconcile ferry popups with approved travel information and retrieval dates.' Gate: the Theme C ferry-approval pack. Acceptance: per-popup verdicts; a popup matching the live source but not the approved text is recorded as unapproved-current, a distinct state from stale.")
add("QUEUED", J, "Check the terminal mini-views against current organizer-provided information and file per-view verdicts",
    "SLW-007 (verification half). Acceptance: one verdict per terminal mini-view; views whose organizer information has not arrived are UNAUDITED with the input named.")
add("QUEUED", J, "Record the ferry-information freshness rule: every published ferry fact carries its retrieval date and a re-verification trigger",
    "The trigger is event-driven (source change, edition change, organizer correction) — no timer-based re-check is specified, per estate doctrine. Acceptance: the rule names the triggers; Theme K's gates cite it.")
add("QUEUED", J, "Build the ferry section's source pack: the authoritative excerpts behind every retained ferry claim, as one file",
    "Acceptance: every retained claim traces to an excerpt; claims without excerpts are listed for removal or organizer supply — they do not ship on the strength of the old site.")
add("QUEUED", J, "Verify the site's ferry-terminal naming against the official terminal names and list every variant used",
    "Acceptance: per-terminal name forms as served vs official; variants (e.g. harbour/bay suffix differences) are listed, with the official form marked.")
add("QUEUED", J, "Audit the deployed bundle's embedded ferry data for staleness against the current authoritative pull and file the delta",
    "Acceptance: the delta lists changed facts by claim; the bundle's data is dated from its deploy (2026-08-19) unless an embedded date proves otherwise — the deploy date is labelled as the bound it is.")
add("QUEUED", J, "Prepare the ferry-correction pack: every stale or contradicted claim as a correction item for the rebuild's content set",
    "Acceptance: the pack is consumed by the Theme F parity report; corrections cite their authoritative excerpts; no correction is authored from memory.")
add("QUEUED", J, "Close the ferry theme with a claim-state report: current / stale / contradicted / unaudited counts against the full register",
    "Acceptance: the counts sum to the register total; stale and contradicted claims are listed by text — the theme does not report 'ferry info verified' as a binary.")

# ---- Theme K: Launch & next-edition gates (12) ----
K = OWN_M
add("SPECIFIED", K, "Define the next-edition launch gate: organizer inputs complete, permissions granted, content certificate filed, point register settled, map certificate filed",
    "Consumes Theme C's readiness verdict, Theme D's sponsor register, Theme E's content-truth certificate, Theme H's point register and Theme I's map-quality certificate. Acceptance: the gate lists the five inputs with their states; launch items below cannot start while any input is missing or unnamed.")
add("QUEUED", K, "Record the edition-state verdict: whether a next edition exists, its year and its scope, from the SLW-001 confirmation pack",
    "Gate: the Theme C scope pack returned. Acceptance: the verdict is ternary; an unreturned pack leaves the edition UNCONFIRMED and every launch item below stays gated — the programme does not assume an annual recurrence.")
add("QUEUED", K, "Prepare the pre-launch crawl: every public URL of the rebuilt site checked for status, content hash and gate compliance",
    "Gate: launch gate inputs filed. Acceptance: the crawl covers 100% of public URLs; failures in any check block launch and are listed by URL.")
add("QUEUED", K, "Deploy the rebuilt site to the saltspringslasher subdomain through the Theme F runbook, on main chat's go only",
    "Gate: launch gate passed. This is the only SSX item that deploys. Acceptance: the receipt records the runbook version, the preservation snapshot id it can roll back to, and the post-deploy probe results; the old bundle remains the rollback target.")
add("QUEUED", K, "Run the post-launch probe battery: live status, section parity, map parity and sponsor display against the gate certificates",
    "Gate: a launch has occurred. Acceptance: per-battery results filed against the certificates they consume; a mismatch is a launch defect with the certificate line cited.")
add("QUEUED", K, "Record the launch evidence register: gate inputs, crawl, deploy receipt and probe battery in one index",
    "Acceptance: the register is complete or lists its missing pieces by name; Theme L's close-out cites it.")
add("QUEUED", K, "Prepare the stale-site holding decision: what the current live site should say while the next edition is unconfirmed, as options for Zack and the organizer",
    "The live site currently presents the Aug 2026 edition. Acceptance: the options are stated with their consequences (leave / date-stamp as past edition / holding note); choosing is not this item's — the decision and its decider are recorded when made.")
add("QUEUED", K, "Execute the holding decision on the live site only after the decision is recorded, and file the change receipt",
    "Gate: a recorded holding decision. Acceptance: the change is the minimum the decision specifies; the pre-change snapshot (Theme B) is the rollback; the receipt names the decision record it executed.")
add("QUEUED", K, "Define the event-week operations checklist: ferry re-verification, map data freeze, sponsor display check and contact route, all event-driven",
    "Gate: an edition is confirmed with dates. Acceptance: the checklist names its trigger events (edition confirmation, source changes, organizer corrections); no calendar polling is specified.")
add("QUEUED", K, "Record the money-state verdict: whether the Slasher work is paid, unpaid or unknown, from contracts, invoices and mail — or UNKNOWN with the searches named",
    "phase1-report's 'someone paid or will' is a claim, not a receipt. Acceptance: the verdict cites a money document or states UNKNOWN with the Drive/Gmail/ledger searches and their coverage; no SSX item treats the work as billable or billed without it.")
add("QUEUED", K, "Prepare the handover pack for the organizer: what was built, what data is theirs, and how the site updates, in one document",
    "Gate: ownership verdict (Theme A) recorded — the pack's framing depends on it. Acceptance: the pack's claims trace to the programme's registers; delivery runs through main chat only.")
add("QUEUED", K, "Close the launch theme with a gate-state report: which gates opened, which never did, and what each unopened gate is waiting on",
    "Acceptance: per-gate states with the blocking input named for each unopened gate; the report does not describe a launch that did not happen as pending-imminent.")

# ---- Theme L: Tranche cross-reference & close-out (7) ----
L = OWN_M
add("QUEUED", L, "Map SLW-001..010 to their SSX decompositions and record the coverage table in the programme record",
    "Acceptance: every SLW item maps to at least one SSX item; SSX items with no SLW parent are listed as programme additions with their grounding source; double-owned surfaces count is 0.")
add("QUEUED", L, "Map SLG-001..010 to their SSX decompositions and record the coverage table in the programme record",
    "Acceptance: same shape as the SLW map; SLG-004 (Kanaka) and SLG-009 (offline) mappings name their full chains, not single items.")
add("QUEUED", L, "Reconcile SSX ownership against the sibling boards (CuteCity C2 for the shared GIS core, CAX for the ChatGPT claims, KTCP/Cleo for the client pattern) and record zero-double-ownership",
    "Acceptance: the reconciliation names each shared surface and its single owning board; the gis workspace's shared crates (geo_core, coombs, palontour) are explicitly C2-side, with SSX consuming only the saltspring-specific records.")
add("QUEUED", L, "Author the Manual Forge manual for the Salt Spring Slasher programme: site, map, data and gates, with every command dogfooded or marked production-only",
    "Acceptance: the manual's claims trace to the programme registers; commands that cannot be run locally are marked production-only with the reason; the manual asserts no fact the registers hold as UNKNOWN.")
add("QUEUED", L, "File the programme's open-questions register: every UNKNOWN the set carries, its owning item and what would settle it",
    "Acceptance: the register covers at minimum the ownership verdict, Julian's identity, the next edition, the money state, the GIS-core-vs-bundle relationship and the Kanaka dispute (if unsettled); each entry names its settling input.")
add("QUEUED", L, "Record the wave 18 completion state in BOARD.md's successor record: Salt Spring Slasher at 200 with the verification method stated",
    "Acceptance: the record states the baseline (1), the added count (199), the ID scheme (SSX) and whether verification was live SQL or fallback with an owed recheck — the method is never upgraded in the telling.")
add("QUEUED", L, "Close the Salt Spring Slasher expansion with a state report: what the programme knows, what it has preserved, and what remains gated on the organizer",
    "Acceptance: the report is ternary per theme; gated items name their gates; the report is the set's final word and is filed in EXPANSION-SLASHER.md's successor section, not left in chat.")

# ---- Deterministic gate ----
assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
VERBS = set("""Define Verify Record Compile Fetch Resolve Search Hunt Recover Capture Snapshot Extract Reconcile Inventory Run Prepare Build Test Audit Check Link Transcribe Measure Characterize Probe Export Commit Preserve Apply Align Confirm Request Close Author Map File Wire Roll Mark Adjudicate Settle Trace Render Fix Authorise Authorize Deploy Execute State Trace""".split())
VERBS |= {"Re-run", "Re-verify", "Settle", "Rehearse"}
rows, seen = [], set()
existing_norm = {norm(t) for t in EXISTING_TITLES}
for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
    rid = f"SSX-{i:03d}"
    first = title.split()[0].strip(",")
    assert first in VERBS, f"{rid}: title not verb-first: {title[:60]}"
    assert "Acceptance:" in evidence, f"{rid}: evidence lacks Acceptance:"
    assert status in ("SPECIFIED", "QUEUED"), f"{rid}: bad status {status}"
    n = norm(title)
    assert n not in seen and n not in existing_norm, f"{rid}: duplicate title: {title[:60]}"
    seen.add(n)
    rows.append({"Title": title, "ID": rid, "Project": PROJ, "Status": status,
                 "Owner": owner, "Evidence": evidence, "Source": SRC})
with open("/home/hatch/workspace/notion-board/extract/rows_ssx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED + {len(rows)-spec} QUEUED, unique SSX-001..199, no title dups")
