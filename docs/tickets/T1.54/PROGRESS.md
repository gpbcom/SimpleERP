# T1.54: The event outbox and the metering in PostgreSQL

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md#choice)
- [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema)
- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md)
- [🏗️ Storage](../../technical/data/storage.md#target-design-specified-in-gh-2-not-built-yet)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-12-10 14:24 | Plan written: 10 tasks, 5 waves | ticket-plan | ⏳ Awaiting approval |
| 2026-12-10 14:54 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-12-10 16:43 | Wave 1: backend/shared/outbox/tests/service/refusing_publisher/refusing_publisher.py blocks K04 and no task of the plan owns it, plan change needed | workflow | ⛔ |
| 2026-12-10 16:43 | Integrate (Waves) | runner | ✅ 4 integrated, 0 blocked, not committed |
| 2026-12-10 16:43 | Wave 1: 4 of 5 tasks done | workers | ❌ |
| 2026-12-10 16:43 | Stopped in wave 1: K04 not done | workflow | ❌ |
| 2026-12-10 16:57 | Plan changed with the person's approval: K04 also owns refusing_publisher.py, which takes an optional first_accepted | 👤 person | 🟢 |
| 2026-12-10 17:48 | Plan changed with the person's approval: PostgreSQL always starts from the Compose image, the local programs are removed, no test is skipped, and every test has its docstring | 👤 person | 🟢 |
| 2026-12-10 18:33 | Verify 1 | verifier | ✅ passed |
| 2026-12-10 18:33 | Review 1 (full) | reviewer | ✅ 0 blocking, 6 follow-ups |
| 2026-12-10 18:33 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | workflow | 👀 |
| 2026-12-10 18:44 | Follow-up 3 fixed before the push: a malformed database URL no longer shows part of its password (151 tests pass) | main session | ✅ |
| 2026-12-10 19:44 | Push approved after the code review | 👤 person | 🟢 |
| 2026-12-10 19:44 | Verify 1 (3 not applicable) | verifier | ❌ 1 failures |
| 2026-12-10 19:44 | Integrate (Verify) | runner | ✅ 1 integrated, 0 blocked, not committed |
| 2026-12-10 19:44 | Verify 2 | verifier | ✅ passed |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T1.54` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-12-10 14:14:24 |
| 🕒 Last activity | 2026-12-10 19:44:50 |
| ⏱️ **Overall ticket time** (first start to last activity) | **5h30m25s** |
| 🤖 Time with agents working (sum of runs) | 2h28m06s |
| ⏸️ Time between runs (approvals, fixes) | 3h02m18s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **15.45M** |
| 📦 Context of a step's first call (smallest · median · largest) | 27k · 30k · 35k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 63k | 1.47M | 2.66M | **4.19M** |
| 🔵 sonnet | 0k | 157k | 921k | 6.74M | **7.82M** |
| 🟣 opus | 0k | 80k | 462k | 2.89M | **3.44M** |
| **All models** | 0k | 302k | 2.86M | 12.29M | **15.45M** |

### 1. ticket-plan · 2026-12-10 14:14:24 to 14:24:12 · ⏱️ 9m48s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 14:14:24 | 14:15:35 | 1m10s | 2 |
| Check | 14:15:35 | 14:15:42 | 0m07s | 1 |
| Plan | 14:15:42 | 14:23:54 | 8m11s | 1 |
| Write | 14:23:54 | 14:24:12 | 0m18s | 2 |

Tokens of this run: 0k · 72k · 438k · 2.20M · **2.71M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T1.54 | 🟢 haiku | low | 2 | 14:14:24 | 14:14:30 | 0m05s | 0k | 0k | 30k | 32k | **63k** |
| ✅ ticket-writer T1.54 | 🔵 sonnet | medium | 12 | 14:14:32 | 14:15:35 | 1m03s | 0k | 8k | 72k | 636k | **717k** |
| ✅ check TICKET.md T1.54 | 🟢 haiku | low | 2 | 14:15:35 | 14:15:42 | 0m07s | 0k | 0k | 30k | 32k | **63k** |
| ✅ planner T1.54 | 🟣 opus | high | 12 | 14:15:42 | 14:23:54 | 8m11s | 0k | 61k | 243k | 1.43M | **1.74M** |
| ✅ write PLAN.md T1.54 | 🟢 haiku | low | 2 | 14:23:54 | 14:23:59 | 0m04s | 0k | 0k | 30k | 32k | **63k** |
| ✅ check PLAN.md T1.54 | 🟢 haiku | low | 2 | 14:23:59 | 14:24:12 | 0m12s | 0k | 1k | 31k | 33k | **66k** |

### 2. ticket-run · 2026-12-10 16:36:04 to 16:43:59 · ⏱️ 7m55s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 16:36:04 | 16:36:30 | 0m26s | 4 |
| Waves | 16:36:32 | 16:43:59 | 7m27s | 7 |
| Verify | | | not run | 0 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 95k · 479k · 2.78M · **3.35M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.54 | 🟢 haiku | low | 2 | 16:36:04 | 16:36:23 | 0m18s | 0k | 1k | 33k | 28k | **64k** |
| ✅ outline 1/3 T1.54 | 🟢 haiku | low | 2 | 16:36:23 | 16:36:29 | 0m06s | 0k | 1k | 29k | 30k | **61k** |
| ✅ outline 2/3 T1.54 | 🟢 haiku | low | 2 | 16:36:23 | 16:36:29 | 0m06s | 0k | 1k | 29k | 30k | **61k** |
| ✅ outline 3/3 T1.54 | 🟢 haiku | low | 2 | 16:36:23 | 16:36:30 | 0m07s | 0k | 1k | 29k | 30k | **61k** |
| ✅ K01 test-writer | 🔵 sonnet | medium | 16 | 16:36:32 | 16:39:21 | 2m49s | 0k | 21k | 74k | 841k | **937k** |
| ✅ K02 test-writer | 🔵 sonnet | medium | 8 | 16:36:34 | 16:37:48 | 1m14s | 0k | 9k | 42k | 290k | **342k** |
| ✅ K03 test-writer | 🔵 sonnet | medium | 13 | 16:36:35 | 16:39:07 | 2m31s | 0k | 22k | 65k | 613k | **701k** |
| ❌ K04 test-writer | 🔵 sonnet | medium | 10 | 16:36:37 | 16:39:17 | 2m39s | 0k | 23k | 66k | 492k | **582k** |
| ✅ K05 test-writer | 🔵 sonnet | medium | 9 | 16:36:39 | 16:37:51 | 1m12s | 0k | 11k | 50k | 353k | **414k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 16:40:07 | 16:43:53 | 3m45s | 0k | 0k | 28k | 30k | **60k** |
| ✅ events T1.54 | 🟢 haiku | low | 2 | 16:43:53 | 16:43:59 | 0m06s | 0k | 1k | 29k | 31k | **62k** |

### 3. ticket-run · 2026-12-10 16:57:35 to 17:32:34 · ⏱️ 34m59s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 16:57:35 | 16:58:00 | 0m25s | 4 |
| Waves | 16:58:03 | 17:26:24 | 28m21s | 16 |
| Verify | 17:26:25 | 17:32:34 | 6m09s | 1 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 79k · 854k · 4.68M · **5.62M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.54 | 🟢 haiku | low | 2 | 16:57:35 | 16:57:53 | 0m18s | 0k | 1k | 35k | 30k | **67k** |
| ✅ outline 1/3 T1.54 | 🟢 haiku | low | 2 | 16:57:53 | 16:58:00 | 0m06s | 0k | 1k | 30k | 32k | **64k** |
| ✅ outline 2/3 T1.54 | 🟢 haiku | low | 2 | 16:57:53 | 16:58:00 | 0m06s | 0k | 1k | 30k | 32k | **64k** |
| ✅ outline 3/3 T1.54 | 🟢 haiku | low | 2 | 16:57:53 | 16:58:00 | 0m06s | 0k | 1k | 30k | 32k | **64k** |
| ✅ K04 test-writer | 🔵 sonnet | medium | 6 | 16:58:03 | 16:58:47 | 0m44s | 0k | 4k | 50k | 210k | **265k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 16:58:55 | 16:59:05 | 0m10s | 0k | 0k | 30k | 32k | **63k** |
| ✅ K06 implementer | 🔵 sonnet | medium | 10 | 16:59:07 | 17:00:32 | 1m24s | 0k | 4k | 44k | 383k | **432k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 17:01:17 | 17:05:00 | 3m43s | 0k | 0k | 30k | 32k | **63k** |
| ❌ K07 implementer | 🔵 sonnet | medium | 21 | 17:05:03 | 17:09:31 | 4m27s | 0k | 30k | 103k | 1.66M | **1.79M** |
| ✅ K01 test-writer (fix) | 🔵 sonnet | medium | 4 | 17:10:15 | 17:10:44 | 0m28s | 0k | 1k | 33k | 114k | **148k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | medium | 4 | 17:10:17 | 17:10:43 | 0m25s | 0k | 1k | 32k | 112k | **146k** |
| ✅ K03 test-writer (fix) | 🔵 sonnet | medium | 4 | 17:10:19 | 17:10:49 | 0m29s | 0k | 1k | 35k | 116k | **153k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 17:10:59 | 17:11:12 | 0m13s | 0k | 0k | 33k | 29k | **63k** |
| ✅ K07 implementer | 🔵 sonnet | medium | 5 | 17:11:15 | 17:12:17 | 1m02s | 0k | 1k | 39k | 167k | **209k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 17:13:02 | 17:16:39 | 3m37s | 0k | 0k | 30k | 32k | **63k** |
| ✅ K08 implementer | 🔵 sonnet | medium | 7 | 17:16:41 | 17:20:56 | 4m14s | 0k | 2k | 37k | 241k | **281k** |
| ✅ K09 doc-writer | 🟢 haiku | low | 16 | 17:16:43 | 17:18:22 | 1m38s | 0k | 14k | 80k | 946k | **1.04M** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 17:21:46 | 17:25:16 | 3m30s | 0k | 0k | 30k | 32k | **63k** |
| ✅ K10 doc-writer | 🟢 haiku | low | 10 | 17:25:18 | 17:26:14 | 0m55s | 0k | 6k | 53k | 413k | **473k** |
| ✅ integrate Waves | 🟢 haiku | low | 2 | 17:26:15 | 17:26:24 | 0m09s | 0k | 0k | 30k | 32k | **63k** |
| 🔄 verifier round 1 | 🟢 haiku | low | 1 | 17:26:25 | 17:32:34 | 6m09s | 0k | 0k | 31k | 0k | **31k** |

### 4. ticket-run · 2026-12-10 17:59:19 to 18:34:36 · ⏱️ 35m17s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 17:59:19 | 17:59:47 | 0m28s | 4 |
| Waves | | | not run | 0 |
| Verify | 17:59:47 | 18:30:04 | 30m17s | 1 |
| Review | 18:30:05 | 18:33:13 | 3m08s | 1 |
| Finish | 18:33:13 | 18:34:36 | 1m23s | 5 |

Tokens of this run: 0k · 44k · 611k · 2.16M · **2.81M** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.54 | 🟢 haiku | low | 2 | 17:59:19 | 17:59:38 | 0m19s | 0k | 1k | 34k | 29k | **66k** |
| ✅ outline 1/3 T1.54 | 🟢 haiku | low | 2 | 17:59:38 | 17:59:47 | 0m08s | 0k | 1k | 29k | 31k | **62k** |
| ✅ outline 2/3 T1.54 | 🟢 haiku | low | 2 | 17:59:38 | 17:59:45 | 0m06s | 0k | 1k | 29k | 31k | **62k** |
| ✅ outline 3/3 T1.54 | 🟢 haiku | low | 2 | 17:59:38 | 17:59:45 | 0m06s | 0k | 1k | 29k | 31k | **62k** |
| ✅ verifier round 1 | 🟢 haiku | low | 2 | 17:59:47 | 18:30:04 | 30m17s | 0k | 0k | 65k | 0k | **65k** |
| ✅ reviewer round 1 | 🟣 opus | high | 14 | 18:30:05 | 18:33:13 | 3m08s | 0k | 19k | 218k | 1.46M | **1.70M** |
| ✅ events T1.54 | 🟢 haiku | low | 2 | 18:33:13 | 18:33:18 | 0m05s | 0k | 0k | 29k | 31k | **62k** |
| ✅ scribe T1.54 | 🟢 haiku | low | 5 | 18:33:19 | 18:33:43 | 0m24s | 0k | 5k | 46k | 158k | **210k** |
| ✅ explainer T1.54 | 🔵 sonnet | medium | 7 | 18:33:19 | 18:34:26 | 1m07s | 0k | 10k | 69k | 316k | **396k** |
| ✅ docs check T1.54 1 | 🟢 haiku | low | 2 | 18:34:26 | 18:34:31 | 0m04s | 0k | 0k | 29k | 31k | **61k** |
| ✅ timings T1.54 | 🟢 haiku | low | 2 | 18:34:32 | 18:34:36 | 0m04s | 0k | 0k | 29k | 31k | **61k** |

### 5. ticket-run · 2026-12-10 18:44:44 to 19:44:50 · ⏱️ 1h00m06s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 18:44:44 | 18:45:09 | 0m25s | 4 |
| Waves | | | not run | 0 |
| Verify | 18:45:10 | 19:44:26 | 59m16s | 4 |
| Review | | | not run | 0 |
| Finish | 19:44:27 | 19:44:50 | 0m23s | 5 |

Tokens of this run: 0k · 11k · 471k · 476k · **959k** (input · output · cache write · cache read · total)

| Step | Model | Effort | Turns | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T1.54 | 🟢 haiku | low | 2 | 18:44:44 | 18:45:02 | 0m18s | 0k | 2k | 36k | 31k | **69k** |
| ✅ outline 1/3 T1.54 | 🟢 haiku | low | 2 | 18:45:02 | 18:45:09 | 0m06s | 0k | 1k | 31k | 33k | **65k** |
| ✅ outline 2/3 T1.54 | 🟢 haiku | low | 2 | 18:45:02 | 18:45:08 | 0m06s | 0k | 1k | 31k | 33k | **65k** |
| ✅ outline 3/3 T1.54 | 🟢 haiku | low | 2 | 18:45:02 | 18:45:09 | 0m06s | 0k | 1k | 31k | 33k | **65k** |
| 🔁 verifier round 1 | 🟢 haiku | low | 2 | 18:45:10 | 19:11:18 | 26m08s | 0k | 1k | 69k | 0k | **70k** |
| ✅ K07 implementer (fix) | 🔵 sonnet | medium | 5 | 19:11:20 | 19:11:47 | 0m27s | 0k | 1k | 33k | 155k | **191k** |
| ✅ integrate Verify | 🟢 haiku | low | 2 | 19:16:05 | 19:18:46 | 2m40s | 0k | 0k | 34k | 30k | **65k** |
| ✅ verifier round 2 | 🟢 haiku | low | 2 | 19:18:46 | 19:44:26 | 25m39s | 0k | 0k | 68k | 0k | **69k** |
| ✅ events T1.54 | 🟢 haiku | low | 2 | 19:44:27 | 19:44:32 | 0m05s | 0k | 0k | 31k | 33k | **65k** |
| ✅ docs check T1.54 1 | 🟢 haiku | low | 2 | 19:44:32 | 19:44:37 | 0m04s | 0k | 0k | 30k | 33k | **64k** |
| ✅ explainer T1.54 (fix links) | 🔵 sonnet | medium | 2 | 19:44:37 | 19:44:43 | 0m06s | 0k | 0k | 36k | 33k | **69k** |
| ✅ docs check T1.54 2 | 🟢 haiku | low | 2 | 19:44:43 | 19:44:48 | 0m04s | 0k | 0k | 3k | 60k | **64k** |
| 🔄 integrator finish T1.54 | 🔵 sonnet | medium | 1 | 19:44:48 | 19:44:50 | 0m02s | 0k | 0k | 32k | 0k | **33k** |
<!-- /timings -->

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| `backend/shared/metering/tests/conftest.py` | Lines of the session fixture `outbox_database` and of `schema`: `database.initialize()` is called outside any try/finally. When the container starts but is not ready within start_timeout_s, `initialize()` raises after `docker run`, `close()` is never called, and the container stays up. Use the try/finally of backend/shared/outbox/tests/conftest.py, for both fixtures. |
| `backend/shared/testing/README.md` | Testing section, line 165: `uv run --package erp-testing pytest backend/shared/testing/tests -n 2` no longer fits. The library's tests now import `psycopg` (test_postgres_container.py, test_testing_plugin.py), which neither erp-testing, its dependencies nor the root dev group declares, so the command should fail on import in a fresh environment. Write `uv run --all-packages pytest ...`, as the outbox and metering READMEs now do and as the checks run it. |
| `backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py` `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_failures.py` | Constructor: the parse error of `make_url` is kept as the cause. With an unescaped password holding `@` then `:` (`u:p@ss:w0rd@host`), SQLAlchemy reads `w0rd@host` as the port and the `ValueError` quotes it, so a start-up traceback shows part of the password. The store's own logs and message are clean. Raise this one `from None`, and add that URL to the malformed-URL leak test, which today only covers `host:notaport`. |
| `backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py` `backend/shared/outbox/README.md` `backend/shared/outbox/tests/storage/postgres/postgres_outbox/test_postgres_outbox_failures.py` | The class note says `hide_parameters` keeps the payload out of the text of a SQLAlchemy error. It hides the bound parameters only: on a check violation PostgreSQL's own DETAIL quotes the failing row, payload included, and that text is in the chained cause. The store logs only the type of the error, so nothing leaks today. Say so in the note and the README (never log the traceback of a refused add), or drop the cause for `add`. The leak test covers a duplicate id only. |
| `backend/shared/outbox/README.md` | Say which database user the relay needs. The data model gives the migrations and the retention deletions to the owner and everything else to a limited user, while one relay creates the table, marks and deletes through a single URL. A limited user without DELETE would publish and commit its batch, then raise on every pass. The first service that uses the outbox must settle the rights and put the table in its migrations. |
| `docs/tickets/T1.54/TICKET.md` | 'Out of scope' still excludes any change to `backend/models`, while the plan change the person approved at 17:48 removes `search_dirs` and two exceptions from `erp_models.testing.postgres`, and rewrites the PostgreSQL helper of `erp_testing`. Add that exception to the scope, so the ticket and its commit agree. |
