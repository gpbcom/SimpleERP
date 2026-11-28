# T0.01: Mono-repo folders and workspaces, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Repository layout](../../technical/architecture/repository-layout.md)
- [D406 Back end](../../specs/06-decisions/technical/d406-back-end.md)
- [D407 Front end](../../specs/06-decisions/technical/d407-front-end.md)
- [Configuration](../../technical/architecture/configuration.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D415 Supply chain controls](../../specs/06-decisions/technical/d415-supply-chain-controls.md)
- [🏗️ Supply chain and licences](../../technical/security/supply-chain-and-licences.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:15 | Plan written: 14 tasks, 3 waves | scribe | ⏳ Awaiting approval |
| 2026-11-27 18:27 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 18:52 | Wave 1: 5 of 5 tasks done | workers | ✅ |
| 2026-11-27 18:52 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-27 18:52 | Wave 2: 7 of 7 tasks done | workers | ✅ |
| 2026-11-27 18:52 | Integrate (Waves) | integrator | ✅ 7 integrated, 0 blocked, not committed |
| 2026-11-27 18:52 | Wave 3: 2 of 2 tasks done | workers | ✅ |
| 2026-11-27 18:52 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 18:52 | Verify 1 (2 not applicable) | verifier | ❌ 9 failures |
| 2026-11-27 18:52 | Integrate (Verify) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 18:52 | Verify 2 (2 not applicable) | verifier | ✅ passed |
| 2026-11-27 18:52 | Review 1 (full) | reviewer | ✅ 0 blocking, 7 follow-ups |
| 2026-11-27 18:52 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 19:09 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 19:09 | Verify 1 (2 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| docs/tickets/T0.01/tests-evidences/ | Add a `uv sync --locked` evidence file for acceptance criterion 1, and consider adding that command to checks.py next to the pnpm install check. Owner: verifier (K06 done_when). |
| backend/models/pyproject.toml | Pin the `uv_build` backend exactly (`uv_build==0.12.21`) so that building erp_models is reproducible, or record why a range is accepted. Owner: K06. |
| README.md | Reword the Project structure paragraph: say that every folder listed in D438's first tickets exists and that `frontend/portals/` and `compose.e2e.yaml` come later. Owner: K12. |
| docs/technical/architecture/configuration.md | Add one line saying that today's root `conf/logger.yaml` moves into each service when services arrive (T0.06), or mark the per-service logger row as planned too. Owner: K13. |
| tests/layout/test_pnpm_workspace.py | In `test_the_engines_allow_node_22_only`, compare only the major numbers of engines.node, not every digit run, so that `^22.11` is accepted. Owner: K03. |
| pyproject.toml | Wrap the first line of the rewritten `[tool.uv]` comment, which is about 122 characters, at 120. Owner: K06. |
| tests/ci/detect_changes/test_repository_layout.py tests/layout/test_uv_workspace.py tests/layout/test_readme_quick_start.py | Drop the '# Standard library imports' group comments, as AGENT.md leaves them out of tests. Owner: K04, K02, K05. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.01` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-27 19:09:49 |
| ⏱️ **Overall ticket time** (first start to last activity) | **1h02m43s** |
| 🤖 Time with agents working (sum of runs) | 28m12s |
| ⏸️ Time between runs (approvals, fixes) | 34m30s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **13.19M** |
| 📦 Context of a step's first call (smallest · median · largest) | 34k · 37k · 52k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 50k | 1.02M | 2.44M | **3.51M** |
| 🔵 sonnet | 0k | 62k | 996k | 5.09M | **6.15M** |
| 🟣 opus | 0k | 56k | 238k | 3.24M | **3.53M** |
| **All models** | 0k | 170k | 2.25M | 10.76M | **13.19M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:15:36 · ⏱️ 8m30s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:43 | 0m37s | 2 |
| Check | 18:07:43 | 18:07:47 | 0m03s | 1 |
| Plan | 18:07:48 | 18:14:28 | 6m40s | 1 |
| Write | 18:14:28 | 18:15:36 | 1m08s | 2 |

Tokens of this run: 0k · 64k · 371k · 2.67M · **3.10M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.01 | 🟢 haiku | 18:07:05 | 18:07:11 | 0m06s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer T0.01 | 🔵 sonnet | 18:07:12 | 18:07:43 | 0m30s | 0k | 4k | 57k | 262k | **324k** |
| ✅ check TICKET.md T0.01 | 🟢 haiku | 18:07:43 | 18:07:47 | 0m03s | 0k | 0k | 35k | 38k | **74k** |
| ✅ planner T0.01 | 🟣 opus | 18:07:48 | 18:14:28 | 6m40s | 0k | 41k | 136k | 1.88M | **2.06M** |
| ✅ scribe T0.01 | 🟢 haiku | 18:14:28 | 18:15:32 | 1m04s | 0k | 17k | 71k | 404k | **493k** |
| ✅ check PLAN.md T0.01 | 🟢 haiku | 18:15:33 | 18:15:36 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-27 18:29:49 to 18:30:13 · ⏱️ 0m24s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 18:29:49 | 18:30:13 | 0m24s | 4 |
| Waves | | | not run | 0 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 3k · 152k · 145k · **301k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.01 | 🟢 haiku | 18:29:49 | 18:29:57 | 0m08s | 0k | 2k | 41k | 37k | **80k** |
| ✅ plan check T0.01 | 🟢 haiku | 18:29:57 | 18:30:01 | 0m04s | 0k | 0k | 37k | 34k | **72k** |
| ✅ start rule T0.01 | 🟢 haiku | 18:30:02 | 18:30:06 | 0m04s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.01 | 🔵 sonnet | 18:30:07 | 18:30:13 | 0m06s | 0k | 0k | 39k | 36k | **76k** |

### 3. ticket-run · 2026-11-27 18:37:10 to 18:54:28 · ⏱️ 17m17s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 18:37:10 | 18:37:46 | 0m35s | 4 |
| Waves | 18:37:48 | 18:41:53 | 4m05s | 17 |
| Verify | 18:41:54 | 18:49:48 | 7m54s | 5 |
| Review | 18:49:50 | 18:52:32 | 2m42s | 1 |
| Finish | 18:52:33 | 18:54:28 | 1m54s | 4 |

Tokens of this run: 0k · 95k · 1.42M · 7.49M · **9.01M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.01 | 🟢 haiku | 18:37:10 | 18:37:22 | 0m11s | 0k | 2k | 41k | 117k | **161k** |
| ✅ plan check T0.01 | 🟢 haiku | 18:37:22 | 18:37:26 | 0m03s | 0k | 0k | 36k | 34k | **71k** |
| ✅ start rule T0.01 | 🟢 haiku | 18:37:26 | 18:37:31 | 0m05s | 0k | 0k | 34k | 36k | **71k** |
| ✅ integrator prepare T0.01 | 🔵 sonnet | 18:37:32 | 18:37:46 | 0m14s | 0k | 0k | 38k | 74k | **114k** |
| ✅ K01 test-writer | 🔵 sonnet | 18:37:48 | 18:38:24 | 0m36s | 0k | 3k | 44k | 249k | **297k** |
| ✅ K02 test-writer | 🔵 sonnet | 18:37:49 | 18:38:31 | 0m41s | 0k | 3k | 40k | 257k | **301k** |
| ✅ K03 test-writer | 🔵 sonnet | 18:37:51 | 18:38:24 | 0m32s | 0k | 3k | 40k | 212k | **256k** |
| ✅ K04 test-writer | 🔵 sonnet | 18:37:53 | 18:38:23 | 0m30s | 0k | 3k | 42k | 267k | **313k** |
| ✅ K05 test-writer | 🔵 sonnet | 18:37:55 | 18:38:24 | 0m29s | 0k | 3k | 41k | 257k | **301k** |
| ✅ integrator Waves | 🔵 sonnet | 18:38:35 | 18:38:53 | 0m17s | 0k | 0k | 35k | 119k | **155k** |
| ✅ K06 implementer | 🔵 sonnet | 18:38:55 | 18:39:32 | 0m37s | 0k | 3k | 48k | 326k | **378k** |
| ✅ K07 implementer | 🔵 sonnet | 18:38:56 | 18:39:35 | 0m39s | 0k | 3k | 40k | 304k | **347k** |
| ✅ K08 implementer | 🔵 sonnet | 18:38:57 | 18:39:40 | 0m42s | 0k | 2k | 40k | 257k | **300k** |
| ✅ K09 implementer | 🔵 sonnet | 18:38:59 | 18:39:16 | 0m17s | 0k | 1k | 37k | 126k | **165k** |
| ✅ K10 frontend-implementer | 🔵 sonnet | 18:39:00 | 18:40:38 | 1m37s | 0k | 6k | 52k | 843k | **903k** |
| ✅ K11 frontend-implementer | 🔵 sonnet | 18:39:02 | 18:39:28 | 0m26s | 0k | 2k | 40k | 253k | **296k** |
| ✅ K12 doc-writer | 🟢 haiku | 18:39:04 | 18:39:34 | 0m30s | 0k | 4k | 62k | 430k | **497k** |
| ✅ integrator Waves | 🔵 sonnet | 18:40:40 | 18:41:01 | 0m20s | 0k | 0k | 35k | 119k | **155k** |
| ✅ K13 doc-writer | 🟢 haiku | 18:41:02 | 18:41:37 | 0m34s | 0k | 3k | 40k | 168k | **212k** |
| ✅ K14 doc-writer | 🟢 haiku | 18:41:04 | 18:41:33 | 0m29s | 0k | 4k | 41k | 258k | **304k** |
| ✅ integrator Waves | 🔵 sonnet | 18:41:43 | 18:41:53 | 0m09s | 0k | 0k | 35k | 79k | **115k** |
| ✅ verifier round 1 | 🟢 haiku | 18:41:54 | 18:47:54 | 6m00s | 0k | 1k | 79k | 35k | **116k** |
| ❌ FIX-K07+K12+K11+K08+K09 implementer (fix) | 🔵 sonnet | 18:47:55 | 18:48:28 | 0m32s | 0k | 1k | 45k | 169k | **216k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 18:47:57 | 18:48:18 | 0m21s | 0k | 1k | 43k | 122k | **168k** |
| ✅ integrator Verify | 🔵 sonnet | 18:48:29 | 18:48:39 | 0m10s | 0k | 0k | 41k | 116k | **159k** |
| ✅ verifier round 2 | 🟢 haiku | 18:48:41 | 18:49:48 | 1m07s | 0k | 0k | 34k | 77k | **112k** |
| ✅ reviewer round 1 | 🟣 opus | 18:49:50 | 18:52:32 | 2m42s | 0k | 14k | 102k | 1.35M | **1.47M** |
| ✅ scribe T0.01 | 🟢 haiku | 18:52:33 | 18:53:02 | 0m29s | 0k | 6k | 52k | 232k | **290k** |
| ✅ explainer T0.01 | 🔵 sonnet | 18:52:33 | 18:54:17 | 1m44s | 0k | 14k | 77k | 510k | **602k** |
| ✅ docs check T0.01 1 | 🟢 haiku | 18:54:17 | 18:54:21 | 0m03s | 0k | 0k | 36k | 34k | **71k** |
| ✅ scribe T0.01 (timings) | 🟢 haiku | 18:54:23 | 18:54:28 | 0m04s | 0k | 0k | 34k | 41k | **76k** |

### 4. ticket-run · 2026-11-27 19:07:48 to 19:09:49 · ⏱️ 2m00s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:07:48 | 19:08:23 | 0m34s | 4 |
| Waves | | | not run | 0 |
| Verify | 19:08:23 | 19:09:10 | 0m46s | 1 |
| Review | | | not run | 0 |
| Finish | 19:09:10 | 19:09:49 | 0m38s | 3 |

Tokens of this run: 0k · 6k · 305k · 461k · **774k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.01 | 🟢 haiku | 19:07:48 | 19:08:00 | 0m12s | 0k | 2k | 42k | 78k | **124k** |
| ✅ plan check T0.01 | 🟢 haiku | 19:08:00 | 19:08:04 | 0m03s | 0k | 0k | 37k | 34k | **72k** |
| ✅ start rule T0.01 | 🟢 haiku | 19:08:04 | 19:08:09 | 0m05s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.01 | 🔵 sonnet | 19:08:10 | 19:08:23 | 0m12s | 0k | 0k | 40k | 76k | **117k** |
| ✅ verifier round 1 | 🟢 haiku | 19:08:23 | 19:09:10 | 0m46s | 0k | 0k | 38k | 36k | **75k** |
| ✅ scribe T0.01 | 🟢 haiku | 19:09:10 | 19:09:19 | 0m08s | 0k | 1k | 41k | 118k | **161k** |
| ✅ docs check T0.01 1 | 🟢 haiku | 19:09:19 | 19:09:23 | 0m04s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator finish T0.01 | 🔵 sonnet | 19:09:23 | 19:09:49 | 0m25s | 0k | 0k | 35k | 41k | **77k** |
<!-- /timings -->
