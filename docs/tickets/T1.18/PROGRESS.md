# T1.18: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md)
- [UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md)
- [E-F25-15](../../specs/02-functional/f25-devops-agents/data/e-f25-15-specs-feature.md)
- [DevOps](../../technical/operations/devops.md)
- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [D435](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [S-F25-06](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-06-spec-pull-request.md)
- [S-F25-07](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-07-specs-feature.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:02 | Plan written: 8 tasks, 3 waves | ⏳ planner | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-29 06:10 | Wave 1: 4 of 4 tasks done | workers | ✅ |
| 2026-11-29 06:10 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-29 06:10 | Wave 2: 2 of 3 tasks done | workers | ❌ |
| 2026-11-29 06:10 | Integrate (Waves) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-29 06:10 | Stopped in wave 2: K07 not done | workflow | ❌ |
| 2026-11-29 06:30 | Plan change approved after the stop in wave 2 (TKT-11, TKT-19): K07 also owns `.github/workflows/agent.yml` and `tests/ci/workflows/agent/test_agent_claude_step.py`, and adds an opt-in input `extra_allowed_tools` (empty by default) through which only the two new workflows get the GitHub write tools; K05 and K06 also own their `.github/scripts/erp_ci/specs/` files so the two scripts become thin command files (TKT-33) | 👤 person | 🟢 Approved |
| 2026-11-29 06:39 | Wave 2: 0 of 1 tasks done | workers | ❌ |
| 2026-11-29 06:39 | Stopped in wave 2: K07 not done | workflow | ❌ |
| 2026-11-29 06:39 | Completion of the approved plan change (TKT-11): K07 also owns `tests/ci/workflows/agent/test_agent_workflow.py`, whose list of the exact `agent.yml` inputs must name the new `extra_allowed_tools`; the coordinator missed it in the first change | 🤖 coordinator, under the person's approval of 06:30 | 🟢 Approved |
| 2026-11-29 07:07 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 07:07 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 07:07 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 07:07 | Verify 1 | verifier | ❌ 2 failures |
| 2026-11-29 07:07 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 07:07 | Verify 2 (6 not applicable) | verifier | ❌ 1 failures |
| 2026-11-29 07:07 | Verify 3 (6 not applicable) | verifier | ❌ 1 failures |
| 2026-11-29 07:07 | Stopped: checks failing. Open: pytest tests: tests/conventions/test_structure.py::TestStructure::test_no_folder_holds_more_than_five_python_files fails: ConventionScanner reports '.github/scripts holds 6' (more than five Python files in one folder, not counting __init__.py and conftest.py). The run reported 1 failed, 4136 passed, | workflow | ❌ |
| 2026-11-29 07:07 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.18 continues it | workflow | ⚠️ |
| 2026-11-29 07:10 | Approved move after verifier round 3 (AGENT.md, at most five Python files per folder): the coordinator moved the two command files to `.github/scripts/specs/spec_pull_request.py` and `.github/scripts/specs/specs_feature.py`, as every other CI command lives in a sub-folder per concern, and updated the two workflows, their workflow tests, the CI doc, the test helpers, the plan and the tracked paths; `tests/ci` 606 passed, `tests/conventions` 399 passed | 🤖 coordinator, under the person's approval | 🟢 Done |
| 2026-11-29 07:27 | Verify 1 | verifier | ✅ passed |
| 2026-11-29 07:27 | Review 1 (full) | reviewer | ⚠️ 3 blocking, 4 follow-ups |
| 2026-11-29 07:27 | Integrate (Review) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-29 07:27 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 2 follow-ups |
| 2026-11-29 07:27 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-29 07:29 | Push approved under the person's standing approval of every P1 push (TKT-18) | 👤 person (standing approval) | 🟢 Approved |
| 2026-11-29 07:30 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-29 07:30 | Verify 1 (6 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .github/workflows/specs-feature.yml tests/ci/workflows/specs/test_specs_feature_workflow.py | `mcp__github__add_issue_comment` needs the action's GitHub MCP server, which runs in Docker and may be missing on the runner pods. The agent could instead write `specs-feature-draft.json` as an artifact (artifact_name/artifact_paths), and the create job would read it and post or create from it. That removes the agent's comment write and the `--author` check. |
| docs/technical/delivery/ci-cd-and-stages.md | Name the new repository variable `AGENTS_APP_LOGIN` and the secret `PROJECT_TOKEN` that specs-feature.yml needs. An empty AGENTS_APP_LOGIN currently produces a confusing 'no draft comment' refusal. |
| .github/workflows/spec-pull-request.yml | `workflow_call` declares no `secrets:`, so a caller must use `secrets: inherit` to pass AGENTS_APP_PRIVATE_KEY. Declare it under `on.workflow_call.secrets`, as agent.yml does. |
| .github/scripts/erp_ci/specs/feature/feature_draft_reader.py | `existing()` finds earlier issues only through the `SPECS` label. If someone removes that label, a re-run creates the feature and its tickets again. Consider searching by marker without the label filter, or documenting the dependency. |
| .github/workflows/spec-pull-request.yml tests/ci/workflows/specs/test_spec_pull_request_workflow.py | The push step has two gaps. (1) On a re-run, `git checkout -B "$BRANCH" origin/develop` followed by a plain push is rejected as non-fast-forward when `feature/specs-<issue>` already exists, so it needs `--force-with-lease`, or should continue from the remote branch. (2) When the agent changed nothing, `git commit` fails with no clear message, so it should stop with one. Also, the artifact carries the whole `docs/specs/` folder of the dispatched ref, not a patch. A dispatch from a ref other than `develop` would commit that ref's specs on top of `origin/develop`, and files the agent deleted are not carried over. Restrict the dispatch to `develop`, or hand over a `git diff` patch instead. |
| docs/tickets/T1.18/tests-evidences/reused-verdict.txt docs/tickets/T1.18/tests-evidences/pytest.txt | reused-verdict.txt says the code checks were not run again and that the verdict of tree 4c21d93 was reused. pytest.txt, however, shows a fresh run of 4145 passed. Make sure the final checks.py run is on the tree that holds these fixes (after f180a44), so that the evidence matches the code that is committed. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.18` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-29 07:30:24 |
| ⏱️ **Overall ticket time** (first start to last activity) | **12h37m55s** |
| 🤖 Time with agents working (sum of runs) | 1h21m59s |
| ⏸️ Time between runs (approvals, fixes) | 11h15m55s |
| 🔁 Workflow runs | 6 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **19.58M** |
| 📦 Context of a step's first call (smallest · median · largest) | 24k · 26k · 61k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 62k | 969k | 1.82M | **2.85M** |
| 🔵 sonnet | 0k | 215k | 1.11M | 9.61M | **10.93M** |
| 🟣 opus | 0k | 69k | 367k | 5.36M | **5.80M** |
| **All models** | 0k | 347k | 2.45M | 16.79M | **19.58M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:02:42 · ⏱️ 10m12s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:38 | 1m09s | 2 |
| Check | 18:53:38 | 18:53:57 | 0m18s | 3 |
| Plan | 18:53:57 | 19:01:35 | 7m37s | 1 |
| Write | 19:01:35 | 19:02:42 | 1m06s | 2 |

Tokens of this run: 0k · 73k · 545k · 4.72M · **5.34M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.18 | 🟢 haiku | 18:52:29 | 18:52:52 | 0m22s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.18 | 🔵 sonnet | 18:52:52 | 18:53:38 | 0m46s | 0k | 7k | 86k | 482k | **576k** |
| ✅ check TICKET.md T1.18 | 🟢 haiku | 18:53:38 | 18:53:42 | 0m03s | 0k | 0k | 43k | 46k | **89k** |
| ✅ ticket-writer fix T1.18 | 🔵 sonnet | 18:53:42 | 18:53:52 | 0m10s | 0k | 1k | 46k | 103k | **150k** |
| ✅ check TICKET.md T1.18 | 🟢 haiku | 18:53:52 | 18:53:57 | 0m04s | 0k | 0k | 43k | 46k | **89k** |
| ✅ planner T1.18 | 🟣 opus | 18:53:57 | 19:01:35 | 7m37s | 0k | 45k | 162k | 3.74M | **3.95M** |
| ✅ scribe T1.18 | 🟢 haiku | 19:01:35 | 19:02:37 | 1m02s | 0k | 17k | 77k | 211k | **305k** |
| ✅ check PLAN.md T1.18 | 🟢 haiku | 19:02:37 | 19:02:42 | 0m04s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-run · 2026-11-29 05:55:12 to 06:11:01 · ⏱️ 15m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 05:55:12 | 05:55:33 | 0m21s | 1 |
| Waves | 05:55:35 | 06:11:01 | 15m25s | 11 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 102k · 514k · 3.64M · **4.26M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.18 | 🟢 haiku | 05:55:12 | 05:55:33 | 0m21s | 0k | 2k | 30k | 26k | **60k** |
| ✅ K01 test-writer | 🔵 sonnet | 05:55:35 | 05:56:44 | 1m09s | 0k | 10k | 48k | 232k | **292k** |
| ✅ K02 test-writer | 🔵 sonnet | 05:55:36 | 05:58:22 | 2m45s | 0k | 26k | 60k | 438k | **525k** |
| ✅ K03 test-writer | 🔵 sonnet | 05:55:38 | 05:56:20 | 0m41s | 0k | 5k | 37k | 333k | **376k** |
| ✅ K04 test-writer | 🔵 sonnet | 05:55:39 | 05:56:39 | 0m59s | 0k | 8k | 42k | 360k | **410k** |
| ✅ integrate Waves | 🟢 haiku | 05:58:28 | 05:58:37 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ K05 implementer | 🔵 sonnet | 05:58:39 | 06:00:05 | 1m25s | 0k | 6k | 42k | 349k | **398k** |
| ✅ K06 implementer | 🔵 sonnet | 05:58:41 | 06:02:04 | 3m23s | 0k | 25k | 72k | 721k | **820k** |
| ❌ K07 implementer | 🔵 sonnet | 05:58:43 | 05:59:48 | 1m05s | 0k | 7k | 50k | 493k | **551k** |
| ❌ K07 implementer | 🔵 sonnet | 06:06:46 | 06:10:47 | 4m00s | 0k | 6k | 51k | 600k | **658k** |
| ✅ integrate Waves | 🟢 haiku | 06:10:47 | 06:10:55 | 0m07s | 0k | 0k | 25k | 28k | **54k** |
| ✅ events T1.18 | 🟢 haiku | 06:10:55 | 06:11:01 | 0m05s | 0k | 1k | 26k | 28k | **56k** |

### 3. ticket-run · 2026-11-29 06:30:52 to 06:39:46 · ⏱️ 8m54s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 06:30:52 | 06:31:16 | 0m23s | 1 |
| Waves | 06:31:17 | 06:39:46 | 8m29s | 3 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 25k · 187k · 1.99M · **2.20M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.18 | 🟢 haiku | 06:30:52 | 06:31:16 | 0m23s | 0k | 3k | 30k | 25k | **58k** |
| ❌ K07 implementer | 🔵 sonnet | 06:31:17 | 06:33:12 | 1m55s | 0k | 12k | 75k | 1.43M | **1.51M** |
| ❌ K07 implementer | 🔵 sonnet | 06:35:48 | 06:37:00 | 1m11s | 0k | 8k | 53k | 516k | **579k** |
| ✅ events T1.18 | 🟢 haiku | 06:39:42 | 06:39:46 | 0m04s | 0k | 0k | 27k | 24k | **52k** |

### 4. ticket-run · 2026-11-29 06:40:01 to 07:07:41 · ⏱️ 27m40s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 06:40:01 | 06:40:23 | 0m22s | 1 |
| Waves | 06:40:25 | 06:45:22 | 4m57s | 4 |
| Verify | 06:45:23 | 07:07:34 | 22m11s | 8 |
| Review | | | not run | 0 |
| Finish | 07:07:34 | 07:07:41 | 0m07s | 1 |

Tokens of this run: 0k · 75k · 515k · 2.99M · **3.58M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.18 | 🟢 haiku | 06:40:01 | 06:40:23 | 0m22s | 0k | 3k | 27k | 28k | **59k** |
| ✅ K07 implementer | 🔵 sonnet | 06:40:25 | 06:41:46 | 1m21s | 0k | 8k | 55k | 795k | **860k** |
| ✅ integrate Waves | 🟢 haiku | 06:44:34 | 06:44:40 | 0m05s | 0k | 0k | 23k | 27k | **51k** |
| ✅ K08 doc-writer | 🟢 haiku | 06:44:41 | 06:45:14 | 0m33s | 0k | 5k | 42k | 286k | **334k** |
| ✅ integrate Waves | 🟢 haiku | 06:45:16 | 06:45:22 | 0m06s | 0k | 0k | 24k | 27k | **51k** |
| ✅ verifier round 1 | 🟢 haiku | 06:45:23 | 06:48:21 | 2m58s | 0k | 2k | 30k | 54k | **86k** |
| ❌ K05 implementer (fix) | 🔵 sonnet | 06:48:22 | 06:50:06 | 1m43s | 0k | 13k | 54k | 514k | **581k** |
| ✅ K06 implementer (fix) | 🔵 sonnet | 06:48:24 | 06:51:18 | 2m54s | 0k | 27k | 74k | 570k | **671k** |
| ✅ integrate Verify | 🟢 haiku | 06:55:49 | 06:55:54 | 0m05s | 0k | 0k | 24k | 27k | **51k** |
| ✅ verifier round 2 | 🟢 haiku | 06:55:55 | 06:58:49 | 2m54s | 0k | 1k | 29k | 54k | **84k** |
| ✅ K05 implementer (fix) | 🔵 sonnet | 06:58:51 | 07:00:11 | 1m20s | 0k | 9k | 49k | 496k | **556k** |
| ✅ integrate Verify | 🟢 haiku | 07:04:31 | 07:04:36 | 0m05s | 0k | 0k | 24k | 27k | **52k** |
| ✅ verifier round 3 | 🟢 haiku | 07:04:37 | 07:07:34 | 2m57s | 0k | 0k | 29k | 54k | **84k** |
| ✅ events T1.18 | 🟢 haiku | 07:07:34 | 07:07:41 | 0m07s | 0k | 1k | 26k | 28k | **55k** |

### 5. ticket-run · 2026-11-29 07:10:15 to 07:28:56 · ⏱️ 18m40s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 07:10:15 | 07:10:38 | 0m22s | 1 |
| Waves | | | not run | 0 |
| Verify | 07:10:38 | 07:13:30 | 2m51s | 1 |
| Review | 07:13:31 | 07:27:10 | 13m39s | 6 |
| Finish | 07:27:10 | 07:28:56 | 1m45s | 5 |

Tokens of this run: 0k · 65k · 602k · 3.25M · **3.92M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.18 | 🟢 haiku | 07:10:15 | 07:10:38 | 0m22s | 0k | 3k | 27k | 28k | **59k** |
| ✅ verifier round 1 | 🟢 haiku | 07:10:38 | 07:13:30 | 2m51s | 0k | 0k | 24k | 59k | **83k** |
| ✅ reviewer round 1 | 🟣 opus | 07:13:31 | 07:16:35 | 3m04s | 0k | 17k | 142k | 1.42M | **1.58M** |
| ✅ FIX-K06+K02 implementer (fix) | 🔵 sonnet | 07:16:37 | 07:18:14 | 1m37s | 0k | 6k | 54k | 452k | **514k** |
| ✅ FIX-K07+K03+K08+K04 implementer (fix) | 🔵 sonnet | 07:16:38 | 07:17:42 | 1m04s | 0k | 7k | 41k | 283k | **332k** |
| ✅ integrate Review | 🟢 haiku | 07:22:38 | 07:22:45 | 0m07s | 0k | 0k | 27k | 24k | **52k** |
| ✅ verifier after review 1 | 🟢 haiku | 07:22:46 | 07:26:08 | 3m22s | 0k | 0k | 24k | 87k | **113k** |
| ✅ reviewer round 2 | 🟣 opus | 07:26:09 | 07:27:10 | 1m01s | 0k | 6k | 62k | 206k | **274k** |
| ✅ events T1.18 | 🟢 haiku | 07:27:10 | 07:27:15 | 0m05s | 0k | 0k | 24k | 27k | **53k** |
| ✅ scribe T1.18 | 🟢 haiku | 07:27:16 | 07:27:40 | 0m24s | 0k | 5k | 41k | 173k | **221k** |
| ✅ explainer T1.18 | 🔵 sonnet | 07:27:16 | 07:28:48 | 1m32s | 0k | 14k | 81k | 434k | **530k** |
| ✅ docs check T1.18 1 | 🟢 haiku | 07:28:48 | 07:28:52 | 0m03s | 0k | 0k | 24k | 27k | **51k** |
| ✅ timings T1.18 | 🟢 haiku | 07:28:52 | 07:28:56 | 0m03s | 0k | 0k | 24k | 27k | **52k** |

### 6. ticket-run · 2026-11-29 07:29:41 to 07:30:24 · ⏱️ 0m42s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 07:29:41 | 07:30:05 | 0m23s | 1 |
| Waves | | | not run | 0 |
| Verify | 07:30:05 | 07:30:13 | 0m07s | 1 |
| Review | | | not run | 0 |
| Finish | 07:30:13 | 07:30:24 | 0m11s | 3 |

Tokens of this run: 0k · 5k · 79k · 190k · **274k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.18 | 🟢 haiku | 07:29:41 | 07:30:05 | 0m23s | 0k | 3k | 27k | 28k | **59k** |
| ✅ verifier round 1 | 🟢 haiku | 07:30:05 | 07:30:13 | 0m07s | 0k | 0k | 0k | 82k | **83k** |
| ✅ events T1.18 | 🟢 haiku | 07:30:13 | 07:30:17 | 0m04s | 0k | 0k | 24k | 27k | **52k** |
| ✅ docs check T1.18 1 | 🟢 haiku | 07:30:18 | 07:30:22 | 0m03s | 0k | 0k | 0k | 51k | **51k** |
| 🔄 integrator finish T1.18 | 🔵 sonnet | 07:30:23 | 07:30:24 | 0m01s | 0k | 0k | 27k | 0k | **27k** |
<!-- /timings -->
