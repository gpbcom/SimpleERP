# T1.15: Draft pull request and run checkpoints, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)
- [E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)
- [UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-29 A draft pull request carries its evidence and screenshots](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-30 One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [🗃️ E-F25-22 Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [S-F25-36](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md)
- [S-F25-37](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:03 | Plan written: 11 tasks, 4 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:16 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-29 01:04 | Coordinator fix: the plan predates TKT-33, so the new .github/scripts/draft_pull_request.py, resume_run.py and run_checkpoint.py join the TKT-33 backlog of pyproject.toml (as T1.10's, T1.13's and T1.14's new harness files did). tests/conventions passes | coordinator | 🔧 |
| 2026-11-29 01:33 | Wave 1: 5 of 5 tasks done | workers | ✅ |
| 2026-11-29 01:33 | Integrate (Waves) | runner | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-29 01:33 | Wave 2: 4 of 4 tasks done | workers | ✅ |
| 2026-11-29 01:33 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-29 01:33 | Wave 3: 1 blocking file(s) sent to their owners: tests/ci/workflows/test_workflow_security.py | workers | 🔁 |
| 2026-11-29 01:33 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 01:33 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 01:33 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 01:33 | Verify 1 (6 not applicable) | verifier | ❌ 2 failures |
| 2026-11-29 01:33 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 01:33 | Verify 2 | verifier | ✅ passed |
| 2026-11-29 01:33 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 7 follow-ups |
| 2026-11-29 01:33 | Integrate (Review) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 01:33 | Review 2 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-29 01:33 | Review 3 (confirm fixes) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-11-29 01:33 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-29 01:35 | Push approved after the code review (owner's standing approval of every P1 push) | 👤 person | 🟢 |
| 2026-11-29 01:40 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-29 01:40 | Verify 1 (7 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `.github/actions/run-checkpoint/action.yml docs/technical/delivery/ci-cd-and-stages.md` | No workflow calls `run-checkpoint`, `run-resume` or `agent-draft-pull-request.yml` yet. The action only runs `mark`, which exits 4 when the run has no checkpoint, so nothing ever runs the first `save`. The page says the action "saves the stage the run has reached after each stage". Either add a save path for the first stage when the team's run workflow is wired, or say on the page that the first save and the wiring come with the run orchestration ticket. |
| `.github/scripts/draft_pull_request.py tests/ci/draft_pull_request/test_draft_pull_request_open.py` | The update path fetches `isDraft` but never uses it, so an open pull request that is not a draft (opened by a person, or marked ready before UC-F25-13 asked for changes) is updated and stays non-draft. Refuse it, or report it, with a test. |
| `.github/scripts/draft_pull_request.py` | `_update` edits the title and body first, then removes `automerge`. If the label removal fails, the script refuses, but the pull request has already changed. Remove the label first, or report the partial change as such. |
| `.github/actions/run-resume/action.yml` | `git fetch "$REMOTE" ...` needs credentials, and the workflows check out with `persist-credentials: false`. Pass the token for the fetch, or write down that the caller must provide credentials, before the action is wired. |
| `.github/workflows/agent-draft-pull-request.yml` | The step "Check out the branch" checks out the caller's ref, not `inputs.branch`. That is the safer choice, because the scripts come from the trusted ref, and `fetch-depth: 0` brings the verified commit. Rename the step and say why in a comment. |
| `.github/scripts/draft_pull_request.py .github/scripts/resume_run.py .github/scripts/run_checkpoint.py pyproject.toml` | The three new scripts went into the TKT-33 backlog with empty ignores instead of being thin command files over `erp_ci`. Convert them in a harness change. |
| `.github/scripts/draft_pull_request.py .claude/skills/ticket/templates/DRAFT_PULL_REQUEST.md` | The GitHub CI section is a fixed sentence (assumption accepted). Filling it in when CI ends, and telling the maintainer about a CI failure, is still to do. |
| `.github/workflows/agent-draft-pull-request.yml .github/actions/run-checkpoint/action.yml .github/actions/run-resume/action.yml` | No workflow calls the two actions or the reusable workflow yet, so nothing supplies `app-login` today. When the caller (agent.yml) is wired, pass the `app-slug` output of `actions/create-github-app-token` as `<slug>[bot]`, and add a workflow test that the caller passes it. Without it the new required input fails the call. |
| `.github/workflows/agent-draft-pull-request.yml` | The `draft` step (draft_pull_request.py) now receives `AGENT_APP_LOGIN` but never reads it. Remove it from that step's env, or leave a reason. The test already counts only the two run_checkpoint.py steps. |
| `.github/scripts/run_checkpoint.py` | The two-sentence refusal `Missing AGENT_APP_LOGIN. Must be ...` sits on one source line. Split it one sentence per line, as AGENT.md says. The file's other messages have the same shape, so this is polish and does not break any check. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.15` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-29 01:40:19 |
| ⏱️ **Overall ticket time** (first start to last activity) | **6h47m49s** |
| 🤖 Time with agents working (sum of runs) | 1h15m07s |
| ⏸️ Time between runs (approvals, fixes) | 5h32m41s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **20.57M** |
| 📦 Context of a step's first call (smallest · median · largest) | 23k · 47k · 67k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 58k | 1.10M | 2.58M | **3.74M** |
| 🔵 sonnet | 0k | 208k | 1.38M | 10.49M | **12.08M** |
| 🟣 opus | 0k | 81k | 374k | 4.29M | **4.75M** |
| **All models** | 0k | 349k | 2.85M | 17.36M | **20.57M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:04:41 · ⏱️ 12m11s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:54:04 | 1m35s | 2 |
| Check | 18:54:04 | 18:54:22 | 0m17s | 3 |
| Plan | 18:54:22 | 19:03:10 | 8m47s | 1 |
| Write | 19:03:10 | 19:04:41 | 1m30s | 2 |

Tokens of this run: 0k · 95k · 553k · 4.15M · **4.80M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.15 | 🟢 haiku | 18:52:29 | 18:52:51 | 0m21s | 0k | 0k | 43k | 45k | **89k** |
| ✅ ticket-writer T1.15 | 🔵 sonnet | 18:52:51 | 18:54:04 | 1m12s | 0k | 11k | 84k | 1.00M | **1.10M** |
| ✅ check TICKET.md T1.15 | 🟢 haiku | 18:54:04 | 18:54:09 | 0m04s | 0k | 0k | 43k | 46k | **90k** |
| ✅ ticket-writer fix T1.15 | 🔵 sonnet | 18:54:09 | 18:54:18 | 0m09s | 0k | 1k | 48k | 105k | **154k** |
| ✅ check TICKET.md T1.15 | 🟢 haiku | 18:54:18 | 18:54:22 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.15 | 🟣 opus | 18:54:22 | 19:03:10 | 8m47s | 0k | 56k | 152k | 2.46M | **2.66M** |
| ✅ scribe T1.15 | 🟢 haiku | 19:03:10 | 19:04:38 | 1m27s | 0k | 25k | 93k | 404k | **523k** |
| ✅ check PLAN.md T1.15 | 🟢 haiku | 19:04:38 | 19:04:41 | 0m02s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-run · 2026-11-29 00:36:49 to 01:35:01 · ⏱️ 58m12s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:36:49 | 00:37:30 | 0m41s | 1 |
| Waves | 00:37:32 | 00:58:29 | 20m56s | 18 |
| Verify | 00:58:29 | 01:09:57 | 11m27s | 5 |
| Review | 01:09:57 | 01:33:14 | 23m16s | 9 |
| Finish | 01:33:14 | 01:35:01 | 1m46s | 5 |

Tokens of this run: 0k · 247k · 2.17M · 12.99M · **15.41M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.15 | 🟢 haiku | 00:36:49 | 00:37:30 | 0m41s | 0k | 3k | 53k | 48k | **105k** |
| ✅ K01 test-writer | 🔵 sonnet | 00:37:32 | 00:40:10 | 2m37s | 0k | 25k | 88k | 497k | **611k** |
| ✅ K02 test-writer | 🔵 sonnet | 00:37:34 | 00:40:55 | 3m20s | 0k | 31k | 88k | 961k | **1.08M** |
| ✅ K03 test-writer | 🔵 sonnet | 00:37:36 | 00:39:03 | 1m27s | 0k | 14k | 68k | 432k | **515k** |
| ✅ K04 test-writer | 🔵 sonnet | 00:37:37 | 00:38:48 | 1m10s | 0k | 10k | 63k | 538k | **612k** |
| ✅ K05 test-writer | 🔵 sonnet | 00:37:39 | 00:38:10 | 0m30s | 0k | 1k | 56k | 289k | **348k** |
| ✅ integrate Waves | 🟢 haiku | 00:41:01 | 00:41:12 | 0m10s | 0k | 0k | 47k | 50k | **98k** |
| ✅ K06 implementer | 🔵 sonnet | 00:41:14 | 00:43:52 | 2m37s | 0k | 23k | 89k | 990k | **1.10M** |
| ✅ K07 implementer | 🔵 sonnet | 00:41:15 | 00:43:27 | 2m11s | 0k | 15k | 80k | 528k | **624k** |
| ✅ K08 implementer | 🔵 sonnet | 00:41:17 | 00:42:32 | 1m14s | 0k | 9k | 68k | 571k | **649k** |
| ✅ K10 implementer | 🔵 sonnet | 00:41:19 | 00:44:15 | 2m56s | 0k | 1k | 51k | 273k | **326k** |
| ✅ integrate Waves | 🟢 haiku | 00:48:23 | 00:48:33 | 0m09s | 0k | 0k | 47k | 50k | **98k** |
| ❌ K09 implementer | 🔵 sonnet | 00:48:35 | 00:49:50 | 1m15s | 0k | 6k | 65k | 553k | **625k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 00:52:18 | 00:52:34 | 0m15s | 0k | 0k | 51k | 107k | **159k** |
| ✅ integrate Waves | 🟢 haiku | 00:52:40 | 00:52:46 | 0m05s | 0k | 0k | 47k | 50k | **98k** |
| ✅ K09 implementer | 🔵 sonnet | 00:52:48 | 00:54:36 | 1m48s | 0k | 12k | 95k | 954k | **1.06M** |
| ✅ integrate Waves | 🟢 haiku | 00:57:21 | 00:57:26 | 0m05s | 0k | 0k | 47k | 50k | **98k** |
| ✅ K11 doc-writer | 🟢 haiku | 00:57:28 | 00:58:20 | 0m52s | 0k | 8k | 79k | 830k | **919k** |
| ✅ integrate Waves | 🟢 haiku | 00:58:22 | 00:58:29 | 0m06s | 0k | 0k | 47k | 50k | **98k** |
| ✅ verifier round 1 | 🟢 haiku | 00:58:29 | 01:01:06 | 2m37s | 0k | 0k | 48k | 105k | **154k** |
| ❌ K06 implementer (fix) | 🔵 sonnet | 01:01:08 | 01:01:57 | 0m48s | 0k | 3k | 73k | 430k | **507k** |
| ✅ K07 implementer (fix) | 🔵 sonnet | 01:01:10 | 01:02:03 | 0m53s | 0k | 3k | 69k | 555k | **628k** |
| ✅ integrate Verify | 🟢 haiku | 01:06:08 | 01:06:14 | 0m06s | 0k | 0k | 50k | 47k | **98k** |
| ✅ verifier round 2 | 🟢 haiku | 01:06:15 | 01:09:57 | 3m41s | 0k | 0k | 52k | 100k | **152k** |
| ✅ reviewer round 1 | 🟣 opus | 01:09:57 | 01:12:56 | 2m58s | 0k | 16k | 130k | 1.40M | **1.55M** |
| ✅ FIX-K07+K02 implementer (fix) | 🔵 sonnet | 01:12:58 | 01:13:59 | 1m01s | 0k | 6k | 77k | 629k | **714k** |
| ✅ integrate Review | 🟢 haiku | 01:17:50 | 01:17:56 | 0m06s | 0k | 0k | 23k | 27k | **51k** |
| ✅ verifier after review 1 | 🟢 haiku | 01:17:56 | 01:21:54 | 3m57s | 0k | 0k | 24k | 58k | **83k** |
| ✅ reviewer round 2 | 🟣 opus | 01:21:55 | 01:22:49 | 0m53s | 0k | 4k | 43k | 171k | **218k** |
| ✅ FIX-K07+K09+K02+K04 implementer (fix) | 🔵 sonnet | 01:22:50 | 01:24:33 | 1m42s | 0k | 11k | 61k | 760k | **833k** |
| ✅ integrate Review | 🟢 haiku | 01:28:47 | 01:28:53 | 0m06s | 0k | 0k | 23k | 27k | **51k** |
| ✅ verifier after review 2 | 🟢 haiku | 01:28:53 | 01:32:23 | 3m29s | 0k | 0k | 28k | 54k | **83k** |
| ✅ reviewer round 3 | 🟣 opus | 01:32:23 | 01:33:14 | 0m50s | 0k | 4k | 48k | 260k | **313k** |
| ✅ events T1.15 | 🟢 haiku | 01:33:14 | 01:33:22 | 0m07s | 0k | 1k | 25k | 27k | **55k** |
| ✅ scribe T1.15 | 🟢 haiku | 01:33:22 | 01:33:44 | 0m21s | 0k | 4k | 38k | 132k | **175k** |
| ✅ explainer T1.15 | 🔵 sonnet | 01:33:22 | 01:34:52 | 1m30s | 0k | 14k | 70k | 313k | **398k** |
| ✅ docs check T1.15 1 | 🟢 haiku | 01:34:53 | 01:34:56 | 0m03s | 0k | 0k | 23k | 26k | **50k** |
| ✅ timings T1.15 | 🟢 haiku | 01:34:57 | 01:35:01 | 0m04s | 0k | 0k | 23k | 26k | **50k** |

### 3. workflow · 2026-11-29 01:35:35 to 01:40:19 · ⏱️ 4m43s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Finish | 01:40:06 | 01:40:19 | 0m12s | 3 |
| Gate | 01:35:35 | 01:36:12 | 0m37s | 1 |
| Verify | 01:36:12 | 01:40:06 | 3m53s | 1 |

Tokens of this run: 0k · 6k · 126k · 225k · **358k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.15 | 🟢 haiku | 01:35:35 | 01:36:12 | 0m37s | 0k | 3k | 27k | 27k | **59k** |
| ✅ verifier round 1 | 🟢 haiku | 01:36:12 | 01:40:06 | 3m53s | 0k | 1k | 25k | 143k | **170k** |
| ✅ events T1.15 | 🟢 haiku | 01:40:06 | 01:40:11 | 0m04s | 0k | 0k | 23k | 26k | **51k** |
| ✅ docs check T1.15 1 | 🟢 haiku | 01:40:12 | 01:40:16 | 0m04s | 0k | 0k | 23k | 26k | **50k** |
| 🔄 integrator finish T1.15 | 🔵 sonnet | 01:40:17 | 01:40:19 | 0m01s | 0k | 0k | 26k | 0k | **26k** |
<!-- /timings -->
