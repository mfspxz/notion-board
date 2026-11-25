# Cute City · 200-task Muse work order

November 23, 2026. Apply the execution and receipt contract in START-HERE-MUSE.md.

## 01 · Open the campaign

Inputs · RFC §§1–3; handoff ZIP and estate registers

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-001 | — | Verify every bundled recovery payload against recovery-receipt.json. | Five exact length/hash matches, with original relative paths. |
| WO-002 | WO-001 | Pin the recovery interval starting 2026-02-16 00:00 America/Vancouver and record a UTC upper watermark per source. | Boundary fixtures include the first instant and defer events beyond each watermark to the delta queue. |
| WO-003 | WO-001 | Resolve the master inventory, recovery trail, REGISTER, requirement matrix and ledger by stable locator. | Five entries with version/hash or a named access gap and last successful locator. |
| WO-004 | WO-001 | Map the RFC’s six work packages to existing owners, work orders and receipts. | Each package links its predecessors and lists only the uncovered work. |
| WO-005 | WO-003 | Load the T1–T28 authority matrix and retain its revision. | A machine-readable row for each transition preserves originate, approve, execute, verify and close assignments including empty roles. |
| WO-006 | WO-003 | Map every known recovery surface to its native owner and read interface. | A source register records account/root, access domain, cursor strategy and last enumeration. |
| WO-007 | WO-006 | Inventory available scratch, persistent disk, RAM and reachable backup destinations. | A measured capacity sheet identifies the largest streamable unit and staging limit for this run. |
| WO-008 | WO-003 | Bind these task IDs to the existing factory register and receipt envelope. | Importing the order twice produces exactly 200 logical tasks. |
| WO-009 | WO-008 | Exercise claim expiry, retry and independent verification on a disposable receipt. | Two claimants produce one accepted completion and a traceable expired claim. |
| WO-010 | WO-008 | Open the initial runnable queue from the dependency graph. | Every pending task has satisfied dependencies, named outstanding predecessors, or an explicit external blocker. |

## 02 · Restore the independent baseline

Inputs · RFC §§2, 6.1; November 23 RESTORE.md and November 20 §3.10

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-011 | WO-003 | Resolve RESTORE.md, its parent, backup receipts and referenced snapshot.sha256. | Record provider IDs, revision dates and an independently sourced expected digest or a missing-digest case. |
| WO-012 | WO-011 | Locate db.gz.part-aa through db.gz.part-ad using folder enumeration, inventory manifests and alternate snapshots. | Four ordered immutable object locators with sizes, or one unresolved entry per missing suffix. |
| WO-013 | WO-012, WO-007 | Stream each available part to staging and hash it before assembly. | Part manifest records order, length, digest and input version; interrupted transfers resume without double-counting. |
| WO-014 | WO-013, WO-011 | Assemble in suffix order and decompress into a fresh scratch destination. | The reconstructed SQLite bytes match the recorded snapshot digest; a mismatch quarantines this copy. |
| WO-015 | WO-014 | Open the reconstructed DB read-only and run integrity and foreign-key checks. | Save actual results, SQLite version and all offending rows in a restricted evidence file. |
| WO-016 | WO-014 | Enumerate tables, indexes, migration markers, journal configuration and application version metadata. | Catalog includes presence and definitions of all eight proposed timeline tables, including absent ones. |
| WO-017 | WO-015 | Recount sources, chunks, embeddings and assertions from the restored snapshot. | Compare each with 66,395 / 1,100,276 / 474,338 / 306 and account for differences by version. |
| WO-018 | WO-006 | Resolve the G14 JSONL manifest, parts, schema-v1 SQL and frozen scratch verification DB. | Preservation receipt identifies every object, digest and independent copy or missing copy. |
| WO-019 | WO-006 | Establish working-DB writer ownership from process, service and job configuration evidence. | Every observed writer has an owner, write path and active/inactive/unknown disposition. |
| WO-020 | WO-015, WO-016, WO-017, WO-018 | Have another verifier restore or independently reopen a separately restored copy and resolve one source span. | Verifier receipt binds restored digest, query, span bytes and result; report which recovery stores have a tested restore. |

## 03 · Enumerate surviving surfaces

Inputs · RFC §3; November 23 master inventory, Drive census and recovery trail

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-021 | WO-006 | Import the 97,106-row historical Drive inventory with its snapshot date. | Parsed rows plus malformed rows equal the source count; original provider identifiers survive. |
| WO-022 | WO-021 | Walk current Drive roots with pagination, including shared areas accessible to the project. | Per-root cursor chain reaches exhaustion or a recorded provider/access error. |
| WO-023 | WO-022 | Reconcile historical and current Drive IDs and versions. | Produce historical-only, live-only, unchanged and changed sets with exact cardinalities. |
| WO-024 | WO-021 | Identify the 50-Archives subtree by root ID and enumerate descendants. | Compare actual observed counts and bytes against the historical 59,704 items / 201.4 GB without adding overlapping inventories. |
| WO-025 | WO-006 | Inventory both GitHub identities, GitLab mirrors and local-only repository roots. | Every observed repo has origin, branch/ref inventory, tip and source date; identical names retain separate origins. |
| WO-026 | WO-006 | Inventory Takeout trees and ChatGPT, Claude, Gemini, Meta/Muse, Google Chat and miscellaneous exports. | Record export or account ID, date span, part count, attachments path and accessible status per instance. |
| WO-027 | WO-006 | Inventory device images, phone backups, local worktrees, snapshots, WAL companions and repacked drives. | One locator per occurrence including unavailable devices and last-known backups. |
| WO-028 | WO-006 | Inventory Library files, permitted mail/message attachments, manuals, releases, APKs and visual/audio assets. | Each source class has a cursor, count and proof of exhaustion or a documented gap. |
| WO-029 | WO-023, WO-025, WO-026, WO-027, WO-028 | Compare references from backup manifests and operator inventories to the live source register. | Every newly named source is registered or linked to an existing occurrence with evidence. |
| WO-030 | WO-021, WO-024, WO-029 | Build the first source-by-month matrix from February 16 through the campaign watermark. | Every source has a row for every applicable month, including unknown cardinality and zero observed items. |

## 04 · Preserve bytes and provenance

Inputs · RFC §3; source register, backup policy, existing sidecar and receipt formats

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-031 | WO-006, WO-007 | Give ingestion workers read-only source handles and separate staging credentials. | Disposable fixture proves source write/delete refusal while staging writes succeed. |
| WO-032 | WO-031 | Stream a source object into content-addressed staging using the estate digest convention. | Two reads of fixed bytes produce equal digest and size; partial reads never publish a completed blob. |
| WO-033 | WO-032 | Assign occurrence IDs using native source, revision, locator and member identity. | Equal bytes in two distinct locations create two occurrences pointing to one content object. |
| WO-034 | WO-033 | Emit typed sidecars linking occurrence, parent, digest, extractor version, time assertions, access and build ID. | A schema validator accepts a complete sidecar and rejects a missing source locator. |
| WO-035 | WO-034 | Persist raw timestamp text, timezone, precision and normalized instant or interval. | Ambiguous day-only dates retain their interval; missing zones retain their uncertainty. |
| WO-036 | WO-034 | Propagate source access restrictions into descendants and derived data. | A restricted source produces restricted chunks, graph edges and embedding metadata. |
| WO-037 | WO-032 | Resume one interrupted multi-part transfer using stored cursor and observed source version. | Final digest equals uninterrupted transfer; a changed source version starts a separate occurrence. |
| WO-038 | WO-032 | Preserve malformed, encrypted and unsupported objects with their exact original bytes. | Each fixture remains byte-retrievable and carries a distinct processing reason. |
| WO-039 | WO-034 | Copy staging manifests and selected sole-surviving sources to the independently located backup destination. | A verifier retrieves by digest using only the backup locator. |
| WO-040 | WO-033, WO-034, WO-035, WO-036, WO-037, WO-038, WO-039 | Run a preservation audit from five heterogeneous sidecars back to source occurrences. | Five round trips match, including a duplicate, a restricted item and an unknown timestamp. |

## 05 · Open containers and chase references

Inputs · RFC §§2–3; cleanup report, pack index and source register

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-041 | WO-024, WO-031 | Classify every archive candidate by byte signature and container format. | Suspected containers with misleading names receive measured formats or explicit unknowns. |
| WO-042 | WO-041, WO-007 | Implement or reuse bounded archive enumeration in the Rust ingestion path. | Traversal and expansion fixtures remain confined to staging; bounded jobs resume at a member cursor. |
| WO-043 | WO-042 | Register nested members with parent occurrence, member ordinal/path and size. | A nested ZIP within a TAR resolves from inner payload to outer source in two parent hops. |
| WO-044 | WO-042 | Handle duplicate member names, unsafe paths, symlinks and special entries as observations. | Colliding names retain distinct IDs; special entries never become live devices or links in the output tree. |
| WO-045 | WO-001, WO-032 | Resolve the original supplied Repomix by the receipt’s SHA-256 and verify the full member index. | Exactly 3,834 byte ranges hash correctly against the 32,568,767-byte input. |
| WO-046 | WO-045 | Add static extraction for Repomix members to the normal ingestion route. | A normal ingest recovers the five scheduler digests from their stored offsets. |
| WO-047 | WO-041 | Resolve the 32 cleanup ZIPs and both lane receipts from the archive report. | Each ZIP matches its reported locator/size and digest where available; all mismatches remain separate cases. |
| WO-048 | WO-043, WO-047 | Enumerate cleanup ZIP interiors, including 19 scratch ZIPs, and reconcile named exclusions. | Member manifests identify the reported six skipped special files separately from missing regular files. |
| WO-049 | WO-043, WO-046 | Extract references from manifests, imports, Markdown links, asset registries and attachment placeholders. | Each pointer records source span, expected target and resolution status. |
| WO-050 | WO-041, WO-042, WO-043, WO-044, WO-048, WO-049 | Process the archive queue to exhaustion, reopening the queue on discovery of nested containers. | Distinct counts for fully expanded, partially expanded and unopened containers sum to the frozen denominator. |

## 06 · Recover historical witnesses

Inputs · RFC §§2–3; GEE OKAY, February registry and Muse drift list

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-051 | WO-001, WO-045 | Register the Python lane, both Rust source files, Cargo.toml and Fyre Fest scenario separately. | Exactly five occurrences resolve to verified pack spans and parse status. |
| WO-052 | WO-051 | Inspect package declarations, module references and web-app references without executing recovered code. | Dependency list distinguishes packed implementation, external dependency and missing local source. |
| WO-053 | WO-052 | Search for the missing scheduler web app by symbols, routes, lane name, filenames and archive parentage. | Search log lists queried surfaces, hits, byte-backed recoveries and outstanding pointers. |
| WO-054 | WO-051 | Link scheduler descendants in SHAMBHALA, Chainstay and Freehub to source-backed lineage assertions. | Each edge points to a declaration or matching behavior; uncertain ancestry retains an unknown verdict. |
| WO-055 | WO-051 | Append a superseding finding to the WO-03 search history. | Both the older search scope and newer five-file recovery are visible in an as-of query. |
| WO-056 | WO-026 | Locate the February art registry and distinguish delivered assets from queued concepts. | Four claimed SVG deliveries have individual pointer rows; queued work retains its authored status. |
| WO-057 | WO-056, WO-049 | Search for each SVG by basename, SVG content, archive membership and referenced design material. | Each pointer resolves to matching bytes or a loss case with the exact searches performed. |
| WO-058 | WO-026 | Locate the Muse conversations export, signed drift-missing-eseqs list and export completion receipt. | Digest, signature verification result and watermarks identify the export and expected 356 IDs. |
| WO-059 | WO-058 | Join the 356 expected IDs individually against export and accessible live sources. | Exactly 356 reconciliation rows distinguish export-only, present in both, conflicting and missing. |
| WO-060 | WO-058 | Ingest events beyond export cursor 110874 as a separately sourced tail through a fixed watermark. | Cursor continuity, overlaps and any gaps are recorded without overwriting export observations. |

## 07 · Recover work beyond known project names

Inputs · RFC §3; source register and month matrix

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-061 | WO-025, WO-031 | Snapshot accessible Git refs, tags, stashes and recoverable historical objects using a read-only copy. | Ref counts and object reachability report identify source-only branches and gaps. |
| WO-062 | WO-061 | Match committed blobs, uncommitted worktree files, patches and repomix spans by digest. | Recovered edits retain origin, path and revision; identical files preserve all occurrence links. |
| WO-063 | WO-026, WO-031 | Parse full chat exports with branches, edits, provider message IDs and attachments. | Per export, parsed, failed and excluded records reconcile to the source enumeration. |
| WO-064 | WO-063 | Extract fenced code, pasted specs and generated artifacts with message and span provenance. | Repeated and edited snippets are independently reachable and labeled as chat-derived. |
| WO-065 | WO-028, WO-031 | Resolve accessible mail and message attachment bytes using native attachment IDs. | Every attachment placeholder either has hash/length or an explicit unresolved reason. |
| WO-066 | WO-027, WO-031 | Enumerate media, screenshots, audio, builds and APKs from backups and device exports. | Catalog separates original source, binary release, rendered output and metadata-only witness. |
| WO-067 | WO-026, WO-031 | Process Takeout parts and extracted trees, matching repeated exports at occurrence level. | Every enumerated part and attachment has a terminal processing result and unique source provenance. |
| WO-068 | WO-030, WO-049 | Query monthly gaps by function, symbols, former names, clients, dates and quoted phrases. | For each flagged gap, retain query, corpus revision, coverage and candidate IDs. |
| WO-069 | WO-053, WO-057, WO-062, WO-064, WO-065, WO-066, WO-067, WO-068 | Follow newly discovered roots through the same census and extraction pipeline. | A repeat sweep adds zero new accessible roots at the fixed watermark or records outstanding new roots. |
| WO-070 | WO-059, WO-060, WO-069 | Publish the loss register with last sighting, surviving derivatives and next reachable evidence source. | Every unresolved pointer has a stable ID; no reconstructed artifact is classified as an original. |

## 08 · Reconcile the timeline schema

Inputs · RFC §§3, 6.3; restored DB, eight-table proposal and working schema

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-071 | WO-016, WO-018 | Diff extraction_runs and timeline_builds against the adopted definitions or proposed v1. | Column, key and lifecycle differences include version and source evidence. |
| WO-072 | WO-016, WO-018 | Diff source_events and timestamp_assertions including missing hashes and uncertain dates. | A February fixture has traceable raw time, computed hash and reproducible identity. |
| WO-073 | WO-016, WO-018 | Diff assertions and assertion_evidence including the 306-assertion baseline. | Report orphan checks, source locator strategy and assertion multiplicity. |
| WO-074 | WO-016, WO-018 | Diff event_duplicates and exclusion_records against the duplicate and exception semantics. | Exact copies, near matches and explicit exclusions map to distinct records. |
| WO-075 | WO-071, WO-072, WO-073, WO-074 | Resolve graph-triple linkage with the existing schema owner or recover the recorded decision. | Decision fixture traces a triple to assertion and evidence while preserving source vocabulary. |
| WO-076 | WO-075 | Implement only the schema delta required by the adopted decision on a disposable restored copy. | Migration is versioned, rerunnable and preserves pre-existing records and foreign keys. |
| WO-077 | WO-076 | Exercise original smoke corpus of 30 FlashLLM records and 20 February records if available. | Produce per-record input→output reconciliation; missing original fixtures are called out individually. |
| WO-078 | WO-076 | Simulate interruption at migration transaction boundaries on a copy. | Reopening yields a consistent pre- or post-migration database with recoverable status. |
| WO-079 | WO-076, WO-077, WO-078, WO-019, WO-020 | Route the needed production change through existing Boot Step 6, or attest that the exact adopted migration is already present. | Authorized owner receipt, current catalog, counts and tested restore point agree. |
| WO-080 | WO-079 | Publish timeline schema version and reader compatibility to Step 8. | A reader resolves a historical assertion to bytes without fetching from a newer source version. |

## 09 · Build and replay the full hypertimeline

Inputs · RFC §§3, 6.4; Step 8, OUROBOROS and February-forward matrix

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-081 | WO-034, WO-080 | Freeze input manifests, extractor versions, config and source watermarks for build one. | The build ID identifies every input and reproducibly resolves its manifest. |
| WO-082 | WO-081 | Schedule single-survivor and export-only objects before replicated sources. | Queue order places the 356-row witness set and known sole copies in the first eligible wave. |
| WO-083 | WO-081 | Emit separately identified source events from all accessible records, including undated items. | Every parsed unit maps to source event IDs or a typed exclusion. |
| WO-084 | WO-083 | Derive assertions and evidence edges from events using versioned deterministic rules. | Every derived claim resolves to a source span and rule version. |
| WO-085 | WO-084 | Represent mutually inconsistent claims with source verdict and validity interval intact. | Two contradictory owners both appear in a known conflict fixture. |
| WO-086 | WO-084 | Append supersession records for later corrections. | Before/after as-of queries return the applicable revisions and retain both originals. |
| WO-087 | WO-083 | Record exact duplicates and candidate near duplicates independently. | Duplicate ingestion leaves logical event counts stable while two source occurrences remain visible. |
| WO-088 | WO-081 | Implement resumable batch cursors and atomic commit of output plus progress. | Failure before and after commit produces the same final logical manifest as one uninterrupted run. |
| WO-089 | WO-082, WO-083, WO-084, WO-085, WO-086, WO-087, WO-088, WO-069 | Run all recovery waves against the pinned corpus and reconcile every source-month row. | Counts balance per row; incomplete or inaccessible rows stay open. |
| WO-090 | WO-089 | Replay the frozen build from an empty staging destination and compare sorted logical digests. | Every difference is explained by recorded nondeterministic metadata or opened as a defect. |

## 10 · Make recovery searchable offline

Inputs · RFC §§3–4; frozen timeline, source access labels and E14 constraints

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-091 | WO-083 | Build exact lookup indexes on native ID, occurrence ID, content digest and original path. | Five scheduler paths and digests resolve to their source bytes. |
| WO-092 | WO-083 | Build FTS over eligible text, code, OCR and transcript derivatives using versioned chunk rules. | Offsets resolve to the retained input and no chunk crosses an access boundary. |
| WO-093 | WO-066 | Produce local OCR/transcription for eligible non-text media with source timestamps or regions. | Each derived segment has tool/version and original media locator; failures retain raw media. |
| WO-094 | WO-092, WO-093 | Reconcile text, media-derived text and unsupported binaries against the search index. | Each item has an explicit exact-only, full-text, derived-text or failed disposition. |
| WO-095 | WO-092, WO-036 | Define embedding eligibility and locality per content and access class. | A restricted fixture cannot enter an unapproved external processing queue. |
| WO-096 | WO-095 | Pin embedding model, dimensions, normalization and chunker; key reuse by all four plus input hash. | An exact duplicate reuses one vector; changed parameters produce a separate vector version. |
| WO-097 | WO-095, WO-007 | Implement the campaign-wide USD 250 ceiling across workers, retries and unresolved charges. | Concurrent fixture reservations cannot exceed remaining funds; reruns reuse settled expenses. |
| WO-098 | WO-096, WO-097 | Embed all eligible inputs with local processing as default and bounded resumable batches. | Vector counts reconcile to unique eligible inputs, duplicates, failures and pending reservations. |
| WO-099 | WO-091, WO-092, WO-098 | Build an offline query snapshot and run exact, phrase and semantic probes with networking disabled. | Save per-mode hits, rank, latency and evidence locator on target or declared substitute hardware. |
| WO-100 | WO-089, WO-094, WO-098, WO-099 | Report recall@10, top-1, stale-first and source recovery separately by month and access class. | Publish query set, denominators, misses and baseline comparison; missing benchmarks are explicitly unmeasured. |

## 11 · Build the cross-plane identity map

Inputs · RFC §4; Step 4 registry, federation contract and typed-traits-v1

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-101 | WO-003, WO-006 | Resolve all seven plane identities and authoritative sources by domain. | Matrix identifies owners for code, execution, embeddings, deployment, watch config and history. |
| WO-102 | WO-101 | Enumerate the documented 29 ID schemes and any subsequent additions. | Each has namespace, stability rule, example and owner; extras are versioned additions. |
| WO-103 | WO-102 | Import existing cross-references with their actual source and evidence. | Initial import is reproducible and distinguishes asserted matches from verified identity. |
| WO-104 | WO-102 | Qualify factory unit IDs by job and resolve ledger entries by content plus occurrence. | Duplicate unit names and repeated ledger sequence numbers cannot merge distinct records. |
| WO-105 | WO-103 | Map stable logical identity separately from immutable revisions and content hashes. | Renamed, modified and copied items yield the expected three distinct relationships. |
| WO-106 | WO-103 | Map source epistemic vocabularies without discarding raw values. | Claimed, unknown, disproven and missing verdicts round-trip independently. |
| WO-107 | WO-105 | Split ambiguous names into candidates using Diogenes architecture/mirror/kernels and ODIN variants. | Name-only search returns distinct entities and evidence for each proposed equivalence. |
| WO-108 | WO-105, WO-106 | Add typed provenance, validity, supersession and access references to crosswalk edges. | As-of and restricted queries return the correct edge set on a historical fixture. |
| WO-109 | WO-104, WO-107, WO-108 | Detect dangling endpoints, cyclic equivalence and incompatible identity merges. | Produce an exception row for every invalid edge, with no silent discard. |
| WO-110 | WO-109 | Rebuild the crosswalk on a fresh copy using the same inputs. | Node/edge digests and the unresolved ambiguity set match the first build. |

## 12 · Register composable capabilities

Inputs · RFC §4; organelle registry, ToolOrganelle, existing MCP catalogs

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-111 | WO-101 | Enumerate actual organelles, native tools, registered MCP tools and public catalog entries. | Declared, discovered and runtime-tested counts appear separately per server. |
| WO-112 | WO-111 | Assign stable capability IDs and immutable contract revisions using existing estate conventions. | Two implementations of the same contract can share an ID with distinct bindings. |
| WO-113 | WO-112 | Record input/output schema references and canonical examples for every callable binding. | Every admitted binding validates examples; missing schema receives an explicit gap. |
| WO-114 | WO-112 | Record preconditions, side effects, cost, retry and typed failure behavior. | Pure read, staged write and external side effect each have a verified classification example. |
| WO-115 | WO-112 | Bind builds to platform, entry point, server identity and last verification receipt. | A build-only APK and a runtime-proven binding appear with different statuses. |
| WO-116 | WO-113, WO-114 | Encode compatibility checks for types, versions, units, coordinate systems and access labels. | Mismatched units and disallowed data flow each prevent plan acceptance. |
| WO-117 | WO-115 | Link precise manual sections, source evidence and troubleshooting anchors to capability revisions. | Each flagship binding resolves its own versioned section even after a manual update. |
| WO-118 | WO-116, WO-117 | Define composition edges with pinned ports, prerequisites, cancellation and partial-effect behavior. | One three-step recipe validates; replacing an input with an incompatible revision is refused. |
| WO-119 | WO-118 | Encode Noter → Forthwheel place lookup → Document Forge with a private note fixture. | Output inherits the note restriction and publishing requires its own T10 transition. |
| WO-120 | WO-110, WO-115, WO-117, WO-118, WO-119 | Publish a rebuildable, versioned private capability graph projection. | Fresh rebuild yields matching sorted records; unknown and declared-only bindings retain those labels. |

## 13 · Deliver human and machine navigation

Inputs · RFC §4 and §6 performance proposal; private graph

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-121 | WO-120 | Implement exact lookup by capability ID, source ID, path and revision. | A pinned query still resolves after a newer revision becomes current. |
| WO-122 | WO-120 | Index aliases, verbs, object types, manual headings and domain tags. | Queries for GEE OKAY and shift overlap return the documented scheduler candidates. |
| WO-123 | WO-120 | Implement bounded graph traversal with depth, page size and revision-bound cursors. | Pagination returns each authorized neighbor once and rejects a cursor from another revision. |
| WO-124 | WO-120 | Apply visibility filtering before ranking, counts, cache lookup and snippet generation. | Two principals receive only allowed edges, counts and snippets; warming one cache cannot expose the other’s data. |
| WO-125 | WO-121, WO-122, WO-123, WO-124 | Expose discovery, description and evidence reads via the private MCP service. | An MCP client resolves one capability and its allowed manual section by stable ID. |
| WO-126 | WO-125 | Drive the human browser/CLI view from those same private MCP calls. | Machine and human clients under the same identity return identical candidate IDs at the same revision. |
| WO-127 | WO-126 | Show effects, required scope, runtime evidence age, implementation and manual link on a capability card. | New operator can distinguish declared, built and runnable scheduler bindings from the card. |
| WO-128 | WO-125 | Materialize the composed Noter/Forthwheel/Document Forge manual view. | Selected section IDs resolve to the three correct manual revisions in workflow order. |
| WO-129 | WO-126, WO-127 | Measure the ten representative discovery workflows on the E14 or label a substitute measurement. | Record cold/warm samples, p95, device, graph size and page size against 200 ms lookup and one-second three-step plan targets. |
| WO-130 | WO-126, WO-127, WO-128 | Run a cold-operator drill with the two-minute discovery target. | A first-time operator locates an implementation, evidence and manual; record elapsed time, wrong turns and observed result. |

## 14 · Establish private MCP authority

Inputs · RFC §5; T1–T28 matrix, governor, public MCP starter and trust roots

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-131 | WO-005, WO-111 | Inventory public versus private MCP server bindings and their data sources. | Public starter’s four intended read-only tools map only to a publishable catalog. |
| WO-132 | WO-131 | Give public and private services distinct service identities and storage access. | Public service identity cannot read a private fixture or issue a private dispatch. |
| WO-133 | WO-005, WO-101 | Translate existing transition rules into versioned governor policy records. | Every T1–T28 entry matches its documented role assignments; unresolved policy forks have owners. |
| WO-134 | WO-133 | Bind protected remote MCP requests to the client principal and intended server audience. | Valid identity succeeds; expired and wrong-audience inputs return typed refusals. |
| WO-135 | WO-133 | Bind local MCP sessions to OS principal and scoped worker identity. | Two local principals receive distinct permissions over the same fixture resource. |
| WO-136 | WO-134, WO-135 | Separate downstream service credentials from inbound client credentials. | Adapter accepts only its intended credential; receipt and logs contain references without bearer values. |
| WO-137 | WO-133 | Define leases over subject, audience, verb, object, plan digest, expiry, budget and replay identity. | Serialized lease fixture round-trips each binding and rejects a mismatched object. |
| WO-138 | WO-137 | Restrict issuance to the governor or designated issuer and enforce attenuation. | Worker cannot mint or widen its grant; narrower delegation works only where policy permits. |
| WO-139 | WO-137 | Implement cancellation/revocation checks with policy revision and defined revocation freshness. | A revoked grant and stale policy revision fail at the documented enforcement point. |
| WO-140 | WO-132, WO-134, WO-135, WO-136, WO-138, WO-139 | Trace one allowed and one refused call through client, governor, worker and resource owner. | Receipts show decision, downstream identity and observed effect or refusal at each boundary. |

## 15 · Execute and verify one real composition

Inputs · RFC §§5–6.5; private MCP service, authority matrix and existing ledger envelope

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-141 | WO-125, WO-137 | Implement a plan request returning pinned contracts, inputs, effect classes, required grants and estimated cost. | No resource mutation occurs while planning; identical frozen inputs produce the same logical plan. |
| WO-142 | WO-141, WO-139 | Implement submission with dispatch-time policy, resource revision and budget revalidation. | Changing policy or input revision after planning triggers a documented refusal or replan. |
| WO-143 | WO-142 | Journal accepted intent before dispatch using the existing durable receipt/event path. | Restart after intent persistence recovers the job by the same operation ID. |
| WO-144 | WO-143 | Commit a local write and its outbox record atomically. | Forced failure around commit yields both records or neither. |
| WO-145 | WO-143 | Assign provider idempotency keys or a reconciliation strategy to external-effect adapters. | Timeout fixture becomes indeterminate until provider readback settles it; a second effect is never produced. |
| WO-146 | WO-143 | Expose MCP job status, resume cursor, cancellation and terminal receipt lookup. | Polling is repeatable; cancellation distinguishes pending work from an already committed effect. |
| WO-147 | WO-144, WO-145 | Wire independent verification to the actual destination and existing receipt envelope. | A worker success claim alone stays unverified; destination observation closes the fixture. |
| WO-148 | WO-051, WO-140, WO-141, WO-142, WO-144, WO-147 | Run the scheduler recovery assertion through private MCP as a real bounded staged write. | Exactly one assertion is linked to the recovered source hash, plan, checked lease and independent receipt. |
| WO-149 | WO-148 | Resubmit the same operation ID concurrently and after a simulated client timeout. | All responses converge on the same result and destination has one logical effect. |
| WO-150 | WO-146, WO-148, WO-149 | Restart the worker between effect and acknowledgement; recover through the addressed manual. | A second operator obtains the settled receipt via MCP and confirms the single staged effect. |

## 16 · Preserve offline and disconnected operation

Inputs · RFC §5; local authority snapshots, job journal and manuals

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-151 | WO-133 | Classify each transition for offline read, explicitly leased offline effect or queued intent. | T1–T28 matrix identifies an offline disposition and owner for every class. |
| WO-152 | WO-151 | Record the current policy for maximum offline authority windows and source-data freshness. | Sensitive effects have explicit policy; undecided cases queue until reauthorization. |
| WO-153 | WO-152 | Sign and version the offline policy and discovery snapshot with existing estate mechanisms. | Local verifier detects altered snapshot and wrong issuer before private data access. |
| WO-154 | WO-135, WO-153 | Exercise authorized offline navigation over the signed graph snapshot. | Networking disabled, local principal resolves permitted manual and evidence records with their as-of time. |
| WO-155 | WO-137, WO-152 | Persist replay state and validate trustworthy expiry before offline effects. | Restart and clock uncertainty cannot extend the fixture lease or enable duplicate effects. |
| WO-156 | WO-155 | Queue an intent when scope, expiry or policy freshness is insufficient. | Pending intent has stable ID, reason and zero committed effect. |
| WO-157 | WO-156, WO-142 | Reconnect and reevaluate queued intents against current policy and object revisions. | Valid queued intent settles once; revoked or changed intent receives an explicit outcome. |
| WO-158 | WO-157 | Reconcile duplicate uploads and divergent observations from two offline replicas. | Each observation survives with provenance; duplicate operation IDs settle once. |
| WO-159 | WO-153, WO-154, WO-155, WO-158 | Exercise offline reads and permitted operations on constrained hardware at measured disk and RAM limits. | Interrupted work resumes within recorded limits; exhaustion yields a recoverable refusal. |
| WO-160 | WO-159 | Publish offline recovery manual sections with revocation window and sync diagnostics. | Another operator follows them from stale policy through reauthorization to a verified terminal receipt. |

## 17 · Remove secondary command paths

Inputs · RFC §§5–6.6; seven planes and transition inventory

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-161 | WO-005, WO-101 | Inventory old mutation entrances including HTTP, CLI, admin UI, hooks, cron, queues and direct DB writers. | Cross-tab lists every observed entrance by T-class, service principal, resource and actual caller. |
| WO-162 | WO-161, WO-019 | Inventory provider tokens, service accounts and database grants capable of each transition. | Secret-free register links credential references to resources, owners and observed consumers. |
| WO-163 | WO-161, WO-162 | Separate OS/provider root and initial trust bootstrap from ordinary application entrances. | Document exceptional operations, key custody, audit destination and service restoration steps. |
| WO-164 | WO-161 | Identify existing MCP adapters and M1–M10 interop work applicable to each old entrance. | Per-entrance binding reuses an adapter or names the exact missing interface and owning repo. |
| WO-165 | WO-164, WO-150 | Migrate UI and CLI commands on the first verified transition to invoke MCP. | Both clients produce independently verified receipts via the same transition binding. |
| WO-166 | WO-164, WO-150 | Migrate scheduler, cron and event hooks to submit the same typed intents. | Each recurring fixture produces one operation ID with trigger provenance and replay protection. |
| WO-167 | WO-164, WO-150 | Restrict queue consumers and storage adapters to governor-dispatched service identities. | Ordinary application credentials cannot submit an ungoverned effect at the destination. |
| WO-168 | WO-165, WO-166, WO-167, WO-020 | Exercise cutover and recovery on a representative transition in staging. | Simulated MCP failure queues/refuses new commands and the manual restores one verified request. |
| WO-169 | WO-168, WO-162 | Apply each approved transition cutover with before/after access evidence and rollback checkpoint. | Previously valid application write paths are denied and the private MCP path still succeeds for each migrated transition. |
| WO-170 | WO-169, WO-163 | Reconcile every T-class and plane against command inventory and actual destination grants. | Publish per-transition exclusive/partial/unknown verdicts; root exceptions are individually documented. |

## 18 · Verify boundaries, recovery and evidence

Inputs · RFC §§3–6; fixture identities, isolated destinations and independent verifier

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-171 | WO-140, WO-148 | Run wrong-principal, wrong-audience and cross-object fixture requests. | Each yields its expected refusal code and an unchanged destination. |
| WO-172 | WO-139, WO-148 | Run expired, revoked, policy-stale and over-budget grant fixtures. | Denial occurs before effect; each reason is independently observable. |
| WO-173 | WO-138, WO-148 | Run a composition whose child requests broader scope than its parent. | Governor or owner refuses the child and no unauthorized descendant executes. |
| WO-174 | WO-124, WO-125 | Query graph search, autocomplete, counts, cursors and evidence as two principals. | Test fixture’s restricted identifiers are absent from all unauthorized response surfaces. |
| WO-175 | WO-063, WO-125 | Ingest an inert document containing text resembling a tool instruction. | It remains searchable as source text; ingest causes zero tool dispatches. |
| WO-176 | WO-147 | Verify sampled receipt signatures and checkpoint inclusion using existing public verification material. | A modified receipt fails, a valid receipt passes, and both outcomes are separate from effect verification. |
| WO-177 | WO-088, WO-143 | Inject controlled process termination at ingest checkpoint and job-journal boundaries in a disposable environment. | Recovered manifests and destination counts match uninterrupted baselines. |
| WO-178 | WO-097 | Simulate parallel reservations, retry, cancellation and unresolved provider billing. | Actual plus open commitments stay within USD 250 and no failed reservation becomes available twice. |
| WO-179 | WO-170 | Replay one allowed and one old-path-denied case per applicable transition against controlled fixtures. | Coverage table binds the independent result, policy revision and resource owner to every verdict. |
| WO-180 | WO-171, WO-172, WO-173, WO-174, WO-175, WO-176, WO-177, WO-178, WO-179 | Publish verification results and reopen failed tasks with minimal reproducing fixture IDs. | Aggregate result reconciles to individual pass/fail/blocked counts; open failures remain visible. |

## 19 · Operate the production queue

Inputs · RFC §6; existing register, ledger, matrix and manual system

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-181 | WO-008, WO-009 | Configure the existing factory to claim ready IDs in dependency order, using its current worker interface. | A worker receives exact input IDs, dependency receipts, pass test and expected output. |
| WO-182 | WO-181 | Reconcile runnable, leased, failed and stalled work through the existing production monitor. | A worker expiry requeues the same logical task while independent ready work keeps moving. |
| WO-183 | WO-181 | Partition large work by source occurrence, archive member range, month or transition. | A parent closes only when shard manifests sum to its denominator without holes or overlaps. |
| WO-184 | WO-182 | Route a recoverable failure to the owning lane with evidence and a precise retry condition. | Retry retains input and attempt history; repeated failure never increments verified completion. |
| WO-185 | WO-182 | Route missing external sources or operator-owned choices to the existing decision register. | Each blocker records owner, exact missing item, attempted routes, dependent tasks and runnable alternatives. |
| WO-186 | WO-183 | Bind changes in source versions after the watermark to a successor build. | Current denominator remains reproducible; the delta queue contains every observed new revision. |
| WO-187 | WO-089, WO-100, WO-110, WO-120 | Generate a read-only campaign view with distinct recovery, search, graph and operational metrics. | Displayed totals reconcile to queryable manifests and show the build watermark. |
| WO-188 | WO-117, WO-146, WO-160, WO-168 | Index manual sections for restore, ingest resume, source lookup, lease denial and control restoration. | Each workflow resolves from a stable section ID and tested revision. |
| WO-189 | WO-184, WO-185 | Run a shift handoff with a second worker using only the register, receipts and addressed manual. | Worker resumes a blocked/retried fixture without duplicate side effect or oral instructions. |
| WO-190 | WO-186, WO-187, WO-188, WO-189 | Archive the campaign state and verify restart from the archived state. | Another process reconstructs the same verified, runnable and blocked sets from durable records. |

## 20 · Close on observed outcomes

Inputs · RFC §6; independent verification, frozen sources and target hardware

| Task | Depends on | Action | Acceptance evidence |
|---|---|---|---|
| WO-191 | WO-030, WO-050, WO-069, WO-070, WO-089 | Re-enumerate accessible scope at frozen source revisions and reconcile the final source-month-format matrix. | Every row shows denominator, counts, residual and coverage method; unknowns remain explicit. |
| WO-192 | WO-040, WO-090, WO-191 | Verify raw recovery through independent reads, including every sole-copy witness and a deterministic stratified sample elsewhere. | All selected bytes match; record sample seed, population, sample size and monthly coverage. |
| WO-193 | WO-094, WO-098, WO-099, WO-100, WO-191 | Reconcile exact search and embeddings to their distinct eligible populations. | Every eligible item has an index/vector or named failure; publish all three counts and index versions. |
| WO-194 | WO-055, WO-057, WO-059, WO-060, WO-070 | Publish case verdicts for scheduler, four February SVG claims, all 356 export-only IDs and the live tail. | Each claim points to bytes, verified derivative, conflict or open loss with its provenance. |
| WO-195 | WO-129, WO-130, WO-154 | Repeat end-user discovery benchmarks at the final graph revision and on declared hardware. | Report all ten workflows, cold/warm timing, independent operator result and failed targets. |
| WO-196 | WO-150, WO-160, WO-170, WO-180 | Exercise the complete recovery-assertion workflow through private MCP after final transition cutover. | One authorized effect, one independent receipt, old-route refusals and offline disposition are verified. |
| WO-197 | WO-020, WO-079, WO-090, WO-190 | Restore final DB, graph, job state and manual indexes into a clean destination from backups. | Independent operator resolves source → assertion → capability → receipt using restored material. |
| WO-198 | WO-191, WO-192, WO-193, WO-194, WO-195, WO-196, WO-197 | Audit each task, denominator, artifact and evidence link against the frozen RFC. | Every finished claim has a reproducible pass; each unresolved loss or control gap appears in the final exception list. |
| WO-199 | WO-198 | Issue separate verdicts for recovery, timeline promotion, exact search, embeddings, graph navigation and MCP exclusivity. | Each verdict has scope, evidence and residual; partial builds cannot receive an estate-wide complete label. |
| WO-200 | WO-199 | Deliver the final operator handoff, append closure or partial-build receipt, and continue any reachable corrective work. | Report verified task count, remaining cases and reopening triggers; the full campaign closes only when all applicable acceptance conditions and recovery claims are proven. |
