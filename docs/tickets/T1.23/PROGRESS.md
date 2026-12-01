# T1.23: Revisions from maintainers' comments, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md)
- [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md)
- [🔀 FL-F25-04 Approve and govern](../../specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [S-F25-12](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md)
- [S-F25-13](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:00 | Plan written: 9 tasks, 4 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:40 | Plan paths brought to today's tree (moved .github/scripts and erp_ci classes in the TKT-33 shape, erp_models platform_config, skills check_ticket path) | 👤 person | 🟢 |
| 2026-12-01 21:58 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-01 21:58 | Wave 1: 4 of 4 tasks done | workers | ✅ |
| 2026-12-01 21:58 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-01 21:58 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-12-01 21:58 | Wave 3: .github/workflows/ci.yml blocks K08 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-01 21:58 | Wave 3: .github/workflows/agent.yml blocks K08 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-01 21:58 | Wave 3: 0 of 1 tasks done | workers | ❌ |
| 2026-12-01 21:58 | Stopped in wave 3: K08 not done | workflow | ❌ |
| 2026-12-01 22:05 | Plan change approved by the person: K08 also owns .github/workflows/ci.yml (push trigger gains feature/** and bugfix/**) and .github/workflows/agent.yml (optional ref input passed to checkout), revisions.yml passes the branch as ref; the PR will carry needs-person | 👤 person | 🟢 |
| 2026-12-01 22:07 | Wave 3: tests/ci/workflows/test_ci_workflow.py blocks K08 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-01 22:07 | Wave 3: tests/ci/workflows/agent/test_agent_workflow.py blocks K08 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-01 22:07 | Wave 3: 0 of 1 tasks done | workers | ❌ |
| 2026-12-01 22:07 | Stopped in wave 3: K08 not done | workflow | ❌ |
| 2026-12-01 22:13 | Follow-up of the approved K08 change: K08 also owns tests/ci/workflows/test_ci_workflow.py (PUSH_BRANCHES gains feature/** and bugfix/**) and tests/ci/workflows/agent/test_agent_workflow.py (the input set gains ref) | 👤 person | 🟢 |
| 2026-12-01 22:35 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-01 22:35 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-12-01 22:35 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-12-01 22:35 | Verify 1 | verifier | ✅ passed |
| 2026-12-01 22:35 | Review 1 (full) | reviewer | ⚠️ 2 blocking, 3 follow-ups |
| 2026-12-01 22:35 | Integrate (Review) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-01 22:35 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 2 follow-ups |
| 2026-12-01 22:35 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-01 22:37 | Push approved under the owner's P1 go-ahead after the redundancy check (no copied helper: the three test worlds hold different stand-in data, JsonReader is the one JSON path reader of erp_ci) | 👤 person | 🟢 |
| 2026-12-01 22:42 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-01 22:42 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .github/workflows/revisions.yml tests/ci/workflows/revisions/test_revisions_workflow.py | Add `problem: ${{ steps.comment.outputs.problem }}` to the gate outputs. Set `PROBLEM: ${{ needs.gate.outputs.problem }}` in the report job. Add `problem` to OUTPUTS in the workflow test. |
| .github/workflows/ci.yml tests/ci/workflows/test_ci_workflow.py tests/ci/workflows/revisions/test_revisions_workflow.py | Drop the feature/** and bugfix/** push triggers and the matching test changes. Test instead that ci.yml runs on `pull_request` to develop, which covers the checks of a revised agent pull request. |
| docs/technical/delivery/ci-cd-and-stages.md | Add a Settings sentence naming `DEVOPS_AGENTS_LOGIN`, and say that the comment commands are `/approve [reason]`, `/refuse <reason>` and `/revise <request>` on the first line of a comment. |
| .github/workflows/revisions.yml tests/ci/workflows/revisions/test_revisions_workflow.py | Keep the stable prompt branch-free ("Commit and push only to the pull request's own branch, named below, never to another one."), move the branch name into `prompt`, and update test_the_revise_prompt_names_the_branch_and_forbids_other_pushes so it reads the branch from `prompt`. |
| .github/workflows/revisions.yml | Narrow the allowed tool to `Bash(git push origin HEAD:${{ needs.gate.outputs.branch }})`, or add a workflow step that checks after the run that only that branch moved. Add a test for whichever is chosen. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.23` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-01 22:42:51 |
| ⏱️ **Overall ticket time** (first start to last activity) | **75h50m21s** |
| 🤖 Time with agents working (sum of runs) | 47m36s |
| ⏸️ Time between runs (approvals, fixes) | 75h02m45s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **12.42M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 28k · 62k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 52k | 904k | 1.41M | **2.37M** |
| 🔵 sonnet | 0k | 148k | 777k | 5.57M | **6.50M** |
| 🟣 opus | 0k | 52k | 249k | 3.25M | **3.55M** |
| **All models** | 0k | 253k | 1.93M | 10.23M | **12.42M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:01:37 · ⏱️ 9m08s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:54:01 | 1m32s | 2 |
| Check | 18:54:02 | 18:54:20 | 0m18s | 3 |
| Plan | 18:54:21 | 19:00:21 | 6m00s | 1 |
| Write | 19:00:22 | 19:01:37 | 1m15s | 2 |

Tokens of this run: 0k · 69k · 506k · 3.83M · **4.41M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.23 | 🟢 haiku | 18:52:29 | 18:52:51 | 0m21s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.23 | 🔵 sonnet | 18:52:51 | 18:54:01 | 1m10s | 0k | 10k | 88k | 870k | **969k** |
| ✅ check TICKET.md T1.23 | 🟢 haiku | 18:54:02 | 18:54:06 | 0m04s | 0k | 0k | 43k | 46k | **91k** |
| ✅ ticket-writer fix T1.23 | 🔵 sonnet | 18:54:07 | 18:54:16 | 0m09s | 0k | 1k | 47k | 104k | **153k** |
| ✅ check TICKET.md T1.23 | 🟢 haiku | 18:54:17 | 18:54:20 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.23 | 🟣 opus | 18:54:21 | 19:00:21 | 6m00s | 0k | 37k | 113k | 2.37M | **2.52M** |
| ✅ scribe T1.23 | 🟢 haiku | 19:00:22 | 19:01:34 | 1m12s | 0k | 18k | 82k | 298k | **399k** |
| ✅ check PLAN.md T1.23 | 🟢 haiku | 19:01:34 | 19:01:37 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-run · 2026-12-01 21:50:47 to 21:58:53 · ⏱️ 8m05s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:50:47 | 21:51:11 | 0m23s | 1 |
| Waves | 21:51:13 | 21:58:53 | 7m40s | 11 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 114k · 531k · 3.39M · **4.04M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.23 | 🟢 haiku | 21:50:47 | 21:51:11 | 0m23s | 0k | 3k | 32k | 27k | **62k** |
| ✅ K01 test-writer | 🔵 sonnet | 21:51:13 | 21:53:22 | 2m08s | 0k | 20k | 60k | 325k | **406k** |
| ✅ K02 test-writer | 🔵 sonnet | 21:51:14 | 21:52:56 | 1m41s | 0k | 12k | 47k | 288k | **349k** |
| ✅ K03 test-writer | 🔵 sonnet | 21:51:16 | 21:52:32 | 1m15s | 0k | 8k | 40k | 318k | **367k** |
| ✅ K04 test-writer | 🔵 sonnet | 21:51:17 | 21:52:58 | 1m41s | 0k | 12k | 46k | 387k | **447k** |
| ✅ integrate Waves | 🟢 haiku | 21:53:24 | 21:53:37 | 0m13s | 0k | 0k | 25k | 28k | **55k** |
| ✅ K05 implementer | 🔵 sonnet | 21:53:40 | 21:56:35 | 2m54s | 0k | 20k | 67k | 726k | **815k** |
| ✅ K06 implementer | 🔵 sonnet | 21:53:43 | 21:55:39 | 1m55s | 0k | 12k | 54k | 419k | **486k** |
| ✅ K07 implementer | 🔵 sonnet | 21:53:47 | 21:55:26 | 1m38s | 0k | 11k | 52k | 463k | **527k** |
| ✅ integrate Waves | 🟢 haiku | 21:57:00 | 21:57:12 | 0m12s | 0k | 0k | 25k | 29k | **55k** |
| ❌ K08 implementer | 🔵 sonnet | 21:57:15 | 21:58:43 | 1m27s | 0k | 8k | 50k | 349k | **408k** |
| ✅ events T1.23 | 🟢 haiku | 21:58:46 | 21:58:53 | 0m07s | 0k | 1k | 27k | 29k | **58k** |

### 3. ticket-run · 2026-12-01 22:05:17 to 22:07:21 · ⏱️ 2m03s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:05:17 | 22:05:45 | 0m27s | 1 |
| Waves | 22:05:47 | 22:07:21 | 1m33s | 2 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 13k · 102k · 452k · **568k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.23 | 🟢 haiku | 22:05:17 | 22:05:45 | 0m27s | 0k | 3k | 28k | 29k | **61k** |
| ❌ K08 implementer | 🔵 sonnet | 22:05:47 | 22:07:05 | 1m18s | 0k | 8k | 47k | 394k | **451k** |
| ✅ events T1.23 | 🟢 haiku | 22:07:15 | 22:07:21 | 0m05s | 0k | 0k | 25k | 28k | **55k** |

### 4. ticket-run · 2026-12-01 22:13:53 to 22:36:36 · ⏱️ 22m42s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:13:53 | 22:14:22 | 0m28s | 1 |
| Waves | 22:14:24 | 22:17:28 | 3m04s | 4 |
| Verify | 22:17:28 | 22:23:16 | 5m48s | 1 |
| Review | 22:23:17 | 22:35:04 | 11m46s | 5 |
| Finish | 22:35:04 | 22:36:36 | 1m32s | 5 |

Tokens of this run: 0k · 50k · 657k · 2.40M · **3.11M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.23 | 🟢 haiku | 22:13:53 | 22:14:22 | 0m28s | 0k | 3k | 29k | 29k | **61k** |
| ✅ K08 implementer | 🔵 sonnet | 22:14:24 | 22:16:23 | 1m59s | 0k | 6k | 43k | 375k | **425k** |
| ✅ integrate Waves | 🟢 haiku | 22:16:38 | 22:16:47 | 0m08s | 0k | 0k | 25k | 28k | **54k** |
| ✅ K09 doc-writer | 🟢 haiku | 22:16:49 | 22:17:19 | 0m30s | 0k | 4k | 38k | 228k | **271k** |
| ✅ integrate Waves | 🟢 haiku | 22:17:20 | 22:17:28 | 0m08s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier round 1 | 🟢 haiku | 22:17:28 | 22:23:16 | 5m48s | 0k | 0k | 60k | 27k | **88k** |
| ✅ reviewer round 1 | 🟣 opus | 22:23:17 | 22:25:09 | 1m52s | 0k | 11k | 89k | 733k | **834k** |
| ✅ FIX-K08+K03 implementer (fix) | 🔵 sonnet | 22:25:12 | 22:25:56 | 0m43s | 0k | 2k | 31k | 106k | **140k** |
| ✅ integrate Review | 🟢 haiku | 22:26:03 | 22:26:18 | 0m14s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier after review 1 | 🟢 haiku | 22:26:18 | 22:34:30 | 8m12s | 0k | 0k | 53k | 4k | **58k** |
| ✅ reviewer round 2 | 🟣 opus | 22:34:31 | 22:35:04 | 0m33s | 0k | 3k | 46k | 141k | **191k** |
| ✅ events T1.23 | 🟢 haiku | 22:35:04 | 22:35:12 | 0m07s | 0k | 1k | 26k | 28k | **56k** |
| ✅ scribe T1.23 | 🟢 haiku | 22:35:12 | 22:35:36 | 0m24s | 0k | 4k | 43k | 147k | **195k** |
| ✅ explainer T1.23 | 🔵 sonnet | 22:35:12 | 22:36:26 | 1m13s | 0k | 10k | 69k | 438k | **517k** |
| ✅ docs check T1.23 1 | 🟢 haiku | 22:36:26 | 22:36:31 | 0m04s | 0k | 0k | 25k | 28k | **53k** |
| ✅ timings T1.23 | 🟢 haiku | 22:36:31 | 22:36:36 | 0m04s | 0k | 0k | 25k | 28k | **54k** |

### 5. ticket-run · 2026-12-01 22:37:15 to 22:42:51 · ⏱️ 5m36s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:37:15 | 22:37:40 | 0m25s | 1 |
| Waves | | | not run | 0 |
| Verify | 22:37:40 | 22:42:37 | 4m56s | 1 |
| Review | | | not run | 0 |
| Finish | 22:42:38 | 22:42:51 | 0m13s | 3 |

Tokens of this run: 0k · 5k · 133k · 148k · **287k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.23 | 🟢 haiku | 22:37:15 | 22:37:40 | 0m25s | 0k | 3k | 29k | 29k | **62k** |
| ✅ verifier round 1 | 🟢 haiku | 22:37:40 | 22:42:37 | 4m56s | 0k | 0k | 25k | 62k | **88k** |
| ✅ events T1.23 | 🟢 haiku | 22:42:38 | 22:42:43 | 0m05s | 0k | 0k | 25k | 28k | **54k** |
| ✅ docs check T1.23 1 | 🟢 haiku | 22:42:44 | 22:42:48 | 0m04s | 0k | 0k | 25k | 28k | **53k** |
| 🔄 integrator finish T1.23 | 🔵 sonnet | 22:42:48 | 22:42:51 | 0m02s | 0k | 0k | 28k | 0k | **28k** |
<!-- /timings -->
