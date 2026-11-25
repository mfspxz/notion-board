# Board snapshot backup cadence — event triggers, not a clock (NOX-171)

Record filed 2026-11-25 by factory Lane E (waves 55-56). Rule: **board snapshots are taken on events, never on a schedule.** This matches the estate's no-timers doctrine (event-driven loops only) and the observed practice below.

## Trigger events (4 — minimum required: 3)

1. **Expansion-wave close.** When an expansion wave's row set is complete and flipped, the board's full row set is exported to a dated JSONL snapshot in `~/workspace/notion-board/extract/` (or the wave's evidence dir) with its sha256 recorded in the wave record.
   - **Instance 1: the wave-24 snapshot** — the mirror union of `extract/rows_*.jsonl` frozen at Expansion Wave 24 close (2026-11-23), the referent for NOX-157/161/167/170.
   - Instance 2: NOX-161's dated export at waves 55-56 (board-export-2026-11-25.jsonl, 5,200 lines, sha256 888e32d73835430c473d9c64dc02b17c98c91add76dc36c3dcc2d8d41ac85bb4).
2. **Before any freeze or archival of a superseded board.** The archival procedure (NOX-163, ARCHIVAL-PROCEDURE-SUPERSEDED-BOARDS.md) and the older-DB freeze procedure (NOX-109) both require a signed snapshot before the freeze/banner step — the snapshot is step 1, gated on the freeze event, not on a date.
3. **Before any restore rehearsal or restore-precedence dispute.** A snapshot is taken so the rehearsal (NOX-157/159 pattern) or dispute (NOX-166 precedence rule) has a fixed referent; fidelity tests (NOX-167/170 pattern) diff against that snapshot and the live board, never against a moving target.
4. **After any bulk board mutation lands.** Syncs and bulk-create waves change hundreds of rows at once (instance: the 2026-11-20 sync, snapshot at rows-after-sync.json per sync-manifest-2026-11-20.md). The post-mutation snapshot is what makes the mutation auditable and reversible.

## Time-based triggers: 0

No cron, interval, or calendar cadence applies to board snapshots. A snapshot whose only trigger is "it is Tuesday" is a defect under this record: it either duplicates the last event snapshot (waste) or misses the event that mattered (risk). If no trigger event fires, no snapshot is owed.

## Verification shape
Each snapshot instance records: trigger event, timestamp (UTC), line count, sha256, and the live board total at capture time — deltas between snapshot and live are named, never reconciled away (NOX-166 precedence rule).
