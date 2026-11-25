# EXPANSION WAVE 15 — Soleita Festival 1 → 200 (resume file)

Lane: notion-expansion-soleita subagent, started 2026-11-23 ~12:36 PST. Zack's order Nov 23 ~09:52 PST.
Ledger start: seq 17888. Board DB: 42198a9c-4d31-81a9-8530-e0ab69332d38; data source: 42198a9c-4d31-816f-8497-000bb2be97b9.
Rule: this file is the state. If the lane dies, resume from here.

## Baseline (verified)
- Existing Soleita Festival rows on board: **exactly 1** — NB-SOLEITA "Soleita Festival — website + GIS map applet work orders (EXISTING Notion pages)", SPECIFIED, Source "Notion — Website Dev & GIS — Project Factory (existing pages, inventoried 2026-11-23)". Project select value: "Soleita Festival".
- New ID scheme: SLX-001..SLX-199 (expansion namespace; SOW-*/SOG-* stay on their Notion pages, cross-referenced, not duplicated).
- Property shape (matches existing rows): Title, ID, Project="Soleita Festival", Status (SPECIFIED or QUEUED), Owner, Evidence=<checkable acceptance text ending in an "Acceptance:" line>, Source="Expansion Wave 15".
- RAM at start: 2,395 MB available (gate ≥800 OK). Disk: not re-checked this lane (no big builds).

## FOUND STATE — stated before authoring (the honest record)
"Soleita" names **two distinct referents** in the estate. They are boarded as separate themes and never conflated.

### Referent 1 — Soleita Festival (the board project): a website + GIS field-map programme, FACTS UNVERIFIED
- Notion page "Soleita Festival — website work order" (42198a9c-4d31-8113-b0db-d1eb25f49f84, fetched 2026-11-23): initial tranche SOW-001..010 — recover latest festival site/brief/revision; verify "Georgia's" current role, event year, dates, venue, scope against current sources; inventory approved logos/fonts/photography + licences; audience/task map (visitors, artists, crew, accessibility); inventory lineup/schedule/ticketing/travel pages, tag unconfirmed; organizer-approved page hierarchy with clear primary visitor action; identify actual ticket provider, verify links before displaying; define where the separately built GIS applet appears + offline fallback; slow-mobile test with representative approved image sizes; first-visit→location/transport/ticket walk, record gaps. Page states: "This is an initial tranche, not the requested complete 200-ticket work order."
- Notion page "Soleita Festival — GIS map applet work order" (**42198a9c-4d31-81c3-94f6-c5a370be5ee3**, fetched 2026-11-23): initial tranche SOG-001..010 — recover venue boundary, event-year site plan, latest map source; confirm venue + map permissions before drone/satellite imagery; record each image source/capture date/licence/ground-control status; inventory proposed stages/entrances/water/toilets/accessible routes **only where supplied**; separate public visitor layers from restricted staff/operational layers; identify projected coordinate systems, check overlay alignment vs known control points; text equivalent for landmarks/routes; define offline behaviour, test with connectivity disabled; small-screen markers/labels/map-to-site navigation; organizer reviews final locations before release.
- **Defect in the existing record:** NB-SOLEITA's Evidence (and BOARD.md) cite the GIS page as 42198a9c4d3181e8b353d1fa4c4fd7c9 — that id actually resolves to "Salt Spring Slasher — GIS map applet work order" (fetched and confirmed). The true Soleita GIS page is 42198a9c-4d31-81c3-94f6-c5a370be5ee3 (found via notion-search). Boarded as a fix item in Theme A.
- The legacy "Soleita" project page (3f598a9c-4d31-81f8-86ba-c76d4bd35e84) "contains unrelated text" per the website WO page itself — preserved, not evidence.
- **No festival fact is verified anywhere in the record**: no confirmed year, dates, venue, lineup, ticket provider, or site URL. "Georgia" is a named person whose role is itself an open verification item (SOW-002). The ChatGPT project named 'Soleita Festival' exists but its claims are unverified (wave 6 CAX items own that verification — cross-referenced, not duplicated).
- No festival website code, map data, or imagery exists anywhere in ~/workspace (find: zero hits outside notion-board/longtail/memory copies).

### Referent 2 — `soleita` the Rust crate (~/workspace/longtail/rust/soleita): a NAME-ONLY RECONSTRUCTION, low confidence by its own spec
- Spec ~/workspace/longtail/specs/soleita-spec.md (long-003): "RECONSTRUCTION, LOW CONFIDENCE. Evidence: name only, from Zackary's Oct-6 recovery dossier project list. Zero hits in the 32MB repomix pack, zero hits in public repos. Nothing below is his design." Working thesis (the reconstructor's, NOT Zack's): solo-creator release engine — catalog → package → release kit → sales ledger. Open questions for Zackary recorded in the spec, unanswered: is that reading right at all? what was actually in it?
- Built (long-004): crate soleita 0.1.0, ~899 LOC src (catalog.rs content-addressed JSONL, pack.rs, release.rs listing-kit generator, ledger.rs append-only sales JSONL — explicitly NOT hash-chained, organelle.rs 395 LOC, bin/cli.rs: add/list/pack/kit/sold). E2E recorded: add→pack→kit→sold→fund $35 net (ledger seq 748).
- Tests: 10/10 `cargo test -p soleita --lib` MEASURED 2026-10-10 (brutal-audit R2, AUDIT-APPLICATION.md); supersedes the earlier 7/7 figure (ledger seq 1420/1422 reproduced 7/7 on 2026-10-09 — the count grew with the CallOk migration; both figures are dated, neither is current until re-run).
- Organelle mapping (organelles/MAPPING.md, wave 3 2026-10-10): one organelle `so`, 5 ops (listing, net, pack, record_sale [Write, capability soleita.ledger.write], ledger_total), all bespoke with justifications, valence Candidate; soleita.manifest.json + execution.json present.
- Brutal audit R-1..R-12 applied (AUDIT-APPLICATION.md): R-11 UNKNOWNs stand — real sales flowing through the ledger UNKNOWN; fee/tax correctness UNKNOWN.
- Preservation gap: **no git repo** at ~/workspace/longtail or ~/workspace/longtail/rust (only percyphonai has .git); AUDIT-APPLICATION cites commits 525c5db / 6dc60ef whose repo is not present at the recorded path. Empty placeholder dir ~/workspace/longtail/soleita/ also exists.
- Productization triage (long-029, ~/workspace/longtail/prep/productization-triage-DRAFT.md): soleita = BACKLOG, "needs his design input on what it actually was" — a Zack-decision, boarded as GATED, never resolved by this lane.
- The crate has **no recorded connection to the festival**. Any relationship is UNKNOWN and stays UNKNOWN on this board.

## Plan
- [x] Read BOARD.md + EXPANSION-MS.md (method/gate), existing row, both Notion WO pages (fetched live), ledger + MEMORY + workspace grounding.
- [x] DeepSeek draft brainstorm (direct route, found facts only) → curated (record below).
- [x] Author SLX-001..199 → extract/rows_slx.jsonl (extract/author_slx.py). Deterministic gate PASS: 199 items, unique SLX-001..199, zero normalized-title duplicates vs NB-SOLEITA or within the set, verb-first titles (verb set extended with genuine verbs Remediate/Init/Register — the waves 9/10 fix), every Evidence carries an "Acceptance:" line, states 17 SPECIFIED + 182 QUEUED — no inflation. Landed the full 199; no padding needed, because the honest decomposition of two real referents (festival programme from two live WO tranches + a real audited crate) carried it.
- [x] Posted in 8 batches (25×7 + 24) via notion-create-pages (extract/post_slx.py, progress extract/slx_progress.json): 199/199 created, zero errors, no 429.
- [x] Verified by fallback (below); SQL recheck OWED.
- [x] Ledger completion entry. Nothing signed, per brief.

## Theme map (target counts — final in posting log)
A Record repair & referent separation (10) · B Festival fact verification — SOW-002 decomposed (16) ·
C Site recovery & content inventory — SOW-001/003/005 (20) · D Website build chain (26) ·
E Ticketing chain — SOW-007 decomposed (10) · F GIS applet build chain (30) ·
G Imagery & permissions — SOG-002/003 (10) · H Crate preservation & verification (18) ·
I Crate completion chain — spec's own done-definition + audit UNKNOWNs (22) ·
J Organelle `so` execution chain (12) · K The name question — Zack-decision records, GATED (8) ·
L Cross-references & manual (9) · M Release drills — festival go-live + crate E2E (8) = 199

## DeepSeek curation record
One direct-route pass (deepseek-flash via custom.legacy-deepseek/bin/deepseek-chat; ai-router pin avoided per brief), fed ONLY the found facts above. It returned ~23 usable draft titles before truncating mid-list; it invented nothing (stayed inside the facts — no dates, venue, features or people added). Most drafts converged with the SOW/SOG tranche decompositions already in the theme plan and were dropped as duplicates of those items. Adapted as sharper items/drills (6): broken-or-missing ticket-link handling drill (SLX-077), visitor-journey failure/recovery gap walk (folded into SLX-061/062), crate git-repo preservation (SLX-123), recovery items recording missing inputs by name (SLX-029, SLX-086), slow-mobile gap recording (SLX-059). Dropped: the ~17 remaining drafts — verbatim restatements of SOW-001..010 / SOG-001..010, which this set decomposes more finely on its own.

## Posting log
- 2026-11-23 ~12:47 PST: batches @0/25/50/75/100/125/150 (25 each) + @175 (24) — all ok:true. Cumulative 199/199. RAM during posting: 5,584 MB available (gate ≥800 held throughout the lane).

## Verification — fallback standard (waves 4–8/13/14), SQL recheck OWED
- The closing SQL verification could not run: Query Data Source allowance still exhausted (~12:48 PST, `usage_limit_reached`; per the response's own guidance it was NOT retried; resets within ~60 minutes).
- Fallback evidence: all 8 create batches ok:true matching slx_progress.json's 199 done IDs; notion-search indexes SLX-001 ("Record the Soleita referent-separation decision…", page 42198a9c-4d31-8175-9e90-e9833d0d53fc) and SLX-199 ("Sign the Soleita close-out report…", page 42198a9c-4d31-8157-a5ff-ecd8121cb555); notion-fetch of SLX-001 returned the exact property set (Project "Soleita Festival", Source "Expansion Wave 15", Status SPECIFIED, ID SLX-001, Evidence intact).
- Project total 200 = 1 (extract-verified baseline NB-SOLEITA) + 199 created.
- **One SQL recheck is OWED** after the reset, batchable with waves 13+14's owed rechecks: expected COUNT by Project "Soleita Festival" = 200, COUNT by Source "Expansion Wave 15" = 199, board total = 3,413 (3,214 after wave 14 + 199).
- Board URL: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38
