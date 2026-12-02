# T1.22: Fix pull request, tests first, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [📝 UC-F25-10 Propose the fix as a pull request, tests first](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md)
- [📝 UC-F25-11 Create the PRODUCT ticket](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [S-F25-10](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md)
- [S-F25-11](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-11-product-ticket.md)
- [UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:01 | Plan written: 9 tasks, 3 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:40 | Plan paths brought to today's tree (moved .github/scripts and erp_ci classes in the TKT-33 shape, erp_models platform_config, skills check_ticket path) | 👤 person | 🟢 |
| 2026-12-02 11:14 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-02 11:14 | Wave 1: 4 of 4 tasks done | workers | ✅ |
| 2026-12-02 11:14 | Wave 2: 4 of 4 tasks done | workers | ✅ |
| 2026-12-02 11:14 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-02 11:14 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-12-02 11:14 | Verify 1 | verifier | ✅ passed |
| 2026-12-02 11:14 | Review 1 (full) | reviewer | ⚠️ 2 blocking, 8 follow-ups |
| 2026-12-02 11:14 | Integrate (Review) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-02 11:14 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 2 follow-ups |
| 2026-12-02 11:14 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-02 11:29 | Code review: the duplicate FixRecord of fix_pull_request removed; fix_pull_request reads the record with FixRecord.from_dict of fix_test_first, which now reads exit_code and red_commit | 👤 person | 🟢 |
| 2026-12-02 11:35 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-02 11:35 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| docs/technical/delivery/ci-cd-and-stages.md .github/workflows/bug.yml | The new row says the workflow is 'Called with the USER ticket and its cause by the bug job', but bug.yml has no call to agent-fix.yml (K09 noted this). Either add the call from bug.yml's root-cause/report step in a ticket that owns bug.yml, or change the row to say it is started by hand (workflow_dispatch) or called by a workflow, and that bug.yml does not call it yet. |
| .github/scripts/erp_ci/agent_fix/fix_test_first/fix_test_first.py tests/ci/fix_test_first/test_green_run.py | The green check refuses only changes to files listed in the red commit. A fix that adds a new conftest.py or plugin under a tests folder can skip or xfail the red tests, and pytest then exits 0, which records `green`. Consider refusing any fix change to a Python file of a tests folder, or checking that the red tests actually passed (for example from a junit report) and were not skipped. |
| .github/workflows/agent-fix.yml | A `still-red` or `refused` green verdict, or a failed fix agent, ends the run silently. Post a comment on the USER ticket, as `red` does for a verdict other than red. |
| .github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py tests/ci/product_ticket/test_product_ticket.py | `gh issue create --label PRODUCT` fails if the repository has no PRODUCT label, and nothing in the repo creates one. Ensure both labels exist first, as feature_issue_writer.ensure_labels does for SPECS. |
| .github/scripts/erp_ci/agent_fix/product_ticket/product_ticket.py | `assert isinstance(...)` narrows types at runtime and is removed under `python -O`. Raise an SE exception with a message instead. |
| docs/technical/delivery/ci-cd-and-stages.md | List the settings the row needs: the new repository variables FIX_MAX_TURNS and FIX_MAX_BUDGET_USD (K08), plus AGENTS_APP_ID and AGENTS_RUNNER_SET, as the triage row does. |
| .github/scripts/erp_ci/agent_fix/__init__.py | erp_ci/agent_fix/ has no __init__.py, while every other erp_ci sub-package has one. Add an empty one so the package is not a namespace package. |
| .github/workflows/agent-fix.yml tests/ci/workflows/agent_fix/test_agent_fix_workflow.py | Job `red` (agent-fix.yml lines 97-99) still asks for `issues: write` on the job's GITHUB_TOKEN. The comment step now uses the App token, which is minted after the untrusted test run, so nothing uses that permission. The GITHUB_TOKEN is no longer written to .git/config (persist-credentials: false) or put in the environment, so this is not blocking. Lower `red` to `contents: read`. Add a test that `red` asks for no write permission. |
| .github/workflows/agent-fix.yml | The App token is now minted after the red run, but in the same job and on the same runner (`vars.AGENTS_RUNNER_SET`). A background process started by the agent-written tests could still be alive when the comment step runs. If the agents' runner set is not ephemeral (one job per runner), move the 'no fix proposed' comment into its own small job after `red`, so no untrusted code shares a runner with the token. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.22` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 11:35:41 |
| ⏱️ **Overall ticket time** (first start to last activity) | **88h43m12s** |
| 🤖 Time with agents working (sum of runs) | 41m12s |
| ⏸️ Time between runs (approvals, fixes) | 88h01m59s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **12.92M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 27k · 62k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 43k | 672k | 1.44M | **2.16M** |
| 🔵 sonnet | 0k | 149k | 644k | 5.11M | **5.91M** |
| 🟣 opus | 0k | 65k | 313k | 4.48M | **4.85M** |
| **All models** | 0k | 258k | 1.63M | 11.03M | **12.92M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:02:14 · ⏱️ 9m44s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:58 | 1m28s | 2 |
| Check | 18:53:58 | 18:54:02 | 0m04s | 1 |
| Plan | 18:54:03 | 19:00:58 | 6m55s | 1 |
| Write | 19:00:58 | 19:02:14 | 1m15s | 2 |

Tokens of this run: 0k · 73k · 419k · 3.65M · **4.15M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.22 | 🟢 haiku | 18:52:29 | 18:52:52 | 0m22s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.22 | 🔵 sonnet | 18:52:52 | 18:53:58 | 1m05s | 0k | 9k | 79k | 965k | **1.05M** |
| ✅ check TICKET.md T1.22 | 🟢 haiku | 18:53:58 | 18:54:02 | 0m04s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.22 | 🟣 opus | 18:54:03 | 19:00:58 | 6m55s | 0k | 42k | 127k | 2.16M | **2.33M** |
| ✅ scribe T1.22 | 🟢 haiku | 19:00:58 | 19:02:10 | 1m11s | 0k | 19k | 82k | 387k | **489k** |
| ✅ check PLAN.md T1.22 | 🟢 haiku | 19:02:10 | 19:02:14 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-run · 2026-12-02 10:51:36 to 11:17:24 · ⏱️ 25m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 10:51:36 | 10:52:02 | 0m26s | 1 |
| Waves | 10:52:04 | 10:59:45 | 7m41s | 12 |
| Verify | 10:59:46 | 11:04:57 | 5m10s | 1 |
| Review | 11:04:58 | 11:14:38 | 9m39s | 5 |
| Finish | 11:14:38 | 11:17:24 | 2m46s | 5 |

Tokens of this run: 0k · 180k · 1.07M · 7.23M · **8.49M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.22 | 🟢 haiku | 10:51:36 | 10:52:02 | 0m26s | 0k | 3k | 28k | 29k | **61k** |
| ✅ K01 test-writer | 🔵 sonnet | 10:52:04 | 10:55:02 | 2m57s | 0k | 11k | 43k | 348k | **404k** |
| ✅ K02 test-writer | 🔵 sonnet | 10:52:06 | 10:55:04 | 2m58s | 0k | 16k | 48k | 399k | **465k** |
| ✅ K03 test-writer | 🔵 sonnet | 10:52:08 | 10:55:06 | 2m57s | 0k | 12k | 44k | 336k | **392k** |
| ✅ K04 test-writer | 🔵 sonnet | 10:52:10 | 10:55:03 | 2m52s | 0k | 10k | 45k | 459k | **516k** |
| ✅ integrate Waves | 🟢 haiku | 10:55:06 | 10:55:21 | 0m14s | 0k | 0k | 25k | 28k | **54k** |
| ✅ K05 implementer | 🔵 sonnet | 10:55:23 | 10:58:37 | 3m13s | 0k | 24k | 66k | 718k | **809k** |
| ✅ K06 implementer | 🔵 sonnet | 10:55:25 | 10:57:39 | 2m13s | 0k | 17k | 60k | 444k | **522k** |
| ✅ K07 implementer | 🔵 sonnet | 10:55:27 | 10:57:17 | 1m49s | 0k | 12k | 53k | 372k | **438k** |
| ✅ K08 implementer | 🔵 sonnet | 10:55:29 | 10:57:38 | 2m08s | 0k | 16k | 60k | 541k | **619k** |
| ✅ integrate Waves | 🟢 haiku | 10:58:56 | 10:59:07 | 0m11s | 0k | 0k | 25k | 28k | **54k** |
| ✅ K09 doc-writer | 🟢 haiku | 10:59:09 | 10:59:37 | 0m28s | 0k | 3k | 47k | 193k | **245k** |
| ✅ integrate Waves | 🟢 haiku | 10:59:38 | 10:59:45 | 0m07s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier round 1 | 🟢 haiku | 10:59:46 | 11:04:57 | 5m10s | 0k | 0k | 25k | 62k | **88k** |
| ✅ reviewer round 1 | 🟣 opus | 11:04:58 | 11:08:10 | 3m12s | 0k | 19k | 116k | 2.06M | **2.20M** |
| ✅ FIX-K08+K04 implementer (fix) | 🔵 sonnet | 11:08:12 | 11:08:48 | 0m35s | 0k | 2k | 36k | 73k | **112k** |
| ✅ integrate Review | 🟢 haiku | 11:08:53 | 11:09:02 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier after review 1 | 🟢 haiku | 11:09:03 | 11:14:02 | 4m58s | 0k | 0k | 25k | 62k | **88k** |
| ✅ reviewer round 2 | 🟣 opus | 11:14:02 | 11:14:38 | 0m35s | 0k | 3k | 69k | 253k | **326k** |
| ✅ events T1.22 | 🟢 haiku | 11:14:38 | 11:14:44 | 0m06s | 0k | 1k | 26k | 28k | **56k** |
| ✅ scribe T1.22 | 🟢 haiku | 11:14:44 | 11:17:14 | 2m29s | 0k | 6k | 43k | 224k | **273k** |
| ✅ explainer T1.22 | 🔵 sonnet | 11:14:44 | 11:16:24 | 1m39s | 0k | 14k | 75k | 452k | **542k** |
| ✅ docs check T1.22 1 | 🟢 haiku | 11:17:14 | 11:17:19 | 0m04s | 0k | 0k | 25k | 28k | **54k** |
| ✅ timings T1.22 | 🟢 haiku | 11:17:19 | 11:17:24 | 0m04s | 0k | 0k | 25k | 28k | **54k** |

### 3. ticket-run · 2026-12-02 11:30:02 to 11:35:41 · ⏱️ 5m39s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 11:30:02 | 11:30:27 | 0m25s | 1 |
| Waves | | | not run | 0 |
| Verify | 11:30:28 | 11:35:24 | 4m56s | 1 |
| Review | | | not run | 0 |
| Finish | 11:35:26 | 11:35:41 | 0m15s | 3 |

Tokens of this run: 0k · 4k · 138k · 144k · **287k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.22 | 🟢 haiku | 11:30:02 | 11:30:27 | 0m25s | 0k | 3k | 28k | 29k | **61k** |
| ✅ verifier round 1 | 🟢 haiku | 11:30:28 | 11:35:24 | 4m56s | 0k | 0k | 30k | 57k | **88k** |
| ✅ events T1.22 | 🟢 haiku | 11:35:26 | 11:35:32 | 0m06s | 0k | 0k | 25k | 28k | **54k** |
| ✅ docs check T1.22 1 | 🟢 haiku | 11:35:33 | 11:35:37 | 0m04s | 0k | 0k | 25k | 28k | **54k** |
| 🔄 integrator finish T1.22 | 🔵 sonnet | 11:35:38 | 11:35:41 | 0m03s | 0k | 0k | 28k | 0k | **28k** |
<!-- /timings -->
