# Archival Procedure for Superseded Boards (NOX-163)

No archival is executed by this procedure document. It mirrors the older-DB freeze procedure (NOX-109: (1) full row export to JSONL, (2) signed snapshot record, (3) banner line on the frozen surface) and adds the banner-text template.

## Steps
1. **Export.** Full row export of the board to a dated JSONL file in ~/workspace/notion-board/extract/ (one line per row, full property set). Record the line count and the export's sha256 in the wave record; the count must equal a live COUNT(*) taken in the same pass, or the delta is named, not reconciled away.
2. **Snapshot.** Write a signed snapshot record beside the EXPANSION records: board id + data-source id, export path + sha256 + line count, the board's totals (by Status) at archival, and the word SUPERSEDED in the title. Sign with `pl wsign` (main signs lane drafts).
3. **Banner.** Place the banner line (template below) on the archived board's surface / record header, pointing at the snapshot record and its successor board. The original surface file itself is never deleted (archive-don't-delete).

## Banner-text template
> ⚠ SUPERSEDED BOARD — archived <YYYY-MM-DD>. This board is read-only history. Snapshot: <snapshot record path> (JSONL export <file>, <N> rows, sha256 <hash>). Current board: <successor board name + id>. Do not add rows here.

## First candidate
The **Dogfood Loop — Live Task Board** (3f598a9c-4d31-8123-8ad5-deb08ce29c65) is named as the first candidate **if Zack so decides**. No archival has been executed.
