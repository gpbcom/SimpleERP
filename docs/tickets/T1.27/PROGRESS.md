# T1.27: Requests through MCP and A2A, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [MCP](../../technical/interfaces/mcp.md#target-design-specified-in-gh-2-not-built-yet)
- [A2A](../../technical/interfaces/a2a.md#target-design-specified-in-gh-2-not-built-yet)
- [D412](../../specs/06-decisions/technical/d412-a2a-agents.md)
- [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
- [📝 UC-F25-14: Follow my request's status](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [📝 UC-F25-16: Offer the feature factory for a custom need](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [📝 UC-F25-24: Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F3-34: All capabilities via the AI assistant](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
- [📏 BR-F25-09: The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10: Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17: Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [🗄️ E-F25-01: Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗄️ E-F25-09: Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗄️ E-F25-14: Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [🔀 FL-F25-05: Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📜 D411: MCP server and client](../../specs/06-decisions/technical/d411-mcp-server-and-client.md)
- [S-F25-20](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:08 | Plan written: 25 tasks, 8 waves | scribe | ⏳ Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-01 18:11 | Plan brought to the built layout: routers api/http/ → api/v1/, wiring in AppFactory.build() (api/app_factory.py, AppLifespan, test_app_factory.py, openapi_before.json) instead of the never-built AppBuilder, backend/ paths → backend/devops/ and backend/ | 👤 person | 🟢 |
| 2026-12-02 16:43 | Plan written: 28 tasks, 8 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-02 16:43 | Plan check failed: 2 problems | ticket-plan | ⚠️ |
| 2026-12-02 16:44 | Plan check failed: K21 had no done_when and an empty interface field. The main session copied K21 interface from its own brief and gave it the done_when of its sibling tasks K18 and K20 (its tests, ruff, mypy). check_plan now passes | main session | 🟢 |
| 2026-12-02 16:56 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.27` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-12-02 16:43:16 |
| ⏱️ **Overall ticket time** (first start to last activity) | **93h50m47s** |
| 🤖 Time with agents working (sum of runs) | 39m22s |
| ⏸️ Time between runs (approvals, fixes) | 93h11m24s |
| 🔁 Workflow runs | 2 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **10.34M** |
| 📦 Context of a step's first call (smallest · median · largest) | 25k · 43k · 112k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 130k | 572k | 1.70M | **2.40M** |
| 🔵 sonnet | 0k | 14k | 155k | 999k | **1.17M** |
| 🟣 opus | 0k | 214k | 352k | 6.21M | **6.77M** |
| **All models** | 0k | 358k | 1.08M | 8.90M | **10.34M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:09:00 · ⏱️ 16m31s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:54:06 | 1m37s | 2 |
| Check | 18:54:06 | 18:54:25 | 0m18s | 3 |
| Plan | 18:54:25 | 19:06:45 | 12m19s | 1 |
| Write | 19:06:45 | 19:09:00 | 2m15s | 2 |

Tokens of this run: 0k · 140k · 582k · 4.21M · **4.93M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.27 | 🟢 haiku | 18:52:29 | 18:52:58 | 0m29s | 0k | 0k | 43k | 91k | **135k** |
| ✅ ticket-writer T1.27 | 🔵 sonnet | 18:53:01 | 18:54:06 | 1m05s | 0k | 10k | 76k | 768k | **854k** |
| ✅ check TICKET.md T1.27 | 🟢 haiku | 18:54:06 | 18:54:10 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ ticket-writer fix T1.27 | 🔵 sonnet | 18:54:10 | 18:54:21 | 0m10s | 0k | 1k | 47k | 104k | **153k** |
| ✅ check TICKET.md T1.27 | 🟢 haiku | 18:54:21 | 18:54:25 | 0m03s | 0k | 0k | 43k | 46k | **90k** |
| ✅ planner T1.27 | 🟣 opus | 18:54:25 | 19:06:45 | 12m19s | 0k | 85k | 157k | 2.25M | **2.49M** |
| ✅ scribe T1.27 | 🟢 haiku | 19:06:45 | 19:08:55 | 2m10s | 0k | 40k | 126k | 808k | **975k** |
| ✅ check PLAN.md T1.27 | 🟢 haiku | 19:08:55 | 19:09:00 | 0m04s | 0k | 0k | 43k | 92k | **136k** |

### 2. ticket-plan · 2026-12-02 16:20:25 to 16:43:16 · ⏱️ 22m50s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 16:20:25 | 16:21:07 | 0m41s | 2 |
| Check | 16:21:07 | 16:21:15 | 0m07s | 1 |
| Plan | 16:21:15 | 16:39:01 | 17m45s | 1 |
| Write | 16:39:01 | 16:43:16 | 4m15s | 2 |

Tokens of this run: 0k · 218k · 497k · 4.69M · **5.41M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.27 | 🟢 haiku | 16:20:25 | 16:20:32 | 0m06s | 0k | 0k | 25k | 27k | **53k** |
| ✅ ticket-writer T1.27 | 🔵 sonnet | 16:20:32 | 16:21:07 | 0m34s | 0k | 2k | 31k | 127k | **160k** |
| ✅ check TICKET.md T1.27 | 🟢 haiku | 16:21:07 | 16:21:15 | 0m07s | 0k | 0k | 25k | 28k | **54k** |
| ✅ planner T1.27 | 🟣 opus | 16:21:15 | 16:39:01 | 17m45s | 0k | 128k | 194k | 3.96M | **4.28M** |
| ✅ scribe T1.27 | 🟢 haiku | 16:39:01 | 16:43:13 | 4m11s | 0k | 86k | 197k | 553k | **837k** |
| 🔄 check PLAN.md T1.27 | 🟢 haiku | 16:43:13 | 16:43:16 | 0m03s | 0k | 0k | 23k | 2k | **27k** |
<!-- /timings -->
