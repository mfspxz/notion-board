# NOM-076 – NOM-090 — Backup, archival and restore tickets (NOX-046)

Committed artifact for NOX-046. These 15 tickets were authored and filed on the
Notion Manual & Organization work-order page
(42198a9c-4d31-81c0-aaa9-cc1b0b206f4e) under the section heading
"## Backup, archival and restore" by the wave 55–56 lane B run
(page last_edited 2026-11-25T22:33:52Z). This file lands the ticket texts in
the repo; no duplicates were re-filed on the page. Texts below are verbatim
from the live page fetch of 2026-11-25.

## Backup, archival and restore

- [ ] NOM-076 Define the JSONL mirror layout: one rows file per import in the extract folder, no exceptions.
- [ ] NOM-077 Record the per-project row counts of every mirror file after each import.
- [ ] NOM-078 Verify each signed EXPANSION record against the proof-ledger signature manifest after posting.
- [ ] NOM-079 Rehearse the Factory Board restore from the JSONL mirrors into a scratch database.
- [ ] NOM-080 Rehearse the Tasks database restore from its JSONL snapshot into a scratch database.
- [ ] NOM-081 Write the drill report carrying counts, equality verdicts and elapsed times for both rehearsals.
- [ ] NOM-082 Snapshot the whole board to a dated JSONL export at wave close and record its sha256.
- [ ] NOM-083 Test scratch-restore fidelity on Evidence text with a byte-diff sample of 20 rows.
- [ ] NOM-084 Record the restore precedence rule: live board wins for state, mirror wins for provenance.
- [ ] NOM-085 Write the mirror-keeping discipline: rows file, progress file and record section per import.
- [ ] NOM-086 Snapshot the older databases' schemas to dated JSON files.
- [ ] NOM-087 Write the archival procedure for superseded boards: export, snapshot, banner — archive, never delete.
- [ ] NOM-088 Archive BOARD.md's superseded totals into the wave record without editing BOARD.md.
- [ ] NOM-089 Record board snapshot triggers as events (wave close, reconciliation verdict), never a clock.
- [ ] NOM-090 Close the backup tranche with a recoverability verdict per surface: proven by drill, snapshot-only, or absent.

15 tickets, numbered 076–090, 0 gaps.
