# T1.17: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [UC-F25-05](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)
- [E-F25-04](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md)
- [FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md#errors)
- [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [S-F25-05 Study](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-05-study.md)
- [BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-28 19:00 | Plan written: 7 tasks, 3 waves | ⏳ | Awaiting approval |
| 2026-11-28 19:17 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-29 02:18 | Coordinator adds .github/scripts/feature_study/study_note.py to the harness backlog of pyproject.toml (planned before TKT-33, as for T1.10, T1.13, T1.14 and T1.15); K04 moves its module docstring into its class | 🧭 coordinator | 🟢 |
| 2026-11-29 02:20 | Coordinator moves the module docstring of study_note.py into its class docstring (K04 had planned a full erp_ci conversion before the file went on the backlog); conventions and feature-study tests pass | 🧭 coordinator | 🟢 |
| 2026-11-29 02:24 | Coordinator adds pyproject.toml to T1.17's tracked paths, so its backlog line for study_note.py is checked in the clean tree and ships in T1.17's commit | 🧭 coordinator | 🟢 |
| 2026-11-29 02:41 | Wave 1: 3 of 3 tasks done | workers | ✅ |
| 2026-11-29 02:41 | Integrate (Waves) | runner | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-29 02:41 | Wave 2: 2 of 2 tasks done | workers | ✅ |
| 2026-11-29 02:41 | Integrate (Waves) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-29 02:41 | Wave 3: 2 of 2 tasks done | workers | ✅ |
| 2026-11-29 02:41 | Verify 1 (7 not applicable) | verifier | ❌ 1 failures |
| 2026-11-29 02:41 | Verify 2 (7 not applicable) | verifier | ❌ 1 failures |
| 2026-11-29 02:41 | Integrate (Verify) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 02:41 | Verify 3 (7 not applicable) | verifier | ✅ passed |
| 2026-11-29 02:41 | Review 1 (full) | reviewer | ⚠️ 3 blocking, 5 follow-ups |
| 2026-11-29 02:41 | Integrate (Review) | runner | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-29 02:41 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 3 follow-ups |
| 2026-11-29 02:41 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-29 02:44 | Push approved after the code review (owner's standing approval of every P1 push) | 👤 person | 🟢 |
| 2026-11-29 02:48 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-29 02:48 | Verify 1 | verifier | ✅ passed |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.17` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-28 18:52:29 |
| 🕒 Last activity | 2026-11-29 02:48:48 |
| ⏱️ **Overall ticket time** (first start to last activity) | **7h56m19s** |
| 🤖 Time with agents working (sum of runs) | 51m02s |
| ⏸️ Time between runs (approvals, fixes) | 7h05m16s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **10.41M** |
| 📦 Context of a step's first call (smallest · median · largest) | 23k · 26k · 57k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 42k | 729k | 1.48M | **2.25M** |
| 🔵 sonnet | 0k | 87k | 600k | 3.58M | **4.27M** |
| 🟣 opus | 0k | 56k | 267k | 3.56M | **3.89M** |
| **All models** | 0k | 186k | 1.60M | 8.62M | **10.41M** |

### 1. ticket-plan · 2026-11-28 18:52:29 to 19:00:36 · ⏱️ 8m06s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:52:29 | 18:53:44 | 1m14s | 2 |
| Check | 18:53:44 | 18:53:49 | 0m04s | 1 |
| Plan | 18:53:49 | 18:59:39 | 5m49s | 1 |
| Write | 18:59:39 | 19:00:36 | 0m56s | 2 |

Tokens of this run: 0k · 56k · 406k · 3.21M · **3.67M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.17 | 🟢 haiku | 18:52:29 | 18:52:50 | 0m20s | 0k | 0k | 42k | 45k | **89k** |
| ✅ ticket-writer T1.17 | 🔵 sonnet | 18:52:50 | 18:53:44 | 0m53s | 0k | 7k | 86k | 658k | **752k** |
| ✅ check TICKET.md T1.17 | 🟢 haiku | 18:53:44 | 18:53:49 | 0m04s | 0k | 0k | 43k | 46k | **89k** |
| ✅ planner T1.17 | 🟣 opus | 18:53:49 | 18:59:39 | 5m49s | 0k | 34k | 119k | 2.22M | **2.37M** |
| ✅ scribe T1.17 | 🟢 haiku | 18:59:39 | 19:00:32 | 0m52s | 0k | 13k | 71k | 195k | **280k** |
| ✅ check PLAN.md T1.17 | 🟢 haiku | 19:00:32 | 19:00:36 | 0m03s | 0k | 0k | 43k | 46k | **90k** |

### 2. workflow · 2026-11-29 02:05:17 to 02:43:43 · ⏱️ 38m26s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Finish | 02:41:48 | 02:43:43 | 1m55s | 5 |
| Gate | 02:05:17 | 02:06:01 | 0m44s | 1 |
| Review | 02:28:54 | 02:41:48 | 12m53s | 6 |
| Verify | 02:14:31 | 02:28:54 | 14m23s | 7 |
| Waves | 02:06:02 | 02:14:30 | 8m27s | 10 |

Tokens of this run: 0k · 126k · 1.07M · 5.27M · **6.47M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.17 | 🟢 haiku | 02:05:17 | 02:06:01 | 0m44s | 0k | 2k | 29k | 24k | **56k** |
| ✅ K01 test-writer | 🔵 sonnet | 02:06:02 | 02:07:27 | 1m24s | 0k | 13k | 48k | 221k | **283k** |
| ✅ K02 test-writer | 🔵 sonnet | 02:06:04 | 02:07:09 | 1m05s | 0k | 8k | 43k | 365k | **418k** |
| ✅ K03 test-writer | 🔵 sonnet | 02:06:05 | 02:07:24 | 1m18s | 0k | 10k | 45k | 320k | **377k** |
| ✅ integrate Waves | 🟢 haiku | 02:07:33 | 02:07:41 | 0m07s | 0k | 0k | 23k | 26k | **50k** |
| ✅ K04 implementer | 🔵 sonnet | 02:07:42 | 02:09:38 | 1m55s | 0k | 15k | 49k | 471k | **537k** |
| ✅ K05 implementer | 🔵 sonnet | 02:07:44 | 02:10:53 | 3m09s | 0k | 4k | 42k | 361k | **408k** |
| ✅ integrate Waves | 🟢 haiku | 02:13:44 | 02:13:50 | 0m06s | 0k | 0k | 26k | 23k | **50k** |
| ✅ K06 doc-writer | 🟢 haiku | 02:13:52 | 02:14:17 | 0m25s | 0k | 3k | 40k | 171k | **215k** |
| ✅ K07 doc-writer | 🟢 haiku | 02:13:54 | 02:14:23 | 0m28s | 0k | 4k | 41k | 235k | **280k** |
| ✅ integrate Waves | 🟢 haiku | 02:14:24 | 02:14:30 | 0m06s | 0k | 0k | 23k | 26k | **50k** |
| ✅ verifier round 1 | 🟢 haiku | 02:14:31 | 02:17:04 | 2m33s | 0k | 1k | 28k | 53k | **82k** |
| ❌ K04 implementer (fix) | 🔵 sonnet | 02:17:05 | 02:17:34 | 0m28s | 0k | 2k | 42k | 141k | **185k** |
| ✅ verifier round 2 | 🟢 haiku | 02:17:35 | 02:20:04 | 2m28s | 0k | 0k | 3k | 78k | **82k** |
| ✅ K04 implementer (fix) | 🔵 sonnet | 02:20:05 | 02:20:42 | 0m36s | 0k | 2k | 30k | 164k | **197k** |
| ✅ integrate Verify | 🟢 haiku | 02:24:37 | 02:24:42 | 0m04s | 0k | 0k | 26k | 23k | **50k** |
| ✅ integrator Verify | 🔵 sonnet | 02:24:42 | 02:24:53 | 0m11s | 0k | 0k | 30k | 86k | **118k** |
| ✅ verifier round 3 | 🟢 haiku | 02:24:53 | 02:28:54 | 4m00s | 0k | 0k | 23k | 57k | **81k** |
| ✅ reviewer round 1 | 🟣 opus | 02:28:54 | 02:31:43 | 2m48s | 0k | 16k | 91k | 954k | **1.06M** |
| ✅ FIX-K05+K03 implementer (fix) | 🔵 sonnet | 02:31:45 | 02:32:13 | 0m28s | 0k | 3k | 37k | 98k | **139k** |
| ✅ FIX-K04+K01 implementer (fix) | 🔵 sonnet | 02:31:46 | 02:32:52 | 1m05s | 0k | 3k | 40k | 274k | **319k** |
| ✅ integrate Review | 🟢 haiku | 02:36:47 | 02:36:54 | 0m07s | 0k | 0k | 26k | 23k | **50k** |
| ✅ verifier after review 1 | 🟢 haiku | 02:36:55 | 02:40:43 | 3m48s | 0k | 0k | 28k | 53k | **81k** |
| ✅ reviewer round 2 | 🟣 opus | 02:40:44 | 02:41:48 | 1m03s | 0k | 5k | 57k | 388k | **451k** |
| ✅ events T1.17 | 🟢 haiku | 02:41:48 | 02:41:55 | 0m06s | 0k | 1k | 25k | 27k | **53k** |
| ✅ scribe T1.17 | 🟢 haiku | 02:41:55 | 02:42:17 | 0m22s | 0k | 5k | 38k | 130k | **174k** |
| ✅ explainer T1.17 | 🔵 sonnet | 02:41:55 | 02:43:33 | 1m38s | 0k | 14k | 75k | 413k | **503k** |
| ✅ docs check T1.17 1 | 🟢 haiku | 02:43:33 | 02:43:37 | 0m04s | 0k | 0k | 23k | 26k | **50k** |
| ✅ timings T1.17 | 🟢 haiku | 02:43:38 | 02:43:43 | 0m05s | 0k | 0k | 23k | 26k | **50k** |

### 3. workflow · 2026-11-29 02:44:19 to 02:48:48 · ⏱️ 4m28s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Finish | 02:48:37 | 02:48:48 | 0m11s | 3 |
| Gate | 02:44:19 | 02:44:55 | 0m35s | 1 |
| Verify | 02:44:55 | 02:48:36 | 3m41s | 1 |

Tokens of this run: 0k · 4k · 123k · 138k · **266k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.17 | 🟢 haiku | 02:44:19 | 02:44:55 | 0m35s | 0k | 3k | 26k | 27k | **57k** |
| ✅ verifier round 1 | 🟢 haiku | 02:44:55 | 02:48:36 | 3m41s | 0k | 0k | 23k | 57k | **81k** |
| ✅ events T1.17 | 🟢 haiku | 02:48:37 | 02:48:41 | 0m04s | 0k | 0k | 23k | 26k | **50k** |
| ✅ docs check T1.17 1 | 🟢 haiku | 02:48:42 | 02:48:46 | 0m03s | 0k | 0k | 23k | 26k | **50k** |
| 🔄 integrator finish T1.17 | 🔵 sonnet | 02:48:46 | 02:48:48 | 0m01s | 0k | 0k | 26k | 0k | **26k** |
<!-- /timings -->
