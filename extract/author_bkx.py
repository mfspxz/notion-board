#!/usr/bin/env python3
"""Author BKX expansion rows (Backup and Data 3 -> 200) + deterministic quality gate.
Queue data parsed from DATA-MAP-2026-11-23.md queue rows staged at /tmp/queue_rows.txt."""
import json, re, sys

PROJ = "Backup and Data"
SRC = "Expansion Wave 5"
OWN = "backup/data lane (main chat)"
FOLDER = "1I8HfQhF9piDl3fS0ZRqzV-EiAMnsoG4f"
RECOVERY = "1rPEuRh2LA4jb5N93IBhqJfq1rAsylNSz"

q = []
for line in open("/tmp/queue_rows.txt"):
    m = re.match(r"\|\s*(\d+)\s*\|\s*([^|]+?)\s*\|\s*([\d,]+)\s*\|\s*([\d,]+)\s*\|", line)
    if m:
        q.append((int(m.group(1)), m.group(2).strip(),
                  int(m.group(3).replace(",", "")), int(m.group(4).replace(",", ""))))
assert len(q) == 489, len(q)
q.sort(key=lambda r: r[0])

def gb(b):
    if b >= 1e9: return f"{b/1e9:.2f} GB"
    if b >= 1e6: return f"{b/1e6:.1f} MB"
    if b >= 1e3: return f"{b/1e3:.1f} KB"
    return f"{b} B"

rows = []
def add(title, evidence, status="QUEUED", owner=OWN):
    rows.append({"ID": f"BKX-{len(rows)+1:03d}", "Title": title, "Project": PROJ,
                 "Status": status, "Owner": owner, "Evidence": evidence, "Source": SRC})

PIPE = ("Pipeline: tar excluding target/ + node_modules at any depth -> gzip -> whole-tarball sha256 "
        "-> split into 94,371,840 B (90 MiB) parts -> upload -> Drive listing size-verify -> staging deleted.")

# ---------- Theme A: per-tree Drive backup, queue #1..45 ----------
NOTES = {
 2: " An R2 copy exists but is PARTIAL (13.895 GiB / 33,516 objects, never cryptcheck-verified); the Drive leg is still required.",
 4: " Subdirs organelles/ + shambhala/ + dogfood/ are already in Drive as code tarballs; this tar covers the whole tree remainder and must not treat those tarballs as coverage for the rest.",
 6: " Tree includes retained staging from closed backup legs; staging contents are enumerated in the tar listing before upload.",
 22: " Remote origin exists but 2 commits are unpushed and 17 files dirty (SYNC-STATUS-2026-11-22) - the unpushed delta is exactly what this tar protects.",
 33: " Distinct from workspace/drive-archive-embed (the live-DB tree); this is the hypertimeline tooling/audit tree.",
 38: " Subdirs provenance/ + rbac/ are already in Drive as code tarballs; the remainder of the tree is only here.",
 43: " du is 5.59 GB but tar-eligible is only 311 MB - the rest is excluded build output; the tar listing must show the exclusion actually happened.",
 27: " Scratch tree: contents are tarred as found - no pre-triage deletion (no-delete order).",
 35: " Scratch tree: contents are tarred as found - no pre-triage deletion (no-delete order).",
}
for n, tree, elig, du in q[:45]:
    name = tree.replace("workspace/", "")
    if n == 1:
        add("Complete the drive-archive-embed Drive backup by verifying all 96 uploaded parts against the recorded whole-tarball sha256",
            "Tar is already complete (whole-tarball sha256 92373ba60bccfabdc06b9a1cd3efa2687e4ff739412f8df3a1da870946a13314) and part uploads run detached via backup_tree.sh; the live hypertimeline DB (work/state-2026-11-18.sqlite) and the drain-active work/backlog-2026-11-23 are excluded by design and owed separately. "
            "Acceptance: 96/96 parts present in Drive folder " + FOLDER + " listing (94,371,840 B each except the final remainder part), DATA-MAP backup log row marked VERIFIED, local staging deleted, df free >= 20 GB after cleanup.")
        continue
    add(f"Back up workspace/{name} to Drive (queue #{n}, {gb(elig)} tar-eligible)",
        f"ONLY-HERE tree #{n} in the DATA-MAP-2026-11-23 queue ({elig:,} B tar-eligible, {du:,} B du). {PIPE}{NOTES.get(n,'')} "
        f"Acceptance: whole-tarball sha256 recorded in the DATA-MAP backup log, every part size-matched in the Drive folder {FOLDER} listing, staging deleted, df free >= 20 GB after.")

# ---------- Theme B: queue bands #46..489 in 30 bands ----------
rest = q[45:]
sizes, i = [], 0
for b in range(30):
    take = 15 if b < 24 else 14
    sizes.append(rest[i:i+take]); i += take
assert i == len(rest) == 444
for band in sizes:
    a, z = band[0], band[-1]
    tot = sum(r[2] for r in band)
    add(f"Back up queue band #{a[0]}-#{z[0]} ({len(band)} trees, {gb(tot)} tar-eligible) to Drive",
        f"Band of the DATA-MAP-2026-11-23 ONLY-HERE queue, trees workspace/{a[1].replace('workspace/','')} through workspace/{z[1].replace('workspace/','')}; {tot:,} B tar-eligible total. {PIPE} "
        f"Acceptance: {len(band)}/{len(band)} trees carry a VERIFIED row with whole-tarball sha256 in the DATA-MAP backup log, 0 unexplained Drive listing diffs, staging deleted after each tree.")

# ---------- Theme C: restore drills (12) ----------
add("Restore the 17 irreplaceable code repos from Drive into a scratch tree and diff file counts against the census",
    "Uses the 16 verified code tarballs/split sets in Drive folder " + FOLDER + " (testrepo is the named exception, reconciled separately). Acceptance: 16/16 trees restored, each split set reassembles to its recorded whole-tarball sha256, per-tree file counts match DATA-MAP census counts, drill log signed into the backup records.")
add("Restore the hypertimeline DB snapshot set from the recovery Drive folder and run sqlite integrity_check on the result",
    "Snapshot set in folder " + RECOVERY + ": 4 gz parts totalling 3,748,470,787 B, taken 2026-11-23 ~06:15 PST via sqlite3 .backup. Acceptance: parts concatenate and gunzip cleanly, restored DB sha256 = 9144cd4592bc42a4233714518aee499e382eb31c46e344e6262a7482c518ae30, integrity_check returns ok, row counts match the snapshot record (sources 66,395 / chunks 1,100,276 / embeddings 474,338 / assertions 306).")
add("Restore ledger-live.tar.gz into a scratch HOME and read the restored ledger end-to-end with ledger.py",
    "ledger-live.tar.gz (21,974,740 B, sha256 cc16634606b8173d8e2a704ee2d69fffc79c85c88eb62c18813310276033051a) holds ledger-0001.jsonl at its tar-time watermark plus ledger.py, LEDGER-RULES.md, id-index.sqlite, embeddings.sqlite. Acceptance: restored ledger parses with 0 malformed lines, last seq equals the tar-time watermark recorded in BACKUP-INVENTORY-2026-11-23.md, id-index opens and answers a lookup probe.")
add("Restore proof-ledger-core.tar.gz and verify the signature manifest against WSIG_PUBKEY in the scratch copy",
    "proof-ledger-core.tar.gz (17,144,935 B, sha256 7045068e565765f0962b893d16f65a78457f483c185bbc0391bee267752f7271) holds signatures/manifest.jsonl, WSIG_PUBKEY, ledger.jsonl and rs/src. Acceptance: pl wsign verify passes on a 40-entry sample of the restored manifest, WSIG_PUBKEY in the restore matches the live key id d452a6b7bdefd1ac, rs/src tree file count matches the inventory record.")
add("Restore keys.tar.gz into a throwaway HOME and prove a wsign sign/verify round-trip with the restored WSIG_KEY",
    "keys.tar.gz (1,905 B, sha256 f90f0f7a7422b2817171842a82330edca0256f5ef3eb0d6aa71f796fe186a1ad) holds all 20 files of ~/workspace/keys/. No key value is printed, logged or boarded at any point. Acceptance: 20/20 files present with 0600 permissions in the throwaway HOME, a test file signed with the restored key verifies against WSIG_PUBKEY, throwaway HOME destroyed after the drill.")
add("Restore percyphon-roster.tar.gz and validate the roster vault structure in a scratch directory",
    "percyphon-roster.tar.gz (86,819 B, sha256 c903d8944628dffe3a03cb979cb4580960e89c467fb3ec71d16dd995d444fa74) holds the vault (8 agent credential JSONs, master-seed.txt, zack-ownership.json), personas/, ROSTER.md, HANDOVER.md, roster.json, receipts.jsonl. Acceptance: roster.json parses, 8/8 credential JSONs present, restored permissions are vault 0700 / files 0600, receipts.jsonl line count matches the live count at tar time.")
add("Restore memory-tree.tar.gz and spot-verify sampled file hashes against the live ~/memory tree",
    "memory-tree.tar.gz (6,243,145 B, sha256 ce045b30d0004137b8a3f5c192acd20c6ee6d78e3d59949c2747df2f2ca9e96a) holds 269 files / 18 MB (people/, groups/, dated logs, dreams/alignment). Acceptance: 269/269 files restored, people/INDEX.md and groups/INDEX.md present, sha256 matches on a 10-file random sample of files unchanged since tar time, every mismatch explained as a post-tar edit.")
add("Restore root-standing-files.tar.gz and byte-compare all six standing files against their recorded hashes",
    "root-standing-files.tar.gz (57,639 B, sha256 14b8810d7fe6d70cde0d089054eba4cd19e87914b54c61136aba47acb42d3225) holds MEMORY.md, AGENTS.md, SOUL.md, TOOLS.md, USER.md, IDENTITY.md. Acceptance: 6/6 files present, tarball sha256 recomputed and equal to the recorded value, per-file sizes match BACKUP-INVENTORY-2026-11-23.md.")
add("Restore the Matrix Tuwunel server state from its Drive backup into a scratch data directory and probe the admin account",
    "Matrix homeserver is Tuwunel 2.0.0, local-only 127.0.0.1:8008, server name matrix.local, admin @zack:matrix.local; depends on the Matrix backup leg boarded under Estate Infrastructure. Acceptance: restored server starts against the scratch data dir on a loopback port, admin login probe succeeds (password read only from the 0600 secrets file, never logged), room count matches the backup record.")
add("Restore the drive-archive-embed non-DB remainder from its 96-part Drive set and count files against the census",
    "Companion to the queue #1 completion item: proves the biggest tarball in the programme is actually restorable, not just listed. Acceptance: 96 parts reassemble to sha256 92373ba60bccfabdc06b9a1cd3efa2687e4ff739412f8df3a1da870946a13314, untarred file count equals the DATA-MAP census count for the tree minus the recorded live-DB and drain-backlog exclusions.")
add("Measure end-to-end restore time for the skidzontheblock split set and record a per-GB restore rate",
    "code-skidzontheblock.tar.gz split set (5 parts, 465,012,773 B, whole-tarball sha256 a205d9cb92a1ad2ec74aa1d419837c43d0d5d66d14ce20ec0cc6dd277e0229da) is the timing probe. Acceptance: wall-clock minutes for download + reassemble + untar recorded in DATA-MAP, derived restore rate in MB/s stated, sha256 of the reassembled tarball matches the recorded value.")
add("Inject bit-flip corruption into a staged test tarball part and prove the verification step rejects it before staging deletion",
    "Failure-injection drill on a disposable copy of a small verified tarball (oracle-signup class), never on a production part. Acceptance: drill log shows the sha256/listing verification failing on the corrupted part, the driver refusing to delete staging, and the drill artifact + log preserved in the backup records.")

# ---------- Theme D: hypertimeline snapshot programme (10) ----------
add("Verify the embedding-drain completion gate (blocked = 0) in the live hypertimeline DB before any post-drain snapshot",
    "The live DB ~/workspace/drive-archive-embed/work/state-2026-11-18.sqlite is excluded from tar backup while the drain writes to it. Acceptance: SQL count of blocked chunks = 0 and embedded count reconciles with the 1,100,276-chunk queue total, both numbers recorded with the query text in DATA-MAP.")
add("Take the post-drain hypertimeline snapshot with sqlite3 .backup into backup staging",
    "Produces the raw snapshot the BACKUP-HT-SNAPSHOT board row uploads; method matches the 06:15 PST snapshot so the two sets stay comparable. Acceptance: snapshot file passes sqlite integrity_check, its size and sha256 recorded in DATA-MAP before any upload starts.")
add("Split and upload the post-drain snapshot parts to the recovery Drive folder",
    "Same shape as the 06:15 set: gzip, split at 94,371,840 B, upload to folder " + RECOVERY + ". Acceptance: Drive listing part sizes sum exactly to the staged gz size, part count recorded, staging deleted after listing verification.")
add("Write RESTORE.md and snapshot.sha256 for the post-drain snapshot set in the recovery folder",
    "Mirrors the 06:15 set's restore documentation so either set can be restored by a cold reader. Acceptance: both files present in folder " + RECOVERY + ", the recorded sha256 equals the locally computed restored-DB hash, restore steps name the exact part ids.")
add("Supersede the 06:15 snapshot set as the current restore point and record the new set as canonical in DATA-MAP",
    "Record-keeping only: the 06:15 set is NOT deleted (retention decision is a separate item); its record is marked superseded once the post-drain set verifies. Acceptance: DATA-MAP and BACKUP-INVENTORY both name the post-drain set as current with its sha256, and the 06:15 set's entry carries a superseded-by pointer.")
add("Specify the recurring hypertimeline snapshot cadence as event triggers (drain milestones, import slices, pre-upgrade) in DATA-MAP",
    "Event-based triggers only - no timer crons (estate doctrine). Acceptance: cadence section written into DATA-MAP naming each trigger, the snapshot method, and the verification step; the never-done-memory hook's stall domain is named as the wake path.", status="SPECIFIED")
add("Include the ledger id-index and embeddings sidecar databases in the hypertimeline snapshot manifest",
    "id-index.sqlite (3,174,400 B) and embeddings.sqlite (25,616,384 B) ride with ledger backups today but are not named in the DB snapshot manifest. Acceptance: snapshot manifest lists both sidecars with sizes and sha256, and the restore drill for the DB set reads them back.")
add("Run the memory-system observer integrity_check against a restored copy of the post-drain snapshot",
    "Cross-checks the backup with the memory system's own verifier rather than sqlite alone. Acceptance: observer verdict ok recorded with its output hash, or every flagged item dispositioned in DATA-MAP.")
add("Measure post-drain snapshot wall-time and size growth against the 06:15 baseline set",
    "Baseline: 3,748,470,787 B in 4 parts, restored-DB sha256 9144cd45... Acceptance: new set's bytes, part count, snapshot wall-time and upload wall-time recorded beside the baseline in DATA-MAP, growth delta stated in GB.")
add("Back up the drain backlog directory (work/backlog-2026-11-23) once the embedding drain completes",
    "The backlog dir is excluded from the drive-archive-embed tree tar because the drain writes to it; it becomes backable the moment the drain closes. Acceptance: tarball sha256 recorded in the DATA-MAP backup log, Drive listing size match in folder " + FOLDER + ", staging deleted.")

# ---------- Theme E: R2 verification (8) ----------
add("Cryptcheck the partial organelle R2 copy (13.895 GiB, 33,516 objects) against the local tree",
    "R2 prefix r2crypt:cold/offload-2026-11-22/workspace/organelle was uploaded Nov 22 and never verified; local du is 36.4 GB so the copy is known-partial. Acceptance: rclone cryptcheck output recorded - either 0 differences on the present subset with the missing remainder enumerated, or a named difference list appended to DATA-MAP.")
add("Complete the organelle R2 offload to full tar-eligible coverage or record why the Drive leg supersedes it",
    "The Nov 22 offload driver (394-dir queue) died after its second tree. Acceptance: either R2 object count and bytes reconcile with the local tar-eligible manifest for organelle, or DATA-MAP records the decision that the Drive queue #2 item is the organelle backup of record and R2 stays partial.")
add("Re-verify the drive-safer R2 copy with a fresh cryptcheck and refresh r2-state.txt",
    "drive-safer was cryptcheck-verified Nov 22 (0 differences) via ~/workspace/drive-safer/rclone-cold.sh. Acceptance: fresh cryptcheck returns 0 differences, r2-state.txt updated with the new date and object count.")
add("Inventory every R2 prefix (campaign-backup-2026-11-23, gap-backup, safe-free, manuals, decisions, github-sync-records) into a DATA-MAP coverage table",
    "R2 holds more than the offload prefix and none of it is reconciled in one place. Acceptance: per-prefix object counts and bytes table appended to DATA-MAP, each prefix attributed to its owning lane/process.")
add("Reconcile the recovery chat's campaign-backup-2026-11-23 R2 leg against the Drive backup legs tree by tree",
    "Two backup programmes run in parallel (Drive folders + R2 prefixes) and double-coverage can hide gaps. Acceptance: tree-by-tree coverage matrix in DATA-MAP showing Drive / R2 / both / neither for the irreplaceable core and the top-30 queue trees, with every 'neither' cell turned into a named queue item.")
add("Verify the R2 copies of the hypertimeline snapshot parts against the Drive set sizes",
    "The recovery leg mirrors the DB snapshot to R2. Acceptance: R2 part sizes sum to 3,748,470,787 B matching the Drive set, or the delta is enumerated part by part in DATA-MAP.")
add("Restore one tree (drive-safer) from its R2 copy into scratch and sample-verify file hashes",
    "Proves the R2 leg is a restore path, not just storage. Acceptance: restored file count equals the r2-state.txt count, sha256 matches on a 10-file sample, drill timed and logged.")
add("Specify R2's role per tree class (second copy vs primary offload) as a decision table in DATA-MAP",
    "Today R2 coverage is accidental: 1 verified tree, 1 partial, assorted prefixes. Acceptance: decision table in DATA-MAP assigns every tree class (irreplaceable core, queue trees, DB snapshots, staging) a primary and secondary target, and the table is referenced by the backup driver configuration.", status="SPECIFIED")

# ---------- Theme F: detached driver monitoring / stall recovery (8) ----------
add("Add a stall watchdog to backup_tree.sh that ledger-alerts when no part lands for 30 minutes",
    "Uploads run detached for days; a silent stall currently looks identical to progress. Acceptance: drill with a paused driver produces a ledger alert entry naming the tree and last completed part, and a resumed driver clears the alert state.")
add("Write the resume procedure for an interrupted multipart upload into DATA-MAP and demonstrate one live resume",
    "Resume state lives in ~/workspace/full-send/.tmp/data-census/queue.txt plus the backup log. Acceptance: procedure section in DATA-MAP names the state files and the exact restart command shape, and one real interruption (driver kill) is resumed with the part count continuing from the recorded position.")
add("Audit part-verification completeness for the drive-archive-embed set (96 parts) in the Drive listing",
    "Independent of the driver's own bookkeeping. Acceptance: a listing pass records 96/96 parts with expected sizes (94,371,840 B except the remainder part) or names every missing/short part in DATA-MAP.")
add("Add per-part upload retry with backoff to backup_tree.sh and prove it with an injected failure",
    "The Drive CLI hangs at >=100 MB and stalls on proxy session init; single-attempt parts are the programme's biggest fragility. Acceptance: injected part failure is retried and completes, retry counts logged per part in the backup log.")
add("Record per-tree upload throughput (MB/s) in the DATA-MAP backup log for every remaining queue tree",
    "Current planning uses a single measured pace (~0.4-1 MB/s) for a multi-day queue. Acceptance: the next 5 completed trees carry a measured MB/s in their backup log rows, and the queue ETA is recomputed from the median.")
add("Build a queue-state reporter that reads queue.txt and the backup log and prints trees done, remaining and bytes remaining",
    "One command should answer 'where is the backup' at any moment. Acceptance: reporter output reconciles with a manual count of the DATA-MAP backup log (trees and bytes agree exactly) on the day it ships.")
add("Prove the backup driver survives a VM restart by killing it mid-tree and resuming from queue state",
    "The driver already survived one service restart (relaunch at part 16 of drive-archive-embed); this makes it a tested property instead of an anecdote. Acceptance: kill/restart drill resumes at the correct tree and part, drill transcript preserved in the backup records.")
add("Add a split-invariant test proving any file over 100 MB is split before upload in backup_tree.sh",
    "The 90 MiB part size exists because Drive CLI uploads hang at >=100 MB. Acceptance: test with a synthetic 250 MB file shows 3 parts staged (94,371,840 + 94,371,840 + remainder) and no single-part upload attempted.")

# ---------- Theme G: disk-watch automation (8) ----------
add("Gate every tree tar in backup_tree.sh on a live df check (refuse to start under 20 GB free)",
    "Zack's disk rule (Nov 23 09:24 PST): no big tarball/build starts under 20 GB free; staging peaks at ~9 GB for the largest tree. Acceptance: simulated low-space drill shows the driver refusing to start, logging the df reading, and exiting without touching staging.")
add("Audit backup staging after each verified tree and prove zero orphaned parts remain",
    "Staging lives under ~/workspace/full-send/.tmp/ and is deleted per tree after Drive verification. Acceptance: staging audit lists 0 part files for every tree marked VERIFIED in the backup log, or names the orphans and their disposition.")
add("Record a weekly df snapshot series in DATA-MAP reconciling du totals against df truth",
    "du overcounts ~2.4x on this btrfs (reflink/shared extents); df is the disk truth (250 GB total). Acceptance: 4 consecutive weekly entries in DATA-MAP with df used/free and the du-vs-df ratio recomputed.")
add("Enforce the one-tree-at-a-time staging invariant in backup_tree.sh and prove it with a concurrent-launch drill",
    "Two concurrent staging trees could blow the disk floor during the multi-day queue. Acceptance: second concurrent launch is refused with a lock message, drill logged, lock released cleanly after the first driver exits.")
add("Alert on any single-day free-space drop over 10 GB during the backup programme",
    "Backup staging is the known draw (98 GB free at census and dropping). Acceptance: alert rule written into the disk-watch procedure, one test event produced and ledgered, threshold stated in DATA-MAP.")
add("Reconcile the retained code-backup staging copies against the Drive-verified list and free only the verified ones",
    "Local tarballs/parts retained at ~/workspace/full-send/.tmp/code-backup/ are the re-upload reserve; the no-delete order requires verification before any freeing. Acceptance: every retained file is either matched to a Drive-verified object (freed, bytes recorded) or explicitly retained with a reason in DATA-MAP.")
add("Record peak staging bytes per tree in the backup log for the ten largest queue trees",
    "Feeds the disk-floor gate with real peaks instead of the ~9 GB estimate. Acceptance: backup log rows for queue #1-#10 carry a peak-staging figure, and the gate threshold is re-derived from the maximum observed peak.")
add("Extend the disk watch to the M75q backup target once it is provisioned (df probe in the same report)",
    "Acceptance: M75q df line appears beside the VM df line in the disk-watch report, with its own floor threshold recorded in DATA-MAP.")

# ---------- Theme H: M75q on-prem target (8) ----------
add("Provision the ThinkCentre M75q as an on-prem backup target with a recorded disk layout for its 4 TB drive",
    "M75q: Ryzen 7 PRO 4750G, 32 GB RAM, 256 GB NVMe + 4 TB data drive (form factor still to confirm at the box). Acceptance: mount table and df output for the backup volume recorded in DATA-MAP, backup root path named, free-space floor set.")
add("Mirror the irreplaceable core Drive set (6 core tarballs + 16 code sets) onto the M75q and verify every sha256 locally",
    "Gives the core a second, off-cloud copy under Zack's self-host doctrine. Acceptance: 22/22 objects present on the M75q with sha256 equal to the BACKUP-INVENTORY values, verification log preserved.")
add("Sync the live ledger to the M75q on an event cadence and prove seq parity with the VM copy",
    "The ledger is append-only and grows by the minute; the M75q copy is the box-loss fallback. Acceptance: sync log shows the M75q copy's last seq equal to the live ledger's last seq at check time, with the sync trigger named (no timer cron - event or manual run recorded).")
add("Restore the hypertimeline snapshot from the M75q copy and run integrity_check on the result",
    "Acceptance: M75q-restored DB passes sqlite integrity_check and its sha256 equals the snapshot set's recorded restored-DB hash.")
add("Mirror each completed queue tree to the M75q as its second copy within one day of Drive verification",
    "Keeps the on-prem copy tracking the Drive programme instead of drifting. Acceptance: per-tree sha256 match list for the first 10 completed trees, lag (hours between Drive verify and M75q mirror) recorded per tree.")
add("Write the M75q failure runbook (target disk dies -> Drive is the surviving copy) with a restore-order checklist",
    "Acceptance: runbook file exists in the backup records, names the Drive folders " + FOLDER + " and " + RECOVERY + ", and orders restores keys -> ledger -> DB snapshot -> code trees.")
add("Store the keys and roster-vault copies on the M75q encrypted at rest and verify permissions without reading any key value",
    "Acceptance: encrypted container/volume listing shows both archives present, permissions audited (no world-readable copy), and a decrypt-and-count drill confirms 20 key files + 10 vault files without printing a value.")
add("Measure LAN sync throughput from the VM to the M75q on a 1 GB tree and feed the figure into the queue ETA model",
    "Acceptance: measured MB/s recorded in DATA-MAP beside the Drive upload pace (~0.4-1 MB/s), ETA model updated to show both legs.")

# ---------- Theme I: GitHub leg coordination (7) ----------
GITOWN = "estate git-push lane"
add("Verify the lucidota-workspace-mirror monorepo covers all 12 NO-REMOTE repos from SYNC-STATUS-2026-11-22",
    "BACKUP-MONOREPO's GitHub leg is only a backup if the mirror actually contains the no-remote code. Acceptance: repo-by-repo presence list (12/12 or named gaps) reconciled against SYNC-STATUS-2026-11-22 and appended to DATA-MAP.", owner=GITOWN)
add("Reconcile BACKUP-MONOREPO's GitHub leg with the git-push lane's PUSH-2026-11-23.md outcomes",
    "The estate git push (Zack's order Nov 23 ~10:42 PST) changes which trees still need tarball protection. Acceptance: coverage note in DATA-MAP listing every tree whose ONLY-HERE status changed because of the push, signed off by both lanes' records.", owner=GITOWN)
add("Confirm the 3 AHEAD repos (diogenes +2, ingest-etl +24, litebox/litebox +6) reach pushed state via the GitHub MCP route",
    "Their tarballs are already Drive-verified; pushed HEADs retire the delta risk entirely. Acceptance: remote HEAD equals local HEAD for 3/3 repos, read back through the MCP connector (the gh PAT is dead and is not used).", owner=GITOWN)
add("Record the backup exposure of the 29 DIVERGED repos (unreconciled deltas stay only-here until tree-diff reconciliation)",
    "Diverged repos carry local content no remote holds. Acceptance: per-repo unreconciled-delta file counts recorded in DATA-MAP, and any repo whose delta exceeds 100 MB gets its own queue-band promotion note.")
add("Reconcile the verify-scratch/testrepo backup state across BACKUP-INVENTORY, DATA-MAP and the Drive folder listing into one authoritative line",
    "Records conflict: the inventory/DATA-MAP legs marked testrepo BLOCKED (platform execution-risk flag) while a later close-out recorded a 182 B tarball in Drive. Acceptance: one authoritative state line (with the Drive object id and sha256 if present) written into DATA-MAP and the stale entries superseded by pointer.")
add("Mirror the proof-ledger signature manifest to the monorepo and verify the remote copy's sha256",
    "signatures/manifest.jsonl (4,973,695 B live) is the estate's proof index; it already rides in proof-ledger-core.tar.gz. Acceptance: manifest sha256 on the remote equals the local sha256 at push time, push recorded in the backup log.", owner=GITOWN)
add("List the data classes no git leg can cover (side-chats, root files, sidecar DBs) and confirm each has a Drive leg",
    "Git is one leg of three (Drive, R2, git). Acceptance: gap list in DATA-MAP names every class with no git coverage and the Drive object or queue item that covers it - expected answer is Drive-only, stated explicitly.")

# ---------- Theme J: retention + integrity cadence (10) ----------
add("Run the first quarterly re-verification pass over every Drive backup listing against its recorded sizes",
    "Covers both Drive folders (" + FOLDER + ", " + RECOVERY + "). Acceptance: pass report lists every object with expected vs listed size, 0 unexplained diffs, report appended to the backup records.")
add("Re-hash a 5% random sample of Drive tarballs by re-download and compare against recorded sha256 values",
    "Listing size match proves presence, not content. Acceptance: sample list (seeded, reproducible) with per-tarball sha256 pass/fail table, any failure escalated as a named incident in DATA-MAP.")
add("Sign the backup manifest (DATA-MAP backup-log extract) with wsign after each completed tree and verify the signature",
    "Applies the work-signing mandate to the backup programme itself. Acceptance: manifest extract + .sig produced for the current log state, pl wsign verify passes, manifest sha256 recorded in the ledger.")
add("Define the retention table for superseded backup objects (stale ledger snapshots, old DB sets) in DATA-MAP",
    "Staleness is by design for append-only sources; retention decides what stays as history vs what a future cleanup may touch. No deletion is authorized by this item. Acceptance: retention table names keep/supersede per class (ledger snapshots, DB snapshot sets, root-file tarballs, code tarballs) with the reason per class.", status="SPECIFIED")
add("Upload a fresh ledger snapshot with a seq watermark on the cadence the retention table sets",
    "The Nov 23 ledger-live copy (24,448,782 B at tar time) was stale within hours because the ledger grows by the minute. Acceptance: fresh tarball in folder " + FOLDER + " listing-verified, its last-seq watermark recorded in DATA-MAP beside the previous copy's watermark.")
add("Refresh the root-standing-files tarball and prove the Drive copy matches the live standing files",
    "MEMORY.md and AGENTS.md change daily; the Nov 23 tarball (57,639 B) ages fast. Acceptance: refreshed tarball listing-verified in Drive, per-file sizes match the live files at tar time, old tarball's record marked superseded (not deleted).")
add("Build an integrity-sweep script that audits every Drive backup object against the manifest and prints only diffs",
    "Acceptance: script runs over both backup folders and prints 0 unexplained diffs on its first clean run; its output format is one line per diff with object id, expected and actual size.")
add("Publish a signed RESTORE-POINTS inventory naming what can be restored, from where, and as of when",
    "One file a cold reader can trust during a box-loss event. Acceptance: inventory covers all 8 irreplaceable classes from BACKUP-INVENTORY plus the queue state, each entry naming target (Drive folder/R2/git), object id and as-of timestamp; file is wsign-signed.")
add("Probe the sharing settings on both Drive backup folders and record that they are private",
    "Both folders were created with ignoreDefaultVisibility; the keys tarball makes this a hard requirement. Acceptance: sharing/visibility probe output recorded for folders " + FOLDER + " and " + RECOVERY + ", any public or link-shared object named as an incident.")
add("Feed a one-line backup state (trees verified / remaining / bytes remaining) into the morning briefing inputs",
    "Acceptance: briefing line is generated from the DATA-MAP state section (not hand-typed) and appears in one delivered briefing with numbers matching the queue-state reporter.")

# ---------- Theme K: 50-Archives ordering (1, SPECIFIED) ----------
add("Decide ingest-first vs backup-first ordering for the 50-Archives subtree (59,704 items, 201.4 GB in Drive, no ingest record)",
    "The master inventory proved the 50-Archives subtree is the estate's largest uningested corpus and it currently exists only as a Drive-side archive: the open question is whether hypertimeline ingest runs first (making its content searchable and snapshot-protected) or a second-copy leg (R2) lands first. Acceptance: decision recorded in DATA-MAP with the chosen order, the first band named, and the losing order's risk stated in one line.", status="SPECIFIED")

# ---------- Theme M: unpushed-delta backups (3) ----------
add("Back up the organelles unpushed delta (8 commits, 25 dirty files) as a delta tarball to Drive",
    "workspace/organelles has a remote origin; only the unpushed delta is at risk, and its tar-eligible remainder is 6,959,104 B. Acceptance: delta tarball (git bundle of unpushed commits + dirty-file tar) sha256 recorded, Drive listing verified in folder " + FOLDER + ".")
add("Back up the exchange dirty tree (185 dirty files, pre-Rust-flip working state) to Drive",
    "workspace/exchange is pushed at HEAD but carries 185 dirty files (185,966,592 B tar-eligible) including the worker.js rollback state. Acceptance: whole-tarball sha256 in the DATA-MAP backup log, Drive listing verified, tar listing shows worker.js present.")
add("Back up the proof-ledger remainder (rs/ build-output-excluded tree beyond the Drive-verified core) to Drive",
    "The core (manifest, pubkey, rs/src) is already Drive-verified; the remaining eligible tree is 43,945,984 B. Acceptance: tarball sha256 recorded, listing verified, DATA-MAP note updated so proof-ledger no longer reads as partially covered.")

# ---------- Theme N: core refresh triggers (3) ----------
add("Refresh keys.tar.gz in Drive on any key-file change and verify the new tarball by listing",
    "Event trigger: any add/rotate/remove in ~/workspace/keys/ (20 files today). No key value is printed or logged by the refresh. Acceptance: refreshed tarball (expected ~1,905 B class) listing-verified in folder " + FOLDER + ", tar-time file count recorded, prior tarball marked superseded.")
add("Refresh the percyphon roster vault tarball after any roster or persona change",
    "Event trigger: roster.json, receipts.jsonl or personas/ changes. Acceptance: refreshed tarball sha256 recorded in BACKUP-INVENTORY, Drive listing size match, vault file count (10) reconfirmed at tar time.")
add("Refresh proof-ledger-core.tar.gz on a manifest-growth trigger (every 1,000 new signature entries)",
    "The signature manifest grows with every signed deliverable estate-wide. Acceptance: trigger threshold recorded in DATA-MAP, first triggered refresh listing-verified with the manifest line count at tar time stated.")

# ---------- Theme O: verification of completed legs (5) ----------
add("Reconcile the Drive backup folder's live listing against BACKUP-INVENTORY's 39-file close-out state",
    "Folder " + FOLDER + " held 39 files / 2,054,981,438 B at the inventory close (~17:0xZ) and has grown since (oracle-signup, drive-archive-embed parts). Acceptance: full listing diffed against the inventory table, every added object attributed to a lane and a backup-log row, unexplained objects = 0.")
add("Re-hash the six non-code core tarballs by re-download and compare against the inventory sha256 values",
    "keys, root-standing-files, memory-tree, percyphon-roster, ledger-live, proof-ledger-core. Acceptance: 6/6 recomputed sha256 values equal the BACKUP-INVENTORY records (ledger-live compared at its tar-time watermark), results table appended to the inventory.")
add("Cross-check BACKUP-INVENTORY and DATA-MAP for coverage disagreements and reconcile them into one coverage statement",
    "Two lanes wrote two records on the same day; disagreements (e.g. testrepo) are already known to exist. Acceptance: disagreement list enumerated, each item resolved to one authoritative state, reconciled coverage statement signed into DATA-MAP.")
add("Write the one-page backup coverage summary for Zack (what is safe, what is only-here, what is owed) and sign it",
    "Acceptance: summary states counts for GIT-REMOTE / IN-DRIVE / IN-R2 / ONLY-HERE with bytes, names the multi-day queue honestly as partial, and carries a wsign signature; numbers match DATA-MAP totals exactly.")
add("Archive the oracle-signup pipeline proof (tarball record + backup_tree.sh) as the reference implementation of the backup pipeline",
    "oracle-signup (2,741 B, sha256 40343f7582df87f0a60d2c29792545c9a53c63395c90578d9af71a64a6d5807f) was the end-to-end smoke test every later tree follows. Acceptance: driver script + smoke-test record preserved together in the backup records with a header naming the pipeline invariants (exclusions, 90 MiB parts, sha + listing verify, staging deletion).")

# ---------- Theme P: data-side backups beyond workspace trees (8) ----------
add("Back up the eventd state and hooks scripts (~/workspace/eventd/state, ~/hooks) to Drive as one tarball",
    "eventd's outbox (state/events.jsonl) and the hook scripts are the estate's wake layer and live outside the repo trees. Acceptance: tarball sha256 recorded, Drive listing verified, tar listing shows the fullsend-wave-done and never-done hook scripts present.")
add("Back up the capability-registry hash-chained store to Drive",
    "The registry (~/workspace/capability-registry) holds the advertised/installed/reachable/proven states for the whole estate. Acceptance: tarball sha256 + listing verified, store audit command runs clean against the restored copy in scratch.")
add("Back up the notion-board extract archive (row files + authoring/posting scripts) to Drive",
    "The board's source extracts are the refresh path for all 26 projects' rows. Acceptance: tarball contains rows_*.jsonl for every wave plus BOARD.md, sha256 recorded, listing verified.")
add("Back up the ledger sidecar databases (id-index.sqlite, embeddings.sqlite) alongside each ledger snapshot",
    "Sidecars ride inside ledger-live.tar.gz today but are not separately tracked as they regenerate. Acceptance: sidecar sizes + sha256 recorded per snapshot in DATA-MAP, restore drill reads both back.")
add("Back up the side-chats export tree (~/side-chats) to Drive as its own tarball",
    "Side chats hold lane transcripts not present in any repo. Acceptance: tarball sha256 recorded, Drive listing verified, file count matches a fresh census of ~/side-chats.")
add("Back up the Cloudflare Worker source set (exchange worker.js rollback, ai-router JS, translink-repeater, ctcc-router) as one tarball",
    "Deployed Workers have local source, but the rollback copies are the safety net if a deploy goes bad. Acceptance: tar listing names each worker source, sha256 recorded, listing verified; the set is labelled rollback-only.")
add("Back up the custom connectors and custom skills trees (~/workspace/custom-connectors, ~/workspace/custom-skills) to Drive",
    "These hold the provider wiring and playbooks every lane depends on; credential values stay in the vault - this tarball is code and docs only, scrub-gated before upload. Acceptance: scrub-gate output shows 0 secret hits, tarball sha256 recorded, Drive listing verified.")
add("Record the credential-custody backup procedure (Secure Vault export path) as a boarded runbook without any credential values",
    "The procedure, not the secrets: where custody records live, how an export would be taken, who holds it. Acceptance: runbook file exists in the backup records, contains 0 credential values (grep-verified against the scrub patterns), and names the vault as the only source.")

# ---------- Theme Q: failure-mode drills (7) ----------
add("Test gzip truncation recovery: cut a test tarball mid-stream and prove the restore path fails loudly, never silently",
    "Acceptance: drill log shows the restore aborting with a named error and a non-zero exit, and the DATA-MAP restore procedure gains the truncation check line.")
add("Run the lost-part drill: remove one staged part before upload and prove the driver detects the gap at verification",
    "Acceptance: verification step reports the missing part by index, the tree is not marked VERIFIED, drill transcript preserved.")
add("Simulate a Drive quota refusal and record the driver's behaviour and the operator response",
    "Drive plan is 5 TB with 303.8 GB used, so this is a rehearsed response, not an expectation. Acceptance: simulated refusal produces a ledgered alert and a paused queue state - no partial tree marked verified - and the response steps are written into DATA-MAP.")
add("Write the box-loss recovery order of operations (keys -> ledger -> DB snapshot -> code) as a timed tabletop exercise",
    "Acceptance: tabletop runbook exists, each step names its source object id and expected duration from the measured restore rates, and one full tabletop walkthrough is logged with a total estimated RTO.")
add("Recover a corrupted queue.txt from the DATA-MAP queue table and prove the rebuilt queue matches the original order",
    "queue.txt is the driver's brain; DATA-MAP holds the same 489-row table in durable form. Acceptance: rebuilt queue.txt diffs clean against the DATA-MAP table (489 rows, same order, same sizes).")
add("Test the wrong-folder guard: prove backup_tree.sh refuses to upload outside the two named Drive folders",
    "Acceptance: drill with a bogus folder id aborts before any upload, the two allowed folder ids are named in the driver configuration, refusal logged.")
add("Test split-name collision handling by re-tarring a completed tree and proving part names cannot overwrite the verified set",
    "Acceptance: re-tar of oracle-signup produces a distinct object name or an explicit refusal, the original verified object untouched, behaviour recorded in DATA-MAP.")

# ---------- Theme R: throughput + ETA (5) ----------
add("Measure the per-part proxy session-init stall and test a persistent-session upload path for the Drive CLI",
    "Parts land at ~2-3.5 min each with a per-part session-init stall; across ~1,700 remaining parts this is the queue's dominant cost. Acceptance: stall measured in seconds over 10 parts, persistent-session variant measured the same way, delta stated in DATA-MAP.")
add("Trial 2-way parallel part uploads on one mid-queue tree and measure the rate change against the single-stream pace",
    "Acceptance: trial tree's MB/s recorded beside its single-stream peers, any Drive rate-limit response logged verbatim, go/no-go for wider parallelism recorded with the reason.")
add("Evaluate the rclone Drive backend against the CLI path for the remaining queue and record the comparison",
    "rclone is already configured for R2 via drive-safer's wrapper. Acceptance: same-tree upload through both paths with MB/s and failure modes compared in DATA-MAP, one path named as the queue standard with the reason.")
add("Publish the queue ETA model from measured rates (bytes remaining / median MB/s) in the DATA-MAP state section",
    "Acceptance: state section shows bytes remaining, median rate, and a date range for completion, recomputed from backup-log data rather than the original ~0.4-1 MB/s estimate.")
add("Produce the mid-queue checkpoint report at 50% of tar-eligible bytes verified",
    "Acceptance: report states trees and bytes verified at the checkpoint, the measured median rate, the revised ETA, and any trees that failed verification and their dispositions; report is wsign-signed.")

# ---------- Theme T: Drive-side data protection (6) ----------
add("Mirror both Drive backup folders' manifests (names, ids, sizes, sha256) to R2 as manifest-level redundancy",
    "If Drive access is lost, the manifest is the map to everything. Acceptance: manifest objects present under an R2 backup-manifests prefix, object count matches the Drive listing count, refresh trigger named.")
add("Back up the 97,106-row Drive inventory and the census artifacts as one signed set",
    "The inventory is the only complete map of Zack's Drive. Acceptance: set (inventory + DATA-MAP + BACKUP-INVENTORY) tarred, sha256 recorded, stored in folder " + FOLDER + " and listed in RESTORE-POINTS.")
add("Verify the db-backup staging tree (workspace/db-backup-2026-11-23) part-by-part against the recovery folder set",
    "The staging tree is classed IN-DRIVE (19,470,458,880 B du, 30 files) as a copy of the Drive-verified snapshot set. Acceptance: every staging part size-matches its recovery-folder counterpart, or the diffs are enumerated and the class corrected in DATA-MAP.")
add("Execute the recovery folder's RESTORE.md instructions verbatim in a scratch environment and log every deviation",
    "Documentation-accuracy check, distinct from the restore drill: the instructions are followed literally by a fresh reader. Acceptance: deviation log shows 0 blocking deviations, or RESTORE.md is corrected and the corrected version re-verified by upload listing.")
add("Mirror DATA-MAP and BACKUP-INVENTORY themselves into the Drive backup folder root as standalone objects",
    "Both maps currently live inside the full-send tree (queue #6) - they should also be readable without restoring a 6.3 GB tree. Acceptance: both files present as standalone objects in folder " + FOLDER + " with sizes matching the local files at upload time.")
add("Record the Drive-side corpora with no local copy (Takeout sets, 50-Archives) in RESTORE-POINTS with their Drive locations",
    "RESTORE-POINTS must cover data that was born in Drive, not just box data. Acceptance: each corpus entry names its Drive folder id, size, and ingest state, cross-checked against the master inventory counts.")

# ---------- Theme U: completion + closure (13) ----------
add("Reconcile the full queue at completion: 489/489 trees VERIFIED in Drive or carrying a named exception",
    "Acceptance: final count from the backup log shows 489 trees dispositioned, every exception (e.g. platform-blocked trees) named with its blocker, 0 trees in an unrecorded state.")
add("Re-run the ONLY-HERE census after queue completion and prove the unexplained only-here count is zero",
    "Acceptance: fresh census table in DATA-MAP with the ONLY-HERE class at 0 unexplained trees (git-pushed, Drive-verified, R2-verified or named-exception for every tree).")
add("Write the backup programme close-out report with final counts, rates and exceptions, and sign it",
    "Acceptance: report states trees/bytes verified per target (Drive, R2, git), median rates, the exception list, and carries a wsign signature; numbers match the final backup log exactly.")
add("Rewrite the DATA-MAP state section to the programme's final state",
    "Acceptance: state section no longer says PARTIAL, names the completion date, final totals and the location of the close-out report.")
add("Hand the backup queue's stall-wake to the never-done hook family so an idle queue wakes a lane",
    "Event-driven, per doctrine: the hook fires on queue-state stall while un-done trees remain. Acceptance: hook configuration names the queue state file and the un-done condition, and a planted-stall dry run wakes the target chat.")
add("Restore three randomly selected completed trees end-to-end as the programme's final sampling proof",
    "Acceptance: seeded random selection recorded, 3/3 trees restore with sha256-verified tarballs and census-matching file counts, results in the close-out report.")
add("Archive backup_tree.sh and the final queue.txt state into the proof-ledger docs as the programme's tooling record",
    "Acceptance: both files present in the archive location with a header recording the programme dates and final counts, archive entry wsign-signed.")
add("Audit all backup staging directories at close-out and prove no tree's only copy sits in staging",
    "Covers ~/workspace/full-send/.tmp/ and any per-lane staging. Acceptance: staging inventory lists every remaining file with its disposition (duplicate of a verified object, or promoted to a queue item), 0 unaccounted files.")
add("Refresh the board's Backup and Data row states from the final DATA-MAP in one reconciliation pass",
    "Acceptance: every BKX row's state matches its DATA-MAP disposition, BACKUP-DRIVE-FULL's evidence updated with the final counts, mismatches = 0.")
add("Produce the per-tree coverage CSV (tree, class, target, object id, sha256, bytes) as a signed artifact",
    "Acceptance: CSV has 523 census rows, every ONLY-HERE-origin row carries a target and sha256 or a named exception, file is wsign-signed.")
add("Archive the final Drive listings of both backup folders as evidence files in the backup records",
    "Acceptance: listing files for folders " + FOLDER + " and " + RECOVERY + " stored with capture timestamps, object counts matching the coverage CSV.")
add("Close the BACKUP-DRIVE-FULL board row with the final verified counts as its completion evidence",
    "State transition is boarded, not executed by this item's author: the row closes when the queue reconciliation item verifies. Acceptance: row evidence carries trees verified, bytes verified, exception list and the close-out report's sha256.")
add("Run an independent second-lane verification of a 10-tree random sample's Drive listings against the backup log",
    "Coordinator-independent check, seeded selection. Acceptance: 10/10 sampled trees' Drive listings match their backup-log rows (parts, sizes, sha256) or every mismatch is named in the close-out report.")

# ---------- Gate ----------
assert len(rows) == 197, f"count {len(rows)}"
existing = ["Full workspace data backup to Drive (census + ONLY-HERE trees)",
            "Post-drain hypertimeline snapshot to Drive",
            "Estate backup - R2 mirror + GitHub monorepo legs (mfspxz/lucidota-workspace-mirror)"]
def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
seen = {norm(t) for t in existing}
VERBS = set("""back complete verify restore cryptcheck reverify inventory reconcile take split write supersede specify include run measure add record build prove enforce alert audit clean track extend provision mirror sync hand feed decide list confirm publish define upload refresh crosscheck archive test simulate recover evaluate trial produce execute close rerun remove store gate inject rehash sign probe rewrite""".split())
for r in rows:
    t = norm(r["Title"])
    assert t not in seen, f"dup title: {r['Title']}"
    seen.add(t)
    assert "Acceptance:" in r["Evidence"], r["ID"]
    assert r["Status"] in ("SPECIFIED", "QUEUED"), r["ID"]
    first = re.sub(r"[^a-z]", "", r["Title"].lower().split()[0])
    assert first in VERBS, f"title not verb-first: {r['Title']}"
ids = [r["ID"] for r in rows]
assert ids == [f"BKX-{i:03d}" for i in range(1, 198)]
with open("/home/hatch/workspace/notion-board/extract/rows_bkx.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print("GATE PASS:", len(rows), "rows;", Counter(r["Status"] for r in rows))
