# T1.10: Worker worktrees and committed handoffs, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [E-F25-21](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)
- [DevOps](../../technical/operations/devops.md)
- [🔁 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📏 BR-F25-24 One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-25 A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-22 A contract gives each role its own files](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [🏗️ Development process](../../technical/delivery/development-process.md)
- [S-F25-31](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md)
- [S-F25-32](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md)
- [BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:03 | Plan written: 18 tasks, 4 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:16 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 22:10 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-11-28 22:10 | Integrate (Waves) | integrator | ✅ 8 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Wave 2: 1 blocking file(s) sent to their owners: tests/harness/worker_contract/test_worker_contract.py | workers | 🔁 |
| 2026-11-28 22:10 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-11-28 22:10 | Integrate (Waves) | integrator | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Wave 3: 4 of 4 tasks done | workers | ✅ |
| 2026-11-28 22:10 | Integrate (Waves) | integrator | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Wave 4: 3 of 3 tasks done | workers | ✅ |
| 2026-11-28 22:10 | Integrate (Waves) | integrator | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Verify 1 (5 not applicable) | verifier | ✅ passed |
| 2026-11-28 22:10 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 6 follow-ups |
| 2026-11-28 22:10 | Integrate (Review) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-28 22:10 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 1 follow-ups |
| 2026-11-28 22:10 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-28 22:12 | Push approved after the code review (owner's standing approval of every P1 push) | 👤 person | 🟢 |
| 2026-11-28 22:14 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 22:14 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| .claude/hooks/guard_ownership.py | The K13 decision says that once a marker is found, failures deny the write. In the code, the broad `except Exception` in main() wraps judge() too. So an unexpected error after a marker is found lets the write through. One example is a malformed `ownership` value that makes owner_of raise a TypeError. Fix: catch errors inside decide() only up to the point where a marker is found, and deny on any error after that. Or correct the decision text in IMPLEMENTATION.md. |
| .claude/scripts/team/worker_handoff.py | accepted() and check() trust the files in `.git/erp/<ID>/team/<role>/`: the stored handoff state and checks.json. A worker with Bash in the same shared git directory could write them by hand. accepted() should re-run find_problems on the latest handoff before it lists one. T1.13 should also never integrate on the stored state alone. Note that D567's one-commit verification (T1.14) re-runs the checks. |
| .claude/scripts/team/worker_checks.py | A run is recorded against HEAD even when the worktree has uncommitted changes, so its exit code may describe content that was never committed. Record whether the tree was dirty (`git status --porcelain`), and have the handoff check refuse a run made on a dirty tree. |
| .claude/scripts/team/worker_contract.py | refuse_unapproved calls T1.07's gate with no labels and the status 'Ready'. This skips the gate's own check of the ticket's approval label and status (assumption K10). When the CI wiring (T1.04/T1.05/T1.13) calls worker_worktrees.py start, it should pass the ticket's real labels and status, so that the contract's approval adds to the ticket's approval as BR-F25-23 says. |
| docs/technical/delivery/development-process.md | Four fixes. (1) The intro says 'TKT-1 to TKT-31', but TKT-32 now exists. (2) The new 'Agent team (CI mode)' section never names TKT-32, and instead mentions TKT-30, the efficiency report, which is unrelated. It should point to TKT-32. (3) The git-hooks row says only that no script pushes team branches. In fact gitflow.py's pre-push now refuses them, so the row should say so. (4) 'one role at a time in parallel' contradicts itself. Reword it as 'one worktree per role, in parallel'. |
| .claude/hooks/guard_ownership.py | The hook is registered for every Edit, Write, MultiEdit and NotebookEdit in every session. Before it finds out there is no marker, it imports worker_record (and through it ticket_tree) and runs up to two git subprocesses. Check the cheap things first, for example whether a marker file exists in git_dir, before loading the module, to keep the cost of local edits low. |
| .claude/scripts/team/worker_handoff.py tests/harness/worker_handoff_evidence/test_worker_handoff_files.py | The change list now ignores renames, but not copies. Git only finds copies when asked with `-C`, and the config cannot turn copy detection on for `diff`, so today a copy shows as an added file and its owner is checked. To make that a lasting guarantee, add a test where a commit copies a Frontend Engineer file into backend/ and runs with `diff.renames=copies` in the repository config. The handoff must still be refused only for the new file and Accepted when the new file is owned. This is optional hardening. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.10` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 22:14:54 |
| ⏱️ **Overall ticket time** (first start to last activity) | **3h22m24s** |
| 🤖 Time with agents working (sum of runs) | 35m10s |
| ⏸️ Time between runs (approvals, fixes) | 2h47m14s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **43.18M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 128k | 1.38M | 4.69M | **6.19M** |
| 🔵 sonnet | 0k | 419k | 2.63M | 21.31M | **24.35M** |
| 🟣 opus | 0k | 180k | 774k | 11.68M | **12.64M** |
| **All models** | 1k | 727k | 4.78M | 37.67M | **43.18M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:05:13 · ⏱️ 12m43s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:42 | 1m12s | 2 |
| Check | 18:53:42 | 18:54:02 | 0m19s | 3 |
| Plan | 18:54:02 | 19:03:30 | 9m28s | 1 |
| Write | 19:03:30 | 19:05:13 | 1m42s | 2 |

Tokens of this run: 0k · 259k · 1.28M · 10.75M · **12.29M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.10 | 🟢 haiku | 18:52:29 | 18:52:50 | 0m21s | 0k | 0k | 45k | 89k | **135k** |
| ✅ ticket-writer T1.10 | 🔵 sonnet | 18:52:51 | 18:53:42 | 0m51s | 0k | 30k | 369k | 1.65M | **2.05M** |
| ✅ check TICKET.md T1.10 | 🟢 haiku | 18:53:42 | 18:53:48 | 0m05s | 0k | 0k | 43k | 92k | **136k** |
| ✅ ticket-writer fix T1.10 | 🔵 sonnet | 18:53:50 | 18:53:58 | 0m08s | 0k | 2k | 59k | 196k | **258k** |
| ✅ check TICKET.md T1.10 | 🟢 haiku | 18:53:58 | 18:54:02 | 0m03s | 0k | 0k | 84k | 49k | **134k** |
| ✅ planner T1.10 | 🟣 opus | 18:54:02 | 19:03:30 | 9m28s | 0k | 142k | 404k | 7.23M | **7.78M** |
| ✅ scribe T1.10 | 🟢 haiku | 19:03:30 | 19:05:09 | 1m39s | 0k | 82k | 229k | 1.35M | **1.66M** |
| ✅ check PLAN.md T1.10 | 🟢 haiku | 19:05:10 | 19:05:13 | 0m03s | 0k | 0k | 45k | 90k | **136k** |

### 2. ticket-run · 2026-11-28 21:52:16 to 22:12:05 · ⏱️ 19m49s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:52:16 | 21:53:08 | 0m51s | 4 |
| Waves | 21:53:09 | 22:02:56 | 9m46s | 25 |
| Verify | 22:02:56 | 22:04:32 | 1m35s | 1 |
| Review | 22:04:33 | 22:10:35 | 6m02s | 5 |
| Finish | 22:10:35 | 22:12:05 | 1m30s | 4 |

Tokens of this run: 0k · 461k · 3.00M · 26.26M · **29.71M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.10 | 🟢 haiku | 21:52:16 | 21:52:29 | 0m13s | 0k | 6k | 60k | 237k | **303k** |
| ✅ plan check T1.10 | 🟢 haiku | 21:52:30 | 21:52:33 | 0m03s | 0k | 0k | 46k | 43k | **90k** |
| ✅ start rule T1.10 | 🟢 haiku | 21:52:33 | 21:52:51 | 0m17s | 0k | 0k | 43k | 46k | **90k** |
| ✅ integrator prepare T1.10 | 🔵 sonnet | 21:52:51 | 21:53:08 | 0m16s | 0k | 0k | 48k | 94k | **143k** |
| ✅ K01 test-writer | 🔵 sonnet | 21:53:09 | 21:54:14 | 1m04s | 0k | 16k | 73k | 719k | **810k** |
| ✅ K02 test-writer | 🔵 sonnet | 21:53:11 | 21:54:32 | 1m21s | 0k | 23k | 117k | 1.23M | **1.37M** |
| ✅ K03 test-writer | 🔵 sonnet | 21:53:12 | 21:54:49 | 1m37s | 0k | 28k | 101k | 1.17M | **1.30M** |
| ✅ K04 test-writer | 🔵 sonnet | 21:53:14 | 21:54:26 | 1m12s | 0k | 26k | 76k | 597k | **700k** |
| ✅ K05 test-writer | 🔵 sonnet | 21:53:15 | 21:54:28 | 1m12s | 0k | 22k | 71k | 1.05M | **1.14M** |
| ✅ K06 test-writer | 🔵 sonnet | 21:53:18 | 21:55:05 | 1m47s | 0k | 39k | 101k | 1.21M | **1.35M** |
| ✅ K07 test-writer | 🔵 sonnet | 21:53:19 | 21:55:12 | 1m52s | 0k | 40k | 89k | 1.08M | **1.21M** |
| ✅ K08 test-writer | 🔵 sonnet | 21:53:21 | 21:54:01 | 0m39s | 0k | 8k | 61k | 666k | **735k** |
| ✅ integrator Waves | 🔵 sonnet | 21:55:13 | 21:55:32 | 0m19s | 0k | 0k | 51k | 244k | **296k** |
| ✅ K09 implementer | 🔵 sonnet | 21:55:34 | 21:56:26 | 0m52s | 0k | 14k | 69k | 669k | **752k** |
| ❌ K10 implementer | 🔵 sonnet | 21:55:35 | 21:56:34 | 0m59s | 0k | 13k | 75k | 903k | **992k** |
| ✅ K11 implementer | 🔵 sonnet | 21:55:37 | 21:56:02 | 0m25s | 0k | 2k | 50k | 257k | **311k** |
| ✅ K02 test-writer (fix) | 🔵 sonnet | 21:56:37 | 21:57:01 | 0m23s | 0k | 3k | 65k | 573k | **642k** |
| ✅ integrator Waves | 🔵 sonnet | 21:57:04 | 21:57:14 | 0m10s | 0k | 0k | 51k | 208k | **260k** |
| ✅ K10 implementer | 🔵 sonnet | 21:57:16 | 21:58:06 | 0m49s | 0k | 10k | 79k | 687k | **777k** |
| ✅ integrator Waves | 🔵 sonnet | 21:58:07 | 21:58:21 | 0m13s | 0k | 1k | 96k | 159k | **257k** |
| ✅ K12 implementer | 🔵 sonnet | 21:58:23 | 21:59:45 | 1m22s | 0k | 18k | 91k | 989k | **1.10M** |
| ✅ K13 implementer | 🔵 sonnet | 21:58:24 | 21:59:27 | 1m02s | 0k | 15k | 81k | 677k | **774k** |
| ✅ K14 implementer | 🔵 sonnet | 21:58:26 | 21:59:17 | 0m51s | 0k | 13k | 77k | 859k | **950k** |
| ✅ K15 implementer | 🔵 sonnet | 21:58:28 | 22:00:27 | 1m59s | 0k | 30k | 110k | 1.23M | **1.37M** |
| ✅ integrator Waves | 🔵 sonnet | 22:00:30 | 22:00:44 | 0m14s | 0k | 0k | 52k | 209k | **262k** |
| ✅ K16 implementer | 🔵 sonnet | 22:00:46 | 22:01:06 | 0m19s | 0k | 1k | 48k | 213k | **264k** |
| ✅ K17 implementer | 🔵 sonnet | 22:00:48 | 22:02:41 | 1m53s | 0k | 24k | 91k | 2.17M | **2.29M** |
| ✅ K18 doc-writer | 🟢 haiku | 22:00:50 | 22:01:35 | 0m45s | 0k | 11k | 83k | 1.03M | **1.13M** |
| ✅ integrator Waves | 🔵 sonnet | 22:02:42 | 22:02:56 | 0m13s | 0k | 0k | 53k | 209k | **264k** |
| ✅ verifier round 1 | 🟢 haiku | 22:02:56 | 22:04:32 | 1m35s | 0k | 0k | 51k | 151k | **203k** |
| ✅ reviewer round 1 | 🟣 opus | 22:04:33 | 22:07:28 | 2m55s | 0k | 31k | 289k | 3.98M | **4.30M** |
| ✅ FIX-K15+K07 implementer (fix) | 🔵 sonnet | 22:07:29 | 22:07:58 | 0m28s | 0k | 3k | 56k | 337k | **396k** |
| ✅ integrator Review | 🔵 sonnet | 22:08:01 | 22:08:13 | 0m11s | 0k | 0k | 51k | 207k | **259k** |
| ✅ verifier after review 1 | 🟢 haiku | 22:08:14 | 22:09:56 | 1m42s | 0k | 0k | 2k | 148k | **151k** |
| ✅ reviewer round 2 | 🟣 opus | 22:09:57 | 22:10:35 | 0m38s | 0k | 6k | 80k | 470k | **558k** |
| ✅ scribe T1.10 | 🟢 haiku | 22:10:35 | 22:11:07 | 0m31s | 0k | 16k | 133k | 593k | **744k** |
| ✅ explainer T1.10 | 🔵 sonnet | 22:10:35 | 22:11:55 | 1m19s | 0k | 22k | 111k | 726k | **860k** |
| ✅ docs check T1.10 1 | 🟢 haiku | 22:11:55 | 22:12:00 | 0m04s | 0k | 0k | 47k | 99k | **146k** |
| ✅ scribe T1.10 (timings) | 🟢 haiku | 22:12:02 | 22:12:05 | 0m03s | 0k | 0k | 49k | 103k | **153k** |

### 3. ticket-run · 2026-11-28 22:12:17 to 22:14:54 · ⏱️ 2m37s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:12:17 | 22:13:01 | 0m44s | 4 |
| Waves | | | not run | 0 |
| Verify | 22:13:02 | 22:14:38 | 1m36s | 1 |
| Review | | | not run | 0 |
| Finish | 22:14:39 | 22:14:54 | 0m14s | 3 |

Tokens of this run: 0k · 7k · 501k · 671k · **1.18M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.10 | 🟢 haiku | 22:12:17 | 22:12:26 | 0m09s | 0k | 2k | 104k | 49k | **156k** |
| ✅ plan check T1.10 | 🟢 haiku | 22:12:26 | 22:12:30 | 0m03s | 0k | 0k | 49k | 96k | **146k** |
| ✅ start rule T1.10 | 🟢 haiku | 22:12:30 | 22:12:47 | 0m17s | 0k | 0k | 49k | 96k | **146k** |
| ✅ integrator prepare T1.10 | 🔵 sonnet | 22:12:48 | 22:13:01 | 0m13s | 0k | 0k | 47k | 105k | **154k** |
| ✅ verifier round 1 | 🟢 haiku | 22:13:02 | 22:14:38 | 1m36s | 0k | 0k | 49k | 101k | **151k** |
| ✅ scribe T1.10 | 🟢 haiku | 22:14:39 | 22:14:47 | 0m07s | 0k | 1k | 110k | 167k | **280k** |
| ✅ docs check T1.10 1 | 🟢 haiku | 22:14:47 | 22:14:50 | 0m03s | 0k | 0k | 46k | 49k | **96k** |
| 🔄 integrator finish T1.10 | 🔵 sonnet | 22:14:51 | 22:14:54 | 0m02s | 0k | 0k | 44k | 4k | **49k** |
<!-- /timings -->
