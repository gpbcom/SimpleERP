# T1.03: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📜 D434: Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D452: Repository maintainers apart from hosting engineers](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)
- [📝 UC-F25-12: Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [🏗️ Development process](../../technical/delivery/development-process.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 18:59 | Plan written: 5 tasks, 3 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:15 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 19:57 | Wave 1: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 19:57 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 19:57 | Wave 2: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 19:57 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 19:57 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 19:57 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:57 | Verify 1 (5 not applicable) | verifier | ✅ passed |
| 2026-11-28 19:57 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 4 follow-ups |
| 2026-11-28 19:57 | Integrate (Review) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:57 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-11-28 19:57 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 Awaiting code review |
| 2026-11-28 20:01 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 20:01 | Verify 1 (5 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `docs/technical/delivery/development-process.md` | Nothing in the repository forwards the Projects v2 `projects_v2_item` webhook as a `repository_dispatch`: GitHub Actions has no such trigger, and no forwarder is built or planned in the ticket. Until one exists, the sweep alone catches status moves. Say that the forwarder is still to come, and name its ticket or record it as an open point. |
| `docs/technical/delivery/development-process.md` | The ISSUE and NODE queries read the repository's issues with PROJECT_TOKEN. The private repository needs read access to its issues as well as the board scope. Say which scopes PROJECT_TOKEN needs (repository issues read, project read and write). |
| `.github/scripts/approval_guard.py` | `_revert` comments 'The card was moved back' before calling `_move_back`. If `_board` stops because the Backlog option is missing, the comment is already posted but untrue. Either move the cards before reporting, or report a failed move on the issue. |
| `.github/scripts/approval_guard.py` | On a status event, the actor named in the comment comes from `client_payload.sender.login` without any check. Anyone with a token that may send a repository_dispatch can put any text into the bot's comment, including @mentions. Only the comment text is affected: the revert re-reads the card through the API. Accept only a login that matches GitHub's login pattern, else write 'someone'. |
| `tests/ci/approval_guard/test_approval_guard_workflow.py` | At line 34, the second assertion of test_the_sweep_runs_at_most_hourly (`not hour.startswith("*/") or int(hour[2:]) >= 1`) is always true, because any `*/n` hour step has n >= 1. The real guard is `minute.isdigit()`: a single fixed minute means at most one run an hour. Drop the second assertion, or replace it with one that checks the hour field is `*`, a number or a step, so the test says what it enforces. |
| `docs/tickets/T1.03/PLAN.md` | The plan still says the sweep runs every 5 minutes, at lines 30, 240, 270 and in the briefs of K04 and K05. Do not edit the approved plan. The explainer should record in IMPLEMENTATION.md the decision to move to an hourly sweep (cron `23 * * * *`): the 5-minute option, its cost against the 2,000 free minutes a month, and the trade-off that a status move no event reports may wait up to an hour. |
| `docs/technical/delivery/development-process.md` | Line 27 is now about 240 characters long, while the rest of the bullet wraps near 120. Wrap it to match the paragraph. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.03` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 20:01:27 |
| ⏱️ **Overall ticket time** (first start to last activity) | **1h08m57s** |
| 🤖 Time with agents working (sum of runs) | 24m49s |
| ⏸️ Time between runs (approvals, fixes) | 44m08s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **16.34M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 67k | 1.02M | 3.03M | **4.12M** |
| 🔵 sonnet | 0k | 177k | 1.19M | 5.09M | **6.46M** |
| 🟣 opus | 0k | 99k | 492k | 5.17M | **5.76M** |
| **All models** | 0k | 344k | 2.70M | 13.30M | **16.34M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 18:59:48 · ⏱️ 7m18s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:39 | 1m09s | 2 |
| Check | 18:53:39 | 18:53:42 | 0m03s | 1 |
| Plan | 18:53:44 | 18:58:53 | 5m08s | 1 |
| Write | 18:58:53 | 18:59:48 | 0m54s | 2 |

Tokens of this run: 0k · 123k · 824k · 5.38M · **6.33M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.03 | 🟢 haiku | 18:52:29 | 18:52:58 | 0m29s | 0k | 0k | 83k | 48k | **133k** |
| ✅ ticket-writer T1.03 | 🔵 sonnet | 18:52:58 | 18:53:39 | 0m40s | 0k | 20k | 274k | 1.49M | **1.78M** |
| ✅ check TICKET.md T1.03 | 🟢 haiku | 18:53:39 | 18:53:42 | 0m03s | 0k | 0k | 43k | 46k | **89k** |
| ✅ planner T1.03 | 🟣 opus | 18:53:44 | 18:58:53 | 5m08s | 0k | 68k | 244k | 3.15M | **3.46M** |
| ✅ scribe T1.03 | 🟢 haiku | 18:58:53 | 18:59:44 | 0m50s | 0k | 32k | 132k | 563k | **727k** |
| ✅ check PLAN.md T1.03 | 🟢 haiku | 18:59:44 | 18:59:48 | 0m03s | 0k | 0k | 45k | 90k | **136k** |

### 2. ticket-run · 2026-11-28 19:43:29 to 19:58:29 · ⏱️ 14m59s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:43:29 | 19:44:15 | 0m46s | 4 |
| Waves | 19:44:16 | 19:50:20 | 6m03s | 8 |
| Verify | 19:50:20 | 19:51:52 | 1m31s | 1 |
| Review | 19:51:53 | 19:57:06 | 5m13s | 5 |
| Finish | 19:57:06 | 19:58:29 | 1m22s | 4 |

Tokens of this run: 0k · 213k · 1.54M · 7.01M · **8.77M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.03 | 🟢 haiku | 19:43:29 | 19:43:37 | 0m08s | 0k | 3k | 52k | 243k | **298k** |
| ✅ plan check T1.03 | 🟢 haiku | 19:43:37 | 19:43:40 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ start rule T1.03 | 🟢 haiku | 19:43:41 | 19:43:59 | 0m18s | 0k | 0k | 44k | 93k | **137k** |
| ✅ integrator prepare T1.03 | 🔵 sonnet | 19:44:01 | 19:44:15 | 0m13s | 0k | 0k | 44k | 99k | **144k** |
| ✅ K01 test-writer | 🔵 sonnet | 19:44:16 | 19:46:32 | 2m15s | 0k | 69k | 131k | 666k | **868k** |
| ✅ K02 test-writer | 🔵 sonnet | 19:44:18 | 19:44:55 | 0m37s | 0k | 7k | 56k | 429k | **493k** |
| ✅ integrator Waves | 🔵 sonnet | 19:46:33 | 19:46:48 | 0m14s | 0k | 1k | 51k | 290k | **343k** |
| ✅ K03 implementer | 🔵 sonnet | 19:46:49 | 19:49:24 | 2m34s | 0k | 48k | 114k | 663k | **826k** |
| ✅ K04 implementer | 🔵 sonnet | 19:46:51 | 19:47:14 | 0m22s | 0k | 1k | 48k | 154k | **204k** |
| ✅ integrator Waves | 🔵 sonnet | 19:49:24 | 19:49:39 | 0m14s | 0k | 0k | 48k | 195k | **244k** |
| ✅ K05 doc-writer | 🟢 haiku | 19:49:41 | 19:50:09 | 0m27s | 0k | 10k | 78k | 557k | **645k** |
| ✅ integrator Waves | 🔵 sonnet | 19:50:10 | 19:50:20 | 0m10s | 0k | 0k | 48k | 196k | **245k** |
| ✅ verifier round 1 | 🟢 haiku | 19:50:20 | 19:51:52 | 1m31s | 0k | 0k | 46k | 96k | **143k** |
| ✅ reviewer round 1 | 🟣 opus | 19:51:53 | 19:54:05 | 2m12s | 0k | 23k | 174k | 1.47M | **1.67M** |
| ✅ FIX-K04+K05+K02 implementer (fix) | 🔵 sonnet | 19:54:06 | 19:54:32 | 0m25s | 0k | 2k | 48k | 204k | **255k** |
| ✅ integrator Review | 🔵 sonnet | 19:54:33 | 19:54:48 | 0m14s | 0k | 0k | 48k | 194k | **244k** |
| ✅ verifier after review 1 | 🟢 haiku | 19:54:48 | 19:56:21 | 1m33s | 0k | 0k | 43k | 49k | **93k** |
| ✅ reviewer round 2 | 🟣 opus | 19:56:22 | 19:57:06 | 0m43s | 0k | 7k | 72k | 554k | **634k** |
| ✅ scribe T1.03 | 🟢 haiku | 19:57:06 | 19:57:28 | 0m21s | 0k | 10k | 64k | 210k | **285k** |
| ✅ explainer T1.03 | 🔵 sonnet | 19:57:06 | 19:58:18 | 1m12s | 0k | 22k | 188k | 406k | **617k** |
| ✅ docs check T1.03 1 | 🟢 haiku | 19:58:18 | 19:58:23 | 0m04s | 0k | 0k | 45k | 90k | **136k** |
| ✅ scribe T1.03 (timings) | 🟢 haiku | 19:58:24 | 19:58:29 | 0m05s | 0k | 0k | 46k | 96k | **143k** |

### 3. ticket-run · 2026-11-28 19:58:56 to 20:01:27 · ⏱️ 2m30s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:58:56 | 19:59:43 | 0m47s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:59:43 | 20:01:13 | 1m29s | 1 |
| Review | | | not run | 0 |
| Finish | 20:01:13 | 20:01:27 | 0m13s | 3 |

Tokens of this run: 0k · 7k · 335k · 902k · **1.25M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.03 | 🟢 haiku | 19:58:56 | 19:59:04 | 0m08s | 0k | 3k | 57k | 235k | **296k** |
| ✅ plan check T1.03 | 🟢 haiku | 19:59:05 | 19:59:10 | 0m05s | 0k | 0k | 43k | 92k | **136k** |
| ✅ start rule T1.03 | 🟢 haiku | 19:59:12 | 19:59:29 | 0m16s | 0k | 0k | 45k | 89k | **136k** |
| ✅ integrator prepare T1.03 | 🔵 sonnet | 19:59:29 | 19:59:43 | 0m14s | 0k | 0k | 44k | 98k | **143k** |
| ✅ verifier round 1 | 🟢 haiku | 19:59:43 | 20:01:13 | 1m29s | 0k | 0k | 46k | 94k | **141k** |
| ✅ scribe T1.03 | 🟢 haiku | 20:01:13 | 20:01:20 | 0m07s | 0k | 1k | 57k | 150k | **209k** |
| ✅ docs check T1.03 1 | 🟢 haiku | 20:01:20 | 20:01:25 | 0m04s | 0k | 0k | 0k | 135k | **136k** |
| 🔄 integrator finish T1.03 | 🔵 sonnet | 20:01:25 | 20:01:27 | 0m01s | 0k | 0k | 41k | 4k | **46k** |
<!-- /timings -->
