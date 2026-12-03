# T1.30: Beta programme on a sandbox copy: progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-17](../../specs/02-functional/f25-devops-agents/data/e-f25-17-beta-enrolment.md)
- [S-F25-26](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-26-beta-programme.md)
- [S-F25-L17](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l17-beta-enrolments.md)
- [UC-F25-26](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-26-join-the-beta-programme.md)
- [🔀 FL-F25-07: Roadmap, beta, credits and changelog](../../specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- [📏 BR-F25-19: Betas run on a sandbox copy only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-19-betas-run-on-a-sandbox-copy-only.md)
- [📏 BR-F25-04: Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-13: Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📜 D544: Benchmark gaps of F25 DevOps agents](../../specs/06-decisions/f25-devops-agents/d544-benchmark-gaps-f25-devops-agents.md)
- [📌 REQ-T09-07: Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
- [📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:05 | Plan written: 22 tasks, 7 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:18 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:11 | Plan brought to the built layout: routers api/http/ → api/v1/, wiring in AppFactory.build() (api/app_factory.py, AppLifespan, test_app_factory.py, openapi_before.json) instead of the never-built AppBuilder, backend/ paths → backend/devops/ and backend/ | 👤 person | 🟢 |
| 2026-12-02 16:38 | Plan written: 18 tasks, 8 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-02 16:40 | Re-plan: the scribe kept the old approved plan (TKT-11). The main session wrote the planner graph of run wf_146b7356-090 into PLAN.md, its ids renamed K01 to K18 in plan order. Awaiting approval. The old plan is kept in the session scratchpad | main session | 🟡 |
| 2026-12-03 11:19 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.30` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 16:38:33 |
| ⏱️ **Overall ticket time** (first start to last activity) | **93h46m04s** |
| 🤖 Time with agents working (sum of runs) | 31m06s |
| ⏸️ Time between runs (approvals, fixes) | 93h14m58s |
| 🔁 Workflow runs | 2 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **7.56M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 43k · 149k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 41k | 528k | 1.05M | **1.62M** |
| 🔵 sonnet | 0k | 11k | 184k | 984k | **1.18M** |
| 🟣 opus | 0k | 185k | 299k | 4.28M | **4.76M** |
| **All models** | 0k | 238k | 1.01M | 6.31M | **7.56M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:05:27 · ⏱️ 12m58s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:54 | 1m24s | 2 |
| Check | 18:53:54 | 18:54:11 | 0m17s | 3 |
| Plan | 18:54:11 | 19:03:33 | 9m21s | 1 |
| Write | 19:03:33 | 19:05:27 | 1m54s | 2 |

Tokens of this run: 0k · 109k · 561k · 3.19M · **3.86M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.30 | 🟢 haiku | 18:52:29 | 18:52:50 | 0m20s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.30 | 🔵 sonnet | 18:52:50 | 18:53:54 | 1m03s | 0k | 9k | 105k | 748k | **863k** |
| ✅ check TICKET.md T1.30 | 🟢 haiku | 18:53:54 | 18:53:59 | 0m05s | 0k | 0k | 44k | 92k | **137k** |
| ✅ ticket-writer fix T1.30 | 🔵 sonnet | 18:54:01 | 18:54:07 | 0m06s | 0k | 0k | 47k | 104k | **152k** |
| ✅ check TICKET.md T1.30 | 🟢 haiku | 18:54:08 | 18:54:11 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.30 | 🟣 opus | 18:54:11 | 19:03:33 | 9m21s | 0k | 63k | 124k | 1.83M | **2.01M** |
| ✅ scribe T1.30 | 🟢 haiku | 19:03:33 | 19:05:24 | 1m51s | 0k | 34k | 110k | 276k | **421k** |
| ✅ check PLAN.md T1.30 | 🟢 haiku | 19:05:24 | 19:05:27 | 0m02s | 0k | 0k | 43k | 46k | **90k** |

### 2. ticket-plan · 2026-12-02 16:20:25 to 16:38:33 · ⏱️ 18m08s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 16:20:25 | 16:21:04 | 0m38s | 2 |
| Check | 16:21:04 | 16:21:13 | 0m09s | 1 |
| Plan | 16:21:13 | 16:37:35 | 16m21s | 1 |
| Write | 16:37:35 | 16:38:33 | 0m58s | 2 |

Tokens of this run: 0k · 128k · 450k · 3.12M · **3.70M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.30 | 🟢 haiku | 16:20:25 | 16:20:31 | 0m05s | 0k | 0k | 25k | 27k | **53k** |
| ✅ ticket-writer T1.30 | 🔵 sonnet | 16:20:32 | 16:21:04 | 0m32s | 0k | 1k | 31k | 132k | **165k** |
| ✅ check TICKET.md T1.30 | 🟢 haiku | 16:21:04 | 16:21:13 | 0m09s | 0k | 0k | 25k | 28k | **54k** |
| ✅ planner T1.30 | 🟣 opus | 16:21:13 | 16:37:35 | 16m21s | 0k | 122k | 175k | 2.45M | **2.75M** |
| ✅ scribe T1.30 | 🟢 haiku | 16:37:35 | 16:38:30 | 0m54s | 0k | 2k | 170k | 480k | **653k** |
| 🔄 check PLAN.md T1.30 | 🟢 haiku | 16:38:30 | 16:38:33 | 0m03s | 0k | 0k | 22k | 2k | **26k** |
<!-- /timings -->
