# Restore Precedence Rule — Mirror vs Live Board (NOX-166)

Recorded 2026-11-25, lane D (waves 55–56).

## The rule
- **Live-board-wins for state.** When the local mirror (~/workspace/notion-board/extract/rows_*.jsonl) and the live Factory Board disagree about a row's current state (Status, counts, existence), the live board is authoritative. Restores and rechecks take state from live.
- **Mirror-wins for provenance.** When the question is what was posted, when, from which source, and with what content at posting time, the mirror is authoritative: it is the append-only local record of every import wave, immune to later live edits and to transient query-layer results.

## Why provenance needs the mirror — the wave-12 untrusted-result incident
During Expansion Wave 12, a notion-search fuzzy result arrived flagged untrusted and was ignored — verification stands on SQL/fetch-back only (recorded verbatim in EXPANSION-NOTIONORG.md §"Platform quirks"; NOX-150 codifies the rule: search results are discovery aids only, never verification evidence. Caveat: NOX-150's acceptance points at EXPANSION-INDY.md as the incident record, but grep finds no "untrusted" mention in that file — the located record is EXPANSION-NOTIONORG.md). A live query layer that can return an untrusted result cannot be the sole provenance record: if the mirror did not exist, there would be no independent, byte-stable record against which a suspect live result could be checked. Hence provenance stays with the mirror even though state belongs to live.

## Operating consequence
Any mirror/live disagreement is reported as a named delta (counts both ways, example IDs where available) — never silently reconciled in either direction.
