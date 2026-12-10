# T1.51: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md)
- [D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md)
- [the conventions page](../../technical/architecture/conventions.md)
- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)
- [📜 D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md)
- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-12-09 23:45 | Plan written: 21 tasks, 5 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-10 00:23 | Plan amended at the person request: the vulnerability-case body models hold each rule once and the existing models subclass them (K03, K11); a refused body names its fields on every route, NAMED_BODIES and UNNAMED_BODIES dropped (K04, K12, K18); assumptions updated | main session | 📝 Awaiting approval, check_plan.py passes |
| 2026-12-10 00:24 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-10 00:45 | Started with --force despite: T1.36 is open in /home/guillaume/Documents/Projects/Others/simple-erp and changes docs: wait for it (area lock). | 👤 person | ⚠️ |
| 2026-12-10 00:45 | Integrate (Waves) | runner | ✅ 8 integrated, 0 blocked, not committed |
| 2026-12-10 00:45 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-12-10 00:45 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-10 00:45 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-12-10 00:45 | Wave 3: backend/devops/tests/api/v1/helpers.py blocks K12 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-10 00:45 | Wave 3: backend/devops/tests/api/v1/spend/cost/helpers.py blocks K12 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-10 00:45 | Wave 3: backend/devops/tests/api/v1/github/vulnerability_case/helpers.py blocks K12 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-10 00:45 | Wave 3: backend/platform/tests/storage/contract/contract/test_unsupported_operations.py blocks K15 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-10 00:45 | Wave 3: 3 of 5 tasks done | workers | ❌ |
| 2026-12-10 00:45 | Stopped in wave 3: K12, K15 not done | workflow | ❌ |
| 2026-12-10 01:19 | Plan change: K12 owns the three devops is_problem test helpers, K15 owns test_unsupported_operations.py (blockers of wave 3) | 👤 person | 🟢 |
| 2026-12-10 01:42 | Integrate (Waves) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-12-10 01:42 | Wave 3: 2 of 2 tasks done | workers | ✅ |
| 2026-12-10 01:42 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-10 01:42 | Wave 4: 3 of 3 tasks done | workers | ✅ |
| 2026-12-10 01:42 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-10 01:42 | Wave 5: 1 of 2 tasks done | workers | ❌ |
| 2026-12-10 01:42 | Stopped in wave 5: K17 not done | workflow | ❌ |
| 2026-12-10 01:44 | Coordinator fix before the re-run: DEBUG log in CompanySourceRepository.read and ConfigurationRepository.read (silent-functions convention), EchoServer moved out of test_mcp_server.py into mcp_server_echo.py (no nested function); K17 was held by these | coordinator | 🟢 |
| 2026-12-10 02:42 | Wave 5: 1 blocking file(s) sent to their owners: backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py | workers | 🔁 |
| 2026-12-10 02:42 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-10 02:42 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-12-10 02:42 | Verify 1 (2 not applicable) | verifier | ❌ 4 failures |
| 2026-12-10 02:42 | Integrate (Verify) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-10 02:42 | Verify 2 | verifier | ✅ passed |
| 2026-12-10 02:42 | Review 1 (full) | reviewer | ✅ 0 blocking, 5 follow-ups |
| 2026-12-10 02:42 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-10 09:01 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-10 09:01 | Verify 1 (2 not applicable) | verifier | ✅ passed |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.51` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-12-09 23:31:26 |
| 🕒 Last activity | 2026-12-10 09:01:48 |
| ⏱️ **Overall ticket time** (first start to last activity) | **9h30m22s** |
| 🤖 Time with agents working (sum of runs) | 1h57m40s |
| ⏸️ Time between runs (approvals, fixes) | 7h32m42s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **30.75M** |
| 📦 Context of a step's first call (smallest · median · largest) | 27k · 30k · 35k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 102k | 1.75M | 4.18M | **6.04M** |
| 🔵 sonnet | 0k | 177k | 1.27M | 14.34M | **15.79M** |
| 🟣 opus | 0k | 122k | 349k | 8.45M | **8.93M** |
| **All models** | 1k | 403k | 3.38M | 26.97M | **30.75M** |

### 1. ticket-plan · 2026-12-09 23:31:26 to 23:45:50 · ⏱️ 14m23s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 23:31:26 | 23:32:12 | 0m46s | 2 |
| Check | 23:32:13 | 23:32:21 | 0m08s | 1 |
| Plan | 23:32:21 | 23:45:31 | 13m09s | 1 |
| Write | 23:45:31 | 23:45:50 | 0m18s | 2 |

Tokens of this run: 0k · 106k · 373k · 5.19M · **5.68M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.51 | 🟢 haiku | low | 2 | 23:31:26 | 23:31:32 | 0m06s | 0k | 0k | 30k | 27k | **58k** |
| ✅ ticket-writer T1.51 | 🔵 sonnet | medium | 9 | 23:31:33 | 23:32:12 | 0m39s | 0k | 6k | 63k | 353k | **423k** |
| ✅ check TICKET.md T1.51 | 🟢 haiku | low | 2 | 23:32:13 | 23:32:21 | 0m08s | 0k | 0k | 28k | 30k | **59k** |
| ✅ planner T1.51 | 🟣 opus | high | 40 | 23:32:21 | 23:45:31 | 13m09s | 0k | 97k | 190k | 4.73M | **5.01M** |
| ✅ write PLAN.md T1.51 | 🟢 haiku | low | 2 | 23:45:31 | 23:45:36 | 0m04s | 0k | 0k | 30k | 27k | **58k** |
| ✅ check PLAN.md T1.51 | 🟢 haiku | low | 2 | 23:45:36 | 23:45:50 | 0m13s | 0k | 1k | 29k | 30k | **61k** |

### 2. ticket-run · 2026-12-10 00:25:20 to 00:45:07 · ⏱️ 19m47s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:25:20 | 00:25:49 | 0m29s | 4 |
| Waves | 00:25:51 | 00:45:07 | 19m16s | 20 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 151k · 1.08M · 9.63M · **10.87M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.51 | 🟢 haiku | low | 2 | 00:25:20 | 00:25:38 | 0m18s | 0k | 1k | 31k | 32k | **65k** |
| ✅ outline 1/3 T1.51 | 🟢 haiku | low | 2 | 00:25:38 | 00:25:47 | 0m08s | 0k | 2k | 30k | 31k | **63k** |
| ✅ outline 2/3 T1.51 | 🟢 haiku | low | 2 | 00:25:38 | 00:25:49 | 0m10s | 0k | 2k | 30k | 31k | **64k** |
| ✅ outline 3/3 T1.51 | 🟢 haiku | low | 2 | 00:25:38 | 00:25:45 | 0m07s | 0k | 1k | 29k | 31k | **62k** |
| ✅ K01 test-writer | 🔵 sonnet | medium | 8 | 00:25:51 | 00:26:56 | 1m05s | 0k | 10k | 52k | 310k | **373k** |
| ✅ K02 test-writer | 🔵 sonnet | medium | 7 | 00:25:52 | 00:26:31 | 0m38s | 0k | 4k | 38k | 239k | **281k** |
| ✅ K03 test-writer | 🔵 sonnet | medium | 13 | 00:25:53 | 00:27:58 | 2m04s | 0k | 21k | 68k | 691k | **782k** |
| ✅ K04 test-writer | 🔵 sonnet | medium | 14 | 00:25:55 | 00:28:12 | 2m17s | 0k | 11k | 69k | 791k | **872k** |
| ✅ K05 test-writer | 🔵 sonnet | medium | 6 | 00:25:56 | 00:26:36 | 0m39s | 0k | 3k | 38k | 199k | **241k** |
| ✅ K06 test-writer | 🔵 sonnet | medium | 5 | 00:25:58 | 00:26:24 | 0m26s | 0k | 1k | 39k | 156k | **198k** |
| ✅ K07 test-writer | 🔵 sonnet | medium | 7 | 00:26:00 | 00:26:31 | 0m31s | 0k | 3k | 44k | 257k | **305k** |
| ✅ K08 test-writer | 🔵 sonnet | medium | 4 | 00:26:01 | 00:26:20 | 0m18s | 0k | 1k | 33k | 111k | **146k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 00:28:18 | 00:28:35 | 0m17s | 0k | 0k | 29k | 31k | **60k** |
| ✅ K09 implementer | 🔵 sonnet | medium | 8 | 00:28:37 | 00:29:39 | 1m02s | 0k | 10k | 53k | 323k | **387k** |
| ✅ K10 implementer | 🔵 sonnet | medium | 23 | 00:28:38 | 00:30:28 | 1m49s | 0k | 13k | 52k | 1.06M | **1.12M** |
| ✅ K11 implementer | 🔵 sonnet | medium | 21 | 00:28:39 | 00:31:10 | 2m30s | 0k | 17k | 70k | 1.27M | **1.36M** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 00:31:41 | 00:34:39 | 2m57s | 0k | 0k | 29k | 31k | **62k** |
| ❌ K12 implementer | 🔵 sonnet | medium | 33 | 00:34:41 | 00:39:43 | 5m02s | 0k | 24k | 102k | 2.73M | **2.86M** |
| ✅ K14 implementer | 🔵 sonnet | medium | 8 | 00:34:42 | 00:36:40 | 1m58s | 0k | 3k | 44k | 313k | **361k** |
| ❌ K15 implementer | 🔵 sonnet | medium | 9 | 00:34:43 | 00:35:36 | 0m52s | 0k | 3k | 43k | 350k | **397k** |
| ✅ K16 implementer | 🔵 sonnet | medium | 5 | 00:34:45 | 00:35:11 | 0m25s | 0k | 2k | 36k | 154k | **193k** |
| ✅ K21 doc-writer | 🟢 haiku | low | 11 | 00:34:46 | 00:36:26 | 1m39s | 0k | 6k | 50k | 412k | **469k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 00:42:20 | 00:44:58 | 2m38s | 0k | 0k | 29k | 31k | **62k** |
| ✅ events T1.51 | 🟢 haiku | low | 2 | 00:44:59 | 00:45:07 | 0m08s | 0k | 1k | 31k | 32k | **65k** |

### 3. ticket-run · 2026-12-10 01:19:19 to 01:42:05 · ⏱️ 22m45s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 01:19:19 | 01:19:50 | 0m30s | 4 |
| Waves | 01:19:52 | 01:42:05 | 22m13s | 12 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 53k · 690k · 5.56M · **6.30M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.51 | 🟢 haiku | low | 2 | 01:19:19 | 01:19:38 | 0m18s | 0k | 2k | 35k | 30k | **67k** |
| ✅ outline 1/3 T1.51 | 🟢 haiku | low | 2 | 01:19:39 | 01:19:48 | 0m09s | 0k | 2k | 31k | 32k | **65k** |
| ✅ outline 2/3 T1.51 | 🟢 haiku | low | 2 | 01:19:39 | 01:19:50 | 0m11s | 0k | 3k | 31k | 32k | **66k** |
| ✅ outline 3/3 T1.51 | 🟢 haiku | low | 2 | 01:19:39 | 01:19:47 | 0m08s | 0k | 1k | 30k | 32k | **64k** |
| ✅ K12 implementer | 🔵 sonnet | medium | 31 | 01:19:52 | 01:25:40 | 5m47s | 0k | 11k | 76k | 1.76M | **1.85M** |
| ✅ K15 implementer | 🔵 sonnet | medium | 7 | 01:19:53 | 01:20:37 | 0m43s | 0k | 2k | 42k | 260k | **304k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 01:28:14 | 01:30:45 | 2m30s | 0k | 0k | 32k | 29k | **62k** |
| ✅ K13 implementer | 🔵 sonnet | medium | 30 | 01:30:46 | 01:35:02 | 4m15s | 0k | 8k | 75k | 1.88M | **1.96M** |
| ✅ K19 doc-writer | 🟢 haiku | low | 8 | 01:30:48 | 01:31:21 | 0m33s | 0k | 3k | 51k | 311k | **367k** |
| ✅ K20 doc-writer | 🟢 haiku | low | 8 | 01:30:49 | 01:31:23 | 0m34s | 0k | 3k | 41k | 293k | **338k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 01:37:35 | 01:40:00 | 2m24s | 0k | 0k | 32k | 29k | **62k** |
| ❌ K17 doc-writer | 🟢 haiku | low | 7 | 01:40:01 | 01:40:54 | 0m53s | 0k | 4k | 46k | 241k | **292k** |
| ✅ K18 doc-writer | 🟢 haiku | low | 8 | 01:40:03 | 01:40:53 | 0m50s | 0k | 3k | 57k | 305k | **366k** |
| ❌ K17 doc-writer | 🟢 haiku | low | 7 | 01:40:56 | 01:41:49 | 0m52s | 0k | 3k | 43k | 260k | **307k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 01:41:50 | 01:41:59 | 0m09s | 0k | 0k | 29k | 32k | **62k** |
| ✅ events T1.51 | 🟢 haiku | low | 2 | 01:41:59 | 01:42:05 | 0m06s | 0k | 1k | 30k | 32k | **64k** |

### 4. ticket-run · 2026-12-10 01:44:24 to 02:44:14 · ⏱️ 59m49s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 01:44:24 | 01:44:55 | 0m30s | 4 |
| Waves | 01:44:56 | 01:48:29 | 3m32s | 5 |
| Verify | 01:48:29 | 02:38:43 | 50m13s | 6 |
| Review | 02:38:44 | 02:42:53 | 4m09s | 1 |
| Finish | 02:42:54 | 02:44:14 | 1m20s | 5 |

Tokens of this run: 0k · 81k · 974k · 6.34M · **7.39M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.51 | 🟢 haiku | low | 2 | 01:44:24 | 01:44:43 | 0m18s | 0k | 2k | 31k | 31k | **65k** |
| ✅ outline 1/3 T1.51 | 🟢 haiku | low | 2 | 01:44:43 | 01:44:52 | 0m08s | 0k | 2k | 29k | 30k | **62k** |
| ✅ outline 2/3 T1.51 | 🟢 haiku | low | 2 | 01:44:43 | 01:44:55 | 0m11s | 0k | 3k | 30k | 30k | **64k** |
| ✅ outline 3/3 T1.51 | 🟢 haiku | low | 2 | 01:44:43 | 01:44:50 | 0m07s | 0k | 1k | 29k | 30k | **61k** |
| ❌ K17 doc-writer | 🟢 haiku | low | 6 | 01:44:56 | 01:45:47 | 0m50s | 0k | 3k | 43k | 207k | **254k** |
| ✅ K13 implementer (fix) | 🔵 sonnet | medium | 10 | 01:45:49 | 01:47:19 | 1m30s | 0k | 2k | 50k | 402k | **456k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 01:47:20 | 01:47:27 | 0m07s | 0k | 0k | 28k | 31k | **60k** |
| ✅ K17 doc-writer | 🟢 haiku | low | 6 | 01:47:29 | 01:48:20 | 0m50s | 0k | 4k | 47k | 218k | **269k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 01:48:21 | 01:48:29 | 0m08s | 0k | 0k | 28k | 30k | **60k** |
| 🔁 verifier round 1 | 🟢 haiku | low | 3 | 01:48:29 | 02:11:38 | 23m08s | 0k | 3k | 70k | 29k | **104k** |
| ✅ K02 test-writer (fix) | 🔵 sonnet | medium | 6 | 02:11:40 | 02:12:00 | 0m20s | 0k | 1k | 41k | 189k | **232k** |
| ✅ FIX-AGENT.md doc-writer (fix) | 🟢 haiku | low | 14 | 02:11:41 | 02:13:26 | 1m44s | 0k | 9k | 48k | 540k | **599k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | medium | 7 | 02:11:42 | 02:12:16 | 0m33s | 0k | 2k | 34k | 231k | **268k** |
| ✅ integrate Verify | 🟢 haiku | low | 3 | 02:13:26 | 02:15:51 | 2m25s | 0k | 1k | 33k | 59k | **94k** |
| ✅ verifier round 2 | 🟢 haiku | low | 3 | 02:15:52 | 02:38:43 | 22m51s | 0k | 0k | 63k | 34k | **98k** |
| ✅ reviewer round 1 | 🟣 opus | high | 35 | 02:38:44 | 02:42:53 | 4m09s | 0k | 25k | 159k | 3.73M | **3.91M** |
| ✅ events T1.51 | 🟢 haiku | low | 2 | 02:42:54 | 02:42:59 | 0m05s | 0k | 1k | 32k | 28k | **62k** |
| ✅ scribe T1.51 | 🟢 haiku | low | 4 | 02:43:00 | 02:43:23 | 0m23s | 0k | 5k | 46k | 115k | **167k** |
| ✅ explainer T1.51 | 🔵 sonnet | medium | 7 | 02:43:00 | 02:44:04 | 1m04s | 0k | 9k | 65k | 302k | **377k** |
| ✅ docs check T1.51 1 | 🟢 haiku | low | 2 | 02:44:04 | 02:44:09 | 0m04s | 0k | 0k | 28k | 30k | **59k** |
| ✅ timings T1.51 | 🟢 haiku | low | 2 | 02:44:09 | 02:44:14 | 0m04s | 0k | 0k | 28k | 30k | **60k** |

### 5. ticket-run · 2026-12-10 09:00:55 to 09:01:48 · ⏱️ 0m53s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 09:00:55 | 09:01:27 | 0m31s | 4 |
| Waves | | | not run | 0 |
| Verify | 09:01:27 | 09:01:34 | 0m06s | 1 |
| Review | | | not run | 0 |
| Finish | 09:01:35 | 09:01:48 | 0m13s | 3 |

Tokens of this run: 0k · 10k · 254k · 255k · **520k** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.51 | 🟢 haiku | low | 2 | 09:00:55 | 09:01:15 | 0m19s | 0k | 2k | 35k | 29k | **67k** |
| ✅ outline 1/3 T1.51 | 🟢 haiku | low | 2 | 09:01:15 | 09:01:23 | 0m08s | 0k | 2k | 30k | 31k | **64k** |
| ✅ outline 2/3 T1.51 | 🟢 haiku | low | 2 | 09:01:15 | 09:01:27 | 0m11s | 0k | 2k | 31k | 31k | **66k** |
| ✅ outline 3/3 T1.51 | 🟢 haiku | low | 2 | 09:01:15 | 09:01:22 | 0m07s | 0k | 1k | 30k | 31k | **64k** |
| ✅ verifier round 1 | 🟢 haiku | low | 3 | 09:01:27 | 09:01:34 | 0m06s | 0k | 0k | 35k | 65k | **101k** |
| ✅ events T1.51 | 🟢 haiku | low | 2 | 09:01:35 | 09:01:39 | 0m04s | 0k | 0k | 29k | 32k | **62k** |
| ✅ docs check T1.51 1 | 🟢 haiku | low | 2 | 09:01:40 | 09:01:44 | 0m04s | 0k | 0k | 29k | 31k | **61k** |
| 🔄 integrator finish T1.51 | 🔵 sonnet | medium | 1 | 09:01:44 | 09:01:48 | 0m04s | 0k | 0k | 31k | 0k | **31k** |
<!-- /timings -->

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `AGENT.md` | Put back the three sentences. To stay under ALWAYS_LOADED_BUDGET, cut the ticket-specific 'The placements of T1.51 are ...' sentence from the RootModel bullet of Pydantic models, since `backend/models/README.md` already lists the seven models with their folders. Also fix the CI/CD step (1), which now ends 'run jobs only for those (a change in ...' with no noun after 'those'. |
| `tests/conventions/signatures/signature_scanner.py`, `tests/conventions/signatures/test_signature_scanner.py` | Treat `ast.TypeAlias` nodes in `_aliases`, and add a test fixture for a `type` statement alias. Optionally resolve aliases imported from a scanned module. |
| `backend/devops/src/erp_devops/api/v1/copy/copy.py` | Use `payload` directly, or name the parameter `refresh_request`. |
| `backend/models/src/erp_models/records/agent/devops_agent/run/run.py`, `backend/devops/tests/api/openapi-before.json` | Accept this as documentation-only, or move the `model_config` explanation to the docstring's Notes so the published component description stays as it was. |
| `backend/devops/src/erp_devops/api/tool_runner/tool_runner.py` | Use a private helper that returns the raw schema dictionary inside `invoke`, and keep the public `input_schema` returning `ToolInputSchema` for the MCP listing. |
