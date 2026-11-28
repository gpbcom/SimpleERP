# T0.02: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Repository layout](../../technical/architecture/repository-layout.md)
- [D407](../../specs/06-decisions/technical/d407-front-end.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:13 | Plan written: 13 tasks, 3 waves | ⏳ planner | ⏳ Awaiting approval |
| 2026-11-27 18:27 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 19:17 | Wave 1: 7 of 7 tasks done | workers | ✅ |
| 2026-11-27 19:17 | Integrate (Waves) | integrator | ✅ 7 integrated, 1 blocked, not committed |
| 2026-11-27 19:17 | Wave 2: 2 of 2 tasks done | workers | ✅ |
| 2026-11-27 19:17 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 19:17 | Wave 3: 4 of 4 tasks done | workers | ✅ |
| 2026-11-27 19:17 | Integrate (Waves) | integrator | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-27 19:17 | Verify 1 (2 not applicable) | verifier | ❌ 1 failures |
| 2026-11-27 19:17 | Stopped: checks failing: pytest in tests/ci/detect_changes/test_repository_layout.py, test_a_change_to_the_shared_front_end_packages_selects_every_front_end: the change matrix selects frontend/packages/config as a front end, expected only frontend/backoffice and frontend/mobile (1 failed, 1049 passed) | verifier | ❌ |
| 2026-11-27 19:17 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.02 continues it | run | ⚠️ |
| 2026-11-27 19:21 | Waits for T0.08: the failing test is T0.01's `tests/ci/detect_changes/test_repository_layout.py`, which hard-codes the front ends; T0.08's K11 owns its fix (plan change of 19:19), and T0.02 runs again once T0.08 is committed | coordinator | ⏸️ |
| 2026-11-27 19:44 | Verify 1 | verifier | ✅ passed |
| 2026-11-27 19:44 | Review 1 (full) | reviewer | ✅ 0 blocking, 4 follow-ups |
| 2026-11-27 19:44 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 19:46 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 19:46 | Verify 1 (2 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `tests/conventions/scanner/test_new_packages.py`, `tests/conventions/scanner/test_plugin_and_sdk_imports.py`, `tests/conventions/scanner/test_shared_library_imports.py`, `tests/conventions/scanner/test_shared_models_imports.py` | The same `write()` helper and almost the same clean service tree are copied into four test files. Move them to one shared helpers module, for example `tests/conventions/scanner/helpers.py`, and import it by its full path. Add the missing module docstring to `test_shared_models_imports.py` so it matches the other three files. Owner: the test-writer task of the convention tests. |
| `frontend/packages/config/eslint.base.js` | The first entry, `{ files: [...] }`, holds nothing but a file pattern and repeats the pattern of the next entry. `globals.es2021` also sits beside `ecmaVersion` 2022. Remove the redundant entry and line up the globals with the ECMAScript version. Owner: the frontend config task. |
| `frontend/backoffice/package.json`, `frontend/mobile/package.json` | The existing back-office and mobile front ends do not yet depend on `@simpleerp/config` or extend it. When they get their first sources, add the workspace devDependency, an `eslint.config.js` and a `tsconfig.json` that extend the shared settings, as the package README describes. |
| `pnpm-lock.yaml` | The root lockfile is changed by this ticket, and another open ticket adds `frontend/packages/tokens` to the same pnpm workspace. The root lockfile belongs to no area, so the area lock does not keep the two tickets apart. Whichever ticket finishes second must regenerate the lockfile. Consider making the root lockfiles an area in the harness. |


<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.02` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-27 19:47:23 |
| ⏱️ **Overall ticket time** (first start to last activity) | **1h40m17s** |
| 🤖 Time with agents working (sum of runs) | 20m22s |
| ⏸️ Time between runs (approvals, fixes) | 1h19m55s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **10.27M** |
| 📦 Context of a step's first call (smallest · median · largest) | 34k · 37k · 51k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 45k | 753k | 2.25M | **3.05M** |
| 🔵 sonnet | 0k | 57k | 811k | 4.64M | **5.51M** |
| 🟣 opus | 0k | 41k | 159k | 1.52M | **1.72M** |
| **All models** | 0k | 144k | 1.72M | 8.40M | **10.27M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:14:03 · ⏱️ 6m57s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:41 | 0m35s | 2 |
| Check | 18:07:41 | 18:07:45 | 0m03s | 1 |
| Plan | 18:07:45 | 18:13:01 | 5m15s | 1 |
| Write | 18:13:01 | 18:14:03 | 1m01s | 2 |

Tokens of this run: 0k · 54k · 306k · 1.69M · **2.05M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.02 | 🟢 haiku | 18:07:05 | 18:07:12 | 0m06s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer T0.02 | 🔵 sonnet | 18:07:12 | 18:07:41 | 0m28s | 0k | 4k | 49k | 284k | **338k** |
| ✅ check TICKET.md T0.02 | 🟢 haiku | 18:07:41 | 18:07:45 | 0m03s | 0k | 0k | 35k | 38k | **73k** |
| ✅ planner T0.02 | 🟣 opus | 18:07:45 | 18:13:01 | 5m15s | 0k | 33k | 82k | 1.11M | **1.22M** |
| ✅ scribe T0.02 | 🟢 haiku | 18:13:01 | 18:13:59 | 0m58s | 0k | 16k | 68k | 181k | **265k** |
| ✅ check PLAN.md T0.02 | 🟢 haiku | 18:13:59 | 18:14:03 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-27 19:10:06 to 19:17:27 · ⏱️ 7m20s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:10:06 | 19:10:47 | 0m40s | 4 |
| Waves | 19:10:51 | 19:16:14 | 5m23s | 16 |
| Verify | 19:16:14 | 19:17:15 | 1m00s | 1 |
| Review | | | not run | 0 |
| Finish | 19:17:15 | 19:17:27 | 0m11s | 1 |

Tokens of this run: 0k · 56k · 887k · 4.74M · **5.68M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.02 | 🟢 haiku | 19:10:06 | 19:10:18 | 0m12s | 0k | 2k | 37k | 81k | **121k** |
| ✅ plan check T0.02 | 🟢 haiku | 19:10:20 | 19:10:23 | 0m03s | 0k | 0k | 34k | 37k | **71k** |
| ✅ start rule T0.02 | 🟢 haiku | 19:10:24 | 19:10:29 | 0m04s | 0k | 0k | 34k | 37k | **71k** |
| ✅ integrator prepare T0.02 | 🔵 sonnet | 19:10:29 | 19:10:47 | 0m17s | 0k | 0k | 34k | 80k | **115k** |
| ✅ K01 test-writer | 🔵 sonnet | 19:10:51 | 19:11:36 | 0m45s | 0k | 3k | 42k | 264k | **309k** |
| ✅ K02 test-writer | 🔵 sonnet | 19:10:56 | 19:11:52 | 0m56s | 0k | 4k | 42k | 310k | **356k** |
| ✅ K03 test-writer | 🔵 sonnet | 19:11:00 | 19:12:01 | 1m00s | 0k | 4k | 42k | 263k | **310k** |
| ✅ K04 test-writer | 🔵 sonnet | 19:11:06 | 19:12:11 | 1m05s | 0k | 4k | 43k | 221k | **269k** |
| ✅ K05 test-writer | 🔵 sonnet | 19:11:13 | 19:11:55 | 0m41s | 0k | 2k | 43k | 176k | **222k** |
| ✅ K06 test-writer | 🔵 sonnet | 19:11:20 | 19:12:00 | 0m40s | 0k | 3k | 40k | 255k | **299k** |
| ✅ K07 test-writer | 🔵 sonnet | 19:11:27 | 19:12:07 | 0m40s | 0k | 3k | 39k | 210k | **253k** |
| ✅ integrator Waves | 🔵 sonnet | 19:12:16 | 19:12:42 | 0m26s | 0k | 0k | 37k | 122k | **160k** |
| ✅ K08 implementer | 🔵 sonnet | 19:12:45 | 19:13:24 | 0m39s | 0k | 3k | 50k | 401k | **455k** |
| ✅ K09 frontend-implementer | 🔵 sonnet | 19:12:47 | 19:13:56 | 1m09s | 0k | 4k | 43k | 522k | **570k** |
| ✅ integrator Waves | 🔵 sonnet | 19:14:05 | 19:14:18 | 0m13s | 0k | 0k | 37k | 123k | **161k** |
| ✅ K10 frontend-implementer | 🔵 sonnet | 19:14:20 | 19:15:39 | 1m18s | 0k | 3k | 41k | 436k | **482k** |
| ✅ K11 frontend-implementer | 🔵 sonnet | 19:14:23 | 19:15:03 | 0m40s | 0k | 2k | 40k | 345k | **389k** |
| ✅ K12 doc-writer | 🟢 haiku | 19:14:25 | 19:14:55 | 0m30s | 0k | 4k | 43k | 356k | **403k** |
| ✅ K13 doc-writer | 🟢 haiku | 19:14:27 | 19:14:58 | 0m30s | 0k | 3k | 39k | 167k | **209k** |
| ✅ integrator Waves | 🔵 sonnet | 19:15:54 | 19:16:14 | 0m20s | 0k | 0k | 39k | 125k | **165k** |
| ✅ verifier round 1 | 🟢 haiku | 19:16:14 | 19:17:15 | 1m00s | 0k | 0k | 39k | 75k | **115k** |
| ✅ scribe T0.02 | 🟢 haiku | 19:17:15 | 19:17:27 | 0m11s | 0k | 1k | 39k | 126k | **167k** |

### 3. ticket-run · 2026-11-27 19:41:09 to 19:45:11 · ⏱️ 4m01s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:41:09 | 19:41:44 | 0m35s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:41:44 | 19:42:38 | 0m53s | 1 |
| Review | 19:42:39 | 19:44:04 | 1m25s | 1 |
| Finish | 19:44:04 | 19:45:11 | 1m06s | 4 |

Tokens of this run: 0k · 26k · 441k · 1.29M · **1.76M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.02 | 🟢 haiku | 19:41:09 | 19:41:20 | 0m10s | 0k | 2k | 38k | 84k | **125k** |
| ✅ plan check T0.02 | 🟢 haiku | 19:41:20 | 19:41:23 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.02 | 🟢 haiku | 19:41:24 | 19:41:30 | 0m05s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.02 | 🔵 sonnet | 19:41:31 | 19:41:44 | 0m13s | 0k | 0k | 36k | 81k | **118k** |
| ✅ verifier round 1 | 🟢 haiku | 19:41:44 | 19:42:38 | 0m53s | 0k | 0k | 35k | 78k | **114k** |
| ✅ reviewer round 1 | 🟣 opus | 19:42:39 | 19:44:04 | 1m25s | 0k | 8k | 76k | 407k | **492k** |
| ✅ scribe T0.02 | 🟢 haiku | 19:44:04 | 19:44:28 | 0m23s | 0k | 5k | 48k | 189k | **243k** |
| ✅ explainer T0.02 | 🔵 sonnet | 19:44:04 | 19:45:00 | 0m55s | 0k | 8k | 66k | 259k | **334k** |
| ✅ docs check T0.02 1 | 🟢 haiku | 19:45:00 | 19:45:04 | 0m04s | 0k | 0k | 35k | 75k | **110k** |
| ✅ scribe T0.02 (timings) | 🟢 haiku | 19:45:07 | 19:45:11 | 0m04s | 0k | 0k | 35k | 42k | **77k** |

### 4. ticket-run · 2026-11-27 19:45:21 to 19:47:23 · ⏱️ 2m02s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:45:21 | 19:45:56 | 0m34s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:45:56 | 19:46:51 | 0m54s | 1 |
| Review | | | not run | 0 |
| Finish | 19:46:51 | 19:47:23 | 0m32s | 3 |

Tokens of this run: 0k · 5k · 88k · 682k · **777k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.02 | 🟢 haiku | 19:45:21 | 19:45:33 | 0m11s | 0k | 2k | 5k | 115k | **123k** |
| ✅ plan check T0.02 | 🟢 haiku | 19:45:33 | 19:45:36 | 0m03s | 0k | 0k | 2k | 70k | **72k** |
| ✅ start rule T0.02 | 🟢 haiku | 19:45:36 | 19:45:42 | 0m05s | 0k | 0k | 0k | 72k | **72k** |
| ✅ integrator prepare T0.02 | 🔵 sonnet | 19:45:42 | 19:45:56 | 0m13s | 0k | 0k | 3k | 114k | **118k** |
| ✅ verifier round 1 | 🟢 haiku | 19:45:56 | 19:46:51 | 0m54s | 0k | 0k | 2k | 111k | **114k** |
| ✅ scribe T0.02 | 🟢 haiku | 19:46:51 | 19:46:58 | 0m07s | 0k | 0k | 38k | 84k | **124k** |
| ✅ docs check T0.02 1 | 🟢 haiku | 19:46:58 | 19:47:02 | 0m03s | 0k | 0k | 0k | 72k | **72k** |
| ✅ integrator finish T0.02 | 🔵 sonnet | 19:47:03 | 19:47:23 | 0m20s | 0k | 0k | 35k | 41k | **77k** |
<!-- /timings -->
