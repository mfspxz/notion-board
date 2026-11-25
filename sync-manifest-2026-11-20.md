# Notion job-board sync — manifest 2026-11-20

Official board: **Tasks** database under **Exocortex — Command Centre**
- DB id: 9dae13ad-d06e-491d-b684-22c321db1c08
- Data source: collection://75bce625-e09f-407a-aa66-230547575b4e
- URL: https://app.notion.com/p/9dae13add06e491db68422c321db1c08
- Schema at sync time: Name (title), Status (Not started / In progress / Done),
  Project (text), Summary (text), Gate (select 0–7), Workstream (select A–L).
- Schema changes this sync: added "Due" (date) + "Blocked" status option.

## Pre-existing rows: 42 thesis-defense steps — LEFT AS-IS
All 42 rows (A1–Q workstreams, Project "Thesis") were "Not started", untouched
since Oct 26. The thesis-defense programme was SUSPENDED Nov 18 per the
OUROBOROS order, so the rows are stale-but-true (steps never started).
NOT mass-updated, NOT deleted. If Zack wants them marked suspended or moved,
that's his call.

## Tracked-item roster at sync time (source: tracking.list, 100 items)
- 84 active, 16 completed.
- Per the Nov 18 OUROBOROS reconciliation: 13 absorbed, 42 suspended,
  24 standing live near-term commitments, 4 closed on evidence, 10 completed.
- Suspended/absorbed items are NOT on the live board. The full roster lives
  in the tracking system; the sync-time snapshot is at
  ~/workspace/agents/667b7994-11e0-4885-89b3-106c83c2dade/tool-output/tracking.list-call_01a1f7baaf1b731da191cd8e9a9994d6.json
- Known tracker staleness (board carries TRUE states; trackers to fix later):
  Leslie Rhodes explainer (SENT Nov 19, tracker says unsent — CLOSED this sync),
  Callie/Harinder/Chris (all SENT Nov 19, trackers say unsent),
  Ouroboros (embed6 LANDED Nov 19, tracker says pending),
  Inbox zero (reads 100% Nov 18, tracker says 95.4%),
  Week-long friends chats (polls OFF Nov 19, tracker says running).

## New rows created this sync (46)

| # | Name | Status | Project | Due | Summary |
|---|------|--------|---------|-----|---------|
| 1 | OUROBOROS — full lifelong ingest | In progress | Ouroboros | — | Sole long-term programme. Boot Steps 1–3 done, Step 4 running. Claude zip landed Nov 20; 6-lane read wave running. Embeddings 358,607. |
| 2 | Lucidota 10-step boot sequence | In progress | Ouroboros | — | Step 1 PASS, Steps 2+3 receipts signed, Step 4 unified registry running via factory. |
| 3 | Foremerge vs Wreck — full diff | In progress | Competitive | — | 2 agents analyzing (read-only). Report + keep-vs-adopt + licensing. Foremerge is Apache 2.0. |
| 4 | Cute City investor PDF | In progress | Cute City | — | One PDF, geospatial/temporal, ≤10MB. Builder building; no test counts, no cringe. |
| 5 | Claude conversations read wave | In progress | Ouroboros | — | 289 convos / 5,398 msgs, 6 lanes, read-only, 100% read = done. DB load is Boot Step 8. |
| 6 | Pattern-10X landings | In progress | Pattern-10X | — | Measured 4.4/10 (48/110). Landing phase: P1 decision + 3-hop/P6 integrations. Forensic hunt cut Nov 19. |
| 7 | Hypertimeline schema v1 landing | In progress | Ouroboros | — | 120,049 records staged; schema not applied. Working DB only. Boot Step 6. |
| 8 | CHIMNEY/ETL programme | In progress | Krampus Express | — | Gate 0+1 passed. Gap: 122 ACCEPTED vs 4 VERIFIED. |
| 9 | GO-50 constrained generation | In progress | GO-50 | — | Phase 1 done (2 organelles, 48/48 equivalence). Lock is CANDIDATE-LOCK; TOCTOU open; no DO-25/CO-25 locks. |
| 10 | Drive archive finish | In progress | Ouroboros | — | Embeddings 358,607. Fork promotion is Zack's decision. Indexing 3,508/6,198 files. |
| 11 | Little People v2 — GATE + KEEPER live | Done | Little People | — | GATE worker + KEEPER daemon verified live; intro emails sent. |
| 12 | Little People v2 — FORGE (Hugging Face) | Blocked | Little People | — | Signup stalled; awaiting Zack: what did Join say + send reset to maroonedpilot@gmail.com? |
| 13 | Little People v2 — SCOUT repo | Blocked | Little People | — | GitHub App cannot create user repos (403). Awaiting Zack's pick: create little-people vs rework into existing repo. |
| 14 | Little People v2 — HERALD (Replit) | Blocked | Little People | — | App created (replId 3306351d…); Replit trial out, build state unverifiable; HERALD_KEY secret unsolved. |
| 15 | Little People v2 — TIDE (Deno) | Not started | Little People | — | Starts after FORGE. Deno is GitHub-OAuth-only (mfspxz). |
| 16 | Innovate BC microgrant ($30K, Noter) | In progress | Microgrant | 2026-11-27 | SUBMIT Nov 26, DEADLINE Nov 27. Incorporation hard gate: registered office + filing card both missing. Provider follow-up + deck Nov 20 12–2pm. |
| 17 | Richmond Launchpad — Steveston by Trike | In progress | Launchpad | 2026-11-27 | Draft v1 done. Needs: 1-min video, Richmond address, submit by Nov 27 5pm PT. Pitch Jan 21 2027 if finalist. |
| 18 | DGX Spark giveaway entry | Not started | Laptop hunt | 2026-11-22 | Entries close Nov 22 11:59 PM CST. Zack enters himself (email + code + Confirm my entry). Draw Dec 1. |
| 19 | Free flagship laptop hunt | In progress | Laptop hunt | — | User goal. Grants/funding/donation/sponsorship + Marketplace/Craigslist lowball/trade. |
| 20 | Rogers $434.96 dispute + CCTS | Blocked | Money | 2026-11-22 | Drafts v2 done. Awaiting Zack's bracketed details (visit dates/stores, theft date, full account #). Pay date Nov 22 — DO NOT pay before filing. |
| 21 | CIBC $2,500 AFGL cheque | In progress | Money | — | AFGL outreach sent; waiting on them to name a rep + time. Ask: $0 owing, hold lifted, claim withdrawn in writing. OBSI window opens Dec 6. |
| 22 | Y5 Creative application | Blocked | Jobs | — | Web Dev, $40–42/hr, 30h/wk. Relaunch pending Zack's go; Indeed sign-in needed. STOP BEFORE SUBMIT. |
| 23 | Alignerr Backend Rust Engineer | Blocked | Jobs | — | Zack approved applying; he does the assessment himself when he has a laptop. Sign-in blocked at Google verification. |
| 24 | 100 job applications | In progress | Jobs | — | 3/100 submitted (Sumsub rejected, 24-MAG + Workana open). Rest blocked on LinkedIn URL / Weekday sign-in. |
| 25 | LinkedIn profile draft v2 | Done | Jobs | — | Delivered Nov 20. Open flags: Motus start date; name Chance Stewart as co-founder?; keep Motus entry? |
| 26 | ChatGPT export download | Blocked | Ouroboros | — | Ready-mail landed Nov 19; direct curl + browser both blocked (Google sign-in). Needs Zack's go to relaunch. |
| 27 | VanCan rename + redeploy | Blocked | VanCan | — | Source + docs renamed. Awaiting Vercel reconnect (team maroonedpilot-8906), then rename project + redeploy. |
| 28 | Reddit cutecitycc signup | Blocked | Accounts | — | Email verified, username cutecitycc available. Password must be set by Zack in person in the Reddit dialog. |
| 29 | Google passkey recovery | Blocked | Accounts | — | S22 (held the passkey) is gone. Zack re-creates the passkey. |
| 30 | Google Workspace case #76389035 | Blocked | Accounts | — | Must come from zack@cutecity.cc (mailbox not connected). Trial expired Oct 25. Uncompletable by agent. |
| 31 | Gemini API key dead | Blocked | Infra | — | 401 ACCOUNT_STATE_INVALID ~02:17Z Nov 20. Zack: new key at aistudio.google.com/apikey + lane-c2-set-secret.py. |
| 32 | GitHub PAT dead | Blocked | Infra | — | 401. Zack's refresh only. 6 repos uncreated (tentacle-corp, cutecity-worker, workers-ai-proxy, cancan-broads, eventd, capability-registry). |
| 33 | Andrew Be housing lead — Legion Whalley | Not started | Housing | — | 1-bed at Legion building, Whalley, near Gateway SkyTrain, affordable per Andrew. Rent unknown. Surface to Zack. |
| 34 | Mohammed email bounce | Not started | Contacts | — | lunarmoh18@gmail.com doesn't exist (550). Ask Zack where he saw the address. Do NOT re-send to 18. |
| 35 | Anthropic Researcher Access Program | Not started | Grants | 2026-12-07 | Draft ready ($1,000 Claude credits). Submit decision ahead of Dec 7 review round. |
| 36 | GCP $100 billing dispute (IndyREADs) | Blocked | Money | — | Dispute draft saved; needs Zack's Google sign-in to file. |
| 37 | Nicole Staats / Nova — reply watch | In progress | Nova | — | Gamble message sent Nov 18 (msg 1a1eec015d56d7f7). Awaiting her reply. Intro email still unsent. |
| 38 | Motus Rider Portal signup | Not started | Gigs | — | Invite sent Nov 14 3:17am; not signed up. |
| 39 | Messenger $27.99 subscription | Not started | Money | 2026-11-25 | Payment declined; fix by Nov 25 or it cancels. |
| 40 | Google AI Plus renewal watch | In progress | Money | 2026-12-14 | Restored Nov 14 ($15.67, 2 TB). Renewal-watch cron installed (monthly 14th+15th). |
| 41 | DandelionFoxx website lead | In progress | Leads | — | Reply sent Oct 27. Awaiting their site link + content details. |
| 42 | Callie Andersen website lead | In progress | Leads | — | Reply SENT Nov 19. Awaiting her reply. |
| 43 | Harinder Singh / Innovate BC ESDC | In progress | Leads | — | Pitch SENT Nov 19. Awaiting reply. Oct 30 deadline missed, no application filed. |
| 44 | Chris Kulbaba reply | In progress | Leads | — | Fresh reply SENT Nov 19. Awaiting reply. |
| 45 | Leslie Rhodes explainer email v2 | Done | Family | — | SENT Nov 19 (msg 1a1f6c5f5021386e), booklet attached. |
| 46 | Secretary morning briefing | In progress | Ops | — | Daily 9:50 AM briefing. Next lands tomorrow morning. |

## Ongoing discipline (Zack's order, Nov 20 00:43 CST)
Notion Tasks DB is the official job board. Update it as work changes:
new work gets a row, status flips when it moves, blocked items carry the
blocker in Summary, done items flip to Done. Reconcile against tracked
items + memory on each sync.
