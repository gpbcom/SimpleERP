# T0.09: Progress

**Status:** 🟡 Planned

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [REQ-T01-02](../../specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)
- [I-T02-02](../../specs/03-technical/t02-identity-and-access/interfaces/i-t02-02-policy-decision-library.md)
- [REQ-T02-02](../../specs/03-technical/t02-identity-and-access/requirements/req-t02-02-policies-one-library.md)
- [REQ-T05-03](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)
- [REQ-T02-06](../../specs/03-technical/t02-identity-and-access/requirements/req-t02-06-refusals-audited.md)
- [📜 D405](../../specs/06-decisions/technical/d405-architecture-and-scalability.md)
- [📜 D406](../../specs/06-decisions/technical/d406-back-end.md)
- [📜 D414](../../specs/06-decisions/technical/d414-security-design.md)
- [📜 D410](../../specs/06-decisions/technical/d410-api-style-and-auth.md)
- [📜 D122](../../specs/06-decisions/ux/d122-error-message-standard.md)
- [📜 D438](../../specs/06-decisions/technical/d438-repository-layout.md)
- [🏗️ Back end](../../technical/architecture/backend.md)
- [🧱 Data isolation](../../specs/05-non-functional/data-isolation.md)
<!-- /ticket:specs -->

## 📝 Events

| Time | Event | By | Result |
| --- | --- | --- | --- |
| 2026-11-27 18:18 | Plan written: 18 tasks, 6 waves | planner | ⏳ Awaiting approval |
| 2026-11-27 18:28 | Plan approved by the person (group approval) | 👤 person | 🟢 Approved |
| 2026-11-27 21:46 | Wave 1: 7 of 7 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 7 integrated, 0 blocked, not committed |
| 2026-11-27 21:46 | Wave 2: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 1 integrated, 1 blocked, not committed |
| 2026-11-27 21:46 | Wave 3: 3 of 3 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 3 integrated, 1 blocked, not committed |
| 2026-11-27 21:46 | Wave 4: 3 blocking file(s) sent to their owners: backend/shared/context/tests/service/rights/conftest.py, backend/shared/context/tests/service/rights/test_policy.py, backend/shared/context/tests/service/context/conftest.py | workers | 🔁 |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 21:46 | Wave 4: 4 of 4 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 4 integrated, 1 blocked, not committed |
| 2026-11-27 21:46 | Wave 5: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 21:46 | Wave 6: 2 of 2 tasks done | workers | ✅ |
| 2026-11-27 21:46 | Integrate (Waves) | integrator | ✅ 2 integrated, 0 blocked, not committed |
| 2026-11-27 21:46 | Verify 1 (3 not applicable) | verifier | ❌ 1 failures |
| 2026-11-27 21:46 | Stopped: checks failing | verifier | ❌ open failure in pytest on tests: tests/ci/detect_changes/test_repository_layout.py::TestRepositoryLayout::test_the_front_end_apps_are_listed_as_typescript_projects and test_a_change_to_the_shared_front_end_packages_selects_every_front_end (2 failed, 1172 passed); the images list of the repository layout holds frontend/backoffice where the test expects none |
| 2026-11-27 21:46 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.09 continues it | person | ⚠️ |
| 2026-11-27 22:14 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-27 22:14 | Review 1 (full) | reviewer | ⚠️ 1 blocking, 8 follow-ups |
| 2026-11-27 22:14 | Integrate (Review) | integrator | ✅ 1 integrated, 1 blocked, not committed |
| 2026-11-27 22:14 | Review 2 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-27 22:14 | Integrate (Review) | integrator | ✅ 1 integrated, 1 blocked, not committed |
| 2026-11-27 22:14 | Review 3 (confirm fixes) | reviewer | ⚠️ 1 blocking, 0 follow-ups |
| 2026-11-27 22:14 | Stopped: blocking review findings left after the fix rounds; the person decides | scribe | ❌ Open blocking finding in uv.lock and backend/shared/context/pyproject.toml (TKT-5, TKT-6; CI runs `uv sync --locked --all-packages`, .github/workflows/python.yml:48; owner K08). The fix diff from dba37e44 only rewrites the evidence files of tests-evidences/, and uv.lock is still not among T0.09's own files (`ticket_tree.py diff --ticket T0.09 --name-only`). The state of T0.09 names backend/shared/context/pyproject.toml but no lock, while T0.10 still claims uv.lock. The uncommitted lock holds erp-context, so T0.09's single commit would leave the lock out of date and every `uv sync --locked` job would fail. Fix: add uv.lock to T0.09's own files, holding the lock resolved for develop plus backend/shared/context only, as agreed with T0.10 and T0.12. Re-running the verifier does not settle it, because `uv run` re-resolves the lock in the clean worktree. |
| 2026-11-27 22:14 | Work left uncommitted in /home/guillaume/Documents/Projects/Others/simple-erp on feature/tickets; /ticket-run T0.09 continues it | scribe | ⚠️ |
| 2026-11-27 22:19 | Plan change: new task K19 locks uv.lock on top of the committed lock, in its own worktree, after T0.10 is committed (the three tickets' runs undid each other's lock in the shared checkout). Library parked in .git/erp/parked/ until then | 👤 person (P0 standing order) | 🟢 Approved |
| 2026-11-27 22:27 | Wave 7: 1 of 1 tasks done | workers | ✅ |
| 2026-11-27 22:27 | Integrate (Waves) | integrator | ✅ 1 integrated, 0 blocked, not committed |
| 2026-11-27 22:27 | Verify 1 (3 not applicable) | verifier | ✅ passed |
| 2026-11-27 22:27 | Review 1 (full) | reviewer | ✅ 0 blocking, 9 follow-ups |
| 2026-11-27 22:27 | Waiting for the person's code review: nothing is committed or pushed until PLAN.md says **Push:** 🟢 Approved (TKT-18) | scribe | 👀 |
| 2026-11-27 22:30 | Push approved after the code review | 👤 person | 🟢 |
| 2026-11-27 22:30 | Verify 1 (3 not applicable) | verifier | ✅ passed |

## 🔜 Follow-ups

| File | What to change |
| --- | --- |
| backend/shared/context/README.md, docs/technical/security/security.md | The middleware trusts `X-Company-Id` and `X-User-Id` as sent. It checks no token and does not check that the user belongs to the company. That is acceptable while the gateway and identity tickets are out of scope, but it is an unrecorded assumption. Write it down (README and security.md): only the gateway sets these headers, after it validates the token, and strips them from client requests. A service must never be reachable without the gateway. Owner K18. |
| backend/shared/context/src/erp_context/models/refusals/refusal_code.py, backend/shared/context/conf/catalogs/refusal_codes.yaml, backend/shared/context/src/erp_context/api/problems/problem_builder.py, backend/shared/context/tests/models/refusals/test_refusal_code.py | Rename `title_key`, `why_key` and `action_key` to `title`, `why` and `action`, as `erp_models.errors.entries.ErrorCodeEntry` already does for the same reason. Owner K10. |
| backend/shared/context/conf/catalogs/refusal_codes.yaml, backend/models/conf/catalogs/error_codes.yaml | The refusal codes live in a second catalogue beside the shared `error_codes.yaml`, which says that later tickets add their own codes there. Register `CONTEXT-COMPANY-01`, `CONTEXT-USER-01`, `RIGHTS-DENIED-01`, `RIGHTS-DENIED-02` and `RIGHTS-COMPANY-01` in the shared catalogue, or record the decision to keep them apart. Owner K10, once the backend/models area is free. |
| backend/shared/context/src/erp_context/models/refusals/exceptions/access/se_access_denied_error.py, backend/shared/context/src/erp_context/models/refusals/exceptions/access/se_access_error.py | `SEAccessDeniedError.CODE` is always `RIGHTS-DENIED-02`, but the same class is raised for `no-policy` (RIGHTS-DENIED-01) and `other-company` (RIGHTS-COMPANY-01). A generic SEError handler that reads `CODE` would answer with the wrong code. Either derive the code from `reason`, or say in the docstring that `CODE` is not authoritative for this family. Owner K10. |
| backend/shared/context/README.md | The README says `RightsService.allowed` returns a `RightsDecision`. It returns `bool`, and `decide` returns the decision. It also says `public_paths` defaults to 'a list of paths', but the default is an empty list. Owner K18. |
| backend/shared/context/src/erp_context/models/context/record_ref.py, backend/shared/context/src/erp_context/models/context/user_context.py, backend/shared/context/src/erp_context/models/context/request_context.py, backend/shared/context/src/erp_context/models/rights/rights_decision.py | Write `Union[JsonValue, CompanyId]` (and the same for `UserContext`) instead of `JsonValue | CompanyId`. In rights_decision.py, move the `erp_models` import under the `# Third-party imports` comment. Owners K09 and K11. |
| docs/technical/architecture/backend.md | backend.md does not say yet that `erp_context` is built: T0.12 holds the file. Add a short paragraph once T0.12 releases it. Owner K18. |
| backend/shared/context/tests/api/rights/allow_action_policy.py, backend/shared/context/tests/service/rights/allow_action_policy.py | `AllowActionPolicy` is defined twice. Share one, for example from a common test helper module. Owners K05 and K07. |
| docs/technical/security/security.md, docs/tickets/T0.09/TICKET.md | security.md and TICKET.md say the audit trail writer comes 'later, in ticket T0.10'. On the roadmap T0.10 is the event outbox, and the writer of I-T03-01 will use it. The writer is not built in T0.10. Say instead that the audit writer of I-T03-01 comes in a later ticket. Owner K18. |

<!-- timings -->
## ⏱️ Timings

Measured from the agents' transcripts by `python3 .claude/scripts/reports/progress.py timings --ticket T0.09` (TKT-10).

| Measure | Value |
| --- | --- |
| 🕒 Ticket started | 2026-11-27 18:07:04 |
| 🕒 Last activity | 2026-11-27 22:31:21 |
| ⏱️ **Overall ticket time** (first start to last activity) | **4h24m17s** |
| 🤖 Time with agents working (sum of runs) | 48m14s |
| ⏸️ Time between runs (approvals, fixes) | 3h36m02s |
| 🔁 Workflow runs | 5 |
| 🪙 **Tokens consumed** (input, output, cache write, cache read) | **28.58M** |
| 📦 Context of a step's first call (smallest · median · largest) | 34k · 37k · 61k |

#### 🪙 Tokens by model

| Model | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- |
| 🟢 haiku | 0k | 78k | 1.23M | 3.24M | **4.55M** |
| 🔵 sonnet | 0k | 230k | 2.03M | 16.43M | **18.69M** |
| 🟣 opus | 0k | 88k | 375k | 4.88M | **5.34M** |
| **All models** | 1k | 397k | 3.63M | 24.55M | **28.58M** |

### 1. ticket-plan · 2026-11-27 18:07:04 to 18:18:44 · ⏱️ 11m40s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Ticket | 18:07:04 | 18:08:02 | 0m58s | 2 |
| Check | 18:08:02 | 18:08:19 | 0m16s | 3 |
| Plan | 18:08:20 | 18:17:09 | 8m49s | 1 |
| Write | 18:17:09 | 18:18:44 | 1m34s | 2 |

Tokens of this run: 0k · 95k · 384k · 2.71M · **3.19M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ done check T0.09 | 🟢 haiku | 18:07:04 | 18:07:09 | 0m05s | 0k | 0k | 38k | 35k | **74k** |
| ✅ ticket-writer T0.09 | 🔵 sonnet | 18:07:10 | 18:08:02 | 0m52s | 0k | 7k | 60k | 489k | **558k** |
| ✅ check TICKET.md T0.09 | 🟢 haiku | 18:08:02 | 18:08:06 | 0m03s | 0k | 0k | 35k | 38k | **74k** |
| ✅ ticket-writer fix T0.09 | 🔵 sonnet | 18:08:06 | 18:08:15 | 0m09s | 0k | 1k | 38k | 86k | **126k** |
| ✅ check TICKET.md T0.09 | 🟢 haiku | 18:08:16 | 18:08:19 | 0m03s | 0k | 0k | 2k | 71k | **73k** |
| ✅ planner T0.09 | 🟣 opus | 18:08:20 | 18:17:09 | 8m49s | 0k | 58k | 84k | 1.57M | **1.71M** |
| ✅ scribe T0.09 | 🟢 haiku | 18:17:09 | 18:18:40 | 1m30s | 0k | 26k | 89k | 378k | **495k** |
| ✅ check PLAN.md T0.09 | 🟢 haiku | 18:18:41 | 18:18:44 | 0m03s | 0k | 0k | 35k | 38k | **73k** |

### 2. ticket-run · 2026-11-27 21:28:06 to 21:47:06 · ⏱️ 19m00s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 21:28:06 | 21:28:49 | 0m42s | 4 |
| Waves | 21:28:52 | 21:45:55 | 17m03s | 29 |
| Verify | 21:45:55 | 21:46:53 | 0m57s | 1 |
| Review | | | not run | 0 |
| Finish | 21:46:53 | 21:47:06 | 0m13s | 1 |

Tokens of this run: 0k · 219k · 1.73M · 15.23M · **17.18M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.09 | 🟢 haiku | 21:28:06 | 21:28:23 | 0m17s | 0k | 4k | 39k | 125k | **170k** |
| ✅ plan check T0.09 | 🟢 haiku | 21:28:24 | 21:28:27 | 0m03s | 0k | 0k | 34k | 37k | **72k** |
| ✅ start rule T0.09 | 🟢 haiku | 21:28:27 | 21:28:35 | 0m08s | 0k | 0k | 34k | 37k | **72k** |
| ✅ integrator prepare T0.09 | 🔵 sonnet | 21:28:36 | 21:28:49 | 0m13s | 0k | 0k | 35k | 80k | **115k** |
| ✅ K01 test-writer | 🔵 sonnet | 21:28:52 | 21:30:29 | 1m37s | 0k | 13k | 53k | 437k | **504k** |
| ✅ K02 test-writer | 🔵 sonnet | 21:28:56 | 21:31:28 | 2m32s | 0k | 21k | 68k | 548k | **638k** |
| ✅ K03 test-writer | 🔵 sonnet | 21:28:59 | 21:30:27 | 1m27s | 0k | 6k | 48k | 567k | **622k** |
| ✅ K04 test-writer | 🔵 sonnet | 21:29:03 | 21:29:57 | 0m54s | 0k | 5k | 46k | 366k | **418k** |
| ✅ K05 test-writer | 🔵 sonnet | 21:29:07 | 21:31:18 | 2m11s | 0k | 17k | 66k | 823k | **908k** |
| ✅ K06 test-writer | 🔵 sonnet | 21:29:10 | 21:31:11 | 2m00s | 0k | 14k | 61k | 690k | **766k** |
| ✅ K07 test-writer | 🔵 sonnet | 21:29:13 | 21:31:11 | 1m57s | 0k | 13k | 71k | 743k | **828k** |
| ✅ integrator Waves | 🔵 sonnet | 21:31:35 | 21:31:52 | 0m17s | 0k | 0k | 36k | 119k | **156k** |
| ✅ K08 implementer | 🔵 sonnet | 21:31:54 | 21:32:47 | 0m53s | 0k | 4k | 44k | 554k | **604k** |
| ✅ integrator Waves | 🔵 sonnet | 21:32:48 | 21:33:03 | 0m15s | 0k | 1k | 39k | 255k | **296k** |
| ✅ K09 implementer | 🔵 sonnet | 21:33:06 | 21:36:26 | 3m19s | 0k | 23k | 83k | 1.79M | **1.89M** |
| ✅ K10 implementer | 🔵 sonnet | 21:33:08 | 21:35:52 | 2m43s | 0k | 22k | 82k | 1.36M | **1.47M** |
| ✅ K11 implementer | 🔵 sonnet | 21:33:10 | 21:34:13 | 1m03s | 0k | 6k | 48k | 569k | **624k** |
| ✅ integrator Waves | 🔵 sonnet | 21:36:27 | 21:36:41 | 0m14s | 0k | 0k | 38k | 123k | **162k** |
| ✅ K12 implementer | 🔵 sonnet | 21:36:43 | 21:37:58 | 1m14s | 0k | 2k | 40k | 215k | **257k** |
| ✅ K13 implementer | 🔵 sonnet | 21:36:45 | 21:37:35 | 0m49s | 0k | 3k | 47k | 379k | **430k** |
| ❌ K14 implementer | 🔵 sonnet | 21:36:47 | 21:38:08 | 1m21s | 0k | 7k | 56k | 584k | **648k** |
| ✅ K18 doc-writer | 🟢 haiku | 21:36:50 | 21:37:45 | 0m55s | 0k | 8k | 59k | 559k | **627k** |
| ✅ K05 test-writer (fix) | 🔵 sonnet | 21:38:24 | 21:38:54 | 0m30s | 0k | 2k | 39k | 215k | **256k** |
| ✅ K04 test-writer (fix) | 🔵 sonnet | 21:38:25 | 21:39:32 | 1m06s | 0k | 2k | 38k | 210k | **251k** |
| ✅ integrator Waves | 🔵 sonnet | 21:39:44 | 21:39:56 | 0m12s | 0k | 0k | 42k | 126k | **169k** |
| ✅ K14 implementer | 🔵 sonnet | 21:39:58 | 21:41:26 | 1m27s | 0k | 5k | 52k | 350k | **408k** |
| ✅ integrator Waves | 🔵 sonnet | 21:41:27 | 21:41:43 | 0m15s | 0k | 0k | 39k | 124k | **164k** |
| ✅ K15 implementer | 🔵 sonnet | 21:41:45 | 21:42:31 | 0m46s | 0k | 3k | 47k | 431k | **483k** |
| ✅ integrator Waves | 🔵 sonnet | 21:42:32 | 21:42:43 | 0m10s | 0k | 0k | 38k | 123k | **162k** |
| ✅ K16 implementer | 🔵 sonnet | 21:42:45 | 21:44:51 | 2m06s | 0k | 12k | 65k | 1.26M | **1.34M** |
| ❌ K17 implementer | 🔵 sonnet | 21:42:47 | 21:43:45 | 0m58s | 0k | 5k | 53k | 682k | **740k** |
| ✅ K17 implementer | 🔵 sonnet | 21:44:55 | 21:45:32 | 0m36s | 0k | 3k | 48k | 241k | **292k** |
| ✅ integrator Waves | 🔵 sonnet | 21:45:35 | 21:45:55 | 0m20s | 0k | 1k | 43k | 273k | **318k** |
| ✅ verifier round 1 | 🟢 haiku | 21:45:55 | 21:46:53 | 0m57s | 0k | 0k | 37k | 41k | **80k** |
| ✅ scribe T0.09 | 🟢 haiku | 21:46:53 | 21:47:06 | 0m13s | 0k | 2k | 41k | 179k | **223k** |

### 3. ticket-run · 2026-11-27 22:04:29 to 22:14:30 · ⏱️ 10m00s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:04:29 | 22:05:15 | 0m46s | 4 |
| Waves | | | not run | 0 |
| Verify | 22:05:15 | 22:06:14 | 0m58s | 1 |
| Review | 22:06:14 | 22:14:04 | 7m49s | 9 |
| Finish | 22:14:04 | 22:14:30 | 0m25s | 1 |

Tokens of this run: 0k · 38k · 594k · 3.79M · **4.43M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.09 | 🟢 haiku | 22:04:29 | 22:04:46 | 0m17s | 0k | 4k | 50k | 90k | **146k** |
| ✅ plan check T0.09 | 🟢 haiku | 22:04:46 | 22:04:50 | 0m04s | 0k | 0k | 37k | 79k | **116k** |
| ✅ start rule T0.09 | 🟢 haiku | 22:04:53 | 22:05:01 | 0m08s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.09 | 🔵 sonnet | 22:05:02 | 22:05:15 | 0m13s | 0k | 0k | 41k | 89k | **131k** |
| ✅ verifier round 1 | 🟢 haiku | 22:05:15 | 22:06:14 | 0m58s | 0k | 0k | 37k | 82k | **120k** |
| ✅ reviewer round 1 | 🟣 opus | 22:06:14 | 22:09:23 | 3m08s | 0k | 16k | 111k | 2.14M | **2.27M** |
| ✅ K08 implementer (fix) | 🔵 sonnet | 22:09:24 | 22:10:14 | 0m50s | 0k | 1k | 41k | 183k | **227k** |
| ✅ integrator Review | 🔵 sonnet | 22:10:15 | 22:10:27 | 0m12s | 0k | 0k | 38k | 128k | **167k** |
| ✅ verifier after review 1 | 🟢 haiku | 22:10:27 | 22:11:22 | 0m54s | 0k | 0k | 2k | 76k | **79k** |
| ✅ reviewer round 2 | 🟣 opus | 22:11:22 | 22:11:59 | 0m36s | 0k | 2k | 50k | 254k | **308k** |
| ✅ K08 implementer (fix) | 🔵 sonnet | 22:12:00 | 22:12:35 | 0m34s | 0k | 1k | 43k | 137k | **182k** |
| ✅ integrator Review | 🔵 sonnet | 22:12:36 | 22:12:46 | 0m10s | 0k | 0k | 6k | 165k | **172k** |
| ✅ verifier after review 2 | 🟢 haiku | 22:12:47 | 22:13:42 | 0m55s | 0k | 0k | 0k | 79k | **79k** |
| ✅ reviewer round 3 | 🟣 opus | 22:13:42 | 22:14:04 | 0m22s | 0k | 1k | 43k | 92k | **138k** |
| ✅ scribe T0.09 | 🟢 haiku | 22:14:04 | 22:14:30 | 0m25s | 0k | 5k | 51k | 153k | **211k** |

### 4. ticket-run · 2026-11-27 22:23:37 to 22:28:55 · ⏱️ 5m18s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:23:37 | 22:24:21 | 0m44s | 4 |
| Waves | 22:24:22 | 22:25:12 | 0m49s | 2 |
| Verify | 22:25:12 | 22:26:09 | 0m56s | 1 |
| Review | 22:26:09 | 22:27:44 | 1m35s | 1 |
| Finish | 22:27:44 | 22:28:55 | 1m11s | 4 |

Tokens of this run: 0k · 35k · 601k · 2.29M · **2.92M** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.09 | 🟢 haiku | 22:23:37 | 22:23:53 | 0m16s | 0k | 4k | 46k | 94k | **145k** |
| ✅ plan check T0.09 | 🟢 haiku | 22:23:53 | 22:23:56 | 0m03s | 0k | 0k | 37k | 39k | **77k** |
| ✅ start rule T0.09 | 🟢 haiku | 22:23:57 | 22:24:07 | 0m10s | 0k | 0k | 37k | 39k | **77k** |
| ✅ integrator prepare T0.09 | 🔵 sonnet | 22:24:07 | 22:24:21 | 0m13s | 0k | 0k | 42k | 89k | **132k** |
| ✅ K19 implementer | 🔵 sonnet | 22:24:22 | 22:25:01 | 0m38s | 0k | 0k | 44k | 127k | **173k** |
| ✅ integrator Waves | 🔵 sonnet | 22:25:01 | 22:25:12 | 0m10s | 0k | 0k | 41k | 177k | **219k** |
| ✅ verifier round 1 | 🟢 haiku | 22:25:12 | 22:26:09 | 0m56s | 0k | 0k | 37k | 42k | **80k** |
| ✅ reviewer round 1 | 🟣 opus | 22:26:09 | 22:27:44 | 1m35s | 0k | 8k | 84k | 818k | **911k** |
| ✅ scribe T0.09 | 🟢 haiku | 22:27:44 | 22:28:23 | 0m39s | 0k | 8k | 83k | 404k | **496k** |
| ✅ explainer T0.09 | 🔵 sonnet | 22:27:44 | 22:28:46 | 1m02s | 0k | 9k | 71k | 368k | **450k** |
| ✅ docs check T0.09 1 | 🟢 haiku | 22:28:46 | 22:28:51 | 0m04s | 0k | 0k | 37k | 39k | **77k** |
| ✅ scribe T0.09 (timings) | 🟢 haiku | 22:28:51 | 22:28:55 | 0m04s | 0k | 0k | 37k | 44k | **82k** |

### 5. ticket-run · 2026-11-27 22:29:06 to 22:31:21 · ⏱️ 2m15s

| Phase | Start | End | Elapsed | Steps |
| --- | --- | --- | --- | --- |
| Gate | 22:29:06 | 22:29:49 | 0m43s | 4 |
| Waves | | | not run | 0 |
| Verify | 22:29:49 | 22:30:43 | 0m53s | 1 |
| Review | | | not run | 0 |
| Finish | 22:30:43 | 22:31:21 | 0m37s | 3 |

Tokens of this run: 0k · 7k · 326k · 526k · **861k** (input · output · cache write · cache read · total)

| Step | Model | Start | End | Elapsed | Input | Output | Cache write | Cache read | Total |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| ✅ gate T0.09 | 🟢 haiku | 22:29:06 | 22:29:22 | 0m15s | 0k | 4k | 50k | 81k | **136k** |
| ✅ plan check T0.09 | 🟢 haiku | 22:29:22 | 22:29:25 | 0m02s | 0k | 0k | 36k | 39k | **76k** |
| ✅ start rule T0.09 | 🟢 haiku | 22:29:25 | 22:29:35 | 0m09s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator prepare T0.09 | 🔵 sonnet | 22:29:36 | 22:29:49 | 0m13s | 0k | 0k | 41k | 89k | **131k** |
| ✅ verifier round 1 | 🟢 haiku | 22:29:49 | 22:30:43 | 0m53s | 0k | 0k | 37k | 41k | **79k** |
| ✅ scribe T0.09 | 🟢 haiku | 22:30:43 | 22:30:53 | 0m09s | 0k | 1k | 49k | 150k | **201k** |
| ✅ docs check T0.09 1 | 🟢 haiku | 22:30:53 | 22:30:56 | 0m03s | 0k | 0k | 36k | 39k | **76k** |
| ✅ integrator finish T0.09 | 🔵 sonnet | 22:30:56 | 22:31:21 | 0m24s | 0k | 0k | 37k | 43k | **81k** |
<!-- /timings -->
