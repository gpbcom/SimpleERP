# T1.02: GitHub Apps and branch protection, progress

**Status:** ✅ Done

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D433 The USER family and its labels](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📌 REQ-T06-07 GitHub tools for the DevOps agents](../../specs/03-technical/t06-mcp-and-a2a-gateway/requirements/req-t06-07-github-tools.md)
- [🏗️ DevOps](../../technical/operations/devops.md#target-design-specified-in-gh-2-not-built-yet)
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md#branches-gitflow-rule-tkt-15)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:00 | Plan written: 11 tasks, 3 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:15 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 19:31 | Wave 1: 5 of 5 tasks done | workers | ✅ |
| 2026-11-28 19:31 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-28 19:31 | Wave 2: 1 blocking file(s) sent to their owners: tests/ci/agents_token_probe/test_agents_token_probe.py | workers | 🔁 |
| 2026-11-28 19:31 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:31 | Wave 2: 5 of 5 tasks done | workers | ✅ |
| 2026-11-28 19:31 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-28 19:31 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 19:31 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 19:31 | Verify 1 | verifier | ✅ passed |
| 2026-11-28 19:31 | Review 1 (full) | reviewer | ✅ 0 blocking, 5 follow-ups |
| 2026-11-28 19:31 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-28 19:42 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 19:42 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .github/rulesets/protected-branches.json docs/technical/delivery/ci-cd-and-stages.md tests/ci/rulesets/test_protected_branches.py | The pull_request rule counts one approving review from anyone with write access, not only from a maintainer. The agents' App has pull_requests:write, so it can approve a pull request it did not author or push to last, such as a maintainer's own pull request, and that approval meets the rule. Its own pull requests are safe, because GitHub refuses an author's approval and require_last_push_approval is true. To limit approvals to maintainers, add a CODEOWNERS file that names the maintainers and set require_code_owner_review to true, or use the ruleset's required reviewers. Then fix the page's wording ('one approving review from a maintainer') and the Mermaid line 'Refused, an approval from a maintainer is required': the real reason for that refusal is that the agents authored the pull request. |
| .github/scripts/rulesets.py tests/ci/rulesets/helpers.py tests/ci/rulesets/test_rulesets_check.py | `_equal` compares only the top-level keys of the file, but it compares each `rules` entry in full. GitHub's copy of a pull_request rule holds parameters the file leaves out, such as `allowed_merge_methods` and `automatic_copilot_code_review_enabled`. A live ruleset that is otherwise correct would then show as 'different' every time: `check` would always exit 1 and `apply` would PUT on every run. Compare each rule's parameters by the keys of the file too, or write those parameters into the file. `allowed_merge_methods: ["merge"]` would also hold TKT-15's merge-commit-only rule. Add a stand-in case where GitHub returns extra parameters. |
| .github/rulesets/protected-branches.json docs/technical/delivery/ci-cd-and-stages.md | With `bypass_actors` empty, applying the ruleset makes every pull request that automerge.yml handles wait for a person's approving review, including the feature/tickets PR, the release to master and the way back to develop. That contradicts 'a release reaches master by itself' (TKT-26) unless the harness rules change. GitHub also refuses rulesets on a free private repository. Nothing in this ticket applies the ruleset by itself, so the person can choose between changing TKT-15/26/28, adding a bypass role for the maintainer, or keeping the ruleset unapplied. Record that choice on the page. |
| .github/rulesets/protected-branches.json | Contents:write lets the agents' token create `release/**` and `hotfix/**` branches. A push to those branches starts stage.yml (qa), which records a GitHub Deployment. Consider a second ruleset that restricts creating `release/**`, `hotfix/**` and `v*` tags to maintainers. |
| docs/technical/delivery/ci-cd-and-stages.md | The page says allowed-bots.json lists the intake App as 'a bot allowed to open issues'. The list does something else: it names the bots whose actions may start the Claude Code action's workflow (AC4). Reword the line, and say that T1.04's workflow is the one that reads it. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.02` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 19:42:46 |
| ⏱️ **Overall ticket time** (first start to last activity) | **50m17s** |
| 🤖 Time with agents working (sum of runs) | 23m43s |
| ⏸️ Time between runs (approvals, fixes) | 26m33s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **22.92M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 96k | 1.16M | 3.66M | **4.92M** |
| 🔵 sonnet | 0k | 229k | 1.62M | 11.44M | **13.29M** |
| 🟣 opus | 0k | 112k | 365k | 4.23M | **4.71M** |
| **All models** | 0k | 438k | 3.15M | 19.33M | **22.92M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:00:47 · ⏱️ 8m17s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:59 | 1m30s | 2 |
| Check | 18:54:00 | 18:54:04 | 0m04s | 1 |
| Plan | 18:54:06 | 18:59:38 | 5m31s | 1 |
| Write | 18:59:38 | 19:00:47 | 1m08s | 2 |

Tokens of this run: 0k · 176k · 810k · 6.20M · **7.18M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.02 | 🟢 haiku | 18:52:29 | 18:52:58 | 0m29s | 0k | 0k | 43k | 91k | **135k** |
| ✅ ticket-writer T1.02 | 🔵 sonnet | 18:53:01 | 18:53:59 | 0m58s | 0k | 36k | 311k | 2.30M | **2.65M** |
| ✅ check TICKET.md T1.02 | 🟢 haiku | 18:54:00 | 18:54:04 | 0m04s | 0k | 0k | 43k | 92k | **136k** |
| ✅ planner T1.02 | 🟣 opus | 18:54:06 | 18:59:38 | 5m31s | 0k | 85k | 191k | 3.06M | **3.34M** |
| ✅ scribe T1.02 | 🟢 haiku | 18:59:38 | 19:00:42 | 1m04s | 0k | 54k | 176k | 552k | **783k** |
| ✅ check PLAN.md T1.02 | 🟢 haiku | 19:00:42 | 19:00:47 | 0m04s | 0k | 0k | 43k | 92k | **136k** |

### 2. ticket-run · 2026-11-28 19:20:03 to 19:33:01 · ⏱️ 12m58s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:20:03 | 19:20:53 | 0m50s | 4 |
| Waves | 19:20:56 | 19:27:39 | 6m42s | 17 |
| Verify | 19:27:39 | 19:29:04 | 1m24s | 1 |
| Review | 19:29:05 | 19:31:29 | 2m23s | 1 |
| Finish | 19:31:29 | 19:33:01 | 1m32s | 4 |

Tokens of this run: 0k · 252k · 1.95M · 12.25M · **14.45M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.02 | 🟢 haiku | 19:20:03 | 19:20:14 | 0m11s | 0k | 4k | 93k | 206k | **304k** |
| ✅ plan check T1.02 | 🟢 haiku | 19:20:14 | 19:20:18 | 0m04s | 0k | 0k | 44k | 94k | **139k** |
| ✅ start rule T1.02 | 🟢 haiku | 19:20:21 | 19:20:40 | 0m19s | 0k | 0k | 46k | 91k | **139k** |
| ✅ integrator prepare T1.02 | 🔵 sonnet | 19:20:40 | 19:20:53 | 0m13s | 0k | 0k | 44k | 100k | **145k** |
| ✅ K01 test-writer | 🔵 sonnet | 19:20:56 | 19:22:15 | 1m18s | 0k | 13k | 63k | 763k | **840k** |
| ✅ K02 test-writer | 🔵 sonnet | 19:20:59 | 19:22:12 | 1m12s | 0k | 10k | 57k | 544k | **611k** |
| ✅ K03 test-writer | 🔵 sonnet | 19:21:02 | 19:22:03 | 1m00s | 0k | 11k | 60k | 524k | **596k** |
| ✅ K04 test-writer | 🔵 sonnet | 19:21:06 | 19:22:54 | 1m48s | 0k | 38k | 79k | 789k | **908k** |
| ✅ K05 test-writer | 🔵 sonnet | 19:21:10 | 19:23:07 | 1m56s | 0k | 32k | 92k | 881k | **1.01M** |
| ✅ integrator Waves | 🔵 sonnet | 19:23:07 | 19:23:23 | 0m15s | 0k | 0k | 48k | 197k | **246k** |
| ✅ K06 implementer | 🔵 sonnet | 19:23:25 | 19:23:56 | 0m30s | 0k | 4k | 54k | 535k | **594k** |
| ✅ K07 implementer | 🔵 sonnet | 19:23:26 | 19:24:01 | 0m34s | 0k | 4k | 55k | 428k | **488k** |
| ✅ K08 implementer | 🔵 sonnet | 19:23:28 | 19:23:54 | 0m25s | 0k | 2k | 48k | 259k | **310k** |
| ✅ K09 implementer | 🔵 sonnet | 19:23:30 | 19:24:47 | 1m16s | 0k | 10k | 80k | 870k | **961k** |
| ❌ K10 implementer | 🔵 sonnet | 19:23:32 | 19:25:10 | 1m37s | 0k | 28k | 95k | 820k | **943k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 19:25:12 | 19:25:32 | 0m20s | 0k | 2k | 50k | 259k | **312k** |
| ✅ integrator Waves | 🔵 sonnet | 19:25:33 | 19:25:43 | 0m10s | 0k | 0k | 50k | 248k | **299k** |
| ✅ K10 implementer | 🔵 sonnet | 19:25:45 | 19:26:17 | 0m31s | 0k | 2k | 58k | 436k | **497k** |
| ✅ integrator Waves | 🔵 sonnet | 19:26:18 | 19:26:42 | 0m24s | 0k | 0k | 49k | 199k | **250k** |
| ✅ K11 doc-writer | 🟢 haiku | 19:26:44 | 19:27:28 | 0m44s | 0k | 13k | 73k | 1.05M | **1.14M** |
| ✅ integrator Waves | 🔵 sonnet | 19:27:29 | 19:27:39 | 0m10s | 0k | 0k | 49k | 199k | **250k** |
| ✅ verifier round 1 | 🟢 haiku | 19:27:39 | 19:29:04 | 1m24s | 0k | 0k | 49k | 95k | **145k** |
| ✅ reviewer round 1 | 🟣 opus | 19:29:05 | 19:31:29 | 2m23s | 0k | 26k | 174k | 1.16M | **1.37M** |
| ✅ scribe T1.02 | 🟢 haiku | 19:31:29 | 19:31:56 | 0m27s | 0k | 12k | 108k | 403k | **524k** |
| ✅ explainer T1.02 | 🔵 sonnet | 19:31:29 | 19:32:52 | 1m22s | 0k | 26k | 181k | 973k | **1.18M** |
| ✅ docs check T1.02 1 | 🟢 haiku | 19:32:52 | 19:32:56 | 0m04s | 0k | 0k | 47k | 45k | **93k** |
| ✅ scribe T1.02 (timings) | 🟢 haiku | 19:32:56 | 19:33:01 | 0m04s | 0k | 0k | 88k | 57k | **146k** |

### 3. ticket-run · 2026-11-28 19:40:19 to 19:42:46 · ⏱️ 2m27s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:40:19 | 19:41:03 | 0m43s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:41:03 | 19:42:27 | 1m24s | 1 |
| Review | | | not run | 0 |
| Finish | 19:42:27 | 19:42:46 | 0m18s | 3 |

Tokens of this run: 0k · 9k · 390k · 892k · **1.29M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.02 | 🟢 haiku | 19:40:19 | 19:40:27 | 0m08s | 0k | 3k | 51k | 100k | **155k** |
| ✅ plan check T1.02 | 🟢 haiku | 19:40:28 | 19:40:31 | 0m03s | 0k | 0k | 47k | 93k | **141k** |
| ✅ start rule T1.02 | 🟢 haiku | 19:40:32 | 19:40:49 | 0m17s | 0k | 0k | 47k | 93k | **141k** |
| ✅ integrator prepare T1.02 | 🔵 sonnet | 19:40:49 | 19:41:03 | 0m13s | 0k | 0k | 46k | 102k | **148k** |
| ✅ verifier round 1 | 🟢 haiku | 19:41:03 | 19:42:27 | 1m24s | 0k | 0k | 47k | 98k | **146k** |
| ✅ scribe T1.02 | 🟢 haiku | 19:42:27 | 19:42:38 | 0m10s | 0k | 3k | 58k | 306k | **368k** |
| ✅ docs check T1.02 1 | 🟢 haiku | 19:42:39 | 19:42:44 | 0m04s | 0k | 0k | 47k | 93k | **141k** |
| 🔄 integrator finish T1.02 | 🔵 sonnet | 19:42:44 | 19:42:46 | 0m02s | 0k | 0k | 43k | 4k | **47k** |
<!-- /timings -->
