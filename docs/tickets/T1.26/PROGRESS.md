# T1.26: Request status, notifications and votes, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)
- [UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [E-F25-14](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [🔀 FL-F25-05 Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10 Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [D432 DevOps agents coverage](../../specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md)
- [D482 F25 gaps and improvements](../../specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#requirement)
- [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:13 | Plan written: 44 tasks, 9 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:11 | Plan brought to the built layout: routers api/http/ → api/v1/, wiring in AppFactory.build() (api/app_factory.py, AppLifespan, test_app_factory.py, openapi_before.json) instead of the never-built AppBuilder, backend/ paths → backend/devops/ and backend/ | 👤 person | 🟢 |
| 2026-12-01 18:40 | Plan paths brought to today's tree (moved .github/scripts and erp_ci classes in the TKT-33 shape, erp_models platform_config, skills check_ticket path) | 👤 person | 🟢 |
| 2026-12-02 16:14 | Integrate (Waves) | runner | ✅ 16 integrated, 0 blocked, not committed |
| 2026-12-02 16:14 | Wave 1: 16 of 17 tasks done | workers | ❌ |
| 2026-12-02 16:14 | Stopped in wave 1: K17 not done | workflow | ❌ |
| 2026-12-02 16:36 | Plan written: 19 tasks, 9 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-02 16:37 | Plan check failed: 42 problems | ticket-plan | ⚠️ |
| 2026-12-02 16:38 | 2026-12-02 16:42\|Plan check failed: the planner named its 19 tasks t01-… instead of K<nn>. The main session renamed them K01 to K19, keeping each number, its files and its dependencies. check_plan, check_plan_paths and ticket_refs now pass | main session | 🟢 |
| 2026-12-02 16:56 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.26` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 16:36:41 |
| ⏱️ **Overall ticket time** (first start to last activity) | **93h44m11s** |
| 🤖 Time with agents working (sum of runs) | 49m33s |
| ⏸️ Time between runs (approvals, fixes) | 92h54m37s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **24.89M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 28k · 100k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 156k | 716k | 1.39M | **2.26M** |
| 🔵 sonnet | 0k | 357k | 1.38M | 14.15M | **15.88M** |
| 🟣 opus | 0k | 213k | 336k | 6.19M | **6.74M** |
| **All models** | 0k | 727k | 2.43M | 21.73M | **24.89M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:14:06 · ⏱️ 21m37s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:57 | 1m28s | 2 |
| Check | 18:53:58 | 18:54:11 | 0m13s | 3 |
| Plan | 18:54:12 | 19:11:11 | 16m58s | 1 |
| Write | 19:11:11 | 19:14:06 | 2m55s | 2 |

Tokens of this run: 0k · 188k · 633k · 5.21M · **6.03M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.26 | 🟢 haiku | 18:52:29 | 18:52:51 | 0m21s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.26 | 🔵 sonnet | 18:52:51 | 18:53:57 | 1m06s | 0k | 10k | 86k | 751k | **848k** |
| ✅ check TICKET.md T1.26 | 🟢 haiku | 18:53:58 | 18:54:02 | 0m04s | 0k | 0k | 43k | 46k | **90k** |
| ✅ ticket-writer fix T1.26 | 🔵 sonnet | 18:54:02 | 18:54:08 | 0m06s | 0k | 0k | 47k | 104k | **153k** |
| ✅ check TICKET.md T1.26 | 🟢 haiku | 18:54:08 | 18:54:11 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.26 | 🟣 opus | 18:54:12 | 19:11:11 | 16m58s | 0k | 119k | 170k | 3.60M | **3.89M** |
| ✅ scribe T1.26 | 🟢 haiku | 19:11:11 | 19:14:02 | 2m50s | 0k | 56k | 154k | 525k | **736k** |
| ✅ check PLAN.md T1.26 | 🟢 haiku | 19:14:02 | 19:14:06 | 0m04s | 0k | 0k | 43k | 92k | **136k** |

### 2. ticket-run · 2026-12-02 16:03:32 to 16:14:40 · ⏱️ 11m08s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 16:03:32 | 16:07:05 | 3m33s | 3 |
| Waves | 16:07:07 | 16:14:40 | 7m32s | 20 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 365k · 1.34M · 13.43M · **15.13M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.26 | 🟢 haiku | 16:03:32 | 16:04:02 | 0m30s | 0k | 3k | 34k | 60k | **97k** |
| ✅ gate T1.26 | 🟢 haiku | 16:04:05 | 16:04:41 | 0m36s | 0k | 3k | 8k | 121k | **132k** |
| ✅ gate T1.26 | 🟢 haiku | 16:06:08 | 16:07:05 | 0m56s | 0k | 12k | 36k | 29k | **78k** |
| ✅ K01 test-writer | 🔵 sonnet | 16:07:07 | 16:10:09 | 3m01s | 0k | 29k | 68k | 539k | **637k** |
| ✅ K02 test-writer | 🔵 sonnet | 16:07:09 | 16:09:23 | 2m13s | 0k | 19k | 59k | 509k | **588k** |
| ✅ K03 test-writer | 🔵 sonnet | 16:07:12 | 16:09:30 | 2m18s | 0k | 21k | 56k | 505k | **582k** |
| ✅ K04 test-writer | 🔵 sonnet | 16:07:14 | 16:10:02 | 2m48s | 0k | 23k | 83k | 907k | **1.01M** |
| ✅ K05 test-writer | 🔵 sonnet | 16:07:17 | 16:09:36 | 2m19s | 0k | 21k | 61k | 491k | **575k** |
| ✅ K06 test-writer | 🔵 sonnet | 16:07:19 | 16:09:34 | 2m14s | 0k | 16k | 57k | 556k | **631k** |
| ✅ K07 test-writer | 🔵 sonnet | 16:07:21 | 16:09:15 | 1m54s | 0k | 14k | 54k | 508k | **578k** |
| ✅ K08 test-writer | 🔵 sonnet | 16:07:24 | 16:08:54 | 1m29s | 0k | 9k | 46k | 604k | **659k** |
| ✅ K09 test-writer | 🔵 sonnet | 16:08:56 | 16:12:14 | 3m17s | 0k | 29k | 76k | 745k | **851k** |
| ✅ K10 test-writer | 🔵 sonnet | 16:09:18 | 16:12:03 | 2m45s | 0k | 24k | 67k | 792k | **884k** |
| ✅ K11 test-writer | 🔵 sonnet | 16:09:26 | 16:11:12 | 1m46s | 0k | 14k | 58k | 507k | **580k** |
| ✅ K12 test-writer | 🔵 sonnet | 16:09:34 | 16:11:28 | 1m54s | 0k | 14k | 62k | 762k | **839k** |
| ✅ K13 test-writer | 🔵 sonnet | 16:09:37 | 16:13:31 | 3m53s | 0k | 32k | 95k | 1.41M | **1.54M** |
| ✅ K14 test-writer | 🔵 sonnet | 16:09:40 | 16:12:50 | 3m09s | 0k | 23k | 100k | 1.33M | **1.46M** |
| ✅ K15 test-writer | 🔵 sonnet | 16:10:05 | 16:13:39 | 3m34s | 0k | 27k | 101k | 1.58M | **1.70M** |
| ✅ K16 test-writer | 🔵 sonnet | 16:10:11 | 16:12:49 | 2m37s | 0k | 19k | 89k | 1.15M | **1.25M** |
| ❌ K17 test-writer | 🔵 sonnet | 16:11:20 | 16:11:52 | 0m32s | 0k | 2k | 35k | 238k | **276k** |
| ❌ K17 test-writer | 🔵 sonnet | 16:13:41 | 16:13:57 | 0m16s | 0k | 0k | 27k | 34k | **62k** |
| ✅ integrate Waves | 🟢 haiku | 16:13:58 | 16:14:34 | 0m36s | 0k | 0k | 28k | 25k | **54k** |
| ✅ events T1.26 | 🟢 haiku | 16:14:34 | 16:14:40 | 0m05s | 0k | 0k | 26k | 28k | **56k** |

### 3. ticket-plan · 2026-12-02 16:19:52 to 16:36:41 · ⏱️ 16m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 16:19:52 | 16:20:33 | 0m40s | 2 |
| Check | 16:20:33 | 16:20:41 | 0m08s | 1 |
| Plan | 16:20:41 | 16:33:00 | 12m19s | 1 |
| Write | 16:33:00 | 16:36:41 | 3m40s | 2 |

Tokens of this run: 0k · 172k · 459k · 3.08M · **3.72M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.26 | 🟢 haiku | 16:19:52 | 16:19:58 | 0m05s | 0k | 0k | 25k | 27k | **53k** |
| ✅ ticket-writer T1.26 | 🔵 sonnet | 16:19:58 | 16:20:33 | 0m34s | 0k | 2k | 39k | 124k | **166k** |
| ✅ check TICKET.md T1.26 | 🟢 haiku | 16:20:33 | 16:20:41 | 0m08s | 0k | 0k | 25k | 28k | **54k** |
| ✅ planner T1.26 | 🟣 opus | 16:20:41 | 16:33:00 | 12m19s | 0k | 93k | 165k | 2.59M | **2.85M** |
| ✅ scribe T1.26 | 🟢 haiku | 16:33:00 | 16:36:37 | 3m36s | 0k | 75k | 179k | 308k | **563k** |
| 🔄 check PLAN.md T1.26 | 🟢 haiku | 16:36:37 | 16:36:41 | 0m03s | 0k | 0k | 22k | 2k | **26k** |
<!-- /timings -->
