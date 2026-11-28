# T1.04: Agent workflow on the isolated runners, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [📌 REQ-T07-02](../../specs/03-technical/t07-ai-providers-and-models/requirements/req-t07-02-messages-api.md)
- [📜 D440](../../specs/06-decisions/vision/d440-local-by-default-outside-by-choice.md)
- [📜 D442 DevOps runners in a separate isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#workflows)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:03 | Plan written: 11 tasks, 4 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:15 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 20:22 | Wave 1: 6 of 6 tasks done | workers | ✅ |
| 2026-11-28 20:22 | Integrate (Waves) | integrator | ✅ 6 integrated, 0 blocked, not committed |
| 2026-11-28 20:22 | Wave 2: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 20:22 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 20:22 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 20:22 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 20:22 | Wave 4: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 20:22 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 20:22 | Verify 1 | verifier | ❌ 1 failures |
| 2026-11-28 20:22 | Stopped: checks failing | verifier | ❌ pytest: tests/ci/github_apps/test_allowed_bots.py::TestAllowedBots::test_every_claude_action_step_allows_exactly_the_list fails (1 failed, 2544 passed, 4 skipped); environment: no |
| 2026-11-28 20:25 | Fix by the coordinator | main session | ✅ `.github/workflows/agent.yml` passes `allowed_bots: simpleerp-intake[bot]` to the Claude Code action, and `tests/ci/workflows/agent/test_agent_claude_step.py` checks it against `.github/apps/allowed-bots.json` (`test_only_the_bots_of_allowed_bots_json_may_start_the_agent`, replacing `test_no_bot_is_allowed_by_default`). T1.02's merged `test_every_claude_action_step_allows_exactly_the_list` requires it, and T1.02's plan gives this step that value. The assumption of this plan (no bot by default) contradicted it. The failing file belonged to the merged T1.02, so no task owned it and the run stopped. `tests/ci/github_apps` and `tests/ci/workflows` pass. The reviewer should confirm this assumption change. |
| 2026-11-28 20:22 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.04 continues it | run | ⚠️ |
| 2026-11-28 20:29 | Verify 1 | verifier | ✅ passed |
| 2026-11-28 20:29 | Review 1 (full) | reviewer | ✅ 0 blocking, 7 follow-ups |
| 2026-11-28 20:29 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | run | 👀 |
| 2026-11-28 20:34 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 20:34 | Verify 1 (5 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .github/workflows/agent.yml tests/ci/workflows/agent/test_agent_claude_step.py docs/technical/delivery/ci-cd-and-stages.md | agent.yml:86-94 mints the agents' token with its own actions/create-github-app-token@v3.4.0 step. T1.02 already ships .github/actions/agents-token/action.yml for this job: its comment says T1.04's workflow passes vars.AGENTS_APP_ID and secrets.AGENTS_APP_PRIVATE_KEY to it, and the GitHub Apps section of ci-cd-and-stages.md and its sequence diagram say the agent job uses it. Today the permissions match and the token is scoped to this repository, but the agents' token scope is now defined in two places, with two different action versions. Call `uses: ./.github/actions/agents-token` (it needs the checkout first, so mint after a token-less checkout or check out with the default token) and point the test at the composite action. (Owner: K07, K02) |
| .github/workflows/agent.yml docs/technical/delivery/ci-cd-and-stages.md tests/ci/workflows/agent/test_agent_workflow.py | runs-on is `${{ vars.AGENTS_RUNNER_SET }}`, and no page says which value it must hold. T1.01 has landed and fixes the label as `runnerScaleSetName: simpleerp-devops-agents` (infra/helm/runners/values/runner-scale-set.yaml:14, 'the runs-on label of the agents' workflows'). A repository variable set to a GitHub-hosted label would move the agent off the isolated cluster with no check failing. Write the literal label (or at least document that the variable must be `simpleerp-devops-agents`), and update the test to match. (Owner: K07, K01, K10) |
| .github/workflows/agent.yml .github/scripts/agent_run_report.py tests/ci/agent_run_report/test_agent_run_report.py | Two problems. First, the 'Report the run' step runs .github/scripts/agent_run_report.py from the workspace after the agent, which has Edit and Write on it, so the agent can rewrite the script and publish stop_reason=completed. Second, `verdict` returns 0 on stop_reason=completed whatever `--result` says. Run the report from a copy taken before the agent step, or compute it in the report job's fresh checkout. Then make `verdict` fail when the job result is not `success`, and add a test for (failure, completed). (Owner: K07, K08, K06) |
| .github/workflows/agent.yml | hashicorp/vault-action exports ANTHROPIC_API_KEY to the environment of every later step by default (exportEnv). Set `exportEnv: false`, since the key is only read through steps.vault.outputs, so the report step and any later step never get it. (Owner: K07) |
| infra/helm/runners/values.yaml docs/technical/operations/devops.md | T1.01's egress proxy allows only GitHub hosts and an empty aiGateway.host, and it denies the private ranges. As configured, the first agent-check.yml run will fail at the vault read (OpenBao), at the provider call, and at the npm and PyPI downloads (pnpm/action-setup, the action's Claude Code install, `uv run pytest`). Record this before the manual check: set aiGateway.host to the listed provider until T7, and allow or reach the vault and the package mirrors, or preinstall them in the runner image. This belongs to T1.01's area, so it is a follow-up ticket, not a change here. |
| docs/technical/operations/devops.md | Line 14 says the runners are kept apart from the hosting cluster 'as D440 requires'. D440 is 'local by default, outside only by an administrator's choice'. The isolated cluster is D442. Cite D440 for the listed provider of the model route instead. (Owner: K11) |
| tests/ci/workflows/agent/test_agent_workflow.py tests/ci/workflows/agent/test_agent_claude_step.py | NAME, JOB and CLAUDE sit at module level. Move them to ClassVar attributes, as test_agent_model_route.py does. test_stage_workflow.py sets the same precedent and the conventions tests do not flag it. (Owner: K01, K02) |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.04` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:28 |
| 🕒 Last activity | 2026-11-28 20:35:15 |
| ⏱️ **Overall ticket time** (first start to last activity) | **1h42m47s** |
| 🤖 Time with agents working (sum of runs) | 29m50s |
| ⏸️ Time between runs (approvals, fixes) | 1h12m56s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **24.16M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 105k | 1.32M | 4.96M | **6.39M** |
| 🔵 sonnet | 0k | 160k | 1.50M | 8.60M | **10.26M** |
| 🟣 opus | 0k | 162k | 489k | 6.86M | **7.51M** |
| **All models** | 0k | 428k | 3.31M | 20.42M | **24.16M** |

### 1. ticket-plan · 2026-11-28 18:52:28 to 19:03:50 · ⏱️ 11m22s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:28 | 18:53:37 | 1m09s | 2 |
| Check | 18:53:37 | 18:53:42 | 0m04s | 1 |
| Plan | 18:53:42 | 19:02:41 | 8m59s | 1 |
| Write | 19:02:43 | 19:03:50 | 1m06s | 2 |

Tokens of this run: 0k · 189k · 877k · 7.20M · **8.27M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.04 | 🟢 haiku | 18:52:28 | 18:52:48 | 0m20s | 0k | 0k | 48k | 86k | **135k** |
| ✅ ticket-writer T1.04 | 🔵 sonnet | 18:52:49 | 18:53:37 | 0m48s | 0k | 27k | 315k | 1.44M | **1.78M** |
| ✅ check TICKET.md T1.04 | 🟢 haiku | 18:53:37 | 18:53:42 | 0m04s | 0k | 0k | 45k | 89k | **135k** |
| ✅ planner T1.04 | 🟣 opus | 18:53:42 | 19:02:41 | 8m59s | 0k | 127k | 283k | 4.98M | **5.39M** |
| ✅ scribe T1.04 | 🟢 haiku | 19:02:43 | 19:03:47 | 1m03s | 0k | 33k | 139k | 513k | **687k** |
| ✅ check PLAN.md T1.04 | 🟢 haiku | 19:03:47 | 19:03:50 | 0m03s | 0k | 0k | 45k | 90k | **136k** |

### 2. ticket-run · 2026-11-28 20:15:12 to 20:22:25 · ⏱️ 7m13s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:15:12 | 20:15:55 | 0m43s | 4 |
| Waves | 20:15:57 | 20:20:35 | 4m38s | 15 |
| Verify | 20:20:36 | 20:22:15 | 1m39s | 1 |
| Review | | | not run | 0 |
| Finish | 20:22:15 | 20:22:25 | 0m10s | 1 |

Tokens of this run: 0k · 144k · 1.30M · 8.52M · **9.96M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.04 | 🟢 haiku | 20:15:12 | 20:15:20 | 0m08s | 0k | 2k | 52k | 148k | **203k** |
| ✅ plan check T1.04 | 🟢 haiku | 20:15:21 | 20:15:25 | 0m03s | 0k | 0k | 48k | 87k | **135k** |
| ✅ start rule T1.04 | 🟢 haiku | 20:15:25 | 20:15:42 | 0m17s | 0k | 0k | 43k | 46k | **89k** |
| ✅ integrator prepare T1.04 | 🔵 sonnet | 20:15:43 | 20:15:55 | 0m12s | 0k | 0k | 93k | 45k | **139k** |
| ✅ K01 test-writer | 🔵 sonnet | 20:15:57 | 20:16:53 | 0m56s | 0k | 14k | 67k | 525k | **607k** |
| ✅ K02 test-writer | 🔵 sonnet | 20:15:59 | 20:16:52 | 0m53s | 0k | 17k | 65k | 588k | **671k** |
| ✅ K03 test-writer | 🔵 sonnet | 20:16:00 | 20:17:04 | 1m04s | 0k | 15k | 63k | 483k | **563k** |
| ✅ K04 test-writer | 🔵 sonnet | 20:16:02 | 20:16:54 | 0m52s | 0k | 13k | 58k | 690k | **761k** |
| ✅ K05 test-writer | 🔵 sonnet | 20:16:04 | 20:16:28 | 0m24s | 0k | 1k | 47k | 253k | **302k** |
| ✅ K06 test-writer | 🔵 sonnet | 20:16:06 | 20:17:17 | 1m11s | 0k | 21k | 69k | 946k | **1.04M** |
| ✅ integrator Waves | 🔵 sonnet | 20:17:17 | 20:17:34 | 0m16s | 0k | 0k | 47k | 193k | **241k** |
| ✅ K07 implementer | 🔵 sonnet | 20:17:36 | 20:18:53 | 1m17s | 0k | 16k | 117k | 1.49M | **1.63M** |
| ✅ K08 implementer | 🔵 sonnet | 20:17:37 | 20:18:33 | 0m56s | 0k | 13k | 64k | 497k | **575k** |
| ✅ integrator Waves | 🔵 sonnet | 20:18:54 | 20:19:06 | 0m11s | 0k | 0k | 47k | 193k | **241k** |
| ✅ K09 implementer | 🔵 sonnet | 20:19:07 | 20:19:34 | 0m26s | 0k | 2k | 52k | 259k | **315k** |
| ✅ integrator Waves | 🔵 sonnet | 20:19:34 | 20:19:47 | 0m12s | 0k | 0k | 48k | 195k | **244k** |
| ✅ K10 doc-writer | 🟢 haiku | 20:19:49 | 20:20:22 | 0m32s | 0k | 8k | 80k | 646k | **735k** |
| ✅ K11 doc-writer | 🟢 haiku | 20:19:52 | 20:20:20 | 0m28s | 0k | 8k | 75k | 594k | **678k** |
| ✅ integrator Waves | 🔵 sonnet | 20:20:23 | 20:20:35 | 0m12s | 0k | 0k | 48k | 195k | **244k** |
| ✅ verifier round 1 | 🟢 haiku | 20:20:36 | 20:22:15 | 1m39s | 0k | 1k | 49k | 141k | **192k** |
| ✅ scribe T1.04 | 🟢 haiku | 20:22:15 | 20:22:25 | 0m10s | 0k | 3k | 59k | 297k | **359k** |

### 3. ticket-run · 2026-11-28 20:23:52 to 20:32:23 · ⏱️ 8m31s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:23:52 | 20:24:39 | 0m47s | 4 |
| Waves | | | not run | 0 |
| Verify | 20:24:39 | 20:26:15 | 1m36s | 1 |
| Review | 20:26:16 | 20:29:19 | 3m03s | 1 |
| Finish | 20:29:20 | 20:32:23 | 3m03s | 4 |

Tokens of this run: 0k · 83k · 780k · 3.73M · **4.59M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.04 | 🟢 haiku | 20:23:52 | 20:23:59 | 0m07s | 0k | 1k | 53k | 142k | **197k** |
| ✅ plan check T1.04 | 🟢 haiku | 20:24:00 | 20:24:04 | 0m04s | 0k | 0k | 46k | 90k | **137k** |
| ✅ start rule T1.04 | 🟢 haiku | 20:24:07 | 20:24:24 | 0m16s | 0k | 0k | 43k | 46k | **90k** |
| ✅ integrator prepare T1.04 | 🔵 sonnet | 20:24:25 | 20:24:39 | 0m14s | 0k | 0k | 44k | 99k | **144k** |
| ✅ verifier round 1 | 🟢 haiku | 20:24:39 | 20:26:15 | 1m36s | 0k | 0k | 2k | 139k | **142k** |
| ✅ reviewer round 1 | 🟣 opus | 20:26:16 | 20:29:19 | 3m03s | 0k | 35k | 205k | 1.87M | **2.11M** |
| ✅ scribe T1.04 | 🟢 haiku | 20:29:20 | 20:32:12 | 2m51s | 0k | 33k | 130k | 744k | **908k** |
| ✅ explainer T1.04 | 🔵 sonnet | 20:29:20 | 20:30:26 | 1m05s | 0k | 11k | 162k | 403k | **577k** |
| ✅ docs check T1.04 1 | 🟢 haiku | 20:32:12 | 20:32:17 | 0m05s | 0k | 0k | 43k | 92k | **137k** |
| ✅ scribe T1.04 (timings) | 🟢 haiku | 20:32:19 | 20:32:23 | 0m04s | 0k | 0k | 46k | 97k | **144k** |

### 4. ticket-run · 2026-11-28 20:32:32 to 20:35:15 · ⏱️ 2m42s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:32:32 | 20:33:18 | 0m45s | 4 |
| Waves | | | not run | 0 |
| Verify | 20:33:18 | 20:34:56 | 1m37s | 1 |
| Review | | | not run | 0 |
| Finish | 20:34:56 | 20:35:15 | 0m18s | 3 |

Tokens of this run: 0k · 10k · 354k · 966k · **1.33M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.04 | 🟢 haiku | 20:32:32 | 20:32:42 | 0m09s | 0k | 4k | 53k | 241k | **300k** |
| ✅ plan check T1.04 | 🟢 haiku | 20:32:42 | 20:32:46 | 0m03s | 0k | 0k | 46k | 90k | **136k** |
| ✅ start rule T1.04 | 🟢 haiku | 20:32:46 | 20:33:03 | 0m16s | 0k | 0k | 43k | 46k | **90k** |
| ✅ integrator prepare T1.04 | 🔵 sonnet | 20:33:03 | 20:33:18 | 0m14s | 0k | 0k | 44k | 99k | **144k** |
| ✅ verifier round 1 | 🟢 haiku | 20:33:18 | 20:34:56 | 1m37s | 0k | 0k | 50k | 91k | **142k** |
| ✅ scribe T1.04 | 🟢 haiku | 20:34:56 | 20:35:06 | 0m09s | 0k | 3k | 74k | 255k | **333k** |
| ✅ docs check T1.04 1 | 🟢 haiku | 20:35:06 | 20:35:11 | 0m04s | 0k | 0k | 0k | 136k | **137k** |
| 🔄 integrator finish T1.04 | 🔵 sonnet | 20:35:13 | 20:35:15 | 0m02s | 0k | 0k | 41k | 4k | **46k** |
<!-- /timings -->
