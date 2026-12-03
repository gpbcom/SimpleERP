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

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.28` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 16:55:07 |
| ⏱️ **Overall ticket time** (first start to last activity) | **94h02m37s** |
| 🤖 Time with agents working (sum of runs) | 50m38s |
| ⏸️ Time between runs (approvals, fixes) | 93h11m58s |
| 🔁 Workflow runs | 2 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **14.93M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 43k · 214k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 271k | 908k | 4.75M | **5.93M** |
| 🔵 sonnet | 0k | 14k | 202k | 1.21M | **1.43M** |
| 🟣 opus | 0k | 252k | 374k | 6.94M | **7.57M** |
| **All models** | 0k | 538k | 1.48M | 12.90M | **14.93M** |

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

### 2. ticket-plan · 2026-12-02 16:20:25 to 16:55:07 · ⏱️ 34m41s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 16:20:25 | 16:21:58 | 1m32s | 2 |
| Check | 16:21:58 | 16:22:06 | 0m08s | 1 |
| Plan | 16:22:07 | 16:44:08 | 22m00s | 1 |
| Write | 16:44:08 | 16:55:07 | 10m58s | 2 |

Tokens of this run: 0k · 403k · 855k · 7.84M · **9.10M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.28 | 🟢 haiku | 16:20:25 | 16:20:31 | 0m05s | 0k | 0k | 25k | 27k | **53k** |
| ✅ ticket-writer T1.28 | 🔵 sonnet | 16:20:31 | 16:21:58 | 1m26s | 0k | 4k | 45k | 283k | **333k** |
| ✅ check TICKET.md T1.28 | 🟢 haiku | 16:21:58 | 16:22:06 | 0m08s | 0k | 0k | 25k | 28k | **54k** |
| ✅ planner T1.28 | 🟣 opus | 16:22:07 | 16:44:08 | 22m00s | 0k | 174k | 204k | 3.48M | **3.86M** |
| ✅ scribe T1.28 | 🟢 haiku | 16:44:08 | 16:55:03 | 10m55s | 0k | 223k | 528k | 4.02M | **4.77M** |
| 🔄 check PLAN.md T1.28 | 🟢 haiku | 16:55:03 | 16:55:07 | 0m03s | 0k | 0k | 26k | 0k | **27k** |
<!-- /timings -->
