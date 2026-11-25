#!/usr/bin/env python3
"""Author KTX expansion rows (KTCP 1 -> 200). Wave 16.
Gate: unique IDs KTX-001..199, no normalized-title dup vs NB-KTCP or within set,
verb-first titles, 'Acceptance:' in every Evidence, SPECIFIED/QUEUED only.
Grounding: EXPANSION-KTCP.md found-state section (handoff doc read in full)."""
import json, re

PROJ = "KTCP"
SRC = "Expansion Wave 16"
OWN_F = "Website Dev & GIS — Project Factory (sibling Muse process)"
OWN_M = "main chat"
OWN_Z = "Zack — decision gated (prep by main chat)"

EXISTING_TITLES = ["Kickin The Can Pants (KTCP) — website work order (EXISTING Notion page)"]

ITEMS = []
def add(status, owner, title, evidence):
    ITEMS.append((status, owner, title, evidence))

def norm(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

# ---- Theme A: Record & referent integrity (12) ----
A = OWN_M
add("SPECIFIED", A, "Define the KTCP evidence standard: no client fact boards above UNKNOWN without a named primary source",
    "Primary sources: KTCP-Private-Handoff.md (2026-09-12, Drive source 1QJOg_jzMWPV63iz8vIhBtizL0NrT6ZZ7), client correspondence in Gmail, dated live probes. Acceptance: the standard names the source classes and the ternary labels (proven/claimed/unknown); every KTX evidence text cites it or a named source.")
add("SPECIFIED", A, "Record the keep-private gate: the dandelion-ravewear prototype stays owner-only until asset rights and placeholder fields are approved",
    "Handoff standing instruction: 'Keep this prototype private until those fields and asset rights are approved.' Acceptance: the gate record names both conditions (rights proven per Theme C, fields approved per Themes E/G) and is cited by the launch items in Themes J/K; no KTX item authorizes publication.")
add("QUEUED", A, "Fetch the full text of KTCP-Private-Handoff.md from the hypertimeline store and file it in the programme record with its sha256",
    "Source: hypertimeline DB source 1QJOg_jzMWPV63iz8vIhBtizL0NrT6ZZ7, 14 chunks, read in full by wave 16. Acceptance: the filed copy's chunk count is 14, its sha256 is recorded, and the copy is the citation target for handoff claims across this set.")
add("QUEUED", A, "Fetch the full text of the KTCP website work-order page and file the KTCP-001..010 tranche verbatim in the programme record",
    "Page 42198a9c-4d31-8160-9dd3-fda0e2aaa763, fetched live by wave 16 (last edited 2026-11-23T17:50Z). Acceptance: the filed copy contains all 10 tranche items verbatim and its sha256 is recorded; Theme L maps from this copy.")
add("QUEUED", A, "Compile the KTCP mention census across ledger, memory, workspace and hypertimeline with per-source hit counts",
    "Wave 16 grounding: ledger seq 12395 (logo package) + seq 17797 (board order); memory bank ChatGPT inventory entries; hypertimeline sources name-census = exactly 1 KTCP-named source; workspace filename find = 0 real hits. Acceptance: the census table's counts reconcile with re-run greps; any new source becomes a row, not a silent absorption.")
add("QUEUED", A, "Verify the NB-KTCP pointer row's page id resolves to the KTCP website work-order page",
    "Wave 15 found a pointer-row page-id mis-citation on a sibling project; NB-KTCP cites 42198a9c-4d31-8160-9dd3-fda0e2aaa763. Acceptance: a fresh fetch of that id returns the title 'Kickin The Can Pants — website work order', or the defect is recorded and a correction item spawned.")
add("QUEUED", A, "Record the two ChatGPT project entries 'KTCP' and 'Kicking The Can Pants' as unverified external sources owned by the CAX verification items",
    "ChatGPT's Q2 left KTCP's expansion unknown; CAX-031/032 own opening the interiors, CAX-089/090/181 own the claim verdicts. Acceptance: the record names the CAX items as the owning path; zero ChatGPT claims appear as facts in any KTX evidence text; the two names are not merged.")
add("QUEUED", A, "Record the brand-spelling state: 'Kickin' and 'Kicking' both stand as-recorded per source until the client confirms the preferred spelling",
    "The Notion page and ChatGPT use both spellings; the handoff lists preferred brand spelling as an outstanding client input. Acceptance: the record lists each spelling with its sources; no KTX item normalizes the brand name on its own authority.")
add("QUEUED", A, "Inventory every factual claim in the September handoff and tag each proven, claimed or unknown in a claim register",
    "Claims include commit hashes, photo counts, byte totals, contrast figures, the 403 set and the money state. Acceptance: the register covers every claim sentence in the handoff with a ternary tag and a source pointer; untagged claims number 0.")
add("QUEUED", A, "Reconcile the handoff's four photo counts (16-photo check, 21 Drive references, 23 originals, 26 optimized) into one arithmetic note",
    "The groups overlap and the handoff asserts no unique-artwork total. Acceptance: the note states each group's definition and the known overlaps; the 14-resolve/7-404 split is carried as the reference baseline for Theme C.")
add("QUEUED", A, "Record the DandelionFoxx contact baseline: October 27 2026 reply sent, site link and content details still awaited",
    "Source: ~/memory/people/dandelionfoxx.md (email Oct 16 2026; reply sent Oct 27 2026; open thread = awaiting site link + content details). Acceptance: the baseline cites the people page and dates; every Theme H pack cites this baseline instead of restating contact history.")
add("SPECIFIED", A, "Define the KTX probe evidence format: status, body sha256 and retrieval date for every live or local probe",
    "Acceptance: the format is stated once and used identically by the probe items in Themes C, D and J; a probe result missing any of the three fields does not count as evidence.")

# ---- Theme B: Source-tree recovery (18) ----
B = OWN_M
add("QUEUED", B, "Re-run the exhaustive workspace filename search for the dandelion-ravewear tree and record the verdict with coverage",
    "Wave 16's find over ~/workspace for kickin*/ktcp*/can-pants* names returned only compiler-object hash false positives; the recorded paths ~/workspace/sites/dandelion-ravewear/ and the scratch recovery folder do not exist. Acceptance: the re-run lists every hit with its tree; real tree hits number 0, or each hit is routed into this theme's verification items.")
add("QUEUED", B, "Search the Drive full-backup folders for a dandelion-ravewear tree copy by name",
    "Targets: 'Lucidota Full Backup 2026-11-23' (1I8HfQhF9piDl3fS0ZRqzV-EiAMnsoG4f) and the database backup folder, searched by name field. Acceptance: every name hit is listed with its Drive id and size, or the search is recorded exhausted with the folders named.")
add("QUEUED", B, "Search the estate's git repositories for commit 17a042800984e9fbff5a14c4fe61d3760d0dee14 by object hash",
    "The handoff pins version 3 of the recovered source at this commit. Acceptance: git cat-file verdicts are recorded per repository searched; a found object names its repo and refs, a miss records the repo count searched.")
add("QUEUED", B, "Search the estate's git repositories for commit 784da3920c50a7f73b4b56063e6a175c4fd46454 by object hash",
    "The handoff pins the staged CSS repair at this commit on branch recovery/ktcp-private-review-2026-09-12. Acceptance: git cat-file verdicts are recorded per repository searched; a found object names its repo and refs, a miss records the repo count searched.")
add("QUEUED", B, "Search Drive and the workspace for asset-index.private.json by name and record its location or absence",
    "The handoff cites it at the scratch recovery path, which no longer exists. Acceptance: a located copy's path/id and sha256 are recorded, or the absence is recorded with the searches named; the file is a named missing artifact either way until located.")
add("QUEUED", B, "Search Drive and the workspace for local-verification.private.json by name and record its location or absence",
    "The handoff cites it as the runtime evidence for the September verification. Acceptance: a located copy's path/id and sha256 are recorded, or the absence is recorded with the searches named.")
add("QUEUED", B, "Search the restored trees and estate archives for a dandelion-ravewear copy",
    "Targets: ~/workspace/restored/, the ecosystem-package tarballs, and the Drive-backup staging records. Acceptance: every candidate found is listed with provenance, or the search is recorded exhausted with the archives named.")
add("QUEUED", B, "Probe the owner-only Sites URL and record its status and served-version evidence without accessing owner content",
    "Target: dandelion-ravewear.maroonedpilot.chatgpt.site as recorded in the handoff. Acceptance: the probe records HTTP status, body sha256 and date per the Theme A format; no authenticated or owner-only content is fetched.")
add("QUEUED", B, "Reconstruct the recovery target manifest from the handoff: three Sites versions, the storefront/Story/Care/Studio code, 26 optimized photos",
    "Acceptance: the manifest lists each expected component with its handoff citation; the located tree (when found) is diffed against exactly this manifest in this theme's diff item.")
add("QUEUED", B, "Verify any located tree's version-3 state against commit 17a042800984e9fbff5a14c4fe61d3760d0dee14 by hash",
    "Acceptance: the located tree's HEAD or checked-out tree hash equals the pinned commit, or the delta is recorded commit-by-commit; an unverified tree is never treated as the recovered source.")
add("QUEUED", B, "Verify any located recovery branch against commit 784da3920c50a7f73b4b56063e6a175c4fd46454 by hash",
    "Acceptance: the branch tip equals the pinned repair commit, or the delta is recorded; the branch's undeployed status is re-confirmed against the live site in Theme D.")
add("QUEUED", B, "Recover verify-local.mjs from the located tree or record it as a named missing artifact",
    "The handoff names verify-local.mjs as the 35-check local harness, run within one execution. Acceptance: the file is located with sha256, or its absence is recorded and Theme D's re-run items are re-scoped to a rebuilt harness.")
add("QUEUED", B, "Rebuild the locked dependency installation from the located tree and record the install result",
    "The handoff records a locked dependency installation as part of the September recovery. Acceptance: the install completes from the lockfile with the command and exit status recorded, or the failure is recorded with the lockfile delta named.")
add("QUEUED", B, "Record the source-recovery verdict: located-and-verified, located-unverified or not-located, with the exhausted searches named",
    "Acceptance: the verdict cites this theme's search items one by one; a not-located verdict names every searched surface (workspace, Drive backups, git objects, archives) and routes reconstruction to the handoff-manifest item.")
add("QUEUED", B, "Preserve any located tree as-found into git before any modification",
    "Estate preserve-first rule: the code as found is committed before fixes land on top. Acceptance: the as-found commit hash is recorded and the working tree is clean at preservation; later changes are separate commits.")
add("QUEUED", B, "Export the located tree into the Drive backup queue and record the Drive object id",
    "Acceptance: the backup object id and the tree's sha256 manifest are recorded; the backup is verified by listing, per the estate backup standard.")
add("QUEUED", B, "Diff the located tree against the recovery target manifest and record every delta",
    "Acceptance: the diff covers pages, Studio code and the 26-photo set by name; missing or extra components are listed individually, not summarized.")
add("QUEUED", B, "Inventory the scratch recovery folder 6b84a80337c6 or record its confirmed absence",
    "The handoff cites project/portfolio/ktcp-recovery/ under that scratch id for the asset index and runtime evidence. Acceptance: the folder's contents are inventoried with hashes, or its absence is recorded with the parent paths checked named.")

# ---- Theme C: Asset recovery & rights (30) ----
CF = OWN_F
add("QUEUED", CF, "Hash and verify the Facebook Timeline Cover (no texture) logo file from the Drive package",
    "One of the 6 logo-package files (ledger seq 12395, Drive id 15cek_yXkCQSyMbpliVCpEusJv9PLTBlW). Acceptance: the file resolves; its sha256, byte size and image dimensions are recorded in the logo-package register.")
add("QUEUED", CF, "Hash and verify the Facebook Timeline Cover logo file from the Drive package",
    "Drive id 1XKTgoQKliAuD1-6XWV33Cx_cAT2JkWD4 (ledger seq 12395). Acceptance: the file resolves; its sha256, byte size and image dimensions are recorded in the logo-package register.")
add("QUEUED", CF, "Hash and verify the Logo Color (No Bkgnd) file from the Drive package",
    "Drive id 1u9bi0PrFjqvYN_VsN41r4BcwKIvMUJB1 (ledger seq 12395). Acceptance: the file resolves; its sha256, byte size and dimensions are recorded; its transparency is confirmed by inspection metadata.")
add("QUEUED", CF, "Hash and verify the Logo Vector.ai file from the Drive package",
    "Drive id 1KXvDAd9QALLJnYU7kYcfEz7voa9olFPk (ledger seq 12395). Acceptance: the file resolves; its sha256 and byte size are recorded and its vector format is confirmed from the file header.")
add("QUEUED", CF, "Hash and verify the Logo White (no bkgnd) file from the Drive package",
    "Drive id 1dFNtxjH_4DD48VedUQPAKn5581Wmg28d (ledger seq 12395). Acceptance: the file resolves; its sha256, byte size and dimensions are recorded in the logo-package register.")
add("QUEUED", CF, "Hash and verify the Profile Pic file from the Drive package",
    "Drive id 1VfWgAq_VDupzK9sVHn-4KQdCNyp2we_R (ledger seq 12395). Acceptance: the file resolves; its sha256, byte size and dimensions are recorded in the logo-package register.")
add("QUEUED", CF, "Compile the logo-package provenance record: Digital Alchemy Designs credit and the April 8 2026 forwarding chain",
    "Sources: ledger seq 12395 (email thread 19fd8fc61729e39a) and the handoff's attribution section: package forwarded by DandelionFoxx, credits Blair Sigurbjorn / Digital Alchemy Designs, Victoria BC. Acceptance: the record names the designer, the forwarder, the dates and the 6 file ids; no ownership claim is stated.")
add("QUEUED", A, "Record the logo usage-terms state as UNKNOWN and route the terms request into the client-input chain",
    "No usage terms were recovered with the package. Acceptance: the state is recorded UNKNOWN with the handoff + email as sources; the terms ask appears in the Theme H rights pack and nowhere as an assumed grant.")
add("QUEUED", CF, "Census the /KTCP Drive folder: list all 23 original-photo records with names and byte sizes",
    "Handoff baseline: 23 original-photo records totalling 336,038,087 bytes in the existing /KTCP account folder. Acceptance: the census lists 23 records by name and size and the byte total reconciles to 336,038,087, or each discrepancy is named.")
add("QUEUED", CF, "Re-probe all 21 Drive photo references and record the resolve or 404 verdict per reference",
    "Handoff baseline: 14 of 21 resolve, 7 return 404. Acceptance: the re-probe table gives a dated verdict for each of the 21 reference ids; the resolve count is stated and any change from 14/7 is named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 1 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 2 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 3 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 4 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 5 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 6 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Recover Drive photo 404 reference 7 of 7 or record its loss with the searches named",
    "Acceptance: a replacement resolving id is recorded with its source, or the loss is recorded with the Drive trash, folder and archive searches named.")
add("QUEUED", CF, "Reconcile the 23 folder originals against the 21 referenced set and name the unreferenced originals",
    "Acceptance: the reconciliation names which originals (by filename) sit outside the 21-reference set; the count arithmetic 23 vs 21 is stated, not rounded.")
add("QUEUED", CF, "Map the 26 optimized derivatives to their originals where the asset index allows and name the unmapped",
    "Depends on the asset index (Theme B) or the recovered tree. Acceptance: the mapping table covers 26 derivatives; each is mapped to an original filename or listed unmapped by name; no mapping is guessed.")
add("QUEUED", CF, "Verify the 26 optimized images total 7,382,306 bytes from the recovered asset set",
    "Handoff baseline figure. Acceptance: the summed byte total from the located files equals 7,382,306, or the delta is recorded per file.")
add("QUEUED", CF, "Re-probe the native original-photo transfer path once and record the result against the September 502",
    "The September recovery recorded a native original-photo transfer returning HTTP 502. Acceptance: the retest records status, bytes transferred and date; a repeat failure is recorded as the standing state, not retried in a loop.")
add("QUEUED", CF, "Re-probe the sent-JPG mockup transfer path once and record the result against the September 403",
    "The September recovery recorded a sent JPG mockup transfer returning HTTP 403. Acceptance: the retest records status and date; a repeat failure is recorded as the standing state.")
add("QUEUED", A, "Compile the Sean Bird photo-credit register from the 23 original filenames and the existing site credit",
    "Handoff: the 23 original-photo filenames and the existing site credit identify Sean Bird as photographer. Acceptance: the register lists every credit instance with its location (filename or page); credits are recorded as attribution evidence, not as a license.")
add("QUEUED", A, "Record the photo-license state as unsigned and route the license request into the client-input chain",
    "Handoff: no signed photo license was recovered. Acceptance: the state is recorded UNSIGNED/UNKNOWN; the license ask appears in the Theme H rights pack; no KTX item treats the supplied photos as licensed for public launch.")
add("QUEUED", A, "Record the model-release state per original photo: release recovered or not recovered, with person-presence flags",
    "Handoff: no model release was recovered. Acceptance: all 23 originals carry a release state and a person-presence flag; photos with identifiable people and no release are listed as launch-blocked under the Theme K privacy gate.")
add("QUEUED", A, "Record the client public-launch approval state as not recovered and wire it into the launch gate",
    "Handoff: no client public-launch approval was recovered. Acceptance: the state is recorded NOT RECOVERED; the Theme J launch checklist cites it as an unmet condition.")
add("QUEUED", CF, "Audit the prototype's text wordmark against the supplied logo and record the adoption gap",
    "Handoff: the existing prototype uses a text wordmark, not the supplied colourful KTCP logo. Acceptance: the audit records where the wordmark renders and which supplied file would replace it; the swap itself is gated on the Theme H brand sign-off.")
add("QUEUED", CF, "Verify all 4 sent-video Drive references resolve and record their formats and sizes",
    "Handoff: all six logo and four sent-video Drive references resolve (September baseline). Acceptance: the re-verification records a dated verdict, format and byte size per video reference.")
add("QUEUED", CF, "Inventory the August 13 mockup message attachments in Gmail: 3 JPG and 1 MP4 with ids and sizes",
    "Source: Gmail message 19ff97dd3b8318f3 ('Website mockups', sent Aug 13 UTC). Acceptance: the inventory lists each attachment's filename, id and byte size as served by Gmail; the message body is recorded in Theme I.")
add("QUEUED", CF, "Characterize the unsent draft's 8 PNG attachments at 70 bytes each and record the draft as never delivered",
    "Source: the handoff's scope-and-money evidence ('Some Ideas... also texted you' is a DRAFT). Acceptance: the characterization records the attachment count and per-file size from Gmail and states the draft was not sent; the 70-byte files are not treated as mockup evidence.")

# ---- Theme D: Prototype verification re-run (22) ----
D = OWN_F
add("QUEUED", D, "Re-run the 35-check verify-local harness against the recovered tree in one execution and record the pass count",
    "Handoff: the harness is verify-local.mjs, 35 checks, run within one execution so server and client share a network namespace. Acceptance: the re-run records checks passed of 35 with the failing checks named; a rebuilt harness (if the original is lost) states its check count separately.")
add("QUEUED", D, "Probe the local Home route for HTTP 200 and record its body sha256",
    "September baseline: 5 pages returned HTTP 200 locally. Acceptance: the probe records status, body sha256 and date per the Theme A format.")
add("QUEUED", D, "Probe the local Shop route for HTTP 200 and record its body sha256",
    "Acceptance: the probe records status, body sha256 and date per the Theme A format.")
add("QUEUED", D, "Probe the local Story route for HTTP 200 and record its body sha256",
    "Acceptance: the probe records status, body sha256 and date per the Theme A format.")
add("QUEUED", D, "Probe the local Care and Contact route for HTTP 200 and record its body sha256",
    "Acceptance: the probe records status, body sha256 and date per the Theme A format.")
add("QUEUED", D, "Probe the local Studio route for HTTP 200 and record its body sha256",
    "Acceptance: the probe records status, body sha256 and date per the Theme A format; the probe is of the locally served route only, no admin write is attempted here.")
add("QUEUED", D, "Verify the decode of all 26 optimized photos and record the per-file verdicts",
    "September baseline: all 26 decode successfully. Acceptance: the decode table gives a verdict per file; failures are named by filename, and the pass count is stated as n of 26.")
add("QUEUED", D, "Re-run the existing 16-photo check and record its result against the September baseline",
    "Handoff: the existing sixteen-photo check passed in September. Acceptance: the re-run result is recorded pass or fail with the check's own output; a scope note states what the 16-photo set is relative to the 26 optimized (Theme A reconciliation).")
add("QUEUED", D, "Capture visual inspection notes for 3 representative site images against the September inspection",
    "Handoff: three representative actual site images were visually inspected in September. Acceptance: the notes name the 3 images and record garment visibility and cropping observations per image.")
add("QUEUED", D, "Run the 4 anonymous Studio API calls again and record the 403 verdicts",
    "September baseline: four anonymous Studio API calls returned 403. Acceptance: the re-run records each call's endpoint class and status; any non-403 response is named as a posture change and routed to Theme K.")
add("QUEUED", D, "Measure the staged repair's static contrast on the acid background and verify the 17.13 to 1 figure",
    "Handoff: the repair improved static contrast from 1.06:1 to 17.13:1 on the acid background. Acceptance: the measurement method and the measured ratio are recorded; the figure is confirmed or corrected with the measured value.")
add("QUEUED", D, "Measure the version-3 pre-fix contrast baseline and verify the 1.06 to 1 figure",
    "Acceptance: the baseline is measured on the version-3 tree with the same method as the repair measurement; the pair of figures is recorded together in the repair record.")
add("QUEUED", D, "Diff the repair commit's CSS against version 3 and confirm no product, price, contact or policy text changed",
    "Handoff: the repair is seven CSS lines on branch recovery/ktcp-private-review-2026-09-12, commit 784da392. Acceptance: the diff is recorded line by line; any non-CSS or copy change found is named as a defect against the handoff's claim.")
add("QUEUED", D, "Verify the repair commit is not deployed by probing the owner-only site's served styles",
    "Handoff: the repair 'is not deployed; the existing Site remains owner-only at version 3.' Acceptance: the probe records the served style state per the Theme A format and the deployed version verdict; a deployed repair would be recorded as a state change with its evidence.")
add("QUEUED", D, "Record which harness content came from fallback seed versus source data in the re-run",
    "Handoff runtime limits: HTTP checks used a local server and fallback seed content. Acceptance: the re-run report labels each exercised surface seed or source; no seed-backed result is reported as production behaviour.")
add("QUEUED", D, "Test the entire shop journey by keyboard only and capture the findings",
    "Decomposition of page tranche KTCP-010. Acceptance: the findings list every keyboard trap, unreachable control and focus failure by page, or record a clean pass per page.")
add("QUEUED", D, "Test the entire shop journey on a small-phone viewport and capture the findings",
    "Decomposition of page tranche KTCP-010. Acceptance: the findings record viewport size, per-page layout failures and any horizontal-scroll or tap-target defects by name.")
add("QUEUED", D, "Verify product imagery at phone size without cropping out garment details",
    "Page tranche KTCP-006, phone half. Acceptance: every product image is checked at the phone viewport; cropped-detail cases are named by product and image.")
add("QUEUED", D, "Verify product imagery at desktop size without cropping out garment details",
    "Page tranche KTCP-006, desktop half. Acceptance: every product image is checked at the desktop viewport; cropped-detail cases are named by product and image.")
add("QUEUED", D, "Exercise the Studio catalogue-edit path with a scratch record and record whether the write is gated",
    "September state: no authenticated admin writes were exercised. Acceptance: the scratch write attempt records the auth response and whether the change persisted; production data is never touched.")
add("QUEUED", D, "Record the Chromium-absent limitation and the exact missing input for browser-screenshot acceptance",
    "Handoff: Chromium was absent and its download timed out, so no browser screenshots were claimed. Acceptance: the record names the missing input (a working Chromium or an approved screenshot path) and which acceptance items wait on it.")
add("QUEUED", D, "Reconcile the re-run results against the September numbers in a delta table",
    "Acceptance: the table pairs each September figure (5 pages 200, 26 decodes, 16-photo check, 4x403, contrast pair) with its re-run value; every delta is named, none is silently absorbed.")

# ---- Theme E: Catalogue truth (18) ----
E = OWN_F
add("QUEUED", E, "Verify seed product record 1 in source order: name, description, availability and price against client correspondence",
    "Handoff: four seed product records carry names, descriptions, availability and CAD 88/108/148/168 prices not confirmed in client correspondence. Acceptance: each field of record 1 is tagged confirmed (with the message cited) or unconfirmed; the record's own price as found is stated.")
add("QUEUED", E, "Verify seed product record 2 in source order: name, description, availability and price against client correspondence",
    "Acceptance: each field of record 2 is tagged confirmed (with the message cited) or unconfirmed; the record's own price as found is stated.")
add("QUEUED", E, "Verify seed product record 3 in source order: name, description, availability and price against client correspondence",
    "Acceptance: each field of record 3 is tagged confirmed (with the message cited) or unconfirmed; the record's own price as found is stated.")
add("QUEUED", E, "Verify seed product record 4 in source order: name, description, availability and price against client correspondence",
    "Acceptance: each field of record 4 is tagged confirmed (with the message cited) or unconfirmed; the record's own price as found is stated.")
add("QUEUED", E, "Compile the catalogue-gap register: every catalogue field with no client source, counted",
    "Acceptance: the register counts unconfirmed fields by class (names, descriptions, prices, availability, sizes, dimensions) across the 4 records; the total is stated and each class cites its verification item.")
add("QUEUED", E, "Record the size-run state: no size run is confirmed for any seed product",
    "Page tranche KTCP-003 asks for the approved catalogue including sizes. Acceptance: the state is recorded per product as UNCONFIRMED; the size ask is present in the Theme H product-data pack.")
add("QUEUED", E, "Record the dimensions state per seed product as unconfirmed",
    "Acceptance: each product's dimensions field is recorded as present-in-seed or absent, and UNCONFIRMED either way; no dimension is published from seed data.")
add("QUEUED", E, "Record the availability semantics: seed availability values are prototype data, not stock",
    "Acceptance: the record states that seed availability does not represent stock or saleability; any future stock claim requires the client-approved catalogue from the Theme H chain.")
add("SPECIFIED", E, "Draft the enquiry-only lookbook decision record: whether the shop presents as a lookbook until approved product data lands",
    "Gated on the client's answer via the Theme H chain. Acceptance: the record states both branches (lookbook vs full catalogue) and what each requires; no branch is chosen by this item.")
add("QUEUED", E, "Verify the garment care claims per seed product against supplied client copy or flag them absent",
    "Acceptance: per product, each care claim is tagged client-sourced or flagged absent; flagged claims join the Theme G content-truth checklist.")
add("QUEUED", E, "Record the price currency state: CAD as stated in the handoff, unconfirmed by the client",
    "Handoff lists CAD 88/108/148/168. Acceptance: the currency is recorded as handoff-stated and client-UNCONFIRMED; no KTX item converts or republishes the prices as approved.")
add("QUEUED", E, "Inventory every surface where a seed price renders on the prototype into a price-exposure list",
    "Acceptance: the list names each rendering surface (page, component) per price; the list is the fix target if the catalogue changes or the lookbook branch is chosen.")
add("SPECIFIED", E, "Record the catalogue freeze: no seed value may be edited into a real value without a client source",
    "Acceptance: the freeze record names the field classes it covers and the source classes that can lift it (client correspondence, approved catalogue document); seed edits for testing happen only on scratch records.")
add("QUEUED", E, "Prepare the product-data request pack: names, descriptions, prices, sizes, dimensions and availability",
    "Prep only, routed through the Theme H chain. Acceptance: the pack asks for exactly the gap register's unconfirmed fields, per product, with the seed values shown as unconfirmed placeholders or omitted per the pack's stated choice.")
add("QUEUED", E, "Verify the Shop page's product ordering and images against the 26-photo set and record mismatches",
    "Acceptance: each displayed product is matched to its photo(s) in the optimized set; mismatches (wrong image, missing image, unlisted product) are named individually.")
add("QUEUED", E, "Record the catalogue provenance: the four records are prototype seed, in the claim register",
    "Acceptance: the claim register carries the seed-origin claim with the handoff as source; the register entry is cited by the freeze and lookbook items.")
add("QUEUED", E, "Test the Studio catalogue-edit flow for one seed record on the recovered tree and record the write path",
    "Scratch only; complements Theme D's auth-gate exercise with the field-level write path. Acceptance: the edited fields, the persistence check and the revert are recorded; the production catalogue is untouched.")
add("SPECIFIED", E, "Define the catalogue acceptance test: every displayed product field traces to a client-approved source row",
    "Acceptance: the test is stated as a traceability check over the live catalogue with a pass threshold of 100% of displayed fields; it is the gate the Shop page must pass before any public launch item proceeds.")

# ---- Theme F: Commerce chain (14) ----
F = OWN_F
add("QUEUED", F, "Inventory all Stripe payment-link slots in the prototype and verify each one is blank",
    "Handoff: all Stripe links are blank. Acceptance: the inventory counts the slots and records each as blank or populated; any populated link found is named as a state change with its target recorded, never exercised with a real payment.")
add("QUEUED", A, "Record the merchant-account ownership state as UNKNOWN and route it into the client-input chain",
    "Handoff input table: who owns the merchant account is an outstanding input. Acceptance: the state is recorded UNKNOWN; the ownership ask appears in the Theme H platform-needs pack.")
add("SPECIFIED", F, "Record the no-live-charge rule: no real payment may be exercised until merchant ownership and client approval exist",
    "Acceptance: the rule is recorded and cited by every commerce test item; test-mode handoffs are the only permitted payment exercises in this set.")
add("QUEUED", F, "Build the Stripe test-mode handoff drill: attach a test payment link to one seed product on the recovered tree",
    "Decomposition of page tranche KTCP-008 (test environment half). Acceptance: the drill records the handoff from product page to the test checkout and back, with statuses per step; no live link or real card is used.")
add("QUEUED", F, "Test the blank-link failure mode: what a visitor hits today when every Stripe link is empty",
    "Acceptance: the visitor-facing behaviour per product is recorded (dead button, error, or silent failure) by name; the finding feeds the lookbook decision record.")
add("QUEUED", F, "Record the newsletter state: no consent or collection exercised, need undecided",
    "Handoff: no newsletter consent/collection was exercised; whether it is needed is an outstanding input. Acceptance: the state is recorded; the need-decision ask is in the Theme H platform-needs pack.")
add("QUEUED", F, "Audit the prototype for live data collection: forms, endpoints and analytics, each recorded",
    "Acceptance: every form and outbound endpoint in the recovered source is listed with what it collects and where it sends; an empty result is recorded as a verified empty, not skipped.")
add("QUEUED", F, "Prepare the checkout-requirements pack: merchant account, currency, tax and shipping inputs",
    "Prep only, routed through the Theme H chain. Acceptance: the pack lists each required input with why it is needed; no values are assumed.")
add("QUEUED", F, "Verify the Care page's returns and refunds placeholder text as shipped in the prototype source",
    "Handoff: the Care page itself labels contact and policy fields placeholders. Acceptance: the placeholder texts are quoted from source with file locations; they are recorded as unapproved copy in the Theme G checklist.")
add("QUEUED", F, "Record the fulfillment-input gap: the 2 to 4 week shipping target is unapproved prototype copy",
    "Handoff lists the 2–4-week shipping target among facts needing owner review. Acceptance: the gap is recorded with its rendering surfaces; the approved target is asked for in the Theme H policies pack.")
add("QUEUED", F, "Test the enquiry path end to end locally and record whether an enquiry reaches a mailbox",
    "Acceptance: the local test records the submission path and its destination; if no working enquiry path exists, that absence is the recorded finding.")
add("SPECIFIED", F, "Define the commerce activation gate: merchant ownership, approved catalogue and approved policies all proven before any link goes live",
    "Acceptance: the gate names its three conditions with their owning themes (F/E/G) and is cited by the Theme J launch checklist; no single condition alone activates commerce.")
add("QUEUED", F, "Inventory the payment-adjacent claims on the prototype: shipping, returns and guarantee copy, into the claim register",
    "Acceptance: every payment-adjacent claim is registered with its surface and verdict (unapproved per the handoff, unless a client source is found and cited).")
add("QUEUED", F, "Record the CMS-need decision as an open client input with the options costed from the recovered code",
    "Studio CMS exists in the recovered code; whether it is needed is a handoff input row. Acceptance: the record states the options (Studio as-is, enquiry-only without CMS, other) with maintenance cost notes from the code; the decision itself stays with the client via Theme H.")

# ---- Theme G: Content truth (18) ----
G = OWN_F
add("QUEUED", G, "Extract every placeholder field on the Care page from source and list each one verbatim",
    "Acceptance: the list quotes each placeholder field with its file location; the count is stated and matches the Care page's own placeholder labels.")
add("QUEUED", G, "Verify the prototype's contact email and domain against client-supplied copy and record the placeholder verdict",
    "Handoff: the contact domain needs owner review and the Care page labels contact fields placeholders. Acceptance: the verdict per contact field is placeholder or client-sourced (with the source cited); the approved contact route is asked for in Theme H.")
add("QUEUED", G, "Verify the Instagram link target on the prototype and record the actual profile as an open input",
    "Handoff: the prototype carries a generic Instagram link. Acceptance: the link's target is recorded as served; the actual profile handle is recorded UNKNOWN until the client supplies it via Theme H.")
add("QUEUED", G, "Audit the manufacturing claims on the Home and Story pages against client sources and flag each unsupported claim",
    "Handoff: manufacturing claims need owner review. Acceptance: each claim is listed with its page and line, tagged client-sourced or unsupported; unsupported claims join the fix list, never silently edited.")
add("QUEUED", G, "Audit the biography claims on the prototype against client sources and flag each unsupported claim",
    "Handoff: biography claims need owner review; approved maker biography/tone is an outstanding input. Acceptance: each bio claim is listed with its surface, tagged client-sourced or unsupported.")
add("QUEUED", G, "Audit the care guidance copy against supplied client copy and flag the absent details",
    "Decomposition of page tranche KTCP-009 (care half). Acceptance: each care statement is tagged supplied or absent-source; the absent set is counted and routed to the Theme H copy pack.")
add("QUEUED", G, "Audit the shipping and returns copy against approved policy inputs and record both as unapproved",
    "Decomposition of page tranche KTCP-009 (policy half). Acceptance: the audit quotes the shipped copy and records its approval state as UNAPPROVED with the handoff as source.")
add("QUEUED", G, "Compile the content-truth checklist for all 5 pages with per-claim verdict counts",
    "Acceptance: the checklist covers Home, Shop, Story, Care + Contact and Studio surfaces with supported / placeholder / unsupported counts per page; the counts sum to the registered claims total.")
add("QUEUED", G, "Verify the brand spelling across the prototype and record every occurrence class of each spelling",
    "Acceptance: occurrences of 'Kickin' and 'Kicking' (and any other variant) are counted by surface; the record feeds the Theme H brand sign-off pack and makes no normalization change.")
add("QUEUED", G, "Record Dandelion's visual references as an open input and define how the punk/graffiti direction gets verified once supplied",
    "Decomposition of page tranche KTCP-005. Acceptance: the record states the reference set is outstanding; the verification method (side-by-side against supplied references) is defined so the check can run the day references land.")
add("QUEUED", G, "Check product readability against the visual direction and record the legibility findings",
    "Page direction is photography-heavy punk/graffiti; the tranche requires preserving character without compromising product readability. Acceptance: per page, text-over-photo legibility is recorded with the failing surfaces named, or a clean pass is recorded per page.")
add("QUEUED", G, "Inventory all prototype copy that names prices, policies or promises into the claim register",
    "Acceptance: every such copy block is registered with surface and verdict; the register total reconciles with the Theme G checklist counts.")
add("SPECIFIED", G, "Record the copy freeze: no placeholder field may be completed by invention; fields stay placeholder until client copy lands",
    "Acceptance: the freeze names the field classes (contact, social, bio, manufacturing, care, policies) and the lifting source class (client-supplied copy via Theme H); invented completions are defects under this record.")
add("QUEUED", G, "Prepare the client-copy request pack: contact, social, biography, manufacturing, care and policy copy",
    "Prep only, routed through the Theme H chain. Acceptance: the pack asks for exactly the flagged-absent fields from this theme's audits, each with its current placeholder quoted.")
add("QUEUED", G, "Verify the Story page's photo credits against the Sean Bird credit register and record mismatches",
    "Acceptance: each credited photo on Story is matched to the Theme C register; missing or wrong credits are named per photo.")
add("QUEUED", G, "Audit the alt text and text equivalents for the 26 optimized photos and record the coverage count",
    "Acceptance: the audit reports n of 26 photos with meaningful text equivalents; photos lacking them are named.")
add("QUEUED", G, "Verify the site wordmark text and record the supplied-logo adoption as a gated swap",
    "Acceptance: the wordmark's text and rendering surfaces are recorded; the swap item states its gate (Theme H brand sign-off plus Theme C terms state) and is not executed by this item.")
add("QUEUED", G, "Reconcile the prior four-page build description against the recovered five-page tree in a route map",
    "The Notion page describes a previous four-page build (Home, Shop, Story, Care + Contact); the handoff's recovered tree has five pages including Studio. Decomposition of page tranche KTCP-004. Acceptance: the route map pairs each prior route with its recovered counterpart and names Studio as the delta.")

# ---- Theme H: Client-input chain — prep only, main-chat gated (16) ----
H = OWN_M
add("QUEUED", H, "Prepare the site-still-desired question pack: is the recovered site still the deliverable, has another replaced it, what feedback exists outside Gmail",
    "Handoff input row 1. Prep only. Acceptance: the pack contains the three questions verbatim-bounded from the handoff, the recovered-status summary it attaches to, and asserts no answer.")
add("QUEUED", H, "Prepare the scope-and-money question pack: remaining work, price and currency, payment basis, revisions and delivery date",
    "Handoff input row 2. Prep only; no figures are asserted anywhere in the pack (Theme I governs the money record). Acceptance: the pack's questions cover all five elements; the pack states the current fee state as unverified.")
add("QUEUED", H, "Prepare the brand sign-off pack: preferred spelling, the supplied logo to use, approved maker biography and tone",
    "Handoff input row 3. Prep only. Acceptance: the pack shows both spellings as-recorded, the 6 logo files by name, and leaves the biography/tone fields blank for the client.")
add("QUEUED", H, "Prepare the photo-selection and rights pack: approved selection, Sean Bird license, model permission and Digital Alchemy logo terms",
    "Handoff input row 4. Prep only. Acceptance: the pack lists the 23 originals by filename for selection, and asks for the license, permissions and terms as documents, not verbal assurances.")
add("QUEUED", H, "Prepare the product-data pack from the catalogue-gap register for client completion",
    "Handoff input row 5; content from Theme E's pack item. Prep only. Acceptance: the pack covers every unconfirmed catalogue field per product, including the enquiry-only lookbook alternative question.")
add("QUEUED", H, "Prepare the contact-route pack: approved business email, actual social profile and domain ownership",
    "Handoff input row 6. Prep only. Acceptance: the pack asks for the three items and records the current prototype values as placeholders beside each ask.")
add("QUEUED", H, "Prepare the policies pack: fulfillment, care, returns and refunds, and legal business details",
    "Handoff input row 7. Prep only. Acceptance: the pack quotes the current unapproved prototype copy per policy area and asks for the approved replacement or an explicit approval of the text.")
add("QUEUED", H, "Prepare the platform-needs pack: checkout, newsletter and CMS need, plus merchant, mailing-list and support ownership",
    "Handoff input row 8. Prep only. Acceptance: the pack asks each need as a yes/no with its ownership follow-up; Theme F's records are cited as the current-state baseline.")
add("QUEUED", H, "Prepare the access-and-handover pack: admin recipients, login method and the post-acceptance maintainer",
    "Handoff input row 9. Prep only. Acceptance: the pack asks for named recipients and a login method per recipient, and names maintenance as an explicit decision, not a default.")
add("SPECIFIED", H, "Record the contact gate: all Theme H packs are prep only; sending belongs to main chat with Zack's exact-text approval",
    "Handoff: 'Next contact belongs to parent.' Gmail rule: sends need exact text plus go-ahead. Acceptance: the gate is recorded and cited by every H pack; no KTX item drafts a message as sent or contacts Dandelion Foxx.")
add("QUEUED", H, "Record what the October 2026 thread already asked and what remains unasked, as the input-chain baseline",
    "Sources: people page (Oct 16 ask, Oct 27 reply requesting site link + content details) and the handoff's Gmail evidence. Acceptance: the baseline separates already-asked (site link, content details) from the 9 handoff rows not yet asked; overlaps are named, not double-asked.")
add("QUEUED", H, "Assemble the owner-review package index: recovered status plus the nine input rows, as a prep artifact for main chat",
    "Acceptance: the index lists the recovered-status evidence (handoff, Theme B verdict, Theme D re-run) and the nine packs by name; it is an index, not a message, and nothing in it is addressed to the client as sent.")
add("QUEUED", H, "Record the feedback-outside-Gmail state as UNKNOWN: no non-Gmail feedback is in the record",
    "Handoff input row 1 asks what feedback was given outside Gmail precisely because the record holds none. Acceptance: the state is recorded UNKNOWN with the searched channels named (Gmail thread complete per Theme I; ledger; memory).")
add("QUEUED", H, "Prepare the visual-references request as part of the brand pack: Dandelion's references for the punk/graffiti direction",
    "Input side of page tranche KTCP-005. Prep only. Acceptance: the request asks for reference images or links and states the readability constraint the direction must keep; it is bundled with the brand pack, not sent separately.")
add("SPECIFIED", H, "Define the input-chain completion test: all nine rows answered from client sources or explicitly declined",
    "Acceptance: the test is stated per row (answered-with-source / declined / outstanding) and the chain counts as complete only at 9 of 9 resolved; partial answers keep their rows outstanding by name.")
add("QUEUED", H, "Prepare the follow-up pack for the still-awaited site link and content details from the October 27 reply",
    "The Oct 27, 2026 reply asked for the site link and content details; the people page records the reply as still awaited. Prep only. Acceptance: the pack references the original ask and the elapsed state factually, in Zack's voice for main chat to approve; it is not sent by this item.")

# ---- Theme I: Money-record integrity (8) ----
I = OWN_M
add("SPECIFIED", I, "Record the money prohibition: no invoice, debt, accepted-fee, royalty, ownership or client-approval claim may be made from the KTCP record",
    "Handoff verbatim boundary: 'Do not claim an unpaid invoice, accepted $50 fee, royalty, ownership or client approval.' Acceptance: the prohibition is recorded and cited by Themes H and M; any future claim requires a client source that does not currently exist in the record.")
add("QUEUED", I, "Verify the August 13 sent message 19ff97dd3b8318f3 in Gmail: attachments and the informal ask, recorded as served",
    "Handoff: the 'Website mockups' message supplied 3 JPG + 1 MP4 attachments and 4 Drive video links and informally asked for '50 bucks'. Acceptance: the verification records the attachment set and the ask text as served by Gmail; no interpretation of the ask as a fee agreement is recorded.")
add("QUEUED", I, "Record the fee state in ternary form: currency UNKNOWN, acceptance UNKNOWN, payment UNKNOWN",
    "Handoff: 'Currency, fee acceptance and payment are unverified.' Acceptance: the three values are recorded UNKNOWN with the handoff cited; no KTX item fills any of them from inference.")
add("QUEUED", I, "Re-verify the thread-completeness claim: no reply appears in the current mockups thread",
    "Handoff: 'No reply appears in that complete current thread.' Acceptance: the re-check records the thread's message count and latest message as served by Gmail on the check date; a reply found is recorded as a state change and routed to main chat.")
add("QUEUED", I, "Record the scope-and-money timeline: April logo creation, August asset chain, September handoff, October contact thread",
    "Events: Apr 8 2026 logo package sent by Digital Alchemy; Aug 6 2026 forwarded + assets requested; Aug 13 2026 mockups sent; Sep 12 2026 handoff; Oct 16/27 2026 DandelionFoxx thread. Acceptance: each event carries its date and source (ledger seq, Gmail id, handoff, people page); no event is dated by inference.")
add("QUEUED", I, "Record the August 6 asset-request message and the received-assets chain into the timeline evidence",
    "Handoff: 'Hector requested assets on August 6 and received a logo package and photos.' Acceptance: the request message is identified in Gmail by id and date, and the received assets are cross-referenced to the Theme C registers.")
add("QUEUED", I, "Verify the draft message's status in Gmail: 'Some Ideas... also texted you' remains an unsent draft",
    "Acceptance: the draft's status is recorded as served by Gmail on the check date; if it has been sent since the handoff, that is recorded as a state change with the sent date, and Theme C's characterization is updated.")
add("SPECIFIED", I, "Record the quoting rule: any future KTCP quote takes its figures only from Theme H answers, never from the seed record or the informal ask",
    "Acceptance: the rule names its two forbidden figure sources (the seed catalogue prices, the '50 bucks' line) and its one permitted source class (client-answered scope-and-money pack).")

# ---- Theme J: Build completion chain (20) ----
J = OWN_F
add("QUEUED", J, "Rebuild the owner-review package from the recovered tree: site, asset index and verification results in one artifact",
    "The September package shape: prototype + asset index + runtime evidence. Acceptance: the rebuilt package contains the Theme B-verified tree state, the Theme C asset registers and the Theme D re-run report; gaps are listed as gaps, not filled.")
add("SPECIFIED", J, "Design the production deploy plan for the prototype with version pinning to the verified tree state",
    "Design only; deployment itself is gated by the launch checklist in this theme. Acceptance: the plan names the target, the pinned commit (v3 or the repair, per the Theme D verdict), the rollback step and the post-deploy probe set.")
add("QUEUED", J, "Exercise the production D1 read path on the recovered configuration and record what records exist versus fallback seed",
    "September state: no production D1 records were exercised; harness content was fallback seed. Acceptance: the read records the record counts found per table or the absence of a production binding, labelled as read-only.")
add("QUEUED", J, "Exercise one authenticated Studio admin write on a scratch deployment and record the auth path",
    "Acceptance: the scratch write records the login method, the write result and the revert; no production admin write is performed.")
add("QUEUED", J, "Test the R2 upload path with one optimized photo on a scratch configuration and record the result",
    "September state: no R2 upload was exercised. Acceptance: the test records the upload status and the retrieved object's sha256 against the source file's.")
add("QUEUED", J, "Build the browser-screenshot set: install Chromium or record the download failure, then capture all 5 pages",
    "Closes the handoff's Chromium-absent gap (Theme D records the missing input). Acceptance: screenshots exist for 5 of 5 pages at a stated viewport, or the install failure is recorded with its error and the item stays open on that named input.")
add("QUEUED", J, "Capture the visual-browser acceptance from the screenshot set against the September inspection notes",
    "Acceptance: per page, the screenshot is compared with the September notes (contrast, cropping, wordmark) and the verdicts are recorded; discrepancies are named per page.")
add("SPECIFIED", J, "Design the custom-domain attachment plan: DNS steps and ownership inputs, execution gated on the domain answer",
    "The domain itself is a Theme H input (contact-route pack). Acceptance: the plan lists the DNS records and registrar steps generically; it executes nothing and assumes no domain name.")
add("QUEUED", J, "Verify the deployed owner-only site's current version against version 3 by served-asset hashes",
    "Acceptance: served assets are hashed per the Theme A format and matched against the v3 manifest; the verdict (still v3 / changed) is recorded with the differing assets named.")
add("QUEUED", J, "Snapshot the recovered tree as a rollback bundle: as-found commit plus repair branch, with its hash recorded",
    "Acceptance: the bundle's sha256 and contents manifest are recorded; the bundle restores both the v3 state and the repair branch state.")
add("QUEUED", J, "Drill the restore: rebuild the site from the rollback snapshot in a clean directory and re-run the harness",
    "Acceptance: the drill records the harness pass count from the clean rebuild and pairs it with Theme D's count; a shortfall is named check by check.")
add("QUEUED", J, "Prepare the post-acceptance maintenance handover checklist from the recovered code",
    "Covers updates, catalogue edits, backups and the maintainer question from Theme H. Acceptance: the checklist names each recurring task with its tool or surface in the recovered code; tasks with no surface are listed as gaps.")
add("SPECIFIED", J, "Define the launch checklist gate: rights proven, catalogue approved, policies approved, contact route live, merchant decided",
    "Acceptance: the checklist states all five conditions with their owning themes (C, E, G, H, F) and the Theme A keep-private gate is cited; launch work proceeds only at 5 of 5 proven.")
add("QUEUED", J, "Test the newsletter path on scratch with consent copy absent and verify it cannot collect",
    "Fail-closed check: with no consent copy and no client decision, collection must be impossible. Acceptance: the test records the submission attempt's result; any collection that succeeds is recorded as a defect.")
add("QUEUED", J, "Audit the recovered tree for secrets and configuration and record the scrub verdict before any repo mirror",
    "Estate secret-scrub gate. Acceptance: the audit lists scanned file classes and hit counts; any hit is recorded by file and class (never by value) and blocks the mirror item.")
add("QUEUED", J, "Publish the recovered tree to a private repository mirror and verify the remote HEAD",
    "Runs only after the Theme B preservation and this theme's scrub verdict. Acceptance: the remote HEAD equals the preserved as-found commit; the verification is a read-back, not the push's own report.")
add("SPECIFIED", J, "Record the deploy freeze: the repair commit does not deploy until the owner-review package is accepted",
    "Handoff state: the repair is staged and undeployed, and no automatic publication was requested or accepted. Acceptance: the freeze is recorded with its lifting condition (owner-review acceptance recorded by main chat); the Theme D not-deployed probe is its standing check.")
add("QUEUED", J, "Verify the recovered lockfile's dependency versions against the September install record",
    "Acceptance: version deltas between the lockfile and the September record are listed per package; an exact match is recorded as such.")
add("QUEUED", J, "Re-run the full local verification after recovery handling and record the final harness count",
    "Acceptance: the final count is recorded beside the Theme D count with any delta named; this is the number the close-out report (Theme M) cites.")
add("SPECIFIED", J, "Design the client preview-access method: how the owner grants and revokes client review access to the owner-only site",
    "Handoff: 'sending its URL alone does not grant the client access.' Acceptance: the design names the grant mechanism, its expiry and its revocation step; no access is granted by this item.")

# ---- Theme K: Privacy & access control (12) ----
K = OWN_F
add("QUEUED", K, "Map the Studio authentication from the recovered code: who can change the catalogue and settings",
    "Decomposition of page tranche KTCP-007. Acceptance: the map names the auth mechanism, the credential holders as recorded (or UNKNOWN), and every settings surface it gates.")
add("QUEUED", K, "Inventory every authenticated surface in the prototype with its auth verdict",
    "Acceptance: Studio pages and API routes are listed with authenticated/anonymous verdicts; the anonymous 403 set from Theme D is reconciled against this inventory.")
add("QUEUED", K, "Verify the owner-only posture of the live Sites deployment with an anonymous probe set",
    "Acceptance: the probe set records per-route anonymous verdicts (status + body sha256 + date); any anonymously readable owner content is named as a defect.")
add("QUEUED", A, "Record the admin-access list state as UNKNOWN pending the Theme H access pack",
    "Acceptance: the state is recorded UNKNOWN with the handoff cited; no admin is added, removed or assumed by any KTX item.")
add("QUEUED", K, "Audit the recovered tree for private files in web-served paths: asset index, verification JSON and handoff artifacts",
    "Acceptance: every private-named file in the tree is listed with whether its path is web-served; a served private file is recorded as a defect with its path.")
add("QUEUED", K, "Verify the 4 Studio API 403 responses are auth denials by response-body inspection",
    "Acceptance: each response body is recorded as an auth denial (or reclassified with its actual meaning); the Theme D posture count is corrected if any response is not a denial.")
add("SPECIFIED", K, "Define the access-grant procedure for client review: named accounts, expiry and revocation",
    "Pairs with the Theme J preview-access design. Acceptance: the procedure states grant, expiry and revocation steps and the rule that access is per-person named, never a shared public link.")
add("SPECIFIED", K, "Record the private-asset handling rule: the 336 MB originals never enter the public bundle; derivatives only",
    "Acceptance: the rule names the original set (Theme C census) and the derivative set (26 optimized) and is cited by the deploy plan; a bundle containing an original is a defect under this rule.")
add("QUEUED", K, "Test the Studio login failure path with wrong credentials on scratch and record the response",
    "Acceptance: the failed-login response (status, message class, lockout behaviour) is recorded; no credential guessing beyond the single scripted failure is performed.")
add("QUEUED", K, "Inventory the third-party services the prototype calls with data-flow notes",
    "Services as found in the recovered code (Sites hosting, D1, R2, Stripe placeholders, any others). Acceptance: each service is listed with what data flows to it; services with no flow are recorded as declared-but-unused.")
add("QUEUED", K, "Verify whether any analytics or tracking ships in the prototype source and record the verdict",
    "Acceptance: the search covers script tags, beacons and SDK imports by name; the verdict is a count (0 = verified none) with the searched patterns listed.")
add("QUEUED", K, "Record the launch privacy gate: photos of identifiable people stay unpublished until model releases exist",
    "Consumes Theme C's per-photo release states. Acceptance: the gate lists the blocked photo count from the release register; the Theme J launch checklist cites this gate under its rights condition.")

# ---- Theme L: Tranche cross-reference (5) ----
L = OWN_M
add("QUEUED", L, "Map page tranche items KTCP-001 to KTCP-003 to their decomposing KTX items and record zero double-ownership",
    "KTCP-001 (repo/URL/revision) maps to Theme B; KTCP-002 (16 photographs, rights, filenames) to Themes C/D; KTCP-003 (approved catalogue) to Themes E/H. Acceptance: the map names the owning KTX items per tranche item; overlaps are recorded as cross-references, not duplicate work.")
add("QUEUED", L, "Map page tranche items KTCP-004 to KTCP-006 to their decomposing KTX items and record zero double-ownership",
    "KTCP-004 (route comparison) maps to Theme G's route map; KTCP-005 (visual references) to Themes G/H; KTCP-006 (imagery sizes) to Theme D. Acceptance: the map names the owning KTX items per tranche item.")
add("QUEUED", L, "Map page tranche items KTCP-007 to KTCP-009 to their decomposing KTX items and record zero double-ownership",
    "KTCP-007 (Studio auth) maps to Theme K; KTCP-008 (Stripe links) to Theme F; KTCP-009 (care/contact verification) to Theme G. Acceptance: the map names the owning KTX items per tranche item.")
add("QUEUED", L, "Map page tranche item KTCP-010 to its decomposing KTX items and record zero double-ownership",
    "KTCP-010 (shop journey by keyboard and small phone) maps to Theme D's two journey items. Acceptance: the map names both items and states the split (keyboard / viewport).")
add("QUEUED", L, "Record the external cross-reference verdicts: CAX owns the ChatGPT verdicts, SDX owns the manual chain, no KTX duplicate exists",
    "CAX-031/032/055/089/090/181 (Cross-AI Excavation) and SDX-152/153/154 (SupDox manual) were boarded by waves 6 and 11. Acceptance: the record names each external item and its owning wave; a title-overlap scan against the KTX set returns 0 duplicates.")

# ---- Theme M: Close-out (6) ----
M = OWN_M
add("QUEUED", M, "Record the KTCP manual chain's input state for the SupDox-owned items SDX-152 to SDX-154",
    "The manual chain is SupDox-owned; this item only supplies its input state. Acceptance: the record states the recovery verdict and the recovered tree's location (or its absence) as the manual's source basis, and is cross-referenced from the SDX items' evidence on request.")
add("QUEUED", M, "Compile the KTCP close-out report: found state, recovery verdict, rights state, catalogue state and input-chain state",
    "Acceptance: the report states each of the five states with its owning theme's verdict cited; unknowns are reported as unknowns and the two referent spellings are never merged.")
add("QUEUED", M, "Sign the KTCP close-out report with pl wsign and record its sha256",
    "Acceptance: the signature verifies with pl wsign op=verify and the sha256 is recorded in the report's board item and the wave record.")
add("QUEUED", M, "Update the NB-KTCP pointer row's evidence with the wave-16 outcome and the close-out pointer",
    "Acceptance: the updated evidence names the recovery verdict, the close-out report and its sha256; the row's SPECIFIED state is unchanged unless the verdict record justifies otherwise.")
add("QUEUED", M, "Record the wave-16 verification result on the board record: SQL counts or the owed recheck with expected counts",
    "Acceptance: the record states Project='KTCP' and Source='Expansion Wave 16' counts as verified live, or records the owed recheck with the expected counts (200 / 199) and the fallback evidence used.")
add("QUEUED", M, "Preserve the KTX row set and the author and post scripts in the notion-board extract as the wave record",
    "Acceptance: rows_ktx.jsonl, author_ktx.py, post_ktx.py and ktx_progress.json are present in ~/workspace/notion-board/extract/ and the row count in the file is 199.")

VERBS = set("""Fetch Parse Search Grep Excavate Check Inventory Reconstruct Record Probe Capture Pin Verify Characterize Assemble Diff Export Map Detect Sign Restore Drill Script Place Run Audit Add Author Write Rebuild Enforce Gate Emit Prove Prepare Reconcile Extract Update Migrate Start Land Template Bundle Test Measure Cut Design Implement Publish Crawl Recover Extend Scaffold Port Deploy Package Wire Read Draft Census Partition Ingest Classify Retry Enumerate Exercise Triage Halt Define Locate Decompose Graph Close Document Harden Process Refresh Build Init Resolve Preserve Compile Identify Confirm Quarantine Execute Fuzz Cross-reference Back Decide Fix Walk Hash Snapshot Tag""".split())
VERBS |= {"Re-verify", "Re-run", "Re-probe", "Reconcile", "Hash", "Snapshot", "Validate", "Scrub", "Generate", "Preserve", "Correct", "Dispose", "Back", "Cross-reference", "Date-stamp", "Remediate", "Init", "Register"}

def main():
    assert len(ITEMS) == 199, f"expected 199 items, got {len(ITEMS)}"
    seen = set(norm(t) for t in EXISTING_TITLES)
    rows = []
    for i, (status, owner, title, evidence) in enumerate(ITEMS, 1):
        sid = f"KTX-{i:03d}"
        assert status in ("SPECIFIED", "QUEUED"), (sid, status)
        first = title.split()[0].rstrip(",")
        assert first in VERBS, (sid, "not verb-first", first)
        n = norm(title)
        assert n not in seen, (sid, "dup title", title)
        seen.add(n)
        assert "Acceptance:" in evidence, (sid, "no acceptance")
        rows.append({"ID": sid, "Title": title, "Project": PROJ, "Status": status,
                     "Owner": owner, "Evidence": evidence, "Source": SRC})
    with open("/home/hatch/workspace/notion-board/extract/rows_ktx.jsonl", "w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")
    spec = sum(1 for r in rows if r["Status"] == "SPECIFIED")
    print(f"GATE PASS: {len(rows)} rows, {spec} SPECIFIED, {len(rows)-spec} QUEUED, unique titles, verb-first, acceptance lines present")

if __name__ == "__main__":
    main()
