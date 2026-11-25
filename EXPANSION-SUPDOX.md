# EXPANSION WAVE 11 — SupDox 1 → 200 (resume file)

Lane: notion-expansion-supdox subagent, started 2026-11-23 ~12:07 PST. Zack's order Nov 23 ~09:52 PST.
Board DB: 42198a9c-4d31-81a9-8530-e0ab69332d38; data source: 42198a9c-4d31-816f-8497-000bb2be97b9.
Rule: this file is the state. If the lane dies, resume from here.

## Baseline (verified from extract + board records)
- Existing SupDox rows on board: **exactly 1** — WO-18 "SupDox — worker source recovery (ownership: side chat 311cc241)", QUEUED, Source=full-send/REGISTER.md (in extract/rows_abf.jsonl). BOARD.md gap table agrees (SupDox 1, gap 199).
- New ID scheme: SDX-001..SDX-199 (expansion namespace).
- Property shape: Title, ID, Project="SupDox", Status (SPECIFIED or QUEUED only), Owner="side chat 311cc241 (SupDox programme)" (gated items name the gate in Evidence), Evidence=<checkable acceptance text>, Source="Expansion Wave 11".
- Execution ownership: side chat 311cc241 owns SupDox execution. This lane boards only; executes nothing.
- RAM at start: 1640 MB available (gate ≥800 OK).

## Cross-references — DO NOT DUPLICATE (Estate Infrastructure, wave 2)
- INX-077 recover source from Drive/GitHub/workspace remnants · INX-078 repatriate + build proof (serves 5 manuals/456 sections) · INX-079 publish one new manual end-to-end · INX-080 custom domain dashboard step (Zack-gated). SDX items are the granular SupDox-side work around these, cross-cited in Evidence.
- WO-18 (the baseline row) is the general source-recovery WO; SDX Theme A is its per-surface decomposition.

## Grounding facts (estate-verified, 2026-11-23)
- LIVE: https://supdox.cutecity.workers.dev — Worker `supdox`, CF account 243aabef9144fd3b8dd334cb19319e75, KV namespace `supdox` id 79cd192c28ba4550bf4e5e71316568f1, 481 KV keys. /health → {"ok":true,"manuals":5,"kv":"ok"} (parent-verified Nov 21 ~15:53Z).
- Corpus live: 5 manuals / 456 sections — legallibrary 65, Noter 76, eventd 127, Exchange 102, MCP vending machine 86. All Law-of-Root mechanically verified at publish (unique addresses, parents exist, xrefs resolve).
- Worker source NEVER saved to a file. Recorded recovery path: Cloudflare API GET workers/scripts/supdox (raw multipart). Publisher script existed only at /tmp/supdox-publish.py (ephemeral; /tmp does not survive VM replacement).
- KV schema addition: `manual:<slug>:md` full-text key per manual; routes /<slug>.md and /llms-full.txt exist; index/search/deep links verified Nov 21.
- Owed since Nov 21: place all 5 manuals as repo MANUAL.md files (full text recoverable from KV manual:<slug>:md), run mf check + pl wsign on each; LICENSE clarifying line.
- Honest labels inside live manuals: eventd tutorial outputs are code-derived, not run; MCP gateway/governor test counts never ran green in-session.
- Schema gap: cross-manual xrefs unsupported (publisher treats all → as same-manual; one MCP xref was rewritten in prose).
- Custom domain supdox.cutecity.cc NOT attached: API paths failed (workers/domains 10405, DNS POST 10000 auth error, routes no access). Fix = Zack in CF dashboard → Workers & Pages → supdox → Domains → add supdox.cutecity.cc.
- ManualForge tool: ~/workspace/manualforge — Rust `mf` CLI (init/build/check/serve/mcp), SPEC.md (Law of Root: numbered stable addresses, one claim per section, citations not repetition, graph.json source of truth, mf check law). mf built + used Nov 23 for the Mem0 manual.
- Mem0 manual forged 2026-11-23 (105 sections, COVERAGE 251/251, mf check pass) at ~/workspace/mem0-manual/ — SupDox publish gated on the missing Worker pipeline (ledger 17491).
- Naming: SupDox decided by Zack Nov 21 ~05:10 CST (replacing UpDox). NO tagline was ever stated for SupDox — never invent one. supdox.com is someone else's live site ("Lightning in a Brain"); no USPTO/CIPO trademark found.
- Manual Forge standing goal (Nov 20): every organelle/app ships a manual, wired into the build loop; manuals feed the weekly ecosystem package.
- Nov 21 audit gaps (pre-build): no tutorial, no version/date/changelog, no troubleshooting in any manual; mf binary not on PATH with no install docs; manualforge build output (Oct 12) stale vs rewritten source. MCP vending machine manual v1.0 chat-claimed file NEVER existed on disk (the live 86-section manual was rebuilt from report + TOKEN-CONTRACT-v1 + demo).
- R2 record (MEMORY.md): 3 manuals shipped to R2 Nov 21 ~05:05 (VanCan v0.1 A0-A3, Safe-Free v1.0, MCP Vending Machine v1.0) — treat as a search surface to verify, not as current state.

## Plan
- [x] Read BOARD.md + EXPANSION-MS.md; baseline from extract (1 row, WO-18).
- [x] Grounding pass: ledger grep, REGISTER WO-18, memory 2026-11-21 SupDox build record, manualforge SPEC, mem0-manual REPORT.
- [x] DeepSeek draft brainstorm (direct route, deepseek-flash; ai-router pin avoided) → 25 drafts returned, all on-brief. Curated in, adapted onto real artifacts: route probing + canonical response capture (Theme B), KV backup manifest + restore/deletion drills (Themes C/M), dry-run diff + idempotent publish + rollback (Theme F). Its "operator identity" publish logging was recast as the estate's signed publish receipt (F5). Nothing dropped for inventing features — the pass invented none; no SupDox facts were given to it beyond the generic platform shape.
- [x] Author 199 items → extract/rows_sdx.jsonl (script: extract/author_sdx.py).
- [x] Deterministic gate PASS: 199 items, unique SDX-001..199, no normalized-title dup vs WO-18 or within the set, every title verb-first naming a concrete artifact, every Evidence carries an "Acceptance:" line with a test/count/hash/probe, statuses 6 SPECIFIED + 193 QUEUED (no state inflation).
- [x] Posted in 8 batches (25×7 + 24) via notion-create-pages (extract/post_sdx.py, progress extract/sdx_progress.json): 199/199 created, zero errors, no 429.
- [x] Closing SQL verification LIVE: Project="SupDox" COUNT = **200 exactly**; Source="Expansion Wave 11" COUNT = **199**. Board total now 2617. Sample: notion-search indexes SDX-001 with its correct title under the Factory Board.
- [x] Ledger start (seq 17874) + completion entries. Nothing signed, per brief.

## Theme map (as authored = 199)
A Source-recovery per-surface decomposition (14) · B Live-Worker black-box characterization (16) ·
C KV corpus recovery & integrity (12) · D Per-manual repo restoration + verification, 5 manuals × 5 (25) ·
E Manual quality gaps from the Nov 21 audit (12) · F Publish-pipeline rebuild (12) ·
G Cross-manual xref schema (6) · H Rust port chain (20) · I Self-host packaging (10) ·
J Integrations (12) · K New-manuals queue (33: 10 flagships × author/sign/publish + Safe-Free three-surface verification + MNEME publish packet + VanCan split-fact check) ·
L Intent & product-definition recovery (9) · M Ops, monitoring, disaster recovery (10) ·
N Custom-domain completion chain (8) = 199

## Posting log
- 2026-11-23 ~12:13 PST: batches @0/25/50/75/100/125/150 (25 each) + @175 (24) — all ok:true. Cumulative 199/199.
- Verification SQL (live board): Expansion Wave 11 = 199 rows; SupDox project total = 200 rows; board total = 2617.
- Board URL: https://app.notion.com/p/42198a9c4d3181a98530e0ab69332d38
