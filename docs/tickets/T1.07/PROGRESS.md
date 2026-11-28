# T1.07: Work contract and its approval, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-19](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)
- [UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)
- [UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md)
- [BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)
- [📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🔀 FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📜 D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:04 | Plan written: 14 tasks, 5 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:16 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 21:17 | Wave 1: 6 of 6 tasks done | workers | ✅ |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 6 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 2: 2 blocking file(s) sent to their owners: tests/harness/work_contract/check/test_contract_gaps.py, tests/harness/work_contract/build/helpers.py | workers | 🔁 |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 2: 4 of 4 tasks done | workers | ✅ |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 4: 1 blocking file(s) sent to their owners: tests/ci/work_contract/gh_world.py | workers | 🔁 |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 4: 2 of 2 tasks done | workers | ✅ |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 21:17 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Verify 1 (5 not applicable) | verifier | ❌ 4 failures |
| 2026-11-28 21:17 | Integrate (Verify) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Verify 2 (5 not applicable) | verifier | ❌ 4 failures |
| 2026-11-28 21:17 | Integrate (Verify) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 21:17 | Verify 3 | verifier | ❌ 3 failures |
| 2026-11-28 21:17 | Stopped: checks failing. Open failures: pytest on .claude/scripts/contracts/work_contract.py: tests/conventions/imports/test_import_groups.py::test_every_import_of_the_repository_is_under_its_own_group fails, ImportGroupScanner reports lines 32 and 35 as belonging under '# First-party imports'. The file is untracked and not part of T1.07's files, so it appears to be another running ticket's uncommitted work in the shared checkout (not environment). pytest on tests/ci/work_contract/test_contract_gate.py: same ImportGroupScanner assertion on .claude/scripts/contracts/work_contract.py, reported as an error (not environment). pytest on tests/harness/work_contract/lifecycle/test_contract_gate.py: collection error (import failure) and the same assertion on .claude/scripts/contracts/work_contract.py (not environment). | workflow | ❌ |
| 2026-11-28 21:17 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.07 continues it | workflow | ⚠️ |
| 2026-11-28 21:20 | Fix by the coordinator | main session | ✅ Two failures no fix round could reach, because each needed a file of another task: `.claude/scripts/contracts/work_contract.py` got its missing `# First-party imports` comment (lines 32 to 35), and `tests/ci/work_contract/test_contract_gate.py` was renamed `test_contract_github_gate.py`, since it had the same module name as `tests/harness/work_contract/lifecycle/test_contract_gate.py` and pytest could not collect both. The new path is recorded among T1.07's files and in its owner task of PLAN.md (a rename only, no behaviour changed). `tests/conventions/imports`, `tests/ci/work_contract` and `tests/harness/work_contract`: 222 passed. |
| 2026-11-28 21:30 | Verify 1 | verifier | ✅ passed |
| 2026-11-28 21:30 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 7 follow-ups |
| 2026-11-28 21:30 | Review 2 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-28 21:30 | Review 3 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-28 21:30 | Stopped: blocking review findings left after the fix rounds; the person decides. Open finding: `.github/workflows/agent.yml`, `.github/workflows/work-contract.yml`, `tests/ci/workflows/agent/test_agent_workflow.py`, `tests/ci/workflows/work_contract/test_work_contract_workflow.py` (TKT-6 / UC-F25-29 main flow, task K10): the Architect's `graph.json`, `ticket-terms.json` and `study-note.json` are never uploaded, so `propose` reads files no job produces. Fix: optional `artifact_name` and `artifact_paths` inputs and a SHA-pinned upload step in `agent.yml`, the three paths passed from the `architect` job, and tests tying each file `propose` reads to an upload and checking the optional upload step. Refreshed evidence files do not fix it. | reviewer | ❌ |
| 2026-11-28 21:30 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.07 continues it | workflow | ⚠️ |
| 2026-11-28 21:33 | Plan change approved by the person (TKT-11) | person, written by the main session | ✅ Task K15 added (implementer, after K06 and K10) for the blocking finding of review round 1: T1.04's reusable `agent.yml` uploads no artifact, so the architect's graph, terms and study note never reach `propose`. K15 adds two optional inputs and an upload step to `agent.yml` (no change for callers that pass neither), makes `work-contract.yml` pass them, and updates both workflows' tests. The fix needed T1.04's merged files, outside every task of this plan. `plan.py check` and `check_plan.py` pass. |
| 2026-11-28 21:37 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-28 21:37 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 21:37 | Verify 1 | verifier | ✅ passed |
| 2026-11-28 21:37 | Review 1 (full) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-11-28 21:37 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 Awaiting code review |
| 2026-11-28 21:40 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 21:40 | Verify 1 | verifier | ✅ passed |


## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .github/scripts/work_contract_github.py | `_status` reads the board column through `gh issue view --json projectItems` with the workflow's GITHUB_TOKEN. That token usually cannot read a Projects v2 board, so in operation every start and every approval may be refused as 'not in Ready'. This is the conservative choice, and the approved plan records it as an assumption. Record it as a follow-up for a token or App permission that can read the project, and make the refusal message say that the status could not be read, so it is not mistaken for 'the ticket is not Ready'. |
| .github/workflows/work-contract.yml | 1) After `/contract revise`, the only way to a new contract is to dispatch the workflow again. That builds a fresh version 1 with empty history and audit, and never uses `work_contract.py change`, so the version does not rise as E-F25-19 says. Rebuild from the latest posted contract through `change` instead. 2) `jq -s '.[0] * .[1]'` lets the Architect's ticket-terms.json override the fields that `start` read (`labels`, `id`, `status`). Swap the merge order so the start's fields win. Also derive `kind` from the issue's bug label (USER-REPORTED-BUG) instead of from the agent, so the test-first rule of AC4 does not depend on what the agent declares. |
| .github/workflows/work-contract.yml .claude/roles.json | The Architect role in .claude/roles.json has `writes: false` and the tools Read, Grep and Glob only, but the architect prompt asks it to write three files. agent.yml allows Write, so this works today, but the role record and the prompt contradict each other. Align them, for example with a narrowly scoped output-files exception on the Architect role, or by having the files written from the agent's structured output. |
| .github/scripts/work_contract_github.py | `/contract approve <version>` binds the approval to a version only. An App with Issues write can edit the bot's contract comment without changing the version, and the maintainer would then approve content they did not read. The gate stays safe, because it binds the digest the approval recorded. Consider `/contract approve <version> <digest12>` and refuse an approval whose digest does not match. |
| .github/scripts/work_contract_github.py | `_is_maintainer` calls `_gh`, which raises SystemExit when gh fails, for example a 404 or 403 on the permission endpoint for a non-collaborator. The decide job then ends without posting the 'decision refused' audit comment. Treat a failed permission lookup as 'not a maintainer', so the attempt is still refused and audited. |
| .claude/scripts/contracts/contract_lifecycle.py .claude/scripts/contracts/contract_build.py | `ContractTransitionRefused` is built at runtime in a fake `sys.modules` registry, because the tests load the file by path again at every call. `ContractRefused` in contract_build.py is a plain class. Load the modules once in the tests (through sys.path or importlib with a cached module) and define both exceptions as plain classes. |
| .github/workflows/work-contract.yml | The dispatch input `issue` is `type: string` and is interpolated into the architect prompt with `${{ inputs.issue }}`. Declare it `type: number`, or validate that it is digits only in `start`, so that only an issue number can reach the prompt. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.07` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 21:41:10 |
| ⏱️ **Overall ticket time** (first start to last activity) | **2h48m40s** |
| 🤖 Time with agents working (sum of runs) | 53m40s |
| ⏸️ Time between runs (approvals, fixes) | 1h54m59s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **50.04M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 163k | 1.87M | 5.84M | **7.88M** |
| 🔵 sonnet | 0k | 634k | 3.66M | 25.60M | **29.90M** |
| 🟣 opus | 0k | 214k | 1.03M | 11.01M | **12.26M** |
| **All models** | 1k | 1.01M | 6.57M | 42.46M | **50.04M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:04:42 · ⏱️ 12m12s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:52 | 1m23s | 2 |
| Check | 18:53:53 | 18:53:57 | 0m04s | 1 |
| Plan | 18:53:57 | 19:03:05 | 9m08s | 1 |
| Write | 19:03:06 | 19:04:42 | 1m35s | 2 |

Tokens of this run: 0k · 247k · 1.15M · 7.21M · **8.61M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.07 | 🟢 haiku | 18:52:29 | 18:52:57 | 0m28s | 0k | 0k | 83k | 48k | **132k** |
| ✅ ticket-writer T1.07 | 🔵 sonnet | 18:52:57 | 18:53:52 | 0m55s | 0k | 34k | 373k | 1.55M | **1.96M** |
| ✅ check TICKET.md T1.07 | 🟢 haiku | 18:53:53 | 18:53:57 | 0m04s | 0k | 0k | 84k | 48k | **133k** |
| ✅ planner T1.07 | 🟣 opus | 18:53:57 | 19:03:05 | 9m08s | 0k | 133k | 299k | 5.00M | **5.43M** |
| ✅ scribe T1.07 | 🟢 haiku | 19:03:06 | 19:04:38 | 1m32s | 0k | 76k | 188k | 551k | **816k** |
| ✅ check PLAN.md T1.07 | 🟢 haiku | 19:04:38 | 19:04:42 | 0m03s | 0k | 1k | 123k | 8k | **132k** |

### 2. ticket-run · 2026-11-28 20:57:04 to 21:17:25 · ⏱️ 20m21s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:57:04 | 20:57:54 | 0m50s | 4 |
| Waves | 20:57:55 | 21:10:34 | 12m39s | 28 |
| Verify | 21:10:35 | 21:17:09 | 6m33s | 13 |
| Review | | | not run | 0 |
| Finish | 21:17:09 | 21:17:25 | 0m15s | 1 |

Tokens of this run: 0k · 602k · 3.19M · 24.14M · **27.94M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.07 | 🟢 haiku | 20:57:04 | 20:57:17 | 0m13s | 0k | 6k | 55k | 241k | **304k** |
| ✅ plan check T1.07 | 🟢 haiku | 20:57:18 | 20:57:21 | 0m03s | 0k | 0k | 45k | 90k | **136k** |
| ✅ start rule T1.07 | 🟢 haiku | 20:57:21 | 20:57:39 | 0m17s | 0k | 0k | 45k | 90k | **136k** |
| ✅ integrator prepare T1.07 | 🔵 sonnet | 20:57:39 | 20:57:54 | 0m14s | 0k | 0k | 44k | 98k | **143k** |
| ✅ K01 test-writer | 🔵 sonnet | 20:57:55 | 20:59:32 | 1m36s | 0k | 47k | 104k | 837k | **988k** |
| ✅ K02 test-writer | 🔵 sonnet | 20:57:57 | 20:59:16 | 1m19s | 0k | 41k | 114k | 933k | **1.09M** |
| ✅ K03 test-writer | 🔵 sonnet | 20:57:58 | 21:00:16 | 2m17s | 0k | 79k | 157k | 1.35M | **1.59M** |
| ✅ K04 test-writer | 🔵 sonnet | 20:58:00 | 21:00:04 | 2m03s | 0k | 42k | 124k | 1.69M | **1.85M** |
| ✅ K05 test-writer | 🔵 sonnet | 20:58:01 | 21:00:53 | 2m51s | 0k | 98k | 180k | 1.26M | **1.53M** |
| ✅ K06 test-writer | 🔵 sonnet | 20:58:03 | 20:59:07 | 1m03s | 0k | 23k | 81k | 896k | **1.00M** |
| ✅ integrator Waves | 🔵 sonnet | 21:00:54 | 21:01:10 | 0m16s | 0k | 0k | 54k | 245k | **301k** |
| ❌ K07 implementer | 🔵 sonnet | 21:01:12 | 21:02:21 | 1m09s | 0k | 26k | 86k | 630k | **743k** |
| ❌ K08 implementer | 🔵 sonnet | 21:01:13 | 21:02:10 | 0m56s | 0k | 10k | 66k | 684k | **761k** |
| ✅ K09 implementer | 🔵 sonnet | 21:01:15 | 21:02:14 | 0m59s | 0k | 16k | 65k | 663k | **745k** |
| ❌ K10 implementer | 🔵 sonnet | 21:01:16 | 21:02:30 | 1m13s | 0k | 19k | 89k | 1.06M | **1.17M** |
| ✅ K01 test-writer (fix) | 🔵 sonnet | 21:02:32 | 21:02:51 | 0m19s | 0k | 2k | 53k | 301k | **357k** |
| ✅ K02 test-writer (fix) | 🔵 sonnet | 21:02:33 | 21:02:58 | 0m24s | 0k | 1k | 53k | 308k | **364k** |
| ✅ integrator Waves | 🔵 sonnet | 21:02:59 | 21:03:10 | 0m11s | 0k | 0k | 52k | 244k | **298k** |
| ✅ K07 implementer | 🔵 sonnet | 21:03:12 | 21:04:27 | 1m15s | 0k | 30k | 74k | 836k | **941k** |
| ✅ K08 implementer | 🔵 sonnet | 21:03:13 | 21:04:10 | 0m56s | 0k | 16k | 73k | 748k | **838k** |
| ✅ K10 implementer | 🔵 sonnet | 21:03:15 | 21:03:44 | 0m28s | 0k | 3k | 66k | 490k | **560k** |
| ✅ integrator Waves | 🔵 sonnet | 21:04:28 | 21:04:42 | 0m13s | 0k | 0k | 50k | 197k | **247k** |
| ✅ K11 implementer | 🔵 sonnet | 21:04:43 | 21:06:25 | 1m42s | 0k | 32k | 104k | 1.07M | **1.21M** |
| ✅ integrator Waves | 🔵 sonnet | 21:06:26 | 21:06:37 | 0m10s | 0k | 0k | 49k | 196k | **246k** |
| ✅ K12 implementer | 🔵 sonnet | 21:06:38 | 21:08:01 | 1m22s | 0k | 16k | 102k | 1.05M | **1.17M** |
| ❌ K13 implementer | 🔵 sonnet | 21:06:40 | 21:08:37 | 1m57s | 0k | 29k | 123k | 1.33M | **1.48M** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 21:08:39 | 21:08:54 | 0m14s | 0k | 1k | 47k | 148k | **197k** |
| ✅ integrator Waves | 🔵 sonnet | 21:08:54 | 21:09:08 | 0m13s | 0k | 0k | 49k | 196k | **246k** |
| ✅ K13 implementer | 🔵 sonnet | 21:09:09 | 21:09:33 | 0m23s | 0k | 2k | 53k | 354k | **410k** |
| ✅ integrator Waves | 🔵 sonnet | 21:09:34 | 21:09:45 | 0m11s | 0k | 0k | 48k | 195k | **245k** |
| ✅ K14 doc-writer | 🟢 haiku | 21:09:47 | 21:10:23 | 0m35s | 0k | 12k | 82k | 737k | **832k** |
| ✅ integrator Waves | 🔵 sonnet | 21:10:24 | 21:10:34 | 0m10s | 0k | 0k | 48k | 195k | **244k** |
| ✅ verifier round 1 | 🟢 haiku | 21:10:35 | 21:12:11 | 1m36s | 0k | 2k | 54k | 141k | **197k** |
| ✅ K11 implementer (fix) | 🔵 sonnet | 21:12:13 | 21:12:46 | 0m32s | 0k | 2k | 51k | 401k | **456k** |
| ❌ K13 implementer (fix) | 🔵 sonnet | 21:12:14 | 21:12:49 | 0m34s | 0k | 1k | 50k | 461k | **513k** |
| ❌ K05 test-writer (fix) | 🔵 sonnet | 21:12:16 | 21:12:50 | 0m34s | 0k | 3k | 58k | 576k | **638k** |
| ❌ K03 test-writer (fix) | 🔵 sonnet | 21:12:17 | 21:12:52 | 0m34s | 0k | 4k | 55k | 677k | **737k** |
| ✅ integrator Verify | 🔵 sonnet | 21:12:53 | 21:13:03 | 0m10s | 0k | 0k | 50k | 197k | **248k** |
| ✅ verifier round 2 | 🟢 haiku | 21:13:04 | 21:14:40 | 1m36s | 0k | 1k | 51k | 95k | **149k** |
| ❌ K12 implementer (fix) | 🔵 sonnet | 21:14:42 | 21:15:02 | 0m20s | 0k | 1k | 50k | 250k | **303k** |
| ✅ K13 implementer (fix) | 🔵 sonnet | 21:14:43 | 21:15:18 | 0m35s | 0k | 2k | 51k | 456k | **510k** |
| ❌ K05 test-writer (fix) | 🔵 sonnet | 21:14:45 | 21:15:18 | 0m33s | 0k | 3k | 53k | 458k | **515k** |
| ✅ K03 test-writer (fix) | 🔵 sonnet | 21:14:46 | 21:15:11 | 0m24s | 0k | 2k | 51k | 411k | **465k** |
| ✅ integrator Verify | 🔵 sonnet | 21:15:19 | 21:15:32 | 0m12s | 0k | 0k | 50k | 197k | **248k** |
| ✅ verifier round 3 | 🟢 haiku | 21:15:32 | 21:17:09 | 1m36s | 0k | 1k | 50k | 95k | **147k** |
| ✅ scribe T1.07 | 🟢 haiku | 21:17:09 | 21:17:25 | 0m15s | 0k | 5k | 59k | 351k | **416k** |

### 3. ticket-run · 2026-11-28 21:19:33 to 21:30:31 · ⏱️ 10m58s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:19:33 | 21:20:23 | 0m50s | 4 |
| Waves | | | not run | 0 |
| Verify | 21:20:23 | 21:21:58 | 1m34s | 1 |
| Review | 21:21:59 | 21:30:09 | 8m10s | 7 |
| Finish | 21:30:09 | 21:30:31 | 0m21s | 1 |

Tokens of this run: 0k · 71k · 920k · 4.88M · **5.87M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.07 | 🟢 haiku | 21:19:33 | 21:19:45 | 0m12s | 0k | 5k | 61k | 237k | **304k** |
| ✅ plan check T1.07 | 🟢 haiku | 21:19:45 | 21:19:48 | 0m03s | 0k | 0k | 46k | 43k | **90k** |
| ✅ start rule T1.07 | 🟢 haiku | 21:19:49 | 21:20:09 | 0m19s | 0k | 0k | 46k | 90k | **137k** |
| ✅ integrator prepare T1.07 | 🔵 sonnet | 21:20:09 | 21:20:23 | 0m13s | 0k | 0k | 45k | 99k | **145k** |
| ✅ verifier round 1 | 🟢 haiku | 21:20:23 | 21:21:58 | 1m34s | 0k | 0k | 5k | 136k | **142k** |
| ✅ reviewer round 1 | 🟣 opus | 21:21:59 | 21:25:27 | 3m27s | 0k | 40k | 308k | 2.64M | **2.99M** |
| ❌ FIX-K10+K06 implementer (fix) | 🔵 sonnet | 21:25:28 | 21:25:49 | 0m21s | 0k | 2k | 57k | 214k | **275k** |
| ✅ verifier after review 1 | 🟢 haiku | 21:25:50 | 21:27:22 | 1m31s | 0k | 0k | 46k | 95k | **142k** |
| ✅ reviewer round 2 | 🟣 opus | 21:27:22 | 21:27:53 | 0m30s | 0k | 5k | 84k | 382k | **472k** |
| ❌ FIX-K10+K06 implementer (fix) | 🔵 sonnet | 21:27:54 | 21:28:13 | 0m18s | 0k | 2k | 53k | 160k | **216k** |
| ✅ verifier after review 2 | 🟢 haiku | 21:28:13 | 21:29:45 | 1m31s | 0k | 0k | 2k | 91k | **94k** |
| ✅ reviewer round 3 | 🟣 opus | 21:29:45 | 21:30:09 | 0m24s | 0k | 2k | 55k | 297k | **355k** |
| ✅ scribe T1.07 | 🟢 haiku | 21:30:09 | 21:30:31 | 0m21s | 0k | 9k | 108k | 388k | **506k** |

### 4. ticket-run · 2026-11-28 21:30:52 to 21:38:10 · ⏱️ 7m17s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:30:52 | 21:31:42 | 0m49s | 4 |
| Waves | 21:31:44 | 21:32:52 | 1m08s | 2 |
| Verify | 21:32:53 | 21:34:29 | 1m36s | 1 |
| Review | 21:34:30 | 21:37:07 | 2m36s | 1 |
| Finish | 21:37:07 | 21:38:10 | 1m02s | 4 |

Tokens of this run: 0k · 79k · 1.01M · 5.02M · **6.11M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.07 | 🟢 haiku | 21:30:52 | 21:31:05 | 0m12s | 0k | 6k | 56k | 242k | **305k** |
| ✅ plan check T1.07 | 🟢 haiku | 21:31:06 | 21:31:09 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ start rule T1.07 | 🟢 haiku | 21:31:09 | 21:31:27 | 0m17s | 0k | 0k | 43k | 46k | **90k** |
| ✅ integrator prepare T1.07 | 🔵 sonnet | 21:31:28 | 21:31:42 | 0m14s | 0k | 0k | 45k | 99k | **145k** |
| ✅ K15 implementer | 🔵 sonnet | 21:31:44 | 21:32:40 | 0m56s | 0k | 4k | 62k | 381k | **449k** |
| ✅ integrator Waves | 🔵 sonnet | 21:32:41 | 21:32:52 | 0m11s | 0k | 0k | 48k | 195k | **245k** |
| ✅ verifier round 1 | 🟢 haiku | 21:32:53 | 21:34:29 | 1m36s | 0k | 0k | 44k | 97k | **142k** |
| ✅ reviewer round 1 | 🟣 opus | 21:34:30 | 21:37:07 | 2m36s | 0k | 32k | 284k | 2.70M | **3.01M** |
| ✅ scribe T1.07 | 🟢 haiku | 21:37:07 | 21:37:44 | 0m36s | 0k | 16k | 144k | 573k | **734k** |
| ✅ explainer T1.07 | 🔵 sonnet | 21:37:07 | 21:38:01 | 0m53s | 0k | 16k | 142k | 495k | **654k** |
| ✅ docs check T1.07 1 | 🟢 haiku | 21:38:01 | 21:38:05 | 0m03s | 0k | 0k | 46k | 43k | **90k** |
| ✅ scribe T1.07 (timings) | 🟢 haiku | 21:38:05 | 21:38:10 | 0m04s | 0k | 0k | 46k | 97k | **144k** |

### 5. ticket-run · 2026-11-28 21:38:18 to 21:41:10 · ⏱️ 2m51s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:38:18 | 21:39:08 | 0m49s | 4 |
| Waves | | | not run | 0 |
| Verify | 21:39:08 | 21:40:46 | 1m38s | 1 |
| Review | | | not run | 0 |
| Finish | 21:40:46 | 21:41:10 | 0m23s | 3 |

Tokens of this run: 0k · 10k · 293k · 1.21M · **1.52M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.07 | 🟢 haiku | 21:38:18 | 21:38:31 | 0m12s | 0k | 5k | 58k | 192k | **257k** |
| ✅ plan check T1.07 | 🟢 haiku | 21:38:31 | 21:38:35 | 0m03s | 0k | 0k | 46k | 90k | **137k** |
| ✅ start rule T1.07 | 🟢 haiku | 21:38:35 | 21:38:53 | 0m17s | 0k | 0k | 46k | 90k | **137k** |
| ✅ integrator prepare T1.07 | 🔵 sonnet | 21:38:53 | 21:39:08 | 0m14s | 0k | 0k | 45k | 99k | **145k** |
| ✅ verifier round 1 | 🟢 haiku | 21:39:08 | 21:40:46 | 1m38s | 0k | 0k | 2k | 139k | **142k** |
| ✅ scribe T1.07 | 🟢 haiku | 21:40:46 | 21:41:02 | 0m15s | 0k | 2k | 52k | 457k | **513k** |
| ✅ docs check T1.07 1 | 🟢 haiku | 21:41:02 | 21:41:07 | 0m04s | 0k | 0k | 0k | 136k | **137k** |
| 🔄 integrator finish T1.07 | 🔵 sonnet | 21:41:08 | 21:41:10 | 0m01s | 0k | 0k | 41k | 4k | **46k** |
<!-- /timings -->
