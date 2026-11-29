# T1.41: Open product `enums.py` and grouped exceptions

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [Repository layout](../../technical/architecture/repository-layout.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-29 09:45 | Plan written: 24 tasks, 4 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-11-29 09:46 | Plan check failed: 47 problems | ticket-plan | ⚠️ |
| 2026-11-29 10:06 | Plan repaired before approval: a wave-1 test-writer K25 for the grouped exceptions of K01 to K05, K23 moved to wave 1, and K23 switches `layout_converted()` of `tests/conventions/helpers.py` (its own file, read only by the rules of T1.38) to `SHAPES_PENDING`, so no rule module of T1.38 has to change (TKT-4, TKT-19) | 🤖 coordinator | 📝 Awaiting approval |
| 2026-11-29 10:09 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-29 14:53 | The open-tickets rewrite of T1.37 (`move_services.py --open-tickets`) changed the `interface` of K08 and K17 to `backend/platform/` but left their briefs' copy on `backend/services/platform/`, so `check_plan.py` refused the plan; the briefs' copy now reads `backend/platform/` like the interface, nothing else changed | main session | 🔧 |
| 2026-11-29 14:54 | Plan change before the run (TKT-11): K17 also owns `backend/platform/pyproject.toml` and adds `--import-mode=importlib` to its pytest addopts, so K08's two `test_enums.py` load together; K08 proves each file loads on its own | 👤 person | 🟢 |
| 2026-11-29 19:10 | Plan change: task K26 added (wave 4) | the person, via the main session | ✅ Approved by the person (TKT-11). Verification round 1 failed on 3 files no task owned: backend/shared/context/pyproject.toml (--import-mode=importlib), sample_catalog_exceptions.py (move into yaml_catalog/exceptions/), tests/conventions/shapes/shape_scanner.py (accept the SE roots of erp_models/exceptions/base_exceptions.py). Assumption (TKT-8): the narrowest exemption, those three classes in that one file. |
| 2026-11-29 19:32 | Plan change: task K27 added (wave 5) | the person, via the main session | ✅ Approved by the person (TKT-11). Verification still failed on files no task owned: rename erp_logging/models/exceptions/logging_errors.py to logging_setup_errors.py (the shape rule and the K25 layout test both expect it) and fix the dead link in backend/shared/entities/README.md to erp_models/exceptions/errors/operation_not_supported_errors.py. |
| 2026-11-29 20:41 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-29 20:41 | Integrate (Waves) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 20:41 | Verify 1 | verifier | ❌ 3 failures |
| 2026-11-29 20:41 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 20:41 | Verify: 1 blocking file(s) sent to their owners: backend/shared/logging/README.md | workers | 🔁 |
| 2026-11-29 20:41 | Verify 2 | verifier | ✅ passed |
| 2026-11-29 20:41 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 5 follow-ups |
| 2026-11-29 20:41 | Integrate (Review) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-29 20:41 | Review 2 (confirm fixes) | reviewer | ✅ 0 blocking, 0 follow-ups |
| 2026-11-29 20:41 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-11-29 20:44 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-29 20:44 | Verify 1 | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `tests/conventions/shapes/shape_scanner.py` | The class docstring (line 14) still says a package on ``LAYOUT_PENDING`` is skipped. Since T1.41, layout_converted reads ``SHAPES_PENDING``. Name ``SHAPES_PENDING`` there. |
| `tests/conventions/helpers.py` | The comment above LAYOUT_PENDING says the rules of T1.38 to T1.43 skip these packages. The T1.38 rules now read SHAPES_PENDING, and LAYOUT_PENDING only feeds ENTITY_LAYERS_PENDING (T1.39 to T1.43). Update the comment so the two lists do not look like they contradict each other. |
| `tests/conventions/layouts/test_shapes_pending.py` | test_a_listed_package_is_pending_and_an_unlisted_one_is_not asserts `shapes_pending(listed) == ("pending" in SHAPES_PENDING)`. That is always true, so the listed path is never exercised. Patch SHAPES_PENDING with monkeypatch, as test_shape_scanner.py already does, so a listed package really is reported pending. |
| `tests/conventions/shapes/test_grouped_files.py` | The decision to drop the 'platform' pending case calls monkeypatch 'forbidden mocks', but test_shape_scanner.py of this same ticket uses monkeypatch.setattr on SHAPES_PENDING. monkeypatch is not unittest.mock. Restore the pending-package case with the same autouse fixture, so ExceptionScanner's skip path stays covered until T1.44. |
| `backend/shared/context/src/erp_context/models/rights/enums`, `backend/shared/context/src/erp_context/models/refusals/enums`, `backend/shared/testing/src/erp_testing/models/stand_in/enums` | These three folders are gone from git but still exist in the main checkout, holding only `__pycache__/`. ShapeScanner.enum_folders and the rglob("enums") of the conventions test count any folder named enums, so a local `pytest tests/conventions` in the main checkout reports them, though CI on a clean tree passes. Remove them locally, or have the scanners skip a folder with no .py file. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.41` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-29 09:31:55 |
| 🕒 Last activity | 2026-11-29 20:44:24 |
| ⏱️ **Overall ticket time** (first start to last activity) | **11h12m29s** |
| 🤖 Time with agents working (sum of runs) | 2h31m43s |
| ⏸️ Time between runs (approvals, fixes) | 8h40m46s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **20.78M** |
| 📦 Context of a step's first call (smallest · median · largest) | 23k · 27k · 70k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 138k | 1.48M | 4.10M | **5.72M** |
| 🔵 sonnet | 0k | 121k | 1.15M | 9.80M | **11.08M** |
| 🟣 opus | 0k | 77k | 226k | 3.67M | **3.98M** |
| **All models** | 0k | 337k | 2.86M | 17.58M | **20.78M** |

### 1. ticket-plan · 2026-11-29 09:31:55 to 09:46:11 · ⏱️ 14m16s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 09:31:55 | 09:33:32 | 1m37s | 2 |
| Check | 09:33:32 | 09:33:38 | 0m06s | 1 |
| Plan | 09:33:39 | 09:43:36 | 9m56s | 1 |
| Write | 09:43:36 | 09:46:11 | 2m34s | 3 |

Tokens of this run: 0k · 117k · 384k · 2.79M · **3.29M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.41 | 🟢 haiku | 09:31:55 | 09:32:00 | 0m05s | 0k | 0k | 23k | 26k | **50k** |
| ✅ ticket-writer T1.41 | 🔵 sonnet | 09:32:01 | 09:33:32 | 1m30s | 0k | 6k | 65k | 494k | **566k** |
| ✅ check TICKET.md T1.41 | 🟢 haiku | 09:33:32 | 09:33:38 | 0m06s | 0k | 0k | 23k | 26k | **51k** |
| ✅ planner T1.41 | 🟣 opus | 09:33:39 | 09:43:36 | 9m56s | 0k | 61k | 107k | 2.04M | **2.20M** |
| ✅ scribe T1.41 | 🟢 haiku | 09:43:36 | 09:45:46 | 2m09s | 0k | 45k | 113k | 148k | **306k** |
| ✅ check PLAN.md T1.41 | 🟢 haiku | 09:45:47 | 09:46:07 | 0m20s | 0k | 3k | 27k | 27k | **58k** |
| ✅ event plan check T1.41 | 🟢 haiku | 09:46:07 | 09:46:11 | 0m03s | 0k | 0k | 23k | 26k | **51k** |

### 2. ticket-run · 2026-11-29 18:24:02 to 19:09:00 · ⏱️ 44m58s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 18:24:02 | 18:24:36 | 0m34s | 1 |
| Waves | 18:24:38 | 18:55:15 | 30m37s | 28 |
| Verify | 18:55:15 | 19:09:00 | 13m44s | 5 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 133k · 1.25M · 9.99M · **11.37M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.41 | 🟢 haiku | 18:24:02 | 18:24:36 | 0m34s | 0k | 6k | 30k | 28k | **64k** |
| ✅ K06 test-writer | 🔵 sonnet | 18:24:38 | 18:25:21 | 0m42s | 0k | 4k | 38k | 275k | **318k** |
| ✅ K07 test-writer | 🔵 sonnet | 18:24:39 | 18:25:31 | 0m51s | 0k | 5k | 41k | 276k | **324k** |
| ✅ K08 test-writer | 🔵 sonnet | 18:24:41 | 18:25:31 | 0m49s | 0k | 5k | 33k | 280k | **319k** |
| ✅ K09 test-writer | 🔵 sonnet | 18:24:42 | 18:25:04 | 0m21s | 0k | 1k | 30k | 97k | **129k** |
| ✅ K23 test-writer | 🔵 sonnet | 18:24:44 | 18:25:18 | 0m34s | 0k | 3k | 33k | 177k | **214k** |
| ✅ K25 test-writer | 🔵 sonnet | 18:24:46 | 18:26:18 | 1m32s | 0k | 12k | 53k | 553k | **619k** |
| ✅ integrate Waves | 🟢 haiku | 18:26:31 | 18:26:46 | 0m14s | 0k | 0k | 24k | 27k | **52k** |
| ✅ K01 implementer | 🔵 sonnet | 18:26:48 | 18:28:27 | 1m38s | 0k | 3k | 39k | 590k | **632k** |
| ✅ K02 implementer | 🔵 sonnet | 18:26:49 | 18:27:54 | 1m04s | 0k | 5k | 39k | 331k | **376k** |
| ✅ K03 implementer | 🔵 sonnet | 18:26:51 | 18:27:38 | 0m46s | 0k | 3k | 29k | 196k | **229k** |
| ✅ K04 implementer | 🔵 sonnet | 18:26:53 | 18:28:08 | 1m14s | 0k | 2k | 43k | 425k | **471k** |
| ✅ K05 implementer | 🔵 sonnet | 18:26:55 | 18:28:03 | 1m08s | 0k | 4k | 32k | 342k | **379k** |
| ✅ K15 implementer | 🔵 sonnet | 18:26:57 | 18:29:24 | 2m27s | 0k | 7k | 56k | 1.14M | **1.21M** |
| ✅ K16 implementer | 🔵 sonnet | 18:26:59 | 18:28:40 | 1m41s | 0k | 7k | 56k | 791k | **856k** |
| ✅ K17 implementer | 🔵 sonnet | 18:27:01 | 18:29:05 | 2m03s | 0k | 4k | 42k | 587k | **634k** |
| ✅ K18 implementer | 🔵 sonnet | 18:35:53 | 18:36:51 | 0m57s | 0k | 4k | 51k | 495k | **551k** |
| ✅ integrate Waves | 🟢 haiku | 18:42:08 | 18:44:01 | 1m52s | 0k | 0k | 24k | 27k | **53k** |
| ✅ K10 doc-writer | 🟢 haiku | 18:44:03 | 18:44:28 | 0m25s | 0k | 2k | 36k | 128k | **167k** |
| ✅ K11 doc-writer | 🟢 haiku | 18:44:05 | 18:44:39 | 0m34s | 0k | 2k | 32k | 206k | **242k** |
| ✅ K12 doc-writer | 🟢 haiku | 18:44:07 | 18:44:59 | 0m52s | 0k | 4k | 35k | 322k | **361k** |
| ✅ K13 doc-writer | 🟢 haiku | 18:44:09 | 18:44:42 | 0m32s | 0k | 2k | 32k | 171k | **207k** |
| ✅ K14 doc-writer | 🟢 haiku | 18:44:12 | 18:44:47 | 0m35s | 0k | 3k | 33k | 206k | **242k** |
| ✅ K19 doc-writer | 🟢 haiku | 18:44:14 | 18:44:55 | 0m40s | 0k | 3k | 41k | 234k | **279k** |
| ✅ K20 doc-writer | 🟢 haiku | 18:44:17 | 18:48:15 | 3m58s | 0k | 5k | 42k | 375k | **424k** |
| ✅ K21 doc-writer | 🟢 haiku | 18:44:20 | 18:45:04 | 0m44s | 0k | 4k | 40k | 301k | **346k** |
| ✅ K22 doc-writer | 🟢 haiku | 18:45:29 | 18:46:28 | 0m59s | 0k | 5k | 37k | 416k | **458k** |
| ✅ K24 doc-writer | 🟢 haiku | 18:52:14 | 18:52:37 | 0m22s | 0k | 2k | 27k | 125k | **154k** |
| ✅ integrate Waves | 🟢 haiku | 18:54:51 | 18:55:15 | 0m23s | 0k | 0k | 24k | 27k | **53k** |
| ✅ verifier round 1 | 🟢 haiku | 18:55:15 | 19:05:01 | 9m45s | 0k | 3k | 61k | 26k | **90k** |
| ❌ FIX-backend/models/src/erp_models/exceptions/base_exceptions.py implementer (fix) | 🔵 sonnet | 19:05:03 | 19:06:38 | 1m35s | 0k | 4k | 38k | 384k | **428k** |
| ❌ K07 test-writer (fix) | 🔵 sonnet | 19:05:04 | 19:05:37 | 0m33s | 0k | 2k | 33k | 216k | **253k** |
| ❌ K06 test-writer (fix) | 🔵 sonnet | 19:05:06 | 19:05:26 | 0m19s | 0k | 1k | 30k | 137k | **169k** |
| 🔄 verifier round 2 | 🟢 haiku | 19:06:39 | 19:09:00 | 2m21s | 0k | 0k | 0k | 55k | **55k** |

### 3. ticket-run · 2026-11-29 19:10:26 to 19:32:04 · ⏱️ 21m38s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:10:26 | 19:11:03 | 0m37s | 1 |
| Waves | 19:11:04 | 19:18:58 | 7m54s | 2 |
| Verify | 19:18:59 | 19:32:04 | 13m05s | 6 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 22k · 313k · 1.20M · **1.54M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.41 | 🟢 haiku | 19:10:26 | 19:11:03 | 0m37s | 0k | 7k | 31k | 28k | **67k** |
| ✅ K26 implementer | 🔵 sonnet | 19:11:04 | 19:12:43 | 1m38s | 0k | 6k | 46k | 452k | **505k** |
| ✅ integrate Waves | 🟢 haiku | 19:18:50 | 19:18:58 | 0m08s | 0k | 0k | 27k | 24k | **52k** |
| ✅ verifier round 1 | 🟢 haiku | 19:18:59 | 19:26:55 | 7m56s | 0k | 1k | 59k | 26k | **87k** |
| ❌ FIX-backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py implementer (fix) | 🔵 sonnet | 19:26:57 | 19:27:28 | 0m31s | 0k | 2k | 33k | 242k | **278k** |
| ✅ K25 test-writer (fix) | 🔵 sonnet | 19:27:30 | 19:27:52 | 0m21s | 0k | 1k | 34k | 102k | **138k** |
| ✅ integrate Verify | 🟢 haiku | 19:28:04 | 19:29:08 | 1m04s | 0k | 0k | 24k | 27k | **53k** |
| ❌ FIX-backend/shared/logging/src/erp_logging/models/exceptions/logging_errors.py implementer (fix) | 🔵 sonnet | 19:29:10 | 19:29:43 | 0m32s | 0k | 2k | 31k | 262k | **296k** |
| 🔄 verifier round 2 | 🟢 haiku | 19:29:45 | 19:32:04 | 2m18s | 0k | 0k | 24k | 31k | **55k** |

### 4. ticket-run · 2026-11-29 19:32:49 to 20:42:39 · ⏱️ 1h09m50s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:32:49 | 19:33:29 | 0m40s | 1 |
| Waves | 19:33:31 | 19:43:38 | 10m06s | 2 |
| Verify | 19:43:38 | 20:20:50 | 37m12s | 9 |
| Review | 20:20:51 | 20:41:10 | 20m18s | 5 |
| Finish | 20:41:10 | 20:42:39 | 1m29s | 5 |

Tokens of this run: 0k · 55k · 826k · 3.41M · **4.29M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.41 | 🟢 haiku | 19:32:49 | 19:33:29 | 0m40s | 0k | 7k | 31k | 28k | **67k** |
| ✅ K27 implementer | 🔵 sonnet | 19:33:31 | 19:36:32 | 3m00s | 0k | 2k | 29k | 228k | **259k** |
| ✅ integrate Waves | 🟢 haiku | 19:42:25 | 19:43:38 | 1m12s | 0k | 0k | 24k | 27k | **53k** |
| ✅ verifier round 1 | 🟢 haiku | 19:43:38 | 19:51:59 | 8m21s | 0k | 1k | 60k | 26k | **87k** |
| ❌ FIX-backend/shared/logging/.graphify/graph.svg implementer (fix) | 🔵 sonnet | 19:52:01 | 19:52:22 | 0m20s | 0k | 0k | 25k | 63k | **90k** |
| ✅ FIX-tests/conventions/shapes/test_grouped_files.py test-writer (fix) | 🔵 sonnet | 19:52:03 | 19:52:23 | 0m20s | 0k | 1k | 32k | 137k | **172k** |
| ✅ integrate Verify | 🟢 haiku | 19:58:04 | 19:58:12 | 0m08s | 0k | 0k | 24k | 28k | **53k** |
| ✅ K12 doc-writer (fix) | 🟢 haiku | 19:58:14 | 19:58:37 | 0m22s | 0k | 2k | 32k | 121k | **156k** |
| ✅ integrate Verify | 🟢 haiku | 20:04:49 | 20:05:44 | 0m55s | 0k | 0k | 24k | 28k | **53k** |
| ✅ FIX-backend/shared/logging/.graphify/graph.svg implementer (fix) | 🔵 sonnet | 20:05:45 | 20:06:11 | 0m25s | 0k | 1k | 31k | 89k | **121k** |
| ✅ integrate Verify | 🟢 haiku | 20:06:11 | 20:06:19 | 0m07s | 0k | 0k | 24k | 28k | **53k** |
| ✅ verifier round 2 | 🟢 haiku | 20:12:07 | 20:20:50 | 8m43s | 0k | 0k | 49k | 35k | **86k** |
| ✅ reviewer round 1 | 🟣 opus | 20:20:51 | 20:26:05 | 5m14s | 0k | 14k | 82k | 1.51M | **1.61M** |
| ✅ K20 doc-writer (fix) | 🟢 haiku | 20:26:07 | 20:26:27 | 0m20s | 0k | 1k | 32k | 91k | **126k** |
| ✅ integrate Review | 🟢 haiku | 20:32:19 | 20:32:27 | 0m08s | 0k | 0k | 24k | 28k | **53k** |
| ✅ verifier after review 1 | 🟢 haiku | 20:32:28 | 20:40:45 | 8m17s | 0k | 0k | 54k | 31k | **86k** |
| ✅ reviewer round 2 | 🟣 opus | 20:40:46 | 20:41:10 | 0m24s | 0k | 1k | 36k | 128k | **166k** |
| ✅ events T1.41 | 🟢 haiku | 20:41:10 | 20:41:17 | 0m06s | 0k | 1k | 29k | 25k | **56k** |
| ✅ scribe T1.41 | 🟢 haiku | 20:41:17 | 20:41:38 | 0m21s | 0k | 3k | 51k | 271k | **326k** |
| ✅ explainer T1.41 | 🔵 sonnet | 20:41:17 | 20:42:30 | 1m13s | 0k | 10k | 72k | 425k | **509k** |
| ✅ docs check T1.41 1 | 🟢 haiku | 20:42:30 | 20:42:35 | 0m04s | 0k | 0k | 24k | 28k | **53k** |
| ✅ timings T1.41 | 🟢 haiku | 20:42:35 | 20:42:39 | 0m04s | 0k | 0k | 24k | 28k | **53k** |

### 5. ticket-run · 2026-11-29 20:43:24 to 20:44:24 · ⏱️ 0m59s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:43:24 | 20:44:00 | 0m36s | 1 |
| Waves | | | not run | 0 |
| Verify | 20:44:01 | 20:44:09 | 0m08s | 1 |
| Review | | | not run | 0 |
| Finish | 20:44:10 | 20:44:24 | 0m14s | 3 |

Tokens of this run: 0k · 8k · 85k · 194k · **289k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.41 | 🟢 haiku | 20:43:24 | 20:44:00 | 0m36s | 0k | 7k | 31k | 28k | **68k** |
| ✅ verifier round 1 | 🟢 haiku | 20:44:01 | 20:44:09 | 0m08s | 0k | 0k | 0k | 85k | **86k** |
| ✅ events T1.41 | 🟢 haiku | 20:44:10 | 20:44:15 | 0m05s | 0k | 0k | 24k | 28k | **53k** |
| ✅ docs check T1.41 1 | 🟢 haiku | 20:44:16 | 20:44:22 | 0m05s | 0k | 0k | 0k | 52k | **53k** |
| 🔄 integrator finish T1.41 | 🔵 sonnet | 20:44:22 | 20:44:24 | 0m02s | 0k | 0k | 27k | 0k | **28k** |
<!-- /timings -->
