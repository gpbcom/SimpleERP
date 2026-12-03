# T0.03: Shared base model and enums, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Repository layout](../../technical/architecture/repository-layout.md)
- [E-T01-01](../../specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md)
- [REQ-T10-03](../../specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)
- [REQ-T05-02](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-02-paging-and-idempotency.md)
- [Configuration](../../technical/architecture/configuration.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D406 Back end](../../specs/06-decisions/technical/d406-back-end.md)
- [🏗️ Back end](../../technical/architecture/backend.md)
- [📜 D293](../../specs/06-decisions/country-packs/d293-capabilities-take-legal-rules-from-the-pack.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:19 | Plan written: 16 tasks, 3 waves | scribe | ⏳ Awaiting approval |
| 2026-11-27 18:27 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 19:24 | Wave 1: 8 of 8 tasks done | workers | ✅ |
| 2026-11-27 19:24 | Integrate (Waves) | integrator | ✅ 8 integrated, 0 blocked, not committed |
| 2026-11-27 19:24 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 19:24 | Integrate (Waves) | integrator | ✅ 1 integrated, 3 blocked, not committed |
| 2026-11-27 19:24 | Wave 3: 7 of 7 tasks done | workers | ✅ |
| 2026-11-27 19:24 | Integrate (Waves) | integrator | ✅ 7 integrated, 1 blocked, not committed |
| 2026-11-27 19:24 | Verify 1 | verifier | ❌ 20 failures |
| 2026-11-27 19:24 | Integrate (Verify) | integrator | ✅ 6 integrated, 2 blocked, not committed |
| 2026-11-27 19:24 | Verify 2 (3 not applicable) | verifier | ❌ 20 failures |
| 2026-11-27 19:24 | Integrate (Verify) | integrator | ✅ 6 integrated, 0 blocked, not committed |
| 2026-11-27 19:24 | Verify 3 | verifier | ❌ 7 failures |
| 2026-11-27 19:24 | Stopped: checks failing. Open failures: ruff check on backend/models/tests/base/test_erp_model.py (148 errors, lines 8, 9, 16, 21, 24, 27, 34, 38, 44, 50 and more, output truncated, list may be incomplete); ruff check on backend/models/tests/base/test_frozen_erp_model.py (148 errors, output truncated); ruff check on backend/models/tests/base/test_opaque_id.py (148 errors, output truncated); ruff check on backend/models/tests/catalogs/yaml_catalogs/test_yaml_catalog.py (violations at lines 17, 18, 23, 26, 29, 43, 47 and more, output truncated); pytest backend/models on backend/models/tests/money/money/test_money.py (ImportError at collection, 8 passed and 11 errors in 11 test modules, including test_erp_model.py, test_opaque_id.py, test_yaml_catalog.py, test_idempotency_key.py, test_company_id.py, test_record_id.py, test_money.py, test_money_sums.py, test_cursor_page.py, test_utc_timestamp.py); pytest backend/models on backend/models/tests/money/money/test_money_sums.py (same run); pytest backend/models on backend/models/tests/paging/cursor_pages/test_cursor_page.py (same run). None is an environment failure. | scribe | ❌ |
| 2026-11-27 19:24 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.03 continues it | scribe | ⚠️ |
| 2026-11-27 19:33 | Waits for the harness fix #878: the checks ran pytest and mypy without the workspace members installed and without MYPYPATH, and ruff asked for docstrings in package tests; runs again once `feature/tickets` holds the fix | coordinator | ⏸️ |
| 2026-11-27 20:31 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-27 20:31 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 7 follow-ups |
| 2026-11-27 20:31 | Review 2 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-27 20:31 | Integrate (Review) | integrator | ✅ 1 integrated, 1 blocked, not committed |
| 2026-11-27 20:31 | Review 3 (confirm fixes) | reviewer | ⚠️ 1 blocking, 1 follow-ups |
| 2026-11-27 20:31 | Stopped: blocking review findings left after the fix rounds; the person decides. Open finding: uv.lock is not among T0.03's own files and HEAD's lock does not match backend/models/pyproject.toml (K09, `uv lock --check`); uv-lock-check.txt does not show its tree | scribe | ❌ |
| 2026-11-27 20:31 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.03 continues it | scribe | ⚠️ |
| 2026-11-27 21:00 | Plan change: new task K17 owns `uv.lock` (free since T0.05 was committed) and regenerates it with the erp-models dependencies, the blocking review finding | 👤 person (P0 approval of 2026-11-27) | 🟢 Approved |
| 2026-11-27 21:03 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:03 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 21:03 | Verify 1 | verifier | ✅ passed |
| 2026-11-27 21:03 | Review 1 (full) | reviewer | ✅ 0 blocking, 9 follow-ups |
| 2026-11-27 21:03 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 21:06 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 21:06 | Verify 1 (3 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `backend/models/src/erp_models/money/money/money.py` | K12: move the `# Standard library imports` comment above `import re`, so that `re` and `decimal` are in the same group. |
| `backend/models/src/erp_models/base/opaque_id.py`, `backend/models/src/erp_models/ids/company_ids/company_id.py`, `backend/models/src/erp_models/ids/record_ids/record_id.py`, `backend/models/src/erp_models/idempotency/idempotency_keys/idempotency_key.py`, `docs/tickets/T0.03/IMPLEMENTATION.md` | K09/K10/K14 and the explainer: record in IMPLEMENTATION.md that ids and keys wrap a `value` field, so a contract field `company_id: CompanyId` serialises as `{"company_id": {"value": "C-12"}}`. Give the alternatives (`RootModel[str]`, `Annotated[str, ...]`, `NewType`). Revisit before the first API resource uses them. Also record why the SE model exceptions subclass `Exception` and not `ValueError`: they are raised as they are, and no `ValidationError` collects them. |
| `backend/models/src/erp_models/paging/cursor_pages/cursor_page.py`, `backend/models/README.md` | K13/K16: `has_more` is a plain `@property`, so it is missing from `model_dump` and from the JSON schema. Make it a `@computed_field` when the API resources are built, or describe it in the README as derived. |
| `backend/models/tests/base/test_erp_model.py`, `backend/models/tests/base/test_frozen_erp_model.py` | K01: `test_none_becomes_the_default` asserts that `None` raises `ValidationError`, the opposite of what its name says. Rename it (e.g. `test_none_is_refused_without_a_validator`), or give the sample model a validator that maps None to the default. |
| `backend/models/tests/catalogs/sample_catalogs/sample_catalog.py` | K07: split the two `SESampleCatalogInvalidNames` messages onto two lines each, with `# noqa: E501` on the first line, the way the src messages are written. |
| `backend/models/src/erp_models/base/exceptions/__init__.py`, `backend/models/src/erp_models/catalogs/yaml_catalogs/exceptions/__init__.py`, `backend/models/src/erp_models/idempotency/idempotency_keys/exceptions/__init__.py`, `backend/models/src/erp_models/ids/exceptions/__init__.py`, `backend/models/src/erp_models/money/money/exceptions/__init__.py`, `backend/models/src/erp_models/paging/cursor_pages/exceptions/__init__.py`, `backend/models/src/erp_models/times/utc_timestamps/exceptions/__init__.py` | K09 to K15 (each owner of its package): add `from __future__ import annotations` at the top of each non-empty `exceptions/__init__.py`. |
| `backend/models/src/erp_models/times/utc_timestamps/utc_timestamp.py` | K11: type the intermediate value as `Union[JsonValue, datetime]` rather than `object`, then drop the `cast`. |
| `backend/models/tests/test_str_enum_conventions.py`, `tests/conventions/` | K08: the StrEnum check covers only `erp_models`. Move it into `tests/conventions/` in a later ticket, so that services and plugins are covered too. |
| `docs/tickets/T0.03/tests-evidences/uv-lock-check.txt`, `docs/tickets/T0.03/PROGRESS.md` | Verifier/scribe: rerun `uv lock --check` and `uv sync --locked --all-packages` in the clean tree now that `uv.lock` belongs to T0.03, with the `(cwd ., on the ticket's own files only)` line. In the 🔜 Follow-ups table of PROGRESS.md, fix the task ids: Money is K12, UtcTimestamp K11, CursorPage K13. |
| `.claude/scripts/tickets/checks.py`, `tests/harness/checks/` | Harness, outside this ticket. The verifier's clean-tree checks run `uv run` without `--locked`, so a stale uv.lock passes locally and fails in CI. Add `uv lock --check` (or `--locked`) when a ticket touches a pyproject.toml, with a test that fails without it. |
| `docs/tickets/T0.03/tests-evidences/mypy.txt`, `docs/tickets/T0.03/tests-evidences/pytest.txt`, `docs/tickets/T0.03/tests-evidences/pytest-backend-models.txt`, `docs/tickets/T0.03/tests-evidences/ruff-check.txt` | Task K09. The evidence shows uv building erp-models and installing packages during `uv run`. That means the clean tree's lock was refreshed implicitly. Once uv.lock is in the ticket's files, run the checks with `--locked` (for example `uv run --locked --all-packages ...`), so the evidence proves the lock is consistent instead of hiding a drift. |
| `backend/models/src/erp_models/money/money/money.py`, `backend/models/src/erp_models/times/utc_timestamps/utc_timestamp.py` | Tasks K11 and K12. `Money.zero/add/total` and `UtcTimestamp.now` add behaviour to `erp_models`. This is reasonable for immutable value objects and is what criterion 2 tests, but it should be recorded as a decision in IMPLEMENTATION.md (alternative: a shared money helper outside the models). |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.03` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-27 21:06:45 |
| ⏱️ **Overall ticket time** (first start to last activity) | **2h59m40s** |
| 🤖 Time with agents working (sum of runs) | 49m09s |
| ⏸️ Time between runs (approvals, fixes) | 2h10m30s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **22.61M** |
| 📦 Context of a step's first call (smallest · median · largest) | 34k · 37k · 63k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 86k | 1.17M | 3.10M | **4.36M** |
| 🔵 sonnet | 0k | 140k | 1.88M | 11.22M | **13.24M** |
| 🟣 opus | 0k | 105k | 443k | 4.47M | **5.01M** |
| **All models** | 0k | 331k | 3.49M | 18.79M | **22.61M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:19:35 · ⏱️ 12m29s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:52 | 0m46s | 2 |
| Check | 18:07:52 | 18:07:56 | 0m03s | 1 |
| Plan | 18:07:56 | 18:17:56 | 9m59s | 1 |
| Write | 18:17:57 | 18:19:35 | 1m38s | 2 |

Tokens of this run: 0k · 101k · 357k · 1.99M · **2.45M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.03 | 🟢 haiku | 18:07:05 | 18:07:11 | 0m05s | 0k | 0k | 35k | 38k | **73k** |
| ✅ ticket-writer T0.03 | 🔵 sonnet | 18:07:11 | 18:07:52 | 0m40s | 0k | 5k | 58k | 408k | **472k** |
| ✅ check TICKET.md T0.03 | 🟢 haiku | 18:07:52 | 18:07:56 | 0m03s | 0k | 0k | 35k | 38k | **73k** |
| ✅ planner T0.03 | 🟣 opus | 18:07:56 | 18:17:56 | 9m59s | 0k | 67k | 102k | 1.15M | **1.32M** |
| ✅ scribe T0.03 | 🟢 haiku | 18:17:57 | 18:19:30 | 1m33s | 0k | 27k | 89k | 320k | **438k** |
| ✅ check PLAN.md T0.03 | 🟢 haiku | 18:19:31 | 18:19:35 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-27 19:10:06 to 19:25:09 · ⏱️ 15m03s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 19:10:06 | 19:10:46 | 0m40s | 4 |
| Waves | 19:10:50 | 19:16:55 | 6m05s | 19 |
| Verify | 19:16:55 | 19:24:52 | 7m56s | 17 |
| Review | | | not run | 0 |
| Finish | 19:24:56 | 19:25:09 | 0m13s | 1 |

Tokens of this run: 0k · 133k · 1.72M · 9.77M · **11.62M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.03 | 🟢 haiku | 19:10:06 | 19:10:20 | 0m14s | 0k | 3k | 38k | 81k | **123k** |
| ✅ plan check T0.03 | 🟢 haiku | 19:10:21 | 19:10:25 | 0m04s | 0k | 0k | 34k | 37k | **71k** |
| ✅ start rule T0.03 | 🟢 haiku | 19:10:25 | 19:10:30 | 0m05s | 0k | 0k | 34k | 37k | **71k** |
| ✅ integrator prepare T0.03 | 🔵 sonnet | 19:10:31 | 19:10:46 | 0m15s | 0k | 0k | 34k | 80k | **115k** |
| ✅ K01 test-writer | 🔵 sonnet | 19:10:50 | 19:11:49 | 0m59s | 0k | 6k | 45k | 270k | **322k** |
| ✅ K02 test-writer | 🔵 sonnet | 19:10:54 | 19:11:52 | 0m58s | 0k | 6k | 43k | 263k | **313k** |
| ✅ K03 test-writer | 🔵 sonnet | 19:10:58 | 19:12:02 | 1m04s | 0k | 5k | 43k | 307k | **356k** |
| ✅ K04 test-writer | 🔵 sonnet | 19:11:02 | 19:12:16 | 1m14s | 0k | 8k | 45k | 318k | **373k** |
| ✅ K05 test-writer | 🔵 sonnet | 19:11:08 | 19:11:55 | 0m47s | 0k | 4k | 41k | 260k | **305k** |
| ✅ K06 test-writer | 🔵 sonnet | 19:11:14 | 19:12:32 | 1m18s | 0k | 4k | 41k | 258k | **304k** |
| ✅ K07 test-writer | 🔵 sonnet | 19:11:20 | 19:12:53 | 1m33s | 0k | 9k | 47k | 377k | **434k** |
| ✅ K08 test-writer | 🔵 sonnet | 19:11:27 | 19:12:44 | 1m17s | 0k | 8k | 45k | 365k | **418k** |
| ✅ integrator Waves | 🔵 sonnet | 19:12:58 | 19:13:30 | 0m32s | 0k | 0k | 37k | 206k | **245k** |
| ✅ K09 implementer | 🔵 sonnet | 19:13:33 | 19:14:22 | 0m49s | 0k | 4k | 46k | 326k | **378k** |
| ✅ integrator Waves | 🔵 sonnet | 19:14:23 | 19:14:38 | 0m15s | 0k | 1k | 38k | 166k | **206k** |
| ✅ K10 implementer | 🔵 sonnet | 19:14:40 | 19:15:50 | 1m09s | 0k | 5k | 45k | 372k | **423k** |
| ✅ K11 implementer | 🔵 sonnet | 19:14:42 | 19:15:44 | 1m02s | 0k | 3k | 44k | 269k | **317k** |
| ✅ K12 implementer | 🔵 sonnet | 19:14:44 | 19:16:21 | 1m36s | 0k | 6k | 48k | 543k | **599k** |
| ✅ K13 implementer | 🔵 sonnet | 19:14:47 | 19:15:41 | 0m54s | 0k | 4k | 44k | 315k | **364k** |
| ✅ K14 implementer | 🔵 sonnet | 19:14:49 | 19:15:49 | 0m59s | 0k | 4k | 42k | 357k | **404k** |
| ✅ K15 implementer | 🔵 sonnet | 19:14:52 | 19:15:35 | 0m42s | 0k | 3k | 42k | 269k | **315k** |
| ✅ K16 doc-writer | 🟢 haiku | 19:14:55 | 19:15:57 | 1m01s | 0k | 6k | 48k | 666k | **721k** |
| ✅ integrator Waves | 🔵 sonnet | 19:16:22 | 19:16:55 | 0m33s | 0k | 1k | 41k | 261k | **305k** |
| ✅ verifier round 1 | 🟢 haiku | 19:16:55 | 19:18:41 | 1m45s | 0k | 2k | 41k | 122k | **166k** |
| ✅ K01 test-writer (fix) | 🔵 sonnet | 19:18:43 | 19:19:52 | 1m08s | 0k | 1k | 40k | 219k | **262k** |
| ✅ K07 test-writer (fix) | 🔵 sonnet | 19:18:45 | 19:19:25 | 0m39s | 0k | 1k | 40k | 175k | **218k** |
| ✅ K06 test-writer (fix) | 🔵 sonnet | 19:18:47 | 19:19:05 | 0m18s | 0k | 1k | 39k | 171k | **211k** |
| ✅ K02 test-writer (fix) | 🔵 sonnet | 19:18:48 | 19:19:53 | 1m04s | 0k | 1k | 40k | 175k | **217k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 19:18:50 | 19:19:26 | 0m35s | 0k | 1k | 42k | 179k | **222k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 19:18:52 | 19:19:29 | 0m37s | 0k | 1k | 39k | 172k | **213k** |
| ✅ integrator Verify | 🔵 sonnet | 19:20:10 | 19:20:57 | 0m46s | 0k | 3k | 45k | 507k | **556k** |
| ✅ verifier round 2 | 🟢 haiku | 19:20:57 | 19:21:57 | 1m00s | 0k | 2k | 48k | 79k | **129k** |
| ✅ K01 test-writer (fix) | 🔵 sonnet | 19:21:59 | 19:23:22 | 1m22s | 0k | 1k | 40k | 175k | **218k** |
| ✅ K07 test-writer (fix) | 🔵 sonnet | 19:22:02 | 19:22:39 | 0m37s | 0k | 1k | 42k | 224k | **269k** |
| ✅ K06 test-writer (fix) | 🔵 sonnet | 19:22:05 | 19:22:50 | 0m44s | 0k | 1k | 39k | 215k | **256k** |
| ✅ K02 test-writer (fix) | 🔵 sonnet | 19:22:09 | 19:22:41 | 0m32s | 0k | 1k | 39k | 128k | **168k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 19:22:13 | 19:22:56 | 0m43s | 0k | 1k | 41k | 219k | **262k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 19:22:17 | 19:22:49 | 0m31s | 0k | 1k | 40k | 216k | **258k** |
| ✅ integrator Verify | 🔵 sonnet | 19:23:22 | 19:23:52 | 0m29s | 0k | 1k | 39k | 206k | **247k** |
| ✅ verifier round 3 | 🟢 haiku | 19:23:53 | 19:24:52 | 0m58s | 0k | 1k | 39k | 77k | **118k** |
| ✅ scribe T0.03 | 🟢 haiku | 19:24:56 | 19:25:09 | 0m13s | 0k | 2k | 41k | 86k | **130k** |

### 3. ticket-run · 2026-11-27 20:20:27 to 20:33:53 · ⏱️ 13m26s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:20:27 | 20:21:10 | 0m43s | 4 |
| Waves | | | not run | 0 |
| Verify | 20:21:11 | 20:22:01 | 0m50s | 1 |
| Review | 20:22:01 | 20:31:15 | 9m13s | 8 |
| Finish | 20:31:15 | 20:33:53 | 2m37s | 1 |

Tokens of this run: 0k · 45k · 575k · 3.92M · **4.54M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.03 | 🟢 haiku | 20:20:27 | 20:20:45 | 0m17s | 0k | 3k | 40k | 82k | **126k** |
| ✅ plan check T0.03 | 🟢 haiku | 20:20:45 | 20:20:48 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.03 | 🟢 haiku | 20:20:49 | 20:20:55 | 0m06s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.03 | 🔵 sonnet | 20:20:56 | 20:21:10 | 0m14s | 0k | 0k | 36k | 82k | **119k** |
| ✅ verifier round 1 | 🟢 haiku | 20:21:11 | 20:22:01 | 0m50s | 0k | 0k | 34k | 39k | **74k** |
| ✅ reviewer round 1 | 🟣 opus | 20:22:01 | 20:24:36 | 2m34s | 0k | 13k | 118k | 1.45M | **1.58M** |
| ❌ K09 implementer (fix) | 🔵 sonnet | 20:24:37 | 20:25:30 | 0m52s | 0k | 2k | 41k | 267k | **311k** |
| ✅ verifier after review 1 | 🟢 haiku | 20:25:31 | 20:26:18 | 0m46s | 0k | 0k | 2k | 72k | **74k** |
| ✅ reviewer round 2 | 🟣 opus | 20:26:18 | 20:27:00 | 0m41s | 0k | 3k | 47k | 279k | **330k** |
| ✅ K09 implementer (fix) | 🔵 sonnet | 20:27:01 | 20:29:13 | 2m11s | 0k | 4k | 44k | 656k | **705k** |
| ✅ integrator Review | 🔵 sonnet | 20:29:13 | 20:29:34 | 0m20s | 0k | 1k | 40k | 254k | **296k** |
| ✅ verifier after review 2 | 🟢 haiku | 20:29:34 | 20:30:21 | 0m47s | 0k | 0k | 0k | 74k | **74k** |
| ✅ reviewer round 3 | 🟣 opus | 20:30:21 | 20:31:15 | 0m53s | 0k | 4k | 44k | 270k | **319k** |
| ✅ scribe T0.03 | 🟢 haiku | 20:31:15 | 20:33:53 | 2m37s | 0k | 8k | 54k | 316k | **379k** |

### 4. ticket-run · 2026-11-27 20:58:26 to 21:04:33 · ⏱️ 6m06s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 20:58:26 | 20:59:09 | 0m42s | 4 |
| Waves | 20:59:11 | 20:59:54 | 0m43s | 2 |
| Verify | 20:59:54 | 21:00:43 | 0m49s | 1 |
| Review | 21:00:44 | 21:03:25 | 2m41s | 1 |
| Finish | 21:03:26 | 21:04:33 | 1m07s | 4 |

Tokens of this run: 0k · 43k · 600k · 2.58M · **3.22M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.03 | 🟢 haiku | 20:58:26 | 20:58:42 | 0m15s | 0k | 3k | 40k | 86k | **131k** |
| ✅ plan check T0.03 | 🟢 haiku | 20:58:43 | 20:58:46 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.03 | 🟢 haiku | 20:58:46 | 20:58:54 | 0m07s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.03 | 🔵 sonnet | 20:58:55 | 20:59:09 | 0m14s | 0k | 0k | 37k | 82k | **119k** |
| ✅ K17 implementer | 🔵 sonnet | 20:59:11 | 20:59:30 | 0m19s | 0k | 0k | 38k | 122k | **162k** |
| ✅ integrator Waves | 🔵 sonnet | 20:59:31 | 20:59:54 | 0m22s | 0k | 1k | 43k | 361k | **406k** |
| ✅ verifier round 1 | 🟢 haiku | 20:59:54 | 21:00:43 | 0m49s | 0k | 0k | 34k | 39k | **74k** |
| ✅ reviewer round 1 | 🟣 opus | 21:00:44 | 21:03:25 | 2m41s | 0k | 15k | 130k | 1.32M | **1.46M** |
| ✅ scribe T0.03 | 🟢 haiku | 21:03:26 | 21:04:09 | 0m43s | 0k | 11k | 64k | 95k | **171k** |
| ✅ explainer T0.03 | 🔵 sonnet | 21:03:26 | 21:04:22 | 0m56s | 0k | 8k | 69k | 280k | **358k** |
| ✅ docs check T0.03 1 | 🟢 haiku | 21:04:22 | 21:04:27 | 0m05s | 0k | 0k | 37k | 34k | **72k** |
| ✅ scribe T0.03 (timings) | 🟢 haiku | 21:04:28 | 21:04:33 | 0m05s | 0k | 0k | 35k | 81k | **117k** |

### 5. ticket-run · 2026-11-27 21:04:42 to 21:06:45 · ⏱️ 2m03s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:04:42 | 21:05:19 | 0m37s | 4 |
| Waves | | | not run | 0 |
| Verify | 21:05:19 | 21:06:07 | 0m47s | 1 |
| Review | | | not run | 0 |
| Finish | 21:06:07 | 21:06:45 | 0m37s | 3 |

Tokens of this run: 0k · 6k · 237k · 525k · **769k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.03 | 🟢 haiku | 21:04:42 | 21:04:54 | 0m12s | 0k | 3k | 44k | 37k | **85k** |
| ✅ plan check T0.03 | 🟢 haiku | 21:04:55 | 21:04:58 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.03 | 🟢 haiku | 21:04:59 | 21:05:06 | 0m07s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.03 | 🔵 sonnet | 21:05:06 | 21:05:19 | 0m12s | 0k | 0k | 37k | 82k | **120k** |
| ✅ verifier round 1 | 🟢 haiku | 21:05:19 | 21:06:07 | 0m47s | 0k | 0k | 2k | 72k | **74k** |
| ✅ scribe T0.03 | 🟢 haiku | 21:06:07 | 21:06:17 | 0m09s | 0k | 1k | 47k | 145k | **194k** |
| ✅ docs check T0.03 1 | 🟢 haiku | 21:06:17 | 21:06:21 | 0m04s | 0k | 0k | 0k | 72k | **72k** |
| ✅ integrator finish T0.03 | 🔵 sonnet | 21:06:22 | 21:06:45 | 0m23s | 0k | 0k | 35k | 41k | **77k** |
<!-- /timings -->
