# T0.11: Metering client, progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [Architecture, Metering (TC-21)](../../technical/architecture/architecture.md)
- [BR-F22-06](../../specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md)
- [📜 D398: Budgets warn, then stop](../../specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)
- [📜 D405: Architecture and scalability](../../specs/06-decisions/technical/d405-architecture-and-scalability.md)
- [🧗 TC-21: Metering every paid call, and stopping on a budget](../../specs/03-technical/challenges/tc-21-metering-every-paid-call.md)
- [🏗️ Back end](../../technical/architecture/backend.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:15 | Plan written: 16 tasks, 5 waves | ⏳ | Awaiting approval |
| 2026-11-27 18:28 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-28 00:50 | Verify 1 (3 not applicable) | verifier | ❌ 5 failures |
| 2026-11-28 00:50 | Integrate (Verify) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-28 00:50 | Verify 2 (3 not applicable) | verifier | ❌ 1 failures |
| 2026-11-28 00:50 | Stopped: checks failing: pytest tests, tests/harness/checks/test_checks_cleanup.py::TestChecksCleanup::test_pytest_keeps_its_temporary_files_beside_the_clean_tree failed at line 140: assert "--basetemp" not in call(...checks.pytest_command('tests', ROOT)). The command was ['uv', 'run', '--all-packages', 'pytest', 'tests', '-q', ...] with a --basetemp argument in it. Summary: 1 failed, 1327 passed, 3 skipped. Not environment. | ❌ | Stopped |
| 2026-11-28 00:50 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.11 continues it | ⚠️ | Uncommitted |
| 2026-11-28 00:56 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-28 00:56 | Review 1 (full) | reviewer | ✅ 0 blocking, 8 follow-ups |
| 2026-11-28 00:56 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | 👀 | Awaiting code review |
| 2026-11-28 01:00 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-28 01:00 | Verify 1 (3 not applicable) | verifier | ✅ passed |


## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| backend/shared/metering/src/erp_metering/service/metering/metering_client.py backend/shared/metering/tests/service/metering/metering_client/test_failed_call.py | In MeteringClient.call, the reservation is released only on `except Exception`. A cancelled task (asyncio.CancelledError, a BaseException) leaves its reservation held on the server. Release it on cancellation too, for example `except BaseException` around the work with a re-raise, and add a test that cancels the work. Owner K16 (test K08). |
| backend/shared/metering/src/erp_metering/storage/events/usage_event_writer.py | UsageEventWriter.write is async but does its sqlite connect, insert and commit synchronously, so it blocks the event loop on every paid call. Run _store in a thread (asyncio.to_thread), or take the caller's connection so the event joins the caller's own transaction, which is the outbox pattern of D405. The parameter is also typed as OutboxStore[sqlite3.Connection], which ties the library to SQLite. No NFR measure covers metering, so this does not block. Owner K15. |
| backend/shared/metering/src/erp_metering/service/metering/metering_client.py backend/shared/metering/README.md | When the usage event cannot be written after the work succeeded and was settled, call() raises SEMeteringUsageEventNotWrittenError and the work's result is lost. A caller that retries pays twice. Decide and document whether the result should be returned with an ERROR log instead, or keep the raise and state the retry hazard in the README. Owner K16, README K12. |
| backend/shared/metering/src/erp_metering/models/calls/settlement.py | The Notes of Settlement say a failed call is settled with a zero cost. The client actually releases it with DELETE /v1/reservations/{id}. Fix the Notes to match. Owner K10. |
| backend/shared/metering/src/erp_metering/models/calls/paid_call.py backend/shared/metering/src/erp_metering/models/calls/budget_check.py backend/shared/metering/src/erp_metering/models/calls/reservation.py backend/shared/metering/src/erp_metering/models/calls/settlement.py backend/shared/metering/src/erp_metering/models/events/usage_event.py backend/shared/metering/src/erp_metering/storage/events/usage_event_writer.py backend/shared/metering/src/erp_metering/storage/servers/metering_server_repository.py | The import group comments are mislabelled. In the models files, erp_models sits under 'First-party imports' above a 'Third-party imports' group that also holds erp_metering. In storage, erp_models and erp_outbox sit under 'Third-party imports'. Relabel the groups to match how ruff's isort orders them, in the order standard library, third-party, first-party. Owners K10, K13, K14, K15. |
| backend/shared/metering/tests/conftest.py | The outbox_events fixture returns a nested tuple-indexing lambda (`(lambda events: (connection.rollback(), events)[1])(...)`). Replace it with a small helper class or a plain function in a helpers.py. Owner K04. |
| backend/shared/metering/tests/stand_in/stand_in_metering_server.py backend/shared/metering/tests/stand_in/stand_in_metering_handler.py | The stand-in metering server is local to this package's tests, which is acceptable. Once T0.13 delivers the shared stand-in server kit, move it onto that kit. Owner K04. |
| backend/shared/metering/src/erp_metering/models/calls/paid_call.py | Any caller can set legal_duty=True and pass an exhausted budget. The ticket only carries the flag, so this is in scope. A later ticket should check the flag against the country pack's list of legal duties, so the bypass cannot be claimed freely. Owner K10. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.11` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:05 |
| 🕒 Last activity | 2026-11-28 01:00:58 |
| ⏱️ **Overall ticket time** (first start to last activity) | **6h53m52s** |
| 🤖 Time with agents working (sum of runs) | 39m05s |
| ⏸️ Time between runs (approvals, fixes) | 6h14m46s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **21.04M** |
| 📦 Context of a step's first call (smallest · median · largest) | 35k · 39k · 57k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 63k | 1.12M | 2.48M | **3.66M** |
| 🔵 sonnet | 0k | 171k | 1.75M | 13.46M | **15.38M** |
| 🟣 opus | 0k | 58k | 195k | 1.74M | **1.99M** |
| **All models** | 0k | 293k | 3.07M | 17.67M | **21.04M** |

### 1. ticket-plan · 2026-11-27 18:07:05 to 18:16:59 · ⏱️ 9m53s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:05 | 18:07:53 | 0m47s | 2 |
| Check | 18:07:53 | 18:08:10 | 0m16s | 3 |
| Plan | 18:08:10 | 18:15:40 | 7m29s | 1 |
| Write | 18:15:40 | 18:16:59 | 1m18s | 2 |

Tokens of this run: 0k · 79k · 388k · 1.99M · **2.46M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.11 | 🟢 haiku | 18:07:05 | 18:07:11 | 0m05s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer T0.11 | 🔵 sonnet | 18:07:12 | 18:07:53 | 0m40s | 0k | 5k | 58k | 433k | **497k** |
| ✅ check TICKET.md T0.11 | 🟢 haiku | 18:07:53 | 18:07:57 | 0m03s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer fix T0.11 | 🔵 sonnet | 18:07:57 | 18:08:06 | 0m08s | 0k | 1k | 37k | 86k | **125k** |
| ✅ check TICKET.md T0.11 | 🟢 haiku | 18:08:06 | 18:08:10 | 0m03s | 0k | 0k | 2k | 71k | **73k** |
| ✅ planner T0.11 | 🟣 opus | 18:08:10 | 18:15:40 | 7m29s | 0k | 49k | 105k | 1.08M | **1.23M** |
| ✅ scribe T0.11 | 🟢 haiku | 18:15:40 | 18:16:54 | 1m14s | 0k | 22k | 78k | 205k | **305k** |
| ✅ check PLAN.md T0.11 | 🟢 haiku | 18:16:55 | 18:16:59 | 0m04s | 0k | 0k | 35k | 38k | **74k** |

### 2. ticket-run · 2026-11-28 00:27:42 to 00:44:21 · ⏱️ 16m39s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:27:42 | 00:28:31 | 0m48s | 4 |
| Waves | 00:28:32 | 00:43:01 | 14m29s | 24 |
| Verify | 00:43:01 | 00:44:21 | 1m19s | 2 |
| Review | | | not run | 0 |
| Finish | | | not run | 0 |

Tokens of this run: 0k · 164k · 1.52M · 12.38M · **14.06M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.11 | 🟢 haiku | 00:27:42 | 00:28:00 | 0m18s | 0k | 4k | 41k | 88k | **134k** |
| ✅ plan check T0.11 | 🟢 haiku | 00:28:01 | 00:28:05 | 0m04s | 0k | 0k | 37k | 40k | **77k** |
| ✅ start rule T0.11 | 🟢 haiku | 00:28:05 | 00:28:16 | 0m10s | 0k | 0k | 37k | 40k | **77k** |
| ✅ integrator prepare T0.11 | 🔵 sonnet | 00:28:16 | 00:28:31 | 0m14s | 0k | 0k | 37k | 86k | **124k** |
| ✅ K01 test-writer | 🔵 sonnet | 00:28:32 | 00:30:18 | 1m46s | 0k | 7k | 51k | 495k | **554k** |
| ✅ K02 test-writer | 🔵 sonnet | 00:28:34 | 00:29:45 | 1m11s | 0k | 8k | 51k | 502k | **563k** |
| ✅ K03 test-writer | 🔵 sonnet | 00:28:35 | 00:30:21 | 1m45s | 0k | 8k | 55k | 463k | **527k** |
| ✅ K04 test-writer | 🔵 sonnet | 00:28:37 | 00:30:41 | 2m03s | 0k | 14k | 66k | 840k | **921k** |
| ✅ K05 test-writer | 🔵 sonnet | 00:28:40 | 00:30:00 | 1m19s | 0k | 9k | 56k | 614k | **680k** |
| ✅ K06 test-writer | 🔵 sonnet | 00:28:43 | 00:30:09 | 1m26s | 0k | 5k | 60k | 653k | **720k** |
| ✅ K07 test-writer | 🔵 sonnet | 00:28:45 | 00:29:46 | 1m00s | 0k | 6k | 59k | 538k | **604k** |
| ✅ K08 test-writer | 🔵 sonnet | 00:28:47 | 00:30:49 | 2m01s | 0k | 11k | 57k | 630k | **699k** |
| ✅ integrator Waves | 🔵 sonnet | 00:30:49 | 00:31:09 | 0m19s | 0k | 0k | 40k | 174k | **216k** |
| ❌ K09 implementer | 🔵 sonnet | 00:31:11 | 00:31:56 | 0m44s | 0k | 3k | 46k | 419k | **470k** |
| ✅ K10 implementer | 🔵 sonnet | 00:31:12 | 00:34:31 | 3m18s | 0k | 23k | 85k | 1.88M | **1.99M** |
| ✅ K11 implementer | 🔵 sonnet | 00:31:14 | 00:31:55 | 0m41s | 0k | 4k | 47k | 432k | **484k** |
| ✅ K12 doc-writer | 🟢 haiku | 00:31:15 | 00:32:18 | 1m02s | 0k | 7k | 62k | 426k | **496k** |
| ✅ K08 test-writer (fix) | 🔵 sonnet | 00:34:33 | 00:35:11 | 0m37s | 0k | 1k | 43k | 141k | **186k** |
| ✅ integrator Waves | 🔵 sonnet | 00:35:20 | 00:35:33 | 0m12s | 0k | 0k | 40k | 174k | **215k** |
| ✅ K09 implementer | 🔵 sonnet | 00:35:34 | 00:36:32 | 0m57s | 0k | 3k | 43k | 323k | **370k** |
| ✅ integrator Waves | 🔵 sonnet | 00:36:35 | 00:36:50 | 0m15s | 0k | 0k | 39k | 172k | **212k** |
| ✅ K13 implementer | 🔵 sonnet | 00:36:52 | 00:38:38 | 1m46s | 0k | 11k | 61k | 630k | **704k** |
| ✅ K14 implementer | 🔵 sonnet | 00:36:53 | 00:38:34 | 1m40s | 0k | 8k | 55k | 598k | **663k** |
| ✅ integrator Waves | 🔵 sonnet | 00:38:50 | 00:39:02 | 0m11s | 0k | 0k | 43k | 134k | **179k** |
| ✅ K15 implementer | 🔵 sonnet | 00:39:03 | 00:40:10 | 1m07s | 0k | 4k | 55k | 368k | **427k** |
| ✅ integrator Waves | 🔵 sonnet | 00:40:21 | 00:40:33 | 0m11s | 0k | 0k | 43k | 134k | **179k** |
| ✅ K16 implementer | 🔵 sonnet | 00:40:34 | 00:42:51 | 2m16s | 0k | 9k | 63k | 886k | **959k** |
| ✅ integrator Waves | 🔵 sonnet | 00:42:52 | 00:43:01 | 0m08s | 0k | 0k | 39k | 86k | **126k** |
| ✅ verifier round 1 | 🟢 haiku | 00:43:01 | 00:43:21 | 0m19s | 0k | 2k | 44k | 83k | **130k** |
| 🔄 FIX-K01+K02+K03+K04+K05+K06+K07+K08 test-writer (fix) | 🔵 sonnet | 00:43:22 | 00:44:21 | 0m59s | 0k | 2k | 46k | 321k | **369k** |

### 3. ticket-run · 2026-11-28 00:46:08 to 00:50:54 · ⏱️ 4m45s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:46:08 | 00:46:50 | 0m42s | 4 |
| Waves | | | not run | 0 |
| Verify | 00:46:51 | 00:50:43 | 3m52s | 5 |
| Review | | | not run | 0 |
| Finish | 00:50:43 | 00:50:54 | 0m10s | 1 |

Tokens of this run: 0k · 11k · 365k · 1.13M · **1.51M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.11 | 🟢 haiku | 00:46:08 | 00:46:21 | 0m12s | 0k | 3k | 43k | 86k | **133k** |
| ✅ plan check T0.11 | 🟢 haiku | 00:46:21 | 00:46:24 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.11 | 🟢 haiku | 00:46:24 | 00:46:37 | 0m12s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.11 | 🔵 sonnet | 00:46:37 | 00:46:50 | 0m13s | 0k | 0k | 39k | 87k | **128k** |
| ✅ verifier round 1 | 🟢 haiku | 00:46:51 | 00:48:12 | 1m21s | 0k | 1k | 40k | 82k | **124k** |
| ✅ K08 test-writer (fix) | 🔵 sonnet | 00:48:14 | 00:48:41 | 0m27s | 0k | 1k | 43k | 231k | **276k** |
| ✅ K07 test-writer (fix) | 🔵 sonnet | 00:48:15 | 00:48:59 | 0m43s | 0k | 1k | 42k | 181k | **225k** |
| ✅ integrator Verify | 🔵 sonnet | 00:49:07 | 00:49:18 | 0m10s | 0k | 0k | 40k | 129k | **170k** |
| ✅ verifier round 2 | 🟢 haiku | 00:49:18 | 00:50:43 | 1m25s | 0k | 0k | 0k | 119k | **120k** |
| ✅ scribe T0.11 | 🟢 haiku | 00:50:43 | 00:50:54 | 0m10s | 0k | 1k | 40k | 131k | **173k** |

### 4. ticket-run · 2026-11-28 00:53:04 to 00:58:02 · ⏱️ 4m57s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:53:04 | 00:53:48 | 0m44s | 4 |
| Waves | | | not run | 0 |
| Verify | 00:53:49 | 00:55:10 | 1m21s | 1 |
| Review | 00:55:10 | 00:56:48 | 1m37s | 1 |
| Finish | 00:56:49 | 00:58:02 | 1m12s | 4 |

Tokens of this run: 0k · 30k · 485k · 1.61M · **2.13M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.11 | 🟢 haiku | 00:53:04 | 00:53:17 | 0m12s | 0k | 3k | 43k | 86k | **133k** |
| ✅ plan check T0.11 | 🟢 haiku | 00:53:17 | 00:53:21 | 0m04s | 0k | 0k | 37k | 79k | **116k** |
| ✅ start rule T0.11 | 🟢 haiku | 00:53:23 | 00:53:34 | 0m11s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.11 | 🔵 sonnet | 00:53:35 | 00:53:48 | 0m13s | 0k | 0k | 40k | 87k | **128k** |
| ✅ verifier round 1 | 🟢 haiku | 00:53:49 | 00:55:10 | 1m21s | 0k | 0k | 37k | 42k | **79k** |
| ✅ reviewer round 1 | 🟣 opus | 00:55:10 | 00:56:48 | 1m37s | 0k | 9k | 90k | 657k | **757k** |
| ✅ scribe T0.11 | 🟢 haiku | 00:56:49 | 00:57:15 | 0m26s | 0k | 6k | 49k | 149k | **205k** |
| ✅ explainer T0.11 | 🔵 sonnet | 00:56:49 | 00:57:54 | 1m04s | 0k | 9k | 77k | 386k | **474k** |
| ✅ docs check T0.11 1 | 🟢 haiku | 00:57:54 | 00:57:58 | 0m04s | 0k | 0k | 36k | 39k | **76k** |
| ✅ scribe T0.11 (timings) | 🟢 haiku | 00:57:58 | 00:58:02 | 0m03s | 0k | 0k | 37k | 44k | **81k** |

### 5. ticket-run · 2026-11-28 00:58:08 to 01:00:58 · ⏱️ 2m49s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 00:58:08 | 00:58:54 | 0m45s | 4 |
| Waves | | | not run | 0 |
| Verify | 00:58:54 | 01:00:20 | 1m26s | 1 |
| Review | | | not run | 0 |
| Finish | 01:00:21 | 01:00:58 | 0m37s | 3 |

Tokens of this run: 0k · 6k · 314k · 559k · **880k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.11 | 🟢 haiku | 00:58:08 | 00:58:22 | 0m13s | 0k | 3k | 42k | 91k | **137k** |
| ✅ plan check T0.11 | 🟢 haiku | 00:58:22 | 00:58:26 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.11 | 🟢 haiku | 00:58:26 | 00:58:38 | 0m12s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.11 | 🔵 sonnet | 00:58:39 | 00:58:54 | 0m14s | 0k | 0k | 40k | 87k | **128k** |
| ✅ verifier round 1 | 🟢 haiku | 00:58:54 | 01:00:20 | 1m26s | 0k | 0k | 37k | 82k | **120k** |
| ✅ scribe T0.11 | 🟢 haiku | 01:00:21 | 01:00:29 | 0m08s | 0k | 1k | 46k | 94k | **142k** |
| ✅ docs check T0.11 1 | 🟢 haiku | 01:00:29 | 01:00:34 | 0m04s | 0k | 0k | 37k | 79k | **116k** |
| ✅ integrator finish T0.11 | 🔵 sonnet | 01:00:35 | 01:00:58 | 0m22s | 0k | 0k | 37k | 43k | **81k** |
<!-- /timings -->
