# T1.21: Bug reproduction and root cause: progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-07](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)
- [UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [S-F25-08 Reproduce](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-08-reproduce.md)
- [S-F25-09 Root cause](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-09-root-cause.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:02 | Plan written: 9 tasks, 3 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:40 | Plan paths brought to today's tree (moved .github/scripts and erp_ci classes in the TKT-33 shape, erp_models platform_config, skills check_ticket path) | 👤 person | 🟢 |
| 2026-12-02 09:32 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-02 09:32 | Wave 1: 4 of 4 tasks done | workers | ✅ |
| 2026-12-02 09:32 | Wave 2: 4 of 4 tasks done | workers | ✅ |
| 2026-12-02 09:32 | Wave 3: .github/workflows/agent.yml blocks K08 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-02 09:32 | Wave 3: 0 of 1 tasks done | workers | ❌ |
| 2026-12-02 09:32 | Stopped in wave 3: K08 not done | workflow | ❌ |
| 2026-12-02 09:32 | Plan change: K08 also owns .github/workflows/agent.yml and its test (optional extra_claude_args and result_schema inputs, masked-copy MCP from caller inputs and secrets) | 👤 person | 🟢 |
| 2026-12-02 09:41 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-02 09:41 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-12-02 09:41 | Verify 1 | verifier | ❌ 1 failures |
| 2026-12-02 09:41 | Stopped: checks failing. Open: pytest tests: @pytest.mark.parametrize("folder", [".claude/ci/agents", ".github/agents"]) def test_no_second_set_of_agents_exists(self, folder: str) -> None: > assert not (repo_root() / folder).exists() E AssertionError: assert not True E + where True = exists() E | workflow | ❌ |
| 2026-12-02 09:41 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.21 continues it | workflow | ⚠️ |
| 2026-12-02 09:43 | Plan change: new K10 moves the bug prompts, schemas and MCP config from .github/agents/bugs/ to .github/prompts/bugs/ (harness forbids .github/agents) | 👤 person | 🟢 |
| 2026-12-02 09:54 | Assumption (interim): until hosted companies exist, the masked-copy run (MASKED_COPY_RUN) and company (MASKED_COPY_COMPANY) are fixed settings bound to the seeded laptop company, not resolved per issue; T1.20's server resolves no company, so the bug job gives the reproduce agent the company in its prompt, and PLAN.md's assumption that the server resolves it is corrected | worker | 🟡 Assumed |
| 2026-12-02 10:02 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-02 10:02 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-12-02 10:02 | Verify 1 | verifier | ✅ passed |
| 2026-12-02 10:02 | Review 1 (full) | reviewer | ⚠️ 2 blocking, 4 follow-ups |
| 2026-12-02 10:02 | Integrate (Review) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-12-02 10:02 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-12-02 10:02 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-02 10:04 | Push approved (P1 standing approval); redundancy check passed: .github/agents gone, prompts in .github/prompts/bugs, no stale path | 👤 person | 🟢 |
| 2026-12-02 10:15 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-02 10:15 | Verify 1 | verifier | ✅ passed |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.21` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 10:15:22 |
| ⏱️ **Overall ticket time** (first start to last activity) | **87h22m52s** |
| 🤖 Time with agents working (sum of runs) | 56m05s |
| ⏸️ Time between runs (approvals, fixes) | 86h26m47s |
| 🔁 Workflow runs | 6 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **13.67M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 27k · 60k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 53k | 1.07M | 1.61M | **2.73M** |
| 🔵 sonnet | 0k | 130k | 822k | 5.50M | **6.46M** |
| 🟣 opus | 0k | 58k | 284k | 4.14M | **4.48M** |
| **All models** | 0k | 242k | 2.17M | 11.25M | **13.67M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 18:54:20 · ⏱️ 1m51s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:59 | 1m30s | 2 |
| Check | 18:53:59 | 18:54:20 | 0m20s | 3 |
| Plan | | | not run | 0 |
| Write | | | not run | 0 |

Tokens of this run: 0k · 13k · 258k · 1.03M · **1.30M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.21 | 🟢 haiku | 18:52:29 | 18:52:51 | 0m22s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.21 | 🔵 sonnet | 18:52:51 | 18:53:59 | 1m07s | 0k | 10k | 80k | 738k | **829k** |
| ✅ check TICKET.md T1.21 | 🟢 haiku | 18:53:59 | 18:54:05 | 0m05s | 0k | 0k | 44k | 92k | **137k** |
| ✅ ticket-writer fix T1.21 | 🔵 sonnet | 18:54:07 | 18:54:16 | 0m09s | 0k | 1k | 47k | 104k | **153k** |
| ✅ check TICKET.md T1.21 | 🟢 haiku | 18:54:16 | 18:54:20 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-plan · 2026-11-28 18:55:12 to 19:02:44 · ⏱️ 7m32s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:55:12 | 18:55:37 | 0m25s | 2 |
| Check | 18:55:37 | 18:55:41 | 0m03s | 1 |
| Plan | 18:55:41 | 19:01:38 | 5m56s | 1 |
| Write | 19:01:38 | 19:02:44 | 1m06s | 2 |

Tokens of this run: 0k · 55k · 390k · 3.09M · **3.54M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.21 | 🟢 haiku | 18:55:12 | 18:55:28 | 0m16s | 0k | 0k | 43k | 46k | **90k** |
| ✅ ticket-writer T1.21 | 🔵 sonnet | 18:55:28 | 18:55:37 | 0m09s | 0k | 1k | 47k | 100k | **150k** |
| ✅ check TICKET.md T1.21 | 🟢 haiku | 18:55:37 | 18:55:41 | 0m03s | 0k | 0k | 43k | 46k | **89k** |
| ✅ planner T1.21 | 🟣 opus | 18:55:41 | 19:01:38 | 5m56s | 0k | 36k | 136k | 2.60M | **2.77M** |
| ✅ scribe T1.21 | 🟢 haiku | 19:01:38 | 19:02:40 | 1m01s | 0k | 17k | 75k | 208k | **301k** |
| ✅ check PLAN.md T1.21 | 🟢 haiku | 19:02:40 | 19:02:44 | 0m04s | 0k | 0k | 43k | 92k | **136k** |

### 3. ticket-run · 2026-12-02 09:26:10 to 09:32:20 · ⏱️ 6m10s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 09:26:10 | 09:26:39 | 0m29s | 1 |
| Waves | 09:26:41 | 09:32:20 | 5m39s | 12 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 92k · 519k · 3.19M · **3.80M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.21 | 🟢 haiku | 09:26:10 | 09:26:39 | 0m29s | 0k | 3k | 28k | 29k | **61k** |
| ✅ K01 test-writer | 🔵 sonnet | 09:26:41 | 09:28:06 | 1m24s | 0k | 13k | 57k | 508k | **579k** |
| ✅ K02 test-writer | 🔵 sonnet | 09:26:42 | 09:27:40 | 0m57s | 0k | 6k | 34k | 287k | **329k** |
| ✅ K03 test-writer | 🔵 sonnet | 09:26:45 | 09:27:54 | 1m09s | 0k | 10k | 39k | 299k | **349k** |
| ✅ K04 test-writer | 🔵 sonnet | 09:26:47 | 09:27:47 | 1m00s | 0k | 8k | 38k | 228k | **275k** |
| ✅ integrate Waves | 🟢 haiku | 09:28:08 | 09:28:23 | 0m15s | 0k | 0k | 25k | 28k | **53k** |
| ✅ K05 implementer | 🔵 sonnet | 09:28:26 | 09:30:22 | 1m56s | 0k | 15k | 56k | 466k | **538k** |
| ✅ K06 implementer | 🔵 sonnet | 09:28:28 | 09:30:10 | 1m42s | 0k | 13k | 50k | 434k | **498k** |
| ✅ K07 implementer | 🔵 sonnet | 09:28:29 | 09:29:30 | 1m00s | 0k | 6k | 38k | 266k | **311k** |
| ✅ K09 doc-writer | 🟢 haiku | 09:28:32 | 09:29:08 | 0m36s | 0k | 4k | 48k | 281k | **335k** |
| ✅ integrate Waves | 🟢 haiku | 09:30:51 | 09:31:03 | 0m11s | 0k | 0k | 25k | 28k | **54k** |
| ❌ K08 implementer | 🔵 sonnet | 09:31:04 | 09:32:13 | 1m08s | 0k | 7k | 50k | 303k | **361k** |
| ✅ events T1.21 | 🟢 haiku | 09:32:14 | 09:32:20 | 0m06s | 0k | 1k | 26k | 28k | **56k** |

### 4. ticket-run · 2026-12-02 09:32:57 to 09:41:54 · ⏱️ 8m57s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 09:32:57 | 09:33:27 | 0m29s | 1 |
| Waves | 09:33:28 | 09:35:23 | 1m54s | 2 |
| Verify | 09:35:23 | 09:41:47 | 6m23s | 1 |
| Review | | | not run | 0 |
| Finish | 09:41:47 | 09:41:54 | 0m07s | 1 |

Tokens of this run: 0k · 18k · 196k · 521k · **736k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.21 | 🟢 haiku | 09:32:57 | 09:33:27 | 0m29s | 0k | 3k | 28k | 29k | **61k** |
| ✅ K08 implementer | 🔵 sonnet | 09:33:28 | 09:35:09 | 1m40s | 0k | 12k | 61k | 400k | **474k** |
| ✅ integrate Waves | 🟢 haiku | 09:35:13 | 09:35:23 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier round 1 | 🟢 haiku | 09:35:23 | 09:41:47 | 6m23s | 0k | 0k | 51k | 37k | **89k** |
| ✅ events T1.21 | 🟢 haiku | 09:41:47 | 09:41:54 | 0m07s | 0k | 1k | 29k | 26k | **56k** |

### 5. ticket-run · 2026-12-02 09:43:33 to 10:04:38 · ⏱️ 21m05s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 09:43:33 | 09:44:02 | 0m29s | 1 |
| Waves | 09:44:03 | 09:44:45 | 0m41s | 2 |
| Verify | 09:44:45 | 09:51:12 | 6m26s | 1 |
| Review | 09:51:12 | 10:02:45 | 11m32s | 6 |
| Finish | 10:02:46 | 10:04:38 | 1m52s | 5 |

Tokens of this run: 0k · 57k · 648k · 3.30M · **4.00M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.21 | 🟢 haiku | 09:43:33 | 09:44:02 | 0m29s | 0k | 3k | 29k | 29k | **62k** |
| ✅ K10 implementer | 🔵 sonnet | 09:44:03 | 09:44:31 | 0m28s | 0k | 1k | 30k | 159k | **191k** |
| ✅ integrate Waves | 🟢 haiku | 09:44:35 | 09:44:45 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier round 1 | 🟢 haiku | 09:44:45 | 09:51:12 | 6m26s | 0k | 0k | 55k | 32k | **88k** |
| ✅ reviewer round 1 | 🟣 opus | 09:51:12 | 09:53:34 | 2m21s | 0k | 14k | 90k | 1.04M | **1.15M** |
| ✅ FIX-K04+K06 test-writer (fix) | 🔵 sonnet | 09:53:36 | 09:54:16 | 0m40s | 0k | 3k | 40k | 268k | **312k** |
| ✅ FIX-K08+K10+K01+K02+K09+K07 implementer (fix) | 🔵 sonnet | 09:53:38 | 09:54:45 | 1m07s | 0k | 4k | 45k | 386k | **436k** |
| ✅ integrate Review | 🟢 haiku | 09:54:45 | 09:54:55 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ verifier after review 1 | 🟢 haiku | 09:54:55 | 10:01:31 | 6m36s | 0k | 0k | 51k | 37k | **89k** |
| ✅ reviewer round 2 | 🟣 opus | 10:01:32 | 10:02:45 | 1m12s | 0k | 7k | 56k | 501k | **566k** |
| ✅ events T1.21 | 🟢 haiku | 10:02:46 | 10:02:52 | 0m06s | 0k | 1k | 26k | 28k | **56k** |
| ✅ scribe T1.21 | 🟢 haiku | 10:02:52 | 10:03:18 | 0m26s | 0k | 5k | 44k | 148k | **198k** |
| ✅ explainer T1.21 | 🔵 sonnet | 10:02:52 | 10:04:27 | 1m35s | 0k | 13k | 75k | 548k | **637k** |
| ✅ docs check T1.21 1 | 🟢 haiku | 10:04:27 | 10:04:32 | 0m05s | 0k | 0k | 25k | 28k | **54k** |
| ✅ timings T1.21 | 🟢 haiku | 10:04:33 | 10:04:38 | 0m05s | 0k | 0k | 25k | 28k | **54k** |

### 6. ticket-run · 2026-12-02 10:04:54 to 10:15:22 · ⏱️ 10m27s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 10:04:54 | 10:05:21 | 0m26s | 1 |
| Waves | | | not run | 0 |
| Verify | 10:05:21 | 10:15:05 | 9m43s | 1 |
| Review | | | not run | 0 |
| Finish | 10:15:06 | 10:15:22 | 0m16s | 3 |

Tokens of this run: 0k · 5k · 160k · 123k · **289k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.21 | 🟢 haiku | 10:04:54 | 10:05:21 | 0m26s | 0k | 3k | 29k | 29k | **62k** |
| ✅ verifier round 1 | 🟢 haiku | 10:05:21 | 10:15:05 | 9m43s | 0k | 0k | 51k | 37k | **89k** |
| ✅ events T1.21 | 🟢 haiku | 10:15:06 | 10:15:12 | 0m06s | 0k | 0k | 25k | 28k | **54k** |
| ✅ docs check T1.21 1 | 🟢 haiku | 10:15:13 | 10:15:19 | 0m05s | 0k | 0k | 25k | 28k | **54k** |
| 🔄 integrator finish T1.21 | 🔵 sonnet | 10:15:19 | 10:15:22 | 0m02s | 0k | 0k | 28k | 0k | **28k** |
<!-- /timings -->

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| docs/technical/operations/devops.md | Move the bug.yml sentence after the fallback sentence, or into its own paragraph. |
| .github/scripts/erp_ci/bugs/reproduction_record/reproduction_record.py | Log the refusal at ERROR in `_refuse`, with the sentence only. |
| .github/scripts/erp_ci/bugs/bug_comment/bug_comment.py | Escape `@` and Markdown in steps and explanations, or wrap them in code spans. Use a fence that survives backticks for the evidence. |
| .github/workflows/bug.yml | Consider posting a short comment for the maintainer when the reproduce job gives no result. |
| docs/tickets/T1.21/PLAN.md docs/tickets/T1.21/PROGRESS.md | Either have the person approve correcting PLAN.md line 42 to say that the company is the fixed `MASKED_COPY_COMPANY` setting given in the prompt, or reword the PROGRESS row to say that the plan assumption is superseded by this interim assumption. The explainer should carry this into IMPLEMENTATION.md. Owner K10. |
| .github/workflows/bug.yml tests/ci/workflows/bugs/test_bug_workflow.py | In the `prompts` step, fail with a clear error when `MASKED_COPY_COMPANY` (and `MASKED_COPY_RUN`) is empty. Add a test in test_bug_workflow.py that the step refuses an empty company. Owner K07. |
| tests/ci/bug_comment/test_bug_comment.py | Optionally move the full-flow test to a shared folder (for example `tests/ci/bugs/`), or import `COMMIT` from the same helpers module that writes the record, so that the two constants cannot drift apart. Owner K04. |
