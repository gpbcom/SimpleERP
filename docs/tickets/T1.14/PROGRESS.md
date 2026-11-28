# T1.14: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)
- [🗃️ E-F25-22](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [📏 BR-F25-27: An approval belongs to one commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)
- [📏 BR-F25-28: Two repair cycles at most, then a maintainer decides](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)
- [🔀 FL-F25-08: The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:04 | Plan written: 15 tasks, 5 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:16 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 23:47 | Coordinator fix: the plan predates TKT-33 (harness code follows AGENT.md, merged at 22:50), so the new harness files .claude/scripts/repair/repair.py and .claude/scripts/verification/{check_runs,signals,verification,weakening}.py join the TKT-33 backlog of pyproject.toml, as T1.10's and T1.13's did; they are converted with the rest of the harness. tests/conventions: 364 passed | coordinator | 🔧 |
| 2026-11-29 00:02 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-11-29 00:02 | Integrate (Waves) | integrator | ✅ 8 integrated, 0 blocked, not committed |
| 2026-11-29 00:02 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-11-29 00:02 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-29 00:02 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 00:02 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 00:02 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 00:02 | Wave 5: 2 of 2 tasks done | workers | ✅ |
| 2026-11-29 00:02 | Integrate (Waves) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-29 00:02 | Verify 1 | verifier | ❌ 2 failures |
| 2026-11-29 00:02 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 00:02 | Verify 2 | verifier | ✅ passed |
| 2026-11-29 00:02 | Review 1 (full) | reviewer | ⚠️ 2 blocking, 5 follow-ups |
| 2026-11-29 00:02 | Review 2 (confirm fixes) | reviewer | ⚠️ 2 blocking, 0 follow-ups |
| 2026-11-29 00:02 | Review 3 (confirm fixes) | reviewer | ⚠️ 2 blocking, 0 follow-ups |
| 2026-11-29 00:02 | Stopped: blocking review findings left after the fix rounds; the person decides. Open: .claude/scripts/repair/repair.py .claude/scripts/verification/verification.py tests/harness/repair/cycles/test_repair_cycles.py: Still not fixed in round 3. The diff since tree 313eab4 only touches docs/tickets/T1.14/ (PROGRESS.md and tests-evidences/), so no code changed. repair.py line 296 still t; .claude/roles.json .claude/scripts/verification/verification.py .claude/agents/reviewer.md tests/harness/verification/roles/test_verification_roles.py: Still not fixed in round 3. .claude/roles.json is still not one of the ticket's files. Its Code Reviewer `bash` list (lines 114-119) still allows on | workflow | ❌ |
| 2026-11-29 00:02 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.14 continues it | workflow | ⚠️ |
| 2026-11-29 00:06 | Run stopped with 2 blocking findings the fixers could not reach. Plan change approved by the person (TKT-11): K14 also owns .claude/roles.json (the Code Reviewer's verification.py verdict and show only); the briefs of K07, K12, K13 and K14 carry the two findings (cycle counted from repairs.json, BR-F25-28; the reviewer can record its verdict with --findings-json, TKT-31) | 👤 person | 📝 |
| 2026-11-29 00:17 | Run stopped by the coordinator: the fix of both findings (FIX-K13_K12_K07_K14_K04: roles.json, reviewer.md, repair.py, verification.py and their tests) was handed off but blocked by tests/harness/roles/test_roles_file.py, a file no task owns, so it was never integrated and review rounds saw no change. Coordinator: integrated that hand-off with ticket_tree.py integrate, and updated test_roles_file.py (the Code Reviewer's list gains verification.py verdict and show). roles, guard_role, repair, verification, ci_mode and conventions tests: 935 passed | coordinator | 🔧 |
| 2026-11-29 00:23 | Verify 1 (6 not applicable) | verifier | ✅ passed |
| 2026-11-29 00:23 | Review continued: 2 blocking finding(s) of the previous run to confirm | reviewer | 🔁 |
| 2026-11-29 00:23 | Review 1 (confirm fixes) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-11-29 00:23 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-29 00:24 | Push approved after the code review (owner's standing approval of every P1 push) | 👤 person | 🟢 |
| 2026-11-29 00:25 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-29 00:25 | Verify 1 (6 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `.claude/scripts/repair/repair.py` | The `assign` and `escalate` events are recorded with the role 'code reviewer' (lines 325 and 337), but UC-F25-35 says the architect assigns the findings and sends contradicting ones to the maintainer. Record them as 'architect'. Also use the role names of .claude/roles.json ('Release Engineer' and so on) rather than lower-case free text, here and in verification.py. |
| `.claude/scripts/repair/repair.py`, `.claude/scripts/verification/verification.py` | A finding made for a failed check takes the absolute path of its evidence log as its file (verification.py check_findings). repair.py open then reports that log as unowned and sets contract_change_requested to true until the architect calls `assign`. Treat a finding whose file is evidence as waiting for assign, not as an unowned file, so the summary does not ask for a contract change by mistake. |
| `.claude/scripts/verification/verification.py` | The guard counts every untracked file that is not ignored as a refused edit. A check that leaves a build or coverage artefact the repository does not ignore therefore voids its own run. Consider writing the check outputs outside the checkout, or say in the verifier's section that check commands must not leave files in the checkout. |
| `.claude/scripts/verification/weakening.py` | Every changed assertion counts as a weakening, so a repair whose finding is a wrong test (one that tightens or corrects an expected value) is always refused. Record this limit in IMPLEMENTATION.md, or let a finding that names a test file allow the changed assertions of that file. |
| `docs/technical/operations/devops.md` | The intro now says only the verification and repair are built, but T1.05, T1.07 and T1.13 already built the roles, the contract and the integration. It should say which parts are built and which are still to come with T1.15. The 'harness side' paragraph should also name .claude/scripts/verification/ and .claude/scripts/repair/ next to .claude/scripts/team/. |
| `.claude/scripts/verification/verification.py` | Line 268, `repair_cycle` assumes `repairs.json` holds a JSON object. A list or a scalar raises an uncaught AttributeError instead of a VerificationError. Check `isinstance(data, dict)` before calling `.get`. This does not hold the merge. |
| `.claude/agents/reviewer.md`, `tests/harness/verification/roles/test_verification_roles.py` | `--findings-json` carries free text inline. A `consequence` or `correction` that contains `>`, `\|` or `;` may be read by guard_role.py as a redirect or a second command and refused. Add a test with such a character inside the quoted JSON, or tell the reviewer in reviewer.md to avoid those characters. |
| `.claude/scripts/verification/verification.py`, `tests/harness/verification/roles/test_verification_roles.py` | Add a test that records a CHANGES_REQUESTED verdict through `verdict --findings-json` end to end, and one that refuses `--findings` and `--findings-json` given together. Today the new path is covered only by the guard decision. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.14` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-29 00:25:39 |
| ⏱️ **Overall ticket time** (first start to last activity) | **5h33m09s** |
| 🤖 Time with agents working (sum of runs) | 1h10m41s |
| ⏸️ Time between runs (approvals, fixes) | 4h22m28s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **24.83M** |
| 📦 Context of a step's first call (smallest · median · largest) | 43k · 49k · 72k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 89k | 1.53M | 3.99M | **5.61M** |
| 🔵 sonnet | 0k | 214k | 1.70M | 11.71M | **13.63M** |
| 🟣 opus | 0k | 90k | 546k | 4.95M | **5.59M** |
| **All models** | 0k | 394k | 3.78M | 20.65M | **24.83M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:04:53 · ⏱️ 12m24s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:44 | 1m15s | 2 |
| Check | 18:53:44 | 18:54:01 | 0m16s | 3 |
| Plan | 18:54:01 | 19:03:15 | 9m13s | 1 |
| Write | 19:03:15 | 19:04:53 | 1m38s | 2 |

Tokens of this run: 0k · 98k · 545k · 3.49M · **4.14M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.14 | 🟢 haiku | 18:52:29 | 18:52:57 | 0m28s | 0k | 0k | 43k | 45k | **89k** |
| ✅ ticket-writer T1.14 | 🔵 sonnet | 18:52:58 | 18:53:44 | 0m46s | 0k | 7k | 92k | 504k | **604k** |
| ✅ check TICKET.md T1.14 | 🟢 haiku | 18:53:44 | 18:53:48 | 0m03s | 0k | 0k | 43k | 46k | **89k** |
| ✅ ticket-writer fix T1.14 | 🔵 sonnet | 18:53:48 | 18:53:56 | 0m08s | 0k | 1k | 47k | 103k | **151k** |
| ✅ check TICKET.md T1.14 | 🟢 haiku | 18:53:57 | 18:54:01 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.14 | 🟣 opus | 18:54:01 | 19:03:15 | 9m13s | 0k | 58k | 132k | 2.40M | **2.59M** |
| ✅ scribe T1.14 | 🟢 haiku | 19:03:15 | 19:04:49 | 1m34s | 0k | 29k | 99k | 257k | **386k** |
| ✅ check PLAN.md T1.14 | 🟢 haiku | 19:04:49 | 19:04:53 | 0m04s | 0k | 0k | 43k | 92k | **136k** |

### 2. ticket-run · 2026-11-28 23:22:24 to 00:03:15 · ⏱️ 40m51s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 23:22:24 | 23:23:02 | 0m38s | 1 |
| Waves | 23:23:03 | 23:42:14 | 19m11s | 21 |
| Verify | 23:42:15 | 23:51:18 | 9m02s | 5 |
| Review | 23:51:19 | 00:02:44 | 11m25s | 7 |
| Finish | 00:02:45 | 00:03:15 | 0m30s | 2 |

Tokens of this run: 0k · 224k · 2.17M · 12.61M · **15.01M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.14 | 🟢 haiku | 23:22:24 | 23:23:02 | 0m38s | 0k | 3k | 50k | 51k | **105k** |
| ✅ K01 test-writer | 🔵 sonnet | 23:23:03 | 23:23:54 | 0m51s | 0k | 6k | 59k | 401k | **466k** |
| ✅ K02 test-writer | 🔵 sonnet | 23:23:05 | 23:24:30 | 1m24s | 0k | 13k | 63k | 428k | **505k** |
| ✅ K03 test-writer | 🔵 sonnet | 23:23:07 | 23:24:48 | 1m40s | 0k | 16k | 69k | 439k | **526k** |
| ✅ K04 test-writer | 🔵 sonnet | 23:23:09 | 23:24:21 | 1m12s | 0k | 11k | 63k | 425k | **501k** |
| ✅ K05 test-writer | 🔵 sonnet | 23:23:11 | 23:24:04 | 0m53s | 0k | 7k | 58k | 462k | **528k** |
| ✅ K06 test-writer | 🔵 sonnet | 23:23:13 | 23:24:20 | 1m07s | 0k | 9k | 59k | 529k | **598k** |
| ✅ K07 test-writer | 🔵 sonnet | 23:23:16 | 23:24:55 | 1m38s | 0k | 15k | 70k | 448k | **535k** |
| ✅ K08 test-writer | 🔵 sonnet | 23:23:18 | 23:24:36 | 1m17s | 0k | 11k | 70k | 584k | **666k** |
| ✅ integrate Waves | 🟢 haiku | 23:25:01 | 23:25:05 | 0m04s | 0k | 0k | 47k | 50k | **97k** |
| ✅ integrator Waves | 🔵 sonnet | 23:25:06 | 23:25:30 | 0m24s | 0k | 0k | 48k | 160k | **209k** |
| ✅ K09 implementer | 🔵 sonnet | 23:25:31 | 23:26:33 | 1m01s | 0k | 8k | 61k | 289k | **360k** |
| ✅ K10 implementer | 🔵 sonnet | 23:25:33 | 23:26:19 | 0m46s | 0k | 5k | 57k | 287k | **350k** |
| ✅ K11 implementer | 🔵 sonnet | 23:25:35 | 23:26:15 | 0m40s | 0k | 4k | 55k | 340k | **400k** |
| ✅ integrate Waves | 🟢 haiku | 23:28:49 | 23:28:57 | 0m08s | 0k | 0k | 47k | 50k | **98k** |
| ✅ K12 implementer | 🔵 sonnet | 23:28:59 | 23:32:01 | 3m02s | 0k | 22k | 103k | 1.04M | **1.16M** |
| ✅ integrate Waves | 🟢 haiku | 23:34:15 | 23:34:21 | 0m05s | 0k | 0k | 47k | 50k | **97k** |
| ✅ K13 implementer | 🔵 sonnet | 23:34:23 | 23:36:51 | 2m27s | 0k | 22k | 90k | 607k | **720k** |
| ✅ integrate Waves | 🟢 haiku | 23:39:20 | 23:39:27 | 0m07s | 0k | 0k | 47k | 50k | **97k** |
| ✅ K14 implementer | 🔵 sonnet | 23:39:29 | 23:39:59 | 0m29s | 0k | 2k | 58k | 171k | **232k** |
| ✅ K15 doc-writer | 🟢 haiku | 23:39:31 | 23:40:05 | 0m34s | 0k | 5k | 65k | 477k | **548k** |
| ✅ integrate Waves | 🟢 haiku | 23:42:08 | 23:42:14 | 0m06s | 0k | 0k | 47k | 50k | **97k** |
| ✅ verifier round 1 | 🟢 haiku | 23:42:15 | 23:44:51 | 2m36s | 0k | 0k | 53k | 100k | **153k** |
| ❌ K13 implementer (fix) | 🔵 sonnet | 23:44:53 | 23:45:43 | 0m50s | 0k | 4k | 74k | 701k | **780k** |
| ✅ K11 implementer (fix) | 🔵 sonnet | 23:44:54 | 23:45:30 | 0m35s | 0k | 1k | 57k | 523k | **583k** |
| ✅ integrate Verify | 🟢 haiku | 23:47:42 | 23:47:48 | 0m06s | 0k | 0k | 47k | 50k | **98k** |
| ✅ verifier round 2 | 🟢 haiku | 23:47:49 | 23:51:18 | 3m29s | 0k | 0k | 47k | 104k | **152k** |
| ✅ reviewer round 1 | 🟣 opus | 23:51:19 | 23:54:19 | 3m00s | 0k | 16k | 136k | 1.65M | **1.80M** |
| ❌ FIX-K13+K12+K07+K14+K04 implementer (fix) | 🔵 sonnet | 23:54:21 | 23:55:40 | 1m18s | 0k | 8k | 75k | 605k | **689k** |
| ✅ verifier after review 1 | 🟢 haiku | 23:57:52 | 23:57:58 | 0m06s | 0k | 0k | 47k | 104k | **152k** |
| ✅ reviewer round 2 | 🟣 opus | 23:57:59 | 23:58:33 | 0m34s | 0k | 3k | 52k | 224k | **279k** |
| ❌ FIX-K13+K12+K07+K14+K04 implementer (fix) | 🔵 sonnet | 23:58:35 | 23:59:47 | 1m11s | 0k | 6k | 67k | 574k | **648k** |
| ✅ verifier after review 2 | 🟢 haiku | 00:02:09 | 00:02:19 | 0m09s | 0k | 0k | 4k | 252k | **257k** |
| ✅ reviewer round 3 | 🟣 opus | 00:02:19 | 00:02:44 | 0m25s | 0k | 2k | 49k | 109k | **162k** |
| ✅ events T1.14 | 🟢 haiku | 00:02:45 | 00:02:56 | 0m11s | 0k | 2k | 53k | 48k | **104k** |
| ✅ scribe T1.14 | 🟢 haiku | 00:02:56 | 00:03:15 | 0m19s | 0k | 4k | 61k | 168k | **235k** |

### 3. ticket-run · 2026-11-29 00:07:04 to 00:17:00 · ⏱️ 9m56s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:07:04 | 00:07:49 | 0m44s | 1 |
| Waves | | | not run | 0 |
| Verify | 00:07:49 | 00:11:07 | 3m18s | 1 |
| Review | 00:11:08 | 00:17:00 | 5m52s | 6 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 36k · 436k · 2.79M · **3.26M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.14 | 🟢 haiku | 00:07:04 | 00:07:49 | 0m44s | 0k | 6k | 53k | 51k | **111k** |
| ✅ verifier round 1 | 🟢 haiku | 00:07:49 | 00:11:07 | 3m18s | 0k | 0k | 52k | 100k | **153k** |
| ✅ reviewer round 1 | 🟣 opus | 00:11:08 | 00:11:36 | 0m28s | 0k | 2k | 57k | 107k | **167k** |
| ❌ FIX-K13+K12+K07+K14+K04 implementer (fix) | 🔵 sonnet | 00:11:38 | 00:13:19 | 1m41s | 0k | 10k | 85k | 1.08M | **1.17M** |
| ✅ verifier after review 1 | 🟢 haiku | 00:15:36 | 00:15:43 | 0m06s | 0k | 0k | 2k | 149k | **153k** |
| ✅ reviewer round 2 | 🟣 opus | 00:15:43 | 00:16:07 | 0m24s | 0k | 2k | 49k | 110k | **163k** |
| 🔄 DOC-PLAN.md scribe (fix) | 🟢 haiku | 00:16:08 | 00:17:00 | 0m52s | 0k | 9k | 74k | 706k | **790k** |
| 🔄 FIX-K13+K12+K07 implementer (fix) | 🔵 sonnet | 00:16:09 | 00:17:00 | 0m51s | 0k | 3k | 61k | 483k | **548k** |

### 4. ticket-run · 2026-11-29 00:18:03 to 00:24:31 · ⏱️ 6m28s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:18:03 | 00:18:46 | 0m43s | 1 |
| Waves | | | not run | 0 |
| Verify | 00:18:46 | 00:22:20 | 3m33s | 1 |
| Review | 00:22:20 | 00:23:09 | 0m48s | 1 |
| Finish | 00:23:09 | 00:24:31 | 1m22s | 5 |

Tokens of this run: 0k · 28k · 476k · 1.40M · **1.91M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.14 | 🟢 haiku | 00:18:03 | 00:18:46 | 0m43s | 0k | 6k | 56k | 48k | **111k** |
| ✅ verifier round 1 | 🟢 haiku | 00:18:46 | 00:22:20 | 3m33s | 0k | 0k | 47k | 105k | **153k** |
| ✅ reviewer round 1 | 🟣 opus | 00:22:20 | 00:23:09 | 0m48s | 0k | 4k | 67k | 356k | **428k** |
| ✅ events T1.14 | 🟢 haiku | 00:23:09 | 00:23:14 | 0m04s | 0k | 0k | 47k | 50k | **99k** |
| ✅ scribe T1.14 | 🟢 haiku | 00:23:14 | 00:23:37 | 0m22s | 0k | 4k | 63k | 224k | **292k** |
| ✅ explainer T1.14 | 🔵 sonnet | 00:23:14 | 00:24:23 | 1m09s | 0k | 10k | 99k | 518k | **627k** |
| ✅ docs check T1.14 1 | 🟢 haiku | 00:24:23 | 00:24:27 | 0m03s | 0k | 0k | 47k | 50k | **97k** |
| ✅ timings T1.14 | 🟢 haiku | 00:24:27 | 00:24:31 | 0m03s | 0k | 0k | 47k | 50k | **98k** |

### 5. ticket-run · 2026-11-29 00:24:38 to 00:25:39 · ⏱️ 1m00s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:24:38 | 00:25:21 | 0m42s | 1 |
| Waves | | | not run | 0 |
| Verify | 00:25:22 | 00:25:28 | 0m06s | 1 |
| Review | | | not run | 0 |
| Finish | 00:25:28 | 00:25:39 | 0m10s | 3 |

Tokens of this run: 0k · 7k · 150k · 351k · **509k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.14 | 🟢 haiku | 00:24:38 | 00:25:21 | 0m42s | 0k | 5k | 52k | 51k | **109k** |
| ✅ verifier round 1 | 🟢 haiku | 00:25:22 | 00:25:28 | 0m06s | 0k | 0k | 0k | 152k | **153k** |
| ✅ events T1.14 | 🟢 haiku | 00:25:28 | 00:25:32 | 0m03s | 0k | 0k | 47k | 50k | **98k** |
| ✅ docs check T1.14 1 | 🟢 haiku | 00:25:33 | 00:25:36 | 0m03s | 0k | 0k | 0k | 97k | **97k** |
| 🔄 integrator finish T1.14 | 🔵 sonnet | 00:25:36 | 00:25:39 | 0m02s | 0k | 0k | 50k | 0k | **50k** |
<!-- /timings -->
