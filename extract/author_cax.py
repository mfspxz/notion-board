#!/usr/bin/env python3
"""Author CAX expansion rows (Cross-AI Excavation 3 -> 200) + deterministic quality gate.
All substance from CHATGPT-EXTRACTION-PARTIAL.md (sha e00f7d1e) + GEMINI-EXTRACTION-PARTIAL.md
(sha 48d5d2f7), ledger seq 17718/17719. No invented chats, files, or claims."""
import json, re

PROJ = "Cross-AI Excavation"
SRC = "Expansion Wave 6"
BROWSER = "browser task (cloud)"
MAIN = "main chat"
MEM = "memory-system track (main chat)"
ZACK = "Zack (decision)"

rows = []
def add(title, evidence, status="QUEUED", owner=MAIN):
    rows.append({"ID": f"CAX-{len(rows)+1:03d}", "Title": title, "Project": PROJ,
                 "Status": status, "Owner": owner, "Evidence": evidence, "Source": SRC})

GPT = ("Source: ChatGPT account (display name 'Hector Gonsalvez', Free plan), reached via the Part 3 "
       "browser pass on Zack's relaunch word (XAI-CHATGPT-P3 gate). ")
VERB = ("Extraction under the verbatim standard (quote + conversation URL + capture timestamp per passage) "
        "into ~/workspace/cross-ai-report/. ")

# ---------- Theme A: Part 3 relaunch & access (4) ----------
add("Relaunch the ChatGPT Part 3 browser pass and land the Google sign-in for maroonedpilot@gmail.com",
    GPT + "Sign-in path = Continue with Google on the account owning interview chat "
    "6b0456a1-33fc-83e8-b576-429f98667051; if a code challenge appears it uses the sealed-reference flow "
    "(Zack's standing code-retrieval delegation) - a password is never requested in chat. "
    "Acceptance: the session reaches the ChatGPT sidebar with the interview conversation visible, the landing "
    "is timestamped in CHATGPT-EXTRACTION-PART3.md, and XAI-CHATGPT-P3's blocker is recorded cleared.",
    status="SPECIFIED", owner=BROWSER)
add("Confirm the ChatGPT account's total conversation count from the fully loaded sidebar",
    "Pass 1 left the total unconfirmed (the list was still loading; >=16 titles seen, 6 chats extracted). "
    "Acceptance: one integer count recorded in CHATGPT-EXTRACTION-PART3.md with capture timestamp, or the "
    "sidebar's own truncation behaviour documented verbatim if no total is exposed.",
    status="SPECIFIED", owner=BROWSER)
add("Capture the full ChatGPT sidebar title manifest (pinned + recents) to cross-ai-report/chatgpt-sidebar-manifest.json",
    GPT + "Acceptance: the manifest lists every visible title with its conversation URL, and its entry count "
    "equals the confirmed total or the shortfall is named entry-by-entry.", owner=BROWSER)
add("Record the ChatGPT account identity surface (display name 'Hector Gonsalvez', Free plan) into the excavation account record",
    "As shown in the pass-1 UI and recorded in CHATGPT-EXTRACTION-PARTIAL.md. "
    "Acceptance: the account record carries display name, plan tier, and capture timestamp, each quoted from "
    "the UI; no inference added.", owner=BROWSER)

# ---------- Theme B: the 10 unopened ChatGPT chats, individually (10) ----------
UNOPENED = ["Compare Memory Suites", "Lucidota Document Request", "Assess Lucidota System",
            "Codebase Census Audit", "Build Readiness Review", "Create Game Work Orders",
            "Architecture Review (1)", "Architecture Review", "Game art direction (1)",
            "Research RTS Selection Design"]
for name in UNOPENED:
    extra = ("This is the chat the pass-1 browser window died on. " if name == "Compare Memory Suites" else "")
    add(f"Open and extract the ChatGPT conversation '{name}' in full",
        GPT + extra + "Named NOT opened in CHATGPT-EXTRACTION-PARTIAL.md Part 3. " + VERB +
        "Acceptance: the extraction file exists with its sha256 recorded in the Part 3 record, message count "
        "and first/last timestamps stated, and every claim-bearing passage quoted, not paraphrased.",
        owner=BROWSER)

# ---------- Theme C: already-opened chats, deepening / QA (6) ----------
add("Re-verify the 'Build Evaluation Breakdown' extraction against the live ChatGPT conversation",
    "Pass-1 extraction recorded Park Send Wreck ratings Visual 9.3 / Structure 9.2 / Mechanical 5.4 / "
    "Design 6.1 / Content 6.9 / Technical 6.5 / overall 9.2, 4 phases, Phase 1 = 'The Living City Phase'. "
    "Acceptance: each number matched verbatim in the live chat or the discrepancy written into the "
    "extraction-QA addendum; the quote 'You have a beautiful diorama. Now make it breathe.' located or "
    "flagged absent.", owner=BROWSER)
add("Re-verify the 'Build rating' extraction against the live ChatGPT conversation",
    "Pass-1 extraction recorded 9.2/10 overall and Vision 9.5. "
    "Acceptance: both numbers matched verbatim in the live chat or the discrepancy logged in the QA addendum.",
    owner=BROWSER)
add("Re-verify the 'Engineering Assessment' extraction against the live ChatGPT conversation",
    "Pass-1 extraction recorded the delivered line 'the estate is real, but it is not yet a system' and the "
    "recommendation to stop building new and finish Park Send Wreck first. "
    "Acceptance: both passages located verbatim or flagged absent in the QA addendum.", owner=BROWSER)
add("Extract the 'Audit Park Send Wreck' conversation's 36-section prompt and pasted code provenance in full",
    GPT + "The pass-1 record notes a 36-section prompt, pasted temporal_graph.rs / parkwreck-estate, commit "
    "c53fddc58, and a 974 MB GIS archive with sha 4cd37b13... " + VERB +
    "Acceptance: the 36 section headings enumerated in the extraction file (count = 36 or the shortfall "
    "named), and the commit id and archive sha quoted exactly.", owner=BROWSER)
add("Extract the 'Muse orchestration instructions (1)' conversation in full (ORNAMENT source text)",
    GPT + "Named in the partial as the source of ORNAMENT, Krampus Express, Phosphorae, and the handshake "
    "ontology; it also holds the unsent composer draft, which is handled by its own two items and is NOT "
    "sent by this extraction. " + VERB +
    "Acceptance: every named-system passage quoted with locator, and occurrence counts for ORNAMENT / "
    "Phosphorae / handshake recorded in the extraction file.", owner=BROWSER)
add("Extract the original 'Muse orchestration instructions' conversation in full (NEVER-DONE cron record)",
    GPT + VERB + "Acceptance: the cron record text quoted, and its poll interval and hook wording matched "
    "against our NEVER-DONE records or the divergences listed in the extraction file.", owner=BROWSER)

# ---------- Theme D: unsent composer draft (2) ----------
add("Transcribe the unsent composer draft from 'Muse orchestration instructions (1)' verbatim into the extraction record, marked UNSENT",
    "The draft was recorded as found in pass 1 and was NOT sent; this item preserves it as evidence only. "
    "Acceptance: the draft text is present in the extraction record exactly as displayed under an UNSENT "
    "header, and zero send actions were taken (no send control touched).", owner=BROWSER)
add("Record the unsent composer draft's disposition as record-only pending Zack's explicit word",
    "GATED: any send or use of the draft needs Zack's per-task say-so; this item fixes only the default "
    "(record-only). Acceptance: the disposition line is written into the FULL REPORT conflicts register and "
    "this row's evidence; the row stays QUEUED until Zack rules.", owner=ZACK)

# ---------- Theme E: 12 project interiors (12) ----------
PROJECTS12 = ["Find me a Laptop", "Cute City Tricycle Corp", "Cleo Iris Art", "Park Send Wreck",
              "Qwen 3.8 27b", "SaltSpring Slasher", "Combs map for Nick", "Soleita Festival", "KTCP",
              "Kicking The Can Pants", "Cute City", "Clown house"]
for name in PROJECTS12:
    extra = ""
    if name == "Park Send Wreck":
        extra = ("The interior pass also captures the project's custom GPT surface (name, instructions "
                 "presence, knowledge-file list); the files themselves are read under their own items. ")
    if name == "KTCP":
        extra = ("ChatGPT's Q2 answer left KTCP's expansion unknown; any expansion text shown in the "
                 "project surface is captured verbatim. ")
    if name == "Cute City Tricycle Corp":
        extra = "Overlap with our CCTC company records is noted for the claim-verification pass. "
    add(f"Open the ChatGPT project '{name}' and inventory its interior (chats, files, instructions)",
        GPT + "One of the 12 unique project interiors NOT opened in pass 1 (13 sidebar entries, Park Send "
        "Wreck duplicated). " + extra +
        "Acceptance: the interior inventory in cross-ai-report/ lists every chat title + URL and every file "
        "name inside the project, counts stated, and empty surfaces recorded as empty, not skipped.",
        owner=BROWSER)

# ---------- Theme F: Library 20 items individually (20) ----------
LIB = ["Checkpoint", "Code-Reality-Check", "Source-Discovery-Queue.json", "Project-Family-Map.json",
       "Resume-and-MUMON-Evidence.json", "Temporal-Graph.html", "Memoir-Project-Register.json",
       "Memoir-and-CV.md", "Memoir-and-CV.docx", "Memoir-and-CV.pdf", "Source-Recovery-Request.md",
       "Memoir-Research-Checkpoint.zip", "Evidence-and-Project-Register.md", "Temporal-Graph.json",
       "Interview-State.json", "Interview-Question-Bank.json", "Drive-Extraction-Package.zip",
       "Extract-History-in-Drive.ipynb", "1789332876441.jpeg", "History-Archive-Access(1).md"]
for name in LIB:
    if name.endswith(".zip"):
        add(f"Inventory the ChatGPT Library archive '{name}' contents without altering the original",
            GPT + "Ponyboy-set Library item; contents NOT read in pass 1. "
            "Acceptance: a member listing with per-member sizes + sha256 recorded in cross-ai-report/library/, "
            "and the original file's sha256 identical before and after the inventory.", owner=BROWSER)
    elif name == "1789332876441.jpeg":
        add("Identify the ChatGPT Library item '1789332876441.jpeg' by content description and provenance",
            GPT + "The only unnamed Library item; contents NOT read in pass 1. "
            "Acceptance: the file is captured with sha256 recorded and its content described in the "
            "extraction record (objects, scene, visible text); no biometric identification is performed "
            "or claimed.", owner=BROWSER)
    else:
        add(f"Read the ChatGPT Library item '{name}' in full and extract its claims into the Ponyboy evidence sheet",
            GPT + "Ponyboy-set Library item; contents NOT read in pass 1. "
            "Acceptance: the content is captured to cross-ai-report/library/ with sha256 recorded, and the "
            "per-file summary + claim/entity extraction sheet row is completed; an unreadable or corrupt "
            "state is recorded with its reason if it occurs.", owner=BROWSER)

# ---------- Theme G: Library folders + settings/memory surfaces (8) ----------
add("Map the ChatGPT Library's 10 folders to its 20 items in a folder-item manifest",
    "Folders per the partial: Find me a Laptop, Qwen 3.8 27b, Park Send Wreck, SaltSpring Slasher, "
    "Combs map for Nick, Soleita Festival, KTCP, Analyses, Cute City, Metal Fucking Sparkle Pony Ops Manual. "
    "Acceptance: the manifest assigns all 20 items to a folder (or 'unfiled'), item counts sum to 20, and "
    "the folder count is confirmed as 10 or corrected with evidence.", owner=BROWSER)
add("Capture the ChatGPT Settings personalization surface (custom instructions) verbatim",
    GPT + "Settings/memory surfaces were NOT accessed in pass 1. "
    "Acceptance: the full custom-instructions text is quoted into the account record with capture "
    "timestamp; empty fields are recorded as empty.", owner=BROWSER)
add("Capture the ChatGPT Memory surface (saved memories list) verbatim",
    GPT + "Settings/memory surfaces were NOT accessed in pass 1. "
    "Acceptance: every saved-memory entry is quoted and counted, and the count is stated in the account "
    "record.", owner=BROWSER)
add("Capture the ChatGPT data-controls settings state (history and training toggles) as displayed",
    GPT + "Acceptance: each toggle's state is recorded exactly as displayed with capture timestamp, and "
    "no setting is changed by the capture.", owner=BROWSER)
add("Reconcile the Library's Drive-Extraction-Package.zip against the estate's History Archive extraction artifacts",
    "The package is ChatGPT-side tooling for extracting Zack's Drive history; our estate holds its own "
    "Drive-extraction artifacts. Acceptance: the package member list is compared against the estate "
    "artifacts by name + sha256 and the match/mismatch table is written into the extraction-QA addendum.")
add("Reconcile the Library's Temporal-Graph.html and Temporal-Graph.json against our Temporal Graph system records",
    "Acceptance: both files' structure (node and edge counts) is extracted and compared with the recorded "
    "system, and the divergence list is written into the extraction-QA addendum.")
add("Match the 20 Library items against Drive by sha256 and record which already exist in our custody",
    "Acceptance: 20/20 items carry a custody verdict (in Drive with object id / only in ChatGPT / "
    "unreadable) in a table in the extraction-QA addendum.")
add("Record the ChatGPT account's data-export path for the FULL REPORT's provenance section",
    GPT + "Acceptance: the Settings export surface's options and delivery method are quoted into the "
    "account record; no export is triggered by this item.", owner=BROWSER)

# ---------- Theme H: interview-chat verbatim QA (6) ----------
INT = ("Interview chat https://chatgpt.com/c/6b0456a1-33fc-83e8-b576-429f98667051 is the authoritative "
       "verbatim record (pass 1, ledger 17718); CHATGPT-EXTRACTION-PARTIAL.md carries summaries. ")
add("Audit interview Q1 (who Zack is) verbatim against CHATGPT-EXTRACTION-PARTIAL.md",
    INT + "Acceptance: every clause of the partial's Q1 summary is traced to a quoted passage in the chat "
    "or listed as untraced in the extraction-QA addendum.", status="SPECIFIED", owner=BROWSER)
add("Audit interview Q2's 32-project list verbatim (names and order) against the partial",
    INT + "Acceptance: the live list is transcribed exactly, the count is confirmed as 32 or the true "
    "count stated, and every name diff against the partial is listed.", status="SPECIFIED", owner=BROWSER)
add("Audit interview Q3's 13-system list verbatim against the partial",
    INT + "Acceptance: the live list is transcribed exactly, the count is confirmed as 13 or corrected, "
    "and every diff is listed.", status="SPECIFIED", owner=BROWSER)
add("Audit interview Q4's standing-instructions list verbatim against the partial",
    INT + "Acceptance: every instruction in the partial's Q4 list is located in the chat or flagged "
    "untraced in the QA addendum.", status="SPECIFIED", owner=BROWSER)
add("Audit interview Q5's recurring-themes list verbatim against the partial",
    INT + "Acceptance: every theme and frustration in the partial's Q5 list is located in the chat or "
    "flagged untraced in the QA addendum.", status="SPECIFIED", owner=BROWSER)
add("Audit interview Q6 and Q7 verbatim and produce the interview QA addendum",
    INT + "Acceptance: the addendum in cross-ai-report/ covers Q1-Q7 with a per-question verdict, and "
    "Q7's recovery ranking is quoted exactly (Ponyboy/Memoir, then Park Send Wreck, then Muse "
    "orchestration files).", status="SPECIFIED", owner=BROWSER)

# ---------- Theme I: Q2 32-project ternary verification, one per project (32) ----------
Q2 = [
 ("Park Send Wreck", "Flagged in the partial as absent from the full-send campaign register despite a 9.2/10-rated build, its own GPT, and a 36-section audit; SkidZ (game-dev chat) is a different project and must not be conflated with it."),
 ("Cute City", "The umbrella programme in our records; the verdict cites the estate registry row."),
 ("Cute City Tricycle Corp", "Our records carry the tricycle company as a real co-founded entity; the verdict compares scope, not just the name."),
 ("Lucidota/Exocortex", "The system this excavation serves; the verdict cites MEMORY.md and the workspace trees."),
 ("Muse (orchestration sense)", "ChatGPT means an orchestration system (NEVER-DONE cron, REGISTER, requirement matrix, MASTER-INVENTORY, ledger), not the Muse product; the verdict states which sense the estate evidence supports."),
 ("Organelle Ecosystem", "The verdict cites ~/workspace/organelles/ and the organelle registry counts."),
 ("Master Factory Directive", "The verdict cites the signed directive file (ledger 17697)."),
 ("Memory Suites", "Q2 says 'assessed - hybrid recommended'; the verdict checks that against the MNEME build records and the Mem0 comparator work."),
 ("Ponyboy/Memoir Project", "Corroborated on the ChatGPT side by the 20-item Library set; the verdict cites the Library manifest and any estate memoir files."),
 ("Temporal Graph", "Corroborated on the ChatGPT side by Library Temporal-Graph.html/.json; the verdict cites those plus estate records."),
 ("History Archive", "Corroborated on the ChatGPT side by Extract-History-in-Drive.ipynb and History-Archive-Access(1).md in the Library."),
 ("Engineering Assessment", "Also an extracted chat (a delivered assessment); the verdict states whether the evidence supports a delivered artifact, an ongoing project, or both."),
 ("Build Evaluation", "Also the pinned chat 'Build Evaluation Breakdown'; the same artifact-vs-project adjudication applies."),
 ("Codebase Census Audit", "Also an unopened chat title (its extraction is a Theme B item); this verdict covers the claimed project's existence in our records."),
 ("Build Readiness Review", "Also an unopened chat title; the same adjudication applies."),
 ("Architecture Review", "Two chats carry this name family ('Architecture Review' and 'Architecture Review (1)'); the verdict covers the claimed review programme."),
 ("Game Art Direction", "Also an unopened chat title ('Game art direction (1)'); the verdict covers the claimed workstream."),
 ("Game Work Orders", "Also an unopened chat title ('Create Game Work Orders'); the verdict covers the claimed workstream."),
 ("RTS Selection Design", "Also an unopened chat title ('Research RTS Selection Design'); Q3 separately lists an RTS Game in design phase."),
 ("Find Me a Laptop", "Also a ChatGPT project and a Library folder; our records carry the free-flagship-laptop hunt goal."),
 ("KTCP", "Q2 records the expansion as unknown to ChatGPT; any expansion is established from our records only, never from ChatGPT."),
 ("Kicking The Can Pants", "Also a ChatGPT project; our records carry a KTCP website work-order page, and the verdict must not merge the two names without evidence."),
 ("SaltSpring Slasher", "Also a ChatGPT project; the spelling is reconciled by its own item, and the verdict cites our Salt Spring Slasher records."),
 ("Combs Map for Nick", "ChatGPT's spelling; our records say Coombs Map. The spelling is reconciled by its own item."),
 ("Soleita Festival", "Also a ChatGPT project; the verdict cites our Soleita records."),
 ("Cleo Iris Art", "Also a ChatGPT project; the verdict cites our Cleo Iris records."),
 ("Clown House", "Also a ChatGPT project ('Clown house'); no estate record is known - an unknown verdict with the searches named is an acceptable outcome."),
 ("Qwen 3.8 27b", "A model name carried as a project and a Library folder; the verdict states what artifact, if any, it refers to in our records."),
 ("Metal Fucking Sparkle Pony Ops Manual", "Also a Library folder; the verdict cites any estate manual artifact or records unknown with searches named."),
 ("The Analyses", "Also a Library folder name ('Analyses'); the verdict covers both senses (project vs folder)."),
 ("Build Rating", "Also an extracted chat; the same artifact-vs-project adjudication applies."),
 ("Lucidota Document Request", "Also an unopened chat title; the verdict covers what document was requested and whether it exists in our records."),
]
for name, note in Q2:
    add(f"Verify ChatGPT's Q2 claim of project '{name}' against the estate records (proven/disproven/unknown)",
        "Claim source: interview Q2 (32 named projects). " + note + " "
        "Acceptance: the verdict is recorded in the cross-AI claim register with the estate source cited "
        "(file path, ledger seq, or registry row), or as unknown with the searches run named.")

# ---------- Theme J: Gemini remainder (18) ----------
GEM = ("Source: Gemini account, fresh browser pass. The introduction was already SENT in pass 1 "
       "(ledger 17719) and is NOT re-sent. ")
add("Relaunch the Gemini excavation in a fresh browser pass without re-sending the introduction",
    GEM + "Acceptance: the pass-2 record is opened in cross-ai-report/, zero introduction messages are "
    "sent (outbox checked), and the history sidebar is reached.", status="SPECIFIED", owner=BROWSER)
add("Capture the Gemini sidebar's conversation titles into cross-ai-report/gemini-conversation-manifest.json",
    GEM + "Pass 1 captured the count only (122; titles not captured). "
    "Acceptance: the manifest carries title + URL per entry, and its entry count equals 122 or the true "
    "count with the delta explained.", owner=BROWSER)
BANDS = [(1, 10), (11, 20), (21, 30), (31, 40), (41, 50), (51, 60), (61, 70), (71, 80),
         (81, 90), (91, 100), (101, 110), (111, 122)]
for lo, hi in BANDS:
    add(f"Read Gemini conversations {lo}-{hi} of the manifest in full and extract their claims",
        GEM + "Full-take rule: a conversation counts as read only when read in full; anything less is "
        "recorded PARTIAL with the unread remainder named. "
        f"Acceptance: every conversation in band {lo}-{hi} has an extraction file or a named failure, the "
        "band's claim/entity extraction sheet rows are completed, and the band read-count is stated.",
        owner=BROWSER)
add("Run the 7-question interview with Gemini using the identical question set as ChatGPT's",
    GEM + "The identical questions keep the two AIs' answers comparable for the FULL REPORT. "
    "Acceptance: all 7 answers are captured verbatim into the Gemini extraction record with the "
    "conversation URL, and any unanswered question is named.", owner=BROWSER)
add("Capture the Gemini Gems list (names and instruction surfaces)",
    GEM + "Gems were NOT reached in pass 1. "
    "Acceptance: every Gem is listed with its instructions quoted verbatim, or marked inaccessible with "
    "the reason.", owner=BROWSER)
add("Capture the Gemini saved-info and personalization surface verbatim",
    GEM + "Saved-info was NOT reached in pass 1. "
    "Acceptance: the full text is quoted with capture timestamp; an empty state is recorded as empty.",
    owner=BROWSER)
add("Re-verify the 2 pass-1 Gemini extractions verbatim (cl33-opLM critique; Shambhala mesh networking)",
    "GEMINI-EXTRACTION-PARTIAL.md records exactly 2 conversations read in full before the pass terminated. "
    "Acceptance: both conversations are re-read in the fresh pass and the partial's characterizations are "
    "confirmed or corrected line-by-line in the extraction-QA addendum.", owner=BROWSER)

# ---------- Theme K: Gemini claim verification (8) ----------
add("Verify Gemini's cl33-opLM architecture claims against the estate's cl33-opLM artifacts",
    "Claim source: the pass-1 Gemini conversation critiquing the cl33-opLM architecture. "
    "Acceptance: per-claim verdicts in the claim register, each citing the estate artifact checked or "
    "recorded unknown with the searches named.")
add("Verify Gemini's Shambhala mesh-networking claims against the estate's shambhala materials",
    "Claim source: the pass-1 Gemini conversation on Shambhala festival mesh networking. "
    "Acceptance: per-claim verdicts in the claim register, each citing the estate material checked or "
    "recorded unknown with the searches named.")
add("Extract Gemini's claims about Zack's identity into the cross-AI claim register",
    "Sources: the Gemini interview (once run) plus the read remainder conversations. "
    "Acceptance: every identity claim is entered with its source locator, and the register states the "
    "count entered.")
add("Extract Gemini's claims about Lucidota and the exocortex into the cross-AI claim register",
    "Acceptance: every Lucidota/exocortex claim from the Gemini surfaces is entered with its source "
    "locator, and the register states the count entered.")
add("Compare Gemini's project list against ChatGPT's 32-project list in an overlap/divergence table",
    "Acceptance: the table covers all 32 ChatGPT names with a Gemini-side state (present / absent / "
    "differently named) and appends any Gemini-only names.")
add("Compare Gemini's standing-instructions list against ChatGPT's Q4 list",
    "Acceptance: a side-by-side table is produced, and every instruction unique to either side is flagged.")
add("Establish Gemini's true conversation total by reconciling the 122 count against the captured manifest",
    "Acceptance: one integer is recorded with the reconciliation - duplicates, missing, and unindexed "
    "entries named - or the 122 count is confirmed exact.", status="SPECIFIED")
add("Establish whether Gemini holds any Ponyboy or Memoir material",
    "ChatGPT's Q7 ranked Ponyboy/Memoir files recovery priority #1; whether Gemini holds any of it is "
    "unknown. Acceptance: the Gemini manifest and read set are searched for Ponyboy/Memoir terms, with "
    "the hit list recorded or a zero-hit statement naming the search scope.")

# ---------- Theme L: FULL REPORT production chain (12) ----------
add("Assemble the FULL REPORT skeleton in ~/workspace/cross-ai-report/ from both partials and the remainder extractions",
    "Inputs: CHATGPT-EXTRACTION-PARTIAL.md (sha e00f7d1e), GEMINI-EXTRACTION-PARTIAL.md (sha 48d5d2f7), "
    "the Part 3 record, and the Gemini pass-2 record. Acceptance: the skeleton lists every input artifact "
    "with its sha256 and section placement; no claim text is written at this step.")
add("Write the FULL REPORT's ChatGPT section from verified extractions only",
    "Acceptance: every paragraph traces to a named extraction file, and summary-only passages are "
    "excluded or explicitly marked as unverified summary.")
add("Write the FULL REPORT's Gemini section from verified extractions only",
    "Acceptance: every paragraph traces to a named extraction file, and summary-only passages are "
    "excluded or explicitly marked as unverified summary.")
add("Build the cross-AI claim register (one row per factual claim, ternary state, stable sha256 ids)",
    "Stable ids are sha256 of the canonical claim record, never a salted hash (estate rule). "
    "Acceptance: the register covers both AIs, and every row carries the claim, its source locator, a "
    "state (proven / disproven / unknown / claimed-unverified), and an evidence pointer.",
    status="SPECIFIED")
add("Run the ternary verification pass over the identity claims in the claim register",
    "Covers who Zack is, the children framing, and the learning-differences claims. "
    "Acceptance: every identity row carries a verdict with an estate citation, or an explicit unknown "
    "with the searches run named.")
add("Run the ternary verification pass over the project-existence claims in the claim register",
    "Acceptance: every project-existence row carries a verdict with an estate citation, and the 32 "
    "Theme I verdicts are linked by claim id.")
add("Run the ternary verification pass over the project-state and rating claims in the claim register",
    "Includes Park Send Wreck's 9.2 overall and its six sub-scores, and the Build rating numbers. "
    "Acceptance: every state/rating row carries a verdict with an estate citation or an explicit unknown.")
add("Run the ternary verification pass over the systems and architecture claims in the claim register",
    "Covers the Q3 systems and both AIs' architecture descriptions. "
    "Acceptance: every systems row carries a verdict with an estate citation or an explicit unknown.")
add("Run the ternary verification pass over the chronology claims in the claim register (dates and sequences)",
    "Acceptance: every chronology row carries a verdict with an estate citation, and date conflicts are "
    "listed with both readings preserved.")
add("Build the FULL REPORT conflicts register with both readings preserved for every disagreement",
    "Minimum contents: the kids-names conflict, the B/P/A scale's provenance, Park Send Wreck's registry "
    "status, and the ORNAMENT/Phosphorae status. Acceptance: every register entry carries both readings "
    "with source locators, and no conflict is resolved by the register itself.", status="SPECIFIED")
add("Draft the FULL REPORT for Zack's review with no conflicted claim adopted",
    "Acceptance: the report file is complete (both AI sections, both registers, coverage statement), and "
    "conflicted claims appear only inside the conflicts register, never as adopted fact.")
add("Prepare the FULL REPORT signing manifest (artifact list + sha256 set) for the parent signature",
    "This lane does not sign; the parent signs. Acceptance: the manifest lists the report, both "
    "registers, the QA addendum, and every extraction file, each with its sha256.")

# ---------- Theme M: named conflicts GATED for Zack (6) ----------
add("Decide the son's-name conflict: ChatGPT's 'Jax' vs our record Rowyn (Zack adjudicates)",
    "GATED - Zack's decision only; the board never resolves this. Preparatory work folded in: a "
    "name-variant conflict table with exact quotes and source locators from both AIs and our people "
    "pages. Both readings stay preserved in the conflicts register meanwhile. "
    "Acceptance: Zack's ruling is recorded verbatim in the register and the ledger, or the row stays "
    "QUEUED with the gate named.", owner=ZACK)
add("Decide the daughter claim: ChatGPT's 'Scarlet' (daughter) vs our record Scarlett, the SSSS case subject",
    "GATED - Zack's decision only. Our records carry Scarlett as the SSSS police-brutality case subject, "
    "not as Zack's daughter; ChatGPT's interview names a daughter 'Scarlet'. Both readings stay preserved "
    "in the conflicts register meanwhile. Acceptance: Zack's ruling is recorded verbatim in the register "
    "and the ledger, or the row stays QUEUED with the gate named.", owner=ZACK)
add("Decide whether the B/P/A rating scale (Baseline/Polished/Apex, Apex 9.5+) is adopted as Zack's scale in our records",
    "GATED - Zack's decision. The scale is new to our records; ChatGPT's Q1/Q4 answers present it as "
    "Zack's own. Preparatory work folded in: an occurrence index of B/P/A across both AI accounts with "
    "exact snippets and context. Acceptance: Zack's ruling is recorded, and if adopted, the scale's "
    "definition is written into our records in his wording.", owner=ZACK)
add("Decide Park Send Wreck's estate-registry candidacy",
    "GATED - Zack's decision. Evidence: a 9.2/10-rated build, its own GPT, a 36-section audit, and a "
    "temporal_graph.rs backend (commit c53fddc58), yet it is absent from the full-send campaign register. "
    "Acceptance: Zack's ruling is recorded, and if candidacy is accepted, a registry row stub is created "
    "pointing at the Park Send Wreck recovery worklist.", owner=ZACK)
add("Decide the unsent composer draft's disposition (leave recorded-unsent or act on it)",
    "GATED - Zack's decision. The draft found in 'Muse orchestration instructions (1)' stays UNSENT "
    "absent his ruling. Acceptance: Zack's ruling is recorded verbatim in the conflicts register, or the "
    "row stays QUEUED with the gate named.", owner=ZACK)
add("Decide whether ChatGPT's Q7 recovery priorities (Ponyboy, then Park Send Wreck, then Muse orchestration) become the recovery queue order",
    "GATED - Zack's decision; the ranking is ChatGPT's own answer to Q7, not our queue. "
    "Acceptance: Zack's ruling is recorded, and the Theme S worklists are ordered accordingly or left "
    "unordered with the gate named.", owner=ZACK)

# ---------- Theme N: ORNAMENT / Phosphorae / handshake ontology (5) ----------
add("Verify ORNAMENT against the estate (workspace, ledger, and hypertimeline searches)",
    "ORNAMENT is named in the Muse orchestration chats and is not in our records. "
    "Acceptance: a verdict (proven / disproven / unknown) is recorded in the claim register with search "
    "coverage numbers stated (sources searched and hit counts).")
add("Verify Phosphorae against the estate (workspace, ledger, and hypertimeline searches)",
    "Phosphorae is named in the Muse orchestration chats and is not in our records. "
    "Acceptance: a verdict (proven / disproven / unknown) is recorded in the claim register with search "
    "coverage numbers stated (sources searched and hit counts).")
add("Verify the handshake-ontology claim against the 'Muse orchestration instructions (1)' source text",
    "Acceptance: the term's context is quoted from the source conversation, and the verdict is recorded "
    "in the claim register with its locator.")
add("Establish what 'Krampus Express' names in the orchestration chats vs our Lucidota-system naming",
    "Our records: the Lucidota system is aka Krampus Express, and CHIMNEY is one pipe inside it. "
    "Acceptance: the ChatGPT-side usage is quoted, and the match or divergence is stated in the "
    "extraction-QA addendum.")
add("File the ORNAMENT, Phosphorae, and handshake-ontology verdicts into the claim register",
    "Acceptance: 3 register rows are updated with verdict + evidence pointers, and any unknown verdict "
    "carries the searches that were run.")

# ---------- Theme O: Claude-archive reservoir + BriteIdeas closure (6) ----------
add("Inventory the unread Claude-archive reservoir (location, size, file manifest)",
    "The BriteIdeas absence closure depends on this reservoir: the original was NOT LOCATED, and this "
    "archive remainder is the one unsearched reservoir. Acceptance: a manifest file with per-file name, "
    "size, and sha256, or a statement that the reservoir cannot be located naming everywhere searched.",
    status="SPECIFIED")
add("Search the Claude-archive reservoir for BriteIdeas material (name and variants)",
    "Acceptance: a hit list with file + span locators, or a zero-hit statement naming the search terms "
    "and the coverage count.")
add("Search the Claude-archive reservoir for Zack projects absent from both AI partials",
    "Acceptance: a candidate list with locators, each candidate marked new-to-records or matched to an "
    "existing record with the citation.")
add("Close or re-open the BriteIdeas absence verdict on the reservoir evidence",
    "Acceptance: the verdict line is updated in the claim register and the full-send record with the "
    "reservoir evidence cited; any absence claim carries its coverage numbers.")
add("Inventory ChatGPT-export archives in Drive bearing on the excavation (Drive-Extraction-Package lineage)",
    "Acceptance: a Drive name-field search with coverage stated, and any found archives listed with "
    "object ids and sizes.")
add("Inventory Gemini and Google Takeout archives in Drive bearing on the excavation",
    "Acceptance: a Drive name-field search with coverage stated, and any found archives listed with "
    "object ids and sizes.")

# ---------- Theme P: extraction QA audits (10) ----------
add("Audit the CHATGPT-EXTRACTION-PARTIAL.md Part 1 claims against the interview conversation",
    "Acceptance: the introduction exchange is located in chat 6b0456a1-33fc-83e8-b576-429f98667051, and "
    "the partial's Part 1 statements are confirmed or corrected in the extraction-QA addendum.",
    owner=BROWSER)
add("Audit the partial's Part 3 inventory against the live ChatGPT sidebar",
    "Acceptance: every inventoried title is matched to the sidebar manifest or flagged, and count "
    "deltas are stated.", owner=BROWSER)
add("Audit the partial's Library inventory (10 folders, 20 items) against the live ChatGPT Library",
    "Acceptance: folder and item counts are re-confirmed or corrected, and renamed or missing items "
    "are named.", owner=BROWSER)
add("Audit the GEMINI-EXTRACTION-PARTIAL.md 122-count against the fresh Gemini manifest",
    "Acceptance: the counts are reconciled and the delta is explained (new conversations since "
    "Nov 23 vs a pass-1 miscount) with evidence.")
add("Audit the Gemini partial's '2 read in full' claim against the fresh pass's re-reads",
    "Acceptance: both conversations are identified in the manifest by title and URL, and the partial's "
    "claim is confirmed or corrected.")
add("Define the verbatim standard for excavation records (quote + URL + timestamp per passage) as a written spec in cross-ai-report/",
    "Acceptance: the spec file exists with its required fields enumerated, and both partials' compliance "
    "gaps are listed against it.", status="SPECIFIED")
add("Re-extract any partial passage found summary-only under the verbatim standard",
    "Acceptance: the re-extracted passages are listed (or an explicit zero list is recorded), each with "
    "its new extraction file's sha256.", owner=BROWSER)
add("Cross-check the two partials' sha256 values against the board rows' Evidence strings",
    "Partials: CHATGPT-EXTRACTION-PARTIAL.md sha e00f7d1e... and GEMINI-EXTRACTION-PARTIAL.md sha "
    "48d5d2f7...; board rows XAI-CHATGPT-P3 and XAI-GEMINI-REST carry the same prefixes. "
    "Acceptance: the computed sha256 of both files is compared against both sources and any mismatch "
    "is named.")
add("Verify the interview conversation URL resolves to the recorded 7-question interview",
    "URL: https://chatgpt.com/c/6b0456a1-33fc-83e8-b576-429f98667051. "
    "Acceptance: the URL is opened in the Part 3 pass and the question count is confirmed as 7 on the "
    "live page, or the failure is recorded with its reason.", owner=BROWSER)
add("Produce the extraction-QA addendum for ~/workspace/cross-ai-report/",
    "Acceptance: the addendum covers the outcomes of the nine preceding QA items, each with a verdict "
    "line, and the addendum is listed in the FULL REPORT signing manifest.")

# ---------- Theme Q: MNEME import with provenance (10) ----------
add("Import the verified ChatGPT claims into MNEME as assertions with provenance",
    "Provenance per assertion: source AI, conversation URL, capture date, claim-register id (sha256 "
    "stable id). Acceptance: the import receipt states the assertion count, and a sample of 10 "
    "assertions reads back with provenance complete.", owner=MEM)
add("Import the verified Gemini claims into MNEME as assertions with provenance",
    "Acceptance: the import receipt states the assertion count, and a sample of 10 assertions reads "
    "back with provenance complete.", owner=MEM)
add("Import the conflicted claims into MNEME as claimed-state assertions with both readings linked",
    "Conflicted claims are never imported as proven. Acceptance: every conflicts-register entry has a "
    "claimed-state assertion pair, and a probe query for conflicted claims held as proven returns 0.",
    owner=MEM)
add("Import the Park Send Wreck system record into MNEME (audit, ratings, temporal_graph.rs provenance)",
    "Acceptance: the record reads back with the 36-section audit pointer, the 9.2 rating carried as a "
    "claimed value, and commit c53fddc58 plus archive sha 4cd37b13... attached as provenance.", owner=MEM)
add("Import the Ponyboy/Memoir Library manifest (20 items) into MNEME as a recovery-queue graph",
    "Acceptance: 20 item nodes exist with custody verdicts linked, and a graph query returns all 20.",
    owner=MEM)
add("Import the Gemini conversation manifest into MNEME as source records",
    "Acceptance: the record count equals the reconciled manifest count, and each record carries title "
    "+ URL.", owner=MEM)
add("Import ChatGPT's 32-project list into MNEME as claimed assertions pending verification verdicts",
    "Acceptance: 32 assertions exist in claimed state, and each links to its Theme I verdict row when "
    "the verdict lands.", owner=MEM)
add("Link the cross-AI assertions to existing hypertimeline sources on the same entities (dedup pass)",
    "Acceptance: the link count is stated, and duplicate-entity candidates are listed with "
    "merge / keep-separate dispositions.", owner=MEM)
add("Run the MNEME import verification (assertion counts + provenance completeness probe)",
    "Acceptance: counts per source AI are recorded, and provenance completeness is 100% across the "
    "sampled assertions or the gaps are named.", status="SPECIFIED", owner=MEM)
add("Record the MNEME import receipts in ~/workspace/cross-ai-report/",
    "Acceptance: the receipt file lists batch ids, counts, and the verification outcome, and is filed "
    "beside the two partials.", owner=MEM)

# ---------- Theme R: per-person / naming fact conflicts (8) ----------
add("Reconcile the 'Hector Gonsalvez' account display name against Zack's identity records",
    "The ChatGPT account displays 'Hector Gonsalvez'; our records name the user Zachary Cameron. What "
    "the display name is (account name, alias, other) is established, never assumed. "
    "Acceptance: a verdict in the claim register citing the account record and our identity records, "
    "or unknown stated if neither source settles it.")
add("Verify the learning-differences claims (dyslexia and ADHD, 'his words to ChatGPT') against our records",
    "Claim source: interview Q1's summary in the partial. Acceptance: a verdict per claim with the "
    "record cited, or unknown with the searches named.")
add("Verify ChatGPT's children framing as a whole (count and relations claimed) against our records",
    "Distinct from the two gated name items: this verifies the framing itself. The name elements "
    "cross-link to the gated decision items and are not resolved here. "
    "Acceptance: claim-register rows exist for each framing element, each with a verdict or an explicit "
    "unknown.")
add("Check every person named in the ChatGPT interview against ~/memory/people/ pages (coverage list)",
    "Acceptance: the coverage list names each person with a page-found / no-page verdict; no new "
    "people pages are created by this item.")
add("Check every person named in the Gemini interview against ~/memory/people/ pages (coverage list)",
    "Runs after the Gemini interview item. Acceptance: the coverage list names each person with a "
    "page-found / no-page verdict; no new people pages are created by this item.")
add("Reconcile ChatGPT's KTCP silence (expansion unknown) against our KTCP records",
    "Acceptance: our expansion, if any, is cited from our records; the ChatGPT-side absence is "
    "confirmed from the interview text; the divergence is recorded in the QA addendum.")
add("Reconcile the 'Combs Map' vs 'Coombs Map' spelling across all sources",
    "ChatGPT wrote 'Combs map for Nick'; our records use Coombs Map. Acceptance: an occurrence table "
    "by source, and the canonical spelling per our records stated with its citation.")
add("Reconcile the 'SaltSpring Slasher' vs 'Salt Spring Slasher' naming across all sources",
    "Acceptance: an occurrence table by source, and the canonical form per our records stated with "
    "its citation.")

# ---------- Theme S: recovery-priority worklists (6) ----------
add("Build the Ponyboy/Memoir recovery worklist from the Library manifest (ChatGPT priority #1)",
    "Acceptance: the worklist file orders the 20 Library items by recovery value with per-item "
    "custody state, and the total bytes are stated.")
add("Build the Park Send Wreck file recovery worklist (GPT config, 36-section audit, GIS archive)",
    "Acceptance: the worklist names each artifact class with its locator or its absence, and the "
    "974 MB GIS archive (sha 4cd37b13...) is carried as its own line.")
add("Build the Muse orchestration files recovery worklist (ChatGPT priority #3)",
    "Acceptance: the worklist covers both orchestration conversations plus every file they reference, "
    "each with a locator or an absence note.")
add("Locate the 974 MB Park Send Wreck GIS archive (sha 4cd37b13...) in Drive or the estate, or record it absent",
    "Acceptance: Drive name-field and estate searches are reported with coverage stated; a found "
    "object id is recorded, or the absence is recorded with its coverage numbers.")
add("Locate temporal_graph.rs / parkwreck-estate (commit c53fddc58) in the estate, or record it absent",
    "Acceptance: the repo/tree search results are stated; a found path + HEAD is recorded, or the "
    "absence is recorded with its coverage numbers.")
add("Locate the outputs of Extract-History-in-Drive.ipynb in Drive (History Archive extraction state)",
    "Acceptance: the output artifacts are listed with Drive ids, or the absence is recorded, and the "
    "History Archive system's state is updated in the claim register.")

# ---------- Theme T: second-pass completeness (8) ----------
add("Sweep ChatGPT for conversations created after Nov 23, 2026 before the FULL REPORT freezes",
    "Acceptance: the sweep is dated, and new conversations are listed and extracted or the zero-new "
    "statement is recorded.", owner=BROWSER)
add("Sweep Gemini for conversations created after Nov 23, 2026 before the FULL REPORT freezes",
    "Acceptance: the sweep is dated, and new conversations are listed and extracted or the zero-new "
    "statement is recorded.", owner=BROWSER)
add("Enumerate the ChatGPT account's custom GPTs",
    "The partial records that Park Send Wreck has its 'own GPT', implying at least one custom GPT on "
    "the account. Acceptance: the GPT list is captured with names + URLs and the count stated; a "
    "zero-GPT outcome is recorded if the surface shows none.", owner=BROWSER)
add("Capture the Park Send Wreck custom GPT's configuration (instructions + knowledge file list)",
    "Acceptance: the instructions are quoted verbatim or the access limits are recorded, and the "
    "knowledge files are listed by name.", owner=BROWSER)
add("Establish whether ChatGPT projects hold uploaded files beyond chats (per-project file lists)",
    "Acceptance: the per-project file counts from the Theme E inventories are totalled, and every "
    "project holding files is named.")
add("Establish whether the ChatGPT account holds shared or published conversation links",
    "Acceptance: the shared-links surface is captured, and the links are listed or the empty state is "
    "recorded.", owner=BROWSER)
add("Produce the excavation coverage statement (opened/total per surface, both AIs) for the FULL REPORT",
    "Every enumerated item carries exactly one status from: extracted / read / unread / blocked / "
    "missing. Acceptance: the coverage matrix file reconciles to the ChatGPT sidebar manifest and the "
    "Gemini manifest, with per-surface totals stated.", status="SPECIFIED")
add("Refresh the board's Cross-AI Excavation row states from the FULL REPORT evidence in one reconciliation pass",
    "Acceptance: every CAX and XAI row's state matches its evidence disposition, mismatches = 0, and "
    "no state is promoted beyond its verification boundary.")

# ---------- Gate ----------
assert len(rows) == 197, f"count {len(rows)}"
existing = ["Cross-AI excavation - ChatGPT Part 3 (remaining chats, projects, Library, settings)",
            "Cross-AI excavation - Gemini remainder (~120 conversations + interview + Gems/saved-info)",
            "Cross-AI FULL REPORT - reconcile ChatGPT + Gemini records vs ledger/hypertimeline/memory"]
def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
seen = {norm(t) for t in existing}
VERBS = set("""relaunch confirm capture record open read reverify extract transcribe decide map reconcile match
audit verify establish run compare build write assemble prepare file search close inventory check define
crosscheck produce import link locate sweep enumerate draft identify reextract refresh""".split())
for r in rows:
    t = norm(r["Title"])
    assert t not in seen, f"dup title: {r['Title']}"
    seen.add(t)
    assert "Acceptance:" in r["Evidence"], r["ID"]
    assert r["Status"] in ("SPECIFIED", "QUEUED"), r["ID"]
    first = re.sub(r"[^a-z]", "", r["Title"].lower().split()[0])
    assert first in VERBS, f"title not verb-first: {r['Title']}"
ids = [r["ID"] for r in rows]
assert ids == [f"CAX-{i:03d}" for i in range(1, 198)]
with open("/home/hatch/workspace/notion-board/extract/rows_cax.jsonl", "w") as f:
    for r in rows:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")
from collections import Counter
print("GATE PASS:", len(rows), "rows;", Counter(r["Status"] for r in rows))
