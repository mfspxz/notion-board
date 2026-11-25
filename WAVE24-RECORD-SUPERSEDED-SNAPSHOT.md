# Wave-24 Record — BOARD.md Superseded Snapshot (NOX-162)

Archived 2026-11-25 by lane D (waves 55–56). BOARD.md itself was NOT edited (archive-don't-delete). BOARD.md sha256 at archive time: 1f003309e13894ee6e5f2086c56fd77b0a006b099ba0493bad6dde139b8c3869 — matches the IR-resolved revision exactly.

Note on referent: "wave 24" here is Expansion Wave 24 (the last expansion wave, NOX rows), the record this snapshot files into — not the factory-takeover queue waves 55–56 currently executing.

## SUPERSEDED — BOARD.md totals (board-build lane close, 2026-11-23)
- **TOTAL ROWS ON BOARD: 678** (SQL COUNT(*) verified at the time)
- Status distribution at close: SPECIFIED 171, BLOCKED 128, IN-FLIGHT 125, TEST-VERIFIED 87, QUEUED 63, IMPLEMENTED 61, DISCOVERED 36, COMPLETE 4, SECURITY-VERIFIED 1, OPERATIONALLY-VERIFIED 2 — sums to 678.
- Per-project at close: 26 projects, largest WO-200 Bundle 200, SkidZ 199, Spec Reconciliation 105, Estate Infrastructure 85, Memory System 48; all others ≤12 (full table in BOARD.md).

## CURRENT — totals beside them (2026-11-25)
- Live board total: **5,203** (QDS COUNT(*), 2026-11-25T22:33:01Z).
- Local mirror union (extract/rows_*.jsonl): **5,200** rows; 26 projects × 200 each.
- Mirror status distribution: QUEUED 4243, SPECIFIED 514, BLOCKED 128, IN-FLIGHT 126, TEST-VERIFIED 86, IMPLEMENTED 61, DISCOVERED 36, COMPLETE 4, OPERATIONALLY-VERIFIED 1, SECURITY-VERIFIED 1 — sums to 5,200.
- Delta live-vs-mirror: +3 live-only rows not yet in the mirror (recorded, not reconciled).
