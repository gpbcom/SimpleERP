# T1.51: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.51`

## What changed

- The 14 devops endpoints that read their body as a dictionary now take a typed body: `Annotated[<Model>, Body(...)]`. The checks they did by hand are now model validators that FastAPI runs before the endpoint. The new models are `VoteBallot`, `BudgetSetting` and three vulnerability-case `*Body` models; the other endpoints reuse their existing models.
- Free-form documents are named `RootModel`s: the raw and logging configuration, the OpenAPI document, the A2A card, a tool's JSON Schema, the MCP tool arguments and a company's live data. The repositories, `LogService`, `ContractService.check`, `EnvironmentOverrides.apply`, the MCP servers, `A2aAgent.card` and `ToolRunner.input_schema` take and return these models.
- `RunProblemHandler` names the body fields of a `RequestValidationError` on every route, taken from `loc` only and never from values. `UNNAMED_BODIES` is gone, so customer, budget, rights and vulnerability-case refusals now carry `fields`, and a refused vote names `request_id` instead of `request`. The person chose this on 2026-12-10, and the approved plan records it.
- The new `tests/conventions/signatures/` scanner fails on a public method, an endpoint, or a generic base class that uses `Dict`, `dict` or `Mapping[str, JsonValue]`, nested or through a same-file alias. It leaves out validators, private names, `RootModel` bases and `FORCED_ANNOTATIONS`.
- AGENT.md gains the D590 rules under Typing and Pydantic models. It was condensed elsewhere to stay inside the always-loaded byte budget.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. The conventions test fails on fixtures (nested, alias, base class) and passes on the repo with only FORCED_ANNOTATIONS | `tests/conventions/signatures/test_signature_scanner.py`, `test_signatures.py::test_the_repository_follows_the_rule`; tests-evidences/pytest.txt | ✅ Pass |
| 2. No public method or endpoint in backend/, plugins/, sdk/ takes or returns Dict[str, JsonValue] | `test_signatures.py`; tests-evidences/pytest.txt | ✅ Pass |
| 3. Each body endpoint takes a typed body whose model holds the former hand checks | `backend/devops/tests/api/test_openapi.py::test_each_body_endpoint_names_its_request_model`, `test_no_request_body_is_an_untyped_object` | ✅ Pass |
| 4. A refused body is 422 with DEVOPS-REQUEST-01 and the same fields at fault | `test_rights.py`, `test_run.py`, `test_copy.py`, `test_comments.py`, `test_rating.py`, `test_votes.py`, `test_budget.py`, `vulnerability_case/test_create.py`; tests-evidences/pytest-backend-devops.txt | ✅ Pass, with the planned difference: fields are now named on every route (person's choice, in the approved plan) |
| 5. Repositories, LogService, MCP servers, A2aAgent, ToolRunner, ContractService, EnvironmentOverrides take and return erp_models models, free-form ones as RootModels | Diff; `test_signatures.py`; tests-evidences/pytest-backend-platform.txt, pytest-backend-shared-config.txt | ✅ Pass |
| 6. Each new model has Test<Model> with six tests; importers.yaml regenerated | tests-evidences/pytest-backend-models.txt (5768 passed); `tests/ci/models/test_model_importers.py` in pytest.txt | ✅ Pass. The three models with no default use the repository's existing `test_none_is_refused...` form |
| 7. OpenAPI: only request schemas added; paths, roles, statuses, tags, operationIds and response schemas unchanged | Compared openapi-before.json at HEAD with now: 15 schemas added, only `requestBody` changed on the 14 operations. DevOpsAgentRun's description text changed, its fields did not | ✅ Pass |
| 8. `readmes.py check` prints nothing; every CI job passes | tests-evidences/readmes.txt (empty), mypy.txt (no issues in 839 files), pytest*.txt, ruff-check.txt, docker-build-*, playwright-* | ✅ Pass |

## Look at first

- **What a refused body now returns.** Every body refusal returns `fields` built from `RequestValidationError.loc[1]`, or from the SE exception's class name, and never a value. An unknown key's own name comes back to the sender, but only to the same caller. Read `_fields_of` and `FIELD_ERRORS`, and confirm you still want the customer bodies (comments, rating, offer choice) to name fields where T1.35 named none: `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`.
- **Who `changed_by` is.** The vulnerability-case endpoints build the full model from the body plus the role header, so a `changed_by` in the body is refused as an unknown key: `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`, `backend/models/src/erp_models/schema/requests/github/vulnerability_case/body/`.
- **Company isolation.** The company still comes only from the `X-SimpleERP-Company` header (`get_company`), never from a body: `backend/devops/src/erp_devops/api/v1/request/status.py`, `api/v1/request/vote.py`. `CompanySourceRepository.read` is still keyed by company: `backend/devops/src/erp_devops/storage/copy/company_source.py`.
- **What the scanner reports and skips:** `tests/conventions/signatures/signature_scanner.py`.
- **The AGENT.md condensation:** read the word diff for rules you want to keep.

## Assumptions accepted

- The worker assumptions (K13 environment, K13 completeness, K17 wording and placement, the FIX-AGENT.md budget and its removed scope sentence, the K05 echo helper) are all accepted. Each is harmless and the evidence passes.
- The plan's choices are accepted: fields named on every route, the vote now naming `request_id`, rights refusals returned as problem+json, DevOpsAgentRun in serialization schema mode, the RootModel placements, and the `spend` request domain. The person approved them, and they match D590's assumptions.
- TICKET.md's D590 scope assumptions are accepted as written.

## Follow-ups

- AGENT.md lost three rules while being condensed: short DEBUG lines, `_unsupported` covered by its own ERROR log, and shared validators being allowed. Put them back and drop the T1.51-specific placement sentence instead. Also fix the dangling 'only for those' in CI/CD step (1).
- The scanner misses PEP 695 `type X = Dict[str, JsonValue]` aliases and aliases imported from another module.
- `copy.py` keeps a pointless `refresh_request = payload` alias.
- DevOpsAgentRun's published description changed because its docstring gained a line. Move that line to Notes if the text should stay as it was.
- `ToolRunner.invoke` re-validates the tool schema through a RootModel on every call. Use a private raw helper on that hot path.
