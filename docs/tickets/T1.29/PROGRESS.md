# T1.29: Public roadmap and module changelog, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-16](../../specs/02-functional/f25-devops-agents/data/e-f25-16-roadmap-item.md)
- [S-F25-25](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-25-public-roadmap.md)
- [S-F25-L16](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l16-roadmap-items.md)
- [UC-F25-25](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-25-read-the-public-roadmap.md)
- [Release and versioning](../../technical/delivery/release-and-versioning.md)
- [S-F25-28](../../specs/02-functional/f25-devops-agents/screens/07-roadmap-beta-and-credits/s-f25-28-module-changelog.md)
- [UC-F25-28](../../specs/02-functional/f25-devops-agents/use-cases/07-roadmap-beta-and-credits/uc-f25-28-follow-the-changelog-of-my-modules.md)
- [🔀 FL-F25-07 Roadmap, beta, credits and changelog](../../specs/02-functional/f25-devops-agents/flows/fl-f25-07-roadmap-beta-and-credits.md)
- [📏 BR-F25-18 The roadmap shows accepted tickets only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-18-the-roadmap-shows-accepted-tickets-only.md)
- [📏 BR-F25-21 The changelog shows installed modules only](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-21-the-changelog-shows-installed-modules-only.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [DevOps](../../technical/operations/devops.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:09 | Plan written: 27 tasks, 7 waves | planner | ⏳ Awaiting approval |
| 2026-11-28 19:18 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:11 | Plan brought to the built layout: routers api/http/ → api/v1/, wiring in AppFactory.build() (api/app_factory.py, AppLifespan, test_app_factory.py, openapi_before.json) instead of the never-built AppBuilder, backend/ paths → backend/devops/ and backend/ | 👤 person | 🟢 |
| 2026-12-01 18:40 | Plan paths brought to today's tree (moved .github/scripts and erp_ci classes in the TKT-33 shape, erp_models platform_config, skills check_ticket path) | 👤 person | 🟢 |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.29` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-28 19:09:05 |
| ⏱️ **Overall ticket time** (first start to last activity) | **16m36s** |
| 🤖 Time with agents working (sum of runs) | 16m36s |
| ⏸️ Time between runs (approvals, fixes) | 0m00s |
| 🔁 Workflow runs | 1 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **14.62M** |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 140k | 363k | 652k | **1.16M** |
| 🔵 sonnet | 0k | 41k | 323k | 3.03M | **3.39M** |
| 🟣 opus | 0k | 202k | 419k | 9.45M | **10.07M** |
| **All models** | 0k | 383k | 1.11M | 13.13M | **14.62M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:09:05 · ⏱️ 16m36s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:54:03 | 1m33s | 2 |
| Check | 18:54:03 | 18:54:07 | 0m04s | 1 |
| Plan | 18:54:09 | 19:06:50 | 12m40s | 1 |
| Write | 19:06:50 | 19:09:05 | 2m15s | 1 |

Tokens of this run: 0k · 383k · 1.11M · 13.13M · **14.62M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.29 | 🟢 haiku | 18:52:29 | 18:52:50 | 0m21s | 0k | 0k | 45k | 89k | **135k** |
| ✅ ticket-writer T1.29 | 🔵 sonnet | 18:52:51 | 18:54:03 | 1m12s | 0k | 41k | 323k | 3.03M | **3.39M** |
| ✅ check TICKET.md T1.29 | 🟢 haiku | 18:54:03 | 18:54:07 | 0m04s | 0k | 0k | 43k | 92k | **136k** |
| ✅ planner T1.29 | 🟣 opus | 18:54:09 | 19:06:50 | 12m40s | 0k | 202k | 419k | 9.45M | **10.07M** |
| 🔄 scribe T1.29 | 🟢 haiku | 19:06:50 | 19:09:05 | 2m15s | 0k | 139k | 274k | 470k | **884k** |
<!-- /timings -->
