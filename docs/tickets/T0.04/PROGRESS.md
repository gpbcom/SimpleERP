# T0.04: SE exceptions and error codes: progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [🏗️ Back end](../../technical/architecture/backend.md)
- [📜 D122 Error message standard](../../specs/06-decisions/ux/d122-error-message-standard.md)
- [📌 REQ-T05-03 problem+json errors](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)
- [📜 D406 Back end](../../specs/06-decisions/technical/d406-back-end.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ Configuration](../../technical/architecture/configuration.md)
- [🏗️ API](../../technical/interfaces/api.md)
- [REQ-T10-01](../../specs/03-technical/t10-translations-and-notifications/requirements/req-t10-01-translation-catalogues.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:13 | Plan written: 10 tasks, 5 waves | scribe | ⏳ Awaiting approval |
| 2026-11-27 18:27 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 21:19 | Wave 1: 5 of 5 tasks done | workers | ✅ |
| 2026-11-27 21:19 | Integrate (Waves) | integrator | ✅ 5 integrated, 0 blocked, not committed |
| 2026-11-27 21:19 | Wave 2: 2 of 2 tasks done | workers | ✅ |
| 2026-11-27 21:19 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 21:19 | Wave 3: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:19 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 21:19 | Wave 4: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:19 | Integrate (Waves) | integrator | ✅ 1 integrated, 1 blocked, not committed |
| 2026-11-27 21:19 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:19 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 21:19 | Verify 1 | verifier | ✅ passed |
| 2026-11-27 21:19 | Review 1 (full) | reviewer | ✅ 0 blocking, 7 follow-ups |
| 2026-11-27 21:19 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 21:22 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 21:22 | Verify 1 (3 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `backend/models/README.md`, `backend/models/src/erp_models/base/exceptions/opaque_id_exceptions.py`, `backend/models/src/erp_models/ids/company_ids/exceptions/company_id_exceptions.py`, `backend/models/src/erp_models/ids/record_ids/exceptions/record_id_exceptions.py`, `backend/models/src/erp_models/money/money/exceptions/se_invalid_money_exception.py`, `backend/models/src/erp_models/paging/cursor_pages/exceptions/cursor_page_exceptions.py`, `backend/models/src/erp_models/times/utc_timestamps/exceptions/utc_timestamp_exceptions.py`, `backend/models/src/erp_models/idempotency/idempotency_keys/exceptions/idempotency_key_exceptions.py`, `backend/models/src/erp_models/catalogs/yaml_catalogs/exceptions/yaml_catalog_exceptions.py` | In a later ticket, rebase the existing T0.03 model bases on SEInvalidModelException so they inherit a CODE the T0.14 problem+json handler can resolve. Add a convention rule that every SE exception derives from SEException. Until then, change the README sentence to say that new exceptions derive from the bases. |
| `tests/conventions/exceptions/exception_scanner.py`, `tests/conventions/exceptions/test_exception_scanner.py` | Add the built-in exception names (for example every name in builtins that subclasses BaseException) to the roots, and add a broken-tree case for a non-SE class based on ValueError. |
| `backend/models/tests/errors/error_codes_data/test_error_codes_data.py` | Add a data test that checks entry.reference == code for every code, and that each message key starts with errors.<code in snake case>. This keeps the catalogue consistent as later tickets add codes. |
| `backend/models/README.md` | Drop the clause, or say only that the reference is the support code shown as 'ref. SITE-CLOSE-01' by the D122 pattern. |
| `backend/models/src/erp_models/errors/error_catalogs/error_catalog.py`, `backend/models/src/erp_models/errors/error_code_entries/error_code_entry.py` | Have ErrorCatalog reuse ErrorCodeEntry.REFERENCE_PATTERN, or keep both in one catalogue constant. Consider a read-only mapping for codes, so callers cannot add entries at run time. |
| `backend/models/tests/errors/error_code_entries/test_error_code_entry.py` | Rename it test_none_is_refused_because_no_field_has_a_default, as test_error_catalog.py already does. |
| `backend/models/README.md` | Record in the README, or in the T0.14 ticket, how a service image finds the catalogue (copied into its conf/ or packaged as data). |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.04` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-27 21:23:19 |
| ⏱️ **Overall ticket time** (first start to last activity) | **3h16m14s** |
| 🤖 Time with agents working (sum of runs) | 23m14s |
| ⏸️ Time between runs (approvals, fixes) | 2h52m59s |
| 🔁 Workflow runs | 3 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **10.64M** |
| 📦 Context of a step's first call (smallest · median · largest) | 34k · 37k · 52k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 43k | 726k | 1.88M | **2.65M** |
| 🔵 sonnet | 0k | 80k | 889k | 5.40M | **6.37M** |
| 🟣 opus | 0k | 45k | 179k | 1.40M | **1.62M** |
| **All models** | 0k | 169k | 1.80M | 8.67M | **10.64M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:14:18 · ⏱️ 7m12s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:53 | 0m47s | 2 |
| Check | 18:07:53 | 18:08:10 | 0m16s | 3 |
| Plan | 18:08:10 | 18:13:15 | 5m04s | 1 |
| Write | 18:13:15 | 18:14:18 | 1m02s | 2 |

Tokens of this run: 0k · 58k · 351k · 1.69M · **2.10M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.04 | 🟢 haiku | 18:07:05 | 18:07:11 | 0m05s | 0k | 0k | 35k | 38k | **73k** |
| ✅ ticket-writer T0.04 | 🔵 sonnet | 18:07:11 | 18:07:53 | 0m41s | 0k | 6k | 59k | 385k | **451k** |
| ✅ check TICKET.md T0.04 | 🟢 haiku | 18:07:53 | 18:07:57 | 0m04s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer fix T0.04 | 🔵 sonnet | 18:07:57 | 18:08:05 | 0m07s | 0k | 1k | 38k | 86k | **125k** |
| ✅ check TICKET.md T0.04 | 🟢 haiku | 18:08:06 | 18:08:10 | 0m04s | 0k | 0k | 2k | 71k | **74k** |
| ✅ planner T0.04 | 🟣 opus | 18:08:10 | 18:13:15 | 5m04s | 0k | 33k | 77k | 808k | **919k** |
| ✅ scribe T0.04 | 🟢 haiku | 18:13:15 | 18:14:13 | 0m58s | 0k | 16k | 66k | 182k | **265k** |
| ✅ check PLAN.md T0.04 | 🟢 haiku | 18:14:14 | 18:14:18 | 0m04s | 0k | 0k | 35k | 76k | **112k** |

### 2. ticket-run · 2026-11-27 21:07:07 to 21:21:05 · ⏱️ 13m58s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:07:07 | 21:07:48 | 0m41s | 4 |
| Waves | 21:07:49 | 21:16:48 | 8m58s | 15 |
| Verify | 21:16:48 | 21:17:49 | 1m00s | 1 |
| Review | 21:17:49 | 21:19:46 | 1m56s | 1 |
| Finish | 21:19:46 | 21:21:05 | 1m19s | 4 |

Tokens of this run: 0k · 104k · 1.15M · 6.47M · **7.73M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.04 | 🟢 haiku | 21:07:07 | 21:07:21 | 0m13s | 0k | 2k | 37k | 123k | **164k** |
| ✅ plan check T0.04 | 🟢 haiku | 21:07:21 | 21:07:24 | 0m03s | 0k | 0k | 34k | 37k | **71k** |
| ✅ start rule T0.04 | 🟢 haiku | 21:07:25 | 21:07:33 | 0m08s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.04 | 🔵 sonnet | 21:07:33 | 21:07:48 | 0m14s | 0k | 0k | 34k | 80k | **115k** |
| ✅ K01 test-writer | 🔵 sonnet | 21:07:49 | 21:09:41 | 1m51s | 0k | 6k | 48k | 317k | **373k** |
| ✅ K02 test-writer | 🔵 sonnet | 21:07:51 | 21:09:28 | 1m37s | 0k | 6k | 45k | 323k | **375k** |
| ✅ K03 test-writer | 🔵 sonnet | 21:07:53 | 21:09:00 | 1m07s | 0k | 6k | 48k | 423k | **478k** |
| ✅ K04 test-writer | 🔵 sonnet | 21:07:55 | 21:08:48 | 0m52s | 0k | 3k | 43k | 267k | **314k** |
| ✅ K05 test-writer | 🔵 sonnet | 21:07:58 | 21:10:24 | 2m26s | 0k | 12k | 55k | 552k | **620k** |
| ✅ integrator Waves | 🔵 sonnet | 21:10:36 | 21:10:58 | 0m21s | 0k | 1k | 36k | 241k | **279k** |
| ✅ K06 implementer | 🔵 sonnet | 21:11:01 | 21:11:48 | 0m47s | 0k | 3k | 41k | 352k | **398k** |
| ✅ K10 doc-writer | 🟢 haiku | 21:11:03 | 21:11:57 | 0m53s | 0k | 9k | 58k | 541k | **608k** |
| ✅ integrator Waves | 🔵 sonnet | 21:12:00 | 21:12:16 | 0m16s | 0k | 1k | 37k | 162k | **201k** |
| ✅ K07 implementer | 🔵 sonnet | 21:12:18 | 21:13:48 | 1m29s | 0k | 6k | 47k | 476k | **531k** |
| ✅ integrator Waves | 🔵 sonnet | 21:13:49 | 21:14:02 | 0m13s | 0k | 0k | 38k | 207k | **247k** |
| ✅ K08 implementer | 🔵 sonnet | 21:14:04 | 21:15:41 | 1m36s | 0k | 7k | 52k | 562k | **622k** |
| ✅ integrator Waves | 🔵 sonnet | 21:15:57 | 21:16:13 | 0m16s | 0k | 0k | 39k | 211k | **252k** |
| ✅ K09 implementer | 🔵 sonnet | 21:16:15 | 21:16:34 | 0m18s | 0k | 1k | 37k | 169k | **207k** |
| ✅ integrator Waves | 🔵 sonnet | 21:16:36 | 21:16:48 | 0m12s | 0k | 0k | 39k | 167k | **207k** |
| ✅ verifier round 1 | 🟢 haiku | 21:16:48 | 21:17:49 | 1m00s | 0k | 0k | 38k | 74k | **113k** |
| ✅ reviewer round 1 | 🟣 opus | 21:17:49 | 21:19:46 | 1m56s | 0k | 11k | 102k | 590k | **704k** |
| ✅ scribe T0.04 | 🟢 haiku | 21:19:46 | 21:20:18 | 0m31s | 0k | 7k | 54k | 189k | **252k** |
| ✅ explainer T0.04 | 🔵 sonnet | 21:19:46 | 21:20:58 | 1m11s | 0k | 11k | 72k | 283k | **367k** |
| ✅ docs check T0.04 1 | 🟢 haiku | 21:20:58 | 21:21:01 | 0m03s | 0k | 0k | 37k | 34k | **72k** |
| ✅ scribe T0.04 (timings) | 🟢 haiku | 21:21:01 | 21:21:05 | 0m03s | 0k | 0k | 35k | 41k | **77k** |

### 3. ticket-run · 2026-11-27 21:21:16 to 21:23:19 · ⏱️ 2m03s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:21:16 | 21:21:52 | 0m36s | 4 |
| Waves | | | not run | 0 |
| Verify | 21:21:52 | 21:22:43 | 0m51s | 1 |
| Review | | | not run | 0 |
| Finish | 21:22:44 | 21:23:19 | 0m35s | 3 |

Tokens of this run: 0k · 5k · 291k · 514k · **811k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.04 | 🟢 haiku | 21:21:16 | 21:21:28 | 0m11s | 0k | 2k | 43k | 77k | **123k** |
| ✅ plan check T0.04 | 🟢 haiku | 21:21:28 | 21:21:31 | 0m02s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.04 | 🟢 haiku | 21:21:31 | 21:21:39 | 0m07s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.04 | 🔵 sonnet | 21:21:39 | 21:21:52 | 0m12s | 0k | 0k | 36k | 81k | **118k** |
| ✅ verifier round 1 | 🟢 haiku | 21:21:52 | 21:22:43 | 0m51s | 0k | 0k | 35k | 78k | **113k** |
| ✅ scribe T0.04 | 🟢 haiku | 21:22:44 | 21:22:52 | 0m08s | 0k | 0k | 37k | 123k | **161k** |
| ✅ docs check T0.04 1 | 🟢 haiku | 21:22:53 | 21:22:56 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator finish T0.04 | 🔵 sonnet | 21:22:57 | 21:23:19 | 0m22s | 0k | 0k | 35k | 41k | **77k** |
<!-- /timings -->
