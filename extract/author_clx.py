#!/usr/bin/env python3
"""Author CLX expansion rows (Cleo Iris Art 1 -> 200). Wave 17.
Gate: unique IDs CLX-001..199, no normalized-title dup vs NB-CLEO-IRIS or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-CLEO.md found-state section (Notion WO page fetched live;
ledger/memory/workspace/hypertimeline searches run by this lane)."""
import json, re

PROJ = "Cleo Iris Art"
SRC = "Expansion Wave 17"
OWN_F = "Website Dev & GIS — Project Factory (sibling Muse process)"
OWN_M = "main chat"
OWN_X = "Cross-AI Excavation (browser task)"

EXISTING_TITLES = ["Cleo Iris Art — website work order (EXISTING Notion page)"]

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

PAGE = "Notion page 42198a9c-4d31-81e8-95e3-c67ab549b921"

# ---- Theme A: Record & referent integrity (12) ----
A = OWN_M
add("SPECIFIED", A, "Define the Cleo Iris Art evidence standard: no artist or artwork fact boards above UNKNOWN without a named primary source",
    "Primary sources: the client brief and supplied files once recovered, client correspondence, the artist's own references. The WO page itself records that brief, portfolio and permissions are 'not yet recovered'. Acceptance: the standard names the source classes and ternary labels (proven/claimed/unknown); every CLX evidence text cites it or a named source; zero CLX items assert an artist, artwork, date, price or URL fact.")
add("SPECIFIED", A, "Record the keep-private gate: nothing about Cleo Iris Art is published, previewed externally or deployed until client permissions are recovered in writing",
    "The WO page states client permissions have not yet been recovered; wave 16 set the same gate for KTCP. Acceptance: the gate record names the permission condition and is cited by the preview (Theme L) and launch (Theme I) items; no CLX item authorizes publication, outreach or deployment.")
add("QUEUED", A, "Fetch the full text of the Cleo Iris Art website work-order page and file the CLA-001..010 tranche verbatim in the programme record",
    f"Source: {PAGE}, fetched live by wave 17 (last edited 2026-11-23T17:50:03Z). Acceptance: the filed copy contains all 10 tranche items verbatim plus the page's 'not yet recovered' statement, its sha256 is recorded, and Themes B/D/E/G/H/J/K/L map from this copy.")
add("QUEUED", A, "Compile the Cleo Iris mention census across ledger, memory, workspace, Notion and hypertimeline with per-source hit counts",
    "Wave 17 grounding baseline: ledger = 0 project entries; workspace filename find = 0 files; MEMORY.md = 0 entries; hypertimeline FTS 'cleo iris' = exactly 2 chunks; Notion = the WO page + NB-CLEO-IRIS pointer row; memory bank = ChatGPT inventory mentions only. Acceptance: the census table reconciles with re-run searches; any new source becomes a row, not a silent absorption.")
add("QUEUED", A, "Verify the NB-CLEO-IRIS pointer row's page id resolves to the Cleo Iris Art website work-order page",
    "Wave 15 found a pointer-row page-id mis-citation on a sibling project (Soleita GIS id resolved to Salt Spring Slasher). NB-CLEO-IRIS cites 42198a9c-4d31-81e8-95e3-c67ab549b921. Acceptance: a fresh fetch of that id returns the title 'Cleo Iris Art — website work order', or the defect is recorded and a correction item spawned.")
add("QUEUED", A, "Record the ChatGPT project entry 'Cleo Iris Art' as an unverified external source owned by the CAX excavation items",
    "The project appears in the ChatGPT account sidebar (observed Nov 23 browser pass); its interior was never opened. CAX-025 owns opening it; CAX-094 owns verifying ChatGPT's Q2 claim. Acceptance: the record names the CAX items as the owning path; zero ChatGPT claims appear as facts in any CLX evidence text.")
add("QUEUED", A, "Record the non-conflation guard: the CLEO LEWIS e-Transfer record is not evidence about the Cleo Iris Art client",
    "Ledger seq 13983 records a Nov 23 2024 Interac e-Transfer to 'CLEO LEWIS' — a different surname, with no stated connection to this project. Acceptance: the guard record is cited by Theme C; no CLX item uses the transfer, its amount or its date as project evidence.")
add("QUEUED", A, "Inventory every factual claim on the Cleo Iris Art work-order page and tag each proven, claimed or unknown in a claim register",
    "The page's claims are process claims (brief/portfolio/permissions unrecovered; tranche is initial, not complete). Acceptance: the register covers every claim sentence on the page with a ternary tag and source pointer; untagged claims number 0.")
add("QUEUED", A, "Record the project-name state: 'Cleo Iris Art' is the working project name until the artist confirms the credit name and site name",
    "CLA-002 boards confirming how the artist wishes to be credited and the name of the site; neither is confirmed anywhere in the record. Acceptance: the record lists the working name with its sources (Notion page, ChatGPT sidebar); no CLX item treats a credit line or site name as settled.")
add("SPECIFIED", A, "Define the CLX probe evidence format: surface, query, hit count and retrieval date for every recovery search result",
    "Acceptance: the format is stated once and used identically by all Theme B search items; a search result missing any field does not count as recovery evidence.")
add("QUEUED", A, "Record the tranche-status baseline: CLA-001..010 all stand open with zero completions evidenced anywhere in the estate",
    "The page checkboxes are unchecked and no ledger, memory or workspace record evidences any tranche item done. Acceptance: the baseline cites the fetched page and the mention census; a tranche item is only marked progressed by a named receipt, never by assumption.")
add("QUEUED", A, "File the wave 17 found-state record as the programme's grounding document with its search receipts",
    "EXPANSION-CLEO.md found-state section carries the searches run and their counts. Acceptance: the filed record names every surface searched (ledger, MEMORY.md, memory bank, people index, workspace filenames, hypertimeline FTS, Notion) with its hit count, so a later lane can re-run the identical census.")

# ---- Theme B: Recovery searches per surface — CLA-001 decomposed (24) ----
B = OWN_M
add("QUEUED", B, "Search Gmail for the client's existing brief using the name variants in the CLX probe format",
    "CLA-001: 'Search connected project records for the client's existing brief and website.' Variants: 'Cleo Iris', 'Cleo Iris Art', plus misspellings found in the census. Acceptance: the search log records each variant, its hit count and the date; any brief found is filed verbatim with its message id, and a zero-hit result is recorded as zero, not skipped.")
add("QUEUED", B, "Search Gmail for prior website discussion, quotes or scope agreements under the project name variants",
    "No scope, quote or fee record exists in the ledger for this project. Acceptance: the log records variants, hit counts and message ids for any scope-bearing thread; the money/scope state boards as UNKNOWN unless a thread proves it.")
add("QUEUED", B, "Search Messenger and the Facebook corpus for a brief or artwork discussion with the artist",
    "The FB corpus is a proven estate source (FB_CORPUS_PERSONAL_TIMELINE.md is hypertimeline-indexed). Acceptance: the search log records the corpus searched, the query set and hit counts; message content is cited by corpus location only — personal conversation content is not copied into the programme record.")
add("QUEUED", B, "Search Google Drive by name field for the client brief using transposition-tolerant variants",
    "Drive search protocol: name-field, transposition-tolerant, exhaustion is the stopping rule. Acceptance: the log lists every variant tried, the candidate count per variant, and the coverage statement; absence is claimed only with the variant list attached.")
add("QUEUED", B, "Search Google Drive by name field for artwork folders or shared portfolio files under the project variants",
    "CLA-003 presupposes approved artwork files exist somewhere; no Drive folder is recorded. Acceptance: the search log records variants and folder/file candidates with ids; any candidate folder's contents are inventoried by name and size only until permissions are recovered.")
add("QUEUED", B, "Search the hypertimeline full-text index for 'Cleo Iris Art' as an exact phrase with chunk-level results",
    "Wave 17 baseline: FTS '\"cleo iris\"' = 2 chunks, both person mentions. Acceptance: the exact-phrase run records its chunk count and source ids; any chunk beyond the 2 known is read in full and filed, and the result reconciles with the mention census.")
add("QUEUED", B, "Search the hypertimeline full-text index for artwork, portfolio and website terms co-occurring with the artist name variants",
    "Co-occurrence queries pair name variants with: portfolio, artwork, website, brief, gallery, commission. Acceptance: each query's chunk count is recorded; hits are read in full before any is cited; zero-hit queries are listed, not omitted.")
add("QUEUED", B, "Search the hypertimeline sources table for source names containing the project name variants",
    "The sources table holds 66,395 inventoried sources; a name-field census is the cheap first pass KTCP used (exactly 1 KTCP-named source). Acceptance: the census query and its result count are recorded; every named source is opened and its relevance verdict filed.")
add("QUEUED", B, "Search the Notion workspace for Cleo Iris pages beyond the work-order page and its project mention",
    "Known Notion surfaces: WO page 42198a9c-4d31-81e8-95e3-c67ab549b921 and the 'Cleo Iris Art' project mention page it links. Acceptance: the search records queries and page ids found; each found page is fetched and filed or explicitly ruled out of scope with a reason.")
add("QUEUED", B, "Search the workspace filesystem by content for the project name variants across text files",
    "Filename find already returned 0; content grep is the second pass (excluding target/ and node_modules/). Acceptance: the run records the file count scanned and hit count; hits are filed with paths; a zero result is stated with the scan count.")
add("QUEUED", B, "Search the estate's GitHub repositories for a Cleo Iris site repository or artwork assets",
    "Zack's GitHub work routes through the GitHub MCP connector (mfspxz). Acceptance: the search records the query set and repo count returned; any candidate repo is cloned read-only and inventoried, never pushed to.")
add("QUEUED", B, "Search the ledger for website-work entries naming the artist under any spelling",
    "Ledger grep baseline: no project entry exists; the only name-adjacent hit is the CLEO LEWIS transfer (see the non-conflation guard). Acceptance: the search records patterns tried and seq hits; new hits are quoted with seq numbers in the census.")
add("QUEUED", B, "Search Google Photos and the media library for artwork images attributed to the artist",
    "The media library is a searchable estate surface; attribution may exist in captions or album names. Acceptance: the search records queries and candidate count; candidates are logged by id only — no image is copied or published under this item.")
add("QUEUED", B, "Search the Drive archive and backup trees for a prior Cleo Iris site build or exported portfolio",
    "The estate holds large restored/archive trees (DATA-MAP census); a prior build could sit there unnamed at the top level. Acceptance: the search records trees searched, filename-pattern hits and verdicts; any found build is preserved as-found before any examination (preserve-first rule).")
add("QUEUED", B, "Search Slack workspaces for a client brief or artwork handoff under the project variants",
    "Slack is a connected estate surface not covered by the other searches. Acceptance: the log records channels searched or the search scope, queries and hit counts; hits are filed with permalinks, not paraphrase.")
add("QUEUED", B, "Search the cross-AI excavation partial reports for Cleo Iris Art material already extracted",
    "CHATGPT-EXTRACTION-PARTIAL.md and GEMINI-EXTRACTION-PARTIAL.md are signed partials; the ChatGPT sidebar sighting came from that pass. Acceptance: the search records both files' Cleo Iris hit counts; extracted material is cited to the partial, and unextracted surfaces stay owned by CAX-025/CAX-094.")
add("QUEUED", B, "Compile the brief-recovery search log consolidating every Theme B surface result into one signed-off coverage statement",
    "Acceptance: the log lists all surfaces, queries, hit counts and dates in the CLX probe format; the coverage statement says exactly which surfaces were exhausted and which remain unsearched, with no surface silently dropped.")
add("QUEUED", B, "Record the existing-website question as a ternary verdict: a prior Cleo Iris Art website proven, disproven or unknown",
    "CLA-001 asks for the client's 'existing brief and website'; no URL or prior site is recorded anywhere. Acceptance: the verdict cites the search log; 'unknown' is the standing verdict until a URL or build artifact is produced by a named source.")
add("QUEUED", B, "Record the portfolio-existence question as a ternary verdict after the Drive, Photos and archive searches complete",
    "CLA-003 presupposes a portfolio; the WO page says it is not recovered. Acceptance: the verdict cites the per-surface results; if files exist, their location register feeds Theme E; if not, Theme E stays gated and the verdict says so.")
add("QUEUED", B, "Prepare the recovered-material intake register that every Theme B find must land in before any other theme may use it",
    "Acceptance: the register has one row per find with source surface, locator (message id / file id / path / chunk id), retrieval date and ternary state; Themes D–M cite register rows, never loose finds.")
add("QUEUED", B, "Re-run the full Theme B search battery after the ChatGPT interior excavation (CAX-025) completes and reconcile the delta",
    "The ChatGPT project interior is the one known unsearched surface with project-named material. Acceptance: the delta report lists new finds by register row and states which CLX verdicts (existing website, portfolio, identity) changed and which stand.")
add("QUEUED", B, "Search the estate's email drafts and sent folders for an unanswered Cleo Iris outreach or reply thread",
    "A sent-but-unanswered thread changes the client-input chain's starting point (the KTCP baseline recorded exactly such a thread). Acceptance: the search records folders, variants and hit counts; any thread found is filed with message ids and its open question stated.")
add("QUEUED", B, "Search the Work Order Log and older Notion task databases for Cleo Iris entries predating the Factory Board",
    "BOARD.md inventories older Notion DBs (Projects 65 rows, Tasks 42 rows) and a Work Order Log with 14 dated entries. Acceptance: each older surface's Cleo Iris hit count is recorded; found entries are filed verbatim with their dates.")
add("QUEUED", B, "Close the CLA-001 board mapping: record which Theme B items discharge the tranche's search obligation and what remains open",
    "Acceptance: the mapping names CLA-001, lists the discharging CLX ids, and states the residual unknowns (brief, website, portfolio) as ternary verdicts — CLA-001 is never marked done on partial coverage.")

# ---- Theme C: Identity resolution, ternary (10) ----
C = OWN_M
add("SPECIFIED", C, "Define the identity-resolution standard: the artist's identity is stated only from a client-supplied or client-confirmed source",
    "Two name-adjacent records exist (a person in the personal corpus; a CLEO LEWIS transfer) and neither is a client source. Acceptance: the standard names acceptable source classes (the brief, client correspondence, the artist's own supplied materials); corpus and payment records are explicitly not identity sources for this project.")
add("QUEUED", C, "Record the corpus-person question as UNKNOWN: whether the 'Cleo Iris Madelaine' of the personal corpus is the Cleo Iris Art artist",
    "Evidence for: the name matches the project name's first two elements. Evidence against: no estate source connects the person to art, a portfolio or a website commission. Acceptance: the record states both sides and the UNKNOWN verdict; it is revisited only when a Theme B find or a client confirmation lands in the intake register.")
add("QUEUED", C, "Record the CLEO LEWIS question as UNKNOWN and barred from use until a client source links or separates the names",
    "The transfer (ledger seq 13983, Nov 23 2024) proves a payment to a person named Cleo Lewis and nothing about this project. Acceptance: the record states the bar; no CLX item cites the transfer for identity, scope, fee or timeline.")
add("QUEUED", C, "Extract every project-relevant name form from recovered material into a name-forms register once Theme B finds land",
    "Name forms may include credit names, signatures on artwork, social handles and business names — all only where supplied. Acceptance: the register lists each form with its register-row source; forms with no source are not entered.")
add("QUEUED", C, "Prepare the identity-confirmation question for the client-input pack: full credit name, and whether any other name should appear on the site",
    "Prep only — client contact belongs to main chat. Acceptance: the question is filed in the Theme D pack with the UNKNOWN state of Themes C's questions attached, so the ask resolves them instead of assuming them.")
add("QUEUED", C, "Audit every CLX evidence text for un sourced identity assertions about the artist",
    "Acceptance: the audit greps the authored CLX set for identity claims (names beyond 'Cleo Iris Art', biographies, locations, relationships) and reports a count of 0 unsupported assertions, or spawns correction items for each found.")
add("QUEUED", C, "Record the privacy rule for corpus mentions: personal-corpus material about any same-named person never enters the site, the preview or the client record",
    "The 2 hypertimeline chunks are personal-corpus records, not project material. Acceptance: the rule is stated and cited by Themes G, L and N-equivalents in this set; the chunks' personal content is not quoted in any CLX item.")
add("QUEUED", C, "Prepare the artist-contact-channel register: channels the artist has actually used with Zack, from correspondence records only",
    "Acceptance: each channel row cites a correspondence register row (message id or thread id); channels inferred from the personal corpus are excluded by the Theme C standard.")
add("QUEUED", C, "Record the representative question as UNKNOWN: whether anyone besides the artist (gallery, agent, family) is an approver for this site",
    "CLA-010's review flow needs an approver; the record names none. Acceptance: the UNKNOWN stands in the open-questions register until the client names approvers; no CLX item routes approvals to an assumed person.")
add("QUEUED", C, "Close the identity theme with a ternary summary: artist identity, credit name and approver each proven, claimed or unknown with sources",
    "Acceptance: the summary cites the intake register and Theme C records; any field still UNKNOWN is carried into the launch gate (Theme I) as a blocking input, named, not worked around.")

# ---- Theme D: Client-input chain, prep only — CLA-002/004/005/008 inputs (24) ----
D = OWN_M
add("SPECIFIED", D, "Define the client-input pack format: one question per item, the UNKNOWN it resolves, and the artifact the answer unlocks",
    "Client contact belongs to main chat; this theme prepares, it never sends. Acceptance: the format is stated once; every Theme D pack item names its question, its UNKNOWN and its unlocked artifact; zero packs contain more than one question.")
add("QUEUED", D, "Prepare the credit-name question pack (CLA-002): how the artist wishes to be credited, spelled exactly",
    "CLA-002: 'Confirm how the artist wishes to be credited and the name of the site.' Acceptance: the pack states the working name 'Cleo Iris Art' as unconfirmed, asks for the exact credit spelling, and names the unlocked artifacts (site title, footer credit, caption bylines).")
add("QUEUED", D, "Prepare the site-name question pack (CLA-002): the site's public name and any short form or monogram the artist uses",
    "Acceptance: the pack asks for the public name and short forms as separate fields, records that no domain or URL exists yet, and names the unlocked artifacts (domain shortlist in Theme I, wordmark treatment in Theme H).")
add("QUEUED", D, "Prepare the primary-goal question pack (CLA-004): portfolio, inquiries, commissions or sales — one primary, ranked",
    "CLA-004 lists the four candidate goals; the site's hierarchy (CLA-006) and commerce scope depend on the ranking. Acceptance: the pack asks for one primary goal plus a ranking of the rest, and names the unlocked artifacts (Theme H hierarchy decision, Theme J flow scope, any commerce gate).")
add("QUEUED", D, "Prepare the commissions question pack: whether commissions are offered, and if so the intake details the artist wants collected",
    "Only asked if CLA-004's answer includes commissions. Acceptance: the pack is marked conditional on the goal answer; it asks for subject/size/budget/timeline fields the artist wants, and names the unlocked artifact (Theme J commission intake form spec).")
add("QUEUED", D, "Prepare the sales question pack: whether any work is for sale, and who handles payment and shipping if so",
    "Only asked if CLA-004's answer includes sales. Acceptance: the pack is marked conditional; it asks for the payment handler and shipping responsibility as facts to supply, and names the unlocked artifacts (commerce gate in Theme I, per-work sale fields in Theme E). No prices are suggested by the pack.")
add("QUEUED", D, "Prepare the image-crop preference pack (CLA-005): whether artworks may be cropped for layout, and where cropping is forbidden",
    "CLA-005: 'Establish image-crop, resolution and colour preferences with the artist or approved brief.' Acceptance: the pack asks per-context (thumbnail, banner, detail view) rather than globally, and names the unlocked artifact (Theme E derivative rules).")
add("QUEUED", D, "Prepare the resolution preference pack (CLA-005): the maximum display resolution the artist approves for public derivatives",
    "Resolution is both a quality and a rights question (high-res files enable copying). Acceptance: the pack asks for the approved maximum per context and names the unlocked artifacts (Theme E derivative spec, Theme F protection settings).")
add("QUEUED", D, "Prepare the colour preference pack (CLA-005): colour-accuracy expectations and any reference the artist judges colour against",
    "Acceptance: the pack asks what the artist compares against (original, a specific screen, a printed proof) and names the unlocked artifacts (Theme E colour pipeline, Theme K colour checks).")
add("QUEUED", D, "Prepare the references pack (CLA-006 input): the sites or images the artist wants the design to feel like, supplied by the artist",
    "CLA-006 designs 'using the artist's references'; none are recovered. Acceptance: the pack asks for references as links or files to supply, and names the unlocked artifact (Theme H hierarchy design). No reference is invented or substituted by the pack.")
add("QUEUED", D, "Prepare the biography pack: the artist statement or bio text, supplied verbatim by the artist",
    "No bio exists in the record and none may be drafted from corpus material (Theme C privacy rule). Acceptance: the pack asks for supplied text or an explicit 'no bio page' answer, and names the unlocked artifact (About page content freeze in Theme G).")
add("QUEUED", D, "Prepare the artwork-metadata pack (CLA-003/007 input): for each work — title, year, medium, dimensions, only as the artist supplies them",
    "CLA-003 records author, title, year and rights 'only where supplied'. Acceptance: the pack is a per-work field sheet with an explicit 'leave blank rather than guess' instruction, and names the unlocked artifacts (Theme E register, Theme G captions).")
add("QUEUED", D, "Prepare the contact-recipient pack (CLA-008 input): the actual recipient of inquiries — address, form destination or platform",
    "CLA-008: 'Specify the contact or inquiry flow and its actual recipient before implementing it.' Acceptance: the pack asks for the recipient as a concrete destination, and names the unlocked artifact (Theme J flow spec). No recipient is assumed from correspondence history.")
add("QUEUED", D, "Prepare the social-links pack: the artist's existing public profiles to link, supplied as URLs by the artist",
    "Acceptance: the pack asks for URLs as supplied text; profiles discovered by search are listed as candidates to confirm, never linked on discovery alone; unlocked artifact is the footer/contact link set in Theme I.")
add("QUEUED", D, "Prepare the domain pack: whether the artist already owns a domain, and registrar access if so",
    "No domain is recorded. Acceptance: the pack asks owned-domain first, then preference among shortlist candidates; names the unlocked artifacts (Theme I DNS chain). The pack contains no purchase action — spend is Zack-gated separately.")
add("QUEUED", D, "Prepare the timeline pack: any date the artist is aiming at (show, fair, launch) and what drives it",
    "No date exists in the record. Acceptance: the pack asks for a date plus its driver, or an explicit 'no deadline'; names the unlocked artifact (programme scheduling by main chat). No date is proposed by the pack.")
add("QUEUED", D, "Prepare the approver pack: who reviews the private preview and whose approval authorizes launch",
    "Resolves Theme C's representative UNKNOWN. Acceptance: the pack asks for named approvers and the approval scope; names the unlocked artifacts (Theme L review flow, Theme I launch gate).")
add("QUEUED", D, "Prepare the takedown-and-changes pack: how the artist wants future changes, removals and corrections handled after launch",
    "Acceptance: the pack asks for the change channel and removal expectations; names the unlocked artifacts (Theme F rights record, handover pack in Theme M).")
add("QUEUED", D, "Compile the open-questions register consolidating every Theme D pack and every UNKNOWN from Themes A–C",
    "CLA-010 requires the preview to carry 'open questions' explicitly. Acceptance: the register lists each question with its pack id, its UNKNOWN and its blocking scope; the register is the single list main chat works from.")
add("QUEUED", D, "Record the input-freeze rule: design and build items unlock only against answered packs filed in the intake register",
    "Acceptance: the rule names the pack-to-theme unlock map (goal→H/J, preferences→E, metadata→E/G, recipient→J, approver→L/I); Themes H–M cite it in their gate lines.")
add("QUEUED", D, "Prepare the existing-accounts pack: logins or admin access the artist already holds for any prior site, domain or platform",
    "Only relevant if Theme B proves a prior website. Acceptance: the pack is marked conditional on that verdict; it asks for access by name of service only — no credential is requested or stored by any CLX item.")
add("QUEUED", D, "Prepare the language-and-spelling pack: the artist's preferred spelling conventions for captions and page text",
    "Caption truth (Theme G) needs the artist's own spellings for titles and terms. Acceptance: the pack asks for conventions and example spellings; names the unlocked artifact (Theme G caption style record).")
add("QUEUED", D, "Audit the Theme D packs for leading questions, assumed facts and invented options",
    "Acceptance: the audit reads every pack and reports 0 questions that presuppose an unverified fact (a venue, a date, a price, a medium, an existing site); violations are rewritten before the pack set is filed.")
add("QUEUED", D, "File the complete client-input pack set as one indexed bundle for main chat with per-pack unlock maps",
    "Acceptance: the bundle index lists all packs, their CLA sources and their unlock maps; main chat can send any single pack without reading the rest; the bundle states on its face that sending belongs to main chat.")

# ---- Theme E: Artwork intake pipeline — CLA-003 decomposed (24) ----
E = OWN_F
add("SPECIFIED", E, "Define the artwork register schema: one row per work with author, title, year, medium, dimensions, rights and source-file hash — fields empty unless supplied",
    "CLA-003: record author, title, year and rights 'only where supplied'. Acceptance: the schema names every field and its supplied-only rule; a field with no supplied value stays empty and renders as unknown downstream (Themes G/H), never backfilled by inference.")
add("QUEUED", E, "Build the intake drop procedure: supplied files land in a quarantined intake folder, hashed before anything opens them",
    "Gate: runs when files actually arrive via the intake register; no files exist today. Acceptance: the procedure states hash-on-arrival (sha256), original filenames preserved, and no rename/convert step before hashing; a drill with fixture files proves the order.")
add("QUEUED", E, "Hash every supplied original file with sha256 into the artwork register's provenance column",
    "Acceptance: each register row's hash matches a fresh re-hash of the stored original; mismatches count is 0 or the mismatching files are quarantined and reported.")
add("QUEUED", E, "Census the supplied originals by format, dimensions and colour profile into an intake census table",
    "Acceptance: the census counts files per format (as supplied — no format is assumed), lists pixel dimensions per file, and names embedded colour profiles or their absence per file.")
add("QUEUED", E, "Register each supplied work as its own artwork-register row keyed to its original file's hash",
    "Acceptance: register rows and hashed originals reconcile 1:1; a work supplied as multiple files (detail shots, verso) is one row with all hashes listed, per the artist's grouping where supplied, else flagged as a Theme D question.")
add("QUEUED", E, "Record per-work supplied metadata exactly as supplied, with a transcription check against the source",
    "Source: the Theme D artwork-metadata pack answers or file-embedded data the artist confirms. Acceptance: a second pass compares every register field to its source; transcription differences count is 0 or corrected with the correction logged.")
add("QUEUED", E, "Flag every register field that remains unsupplied into a per-work gap list feeding the open-questions register",
    "Acceptance: the gap list counts missing fields per work; Themes G and H consume the list; no gap is closed by inference — only by a supplied answer filed in the intake register.")
add("QUEUED", E, "Specify the derivative set per work: thumbnail, gallery view and detail view, each with dimensions set by the approved resolution preference",
    "Gate: the CLA-005 resolution pack answer. Acceptance: the spec names the three derivative classes, their sizing rules relative to the approved maximum, and the no-upscale rule for small originals.")
add("SPECIFIED", E, "Define the derivative-generation rule: derivatives are generated from hashed originals by a scripted pipeline, never hand-edited copies",
    "Acceptance: the rule states the pipeline regenerates all derivatives from originals on demand; a hand-altered derivative found in the build is a defect; the rule is cited by the Theme I build items.")
add("QUEUED", E, "Build the derivative pipeline script with per-file output manifest (source hash, derivative class, output hash, dimensions)",
    "Acceptance: a fixture run over sample images produces a manifest whose source hashes match the fixture originals and whose output dimensions match the derivative spec; reruns are byte-identical.")
add("QUEUED", E, "Run the derivative pipeline over the full supplied set and reconcile the manifest against the artwork register",
    "Gate: intake complete. Acceptance: manifest rows = register works × derivative classes, with exceptions (small originals, unsupported formats) listed by name, not silently skipped.")
add("QUEUED", E, "Verify derivative colour against originals with a sampled delta check under the artist's colour preference",
    "Gate: the CLA-005 colour pack answer names the comparison basis. Acceptance: the check samples a stated number of works, reports per-work deltas, and flags any derivative whose shift exceeds the caller-supplied threshold in the preference record.")
add("QUEUED", E, "Verify the crop rule per derivative class against the artist's crop preferences, including a forbidden-crop test case",
    "Gate: the CLA-005 crop pack answer. Acceptance: the test set includes a work the artist marked no-crop; its derivatives show the full frame; violations count is 0.")
add("QUEUED", E, "Strip location and device metadata from public derivatives while preserving it in the stored originals",
    "Originals stay byte-identical (hashes prove it); public derivatives carry no EXIF GPS or device fields. Acceptance: a metadata scan of the derivative set reports 0 location/device fields; originals' hashes are unchanged after the run.")
add("QUEUED", E, "Record the file-naming convention for derivatives: register id plus derivative class, with the original filename kept in the register only",
    "Public filenames should not leak supplied filenames, which may contain personal or location terms. Acceptance: the convention is stated; a scan of derivative names against original filenames shows 0 verbatim leaks.")
add("QUEUED", E, "Build the broken-intake drill: corrupt, duplicate and unsupported files arrive and are quarantined with reasons",
    "Acceptance: the drill feeds one corrupt file, one byte-duplicate and one unsupported format; each lands in quarantine with the correct reason code and none enters the register.")
add("QUEUED", E, "Reconcile the intake counts: supplied files, registered works, quarantined files and duplicates sum exactly",
    "Acceptance: the arithmetic is stated in one table (supplied = registered originals + quarantined + duplicates) and re-run at intake close; a nonzero remainder blocks Theme H.")
add("QUEUED", E, "Preserve the originals set as-found: a read-only master copy plus a Drive backup copy with matching hash manifests",
    "Preserve-first is the estate rule for client material. Acceptance: both copies' manifests match the register hashes exactly; the master copy's permissions are read-only for the build.")
add("QUEUED", E, "Specify the late-arrival procedure: works supplied after the first build join the register and pipeline without renumbering existing works",
    "Acceptance: the procedure states id assignment, derivative generation and caption flow for late works; a drill adds one fixture work post-build and shows existing register rows unchanged.")
add("QUEUED", E, "Record the no-file state verdict if Theme B and client input both close with zero artwork supplied",
    "Acceptance: the verdict states the site build remains gated, lists what was searched and asked, and converts Themes H–L to their no-content branches (structure-only preview) — it never manufactures placeholder artwork.")
add("QUEUED", E, "Audit the intake pipeline for silent alteration: any step that changes original bytes is a defect",
    "Acceptance: the audit re-hashes originals after a full pipeline run and reports 0 changed hashes; the audit covers resize, rename, metadata and copy steps individually.")
add("QUEUED", E, "Prepare the per-work sale-status field, empty unless the artist supplies it through the sales pack",
    "Only relevant if CLA-004's goal answer includes sales. Acceptance: the field exists in the schema with its supplied-only rule; the register ships with the field empty for 100% of works until supplied answers land.")
add("QUEUED", E, "Prepare the per-work availability field for commissions and exhibitions, empty unless supplied",
    "Acceptance: same supplied-only discipline as the sale-status field; the field's consumer (Theme G captions) renders empty as absent, not as a claim.")
add("QUEUED", E, "Close the intake theme with a completeness report: register coverage, gap totals and pipeline verification results",
    "Acceptance: the report states works registered, fields supplied vs gap counts per field, derivative reconciliation and the colour/crop/metadata check results; Theme H consumes it as its input receipt.")

# ---- Theme F: Rights & permissions gates (14) ----
F = OWN_M
add("SPECIFIED", F, "Define the permission record: the written client permission naming what may be shown, where, and the credit line to use",
    "The WO page states permissions are not recovered; CLA-003 records rights 'only where supplied'. Acceptance: the record template names the fields (works covered, contexts, credit line, duration, revocation path); an empty template is the current state and is filed as such.")
add("QUEUED", F, "Record the publication bar: no artwork image becomes publicly reachable before its register row carries a permission reference",
    "Acceptance: the bar is implemented as a build check (Theme I): the site build fails if a public derivative's register row lacks a permission reference; a fixture run with an unpermissioned work proves the failure.")
add("QUEUED", F, "Build the missing-permission hold log: every work held back, its missing field and the pack that resolves it",
    "Acceptance: the log is generated from the register's gap list; each held work names the resolving Theme D pack; the log empties only by supplied answers, never by edits to the log itself.")
add("QUEUED", F, "Specify the credit-line rendering rule: the artist's confirmed credit appears exactly as supplied on every page showing their work",
    "Gate: the CLA-002 credit pack answer. Acceptance: the rule names the placements (gallery, work page, footer, preview) and the exact-string comparison the Theme K check performs.")
add("QUEUED", F, "Record the reproduction-scope question set for the permission record: download, sharing previews, social crops, press use",
    "Each scope is a separate permission, not a bundle assumption. Acceptance: the set lists the scopes as individual yes/no fields in the permission template; the build's features map to scopes (Theme I checks the map).")
add("QUEUED", F, "Specify the watermark and right-click-protection position as a decision record with the artist's answer, not a default",
    "Such measures are caller-supplied policy (estate rule: no baked defaults). Acceptance: the record holds the question, the options stated neutrally, and the artist's answer once supplied; until then the build implements neither.")
add("QUEUED", F, "Prepare the revocation procedure: how a work or the whole site comes down if the artist withdraws permission",
    "Acceptance: the procedure names the trigger (artist's word via main chat), the steps (site takedown or per-work removal, derivative purge, backup handling) and a drill on the preview stack proves per-work removal works.")
add("QUEUED", F, "Record the third-party content rule: no third-party image, font or text ships without its own licence note in the register",
    "Artist references (CLA-006 inputs) are design input, not shippable assets. Acceptance: the rule is stated; the Theme I asset audit checks every shipped asset for a licence note and reports violations by name.")
add("QUEUED", F, "Audit the preview stack for permission leakage: unpermissioned works must not appear in previews, thumbnails or social cards",
    "Acceptance: the audit enumerates every surface a derivative can reach (pages, indexes, feeds, cards) and probes each with an unpermissioned fixture work; appearances count is 0.")
add("QUEUED", F, "Specify the inquiry-data handling rule: inquiry messages are the artist's data, forwarded to the named recipient, retained nowhere else",
    "Gate: CLA-008 recipient answer (Theme J). Acceptance: the rule names retention (none beyond delivery logs), access (the recipient only) and the deletion path; the Theme J implementation is checked against it.")
add("QUEUED", F, "Record the estate-side access list: which Muse processes and accounts can read the intake originals, and why",
    "Client originals are private material. Acceptance: the list names each accessor and purpose; the intake folder permissions are set to match; a permissions listing is filed as evidence.")
add("QUEUED", F, "Prepare the rights summary for the client record: permissions held, scopes granted and holds outstanding, in plain language",
    "Acceptance: the summary is generated from the permission record and hold log (not hand-written), states counts, and is the document main chat can share with the artist for confirmation.")
add("QUEUED", F, "Verify the signed-manifest discipline for client material: intake and permission records are hash-manifested at every state change",
    "Acceptance: each state change appends a manifest entry (register hash, permission-record hash, date); a replay of the manifests reproduces the current state hashes exactly.")
add("QUEUED", F, "Close the rights theme with a gate certificate: permission coverage per work and the launch-blocking holds, signed into the programme record",
    "Acceptance: the certificate states permissioned works / total works and names every hold; Theme I's launch gate consumes the certificate and cannot pass with unnamed holds.")

# ---- Theme G: Content, captions & alt text — CLA-007 decomposed (16) ----
G = OWN_F
add("SPECIFIED", G, "Define the caption standard: a caption shows only register fields that are supplied; missing fields render as absent, never as guessed text",
    "CLA-007: 'Verify captions and alt text with available source information; mark unknown details.' Acceptance: the standard lists the caption field order, the absent-render rule and the unknown-marking convention; Themes H and K consume it verbatim.")
add("QUEUED", G, "Generate the caption set from the artwork register by template and diff it against the register field-by-field",
    "Acceptance: the diff covers 100% of registered works; every caption string traces to register fields; differences count is 0 or each is a named defect.")
add("QUEUED", G, "Mark every caption whose work has unsupplied fields with the unknown marker from the caption standard",
    "Acceptance: a scan finds the marker on exactly the works whose gap list (Theme E) is non-empty — no more, no fewer.")
add("QUEUED", G, "Draft alt text for each work from its supplied fields only, in a per-work alt register",
    "Alt text describes what is supplied (title, medium, dimensions, artist's own description where supplied) — it does not invent visual description. Acceptance: each alt entry cites its source fields; entries for works with no supplied description say so and use the standard's minimal form.")
add("QUEUED", G, "Verify every alt text against its source fields with a second-pass read, logging any unsupported word",
    "Acceptance: the pass covers 100% of alt entries; unsupported content words are listed per entry and removed or escalated to the artist via the open-questions register.")
add("QUEUED", G, "Record the artist-description intake path: descriptions the artist supplies later replace minimal alt text through the register, not by page edits",
    "Acceptance: the path is stated (pack answer → intake register → register field → regenerated alt set) and a drill with one fixture description shows the regeneration.")
add("QUEUED", G, "Compile the site text inventory: every non-caption string the site will show, each tagged supplied, structural or placeholder",
    "Structural text = navigation and functional labels; everything else needs a supplied source or stays placeholder. Acceptance: the inventory covers all pages in the Theme H hierarchy; placeholder items are counted and named.")
add("QUEUED", G, "Freeze the About page content from the supplied biography pack answer, or record the no-bio branch",
    "Gate: Theme D biography pack. Acceptance: the freeze cites the supplied text's register row verbatim, or the no-bio branch is recorded and the About page is cut from the hierarchy with the cut logged.")
add("QUEUED", G, "Freeze the contact page text from the CLA-008 specification: what an inquiry is for, set by the goal and recipient answers",
    "Gate: Theme D goal + recipient packs. Acceptance: the frozen text states the inquiry purpose in the artist's terms as supplied; no response-time, price or availability promise appears unless supplied.")
add("QUEUED", G, "Freeze the commissions page text from the commissions pack answer, or record the not-offered branch",
    "Gate: Theme D commissions pack (conditional on the goal answer). Acceptance: same supplied-only discipline; the not-offered branch removes the page and its navigation entry, logged.")
add("QUEUED", G, "Apply the artist's spelling conventions from the language pack to all frozen text with a conformance pass",
    "Gate: Theme D language pack. Acceptance: the pass lists each convention and its occurrences checked; deviations count is 0 or corrected with the corrections logged.")
add("QUEUED", G, "Audit all frozen text for facts without a register source (dates, places, prices, claims about the work)",
    "Acceptance: the audit extracts every factual assertion from the frozen set and maps it to a register row; unmapped assertions count is 0 or each is struck and logged.")
add("QUEUED", G, "Record the text-freeze receipt: hashes of every frozen page text, the register state they were frozen from",
    "Acceptance: the receipt's hashes match a fresh hash of the frozen files; any post-freeze text change requires a new freeze receipt (Theme I build consumes receipts, not drafts).")
add("QUEUED", G, "Prepare the caption-change procedure for post-launch corrections: register first, regenerate, redeploy, with the old caption archived",
    "Acceptance: the procedure is stated and drilled on the preview stack; the archive keeps superseded captions with dates (archive-don't-delete).")
add("QUEUED", G, "Verify caption and alt coverage at build time: every public work page carries its register caption and alt, checked by crawl",
    "Acceptance: the crawl covers 100% of public work pages; missing or stale caption/alt count is 0; the check is wired into the Theme I build gate.")
add("QUEUED", G, "Close the content theme with a truth certificate: frozen texts, their sources and the unsupported-assertion audit result",
    "Acceptance: the certificate names every frozen text, its source rows and the audit counts; Theme L's preview is built only from certified content.")

# ---- Theme H: Design chain — CLA-006 decomposed (14) ----
H = OWN_F
add("SPECIFIED", H, "Define the design brief skeleton: quiet, artwork-first hierarchy with slots for the artist's references, goal ranking and content freeze receipts",
    "CLA-006: 'Design a quiet artwork-first page hierarchy using the artist's references.' Acceptance: the skeleton names its input slots and the gate rule — a slot filled by anything but its named input (references pack, goal answer, freeze receipts) is a defect.")
add("QUEUED", H, "Record the hierarchy decision procedure: page set and order derived from the primary-goal answer, with the derivation written down",
    "Gate: CLA-004 goal pack. Acceptance: the procedure states how each candidate goal (portfolio / inquiries / commissions / sales) orders the same page set differently; the chosen derivation is filed once the answer lands.")
add("QUEUED", H, "Design the page hierarchy document: pages, order, and what each page must make easiest, from the goal derivation",
    "Gate: hierarchy decision procedure + goal answer. Acceptance: the document lists every page with its primary action; pages whose content is not frozen (Theme G) are marked structure-only.")
add("QUEUED", H, "Design the gallery layout rules: artwork leads, chrome recedes — spacing, caption placement and navigation weight stated as measurable rules",
    "Acceptance: the rules are stated measurably (e.g. artwork area vs chrome area per viewport class, caption proximity) so Theme K can test them; no aesthetic claim without a checkable form enters the document.")
add("QUEUED", H, "Design the work-detail layout: full-frame derivative, caption block, and prev/next traversal that never crops",
    "Gate: Theme E derivative + crop rules. Acceptance: the layout spec names the derivative class used, the caption source (Theme G standard) and the traversal order (register order or artist-supplied order where supplied).")
add("QUEUED", H, "Design the home page's role from the goal derivation: the single thing it must do, and what it must not carry",
    "Acceptance: the spec states the home page's one job per the goal answer and an explicit exclusion list (no unpermissioned hero image, no unsupplied claims); Theme K tests the exclusions.")
add("QUEUED", H, "Specify the typography and colour system as parameters the artist's references set, with estate-default fallbacks labelled as fallbacks",
    "No brand fact exists to draw from; fallbacks are structural, not claims. Acceptance: the spec marks every value as reference-derived or fallback; fallback values are the quiet, neutral set and are listed for artist replacement via the references pack.")
add("QUEUED", H, "Design the mobile hierarchy variant: same order, single column, tap targets and caption flow for phone viewing",
    "CLA-009 tests phone viewing; the design must exist first. Acceptance: the variant spec covers every page in the hierarchy with per-page phone layout notes.")
add("QUEUED", H, "Design the empty-state set: gallery with one work, gallery with zero works, work with no supplied fields, contact with no recipient yet",
    "These states are the project's actual near-term states. Acceptance: each empty state is specified to render honestly (structure visible, unknowns marked) — none shows placeholder artwork or invented text.")
add("QUEUED", H, "Design the preview-only banner and no-index treatment so the private preview can never be mistaken for a launch",
    "CLA-010's preview is private and reviewable. Acceptance: the spec names the banner text (structural, factual), the no-index directives and the access control the Theme L build implements.")
add("QUEUED", H, "Reconcile the design against the artist's supplied references once they land, with a deviation log",
    "Gate: references pack answers. Acceptance: each reference is listed with what was taken from it and what was not; deviations are the artist's to approve at preview review (Theme L).")
add("QUEUED", H, "Record the design freeze: hierarchy, layouts and system parameters hashed and filed as the build's input",
    "Acceptance: the freeze receipt's hashes match the filed design documents; Theme I builds from the freeze, and design changes after freeze require a new receipt.")
add("QUEUED", H, "Audit the design documents for invented brand facts (colours claimed as the artist's, logos, taglines, imagery)",
    "Acceptance: the audit reports 0 invented brand facts; anything reference-derived cites its register row; fallback values are labelled per the typography/colour spec.")
add("QUEUED", H, "Close the design theme with a readiness verdict: which pages are buildable now (structure-only) and which wait on content",
    "Acceptance: the verdict lists pages in both classes with the blocking input named for each waiting page; Theme I consumes the verdict as its build order.")

# ---- Theme I: Build + launch chain, gated (26) ----
I = OWN_F
add("SPECIFIED", I, "Decide the site stack as a decision record: static-first, estate-standard tooling, chosen against the frozen hierarchy's needs",
    "No stack is recorded for this project. Acceptance: the record names the candidates considered, the choice and the reason tied to the hierarchy (artwork pages, derivatives, inquiry flow); the record is SPECIFIED until main chat confirms, and no build item precedes it.")
add("QUEUED", I, "Scaffold the site repository from the stack decision with the artwork register and derivative manifest as build inputs",
    "Gate: stack decision + Theme H readiness verdict. Acceptance: the scaffold builds an empty-structure site (empty states per Theme H) from fixture register data; the repo's first commit is the as-scaffolded state.")
add("QUEUED", I, "Implement the register-driven page generation: pages exist because register rows exist, never hand-authored per work",
    "Acceptance: adding a fixture register row and rebuilding adds exactly one work page with its generated caption; removing the row removes the page; hand-authored work pages count is 0.")
add("QUEUED", I, "Implement the permission build check: the build fails when a public page would include a work without a permission reference",
    "Implements Theme F's publication bar. Acceptance: the fixture run with one unpermissioned work fails the build and names the work; the all-permissioned fixture passes.")
add("QUEUED", I, "Implement the content-freeze build check: pages render only texts carrying a Theme G freeze receipt hash",
    "Acceptance: a fixture page with an unfrozen text string fails the build and names the string; frozen texts pass; draft content cannot reach the preview.")
add("QUEUED", I, "Implement the derivative wiring: pages reference pipeline derivatives by manifest id, with originals never web-reachable",
    "Acceptance: a crawl of the built site finds 0 URLs resolving to original files; every image URL maps to a manifest entry with matching output hash.")
add("QUEUED", I, "Implement the gallery page from the hierarchy freeze with register-order traversal",
    "Gate: Theme H freeze + Theme G certificate. Acceptance: the built gallery's work order matches the register order (or artist-supplied order where supplied) and its captions match the generated caption set exactly.")
add("QUEUED", I, "Implement the work-detail pages with full-frame derivatives and keyboard traversal",
    "Acceptance: every registered work has a detail page; the no-crop rule holds per Theme E verification; keyboard traversal reaches every work (Theme K re-tests on the real build).")
add("QUEUED", I, "Implement the About page from the frozen biography or the recorded no-bio cut",
    "Acceptance: the page renders the frozen text byte-identical, or the page and its navigation entry are absent per the no-bio branch — no third state ships.")
add("QUEUED", I, "Implement the contact page shell that hosts the Theme J inquiry flow without inventing its destination",
    "Gate: Theme J flow spec for behaviour; the shell itself is structure. Acceptance: with no recipient configured, the page renders the recorded not-yet-available state and accepts no submissions.")
add("QUEUED", I, "Implement the site chrome: navigation from the hierarchy freeze, footer with the confirmed credit line, no other footer claims",
    "Gate: CLA-002 credit answer for the credit line. Acceptance: the footer credit matches the supplied string byte-for-byte once supplied; before that, the preview build carries the working-name credit marked unconfirmed.")
add("QUEUED", I, "Implement the 404 and error pages in the site's quiet system with a route back to the gallery",
    "Acceptance: unknown URLs return the 404 page with the correct status; the page carries no content claims, only navigation.")
add("QUEUED", I, "Build the full site from clean inputs and record the build receipt: register hash, manifest hash, freeze hashes, output hash set",
    "Acceptance: the receipt's input hashes match the filed registers/freezes; a clean rebuild reproduces the output hash set exactly (deterministic build).")
add("QUEUED", I, "Run the shipped-asset licence audit over the built site: every asset carries a register or licence note",
    "Implements Theme F's third-party rule. Acceptance: the audit lists every shipped asset with its note; violations count is 0 or each is removed and the build re-run.")
add("QUEUED", I, "Prepare the hosting decision record: host candidates, cost stated per candidate, and the sovereign-tenant note that the artist can own the deployment",
    "Estate self-host doctrine: user instances are sovereign; the artist should be able to own their site. Acceptance: the record names candidates with costs as researched figures (dated), and states the handover path (Theme M); no account is created by this item.")
add("QUEUED", I, "Prepare the domain shortlist procedure: candidates generated from the confirmed site name only, availability probed, none purchased",
    "Gate: CLA-002 site-name answer. Spend gate: any purchase is Zack's explicit per-task say-so, outside this item. Acceptance: the shortlist cites the confirmed name, each candidate's probe result and date; purchases recorded is 0.")
add("QUEUED", I, "Specify the DNS and TLS setup chain for the chosen domain and host, as a runbook executed only at launch",
    "Acceptance: the runbook names each record to create and the TLS steps in order, with the launch gate (below) as its precondition; the runbook itself changes no DNS.")
add("SPECIFIED", I, "Define the launch gate: permissions certificate clean, content truth certificate filed, identity summary closed or its UNKNOWNs accepted by the artist, preview approved by named approvers",
    "Consumes Theme F's gate certificate, Theme G's truth certificate, Theme C's summary and Theme L's approval record. Acceptance: the gate lists the four inputs with their states; launch items below cannot start while any input is missing or unnamed.")
add("QUEUED", I, "Execute the pre-launch crawl: every public URL probed for status, caption presence, permission coverage and original-file leakage",
    "Gate: launch gate inputs filed. Acceptance: the crawl covers 100% of public URLs; failures in any of the four checks block launch and are listed by URL.")
add("QUEUED", I, "Execute the launch: DNS, TLS and deployment per the runbook, with the launch receipt filed",
    "Gate: launch gate passed + preview approval (Theme L). This is the only CLX item that deploys, and only on main chat's go. Acceptance: the receipt records the domain, host, build receipt hash and gate certificate ids; post-launch probes return the built hash set.")
add("QUEUED", I, "Run the post-launch verification battery: live probes of every page, the inquiry flow test to the named recipient, and the credit-line check",
    "Acceptance: live results match the pre-launch crawl; the inquiry test delivers to the named recipient only; the credit line matches the supplied string byte-for-byte.")
add("QUEUED", I, "Prepare the rollback snapshot and restore drill for the launched site: host-level snapshot, restore timed on a scratch target",
    "Acceptance: the drill restores the snapshot to a scratch target and the restored hash set matches the launch receipt; the drill never touches the live site.")
add("QUEUED", I, "Record the analytics position as a decision record: no analytics, or the artist-approved tool only, with data ownership stated",
    "Privacy-first default is a question, not a setting: the record asks. Acceptance: the record holds the artist's answer once supplied; until then the build ships no analytics or third-party trackers (verified by the asset audit).")
add("QUEUED", I, "Verify the launched site's no-index remnants are removed: preview banner gone, indexing directives set per the artist's visibility answer",
    "Acceptance: live probes show the banner absent and directives matching the recorded answer; the preview stack remains separately no-indexed.")
add("QUEUED", I, "File the launch evidence register: gate certificates, build receipt, crawl results, launch receipt and post-launch battery in one index",
    "Acceptance: the register indexes every artifact by hash; a reader can replay the launch decision from the register alone.")
add("QUEUED", I, "Close the build theme with a state report: what is live, what remains structure-only, and which gates never opened",
    "Acceptance: the report is ternary per page and per gate; a gate that never opened is reported as such — the theme does not report a launch that did not happen.")

# ---- Theme J: Contact/inquiry flow build side — CLA-008 (10) ----
J = OWN_F
add("SPECIFIED", J, "Specify the inquiry flow from the CLA-008 inputs: fields, destination and failure behaviour, written only after the recipient is named",
    "CLA-008 bars implementation before the recipient is specified. Acceptance: the spec names the recipient (from the Theme D recipient pack), the fields (minimum necessary), and the failure behaviour; the spec's date is after the recipient answer's register date.")
add("QUEUED", J, "Decide form-versus-direct-link as a decision record driven by the recipient answer and spam exposure",
    "Acceptance: the record states both options' handling of the artist's address exposure; the artist's preference, where supplied, decides; no email address is published by default.")
add("QUEUED", J, "Implement the inquiry form with the specified fields and no optional data collection",
    "Gate: flow spec. Acceptance: the form's fields match the spec 1:1; a field not in the spec cannot ship; submissions in the test harness reach only the test destination.")
add("QUEUED", J, "Implement the delivery path to the named recipient with a delivery log that stores no message bodies",
    "Implements Theme F's inquiry-data rule. Acceptance: the log records timestamp, delivery status and destination id only; a body-storage scan of the delivery store returns 0 message bodies.")
add("QUEUED", J, "Implement the sender confirmation state: the sender sees that the inquiry was sent, with no promise of reply time",
    "Acceptance: the confirmation text is structural (no supplied-fact claims); a reply-time promise appears only if the artist supplied one through the content freeze.")
add("QUEUED", J, "Implement the failure path: undeliverable inquiries surface an error to the sender and an alert in the delivery log, never a silent drop",
    "Acceptance: the drill forces a delivery failure; the sender sees the error state and the log records the failure; silent drops count is 0.")
add("QUEUED", J, "Implement spam resistance proportionate to a static artist site: honeypot or challenge step, chosen in the flow spec",
    "Acceptance: the chosen measure is the one the spec names; a bot-fixture submission is rejected in the drill; no third-party tracker is introduced by the measure.")
add("QUEUED", J, "Implement the commission intake variant if the goal answer includes commissions, with the artist's requested fields",
    "Gate: Theme D commissions pack. Acceptance: the variant's fields match the pack's field list 1:1; without the pack answer the variant does not exist in the build.")
add("QUEUED", J, "Test the inquiry flow end-to-end to a test destination, then re-point to the named recipient as a separate verified step",
    "Acceptance: the test log shows delivery to the test destination; the re-point is a config change with its own probe (one test inquiry to the real recipient, sent only with main chat's go as it contacts the artist).")
add("QUEUED", J, "Close the flow theme with a handling certificate: recipient, fields, retention and failure behaviour as built vs as specified",
    "Acceptance: the certificate diffs built vs spec line by line; differences count is 0 or each is a named defect with a fix item.")

# ---- Theme K: Test chain — CLA-009 decomposed (14) ----
K = OWN_F
add("SPECIFIED", K, "Define the CLA-009 test battery: phone, keyboard and slow-connection suites with pass evidence recorded per suite, thresholds caller-supplied",
    "CLA-009: 'Test artwork viewing on phone, keyboard and slow connection.' Estate rule: thresholds are caller-supplied knobs, no baked defaults. Acceptance: the battery names the three suites, the evidence each produces and where thresholds come from; a suite run without recorded thresholds reports measurements, not verdicts.")
add("QUEUED", K, "Run the phone-viewing suite: every page class at phone viewport sizes, artwork legibility and caption flow recorded",
    "Acceptance: the run covers gallery, work-detail, about and contact at the stated viewport set; per-page results are filed with screenshots or measurements, not summaries.")
add("QUEUED", K, "Run the keyboard suite: full traversal of gallery and work pages, focus visibility and traversal order logged",
    "Acceptance: every interactive element is reachable in a sensible order; focus is visible on every stop; failures are listed by page and element.")
add("QUEUED", K, "Run the slow-connection suite: artwork pages under a throttled profile, progressive rendering and layout stability measured",
    "Acceptance: the profile is named (rate/latency as caller-supplied values); per-page timings and shift measurements are filed; derivatives' weight table from Theme E is cited.")
add("QUEUED", K, "Run the screen-reader pass over captions and alt text: the generated set read in page order, gaps logged",
    "Consumes Theme G's alt register. Acceptance: every work page is visited; alt gaps or order problems are listed per work; fixes route through the register, not page edits.")
add("QUEUED", K, "Run the colour-fidelity check on the real build: sampled derivatives rendered vs originals under the colour preference basis",
    "Gate: colour pack answer. Acceptance: sampled works and deltas are filed as in Theme E's check, repeated on the built pages (not just files); out-of-threshold works block the preview.")
add("QUEUED", K, "Run the no-crop verification on the real build: every derivative placement compared against its full-frame reference",
    "Acceptance: placements checked = 100% of work images; any placement cropping beyond the Theme E rules is a named defect with page and work id.")
add("QUEUED", K, "Run the credit-line check: the confirmed credit string compared byte-for-byte on every surface the rights rule names",
    "Gate: credit pack answer. Acceptance: surfaces checked are enumerated; mismatches count is 0; before the answer lands, this suite reports 'not runnable — input missing' rather than passing.")
add("QUEUED", K, "Run the unknown-marking check: pages for works with unsupplied fields show the standard's marker and no invented text",
    "Acceptance: the check enumerates such works from the gap list and inspects each page; invented-text findings count is 0 or each is struck via the content chain.")
add("QUEUED", K, "Run the link and route crawl: every internal link resolves, every route returns its page, no orphan pages",
    "Acceptance: the crawl covers 100% of routes and links; dead links and orphans are listed by URL; the crawl reruns clean before preview and launch.")
add("QUEUED", K, "Run the empty-state battery: the zero-work, one-work and no-recipient states render as designed",
    "Acceptance: each Theme H empty state is exercised on the build and compared to its spec; deviations are listed; no state shows placeholder artwork.")
add("QUEUED", K, "Run the permission-leak test on the built preview: unpermissioned fixture work absent from pages, indexes, feeds and cards",
    "Repeats Theme F's audit against the real build. Acceptance: surfaces probed are enumerated; appearances count is 0.")
add("QUEUED", K, "Compile the test evidence pack: every suite's results indexed by build receipt hash",
    "Acceptance: the pack binds results to the exact build tested; a rebuild invalidates the pack and the battery reruns — stale results are never carried forward silently.")
add("QUEUED", K, "Close the test theme with a readiness verdict for preview: suites passed, suites blocked on missing inputs, defects open",
    "Acceptance: the verdict is ternary per suite; a suite blocked on an input names the input (credit answer, colour basis, thresholds) instead of passing or failing.")

# ---- Theme L: Preview & review — CLA-010 decomposed (6) ----
L = OWN_F
add("SPECIFIED", L, "Define the private preview package: exact build, exact asset manifest, open-questions register attached, access limited to named approvers",
    "CLA-010: 'Present a reviewable private preview with exact assets and open questions.' Acceptance: the package definition names its four parts (build receipt, asset manifest, questions register, access list); a preview missing any part is not presentable.")
add("QUEUED", L, "Build the preview deployment from the certified build with banner and no-index treatment per the design spec",
    "Gate: Theme G certificate + Theme K preview verdict. Acceptance: the preview's build hash matches the certified build; banner and no-index verified by probe; access list enforced (unauthenticated probe is refused).")
add("QUEUED", L, "Generate the preview asset manifest: every asset in the preview with register id, hash and permission state",
    "Acceptance: manifest rows = preview assets exactly; any asset without a register row or with an unresolved permission state is excluded and its exclusion logged.")
add("QUEUED", L, "Prepare the review round procedure: comments land in a decision log keyed to pages and works, decisions recorded per item",
    "Acceptance: the log format keys every comment to a page/work and a disposition (accepted / declined / question); the artist's review happens through main chat — this item prepares the log, it does not invite anyone.")
add("QUEUED", L, "Prepare the revision loop: review decisions route to register, content or design changes and a rebuilt preview with a new receipt",
    "Acceptance: the loop is stated as a procedure and drilled with one fixture decision end-to-end (decision → change → rebuild → new manifest diff).")
add("QUEUED", L, "Record the preview approval: named approvers, the build hash approved and the date, as the launch gate's approval input",
    "Gate: a review round actually held via main chat. Acceptance: the record names approvers from the Theme D approver pack; an approval for a different build hash does not satisfy the launch gate.")

# ---- Theme M: Ops, manual, handover & close-out (5) ----
M = OWN_M
add("QUEUED", M, "Author the Cleo Iris Art site manual (Manual Forge format): build inputs, gates, preview and launch procedures, every command dogfooded or marked production-only",
    "Acceptance: the manual's command blocks are run against the preview stack or marked production-only with the reason; the manual states the project's unknowns honestly (it does not narrate a launch that has not happened).")
add("QUEUED", M, "Prepare the artist handover pack: what the artist owns, how changes and takedowns are requested, and the access transferred at launch",
    "Sovereign-tenant doctrine: the artist can own their site. Acceptance: the pack lists assets, accounts and procedures in plain language; it is delivered only via main chat, at launch or on the artist's request.")
add("QUEUED", M, "Cross-reference the CAX items in the programme record: CAX-025 (interior) and CAX-094 (claim verdict) as the owning paths for ChatGPT material",
    "Acceptance: the cross-reference is filed in EXPANSION-CLEO.md and the intake register; no CLX item duplicates an excavation step; the Theme B delta re-run is the only consumer.")
add("QUEUED", M, "Reconcile the CLA tranche against the CLX set: each of CLA-001..010 mapped to its discharging themes with residuals named",
    "Acceptance: the mapping covers 10/10 tranche items; residuals (inputs never received, gates never opened) are stated per item; the tranche is never reported complete on partial discharge.")
add("QUEUED", M, "Write the wave 17 close-out state into EXPANSION-CLEO.md: found state, counts posted, verification result and every gate still closed",
    "Acceptance: the close-out is ternary and complete — a reader can tell exactly what exists (one page, one tranche, this board set), what does not (brief, portfolio, permissions, site) and what happens next (main chat works the open-questions register).")

# ---- Gate + write out ----
VERBS = {"Define","Record","Compile","Verify","Fetch","Inventory","Search","Prepare","Specify","Design","Build","Implement","Test","Run","Audit","Draft","Freeze","Reconcile","Map","File","Preserve","Hash","Census","Register","Flag","Strip","Close","Decide","Execute","Generate","Mark","Apply","Extract","Cross-reference","Author","Hand","Present","Establish","Confirm","Recover","Identify","Resolve","Gate","Check","Measure","Exercise","List","State","Set","Write","Open","Convene","Publish","Sign","Intake","Resolve","Re-run","Scaffold"}
def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for n, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        first = title.split(" ")[0].rstrip(":")
        assert first in VERBS, f"CLX-{n:03d} title not verb-first: {title}"
        assert "Acceptance:" in evidence, f"CLX-{n:03d} evidence lacks Acceptance:"
        assert status in ("SPECIFIED", "QUEUED"), f"CLX-{n:03d} bad status {status}"
        nt = norm(title)
        assert nt not in seen, f"CLX-{n:03d} duplicate title: {title}"
        seen.add(nt)
        rows.append({"Title": title, "ID": f"CLX-{n:03d}", "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_clx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED + {len(rows)-spec} QUEUED, unique CLX-001..199, no title dups")

if __name__ == "__main__":
    main()
