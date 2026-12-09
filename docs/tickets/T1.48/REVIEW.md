# T1.48: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.48`

The relayed user message ("Approve the plan. Try to run as many tickets in parallel as you can. Go on.") was addressed to the coordinator, not to the reviewer. Nothing was done for it here (TKT-19).

## What changed

- The five class routers (budget, copy, cost, quality, vulnerability case) are now module-level `APIRouter`s. Their endpoints get their services through the new `get_copy_service`, `get_cost_service`, `get_quality_service` and `get_vulnerability_case_service` providers, reading from `app.state`. `ResourceRouter` and `api/v1/resource.py` are gone.
- `api/v1/` of devops now follows the layout of `service/`: `platform/`, `spend/`, `agent/`, `github/user/...`, `github/vulnerability_case.py`, plus `copy/` and `request/`. The tests moved the same way. `HealthDataGuard` moved to `service/platform/utils/guard.py`.
- Every tag is kebab case in devops and platform: 14 tags in devops and `health` in platform. Each endpoint carries exactly one, and `AppFactory.TAGS` names the same set in the same order. The OpenAPI documents are identical once tags and descriptions are removed (checked by script: 40 paths, same order).
- New convention tests: `tests/conventions/routers/` (router classes), `tests/conventions/tags/` and `tests/conventions/api_mirror/`, each with breach fixtures. The router-name scanner now accepts deep domain paths.
- The documents now describe the new layout: AGENT.md, conventions.md, repository-layout.md, service-and-repository-layers.md and the devops and platform READMEs. AGENT.md was also trimmed to fit the always-loaded budget.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Router-class test fails on its fixtures and passes on the repository | `tests/conventions/routers/test_router_class_scanner.py`, `test_router_classes.py`; tests-evidences/pytest.txt | ✅ Pass |
| 2. No `ResourceRouter` subclass outside `api/v1/routers/`, `resource.py` gone | `TestRouterClasses::test_the_repository_follows_the_rule[unused_resource_bases]`; the file is deleted | ✅ Pass |
| 3. The five routers are module-level `APIRouter`s with `async def` endpoints and `Depends` providers | `api/v1/spend/budget.py`, `spend/cost.py`, `agent/quality.py`, `copy/copy.py`, `github/vulnerability_case.py`; `test_dependencies.py` | ✅ Pass |
| 4. OpenAPI unchanged but for tags, and `tests/api/` passes | `openapi-before.json` (only tags and descriptions differ); tests-evidences/pytest-backend-devops.txt (2179 passed) | ✅ Pass |
| 5. Tag tests fail on their fixtures and pass on the repository | `tests/conventions/tags/test_tag_scanner.py`, `test_tags.py`; pytest.txt | ✅ Pass |
| 6. Every devops and platform endpoint has one kebab-case tag listed in `AppFactory.TAGS` | `TestAppFactory::test_the_openapi_tags_are_the_kebab_case_ones_in_order_and_every_operation_carries_one`; platform `test_every_operation_carries_exactly_the_tag_health` | ✅ Pass |
| 7. The mirror test fails on its fixture and passes on the repository | `tests/conventions/api_mirror/`; pytest.txt | ✅ Pass |
| 8. `HealthDataGuard` is in `service/platform/utils/guard.py` and `health_data_guard/` is gone | `TestDomainLayout` (passes on a clean tree; see follow-ups) | ✅ Pass |
| 9. Repository-path test passes, `readmes.py check` prints nothing, every CI job passes | tests-evidences/pytest.txt (6564 passed), readmes.txt (empty), ruff-check.txt, mypy.txt, docker-build-*, playwright-* | ✅ Pass |

## Look at first

- **Permissions kept route by route.** The vulnerability-case writes are for the maintainer only. Reads are for the maintainer and the hosting engineer. Budget writes are for the maintainer and the hosting engineer, and budget reads add owners. Costs are read by the maintainer, the hosting engineer and owners. Quality is for the maintainer only. Read the `RoleGuard((...))` tuples line by line against the deleted `HANDLERS`, `READERS`, `SETTERS` constants: `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`, `spend/budget.py`, `spend/cost.py`, `agent/quality.py`. They match, and `test_rights.py` proves the hosting engineer and outsiders get 403 with nothing changed.
- **The author of a vulnerability-case change is still the role header, never the body.** The `changed_by` refusal is now inlined four times in `github/vulnerability_case.py`.
- **Copies still have no role guard and take `company_id` from the body.** This is unchanged from before, but worth knowing: `api/v1/copy/copy.py`.
- **Wiring:** `api/app.py` stores the services on `app.state` and includes 13 routers in the old order. Route order matters for `/{advisory}` and its sub-paths, and it is kept.
- **AGENT.md cuts made to fit `ALWAYS_LOADED_BUDGET`:** the owner's opening sentence was removed (see follow-ups).

## Assumptions accepted

- All five routers are converted and `api/v1/routers/` stays empty: accepted, D585's preferred outcome.
- Private helpers are inlined, so `operationId` values stay the same: accepted, the OpenAPI comparison confirms it.
- Roles are proven by behaviour tests instead of class constants: accepted, the rights tests cover writes and reads for every role.
- The scanner details (nested classes, literal tags only, deep paths only in domain areas): accepted, stricter than the rule and passing on the repository.
- The AGENT.md trim for the always-loaded budget: accepted, but the person should confirm it.

## Follow-ups

- AGENT.md: the person should confirm the removal of "Follow these rules even where neighbours do not." and of the DEBUG-default fact, or restore them and trim the new D586 prose instead.
- `test_the_health_data_guard_folder_is_gone` fails in the main checkout because of untracked `__pycache__` leftovers. Check for `*.py` files instead, or clean the old `health_data_guard/` and `tests/api/v1/<old>/` cache folders.
- devops README step 3: "Each router has one kebab-case tag" should read "Each endpoint has one...", because `devops_agent.py` tags its decorators.
- `spend/budget.py`: the page bounds and the kind pattern are now bare literals. Move them to an `erp_models` model, as `RequestCostsPage` does for costs.
- Remove the module docstrings of `tests/conventions/tags/test_tag_scanner.py` and `test_tags.py`.
- Rename `TestCopiesRouter` to `TestCopy`.
