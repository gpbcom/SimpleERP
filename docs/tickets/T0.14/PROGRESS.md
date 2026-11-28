# T0.14: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Repository layout](../../technical/architecture/repository-layout.md#target-design-specified-in-gh-2-not-built-yet)
- [Back end](../../technical/architecture/backend.md#target-design-specified-in-gh-2-not-built-yet)
- [REQ-T05-03](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)
- [D122](../../specs/06-decisions/ux/d122-error-message-standard.md)
- [D419](../../specs/06-decisions/technical/d419-ci-cd-and-registry.md)
- [📌 REQ-T01-02: The company context at every layer](../../specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)
- [📜 D406: Back end](../../specs/06-decisions/technical/d406-back-end.md)
- [📜 D438: Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [Repository layout](../../technical/architecture/repository-layout.md)
- [Back end](../../technical/architecture/backend.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:17 | Plan written: 19 tasks, 6 waves | ⏳ planner | ⏳ Awaiting approval |
| 2026-11-27 18:28 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 19:40 | Plan change: no cli module, regular FastAPI application (owner decision) | 👤 person | 🟢 Approved |
| 2026-11-27 23:29 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 8 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 2: 3 of 3 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 3 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 3: 4 of 4 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 4 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 4: 2 of 2 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 6: 2 blocking file(s) sent to their owners: backend/services/platform/src/erp_platform/api/http/app_builder.py, backend/services/platform/tests/api/test_app_factory.py | workers | 🔁 |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Wave 6: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 23:29 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 23:29 | Verify 1 | verifier | ❌ 2 failures |
| 2026-11-27 23:29 | Verify 2 (3 not applicable) | verifier | ❌ 2 failures |
| 2026-11-27 23:29 | Verify 3 (3 not applicable) | verifier | ❌ 2 failures |
| 2026-11-27 23:29 | Stopped: checks failing. Open failures: pytest backend/services/platform in backend/services/platform/tests/image/test_image.py (3 failed: test_a_call_without_a_company_is_refused_as_problem_json, test_the_health_call_answers_ok_after_the_start, test_the_container_is_still_running_after_the_calls; AssertionError at test_image.py:44, class-scoped fixture set as instance attribute); pytest backend/services/platform in uv.lock (the image build failed at COPY pyproject.toml uv.lock .python-version, the same 3 failures reported) | verifier | ❌ |
| 2026-11-27 23:29 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.14 continues it | scribe | ⚠️ |
| 2026-11-27 23:33 | Plan change: new task K20 copies erp_context's refusal catalogue into the image (the service exited at startup on SERefusalCatalogUnreadable, so every image test timed out; the fix rounds went to the test and to uv.lock, which are right) | 👤 person (P0 standing order) | 🟢 Approved |
| 2026-11-27 23:34 | Wave 7: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 23:34 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 23:34 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-27 23:34 | Review 1 (full) | reviewer | ✅ 0 blocking, 9 follow-ups |
| 2026-11-27 23:34 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 23:37 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 23:37 | Verify 1 (3 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| backend/services/platform/src/erp_platform/service/problems/problem_service.py backend/services/platform/src/erp_platform/models/problems/problem_details.py backend/services/platform/tests/service/problems/test_problem_service.py backend/services/platform/tests/models/problems/test_problem_details.py | problem_service.py:64 builds ProblemDetails from title and why only. The catalogue's action and reference keys are dropped, but the context refusals of erp_context do return action and reference. Add action and reference to ProblemDetails, fill them from the catalogue entry, and test them. AC3 is still met, because the D122 code is in the body. Owner: the models and service tasks. |
| backend/services/platform/src/erp_platform/api/http/problem_handler.py backend/services/platform/tests/api/http/test_problem_handler.py | problem_handler.py:101 maps every HTTP status other than 404 and 405 (400, 401, 403, 409...) to PLATFORM-INTERNAL-01 while keeping the 4xx status. That mislabels a client error as an internal one. No route raises such an HTTPException yet. Add a generic client-error code, or one code per status, when the first route needs it. |
| backend/services/platform/src/erp_platform/api/http/problem_handler.py | The Notes at problem_handler.py:32 claim that no exception message reaches a log. Under uvicorn, Starlette's ServerErrorMiddleware re-raises the error after the 500 handler, so uvicorn.error logs the full traceback, message included. The ASGITransport test with raise_app_exceptions=False cannot see this. The body is clean, so AC4 holds. Either fix the claim or keep uvicorn from logging the message, with a test under real uvicorn. |
| backend/services/platform/src/erp_platform/api/http/app_builder.py backend/shared/context/pyproject.toml | app_builder.py:70 falls back to Path(erp_context.__file__).parents[2]/conf/catalogs, which exists only in the source tree. The image works only because of the extra Dockerfile COPY at line 24. Ship refusal_codes.yaml as package data of erp_context, or give it a config key, so that every next service does not have to repeat the COPY. |
| backend/services/platform/src/erp_platform/api/http/problem_handler.py | Notes line 34 says the erp_context refusals keep their own handler, registered by the application factory. No RefusalHandler is registered. Middleware refusals answer directly, and a RightsGuard refusal would reach the 500 handler. Register RefusalHandler when the first guarded route arrives, or correct the note. |
| backend/services/platform/src/erp_platform/models/config/platform_config.py | Lines 22 and 30 describe public_paths as paths served without a bearer token. They are the paths served without a company (the company-context middleware). Reword them. |
| backend/services/platform/tests/api/http/test_app_builder.py | Lines 14 to 19 define module-level constants. Move them into the TestAppBuilder class as ClassVars, as test_problem_handler.py does. |
| backend/services/platform/tests/image/test_image.py | The class-scoped container fixture at line 46 is an instance method, which triggers PytestRemovedIn10Warning. Make it a @classmethod fixture. |
| backend/services/platform/src/erp_platform/storage/catalogs/error_code_repository.py backend/services/platform/src/erp_platform/models/config/platform_config.py backend/services/platform/src/erp_platform/models/health/health_status.py backend/services/platform/src/erp_platform/models/problems/problem_details.py | The import-group comments do not match the imports. erp_models and erp_config sit under 'First-party imports', pydantic under 'Third-party imports' after them, and the erp_platform imports have no comment. Group them as Standard library, Third-party (pydantic, erp_* libraries), then First-party (erp_platform), as app_builder.py does. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.14` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-27 23:38:41 |
| ⏱️ **Overall ticket time** (first start to last activity) | **5h31m35s** |
| 🤖 Time with agents working (sum of runs) | 1h09m03s |
| ⏸️ Time between runs (approvals, fixes) | 4h22m31s |
| 🔁 Workflow runs | 4 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **21.41M** |
| 📦 Context of a step's first call (smallest · median · largest) | 35k · 39k · 60k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 66k | 974k | 2.41M | **3.45M** |
| 🔵 sonnet | 0k | 149k | 1.92M | 13.07M | **15.14M** |
| 🟣 opus | 0k | 65k | 215k | 2.53M | **2.81M** |
| **All models** | 0k | 280k | 3.11M | 18.01M | **21.41M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:17:45 · ⏱️ 10m39s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:53 | 0m47s | 2 |
| Check | 18:07:53 | 18:07:56 | 0m03s | 1 |
| Plan | 18:07:57 | 18:16:18 | 8m21s | 1 |
| Write | 18:16:19 | 18:17:45 | 1m26s | 2 |

Tokens of this run: 0k · 86k · 376k · 2.28M · **2.74M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.14 | 🟢 haiku | 18:07:05 | 18:07:12 | 0m06s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer T0.14 | 🔵 sonnet | 18:07:12 | 18:07:53 | 0m40s | 0k | 6k | 58k | 365k | **429k** |
| ✅ check TICKET.md T0.14 | 🟢 haiku | 18:07:53 | 18:07:56 | 0m03s | 0k | 0k | 35k | 38k | **73k** |
| ✅ planner T0.14 | 🟣 opus | 18:07:57 | 18:16:18 | 8m21s | 0k | 54k | 128k | 1.58M | **1.77M** |
| ✅ scribe T0.14 | 🟢 haiku | 18:16:19 | 18:17:41 | 1m22s | 0k | 25k | 84k | 216k | **325k** |
| ✅ check PLAN.md T0.14 | 🟢 haiku | 18:17:41 | 18:17:45 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-27 22:39:32 to 23:29:21 · ⏱️ 49m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:39:32 | 22:40:15 | 0m42s | 4 |
| Waves | 22:40:16 | 22:57:18 | 17m01s | 29 |
| Verify | 22:57:18 | 23:29:06 | 31m48s | 7 |
| Review | | | not run | 0 |
| Finish | 23:29:06 | 23:29:21 | 0m14s | 1 |

Tokens of this run: 0k · 148k · 1.93M · 12.98M · **15.06M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.14 | 🟢 haiku | 22:39:32 | 22:39:47 | 0m15s | 0k | 3k | 41k | 85k | **131k** |
| ✅ plan check T0.14 | 🟢 haiku | 22:39:48 | 22:39:51 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.14 | 🟢 haiku | 22:39:51 | 22:40:01 | 0m09s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.14 | 🔵 sonnet | 22:40:01 | 22:40:15 | 0m13s | 0k | 0k | 37k | 84k | **122k** |
| ✅ K01 test-writer | 🔵 sonnet | 22:40:16 | 22:42:20 | 2m04s | 0k | 14k | 69k | 727k | **811k** |
| ✅ K02 test-writer | 🔵 sonnet | 22:40:17 | 22:41:15 | 0m57s | 0k | 2k | 41k | 311k | **354k** |
| ✅ K03 test-writer | 🔵 sonnet | 22:40:19 | 22:41:41 | 1m22s | 0k | 9k | 60k | 550k | **620k** |
| ✅ K04 test-writer | 🔵 sonnet | 22:40:20 | 22:41:17 | 0m56s | 0k | 2k | 43k | 320k | **366k** |
| ✅ K05 test-writer | 🔵 sonnet | 22:40:22 | 22:41:22 | 0m59s | 0k | 5k | 48k | 445k | **500k** |
| ✅ K06 test-writer | 🔵 sonnet | 22:40:25 | 22:41:40 | 1m15s | 0k | 6k | 59k | 600k | **666k** |
| ✅ K07 test-writer | 🔵 sonnet | 22:40:27 | 22:41:28 | 1m01s | 0k | 7k | 57k | 582k | **647k** |
| ✅ K08 test-writer | 🔵 sonnet | 22:40:29 | 22:41:19 | 0m50s | 0k | 5k | 44k | 416k | **466k** |
| ✅ integrator Waves | 🔵 sonnet | 22:42:26 | 22:42:44 | 0m17s | 0k | 0k | 37k | 127k | **165k** |
| ✅ K09 implementer | 🔵 sonnet | 22:42:46 | 22:43:13 | 0m27s | 0k | 2k | 46k | 230k | **279k** |
| ✅ K10 implementer | 🔵 sonnet | 22:42:47 | 22:44:47 | 1m59s | 0k | 15k | 70k | 918k | **1.01M** |
| ✅ K11 implementer | 🔵 sonnet | 22:42:48 | 22:43:50 | 1m01s | 0k | 4k | 49k | 443k | **497k** |
| ✅ integrator Waves | 🔵 sonnet | 22:44:52 | 22:45:09 | 0m17s | 0k | 1k | 39k | 215k | **256k** |
| ✅ K12 implementer | 🔵 sonnet | 22:45:11 | 22:45:33 | 0m22s | 0k | 1k | 41k | 180k | **223k** |
| ✅ K13 implementer | 🔵 sonnet | 22:45:12 | 22:45:55 | 0m43s | 0k | 3k | 46k | 235k | **285k** |
| ✅ K14 implementer | 🔵 sonnet | 22:45:13 | 22:45:58 | 0m45s | 0k | 2k | 41k | 179k | **224k** |
| ✅ K15 doc-writer | 🟢 haiku | 22:45:16 | 22:45:53 | 0m37s | 0k | 6k | 53k | 331k | **391k** |
| ✅ integrator Waves | 🔵 sonnet | 22:46:06 | 22:46:19 | 0m12s | 0k | 0k | 41k | 131k | **173k** |
| ✅ K16 implementer | 🔵 sonnet | 22:46:20 | 22:47:02 | 0m41s | 0k | 2k | 40k | 222k | **266k** |
| ✅ K17 implementer | 🔵 sonnet | 22:46:22 | 22:47:01 | 0m39s | 0k | 3k | 46k | 336k | **386k** |
| ✅ integrator Waves | 🔵 sonnet | 22:47:09 | 22:47:21 | 0m11s | 0k | 0k | 39k | 128k | **168k** |
| ✅ K18 implementer | 🔵 sonnet | 22:47:22 | 22:48:53 | 1m30s | 0k | 8k | 68k | 784k | **861k** |
| ✅ integrator Waves | 🔵 sonnet | 22:49:02 | 22:49:12 | 0m10s | 0k | 0k | 40k | 129k | **169k** |
| ❌ K19 implementer | 🔵 sonnet | 22:49:14 | 22:55:26 | 6m12s | 0k | 8k | 60k | 1.15M | **1.22M** |
| ❌ K18 implementer (fix) | 🔵 sonnet | 22:55:30 | 22:55:51 | 0m21s | 0k | 1k | 41k | 136k | **179k** |
| ✅ K07 test-writer (fix) | 🔵 sonnet | 22:55:31 | 22:56:02 | 0m30s | 0k | 1k | 41k | 172k | **215k** |
| ✅ integrator Waves | 🔵 sonnet | 22:56:09 | 22:56:19 | 0m10s | 0k | 0k | 43k | 82k | **127k** |
| ✅ K19 implementer | 🔵 sonnet | 22:56:20 | 22:57:05 | 0m45s | 0k | 2k | 44k | 278k | **325k** |
| ✅ integrator Waves | 🔵 sonnet | 22:57:08 | 22:57:18 | 0m09s | 0k | 0k | 39k | 128k | **168k** |
| ✅ verifier round 1 | 🟢 haiku | 22:57:18 | 23:08:42 | 11m24s | 0k | 2k | 85k | 80k | **168k** |
| ❌ K08 test-writer (fix) | 🔵 sonnet | 23:08:44 | 23:11:37 | 2m53s | 0k | 2k | 50k | 326k | **380k** |
| ❌ FIX-uv.lock implementer (fix) | 🔵 sonnet | 23:08:45 | 23:11:58 | 3m12s | 0k | 2k | 47k | 471k | **521k** |
| ✅ verifier round 2 | 🟢 haiku | 23:11:59 | 23:15:10 | 3m11s | 0k | 2k | 6k | 288k | **297k** |
| ❌ K08 test-writer (fix) | 🔵 sonnet | 23:15:12 | 23:15:48 | 0m36s | 0k | 2k | 45k | 230k | **278k** |
| ❌ FIX-uv.lock implementer (fix) | 🔵 sonnet | 23:15:13 | 23:19:22 | 4m09s | 0k | 3k | 48k | 580k | **633k** |
| ✅ verifier round 3 | 🟢 haiku | 23:19:23 | 23:29:06 | 9m43s | 0k | 2k | 45k | 76k | **124k** |
| ✅ scribe T0.14 | 🟢 haiku | 23:29:06 | 23:29:21 | 0m14s | 0k | 2k | 47k | 177k | **227k** |

### 3. ticket-run · 2026-11-27 23:29:54 to 23:35:56 · ⏱️ 6m02s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 23:29:54 | 23:30:39 | 0m44s | 4 |
| Waves | 23:30:40 | 23:31:37 | 0m56s | 2 |
| Verify | 23:31:37 | 23:32:39 | 1m02s | 1 |
| Review | 23:32:40 | 23:34:41 | 2m00s | 1 |
| Finish | 23:34:41 | 23:35:56 | 1m15s | 4 |

Tokens of this run: 0k · 37k · 557k · 2.19M · **2.78M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.14 | 🟢 haiku | 23:29:54 | 23:30:08 | 0m13s | 0k | 4k | 47k | 39k | **90k** |
| ✅ plan check T0.14 | 🟢 haiku | 23:30:08 | 23:30:11 | 0m03s | 0k | 0k | 39k | 36k | **76k** |
| ✅ start rule T0.14 | 🟢 haiku | 23:30:11 | 23:30:23 | 0m11s | 0k | 0k | 36k | 78k | **115k** |
| ✅ integrator prepare T0.14 | 🔵 sonnet | 23:30:25 | 23:30:39 | 0m13s | 0k | 0k | 43k | 82k | **126k** |
| ✅ K20 implementer | 🔵 sonnet | 23:30:40 | 23:31:21 | 0m41s | 0k | 1k | 45k | 128k | **175k** |
| ✅ integrator Waves | 🔵 sonnet | 23:31:28 | 23:31:37 | 0m09s | 0k | 0k | 40k | 129k | **169k** |
| ✅ verifier round 1 | 🟢 haiku | 23:31:37 | 23:32:39 | 1m02s | 0k | 0k | 2k | 76k | **79k** |
| ✅ reviewer round 1 | 🟣 opus | 23:32:40 | 23:34:41 | 2m00s | 0k | 10k | 87k | 947k | **1.05M** |
| ✅ scribe T0.14 | 🟢 haiku | 23:34:41 | 23:35:12 | 0m31s | 0k | 7k | 62k | 209k | **279k** |
| ✅ explainer T0.14 | 🔵 sonnet | 23:34:41 | 23:35:48 | 1m07s | 0k | 10k | 75k | 378k | **464k** |
| ✅ docs check T0.14 1 | 🟢 haiku | 23:35:48 | 23:35:52 | 0m03s | 0k | 0k | 39k | 36k | **76k** |
| ✅ scribe T0.14 (timings) | 🟢 haiku | 23:35:52 | 23:35:56 | 0m04s | 0k | 0k | 37k | 43k | **81k** |

### 4. ticket-run · 2026-11-27 23:36:08 to 23:38:41 · ⏱️ 2m33s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 23:36:08 | 23:36:53 | 0m45s | 4 |
| Waves | | | not run | 0 |
| Verify | 23:36:53 | 23:37:57 | 1m03s | 1 |
| Review | | | not run | 0 |
| Finish | 23:37:57 | 23:38:41 | 0m43s | 3 |

Tokens of this run: 0k · 7k · 247k · 567k · **821k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.14 | 🟢 haiku | 23:36:08 | 23:36:23 | 0m15s | 0k | 4k | 47k | 81k | **133k** |
| ✅ plan check T0.14 | 🟢 haiku | 23:36:24 | 23:36:27 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.14 | 🟢 haiku | 23:36:28 | 23:36:39 | 0m11s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.14 | 🔵 sonnet | 23:36:39 | 23:36:53 | 0m13s | 0k | 0k | 43k | 82k | **126k** |
| ✅ verifier round 1 | 🟢 haiku | 23:36:53 | 23:37:57 | 1m03s | 0k | 0k | 2k | 76k | **78k** |
| ✅ scribe T0.14 | 🟢 haiku | 23:37:57 | 23:38:05 | 0m07s | 0k | 1k | 41k | 89k | **132k** |
| ✅ docs check T0.14 1 | 🟢 haiku | 23:38:05 | 23:38:09 | 0m04s | 0k | 0k | 0k | 115k | **116k** |
| ✅ integrator finish T0.14 | 🔵 sonnet | 23:38:12 | 23:38:41 | 0m29s | 0k | 0k | 37k | 43k | **81k** |
<!-- /timings -->
