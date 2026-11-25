#!/usr/bin/env python3
"""Author SLX expansion rows (Soleita Festival 1 -> 200). Wave 15.
Gate: unique IDs SLX-001..199, no normalized-title dup vs NB-SOLEITA or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-SOLEITA.md found-state section (two referents, never conflated)."""
import json, re

PROJ = "Soleita Festival"
SRC = "Expansion Wave 15"
OWN_F = "Website Dev & GIS — Project Factory (sibling Muse process)"
OWN_C = "longtail track (main chat)"
OWN_M = "main chat"
OWN_Z = "Zack — decision gated (prep by main chat)"

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

# ---- Theme A: Record repair & referent separation (10) ----
A = OWN_M
add("SPECIFIED", A, "Record the Soleita referent-separation decision: the festival programme and the longtail crate are separate referents sharing one name",
    "Found state (wave 15): the board project is the Soleita Festival website+GIS programme; ~/workspace/longtail/rust/soleita is a name-only reconstruction crate. No recorded connection exists between them. Acceptance: the signed record names both referents with their paths and page ids and states their relationship as UNKNOWN; every SLX item cites exactly one referent.")
add("QUEUED", A, "Correct the NB-SOLEITA pointer row's GIS page id to 42198a9c-4d31-81c3-94f6-c5a370be5ee3 and record the mis-citation",
    "NB-SOLEITA's Evidence cites 42198a9c4d3181e8b353d1fa4c4fd7c9, which fetch-verifies as the Salt Spring Slasher GIS page. The true Soleita GIS page is 42198a9c-4d31-81c3-94f6-c5a370be5ee3 (notion-search, fetched 2026-11-23). Acceptance: the corrected row's id fetches the Soleita GIS work-order title; the correction note names the old id's true owner.")
add("QUEUED", A, "Correct the BOARD.md Soleita GIS page id and annotate the collision with the Salt Spring Slasher GIS page id",
    "BOARD.md carries the same mis-citation as the pointer row. Acceptance: BOARD.md cites 42198a9c-4d31-81c3-94f6-c5a370be5ee3 for Soleita GIS; a grep of BOARD.md shows the Slasher id appearing only against Salt Spring Slasher.")
add("QUEUED", A, "Fetch and archive the full text of the Soleita website work-order page into the programme record",
    "Page 42198a9c-4d31-8113-b0db-d1eb25f49f84 holds tranche SOW-001..010. Acceptance: the archived copy contains all 10 SOW items verbatim and its sha256 is recorded in the programme record.")
add("QUEUED", A, "Fetch and archive the full text of the Soleita GIS work-order page into the programme record",
    "Page 42198a9c-4d31-81c3-94f6-c5a370be5ee3 holds tranche SOG-001..010. Acceptance: the archived copy contains all 10 SOG items verbatim and its sha256 is recorded in the programme record.")
add("QUEUED", A, "Inventory the legacy Soleita project page's unrelated text and record why it is preserved but not evidence",
    "The website work-order page itself states the legacy project page (3f598a9c-4d31-81f8-86ba-c76d4bd35e84) contains unrelated text. Acceptance: the inventory gives a one-line content characterization and the page id; zero festival facts anywhere on this board cite it as a source.")
add("QUEUED", A, "Compile the Soleita mention census across ledger, memory and workspace with per-source hit counts",
    "Wave 15 grounding greps: ledger entries (dossier seq 255/256, longtail seq 524/748/828, waves seq 1402-1583), the dossier project list, the longtail tree, Notion pages. Acceptance: the census table's per-source counts reconcile with re-run greps; any new source found is added as a row, not silently absorbed.")
add("QUEUED", A, "Verify by exhaustive filename search that no festival site code, map data or imagery exists in the workspace",
    "Wave 15 find over ~/workspace returned soleita-named paths only under notion-board, longtail and memory staging copies. Acceptance: the re-run find lists every hit with its tree; festival-asset hits outside those trees number 0, or each is named and routed to the recovery chain.")
add("QUEUED", A, "Record the ChatGPT 'Soleita Festival' project as an unverified external source and cross-reference the CAX verification items",
    "Wave 6 (Cross-AI Excavation) already boards opening and verifying the ChatGPT project of this name. Acceptance: the record names the CAX items as the owning verification path; zero ChatGPT claims appear as facts in any SLX evidence text.")
add("SPECIFIED", A, "Define the Soleita Festival evidence standard: no festival fact boards above UNKNOWN without a named primary source",
    "Acceptable source classes: organizer-supplied documents, the festival's own live properties, authoritative registries. Acceptance: the standard names the classes and the ternary labels (proven/claimed/unknown); every Theme B item cites it.")

# ---- Theme B: Festival fact verification — SOW-002 decomposed (16) ----
B = OWN_F
add("QUEUED", B, "Verify Georgia's current role with the festival against a current primary source",
    "SOW-002 names Georgia; her role is itself unverified. Source classes per the Theme A evidence standard. Acceptance: the role is stated with source and retrieval date, or recorded UNKNOWN with the exhausted sources named. Adapted from a DeepSeek draft pass.")
add("QUEUED", B, "Verify the festival's event year for the current edition against current sources",
    "No year is recorded anywhere in the estate record. Acceptance: the year is stated with source and retrieval date, or recorded UNKNOWN with the exhausted sources named.")
add("QUEUED", B, "Verify the festival's dates for the current edition against current sources",
    "No dates exist in the record. Acceptance: the dates are stated with source and retrieval date, or recorded UNKNOWN; no date is inferred from a prior edition.")
add("QUEUED", B, "Verify the festival's venue for the current edition against current sources",
    "No venue is recorded. The GIS chain (Theme F) consumes this fact and may not substitute its own. Acceptance: the venue is stated with source and retrieval date, or recorded UNKNOWN.")
add("QUEUED", B, "Verify the festival's scope — days, stages and camping — only as stated by current sources",
    "Acceptance: each scope element carries its own source and verdict; elements no source states are listed as UNKNOWN, never rounded out.")
add("QUEUED", B, "Identify the festival's official web property and record its URL and ownership evidence",
    "Acceptance: a live probe of the candidate URL returns its status and body sha256; the ownership evidence (organizer link, registry, official social pointer) is named, or the property is recorded unidentified.")
add("QUEUED", B, "Identify the festival's official social properties and record which are current",
    "Acceptance: each property is listed with its last-activity date as served; dormant or fan properties are labelled as such, not deleted from the record.")
add("QUEUED", B, "Verify the organizer entity behind the festival from a registry or official source",
    "Acceptance: the entity name and registry identifier are recorded with retrieval date, or the search is recorded exhausted with sources named.")
add("QUEUED", B, "Verify whether the festival ran in the most recent season and record the evidence class",
    "Acceptance: the verdict (ran / did not run / unknown) carries its evidence class — organizer statement, dated photography, ticketing record, press — named per claim.")
add("QUEUED", B, "Compile the verified-facts register for the festival with one row per fact and its source",
    "Acceptance: the register contains exactly the facts closed by Theme B items, each with source, retrieval date and ternary state; a fact without a source cannot be a row.")
add("QUEUED", B, "Compile the unknown-facts register for the festival listing every fact still UNKNOWN",
    "Acceptance: every Theme B item that closed UNKNOWN contributes a row naming the fact, the sources exhausted and the input that would close it.")
add("QUEUED", B, "Reconcile the verified-facts register against the ChatGPT project's claims and record each verdict",
    "Cross-reference: the CAX items own opening the ChatGPT project; this item consumes their extraction. Acceptance: each ChatGPT claim about the festival gets exactly one verdict — proven, disproven or unknown — against the register; no claim is adopted without a verdict.")
add("QUEUED", B, "Record Georgia's preferred contact channel and response window in the organizer contact record",
    "Acceptance: the channel is recorded from her own reply or the organizer's official property; if neither exists, the field is recorded UNKNOWN — no channel is guessed. Any first contact itself is gated (Theme K).")
add("QUEUED", B, "Verify the festival's public contact address from the official property",
    "Acceptance: the address is transcribed from the official property with a probe record (status + body sha256), or recorded UNKNOWN.")
add("QUEUED", B, "Date-stamp every verified festival fact and set its re-verification trigger",
    "Event-driven doctrine: triggers are events (organizer announcement, edition change, site relaunch), not timers. Acceptance: every register row names its trigger; zero rows carry a calendar-only trigger.")
add("SPECIFIED", B, "Define the fact-freeze record that locks year, dates and venue before any site content is written",
    "Themes D–G consume only frozen facts. Acceptance: the freeze record's fields are named (fact, value, source, date, freezer); the website build chain cites the freeze id in its acceptance evidence.")

# ---- Theme C: Site recovery & content inventory — SOW-001/003/005 (20) ----
C = OWN_F
add("QUEUED", C, "Recover the latest festival site and record its platform, host and last-modified evidence",
    "SOW-001. Acceptance: the record names the platform and host as probed, with the last-modified evidence class stated; if the site is unreachable, the failure mode is recorded, not retried silently.")
add("QUEUED", C, "Recover the prior festival site brief and its revision history and record what is actually accessible",
    "SOW-001 second half. Acceptance: each brief/revision artifact is listed as accessible (with location) or inaccessible (with the missing access named).")
add("QUEUED", C, "Record the access gaps for the festival site: every credential or permission still missing, named",
    "Adapted from a DeepSeek draft pass (record missing inputs). Acceptance: the gap list names each missing credential/permission and its holder class; zero gaps are described as 'some access issues'.")
add("QUEUED", C, "Snapshot the recovered festival site's full page list with per-page status codes",
    "Acceptance: the snapshot lists every discovered URL with its probed status; the URL count is the denominator for the Theme C inventories.")
add("QUEUED", C, "Hash every recovered festival site page into the recovery manifest",
    "Acceptance: the manifest carries one sha256 per snapshotted URL; a re-fetch of three sampled pages reproduces their hashes or the drift is recorded.")
add("QUEUED", C, "Inventory the approved festival logos with file hashes and licence status",
    "SOW-003. Acceptance: each logo entry carries file sha256, format, and licence status (approved / unapproved / unknown); unapproved logos are excluded from the build chain by name.")
add("QUEUED", C, "Inventory the approved festival fonts with licence status per font",
    "SOW-003. Acceptance: each font entry names its licence class and source; fonts with unknown licences are flagged for substitution, not used.")
add("QUEUED", C, "Inventory the approved festival photography with per-image licence and credit lines",
    "SOW-003. Acceptance: each image entry carries licence status and the exact credit line to render; images missing either are quarantined by name.")
add("QUEUED", C, "Record the unapproved-asset quarantine list: assets found but not cleared for use",
    "Acceptance: the list reconciles against the three asset inventories — every found asset is either approved in an inventory or named here; the count balances.")
add("QUEUED", C, "Inventory the existing lineup pages and tag every act as confirmed or unconfirmed",
    "SOW-005. Acceptance: every act on the recovered lineup pages carries a tag; the confirmed count is checked against the verified-facts register, and mismatches are listed.")
add("QUEUED", C, "Inventory the existing schedule pages and tag every entry as confirmed or unconfirmed",
    "SOW-005. Acceptance: every schedule entry carries a tag; entries conflicting with frozen dates are named individually.")
add("QUEUED", C, "Inventory the existing ticketing pages and tag every price and tier as confirmed or unconfirmed",
    "SOW-005; the ticketing chain (Theme E) is the confirming authority. Acceptance: every price/tier carries a tag; unconfirmed prices are listed for removal or verification before launch.")
add("QUEUED", C, "Inventory the existing travel pages and tag every route and claim as confirmed or unconfirmed",
    "SOW-005. Acceptance: every route/claim carries a tag; claims about ferries, roads or services cite the authority they were checked against or stay unconfirmed.")
add("QUEUED", C, "Inventory the existing access and accessibility pages and record what they promise",
    "Acceptance: each promise (step-free routes, viewing platforms, services) is transcribed verbatim and tagged verified or unverified against the venue facts.")
add("QUEUED", C, "Compile the content-gap register: pages the visitor journey needs that do not exist",
    "Acceptance: each gap names the journey step it blocks (from the Theme D walk) and the inventory evidence that the page is absent.")
add("QUEUED", C, "Compile the stale-content register: recovered pages whose facts fail the verified-facts register",
    "Acceptance: each stale page is listed with the exact fact that fails and the register row it fails against; no page is called stale on vibes.")
add("QUEUED", C, "Record the recovered site's analytics and search-console access state, or its absence",
    "Acceptance: the record states per property whether access exists, who holds it, or that it is absent — absence is a finding, not a blank.")
add("QUEUED", C, "Recover the festival site's domain registration and DNS control state",
    "Acceptance: registrar, expiry and DNS-control holder are recorded from lookup probes with retrieval dates; a domain the programme does not control is named as a launch blocker.")
add("QUEUED", C, "Preserve the recovered festival site as a static archive with a hash manifest",
    "Acceptance: the archive reproduces the snapshot's page count; its manifest hashes match the recovery manifest or every drift is named.")
add("QUEUED", C, "Write the site recovery report reconciling SOW-001's accessible and inaccessible split",
    "Acceptance: the report's accessible + inaccessible counts sum to the full SOW-001 artifact list; every inaccessible item names its missing input.")

# ---- Theme D: Website build chain (26) ----
D = OWN_F
add("SPECIFIED", D, "Define the festival site's page hierarchy with one primary visitor action, for organizer approval",
    "SOW-006. Acceptance: the definition names every page, its parent, and the single primary action; it cites the fact-freeze id for every fact it depends on.")
add("QUEUED", D, "Record the organizer's approval or changes on the page hierarchy definition",
    "Acceptance: the verdict is recorded verbatim from the organizer with date; changes requested are listed as discrete items, not summarized away.")
add("QUEUED", D, "Build the audience and task map for visitors, artists, crew and accessibility needs",
    "SOW-004. Acceptance: the map covers all four audiences with their top tasks; each task names the page that serves it in the approved hierarchy.")
add("QUEUED", D, "Build the festival site's home page against the frozen facts register only",
    "Acceptance: every fact rendered on the home page traces to a frozen register row; a rendered-fact audit lists them 1:1.")
add("QUEUED", D, "Build the lineup page rendering only acts tagged confirmed in the content inventory",
    "Acceptance: the rendered act count equals the inventory's confirmed count; unconfirmed acts are absent from the served HTML, verified by fetch.")
add("QUEUED", D, "Build the schedule page rendering only entries tagged confirmed in the content inventory",
    "Acceptance: the rendered entry count equals the confirmed count; the served HTML is fetched and counted, not assumed.")
add("QUEUED", D, "Build the tickets page embedding only the verified provider links from the ticketing chain",
    "Acceptance: every outbound ticket link on the served page appears in the Theme E verified-link list; the count reconciles exactly.")
add("QUEUED", D, "Build the travel page rendering only routes verified in the content inventory",
    "Acceptance: every rendered route carries its inventory tag = confirmed; unverified routes are absent from served HTML.")
add("QUEUED", D, "Build the access page stating only the venue's verified accessibility facts",
    "Acceptance: every statement on the served page traces to a verified-facts register row or an organizer-supplied document named in the evidence.")
add("QUEUED", D, "Build the FAQ page from the visitor-journey gap register",
    "Acceptance: each FAQ entry cites the gap-register row it answers; questions with no verified answer state what is unknown instead of inventing one.")
add("QUEUED", D, "Build the contact page using only the verified public contact address",
    "Acceptance: the served page's contact address matches the Theme B verified address byte-for-byte.")
add("QUEUED", D, "Wire the GIS applet embed slot into the site with its offline fallback message",
    "SOW-008, site side; the applet itself is Theme F. Acceptance: with the applet unreachable, the slot serves the fallback message and the rest of the page is unaffected, verified by fetch with the applet blocked.")
add("QUEUED", D, "Test the festival site on a throttled slow-mobile profile and record per-page weights",
    "SOW-009. Acceptance: the record gives per-page transferred bytes and load time under the named throttling profile, using the approved image sizes from the brand inventory. Adapted from a DeepSeek draft pass.")
add("QUEUED", D, "Remediate every page over the caller-supplied page-weight budget and re-test",
    "Policy directive: thresholds are caller-supplied, never baked in. Acceptance: the budget value and its supplier are recorded; post-remediation weights are re-measured under the same profile and every page is at or under budget.")
add("QUEUED", D, "Walk the visitor journey from first visit to location, transport and ticket information and record gaps",
    "SOW-010. Acceptance: the walk transcript covers each leg with timestamps and the exact page state seen; every gap is a numbered entry feeding the fix item. Adapted from a DeepSeek draft pass.")
add("QUEUED", D, "Fix the visitor-journey gaps in the recorded order and re-walk the journey",
    "Acceptance: the re-walk transcript shows each numbered gap closed or carried with a named reason; zero gaps disappear without a verdict.")
add("QUEUED", D, "Test the festival site's keyboard traversal across all pages and record failures",
    "Acceptance: every page is traversed by keyboard alone; each failure names the page, the element and the expected focus behaviour.")
add("QUEUED", D, "Test the festival site's screen-reader landmarks and headings on the five core pages",
    "Core pages: home, lineup, schedule, tickets, access. Acceptance: per-page landmark/heading audit is recorded; missing landmarks are defects with page + element named.")
add("QUEUED", D, "Test the festival site at 200 percent zoom and on a 320px viewport and record breakages",
    "Acceptance: per-page results at both settings; every breakage names the page and the clipped or overlapping element.")
add("QUEUED", D, "Verify every internal link on the festival site resolves and record the crawl count",
    "Acceptance: the crawl covers every served page; broken internal links number 0 or are listed individually with their source pages.")
add("QUEUED", D, "Verify every image on the festival site serves an approved asset from the brand inventory",
    "Acceptance: served image hashes are compared against the inventory hashes; mismatches number 0 or are named per page.")
add("QUEUED", D, "Verify no unconfirmed content renders on any festival site page against the tag registers",
    "Acceptance: a full-text comparison of served pages against the unconfirmed tag lists returns 0 matches, or each match is named and routed to a fix.")
add("QUEUED", D, "Capture the festival site's pre-launch probe record: status, TLS and headers per page",
    "Acceptance: the record covers every page in the hierarchy with probed status, TLS validity and the header set; any page failing is a named launch blocker.")
add("QUEUED", D, "Record the festival site's rollback snapshot before launch with its restore procedure",
    "Acceptance: the snapshot's hash manifest is recorded; the restore procedure names the exact steps and the scratch target used in the drill item.")
add("QUEUED", D, "Drill the festival site's restore from the rollback snapshot on a scratch host",
    "Acceptance: the restored scratch site serves every page at 200 and its hashes match the snapshot manifest.")
add("SPECIFIED", D, "Define the festival site's post-launch change rule: facts change only via the verified-facts register",
    "Acceptance: the rule names the register as the single input for fact edits and the re-verification triggers from Theme B; direct page edits of facts are defined as defects.")

# ---- Theme E: Ticketing chain — SOW-007 decomposed (10) ----
E = OWN_F
add("QUEUED", E, "Identify the festival's actual ticket provider from the organizer or the official property",
    "SOW-007. Acceptance: the provider is named with its evidence source; if two candidate providers exist, both are recorded with the disambiguating evidence.")
add("QUEUED", E, "Verify the ticket provider's event page exists for the current edition",
    "Acceptance: a probe of the provider event page returns its status and the edition identifiers it serves; a page for a prior edition is recorded as such, not accepted.")
add("QUEUED", E, "Verify every ticket link on the recovered site against the provider's live pages",
    "Acceptance: each recovered ticket link is probed and classified live / redirected / dead; the counts reconcile with the ticketing-page inventory.")
add("QUEUED", E, "Record the ticket tiers and prices exactly as the provider lists them, with retrieval date",
    "Acceptance: the record is a verbatim transcription with retrieval timestamp; the site may render only from this record.")
add("QUEUED", E, "Drill the broken-ticket-link failure: what the site shows when the provider link dies",
    "Adapted from a DeepSeek draft pass. Acceptance: with the provider link forced dead in a test build, the visitor-visible result is captured and judged against the fallback defined for it; a raw 404 is a defect.")
add("QUEUED", E, "Drill the sold-out state: what the tickets page shows when the provider reports sellout",
    "Acceptance: the sold-out rendering is captured from the provider's own state signal or a fixture of it; the page never offers a purchase action in that state.")
add("QUEUED", E, "Verify the refund and transfer terms the site may state, from the provider's own terms",
    "Acceptance: every term the site states is quoted from the provider's terms with location; terms the provider does not state are absent from the site.")
add("QUEUED", E, "Test the ticket purchase path end to end on mobile up to the payment boundary",
    "Acceptance: the path is walked on a phone viewport to the payment step and stops there; each step's screen state is recorded; no purchase is completed.")
add("QUEUED", E, "Record the ticketing facts into the verified-facts register with provider-source citations",
    "Acceptance: provider, event page, tiers and terms each appear as register rows citing the provider source and retrieval date.")
add("SPECIFIED", E, "Define the ticket-link monitoring record: probes triggered by events, not a timer",
    "Event-driven doctrine: triggers are deploys, organizer notices and provider-page changes. Acceptance: the record names its triggers and the probe fields (status, redirect chain, body sha256); a calendar-only cadence is defined as non-compliant.")

# ---- Theme F: GIS applet build chain — SOG decomposed (30) ----
F = OWN_F
add("QUEUED", F, "Recover the venue boundary from the organizer-supplied site plan",
    "SOG-001. Consumes the Theme B venue fact; may not proceed on an UNKNOWN venue. Acceptance: the boundary artifact is named with its supplier, date and format; if unsupplied, the item closes as a named missing input, not an estimate.")
add("QUEUED", F, "Recover the event-year site plan and record its version and date",
    "SOG-001. Acceptance: the plan's version identifier and date are recorded; superseded plans are listed and marked, never deleted.")
add("QUEUED", F, "Recover the latest map source and record its provenance chain",
    "SOG-001. Acceptance: the chain names each hand the map source passed through with dates, or the break in the chain is named as the finding.")
add("QUEUED", F, "Record the map inputs still missing, each named with its supplier",
    "Adapted from a DeepSeek draft pass. Acceptance: every missing input (boundary, plan, imagery, feature lists) is a named row with the supplier who must provide it; zero rows read 'miscellaneous'.")
add("QUEUED", F, "Inventory the organizer-supplied stages into the map feature register",
    "SOG-004 — supplied only; nothing is inferred from old schedules. Acceptance: each stage feature carries its supplier source; the register count equals the supplied list count.")
add("QUEUED", F, "Inventory the organizer-supplied entrances into the map feature register",
    "SOG-004. Acceptance: each entrance carries its supplier source; entrances from any other source are excluded and named in the exclusions item.")
add("QUEUED", F, "Inventory the organizer-supplied water points into the map feature register",
    "SOG-004. Acceptance: each water point carries its supplier source and type (potable / other) exactly as supplied.")
add("QUEUED", F, "Inventory the organizer-supplied toilets into the map feature register",
    "SOG-004. Acceptance: each toilet feature carries its supplier source and accessibility attributes exactly as supplied, unembellished.")
add("QUEUED", F, "Inventory the organizer-supplied accessible routes into the map feature register",
    "SOG-004. Acceptance: each route carries its supplier source, surface and gradient data as supplied; routes lacking surface data are flagged, not smoothed over.")
add("QUEUED", F, "Record every proposed feature the organizer has NOT supplied as excluded from the map",
    "Acceptance: the exclusion list names each rumoured or prior-year feature kept off the map and why; the public layer build is checked against this list.")
add("SPECIFIED", F, "Define the map layer separation: public visitor layers versus restricted staff and operational layers",
    "SOG-005. Acceptance: the definition assigns every feature class in the register to exactly one side and names the access mechanism for the restricted side.")
add("QUEUED", F, "Build the public visitor layer set from the map feature register",
    "Acceptance: the public payload's feature count equals the register's public-class count; a diff against the register is filed.")
add("QUEUED", F, "Build the restricted staff layer set behind its access gate",
    "Acceptance: the restricted payload is unreachable without the gate credential, proven by an unauthenticated fetch returning the gate response.")
add("QUEUED", F, "Test that no restricted-layer feature leaks into the public layer payload",
    "Acceptance: a field-by-field diff of the public payload against the restricted register returns 0 restricted features; the test is repeatable from the filed script.")
add("QUEUED", F, "Identify the projected coordinate systems of every map input and record them",
    "SOG-006. Acceptance: each input (boundary, plan, imagery, features) has its CRS recorded from its own metadata; inputs with unstated CRS are named as alignment risks.")
add("QUEUED", F, "Check the overlay alignment against known control points and record residuals per point",
    "SOG-006. Acceptance: the record gives a residual per control point in metres; the control points used are named with their own provenance.")
add("QUEUED", F, "Remediate every overlay misalignment above the caller-supplied residual threshold",
    "Policy directive: thresholds are caller-supplied. Acceptance: the threshold and supplier are recorded; post-remediation residuals are re-measured and every point is at or under threshold.")
add("QUEUED", F, "Build the text equivalent for every venue landmark in the map feature register",
    "SOG-007. Acceptance: landmark text coverage is 100 percent of the register's landmarks; each text names the landmark's relations (nearest entrance, nearest water) as supplied.")
add("QUEUED", F, "Build the text equivalent for every accessible route in the map feature register",
    "SOG-007. Acceptance: route text coverage is 100 percent; each text states surface, gradient and distance as supplied, in reading order.")
add("QUEUED", F, "Test the text equivalents with the map disabled entirely",
    "Acceptance: a tester reaches every landmark and follows every accessible route using text only; failures name the landmark or route whose text failed.")
add("SPECIFIED", F, "Define the applet's offline behaviour: cached extent, stale-data marking and failure message",
    "SOG-008. Acceptance: the definition names the cached extent, how stale data is marked, and the exact failure message class; behaviour beyond the cached extent is defined as a stated limit, not a silent blank.")
add("QUEUED", F, "Build the offline tile and data package for the venue extent",
    "Acceptance: the package's byte size and extent are recorded; it contains exactly the public layers plus text equivalents — restricted layers are absent, verified by inspection.")
add("QUEUED", F, "Test the applet with connectivity disabled and record what works and what degrades",
    "SOG-008. Acceptance: the test transcript lists each applet function as works / degraded / absent offline; the stale-data marking is observed in the transcript.")
add("QUEUED", F, "Test the applet's markers and labels on a small phone viewport",
    "SOG-009. Acceptance: per-feature-class results at the named viewport; overlapping or clipped labels are defects naming the feature.")
add("QUEUED", F, "Test the applet's touch gestures one-handed and record failures",
    "Acceptance: pan, zoom and feature-select are each exercised one-handed; failures name the gesture and the condition (glare, gloves, motion) if tested.")
add("QUEUED", F, "Test the map-to-site navigation from applet landmarks to site pages",
    "Acceptance: every landmark with a site page resolves to it from the applet; landmarks without pages are listed and their applet behaviour defined.")
add("QUEUED", F, "Compile the organizer review pack: final locations and changes since the recovered map",
    "SOG-010 input. Acceptance: the pack diffs final features against the recovered map source feature-by-feature; unchanged features are stated as unchanged, not omitted.")
add("QUEUED", F, "Record the organizer's review verdict on the final locations before release",
    "SOG-010. Acceptance: the verdict is recorded verbatim with date; the applet may not release without it — an absent verdict is a release blocker, not an assumption.")
add("QUEUED", F, "Fix every organizer-flagged location and re-issue the review pack",
    "Acceptance: each flagged location shows its before/after coordinates and the re-issued pack carries the organizer's second verdict or its absence.")
add("QUEUED", F, "Capture the applet's release probe record: load, offline and layer-separation results",
    "Acceptance: the record cites the load test, the offline transcript and the leak test by their item ids with pass/fail each; release requires all three.")

# ---- Theme G: Imagery & permissions — SOG-002/003 (10) ----
G = OWN_F
add("QUEUED", G, "Confirm venue permission for drone imagery before any drone source is used",
    "SOG-002. Acceptance: the permission is recorded from the venue/organizer in writing with date, or drone sources are excluded by name from the imagery register.")
add("QUEUED", G, "Confirm venue permission for satellite imagery and name the provider terms relied on",
    "SOG-002. Acceptance: the provider and the exact terms clause relied on are recorded; reliance without a named clause is a fail.")
add("QUEUED", G, "Record the base-map provider's licence and attribution requirements",
    "Acceptance: the licence is named with its attribution text verbatim; the applet's rendering of it is checked in the Theme G attribution test.")
add("QUEUED", G, "Record each image source with capture date, licence and ground-control status",
    "SOG-003. Acceptance: the register has one row per image source with all four fields; a source missing any field is marked incomplete and quarantined by the next item.")
add("QUEUED", G, "Build the imagery provenance register reconciling every applet image to its record",
    "Acceptance: every image in the applet build maps to exactly one register row; unmapped images number 0 or are named.")
add("QUEUED", G, "Quarantine every image lacking a provenance record out of the applet build",
    "Acceptance: the build's image manifest after quarantine equals the provenance register's complete rows; quarantined files are listed, not deleted.")
add("QUEUED", G, "Verify the ground-control points against the overlay residuals recorded in the GIS chain",
    "Acceptance: each ground-control point's status is reconciled with the Theme F residual record; disagreements are named per point.")
add("QUEUED", G, "Record the imagery refresh rule: which changes force a re-capture before the event",
    "Acceptance: the rule names trigger classes (site-plan change, new structures, organizer notice) as events; a stale image under a triggered rule is a release blocker.")
add("QUEUED", G, "Test attribution rendering for every imagery source on the public applet",
    "Acceptance: each source's required attribution is observed rendered in the public build; missing attributions are named per source.")
add("QUEUED", G, "Write the imagery permissions report for organizer sign-off",
    "Acceptance: the report covers drone, satellite and base-map permissions with their evidence; the sign-off field records the verdict or its absence.")

# ---- Theme H: Crate preservation & verification (18) ----
H = OWN_C
add("QUEUED", H, "Init a git repository for the longtail rust workspace slice holding the soleita crate and commit the as-found tree",
    "Preservation first: ~/workspace/longtail and ~/workspace/longtail/rust have no .git (verified wave 15). Acceptance: the as-found commit's tree hash is recorded; zero files are modified by the commit itself (status clean after).")
add("QUEUED", H, "Record the as-found tree manifest for the soleita crate with per-file sha256",
    "Acceptance: the manifest covers every file under longtail/rust/soleita plus the spec; its own sha256 is recorded and it reconciles with the preservation commit's tree.")
add("QUEUED", H, "Resolve the audit-cited commits 525c5db and 6dc60ef: locate their repository or record it absent",
    "AUDIT-APPLICATION.md cites both commits, but no repo exists at the recorded path. Acceptance: either the repo is located and the commits verify, or the absence is recorded with the searches run (paths + object probes) — the citations are never repeated as live.")
add("QUEUED", H, "Preserve the soleita spec and audit application into the crate's docs with hashes recorded",
    "Spec: ~/workspace/longtail/specs/soleita-spec.md; audit: the crate's AUDIT-APPLICATION.md. Acceptance: both documents' sha256 values are recorded in the crate preservation certificate.")
add("QUEUED", H, "Record the empty longtail/soleita placeholder directory's state and the disposition decision",
    "The directory exists and is empty (wave 15 find). Archive-don't-delete doctrine applies. Acceptance: a find shows 0 files; the disposition (leave / archive) is recorded with its reason.")
add("QUEUED", H, "Re-run cargo test for the soleita crate and reconcile the count against the 10/10 audit figure and the 7/7 ledger figure",
    "Measured history: 7/7 on 2026-10-09 (ledger seq 1420/1422), 10/10 on 2026-10-10 (AUDIT-APPLICATION, after the CallOk migration added tests). Acceptance: the fresh run's exact count is recorded with toolchain version; any figure other than 10/10 is explained per-test, not rounded.")
add("QUEUED", H, "Re-run the crate CLI end to end — add, pack, kit, sold — and reconcile against the recorded 35-dollar net fund E2E",
    "Ledger seq 748 records the original E2E: add→pack→kit→sold→fund $35 net. Acceptance: the re-run transcript reproduces each step; the net figure matches or the arithmetic difference is named.")
add("QUEUED", H, "Verify the longtail workspace still builds with the soleita crate at its recorded dependency pins",
    "Acceptance: a clean-target build of the workspace succeeds with the soleita crate included; failures are named per crate, not summarized.")
add("QUEUED", H, "Verify the hmac 0.12.1 pin in the soleita crate's dependency tree",
    "Estate standard per the brutal-audit rollout. Acceptance: the resolved dependency tree shows hmac at 0.12.1 exactly; any second hmac version is named with its dependent.")
add("QUEUED", H, "Verify the CallOk output-field migration in organelle.rs against the current organelle-host API",
    "The audit records the test-only migration (kit.get(..) → kit.output.get(..)) as NOT compile-verified at its first landing, later re-verified in rollout round 2. Acceptance: organelle.rs compiles and its tests pass against the organelle-host in the current tree; the verdict cites the fresh run, not the audit.")
add("QUEUED", H, "Inventory the soleita crate's record call sites and reconcile with the audit's scope correction",
    "Brutal-audit lane 6 wrote falsification entry F-S1 (soleita scope correction: record() call-site inventory). Acceptance: the call-site list from grep reconciles with F-S1's inventory; new call sites since are named.")
add("QUEUED", H, "Record the soleita crate's secret-scan result over its full tree",
    "Acceptance: the scan tool and its version are named; hits number 0 or each hit is adjudicated in the record (no silent scrubbing).")
add("QUEUED", H, "Record the soleita crate's TODO, FIXME and wont-fix census against the audit's measured zero",
    "AUDIT-APPLICATION R-4 measured zero TODO/FIXME/XXX/HACK and an empty wont-fix list. Acceptance: the fresh grep counts are recorded per marker; any nonzero count lists the lines.")
add("QUEUED", H, "Back up the soleita crate tree into the Drive backup queue with its hash manifest",
    "Cross-reference: Backup and Data owns the per-tree backup items; this is the crate-side landing record. Acceptance: the Drive object id and the manifest hash are recorded and match the preservation manifest.")
add("QUEUED", H, "Verify the restored soleita crate from the Drive backup builds and tests green on a scratch copy",
    "Acceptance: the scratch restore's test count equals the preservation run's count; the scratch copy is outside the estate tree and its location is recorded.")
add("QUEUED", H, "Write the soleita crate preservation certificate reconciling manifest, git HEAD and backup hashes",
    "Acceptance: the certificate names all three hashes and their equality verdict; a mismatch in any leg is stated, not averaged.")
add("QUEUED", H, "Register the soleita crate in the estate registry at its honest state: built, tested, unproductized",
    "Acceptance: the registry entry's state fields match the fresh test run and the triage's BACKLOG verdict; no field claims productization or deployment.")
add("QUEUED", H, "Record the soleita crate's licence and provenance note: a reconstruction in Zack's estate with no external code",
    "Acceptance: the note states the reconstruction provenance (name-only, long-003/004) and the absence of third-party code, checked against the dependency list.")

# ---- Theme I: Crate completion chain (22) ----
I = OWN_C
add("QUEUED", I, "Close the audit R-11 unknown on real sales: search the estate for any sales ledger data file the crate produced",
    "AUDIT-APPLICATION R-11: real sales flowing through the ledger — UNKNOWN. Acceptance: the search covers the workspace by filename and content signature; the verdict (found with counts / not found with coverage) is recorded — not found is a valid close.")
add("QUEUED", I, "Close the audit R-11 unknown on fees: record the fee model the ledger arithmetic assumes, as arithmetic only",
    "R-11 second half: fee/tax correctness UNKNOWN, arithmetic only, no tax advice. Acceptance: the assumed fee inputs are named in code or docs exactly as the arithmetic uses them; the note states no jurisdictional claim.")
add("QUEUED", I, "Test the catalog's content addressing: identical work bytes produce identical ids on re-add",
    "Acceptance: the test adds the same work twice under different titles and asserts one id; it runs in the crate suite and the count is recorded.")
add("QUEUED", I, "Test the catalog's duplicate handling when the same work is added twice unchanged",
    "Acceptance: the behaviour (reject / dedupe / version) is asserted by test and matches the catalog module's documented policy; a mismatch is filed as a defect, not edited silently.")
add("QUEUED", I, "Test the pack builder's series selection rule against a seeded catalog",
    "Acceptance: the seeded catalog has known series membership; the pack output equals the expected id set exactly.")
add("QUEUED", I, "Test the pack builder's medium selection rule against a seeded catalog",
    "Acceptance: the pack output equals the expected id set for the medium rule; mixed-medium works are covered by a named case.")
add("QUEUED", I, "Test the pack builder's price-band selection rule against a seeded catalog",
    "Acceptance: boundary prices (exactly at band edges) are cases in the test; the output set matches the rule as documented.")
add("QUEUED", I, "Test the listing-kit generator's fields against the kit format the spec defines",
    "Spec long-003: title, description, price, hashtags, photo checklist. Acceptance: a generated kit is field-checked against the spec list; missing or extra fields are named.")
add("QUEUED", I, "Test the listing kit's photo checklist for a work with no image record",
    "Acceptance: the kit for an imageless work states the missing photo explicitly; it never emits a placeholder image reference.")
add("QUEUED", I, "Test the sales ledger's net computation against hand-computed cases including fees",
    "Acceptance: at least five hand-computed cases (including a fee-bearing and a zero-fee sale) match the ledger's net to the cent.")
add("QUEUED", I, "Test the sales ledger's versus-asking basis-points computation at boundary prices",
    "Acceptance: cases at asking, above asking and at zero asking are covered; the zero-asking behaviour is asserted, not left to a panic.")
add("QUEUED", I, "Test the sales ledger's append behaviour under a truncated final line",
    "The ledger is append-only JSONL, explicitly not hash-chained (AUDIT R-3). Acceptance: a truncated tail line is detected and handled per documented policy; prior lines remain readable and counted.")
add("QUEUED", I, "Test the sales ledger's behaviour on a missing ledger file: create-or-fail, recorded",
    "Acceptance: the behaviour is asserted by test and documented; silent creation in an unexpected path is a fail.")
add("QUEUED", I, "Test the CLI's error surface for every subcommand with missing arguments",
    "Subcommands: add, list, pack, kit, sold. Acceptance: each exits nonzero with a usage message and writes nothing; the transcript is filed.")
add("QUEUED", I, "Fuzz the catalog JSONL parser with malformed lines and record rejection behaviour",
    "Acceptance: the fuzz corpus (truncated, wrong-typed, empty, oversized lines) is filed; every line is rejected or quarantined — zero silent misparses.")
add("QUEUED", I, "Record the crate's determinism proof: the seeded E2E produces byte-identical outputs across 20 runs",
    "Acceptance: 20 runs of the seeded E2E produce one distinct output hash; any nondeterminism source (time, ordering, randomness) is named.")
add("QUEUED", I, "Write the crate README stating the reconstruction status and the spec's open questions verbatim",
    "Acceptance: the README's status section quotes the spec's LOW CONFIDENCE header and both open questions word-for-word; it does not present the thesis as Zack's design.")
add("QUEUED", I, "Write the crate operator runbook covering add, pack, kit, sold and ledger inspection",
    "Acceptance: every runbook command is executed as written during the manual verification (Theme L) or marked untested with the reason.")
add("QUEUED", I, "Add an integration test target for the crate so test discovery does not rely on embedded modules only",
    "History: filename-only inventory once reported this crate as 0 tests (ledger seq 1402) because tests are embedded #[cfg(test)] modules. Acceptance: cargo test discovers the new integration target alongside the embedded suites; the total count reconciles with the preservation run plus the new tests, itemized.")
add("QUEUED", I, "Reconcile the crate's module layout against the spec's architecture diagram and record each divergence",
    "Spec names lib.rs, catalog.rs, package.rs, release.rs, bin/cli.rs; the tree has pack.rs (not package.rs) plus ledger.rs and organelle.rs. Acceptance: every divergence is a row with a verdict (spec stale / tree drift / deliberate), none silently normalized.")
add("QUEUED", I, "Decide the package.rs versus pack.rs naming divergence between spec and tree as a recorded correction",
    "Acceptance: the correction names which side changes (spec text or file rename) and is applied there only; the other side's history is preserved.")
add("SPECIFIED", I, "Define the crate's done-state: the spec's done definition re-verified end to end or formally superseded",
    "Spec done definition (long-004): working, tested, CLI E2E add→pack→kit→sold→ledger balances. Acceptance: the definition is either re-verified against the current tree with the run recorded, or superseded by a named decision record — it never just fades.")

# ---- Theme J: Organelle `so` execution chain (12) ----
J = OWN_C
add("QUEUED", J, "Verify the soleita organelle manifest against the mapping document's five ops",
    "organelles/MAPPING.md defines ops listing, net, pack, record_sale, ledger_total for the single organelle `so`. Acceptance: soleita.manifest.json's op list equals the mapping's five exactly; any drift is named per op.")
add("QUEUED", J, "Execute the listing op through organelle-host and reconcile its output with the direct library call",
    "Acceptance: same input through both paths yields byte-identical kit output; the receipt ids from the host path are recorded.")
add("QUEUED", J, "Execute the net op through organelle-host and reconcile its output with the direct library call",
    "Acceptance: net and versus-asking figures match the library computation to the cent and basis point on the seeded sales.")
add("QUEUED", J, "Execute the pack op through organelle-host and reconcile its output with the direct library call",
    "Acceptance: the packed id sets are identical across both paths for each selection rule (series, medium, price band).")
add("QUEUED", J, "Execute the record_sale op through organelle-host and reconcile the ledger write",
    "Acceptance: exactly one ledger line is appended per host call, its content equals the library-path record, and the returned totals match.")
add("QUEUED", J, "Execute the ledger_total op through organelle-host and reconcile the totals",
    "Acceptance: the host-path total equals a hand sum of the seeded ledger file; the file is unmodified by the read (hash before = hash after).")
add("QUEUED", J, "Test the record_sale capability gate: the op refuses without the soleita.ledger.write capability",
    "Acceptance: a call without the capability fails closed with the gate's error and the ledger file is byte-identical afterwards (hash compared).")
add("QUEUED", J, "Test the organelle's path gate: record_sale rejects parent-directory escapes",
    "The mapping records a `..`-rejecting path gate. Acceptance: escape attempts (relative, absolute, symlinked) are each rejected; rejections are receipted, not silent.")
add("QUEUED", J, "Reconcile the execution.json record against a fresh five-op execution run",
    "Acceptance: the fresh run's op results match execution.json's recorded results or every difference is named with its cause (API migration, data change).")
add("QUEUED", J, "Record the organelle's valence evidence: why Candidate stands or what promotes it",
    "Mapping verdict: Candidate, because two ops touch caller filesystem state though the three pure ops are individually Proven. Acceptance: the evidence restates the per-op mutation classes from the fresh runs; valence changes only on this evidence.")
add("QUEUED", J, "Register the so organelle in the capability registry with its measured state and no promotion",
    "Registry states stay distinct: advertised / installed / reachable / proven. Acceptance: the registry entry's state matches the execution evidence exactly; the entry cites the run ids.")
add("QUEUED", J, "Write the organelle consumer note: how another estate tool calls the five ops",
    "Acceptance: the note gives a worked call per op with the capability requirement marked on record_sale; each example is executed during Theme L manual verification.")

# ---- Theme K: The name question — Zack-decision records, GATED (8) ----
K = OWN_Z
add("SPECIFIED", K, "Record Zack's verdict on the spec's first open question: is 'solo creator release engine' the right reading of Soleita",
    "GATED on Zack; this lane and no agent decides it. Spec long-003 asks verbatim: 'Is \"solo creator release engine\" the right reading of Soleita at all?' Acceptance: Zack's verdict is recorded verbatim with date; until then the crate's thesis stays labelled reconstruction, everywhere.")
add("SPECIFIED", K, "Record Zack's answer on the spec's second open question: what was actually in Soleita, if anything beyond the name",
    "GATED on Zack. Spec long-003 asks verbatim: 'What was actually in it, if anything beyond the name?' Acceptance: the answer is recorded verbatim; any artifacts he names become recovery items with the answer as their source.")
add("SPECIFIED", K, "Record Zack's decision on whether the crate and the festival are related, unrelated, or one is renamed",
    "GATED on Zack. Acceptance: the decision is recorded verbatim; if a rename is chosen, the rename items are spawned from this record and the old name's history is preserved, not rewritten.")
add("SPECIFIED", K, "Record Zack's productization decision for the soleita crate from the long-029 triage: productize, backlog or kill",
    "GATED on Zack. The triage draft lists soleita under 'needs his input' and BACKLOG. Acceptance: his decision is recorded verbatim and the triage draft is updated to match; the draft's CANDIDATE routes are never treated as decisions before this.")
add("SPECIFIED", K, "Record Zack's decision on the festival programme's owner process and next-tranche authority",
    "GATED on Zack. The website/GIS pages were authored by a sibling process as initial tranches. Acceptance: the owning process and who may authorize the build tranches are recorded verbatim.")
add("SPECIFIED", K, "Record the naming disposition if the verdict splits the referents: which referent keeps the name Soleita",
    "GATED on Zack; depends on the referent-relationship decision. Acceptance: the disposition names the keeper and the other's new name or descriptor; board and registry records are updated from this record only.")
add("SPECIFIED", K, "Record Zack's decision on Georgia's engagement: the ask, the channel and the approval for first contact",
    "GATED on Zack — first contact is a public communication and needs his exact text and go-ahead. Acceptance: the approved ask text is filed verbatim with his approval; no message is drafted as sent, and nothing sends from this item.")
add("SPECIFIED", K, "Record the decision packet assembled for Zack: both referents, both open-question sets, one page each",
    "Acceptance: the packet contains the festival found-state page, the crate found-state page, and the seven decision records above as its contents; it invents no options beyond what the records state.")

# ---- Theme L: Cross-references & manual (9) ----
L = OWN_M
add("QUEUED", L, "Cross-reference the CAX ChatGPT-project verification items from the festival facts register and record the link both ways",
    "Acceptance: the facts register names the CAX item ids it waits on; the CAX record gains the back-reference; neither side duplicates the other's work.")
add("QUEUED", L, "Cross-reference the Backup and Data per-tree items covering the longtail tree from the crate preservation chain",
    "Acceptance: the crate's backup landing record and the BKX per-tree item name each other; hash manifests on both sides match.")
add("QUEUED", L, "Cross-reference the Estate Infrastructure registry items from the soleita crate's registry registration",
    "Acceptance: the INX registry items and the crate registration cite each other; state wording is identical on both sides.")
add("QUEUED", L, "Write the Soleita Festival programme manual chapter covering the website and applet lanes",
    "Manual Forge programme. Acceptance: the chapter covers recovery, fact-freeze, build, ticketing and GIS chains in board order and cites item ids; it states the unverified-facts position plainly.")
add("QUEUED", L, "Write the soleita crate manual chapter covering build, test, CLI and organelle ops",
    "Acceptance: the chapter's build and test commands are the ones from the preservation runs; the reconstruction status is stated in the chapter's first section.")
add("QUEUED", L, "Verify every command in the soleita crate manual chapter runs as written",
    "Acceptance: each command's exit status and first output line are recorded; a command that fails is corrected in the chapter and the correction is noted, not hidden.")
add("QUEUED", L, "Record the Soleita board refresh rule: rows re-verify when the registers they cite change",
    "Acceptance: the rule names the trigger registers (verified-facts, content inventory, feature register, preservation certificate) and the rows each trigger touches.")
add("QUEUED", L, "Compile the Soleita programme's open-inputs list: every missing input named with its owner",
    "Acceptance: the list aggregates the fact unknowns, access gaps, map missing inputs and gated decisions; each entry names the person or process who can supply it.")
add("QUEUED", L, "Reconcile the SLX items against the SOW and SOG tranches for double ownership and record zero overlaps",
    "Acceptance: every SOW/SOG item maps to SLX decompositions or an explicit pointer; no SOW/SOG item is re-boarded as an SLX row; overlaps found are recorded and resolved, not waved.")

# ---- Theme M: Release drills (8) ----
M = OWN_F
add("QUEUED", M, "Drill the festival site's launch-day rollback using the recorded snapshot",
    "Acceptance: the drill restores the prior state on the scratch host within the recorded procedure; timings per phase are filed with the transcript.")
add("QUEUED", M, "Drill the GIS applet's release with the organizer review verdict attached",
    "Acceptance: the release package contains the SOG-010 verdict record; a package assembled without it fails the drill's own gate.")
add("QUEUED", M, "Drill the applet's offline package on a device that has never reached the network",
    "Acceptance: the sideloaded package serves the venue extent and text equivalents fully offline; any network call attempted is logged and named.")
add("QUEUED", M, "Drill the ticket-link death on the launch configuration and record the visitor-visible result",
    "Acceptance: with the provider link killed in the launch build, the captured visitor experience matches the Theme E fallback definition; screenshots or transcripts are filed.")
add("QUEUED", OWN_C, "Drill the soleita crate's full E2E from a clean checkout: build, test, add, pack, kit, sold",
    "Acceptance: from the preservation commit alone, the drill reproduces the suite green and the E2E transcript; any step needing estate context beyond the tree is named as a packaging defect.")
add("QUEUED", OWN_C, "Drill the soleita organelle's execution from the registry entry alone, with no tree knowledge",
    "Acceptance: an operator following only the registry entry and consumer note executes all five ops; every place they needed tree knowledge is filed as a note defect.")
add("QUEUED", OWN_M, "Compile the Soleita close-out report: both referents, states by the ladder, unknowns named",
    "Acceptance: the report states per-referent ladder states with their evidence, lists every still-UNKNOWN item by id, and never merges the two referents' states into one figure.")
add("QUEUED", OWN_M, "Sign the Soleita close-out report and record its hash in the programme record",
    "Acceptance: the wsign verification of the report passes and the manifest entry's sha256 matches the report file's sha256.")

# ---- Deterministic gate + emit ----
EXISTING_TITLES = ["Soleita Festival — website + GIS map applet work orders (EXISTING Notion pages)"]
def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft Census Partition Ingest Classify Retry Enumerate Exercise Triage Halt Define Locate Decompose Graph Close Document Harden Process Refresh Build Init Resolve Preserve Compile Identify Confirm Confirm Quarantine Execute Fuzz Cross-reference Back Decide Fix Walk Hash Snapshot Tag Walk""".split())
VERBS |= {"Re-verify", "Re-run", "Re-probe", "Reconcile", "Hash", "Snapshot", "Validate", "Scrub", "Generate", "Preserve", "Correct", "Dispose", "Back", "Cross-reference", "Date-stamp", "Remediate", "Init", "Register"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"SLX-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_slx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
