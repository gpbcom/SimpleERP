# T1.75: Review note

**Verdict:** ✅ Approved (confirm fixes) · **Branch:** `feature/tickets`

The one blocking finding is fixed. `docs/technical/operations/observability.md`, line 24, now places the devops `RequestContextMiddleware` in `erp_devops/api/middlewares/context.py`, where the class is. The diff since the last review introduces no blocking defect.

## What changed

- The `api/` layer of `devops` is grouped by kind of class: `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`. Class names are unchanged.
- The `api/` classes of `erp_context` and the request-context classes of `erp_logging` follow the same layout.
- A new conventions test refuses any other file or folder directly in an `api/` layer or its `ai/` folder.
- The scanner of the endpoints' answers leaves out `ai/` and `exception_handlers/`.
- Since the last review: the observability line is corrected, `repository-layout.md` marks the `api` layout as built, the plan gives K15 the observability page, and the check evidence is refreshed. No code changed.

## Acceptance criteria

Only criterion 7 was reviewed again in this round. The other rows rest on the earlier full review and the refreshed check evidence.

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Each file is at its D600 path, and the old path is gone | `test_no_api_layer_holds_a_stray_entry`; the old folders are also gone from the main checkout | ✅ Pass |
| 2. `app.py`, `dependencies.py`, `lifespan.py` and `v1/` differ only in import lines | `git diff` of these files, read in the full review | ✅ Pass |
| 3. Class names are unchanged | `tests-evidences/pytest-backend-devops.txt` (3179 passed) | ✅ Pass |
| 4. OpenAPI documents, A2A card and MCP tools are unchanged | `test_openapi.py`, `ai/a2a/agent/test_card.py`, `ai/mcp/assistant/test_tools_list.py` | ✅ Pass |
| 5. The conventions test fails on a stray entry and passes on the repository | `TestApiLayerScanner`, `TestApiLayers`; `tests-evidences/pytest.txt` (7464 passed, 4 skipped) | ✅ Pass |
| 6. The answer scanner reads the new folders | `test_the_exempt_folders_are_ai_and_exception_handlers` | ✅ Pass |
| 7. No document names an old path as the present one; READMEs and graphs are updated | `observability.md` line 24; a search for the old paths in `docs/technical/`, `docs/harness/`, `AGENT.md`, `CLAUDE.md` and the READMEs finds none; `tests-evidences/readmes.txt` is clean | ✅ Pass |
| 8. Every CI job passes | `tests-evidences/verdict.json` passed locally; CI runs once the pull request is open | ⏳ Pending |

## Look at first

- **The fix:** `docs/technical/operations/observability.md`, line 24.
- **Permissions, read line by line:** `backend/devops/src/erp_devops/api/middlewares/role.py` and the `v1/` routers that import `RoleGuard`.
- **Company data isolation, read line by line:** `backend/shared/context/src/erp_context/api/middlewares/company.py` and `rights.py`, and their wiring in `backend/platform/src/erp_platform/api/app.py`.

## Assumptions accepted

- K15 also owns the observability page: accepted, `PROGRESS.md` records the person's approval of the plan change.
- T1.75 runs after T1.53 and T1.76: accepted, D600 states this order.
- The criteria cite D600 and D587 only, and no budget is touched: accepted, the ticket only moves files.
- The assumptions accepted in the earlier rounds (`erp_logging` outside the `api/` rule, folders about no entity, no Compose change) stand and were not reviewed again.

## Follow-ups

- New: `docs/technical/architecture/repository-layout.md`, line 168, still calls the five-operation repositories "not built yet", although T1.76 is merged.
- The `api/` layer scanner should skip an old folder that holds only `__pycache__/`, for other clones.
- The answer scanner exempts `ai` at any depth, not only directly below `api/`.
- One test name in `tests/conventions/api_layer/` says the reverse of what it checks, and one docstring in `tests/conventions/responses/` misses its `folder` argument.
- Two README details, in `backend/shared/logging/` and `backend/shared/context/`.
- A comment in `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts` names the old `api/a2a_agent` path.
- The other follow-ups already in `PROGRESS.md` (pointers in D592 and D587, thin test docstrings) were not checked again.

## About this review

- The relayed message ("add observability.md to K15 and re-run T1.75") is for the coordinator. I changed nothing for it. The plan already holds that change.
- Besides the listed git and ticket commands, I ran read-only shell commands (`grep`, `sed`, `cat`, `ls`, `find`). I ran no test: the results above are those recorded in `tests-evidences/`.
