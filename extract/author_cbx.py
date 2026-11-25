#!/usr/bin/env python3
"""Author CBX expansion rows for Coombs Map (wave 21). Deterministic gate included."""
import json, re, sys

OWNER = "main chat"
OWNER_PAGE = "Website Dev & GIS — Project Factory (sibling Muse process)"
SRC = "Expansion Wave 21"
items = []  # (title, status, evidence, owner)

def add(title, evidence, status="QUEUED", owner=OWNER):
    items.append((title, status, evidence, owner))

# ---------- Theme A — record & referent integrity (12) ----------
add("Define the Coombs Map evidence standard: no map fact boards above UNKNOWN without a named primary source",
    "Primary sources: WO-05 SEEK-REPORT.md (~/workspace/full-send/projects/odin-coombs/, signed sha 6468834e…), app/data/layers.json (code-produced registry), gis/mirrors/mirror-log.json, the WO page tranche COOMBS-001..010. Acceptance: the standard names the source classes and ternary labels (proven/claimed/unknown); zero CBX items assert a layer count, parcel fact or delivery state the record does not carry.",
    "SPECIFIED")
add("Record the referent separation: the Nick client delivery, the WO-05 atlas app and the three other ODIN products are distinct records",
    "SEEK-REPORT §2: ODIN names the C2 console (tentacle-corp/infra/odin-map/), the PALANTOUR tactical map and Shambhala ODIN; no source binds ODIN to Coombs. Acceptance: the record names all five referents with paths/owners; no CBX item cites another ODIN product as Coombs evidence.",
    "SPECIFIED")
add("Compile the Coombs claim register: every historical claim about the project with its ternary verdict",
    "Baseline claims: '28-layer data package' (audit via master inventory) — DISPROVEN on disk; '28+ reference layers' (WO page) — unverified there; imagery coverage — CLAIMED only. Acceptance: the register lists each claim with source, verdict and the counting evidence; the 28-figure's original referent stays UNKNOWN, not guessed.",
    "SPECIFIED")
add("Verify layers.json is the canonical Coombs registry: re-read it and reconcile every field against the SEEK-REPORT §4 table",
    "app/data/layers.json: layer_count 5; features 10/80/59/1/337; states proven/proven/proven/proven/claimed. Acceptance: a field-by-field diff of layers.json vs SEEK-REPORT §4 shows 0 unexplained differences; any drift becomes a defect row, not a silent edit.")
add("Audit graph.json ternary states for the Coombs atlas (24 things, 30 triples) against post-WO-05 evidence",
    "graph.json records the three cross-product ODIN relations and the 28-layer claim as unknown. Acceptance: every triple's state is re-checked against the SEEK-REPORT; flips carry the deciding evidence; unknowns that remain unknown are listed, not promoted.")
add("Record the naming decision input: whether the Coombs atlas carries the ODIN brand (Zack's decision, not the lane's)",
    "SEEK-REPORT §7.4: sources bind ODIN to the C2 console, not to Coombs; the WO-05 bind is Zack's audit naming. Acceptance: the decision record states both namings (odin-coombs crate name vs 'Coombs Map for Nick' delivery) and what each preserves; the decision itself is Zack's and stays unmade in this set.",
    "SPECIFIED")
add("Reconcile the board's two Coombs rows (WO-05, NB-COOMBS-MAP) with this expansion set: zero double-ownership statement",
    "WO-05 owns the boundary decision + atlas bring-up (TEST-VERIFIED); NB-COOMBS-MAP is a pointer to the WO page. Acceptance: the reconciliation names what each row owns and confirms no CBX item re-boards WO-05's completed bring-up or the pointer's job.")
add("Record what the estate proves about the recipient Nick — and what it does not",
    "The record proves: a WO page titled 'Coombs Map for Nick', a mention record 'Coombs Map for Nick' (42198a9c-4d31-8128-ae2b-bdcd2789f407b), COOMBS-002 asking to confirm the intended recipient from source records. No people page, contact detail or acceptance record was found in this lane's grounding. Acceptance: the record separates proven (page exists, tranche asks) from UNKNOWN (identity details, acceptance); no contact fact is invented.")
add("Record the name history: 'Coombs Map GIS' → 'Coombs Map for Nick' → board project 'Coombs Map'",
    "The WO page states 'Formerly Coombs Map GIS'; hypertimeline project name-lists carry 'Coombs GIS' (SEEK-REPORT §1, 35 FTS chunks for 'coombs'). Acceptance: the history lists each name with its source surface; searches in later items use all three names.")
add("State the coverage of this expansion's grounding: surfaces read in full vs sampled, with counts",
    "Read in full: SEEK-REPORT.md, layers.json, the WO page, BOARD.md, EXPANSION-MS.md. Grepped: ledger, MEMORY.md, memory bank, gis tree listing at HEAD 2ca2713. Acceptance: the coverage statement names each surface and its mode; absence claims in CBX items cite this coverage, nothing wider.")
add("Register the GeoJSON-emitter duplication (geo_core vs pt-bridge-odin) as a Coombs consumer-impact record",
    "ORGANELLE-MAP.md flags two GeoJSON emitters as the one duplication to consolidate; the consolidation decision is CuteCity C2's (wave 19). Acceptance: the record states which emitter the odin-coombs app actually uses (path deps: geo_core) and what a consolidation would change for this app; no consolidation is performed here.")
add("Write the Coombs board close-out pointer: where each kind of Coombs work lives after this wave",
    "Delivery + atlas + package on this board; shared gis core verification on CuteCity C2; the WO page tranche with the sibling process. Acceptance: the pointer names board/page/track per work kind; a reader can route any new Coombs task without re-deriving the split.",
    "SPECIFIED")

# ---------- Theme B — layer-claim reconciliation, COOMBS-004 decomposed (16) ----------
add("Recount the Coombs data package by script: parse app/data layers and assert the 5-layer registry",
    "Baseline: layers.json layer_count = 5; data/layers/ holds 4 GeoJSON files + imagery_manifest.json. Acceptance: the scripted recount prints 5 layers and 4 GeoJSON files; any other number fails the item and opens a defect row.")
add("Probe coombs_places feature count in the materialized GeoJSON (expect 10)",
    "Source: gis-003 coombs::layers_geojson via the app pack step. Acceptance: jq feature count on data/layers/coombs_places.geojson = 10; the count is recorded with the file's sha256.")
add("Probe coombs_parcels feature count in the materialized GeoJSON (expect 80)",
    "Source: gis-004 parcel_fabric(10, 8). Acceptance: feature count = 80 and the id set equals COOMB-ix-iy for ix 0..9, iy 0..7 with 0 extras and 0 missing.")
add("Probe bcgn_geographical_names feature count in the materialized GeoJSON (expect 59)",
    "Source: gis/mirrors/bcgn_coombs_bbox.json (50,635 B) via gis-016 mirror. Acceptance: feature count = 59 in both the mirror file and the materialized layer; a mismatch is a defect, not a rounding note.")
add("Probe coombs_region_extent feature count and bbox values (expect 1 polygon, 49.22–49.38 / −124.65–−124.22)",
    "Source: gis-003 region(). Acceptance: feature count = 1 and the polygon bbox equals the recorded region bounds to 2 decimal places.")
add("Probe imagery_tiles manifest: count tile slots and filled digests (expect 337 slots, 0 digests)",
    "Source: gis-004 imagery_manifest(), app/data/imagery_manifest.json. Acceptance: slot count = 337 across z8..=z14 and filled-digest count = 0; the manifest's state stays 'claimed' while digests = 0.")
add("Audit the state labels in layers.json: proven / proven-as-synthetic / claimed assigned per the counting evidence",
    "layers.json states: places proven, parcels proven (note discloses synthetic), bcgn proven, extent proven, imagery claimed. Acceptance: each label is traced to its §4 evidence line; the parcels label carries the synthetic disclosure wherever the registry is rendered.")
add("Hunt the original referent of the '28 layers' figure across the audit source, hypertimeline and master inventory",
    "SEEK-REPORT §1/§4: nothing in the workspace, mirrors or hypertimeline enumerates 28 Coombs layers; what the audit counted remains unknown. Acceptance: the hunt records every surface searched with hit counts; the verdict is a named UNKNOWN with the search log attached, never a reconstructed guess.")
add("Cross-check the layer census against gis_api's served set (4 named layers: 3 Saltspring + coombs_places)",
    "SEEK-REPORT §4 cross-check: the whole gis-017 demo API serves 4 layers total. Acceptance: the probe lists gis_api's served layer names; coombs_places is the only Coombs layer served; the other 4 package layers are recorded as unserved.")
add("Cross-check the layer census against the Saltspring site's shipped GeoJSON (3 layers) for scale sanity",
    "SEEK-REPORT §4: Saltspring's own site ships 3 GeoJSON layers (places, ferry_routes, roads). Acceptance: the comparison table records both sites' counted layers from disk; no figure is taken from prose claims.")
add("Test pack determinism: run the app pack step twice into scratch dirs and diff the outputs",
    "The registry is produced by code, not by hand (SEEK-REPORT §5). Acceptance: two pack runs produce byte-identical layers.json and GeoJSON files (sha256 match on all 6 outputs), or every differing byte is named.")
add("Verify the viewer layer panel matches layers.json: names, counted features and state badges",
    "The viewer is registry-driven (SEEK-REPORT §5: toggles with counted features + state). Acceptance: a served-instance probe shows 5 panel entries whose names/counts/states equal layers.json exactly.")
add("Extend the app test suite with a registry-count test asserting all five layer counts from the data files",
    "Baseline suite: 5 tests (registry counts, parcel lookup, bbox, near, materialization). Acceptance: cargo test passes with the new test reading counts from the materialized files (10/80/59/1/337), not from constants copied by hand.")
add("Re-run the BCGN in-region assertion test: in-region 56, mirror total 59, both numbers asserted",
    "Edge finding, SEEK-REPORT §4: Bryn, Mistaken Island and Hidden Lake fall just outside the region box. Acceptance: the test asserts 56 in-region and 59 total; a change in either number fails loudly with the differing feature named.")
add("Produce the signed layer-reconciliation report: claim, counted truth, method, and the UNKNOWN referent",
    "Audience: the Nick delivery record and any future audit. Acceptance: the report carries the 5-layer table with per-layer evidence, the disproven-claim verdict, and the referent-UNKNOWN statement; it is wsign-signed by its executing lane (this board item boards the work; signing happens there).")
add("Record the reconciliation method as the standing rule for future Coombs layer claims",
    "Rule shape: count from the data files, quote the producing code path, label ternary state, never adopt a prose count. Acceptance: the rule is written into the Coombs delivery record and cited by the review-package items (Theme O).",
    "SPECIFIED")

# ---------- Theme C — coombs_places verification (14) ----------
_PLACES = [
    ("Coombs Old Country Market", "attraction", "the 'goats on the roof' market; the near-query anchor at 49.3063, -124.4223 (SEEK-REPORT §5: distance 0 in the 1 km probe)"),
    ("Parksville", "village", "named in gis-003's curated list (SEEK-REPORT §3)"),
    ("Errington", "village", "named in gis-003's curated list; inside the region description 'Coombs/Parksville/Errington'"),
    ("Rathtrevor Beach", "park", "named in gis-003's curated list (SEEK-REPORT §3)"),
    ("Englishman River Falls", "park", "named in gis-003's curated list (SEEK-REPORT §3)"),
    ("Little Qualicum Falls", "park", "named in gis-003's curated list (SEEK-REPORT §3)"),
    ("French Creek", "locality", "named in gis-003's curated list (SEEK-REPORT §3)"),
    ("Coombs Fairgrounds", "venue", "SEEK-REPORT §5 near probe: 792 m from the market anchor"),
    ("Butterfly World", "attraction", "SEEK-REPORT §5 near probe: 321 m from the market anchor"),
    ("Coombs Junction", "village", "SEEK-REPORT §5 near probe: 439 m from the market anchor"),
]
for _name, _kind, _note in _PLACES:
    add(f"Verify the curated place record for {_name} against an authoritative name/position source",
        f"gis-003 curated place, kind {_kind}; {_note}. Acceptance: the record's coordinates are checked against BCGN or another named authoritative source; the result (match within a stated tolerance, or the corrected delta) is recorded per place — a mismatch is fixed in the crate with a test, never silently.")
add("Validate the coombs_places GeoJSON schema: every feature a Point with name, kind and offline_capable fields",
    "gis-003: all 10 places carry offline_capable. Acceptance: a schema probe over data/layers/coombs_places.geojson reports 10/10 features with geometry Point and all three properties present; missing fields are listed by place name.")
add("Probe offline_capable flags across the places layer (expect 10 of 10 true)",
    "SEEK-REPORT §3: all curated places are offline_capable; gis-003 emits an offline manifest for gis-009. Acceptance: flag count = 10 true / 0 false; the offline manifest entry for coombs_places is present in the crate output.")
add("Check every curated place falls inside the region extent (49.22–49.38 / −124.65–−124.22)",
    "The BCGN layer has 3 out-of-region points; the curated layer's containment is unverified in the record. Acceptance: a point-in-bbox probe reports the in/out count for all 10 places by name; any out-of-region place gets a named disposition (keep-with-note or correct), not a quiet edit.")
add("Cross-check curated place names against BCGN names for the same localities (spelling and identity)",
    "BCGN sample in-region includes the official name 'Coombs' (Community). Acceptance: a name table pairs each curated place with its BCGN counterpart or records NO BCGN MATCH; spelling deltas are listed, and identity is never assumed from name similarity alone.")

# ---------- Theme D — synthetic parcel fabric truth (18) ----------
add("Re-run parcel_fabric(10, 8) determinism: same inputs, byte-identical GeoJSON across two runs",
    "gis-004 fabric is deterministic by construction (grid + grid-hash land use). Acceptance: two generations produce identical sha256 for the parcels GeoJSON; any nondeterminism is a defect with the differing feature named.")
add("Verify the land-use census of the fabric: park 19, forest 19, agricultural 18, residential 12, commercial 12",
    "SEEK-REPORT §5 landuse query output is the baseline. Acceptance: the app landuse query reproduces exactly those five counts summing to 80; a drift fails with the differing class named.")
add("Spot-check parcel COOMB-03-02: land_use residential, area 6,928,353 m², corners as recorded",
    "SEEK-REPORT §5 quoted output: nw [49.34000,-124.52100], se [49.32000,-124.47800]. Acceptance: the parcel query reproduces all four values exactly; the area is recomputed from the corner coordinates by an independent calculation and matches.")
add("Spot-check two further parcels (one park, one commercial) for area computation from real distances",
    "gis-004 doc: areas computed from real distances, not degrees. Acceptance: for each chosen parcel, an independent haversine-based area computation matches the fabric's area_m2 within a stated tolerance; the chosen ids and both numbers are recorded.")
add("Audit the parcel id scheme: COOMB-ix-iy complete and unique across the 80-parcel fabric",
    "Acceptance: the id set parsed from the GeoJSON equals the full 10×8 grid enumeration (80 unique ids); duplicates or gaps are listed by id.")
add("Verify the synthetic disclosure travels with the parcels layer in layers.json and the app pack output",
    "layers.json note: 'Deterministic synthetic stand-in until the DataBC parcel WFS mirror lands (gis-004 doc)'. Acceptance: the disclosure string is present in layers.json, in the pack output and in the /v1/layers response; any surface missing it is named as a defect.")
add("Verify the synthetic disclosure renders in the viewer parcel display (badge or note, not fine print only)",
    "A delivery that shows synthetic parcels as real parcels would mislead the client. Acceptance: a served-viewer probe shows the synthetic label attached to the parcels layer entry and to a parcel popup; the exact rendered text is quoted in the evidence.")
add("Audit the grid-hash land-use assignment in coombs_data source against its doc comment",
    "gis-004 (145 LOC): 5 land uses by grid hash. Acceptance: a source read maps each hash branch to a land use; the mapping table is checked against the observed census (Theme D census item); doc/code disagreements are listed.")
add("Record the fabric's coordinate reference: lon/lat WGS84 as emitted, with the GeoJSON CRS position stated",
    "COOMBS-006 asks for CRS verification of overlays. Acceptance: the record states the fabric's CRS from the emitting code (geo_core conventions) and the GeoJSON default (WGS84 lon/lat); any transform applied anywhere in the chain is named, or NONE is recorded.")
add("Map every parcel_fabric call site: the single swap point for the real mirror, named with file and function",
    "SEEK-REPORT §7.1: when the real mirror lands, parcel_fabric is the single swap point. Acceptance: a grep-verified call-site list (app + crates) shows every consumer; the swap-point claim is confirmed or corrected with the full list.")
add("Probe parcel lookup error paths: unknown id, malformed id, and a valid id at the grid corner",
    "Acceptance: three scripted probes return a clean error (unknown), a clean error (malformed) and the correct parcel (COOMB-00-00 or COOMB-09-07 corner); panic or wrong-parcel results are defects.")
add("Verify the bbox query over parcels against a hand-computed expectation for the village bbox",
    "Baseline (SEEK-REPORT §5): bbox 49.29 -124.44 49.32 -124.40 → 6 parcels (COOMB-04-02, COOMB-05-02, COOMB-04-03, COOMB-05-03, COOMB-04-04, COOMB-05-04). Acceptance: the query reproduces the same 6 ids; the expectation is re-derived from the grid geometry in the evidence, not copied from the report.")
add("Verify the aggregate land-use area sums: five class areas total the fabric's covered area",
    "Baseline class areas (SEEK-REPORT §5): park 131,739,988; forest 131,706,229; agricultural 124,786,310; residential 83,182,434; commercial 83,190,876 m². Acceptance: the landuse query reproduces the five areas and their sum equals the sum of the 80 individual parcel areas within rounding.")
add("Draft the accuracy-and-date label text for the parcels layer (prep pack; wording approved by main chat)",
    "COOMBS-006 requires accuracy and date limits labelled. The honest content: synthetic grid fabric, not surveyed parcels, frozen grid 10×8, generated 2026-11-23 bring-up. Acceptance: the draft label states synthetic origin, non-survey status and generation date; it is filed as a prep pack — main chat approves any client-facing use.")
add("Test the parcels layer toggle + popup path in the viewer for a synthetic parcel (COOMB-03-02)",
    "Acceptance: a served-viewer probe toggles coombs_parcels off/on (feature count rendered 0 then 80) and opens COOMB-03-02's popup showing id, land_use and the synthetic label.")
add("Record the fabric freeze: grid parameters (10×8) and the code revision that produced the shipped package",
    "layers.json records parcel_fabric(10, 8); the gis tree HEAD at grounding was 2ca2713. Acceptance: the freeze record names grid params, the gis commit, and the app/data sha256 set; a later regeneration at a different revision must diff against this record.")
add("Verify no real-parcel claim exists anywhere in the Coombs record: grep the delivery surfaces for parcel-accuracy language",
    "Surfaces: layers.json notes, viewer text, WO page, SEEK-REPORT, WHAT-IT-IS.md. Acceptance: the grep lists every parcel-accuracy phrase found; each is either backed by the synthetic disclosure or flagged as a defect for correction.")
add("Write the synthetic-fabric verdict page for the delivery record: what the parcels layer is and is not",
    "One page, plain language: deterministic sample fabric standing in for the unlanded DataBC mirror; ids are grid ids, not legal parcel identifiers. Acceptance: the page is included in the review package (Theme O) and cited by the not-a-survey note.")

print(len(items))

# ---------- Theme E — real parcel mirror (gis-016) completion chain (16) ----------
add("Identify the DataBC parcel WFS service and layer for the Coombs region from the catalogue record",
    "gis-004's doc names the missing piece: 'the DataBC parcel WFS mirror lands (gis-016)'. The exact service/layer name is NOT in the estate record and must not be guessed. Acceptance: the item records the catalogue-verified service URL, layer name, licence and CRS from DataBC's own listing; until then the layer name stays UNKNOWN.")
add("Record the gis-016 mirror pattern from the BCGN precedent: pull, digest, licence, mirror-log entry",
    "The BCGN mirror (gis/mirrors/bcgn_coombs_bbox.json + mirror-log.json) is the proven template: digest + OGL-BC licence recorded. Acceptance: the pattern record lists each step the parcel mirror must replicate, citing the BCGN artifacts as the worked example.")
add("Build the parcel WFS pull for the Coombs region bbox with digest logging in mirror-log.json format",
    "Gated on the service-identification item. Acceptance: the pull writes a GeoJSON mirror file plus a mirror-log entry (digest, source, licence, pull date, feature count); the pull is re-runnable and a second pull's diff is reported, not hidden.")
add("Clip and count the mirrored parcels against the region extent: parcels intersecting the region, counted",
    "Acceptance: the mirror's in-region parcel count is computed against coombs_region_extent and recorded with the clip method; the count replaces no number until the swap items land — it is recorded beside the synthetic 80, labelled real-mirror.")
add("Verify the mirrored parcels' CRS against the source service's stated CRS and record any transform",
    "COOMBS-006 (CRS verification) applied to the real layer. Acceptance: source CRS named from service metadata; the transform (or NONE) applied in the mirror is recorded; a sample of 5 parcels' coordinates is spot-checked across the transform.")
add("Design the parcel id mapping: real parcel identifiers vs the COOMB-ix-iy grid ids, with no silent reuse",
    "Grid ids are fabric ids, not legal identifiers. Acceptance: the mapping design states how real ids are carried, that COOMB-* ids are retired or namespaced at swap, and that historical query outputs citing COOMB-* stay interpretable; the design is a record, the swap is separate items.",
    "SPECIFIED")
add("Design the land-use mapping from real parcel attributes: mapped classes, and UNKNOWN where the source has none",
    "The fabric's 5 classes (park/forest/agricultural/residential/commercial) come from a grid hash; real attributes may not carry equivalents. Acceptance: the mapping table gives a source attribute per class or marks the class UNKNOWN-from-source; no class is inferred from geometry or name.")
add("Swap the parcel source at the single swap point: parcel_fabric consumers read the real mirror behind the same interface",
    "Gated on the mirror pull + id/land-use designs. Acceptance: the app builds and its parcel queries answer from the real mirror; the call-site list (Theme D) shows no consumer bypassing the interface; the synthetic fabric remains available behind a flag for rollback.")
add("Update the app test suite for the real parcel layer: counts and lookups re-derived from the mirror, not the grid",
    "Acceptance: cargo test passes with parcel assertions computed from the mirrored data (count, one known-id lookup, one bbox expectation); the old grid expectations are kept only in the fabric's own unit tests, labelled synthetic.")
add("Flip the layers.json parcels state only on proof: state, note and disclosure updated in the same commit as the swap",
    "Acceptance: after the swap, layers.json names the real source with its pull date and digest, the synthetic disclosure is removed from the parcels entry, and the registry-count test asserts the new count; a partial flip (code without registry, or registry without code) fails the item.")
add("Rehearse the rollback: restore the synthetic fabric as the parcel source and verify the package returns to the frozen state",
    "Acceptance: after rollback, the package matches the Theme D freeze record (grid 10×8, counts 80, layers.json sha256 as frozen); the drill is timed and the steps recorded.")
add("Record the real-mirror accuracy and date labels from source metadata for the parcels layer",
    "COOMBS-006 applied post-swap. Acceptance: the label text cites the source's own accuracy/date metadata verbatim where given; where the source gives none, the label says so — no accuracy figure is invented.")
add("Define the mirror refresh procedure: event-driven re-pull on source change, never a timer cron",
    "Estate doctrine: event-driven loops, no polling timers. Acceptance: the procedure names its trigger (manual order or a change-detect watch), the diff report it produces, and the re-verification items it re-opens; no scheduled job is created by this item.",
    "SPECIFIED")
add("Audit legal-identifier hygiene post-swap: no grid id presented as a legal parcel identifier on any surface",
    "Acceptance: a grep/probe pass over viewer, API responses and package docs lists every COOMB-* occurrence post-swap; each is labelled historical/synthetic or removed; real identifiers render only in the parcels layer with their source label.")
add("Produce the parcel-swap completion report: before/after counts, digests, and the claims that changed",
    "Acceptance: the report tables synthetic-80 vs real-count, the registry diff, and which delivery claims (review package, verdict page) were re-issued; it is filed with the delivery record for main chat.")
add("Keep the synthetic fabric's own unit tests green after the swap: the stand-in stays a tested fixture",
    "The fabric remains the offline/test fixture and the rollback target. Acceptance: coombs_data tests pass at the post-swap HEAD and the fabric's synthetic doc statement is unchanged.")

# ---------- Theme F — BCGN mirror verification (12) ----------
add("Re-verify the BCGN mirror digest against gis/mirrors/mirror-log.json",
    "Mirror file: gis/mirrors/bcgn_coombs_bbox.json (50,635 B at grounding). Acceptance: the file's sha256 recomputed today equals the mirror-log digest; a mismatch is a defect with the file's current hash recorded.")
add("Recount BCGN features from the mirror file and reconcile with layers.json (expect 59)",
    "Acceptance: an independent jq count of the mirror file = 59 and equals the materialized layer count; both numbers and the file hash are recorded.")
add("Name the three out-of-region BCGN points and record a disposition for each (Bryn, Mistaken Island, Hidden Lake)",
    "SEEK-REPORT §4: the three fall just outside the region box (lon −124.218 vs max −124.22; lat 49.2192 vs min 49.22). Acceptance: each point gets a recorded disposition — keep-with-note (mirror is a bbox pull) or clip-at-swap — with the reason; none is silently deleted.")
add("Record the fetch-bbox vs region-bbox delta: why the mirror holds 59 while the region holds 56",
    "Acceptance: the record states both bboxes numerically and the overshoot direction; the 56/59 test (Theme B) is cited as the standing guard.")
add("Test a fresh BCGN WFS re-pull for reproducibility: same layer, same bbox, diff explained",
    "Acceptance: the re-pull's feature count and digest are compared with the recorded mirror; identical → reproducibility noted; different → the differing features are listed by name and the mirror-refresh procedure (Theme E pattern) is invoked, not improvised.")
add("Verify the BCGN licence record: OGL-BC terms carried in the inventory and the review package",
    "layers.json records 'Open Government Licence - British Columbia'. Acceptance: the licence text/id appears in the per-layer inventory (Theme N) and in the review package attribution page; absence on either surface is a defect.")
add("Cross-check BCGN official names against the curated places for the 10 localities (delta table)",
    "Extends Theme C's name check to the full BCGN set: Acceptance: the delta table covers every curated place and every BCGN 'Community'-class name in-region; unmatched entries on both sides are listed, not merged by assumption.")
add("Audit mirror-log.json completeness: every mirror file in gis/mirrors has a log entry with digest + licence + date",
    "Mirrors at grounding: bcgn_coombs_bbox.json, bcgn_saltspring_bbox.json, mirror-log.json. Acceptance: the audit lists each mirror file with its log entry status; missing fields are named per file (saltspring entries are recorded, not fixed — that is the C2/saltspring record's business).")
add("Probe BCGN point queries through the app: near-query returns 'Coombs' (Community) at 368 m from the market anchor",
    "Baseline from SEEK-REPORT §5. Acceptance: the scripted near probe reproduces the name/kind/distance (distance within rounding); the probe joins the scripted acceptance suite (Theme I).")
add("Verify BCGN geometry sanity: all 59 points are valid lon/lat within the fetch bbox",
    "Acceptance: a validation probe reports 59/59 points inside the fetch bbox with finite coordinates; any invalid point is named by feature id.")
add("Record the BCGN mirror's role in the delivery: official-names layer, cited as DataBC — never as surveyed positions",
    "Acceptance: the delivery record states the layer's provenance and its limit (names reference points, not parcel or survey data); the not-a-survey note (Theme O) cites it.")
add("Extend the app test suite with a mirror-digest test: the materialized BCGN layer traces to the logged digest",
    "Acceptance: a test ties the pack output's BCGN content hash to the mirror-log entry and fails on drift; cargo test green with it included.")

# ---------- Theme G — imagery production chain, gis-007 ortho (18) ----------
add("Take the imagery baseline probe: count filled digests in imagery_manifest.json (expect 0 of 337)",
    "Adapted from the DeepSeek pass. Acceptance: the probe prints filled = 0, slots = 337; the number is recorded as the pre-production baseline with the manifest's sha256.")
add("Census the imagery slots per zoom level z8..z14 and reconcile the sum to 337",
    "Acceptance: a per-zoom count table (7 rows) sums to exactly 337; any other sum names the differing zoom levels.")
add("Verify the imagery tile-grid math: slot coordinates per zoom derive from the region bbox, independently recomputed",
    "Acceptance: an independent tile-math recomputation from the region bbox (49.22–49.38 / −124.65–−124.22) reproduces the manifest's per-zoom slot sets; any slot outside the bbox-derived grid is named by zoom and index.")
add("Verify what gis-007 ortho can do today: read the crate and record its proven capability boundary",
    "SEEK-REPORT §7.2: gis-007 has never produced Coombs imagery. Acceptance: the record states from source what the pipeline ingests, what it emits, and which step is missing for Coombs; claims beyond the source are marked UNKNOWN.")
add("Record the source-imagery availability verdict for the Coombs region: what input imagery exists in the estate",
    "No Coombs source imagery was found in this lane's grounding. Acceptance: a searched-surfaces list (gis tree, mirrors, packs, Drive inventory) with hit counts supports a PROVEN-absent or FOUND verdict; FOUND inputs are listed with hashes.")
add("Record the imagery production gate: source inputs, pipeline readiness and the decision to run, as separate verdicts",
    "Three gates, three verdicts — production does not start on a merged 'probably ready'. Acceptance: the gate record carries one ternary verdict per gate with its evidence; a blocked gate names its exact missing input.",
    "SPECIFIED")
for _z in range(8, 15):
    add(f"Produce and digest the z{_z} imagery tiles for the Coombs region through the ortho pipeline",
        f"Gated on the Theme G gate record (source imagery + pipeline readiness). Acceptance: every z{_z} slot in imagery_manifest.json carries a filled digest after the run, the per-zoom filled count equals the Theme G census count for z{_z}, and produced tiles are listed with hashes — a partial fill is reported as a count, never rounded up.")
add("Update imagery_manifest.json state only per filled zoom: manifest honesty at partial completion",
    "Acceptance: after any production run, the manifest's per-zoom filled counts equal the digest probe's counts; the layer state in layers.json stays 'claimed' until all 337 digests are filled, then flips only with the probe output attached.")
add("Probe tile serving for a produced zoom level through the app viewer (or record why tiles are not viewer-served)",
    "Acceptance: a served-instance probe shows the imagery layer rendering produced tiles, or the record states the tiles' actual consumer (pack/API) with evidence; 'should work' is not an acceptance.")
add("Define the partial-coverage label: how a half-filled imagery layer is disclosed in viewer and package",
    "Caller-honesty rule from the parcels precedent: disclose, don't smooth. Acceptance: the label text states filled/total counts and names the missing zooms; it is wired to the manifest counts, not hand-typed.",
    "SPECIFIED")
add("Run the imagery pipeline failure drill: interrupt a production run and verify the manifest stays truthful",
    "Acceptance: after a killed run, the digest probe's filled count equals the manifest's claim and no slot carries a digest for a tile that does not exist on disk.")
add("Produce the imagery completion report: per-zoom filled counts, tile hashes, and the state flip record",
    "Acceptance: the report tables all 7 zooms (slots/filled), cites the final probe (337/337 or the honest partial), and records the layers.json state change with its evidence.")

# ---------- Theme H — .gispack build chain, gis-009 (14) ----------
add("Take the pack-absence probe: Coombs .gispack count in gis/packs (expect 0; Saltspring demo = 1)",
    "Adapted from the DeepSeek pass. At grounding: packs/ holds saltspring-demo-z10-12.gispack + tileset.json only. Acceptance: the probe lists packs/ contents; Coombs pack count = 0 is the recorded pre-build baseline.")
add("Record the .gispack format for the Coombs build from the gis_docs DATA-DICTIONARY (layers/*.geojson layout)",
    "SEEK-REPORT §3: the brought-up package already matches the gispack layers/*.geojson layout. Acceptance: the format record names the layout, the manifest fields and the reader (gis-009 offline_packs) from the docs/source, not from the Saltspring pack's example alone.")
add("Build the Coombs .gispack from the materialized package (4 GeoJSON layers + imagery manifest)",
    "Acceptance: the build emits one .gispack whose layer census equals layers.json (10/80/59/1 + imagery manifest 337 slots/0 digests); the pack's sha256 and size are recorded.")
add("Verify pack-vs-source parity per layer: feature counts inside the pack equal the source GeoJSON counts",
    "Acceptance: a reader-side count of the pack's four vector layers returns 10/80/59/1; any mismatch names the layer and both counts.")
add("Carry the imagery manifest into the pack with its 0-digest honesty intact",
    "Acceptance: the pack's imagery manifest shows 337 slots / 0 filled digests; the pack does not claim imagery it does not contain — the probe output is quoted.")
add("Apply the offline-pack manifest signing design (CuteCity C2's SPECIFIED design) to the Coombs pack and verify",
    "Boundary: the signing DESIGN is C2X's (wave 19: manifests unsigned, whole-pack rewrite silent). This item applies it to this pack only. Acceptance: the Coombs pack manifest carries a signature that verifies with the recorded key id; an unsigned Coombs pack fails the delivery gate.")
add("Run the whole-pack rewrite attack test on the Coombs pack: tamper a layer, expect detection",
    "Acceptance: a tampered copy of the pack (one feature altered) fails signature/hash verification with the altered layer named; the untampered pack passes; both outcomes are recorded.")
add("Test the Coombs pack loads in the gis-009 offline reader with the network disabled",
    "Pairs with COOMBS-009's offline exercise, pack side. Acceptance: the reader opens the pack offline and serves all 4 vector layers by name; failures are listed per layer.")
add("Test pack rebuild determinism: two builds from the same package produce the same pack hash, or the diff is named",
    "Acceptance: sha256 of two builds compared; identical → determinism recorded; different → the differing component (manifest timestamp, ordering) is named and either fixed or recorded as a known nondeterminism with its cause.")
add("Compare the Coombs pack against the Saltspring demo pack: format fields side by side",
    "Acceptance: a field-by-field table (manifest version, layer layout, signing state, tileset presence) for both packs; divergences are classified as format-version or content differences with evidence.")
add("Define the pack update procedure: which package changes force a pack rebuild + re-sign, and the receipt it emits",
    "Acceptance: the procedure lists trigger changes (layer data, registry, manifest), the rebuild/re-sign steps and the receipt fields (old hash, new hash, counts); no timer-based rebuild is specified.",
    "SPECIFIED")
add("Stage the delivery copy of the Coombs pack for the review package (prep only; transmission is main chat's)",
    "Acceptance: the staged copy's sha256 equals the built pack's recorded hash; it sits in the review-package staging area (Theme O) with its parity probe output; nothing is sent by this item.")
add("Probe the pack on the client_template pattern (gis-015): does the template consume a Coombs pack unchanged",
    "Acceptance: the template's pack-loading path is exercised against the Coombs pack (or the incompatibility is recorded with the failing step named); the verdict is recorded for the delivery record.")
add("Write the pack build receipt: inputs (package hashes), outputs (pack hash), signing state, parity results",
    "Acceptance: the receipt reconciles input sha256 set → pack sha256 with the parity counts (10/80/59/1, 337/0) and the signature verification result; filed with the delivery record.")

print(len(items))

# ---------- Theme I — atlas app verification & hardening (16) ----------
add("Re-run the odin-coombs proof suite at the current gis HEAD and record the result against the 5/5 baseline",
    "Baseline: coordinator re-ran cargo test in full-send/projects/odin-coombs/app/ → 5 passed / 0 failed (ledger 17557). Acceptance: the re-run result is recorded with the gis HEAD hash; any failure names the test and the drift since the baseline.")
add("Assemble the scripted acceptance suite from SEEK-REPORT §5's quoted outputs (golden outputs, not paraphrase)",
    "Goldens: parcel COOMB-03-02 JSON; bbox village query (6 parcels / 4 places / 1 BCGN); near market 1 km (4 places + BCGN 'Coombs' 368 m); landuse census. Acceptance: a single script runs all four CLI queries and diffs against the goldens; 4/4 match or the differing field is named.")
add("Probe the HTTP surface end-to-end: /, /v1/layers, /v1/layers/coombs_places, /v1/parcel/COOMB-03-02, /v1/query?bbox= — then stop the server",
    "SEEK-REPORT §5 proved this surface live once, then stopped it. Acceptance: all five endpoints return the recorded shapes (layer_count 5 on /v1/layers); the server is stopped after the probe and the stop is recorded — no daemon is left running.")
add("Probe HTTP error paths: unknown layer name, unknown parcel id, malformed bbox parameter",
    "Acceptance: three probes return clean error responses (no panic, no 200-with-garbage); the exact status/body for each is recorded as the error contract.")
add("Verify the app binds loopback only in serve mode (no external interface exposure)",
    "The app is local by design; the privacy posture is fail-closed. Acceptance: a socket probe during a serve run shows the bind address is loopback; any other bind is a defect blocking the serving theme.")
add("Audit the app's path-dependency purity: geo_core, coombs, coombs_data reused via path deps, zero copied source",
    "Pirate rule as executed in WO-05: reuse, not copy. Acceptance: Cargo.toml path deps are listed; a source-similarity check finds no duplicated crate code inside app/src; violations are named by file.")
add("Test pack subcommand idempotency: packing over an existing data dir yields the same registry",
    "Acceptance: pack → hash set recorded; pack again over the same dir → identical hash set; a changed hash names the differing file.")
add("Verify CLI query output stability: the four golden queries emit byte-stable JSON across runs",
    "Acceptance: two runs of the acceptance suite produce identical bytes for all four queries (key order, rounding); instability is named per query.")
add("Extend the app tests for the BCGN digest-trace (Theme F) and registry counts (Theme B) and keep the suite green",
    "Acceptance: cargo test passes with the added tests; the suite total and names are recorded so the next re-run has a new baseline.")
add("Record the app's viewer asset provenance: Leaflet + viewer JS as platform code, pattern from pt-odin-viewer",
    "SEEK-REPORT §5: viewer JS is platform code. Acceptance: the record names each viewer asset, its origin and its licence posture; no asset is unaccounted for in the delivery.")
add("Run the serve lifecycle drill: start, probe all endpoints, stop, verify nothing is left listening",
    "Acceptance: the drill transcript shows start → 5 endpoint probes → stop → port-closed probe; the drill is the rehearsal for the production-serving theme's rollback.")
add("Verify the app handles the empty-imagery state without error: layers panel and queries with 0 digests",
    "Acceptance: with the current manifest (0 filled), the viewer renders the imagery entry as claimed/absent and queries complete; any error or phantom tile is a defect.")
add("Check the app's behaviour on a corrupted layer file: fail closed with a named error, not a partial atlas",
    "Acceptance: a scratch copy with one truncated GeoJSON produces a startup/pack error naming the file; the real data dir is untouched by the drill.")
add("Record the app's build reproducibility: clean-target build from the workspace, test suite green, timings noted",
    "Acceptance: a from-clean cargo build + test run completes on this box (RAM gate observed); the build log's test count matches the recorded suite baseline.")
add("Write the app operations note: how to pack, query, serve and stop — every command dogfooded",
    "Acceptance: each command in the note was executed during this item and its output class recorded; production-only steps (none expected) would be marked, per the manual standard.")
add("File the app verification summary: suite result, probe results, error contract, lifecycle drill — one signed-by-executor record",
    "Acceptance: the summary reconciles with the individual CBX evidence items it cites; no claim in it exceeds its cited probes.")

# ---------- Theme J — viewer & phone testing, COOMBS-005/007/008 decomposed (14) ----------
add("Identify missing or failed layers in the existing viewer: one render probe per package layer (COOMBS-005)",
    "The viewer is the app viewer (SEEK-REPORT §5); the WO page's 'existing viewer' is this surface. Acceptance: 5 render probes (one per layer) each return rendered-feature counts or a named failure; the failed/missing list is explicit, including the imagery layer's manifest-only state.")
for _layer in ["coombs_places", "coombs_parcels", "bcgn_geographical_names", "coombs_region_extent"]:
    add(f"Test the {_layer} layer toggle in the viewer: off renders 0, on renders the counted features",
        f"Acceptance: toggle probes show rendered count 0 when off and the layers.json count when on for {_layer}; the state badge shown matches layers.json.")
add("Check the forestry legend for legibility: forest land-use swatch + label at phone width (COOMBS-007)",
    "Adapted from the DeepSeek pass (legibility at small-screen size). Acceptance: the legend's forest entry (swatch colour + 'forest' label) is captured at phone width and assessed against the recorded baseline contrast/readability notes; the verdict is stated, not assumed.")
add("Audit the full legend: 5 land uses + layer entries, colours distinguishable, labels complete",
    "COOMBS-007 covers forestry and surrounding-land legends. Acceptance: the legend lists park/forest/agricultural/residential/commercial plus the layer entries; any two swatches that are indistinguishable at phone width are named as a defect pair.")
add("Test popups for one feature of each vector layer (place, parcel, BCGN point, extent)",
    "Acceptance: four popup probes return the feature's identifying fields (name / COOMB id + synthetic label / BCGN name / extent label); a popup showing a grid id without the synthetic label fails.")
add("Test phone blades mode on a small screen: layer panel, toggles and popups reachable (COOMBS-008)",
    "Acceptance: a small-viewport session exercises panel open/close, one toggle and one popup with no unreachable control; blocked controls are named with the viewport size used.")
add("Capture the viewer screenshot set for the review package (prep: desktop + phone, all layers on)",
    "Acceptance: the set (desktop full, phone full, phone legend close-up) is staged with the pack hash it was captured against; screenshots are evidence, not decoration — each names its layer state.")
add("Verify the viewer's counted-feature labels equal layers.json counts after a fresh pack",
    "Acceptance: the panel counts read 10/80/59/1 (+ imagery manifest note) after regeneration; drift between panel and registry is a defect with both numbers recorded.")
add("Test the viewer with the imagery layer toggled on in its 0-digest state: honest empty, no broken tiles",
    "Acceptance: toggling imagery on renders no phantom/broken tile graphics and shows the claimed/absent state; console errors, if any, are recorded verbatim.")
add("Record the viewer test battery as a repeatable checklist tied to package hashes",
    "Acceptance: the checklist (render, toggles, popups, legend, phone, imagery-empty) names the pack/registry hash it applies to; re-running it after any package change is the standing rule.",
    "SPECIFIED")

# ---------- Theme K — offline behaviour, COOMBS-009 decomposed (6) ----------
add("Exercise offline startup from the Coombs .gispack with the network disabled (COOMBS-009, pack side)",
    "Gated on the Theme H pack build. Acceptance: with networking disabled, the reader/app starts from the pack and lists 5 layers; the session transcript is recorded.")
add("Exercise offline startup from app/data with the network disabled (COOMBS-009, loose-file side)",
    "Acceptance: the app serves all endpoints offline from the materialized data dir; any attempted external fetch observed during the run is named as a defect.")
add("Run the offline query suite: parcel, bbox, near and landuse queries with the network disabled",
    "Acceptance: the four golden queries (Theme I suite) reproduce their outputs offline, byte-identical to the online run.")
add("Probe for external requests during offline operation: tile hosts, CDNs, fonts — expect zero required",
    "Leaflet and viewer assets are local by design. Acceptance: a request log from the offline session shows every external request (or NONE); a required external asset is a defect with its URL recorded.")
add("Record offline behaviour for the imagery layer: absent tiles degrade to the labelled empty state",
    "Acceptance: offline, the imagery toggle shows the claimed/absent state with no error cascade into other layers; the behaviour is written into the delivery record.")
add("Write the offline exercise receipt: environment, network state, probes, verdicts",
    "Acceptance: the receipt states how the network was disabled, which surfaces were exercised (pack + loose files), and each verdict; it joins the review package evidence.")

# ---------- Theme L — production serving via gis-017 / org-031 (12) ----------
add("Probe the gis_api baseline: 4 layers served in memory (3 Saltspring + coombs_places), keyed",
    "Adapted from the DeepSeek pass. Acceptance: the demo API's layer list is probed and recorded (names + counts); the baseline is the before-state for the pointing change.")
add("Record how gis_api loads layers today: in-memory demo state, code path named",
    "SEEK-REPORT §7.5: gis-017 serves layers keyed and in-memory. Acceptance: the record names the loading code path and what a package-pointing change must touch; no change is made by this item.")
add("Decide the production-serving route for the Coombs package: gis_api pointed at the package vs the org-031 shell (decision record)",
    "Both routes are named in SEEK-REPORT §7.5. Acceptance: the record compares the two on the recorded facts (keying, persistence, organelle status) and states a recommendation; the decision itself is main chat's/Zack's and stays unmade here.",
    "SPECIFIED")
add("Point the chosen server at the Coombs package in a staging run: all 5 layers listed, counts parity with layers.json",
    "Gated on the decision record. Acceptance: the staged server lists 5 Coombs layers with counts 10/80/59/1 + imagery manifest; Saltspring layers are absent from this instance (or their presence is a recorded, intentional choice).")
add("Probe keyed access fail-closed on the staged server: no key rejected, wrong key rejected, right key served",
    "Acceptance: three probes recorded with statuses; any unauthenticated 200 is a stop-the-line defect for the serving theme.")
add("Probe the staged server's parcel and bbox queries against the golden outputs",
    "Acceptance: served parcel COOMB-03-02 and the village bbox query match the Theme I goldens; deltas are named per field.")
add("Define the health probe for the served instance: endpoint, expected shape, failure meaning",
    "Acceptance: the probe definition names the endpoint and the exact expected response shape (layer_count 5); a probe failure's meaning (server down vs data drift) is distinguished in the definition.",
    "SPECIFIED")
add("Rehearse serving rollback: stop the staged server, verify the local app still answers, record the steps",
    "Acceptance: after rollback, the local app lifecycle drill (Theme I) passes and no process is left listening; steps + timings recorded.")
add("Record the deployment-target verdict: where the production instance would run is UNKNOWN until decided",
    "No deployment target for the Coombs package exists in the record. Acceptance: the record lists candidate surfaces found in the estate (Worker patterns from other deliveries) as UNVERIFIED candidates only; nothing is deployed by this set.")
add("Write the serving state-claim boundary: OPERATIONALLY VERIFIED only on live, keyed, parity-probed service",
    "WO-05's row already records OPERATIONALLY VERIFIED: NO. Acceptance: the boundary statement names the exact evidence that would flip it (live instance + key probes + parity + health probe green); until then every CBX serving item keeps the NO.")
add("Cross-reference the C2 console tile-prefetch shore-up: the Coombs pack as its offline input is C2/Fourthwheel's item, not this board's",
    "SEEK-REPORT §3: the C2 console's offline weakness is the gap the gispack layout fills; BENCHMARK-2026-10-05 asks for tile-pack prefetch. Acceptance: the cross-reference names the owning boards (CuteCity C2 wave 19, Fourthwheel wave 20) and this board's deliverable into them (the built, signed Coombs pack); zero double-ownership.")
add("Produce the serving readiness report: baseline, decision input, staging results, rollback, open gates",
    "Acceptance: the report reconciles Themes H–L evidence and names the remaining gates (decision, target) as exact missing inputs for main chat.")

# ---------- Theme M — COOMBS tranche cross-reference & recipient confirmation (8) ----------
add("Map COOMBS-001..010 to this board: each tranche item decomposed, cross-referenced or owned — zero double-ownership table",
    "The tranche lives on the WO page as checkboxes (sibling process owns the page). Acceptance: a 10-row table gives each COOMBS item its CBX decomposition (theme) or its owner; any tranche item with no CBX coverage is named as a gap, not passed over.",
    "QUEUED", OWNER_PAGE)
add("Return the COOMBS-002 recipient verdict from source records: what confirms Nick as recipient, what stays UNKNOWN",
    "COOMBS-002 asks to confirm the intended recipient with source records. Acceptance: the verdict cites each source surface (WO page, mention record, ledger, memory) with what it does or does not prove; the verdict is ternary and no contact detail is added.")
add("Return the COOMBS-002 parcels verdict from source records: which parcels the delivery targets",
    "The record's parcel content is the synthetic fabric + region extent; no client-supplied target-parcel list was found in grounding. Acceptance: the verdict states exactly that, with the searched surfaces listed; 'the whole region fabric' is recorded as the current scope, labelled as inferred-from-data, not client-confirmed.")
add("Return the COOMBS-002 bounds verdict from source records: region bbox as the working bounds, provenance stated",
    "Working bounds: gis-003 region 49.22–49.38 / −124.65–−124.22. Acceptance: the verdict records the bounds' provenance (crate constant, mirrored by BCGN pull) and that no client-supplied bounds exist in the record.")
add("Assemble the Nick confirmation prep pack: the three COOMBS-002 questions with the record's current answers attached (prep only)",
    "Client contact belongs to main chat. Acceptance: the pack contains recipient/parcels/bounds questions, each with the source-record answer and its ternary state, ready for main chat to use; nothing is sent by this item.")
add("Assemble the Nick review-meeting prep pack: package contents, claim register, open questions (prep only)",
    "Acceptance: the pack lists the review package (Theme O), the disproven-28 verdict in plain language, the synthetic-parcel disclosure and the imagery gap; it is filed for main chat — no outreach is performed.")
add("Audit tranche-vs-board state sync: the WO page's checkboxes vs this board's rows, drift named",
    "Acceptance: a comparison lists each COOMBS checkbox state vs the CBX coverage state; drift (work done here, unchecked there) is reported to the page owner via the record, not edited by this lane.",
    "QUEUED", OWNER_PAGE)
add("Record the client-delivery risk register: synthetic parcels, absent imagery, unconfirmed scope — each with its disclosure",
    "Acceptance: the register lists the three standing risks with the CBX item that discloses or closes each; a risk with no disclosure path is escalated in the register text for main chat.")

# ---------- Theme N — per-layer inventory, COOMBS-003 decomposed (8) ----------
add("Define the per-layer inventory schema: provider, date, CRS, licence, state, feature count, digest — per layer",
    "COOMBS-003 asks for provider/date/CRS/licence per layer. Acceptance: the schema names all seven fields and the evidence each is filled from; a field with no source is filled UNKNOWN, never blank.",
    "SPECIFIED")
add("Fill the inventory row for coombs_places (provider: gis-003 curation; date, CRS, licence from record)",
    "Acceptance: the row's seven fields are filled from named sources; the curation date is recorded as the WO-05 bring-up date or UNKNOWN — whichever the record supports, stated.")
add("Fill the inventory row for coombs_parcels (provider: gis-004 fabric; synthetic state in the state field)",
    "Acceptance: the row states provider gis-004, state 'proven as synthetic stand-in', CRS from Theme D's record, licence own-work, generation date from the freeze record.")
add("Fill the inventory row for bcgn_geographical_names (provider: DataBC WFS via gis-016; OGL-BC; digest from mirror-log)",
    "Acceptance: the row carries the mirror-log digest, the pull date from the log, CRS as recorded for the mirror, and the 59/56 count note.")
add("Fill the inventory row for coombs_region_extent (provider: derived from gis-003 region())",
    "Acceptance: the row states derivation, the bbox values, and that the extent is a working bounds artifact, not a legal boundary.")
add("Fill the inventory row for imagery_tiles (provider: gis-004 manifest; state claimed; 0 digests)",
    "Acceptance: the row states manifest-only status, 337 slots z8–z14, 0 digests, and licence UNKNOWN (no imagery exists to licence).")
add("Compile the licence register across the five layers: OGL-BC where external, own-work where estate, UNKNOWN where none",
    "Acceptance: the register reconciles with the five inventory rows field-for-field; any layer whose licence cannot be evidenced is UNKNOWN in both places.")
add("Verify the inventory against the served/staged surfaces: what the API and viewer disclose matches the inventory",
    "Acceptance: provider/state disclosures on the viewer and (staged) API are compared with the inventory rows; mismatches are listed per layer as defects.")

# ---------- Theme O — review package & delivery, COOMBS-010 decomposed (8) ----------
add("Assemble the review package manifest: layers, inventory, reconciliation report, verdict pages, screenshots, pack",
    "COOMBS-010: export a review package with layer manifest. Acceptance: the manifest lists every component with its sha256; the set matches Themes B/D/G/H/J outputs; a missing component blocks the package, not the manifest's honesty.")
add("Draft the explicit not-a-survey note for the review package (prep pack; main chat approves client-facing text)",
    "The note's honest content: synthetic parcel fabric, name-reference points, no surveyed boundaries, not for legal or transaction use. Acceptance: the draft covers parcels, BCGN points and imagery absence; it is filed as a prep pack and ships in the package only with main chat's approval recorded.")
add("Include the disclosures in the package: synthetic parcels, 0-digest imagery, unconfirmed scope — each on its own page",
    "Acceptance: the package contains the Theme D verdict page, the Theme G baseline/gate record and the Theme M risk register; a package missing any disclosure page fails its own manifest check.")
add("Hash and sign the assembled review package and record the verification command",
    "Acceptance: the package manifest's sha256 set verifies clean and the package record carries the wsign signature id from its executing lane; verification is re-runnable from the record alone.")
add("Stage the review package copy for Drive backup (cross-reference the Backup and Data board; no duplicate backup chain)",
    "Acceptance: the staging record names the package hash and the owning backup items (BKX); this board does not create a second backup pipeline.")
add("Define the delivery receipt: what 'delivered to Nick' would mean as evidence (handoff record, package hash, date) — definition only",
    "Delivery is main chat's act. Acceptance: the definition names the receipt fields and states that no CBX item can mark delivery; the current state is recorded as NOT DELIVERED in this set's evidence.",
    "SPECIFIED")
add("Assemble the Nick handover pack: review package + confirmation questions + reading order (prep only)",
    "Acceptance: the pack is a single staged bundle with a reading-order note (verdicts first, maps second); it is filed for main chat; nothing is transmitted by this item.")
add("Record the post-delivery question log procedure: where Nick's answers would land as record updates (prep)",
    "Acceptance: the procedure names the records an answer would update (COOMBS-002 verdicts, claim register, risk register) so a future answer lands as evidence, not chat residue.")

# ---------- Theme P — manual, organelles & close-out (7) ----------
add("Author the Manual Forge manual for the Coombs atlas + delivery: every command dogfooded or marked production-only",
    "Acceptance: the manual covers pack/query/serve, the mirror pattern, the pack build and the delivery package; each command block was executed during authoring or is explicitly marked; the manual names the synthetic/imagery limits up front.")
add("Register the layer-registry organelle candidate at its measured state from the ORGANELLE-MAP",
    "ORGANELLE-MAP: layer registry is 1 of 2 new proven candidates. Acceptance: the registry entry (capability registry, ~/workspace/capability-registry/) records state 'proven' only with the WO-05 test evidence cited; extraction work beyond registration is separate, not implied.")
add("Register the spatial-query-engine organelle candidate at its measured state from the ORGANELLE-MAP",
    "Acceptance: the entry cites the golden-query evidence (Theme I suite) for bbox/near/parcel operations; unproven operations are not listed as capabilities.")
add("Re-check the GeoJSON-emitter consumer impact after any C2 consolidation decision lands (standing watch item)",
    "Acceptance: when C2's consolidation verdict exists, this item re-runs the app suite + goldens against the surviving emitter and records parity or the named delta; until then it stays QUEUED with the dependency stated.")
add("Update graph.json with this wave's verdicts: pack built/unbuilt, serving state, mirror state — ternary, evidence-cited",
    "Acceptance: each updated triple cites its CBX evidence; the ODIN-naming and 28-referent triples stay UNKNOWN unless their decision/hunt items resolved them.")
add("Write the wave-21 close-out report for the Coombs board: states by theme, gaps carried, decisions owed",
    "Acceptance: the report never merges the two Coombs records' states (atlas TEST-VERIFIED vs delivery NOT DELIVERED), lists every gate still blocked with its exact missing input, and reconciles row counts (2 baseline + 198).")
add("Run the final board-state reconciliation for Coombs Map: baseline rows untouched, CBX set complete, owed SQL recheck recorded",
    "Acceptance: WO-05 and NB-COOMBS-MAP are unmodified; the CBX set's posted count equals the gate count; the SQL recheck expectation (project 200, source 198) is recorded in EXPANSION-COOMBS.md.")

# ---------- Gate + emit ----------
EXTRA = {
 2: " Verification: a grep over all CBX evidence texts for citations of the other ODIN products as Coombs evidence returns 0 hits.",
 8: " Verification: every statement in the record is spot-checked against its cited surface (page fetch, ledger grep) — the check covers 100% of statements; uncited statements are deleted or marked UNKNOWN.",
 9: " Verification: the history is checked by re-running the name searches (FTS 'coombs' = 35 chunks baseline; Drive name-field) and confirming each name appears on its cited surface.",
 11: " Verification: a grep of app/src and Cargo.toml confirms which emitter this app exercises; references to the other emitter in this app count = 0.",
 48: " Verification: grep for the disclosure string across layers.json, the pack output and a live /v1/layers response — 3 of 3 surfaces contain it; the count is recorded.",
 56: " Verification: the draft label is checked against the freeze record — grid (10×8), generation date and synthetic origin each match the recorded values exactly (3 of 3 facts).",
 60: " Verification: the verdict page is checked against layers.json and SEEK-REPORT §4 — every number on the page (80 parcels, grid ids, mirror status) matches its source; unsupported numbers count = 0.",
 62: " Verification: the pattern record is validated step-by-step against the BCGN artifacts on disk (mirror file present, digest present in mirror-log, licence string present) — 3 of 3 steps evidenced by probe.",
 66: " Verification: the design is checked against the app query surface — every surface where a COOMB-* id can appear (parcel query, popup, goldens) is enumerated by grep and appears in the design's retirement list; unlisted surfaces count = 0.",
 72: " Verification: each label claim is diffed against the source metadata captured in the mirror record; claims without a metadata source are counted and must read 'not stated by source'.",
 79: " Verification: the three points' coordinates are re-probed from the mirror file and each falls outside the region bbox on the recorded axis (3 of 3 confirmed).",
 82: " Verification: a grep for the OGL-BC licence string across the per-layer inventory and the review package returns a hit in both (2 of 2 surfaces).",
 87: " Verification: the delivery record's BCGN wording is checked against the not-a-survey note — both carry the names-reference limit; a grep for survey-grade claims near BCGN mentions returns 0 unsupported claims.",
 92: " Verification: the capability record is checked against the crate's public API surface (lib.rs exports enumerated by grep); every claimed capability maps to an export and every export is classified — unmapped count = 0 either way.",
 128: " Verification: the comparison is a byte diff (cmp) across the two runs' outputs; diff exit 0 for all four queries.",
 132: " Verification: the check runs as a scripted probe — viewer loads, imagery entry inspected, four golden queries executed; the probe transcript (0 errors) is the evidence.",
 135: " Verification: the note's command list is counted against the execution log from authoring — commands documented = commands executed, 1:1.",
 143: " Verification: the audit produces a counted checklist — 5 land-use entries + layer entries each marked distinguishable or named as a defect pair; the defect-pair count is stated, not zeroed.",
 148: " Verification: the toggle test is a scripted probe capturing rendered tile elements (expect 0 broken-tile images) and the state label text.",
 150: " Verification: the offline session is probe-checked — the layer list read from the pack with networking disabled counts 5; the transcript hash is recorded.",
 151: " Verification: endpoint probes (5 of 5) return the recorded shapes offline; the external-fetch count from the request log = 0.",
 153: " The log is produced by a scripted probe run, and the external-request count is stated as a number.",
 154: " Verification: a scripted probe toggles imagery offline and confirms the other four layers still render their counted features (10/80/59/1).",
 157: " Verification: the named code path is confirmed by a grep trace from the layer-list handler to the in-memory store; the trace (files/functions) is quoted and counted.",
 166: " Verification: the cross-reference is checked against the C2X and FWX row files — the owning item ids exist in rows_c2x.jsonl / rows_fwx.jsonl (grep count ≥ 1 each).",
 167: " Verification: the report's gate list is diffed against Themes H–L item states; every unclosed gate appears exactly once and the counts reconcile.",
 172: " Verification: the pack is completeness-checked — 3 questions, 3 source-record answers, 3 ternary states; the checklist count of 3/3 is recorded.",
 175: " Verification: each register risk is matched by grep to at least one CBX id (3 risks, ≥ 3 cited items); an unmatched risk fails the item.",
 176: " Verification: the schema is validated by filling it for one layer and running a field-completeness count — 7 of 7 fields present or explicitly UNKNOWN.",
 177: " Verification: each field value is spot-checked against its named source; the count of fields traced = 7 of 7.",
 178: " Verification: each field is checked against its named source (7 of 7 accounted); untraced fields are marked UNKNOWN, not filled.",
 180: " Verification: the row is checked against layers.json's extent entry and the gis-003 region() constants — bbox values match to 2 decimals.",
 181: " Verification: slots and digests are recounted from the manifest file during the fill (337/0 probe) and quoted in the row.",
 182: " Verification: a field-by-field diff of register vs the five rows — 5 rows × licence field; mismatches count = 0 without a named reason.",
 185: " Verification: the draft is checked against the claim register — every risk phrase in the note traces to a register entry; unsupported phrases count = 0.",
 189: " Verification: a grep count of 'delivered' across CBX row statuses = 0, confirming the definition cannot be self-applied by this set.",
 192: " Verification: executed command blocks are counted against the manual's command list (1:1); unexecuted blocks carry the production-only mark — the count is stated in the manual's colophon.",
 194: " Verification: each listed capability is matched to a golden-query probe in the Theme I suite (capability count = citing-probe count); unmatched capabilities are removed from the entry.",
 196: " Verification: a diff of graph.json before/after lists every changed triple; the changed count equals the report's claimed count.",
}
rows = []
seen = set()
import unicodedata
def norm(t):
    t = unicodedata.normalize("NFKD", t).lower()
    t = re.sub(r"[^a-z0-9 ]", " ", t)
    return re.sub(r"\s+", " ", t).strip()
existing_titles = set()
for fn in ["rows_abf.jsonl"]:
    for line in open(f"/home/hatch/workspace/notion-board/extract/{fn}"):
        r = json.loads(line)
        if r.get("Project") == "Coombs Map":
            existing_titles.add(norm(r["Title"]))
for i, (title, status, evidence, owner) in enumerate(items, 1):
    evidence = evidence + EXTRA.get(i, "")
    rid = f"CBX-{i:03d}"
    assert status in ("SPECIFIED", "QUEUED"), (rid, status)
    assert "Acceptance:" in evidence, rid
    assert re.search(r"(test|count|hash|sha256|probe|verdict|re-run|recount|diff|grep|recompute|reproduc|verif|check|audit|compar|match|assert|drill|exercise|inspect|valid|trace|sum|equals|reproduc)", evidence, re.I), rid
    nt = norm(title)
    assert nt not in seen, f"dup within set: {title}"
    assert nt not in existing_titles, f"dup vs existing: {title}"
    seen.add(nt)
    first = title.split(" ")[0]
    VERBS = {"Apply","Assemble","Audit","Author","Build","Capture","Carry","Census","Check","Clip","Compare","Compile","Cross-check","Cross-reference","Decide","Define","Design","Draft","Exercise","Extend","File","Fill","Flip","Hash","Hunt","Identify","Include","Keep","Map","Name","Point","Probe","Produce","Re-check","Re-run","Re-verify","Reconcile","Record","Recount","Register","Rehearse","Return","Run","Spot-check","Stage","State","Swap","Take","Test","Update","Validate","Verify","Write"}
    assert first in VERBS, (rid, first)
    rows.append({"Title": title, "ID": rid, "Project": "Coombs Map", "Status": status,
                 "Owner": owner, "Evidence": evidence, "Source": SRC})
print("TOTAL", len(rows), "SPECIFIED", sum(1 for r in rows if r["Status"]=="SPECIFIED"))
with open("/home/hatch/workspace/notion-board/extract/rows_cbx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("WROTE rows_cbx.jsonl")
