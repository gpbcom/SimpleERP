# T1.28: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)
- [📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)
- [🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- [🔀 FL-F25-06](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md)
- [🖥️ S-F25-22](../../specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md)
- [🗂️ S-F25-L12](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [🏗️ Security](../../technical/security/security.md)
- [⏱️ Performance](../../specs/05-non-functional/performance.md)
- [🔒 Security](../../specs/05-non-functional/security.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:08 | Plan written: 26 tasks, 8 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:18 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:11 | Plan brought to the built layout: routers api/http/ → api/v1/, wiring in AppFactory.build() (api/app_factory.py, AppLifespan, test_app_factory.py, openapi_before.json) instead of the never-built AppBuilder, backend/ paths → backend/devops/ and backend/ | 👤 person | 🟢 |
| 2026-12-02 16:55 | Plan written: 33 tasks, 8 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-02 16:55 | Plan check failed: 13 problems | ticket-plan | ⚠️ |
| 2026-12-02 16:55 | Re-plan: the scribe shortened 19 of the 33 briefs when its output was cut off, and check_plan failed on missing interfaces. The main session rewrote PLAN.md from the planner graph of run wf_f6c56dfc-080, in full. All four plan checks pass. Awaiting approval | main session | 🟡 |
| 2026-12-02 16:57 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-08 15:54 | Plan written: 23 tasks, 7 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-08 17:30 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-08 17:37 | Wave 1: backend/devops/tests/storage/github/vulnerability/test_failures.py blocks K04 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-08 17:37 | Integrate (Waves) | runner | ✅ 7 integrated, 0 blocked, not committed |
| 2026-12-08 17:37 | Wave 1: 7 of 8 tasks done | workers | ❌ |
| 2026-12-08 17:37 | Stopped in wave 1: K04 not done | workflow | ❌ |
| 2026-12-08 17:38 | Plan change: K04 also owns backend/devops/tests/storage/github/vulnerability/test_failures.py and drops update from its unsupported operations | 👤 person | 🟢 |
| 2026-12-08 18:20 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-08 18:20 | Wave 1: 1 of 1 tasks done | workers | ✅ |
| 2026-12-08 18:20 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-08 18:20 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-12-08 18:20 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-08 18:20 | Wave 3: 4 of 4 tasks done | workers | ✅ |
| 2026-12-08 18:20 | Wave 4: 3 of 3 tasks done | workers | ✅ |
| 2026-12-08 18:20 | Wave 5: 1 blocking file(s) sent to their owners: backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py | workers | 🔁 |
| 2026-12-08 18:20 | Wave 5: 3 of 3 tasks done | workers | ✅ |
| 2026-12-08 18:20 | Wave 6: backend/devops/tests/api/openapi-before.json blocks K17 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-08 18:20 | Wave 6: 0 of 1 tasks done | workers | ❌ |
| 2026-12-08 18:20 | Stopped in wave 6: K17 not done | workflow | ❌ |
| 2026-12-08 18:39 | Plan change: K17 also owns backend/devops/tests/api/openapi-before.json and regenerates it once its routes are wired | 👤 person | 🟢 |
| 2026-12-08 20:03 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-08 20:03 | Wave 6: 1 of 1 tasks done | workers | ✅ |
| 2026-12-08 20:03 | Wave 7: 1 of 1 tasks done | workers | ✅ |
| 2026-12-08 20:03 | Verify 1 | verifier | ❌ 6 failures |
| 2026-12-08 20:03 | Integrate (Verify) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-12-08 20:03 | Verify 2 (2 not applicable) | verifier | ❌ 5 failures |
| 2026-12-08 20:03 | Integrate (Verify) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-08 20:03 | Verify 3 (2 not applicable) | verifier | ❌ 2 failures |
| 2026-12-08 20:03 | Stopped: checks failing. Open: pytest backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py: E AssertionError: assert not ['backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py'] E + where ['backend/devops/tests/api/v1/vulnerability_case/vulnerability_case/helpers.py'] ; pytest backend/devops backend/devops/tests: INFO erp_devops.api.v1.quality.quality:quality.py:79 Built the router of the quality with 1 routes. DEBUG erp_devops.api.v1.request.status:status.py:69 Building the router of the request statuses. INFO erp_devops.api.v1.request.status:status.py: | workflow | ❌ |
| 2026-12-08 20:03 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T1.28 continues it | workflow | ⚠️ |
| 2026-12-08 20:06 | Verify stopped after 3 rounds with 5 failures (flat_domain_rows, twin_entity_folders, shared_names, one_class_per_file, openapi-before.json); 3 named only folders or sat inside another failure, so no owner got them. One fix agent fixes all five in the main checkout, uncommitted, before the re-run (session approval) | main session | 🔁 |
| 2026-12-08 20:11 | Fix agent fixed the 5 failures (vulnerability_case api/v1 domain; storage/github/vulnerability/{vulnerability,case}.py; create_case and close_case; RecordingJob in tests/service/jobs; openapi-before.json regenerated); conventions 1268 passed, devops 1894 passed; new and deleted paths added with ticket_tree.py track; re-run wf_65b55159-3c5 | main session | ✅ |
| 2026-12-08 20:37 | Verify 1 (2 not applicable) | verifier | ✅ passed |
| 2026-12-08 20:37 | Review 1 (full) | reviewer | ✅ 0 blocking, 6 follow-ups |
| 2026-12-08 20:37 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-08 20:39 | Code review by the main session (P1 push approval): redundancy, logger passing, kebab-case values, service layer checked, nothing found. Follow-ups kept, with the reviewer's six: S-F25-L12 list has 4 of its 6 facets (no Notification, Fix) and no column sorting. Push approved | main session | 🟢 |
| 2026-12-08 20:40 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-08 20:40 | Verify 1 | verifier | ✅ passed |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.28` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-08 20:40:48 |
| ⏱️ **Overall ticket time** (first start to last activity) | **241h48m19s** |
| 🤖 Time with agents working (sum of runs) | 3h55m51s |
| ⏸️ Time between runs (approvals, fixes) | 237h52m27s |
| 🔁 Workflow runs | 8 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **52.92M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 29k · 214k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 519k | 3.17M | 9.48M | **13.17M** |
| 🔵 sonnet | 0k | 489k | 2.32M | 22.44M | **25.25M** |
| 🟣 opus | 0k | 416k | 706k | 13.37M | **14.49M** |
| **All models** | 1k | 1.42M | 6.20M | 45.29M | **52.92M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:08:26 · ⏱️ 15m57s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:56 | 1m26s | 2 |
| Check | 18:53:56 | 18:54:15 | 0m18s | 3 |
| Plan | 18:54:17 | 19:06:02 | 11m45s | 1 |
| Write | 19:06:02 | 19:08:26 | 2m24s | 2 |

Tokens of this run: 0k · 134k · 629k · 5.06M · **5.82M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.28 | 🟢 haiku | 18:52:29 | 18:52:51 | 0m22s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.28 | 🔵 sonnet | 18:52:51 | 18:53:56 | 1m04s | 0k | 9k | 111k | 774k | **895k** |
| ✅ check TICKET.md T1.28 | 🟢 haiku | 18:53:56 | 18:54:00 | 0m04s | 0k | 0k | 43k | 46k | **90k** |
| ✅ ticket-writer fix T1.28 | 🔵 sonnet | 18:54:00 | 18:54:10 | 0m10s | 0k | 0k | 45k | 152k | **198k** |
| ✅ check TICKET.md T1.28 | 🟢 haiku | 18:54:10 | 18:54:15 | 0m04s | 0k | 0k | 43k | 92k | **136k** |
| ✅ planner T1.28 | 🟣 opus | 18:54:17 | 19:06:02 | 11m45s | 0k | 77k | 169k | 3.46M | **3.70M** |
| ✅ scribe T1.28 | 🟢 haiku | 19:06:02 | 19:08:23 | 2m20s | 0k | 44k | 128k | 445k | **619k** |
| ✅ check PLAN.md T1.28 | 🟢 haiku | 19:08:23 | 19:08:26 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-plan · 2026-12-02 16:20:25 to 16:55:31 · ⏱️ 35m05s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 16:20:25 | 16:21:58 | 1m32s | 2 |
| Check | 16:21:58 | 16:22:06 | 0m08s | 1 |
| Plan | 16:22:07 | 16:44:08 | 22m00s | 1 |
| Write | 16:44:08 | 16:55:31 | 11m22s | 3 |

Tokens of this run: 0k · 405k · 887k · 7.90M · **9.19M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.28 | 🟢 haiku | 16:20:25 | 16:20:31 | 0m05s | 0k | 0k | 25k | 27k | **53k** |
| ✅ ticket-writer T1.28 | 🔵 sonnet | 16:20:31 | 16:21:58 | 1m26s | 0k | 4k | 45k | 283k | **333k** |
| ✅ check TICKET.md T1.28 | 🟢 haiku | 16:21:58 | 16:22:06 | 0m08s | 0k | 0k | 25k | 28k | **54k** |
| ✅ planner T1.28 | 🟣 opus | 16:22:07 | 16:44:08 | 22m00s | 0k | 174k | 204k | 3.48M | **3.86M** |
| ✅ scribe T1.28 | 🟢 haiku | 16:44:08 | 16:55:03 | 10m55s | 0k | 223k | 528k | 4.02M | **4.77M** |
| ✅ check PLAN.md T1.28 | 🟢 haiku | 16:55:03 | 16:55:26 | 0m22s | 0k | 3k | 32k | 26k | **61k** |
| ✅ event plan check T1.28 | 🟢 haiku | 16:55:26 | 16:55:31 | 0m04s | 0k | 0k | 25k | 28k | **54k** |

### 3. ticket-plan · 2026-12-08 15:30:35 to 15:54:40 · ⏱️ 24m05s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 15:30:35 | 15:30:51 | 0m15s | 2 |
| Check | 15:30:51 | 15:31:01 | 0m09s | 1 |
| Plan | 15:31:01 | 15:48:30 | 17m29s | 1 |
| Write | 15:48:31 | 15:54:40 | 6m09s | 2 |

Tokens of this run: 0k · 268k · 736k · 2.43M · **3.43M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.28 | 🟢 haiku | 15:30:35 | 15:30:41 | 0m05s | 0k | 0k | 28k | 28k | **57k** |
| ✅ ticket-writer T1.28 | 🔵 sonnet | 15:30:41 | 15:30:51 | 0m09s | 0k | 1k | 43k | 64k | **109k** |
| ✅ check TICKET.md T1.28 | 🟢 haiku | 15:30:51 | 15:31:01 | 0m09s | 0k | 0k | 27k | 29k | **57k** |
| ✅ planner T1.28 | 🟣 opus | 15:31:01 | 15:48:30 | 17m29s | 0k | 140k | 177k | 2.28M | **2.59M** |
| ✅ scribe T1.28 | 🟢 haiku | 15:48:31 | 15:54:21 | 5m50s | 0k | 124k | 429k | 0k | **554k** |
| ✅ check PLAN.md T1.28 | 🟢 haiku | 15:54:28 | 15:54:40 | 0m12s | 0k | 1k | 30k | 29k | **60k** |

### 4. ticket-run · 2026-12-08 17:31:32 to 17:37:23 · ⏱️ 5m50s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 17:31:32 | 17:32:01 | 0m29s | 4 |
| Waves | 17:32:02 | 17:37:23 | 5m20s | 10 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 224k · 851k · 8.57M · **9.64M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.28 | 🟢 haiku | 17:31:32 | 17:31:51 | 0m18s | 0k | 1k | 31k | 29k | **62k** |
| ✅ outline 1/3 T1.28 | 🟢 haiku | 17:31:51 | 17:31:59 | 0m07s | 0k | 1k | 28k | 29k | **60k** |
| ✅ outline 2/3 T1.28 | 🟢 haiku | 17:31:51 | 17:32:01 | 0m09s | 0k | 2k | 29k | 29k | **61k** |
| ✅ outline 3/3 T1.28 | 🟢 haiku | 17:31:51 | 17:31:59 | 0m08s | 0k | 1k | 28k | 29k | **60k** |
| ✅ K01 test-writer | 🔵 sonnet | 17:32:02 | 17:34:56 | 2m53s | 0k | 31k | 73k | 499k | **604k** |
| ✅ K02 test-writer | 🔵 sonnet | 17:32:04 | 17:33:29 | 1m24s | 0k | 12k | 51k | 316k | **380k** |
| ✅ K03 test-writer | 🔵 sonnet | 17:32:05 | 17:34:44 | 2m38s | 0k | 27k | 71k | 527k | **627k** |
| ❌ K04 test-writer | 🔵 sonnet | 17:32:07 | 17:34:49 | 2m42s | 0k | 25k | 85k | 1.14M | **1.25M** |
| ✅ K05 test-writer | 🔵 sonnet | 17:32:09 | 17:36:55 | 4m46s | 0k | 46k | 116k | 1.66M | **1.82M** |
| ✅ K06 test-writer | 🔵 sonnet | 17:32:10 | 17:33:44 | 1m33s | 0k | 10k | 62k | 555k | **628k** |
| ✅ K07 test-writer | 🔵 sonnet | 17:32:12 | 17:36:20 | 4m08s | 0k | 36k | 118k | 2.27M | **2.42M** |
| ✅ K08 test-writer | 🔵 sonnet | 17:32:13 | 17:35:06 | 2m52s | 0k | 25k | 94k | 1.43M | **1.55M** |
| ✅ integrate Waves | 🟢 haiku | 17:37:00 | 17:37:17 | 0m16s | 0k | 0k | 29k | 28k | **58k** |
| ✅ events T1.28 | 🟢 haiku | 17:37:17 | 17:37:23 | 0m05s | 0k | 0k | 29k | 30k | **60k** |

### 5. ticket-run · 2026-12-08 17:39:22 to 18:21:01 · ⏱️ 41m39s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 17:39:22 | 17:39:54 | 0m31s | 4 |
| Waves | 17:39:55 | 18:21:01 | 41m06s | 24 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 274k · 1.48M · 13.36M · **15.11M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.28 | 🟢 haiku | 17:39:22 | 17:39:43 | 0m21s | 0k | 1k | 30k | 31k | **63k** |
| ✅ outline 1/3 T1.28 | 🟢 haiku | 17:39:43 | 17:39:51 | 0m08s | 0k | 1k | 29k | 30k | **61k** |
| ✅ outline 2/3 T1.28 | 🟢 haiku | 17:39:43 | 17:39:54 | 0m10s | 0k | 2k | 29k | 30k | **62k** |
| ✅ outline 3/3 T1.28 | 🟢 haiku | 17:39:43 | 17:39:52 | 0m09s | 0k | 2k | 29k | 30k | **61k** |
| ✅ K04 test-writer | 🔵 sonnet | 17:39:55 | 17:40:30 | 0m34s | 0k | 2k | 36k | 275k | **314k** |
| ✅ integrate Waves | 🟢 haiku | 17:40:35 | 17:40:45 | 0m10s | 0k | 0k | 28k | 30k | **58k** |
| ✅ K09 implementer | 🔵 sonnet | 17:40:46 | 17:43:11 | 2m24s | 0k | 22k | 75k | 846k | **944k** |
| ✅ K10 implementer | 🔵 sonnet | 17:40:48 | 17:42:12 | 1m24s | 0k | 12k | 51k | 367k | **431k** |
| ✅ K18 frontend-implementer | 🔵 sonnet | 17:40:49 | 17:42:23 | 1m33s | 0k | 12k | 50k | 462k | **525k** |
| ✅ integrate Waves | 🟢 haiku | 17:43:46 | 17:46:42 | 2m56s | 0k | 0k | 28k | 30k | **59k** |
| ✅ K11 implementer | 🔵 sonnet | 17:46:44 | 17:51:23 | 4m39s | 0k | 39k | 100k | 1.64M | **1.79M** |
| ✅ K12 implementer | 🔵 sonnet | 17:46:45 | 17:48:12 | 1m27s | 0k | 11k | 59k | 507k | **578k** |
| ✅ K13 implementer | 🔵 sonnet | 17:46:46 | 17:47:53 | 1m06s | 0k | 3k | 42k | 205k | **251k** |
| ✅ K19 frontend-implementer | 🔵 sonnet | 17:46:48 | 17:50:25 | 3m37s | 0k | 29k | 99k | 946k | **1.08M** |
| ✅ integrate Waves | 🟢 haiku | 17:51:57 | 17:55:16 | 3m18s | 0k | 1k | 31k | 60k | **92k** |
| ✅ K14 implementer | 🔵 sonnet | 17:55:17 | 17:58:26 | 3m08s | 0k | 23k | 100k | 1.08M | **1.21M** |
| ✅ K20 frontend-implementer | 🔵 sonnet | 17:55:19 | 17:59:40 | 4m21s | 0k | 28k | 107k | 1.84M | **1.97M** |
| ✅ K22 doc-writer | 🟢 haiku | 17:55:20 | 17:57:35 | 2m14s | 0k | 13k | 74k | 1.19M | **1.28M** |
| ✅ integrate Waves | 🟢 haiku | 18:00:39 | 18:03:20 | 2m41s | 0k | 0k | 29k | 28k | **59k** |
| ❌ K15 implementer | 🔵 sonnet | 18:03:22 | 18:04:24 | 1m01s | 0k | 5k | 45k | 291k | **342k** |
| ✅ K16 implementer | 🔵 sonnet | 18:03:24 | 18:06:51 | 3m27s | 0k | 25k | 100k | 1.49M | **1.62M** |
| ✅ K23 doc-writer | 🟢 haiku | 18:03:25 | 18:05:21 | 1m56s | 0k | 17k | 91k | 989k | **1.10M** |
| ✅ K06 test-writer (fix) | 🔵 sonnet | 18:09:07 | 18:09:32 | 0m24s | 0k | 1k | 32k | 103k | **136k** |
| ✅ integrate Waves | 🟢 haiku | 18:09:32 | 18:09:42 | 0m09s | 0k | 0k | 29k | 28k | **58k** |
| ✅ K15 implementer | 🔵 sonnet | 18:09:44 | 18:10:10 | 0m25s | 0k | 1k | 33k | 146k | **180k** |
| ✅ integrate Waves | 🟢 haiku | 18:12:26 | 18:14:43 | 2m17s | 0k | 0k | 28k | 30k | **58k** |
| ❌ K17 implementer | 🔵 sonnet | 18:14:45 | 18:18:37 | 3m52s | 0k | 7k | 54k | 606k | **669k** |
| ✅ events T1.28 | 🟢 haiku | 18:20:54 | 18:21:01 | 0m07s | 0k | 1k | 31k | 29k | **62k** |

### 6. ticket-run · 2026-12-08 18:39:09 to 20:03:26 · ⏱️ 1h24m16s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 18:39:09 | 18:39:38 | 0m28s | 4 |
| Waves | 18:39:40 | 18:48:49 | 9m09s | 4 |
| Verify | 18:48:49 | 20:03:17 | 1h14m27s | 12 |
| Review | | | not run | 0 |
| Finish | 20:03:17 | 20:03:26 | 0m09s | 1 |

Tokens of this run: 0k · 51k · 860k · 2.65M · **3.56M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.28 | 🟢 haiku | 18:39:09 | 18:39:28 | 0m18s | 0k | 2k | 31k | 29k | **63k** |
| ✅ outline 1/3 T1.28 | 🟢 haiku | 18:39:28 | 18:39:36 | 0m08s | 0k | 1k | 29k | 30k | **60k** |
| ✅ outline 2/3 T1.28 | 🟢 haiku | 18:39:28 | 18:39:38 | 0m09s | 0k | 2k | 29k | 30k | **62k** |
| ✅ outline 3/3 T1.28 | 🟢 haiku | 18:39:28 | 18:39:37 | 0m08s | 0k | 2k | 29k | 30k | **61k** |
| ✅ K17 implementer | 🔵 sonnet | 18:39:40 | 18:42:44 | 3m03s | 0k | 1k | 43k | 194k | **240k** |
| ✅ integrate Waves | 🟢 haiku | 18:45:02 | 18:47:08 | 2m06s | 0k | 0k | 29k | 28k | **58k** |
| ✅ K21 doc-writer | 🟢 haiku | 18:47:10 | 18:48:39 | 1m29s | 0k | 12k | 86k | 675k | **774k** |
| ✅ integrate Waves | 🟢 haiku | 18:48:40 | 18:48:49 | 0m08s | 0k | 0k | 27k | 30k | **58k** |
| ✅ verifier round 1 | 🟢 haiku | 18:48:49 | 19:11:31 | 22m41s | 0k | 3k | 74k | 192k | **271k** |
| ✅ K03 test-writer (fix) | 🔵 sonnet | 19:11:33 | 19:12:11 | 0m37s | 0k | 2k | 35k | 181k | **219k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 19:11:34 | 19:12:12 | 0m38s | 0k | 1k | 34k | 144k | **180k** |
| ✅ K06 test-writer (fix) | 🔵 sonnet | 19:11:36 | 19:11:51 | 0m15s | 0k | 0k | 33k | 69k | **104k** |
| ✅ integrate Verify | 🟢 haiku | 19:12:20 | 19:12:34 | 0m14s | 0k | 0k | 28k | 60k | **90k** |
| ✅ verifier round 2 | 🟢 haiku | 19:12:37 | 19:34:05 | 21m27s | 0k | 4k | 62k | 36k | **103k** |
| ✅ K17 implementer (fix) | 🔵 sonnet | 19:34:06 | 19:34:33 | 0m26s | 0k | 1k | 35k | 100k | **138k** |
| ✅ K16 implementer (fix) | 🔵 sonnet | 19:34:08 | 19:34:38 | 0m29s | 0k | 1k | 41k | 222k | **266k** |
| ✅ K14 implementer (fix) | 🔵 sonnet | 19:34:09 | 19:35:15 | 1m05s | 0k | 2k | 38k | 243k | **283k** |
| ✅ K07 test-writer (fix) | 🔵 sonnet | 19:34:11 | 19:37:01 | 2m50s | 0k | 3k | 43k | 286k | **333k** |
| ✅ integrate Verify | 🟢 haiku | 19:39:23 | 19:41:33 | 2m09s | 0k | 0k | 29k | 28k | **58k** |
| ✅ verifier round 3 | 🟢 haiku | 19:41:33 | 20:03:17 | 21m43s | 0k | 1k | 63k | 0k | **65k** |
| ✅ events T1.28 | 🟢 haiku | 20:03:17 | 20:03:26 | 0m09s | 0k | 2k | 31k | 29k | **63k** |

### 7. ticket-run · 2026-12-08 20:11:10 to 20:39:13 · ⏱️ 28m02s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:11:10 | 20:11:39 | 0m28s | 4 |
| Waves | | | not run | 0 |
| Verify | 20:11:39 | 20:33:22 | 21m42s | 1 |
| Review | 20:33:22 | 20:37:31 | 4m08s | 1 |
| Finish | 20:37:31 | 20:39:13 | 1m42s | 5 |

Tokens of this run: 0k · 53k · 544k · 5.07M · **5.67M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.28 | 🟢 haiku | 20:11:10 | 20:11:29 | 0m19s | 0k | 2k | 31k | 29k | **63k** |
| ✅ outline 1/3 T1.28 | 🟢 haiku | 20:11:29 | 20:11:38 | 0m08s | 0k | 1k | 29k | 30k | **60k** |
| ✅ outline 2/3 T1.28 | 🟢 haiku | 20:11:29 | 20:11:39 | 0m09s | 0k | 2k | 29k | 30k | **62k** |
| ✅ outline 3/3 T1.28 | 🟢 haiku | 20:11:29 | 20:11:38 | 0m08s | 0k | 2k | 29k | 30k | **61k** |
| ✅ verifier round 1 | 🟢 haiku | 20:11:39 | 20:33:22 | 21m42s | 0k | 0k | 66k | 29k | **95k** |
| ✅ reviewer round 1 | 🟣 opus | 20:33:22 | 20:37:31 | 4m08s | 0k | 23k | 154k | 4.15M | **4.33M** |
| ✅ events T1.28 | 🟢 haiku | 20:37:31 | 20:37:36 | 0m05s | 0k | 0k | 29k | 29k | **59k** |
| ✅ scribe T1.28 | 🟢 haiku | 20:37:37 | 20:38:01 | 0m24s | 0k | 6k | 45k | 155k | **206k** |
| ✅ explainer T1.28 | 🔵 sonnet | 20:37:37 | 20:39:04 | 1m26s | 0k | 13k | 73k | 521k | **608k** |
| ✅ docs check T1.28 1 | 🟢 haiku | 20:39:04 | 20:39:08 | 0m04s | 0k | 0k | 27k | 30k | **58k** |
| ✅ timings T1.28 | 🟢 haiku | 20:39:09 | 20:39:13 | 0m04s | 0k | 0k | 27k | 30k | **58k** |

### 8. ticket-run · 2026-12-08 20:39:55 to 20:40:48 · ⏱️ 0m53s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:39:55 | 20:40:24 | 0m29s | 4 |
| Waves | | | not run | 0 |
| Verify | 20:40:24 | 20:40:31 | 0m06s | 1 |
| Review | | | not run | 0 |
| Finish | 20:40:32 | 20:40:48 | 0m15s | 3 |

Tokens of this run: 0k · 10k · 209k · 271k · **490k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.28 | 🟢 haiku | 20:39:55 | 20:40:14 | 0m19s | 0k | 2k | 30k | 30k | **63k** |
| ✅ outline 1/3 T1.28 | 🟢 haiku | 20:40:15 | 20:40:22 | 0m07s | 0k | 1k | 29k | 30k | **60k** |
| ✅ outline 2/3 T1.28 | 🟢 haiku | 20:40:15 | 20:40:24 | 0m09s | 0k | 2k | 29k | 30k | **62k** |
| ✅ outline 3/3 T1.28 | 🟢 haiku | 20:40:15 | 20:40:23 | 0m08s | 0k | 2k | 29k | 30k | **61k** |
| ✅ verifier round 1 | 🟢 haiku | 20:40:24 | 20:40:31 | 0m06s | 0k | 0k | 33k | 61k | **95k** |
| ✅ events T1.28 | 🟢 haiku | 20:40:32 | 20:40:40 | 0m07s | 0k | 0k | 28k | 30k | **58k** |
| ✅ docs check T1.28 1 | 🟢 haiku | 20:40:41 | 20:40:45 | 0m04s | 0k | 0k | 0k | 57k | **58k** |
| 🔄 integrator finish T1.28 | 🔵 sonnet | 20:40:46 | 20:40:48 | 0m02s | 0k | 0k | 29k | 0k | **30k** |
<!-- /timings -->

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `backend/models/src/erp_models/schema/requests/github/vulnerability_case/creation.py`, `backend/models/src/erp_models/records/github/vulnerability_case/vulnerability_case.py`, `backend/devops/src/erp_devops/storage/github/vulnerability/vulnerability.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_creation.py`, `backend/models/tests/records/github/vulnerability_case/test_vulnerability_case.py` | `advisory` accepts any non-empty text, and `VulnerabilityRepository.update` puts it straight into the GitHub App's authenticated path `security-advisories/{key}` (creation.py validate_advisory line 47, vulnerability.py update). httpx resolves dot segments, so a stored advisory of `..` sends `PATCH /repos/<o>/<r>` instead of an advisory call. Starlette's `{advisory}` path parameter cannot hold `/`, and only maintainers can write, so this cannot be exploited today. Still, the model should accept only the GHSA form (`^GHSA(-[23456789cfghjmpqrvwx]{4}){3}$`, or a looser `^GHSA-[A-Za-z0-9-]+$`), and the repository should URL-encode the key. |
| `backend/devops/README.md` | The new 'Vulnerability cases' section is right, but older parts of the README now contradict it. In the entity table (line 252) the row still reads 'Vulnerability \| none (its case comes with T1.28) \| VulnerabilityRepository \| `create`'. It should list VulnerabilityCaseService with VulnerabilityCaseRepository and add `update` to VulnerabilityRepository. The folder tree (about lines 750-766) should name api/v1/vulnerability_case/, service/github/vulnerability_case.py, the new factory and job, and storage/github/vulnerability/{vulnerability,case}.py. |
| `backend/devops/src/erp_devops/api/lifespan.py`, `backend/devops/tests/api/test_lifespan_run.py` | A job task that ends on an exception its `_pass` does not catch dies silently. No more alerts are raised, nothing is logged until shutdown, and then `_stop` re-raises the error at the stop. Add a done-callback, or wrap `job.run()`, so that the failure is logged at ERROR when it happens. Add a test with a job whose run raises. |
| `docs/tickets/T1.28/PROGRESS.md`, `docs/tickets/T1.28/TICKET.md` | Record as assumptions three readings the code makes and that TICKET.md does not list. (1) BR-F25-15 says 'disclosed once fixed or after 90 days', but no disclosure is allowed before the fix: the 90 days only set a deadline that is alerted, in line with the E-F25-12 lifecycle and acceptance criterion 4. (2) A maintainer alert (FL-F25-06 E2) is a notice written to `data/vulnerability-notices.jsonl` plus the red near or passed marker on S-F25-22. No route reads the notices and nothing sends them. (3) The reporter is told through a REPORTER notice that is recorded only, and GitHub's own notice when the advisory is closed or published. |
| `backend/devops/src/erp_devops/storage/github/vulnerability/case.py`, `backend/devops/src/erp_devops/service/github/vulnerability_case.py` | `read`, `update` and `list` each parse the whole case file. `update` reads the history only to log a version number. Nothing serialises two transitions of the same case, so two concurrent disclosures could both pass `_check_transition`. Drop the read in `update` and add an asyncio lock per repository around read-check-append. Use an index once the case count grows. |
| `backend/models/tests/records/github/advisory/test_change.py`, `backend/models/tests/schema/requests/github/vulnerability_case/test_fix.py` | These two classes rename `test_none_becomes_the_default` (to `test_none_is_refused_...`) because every field is required. Keep the canonical name and assert the refusal in it, so the six-test set stays mechanically checkable. |
