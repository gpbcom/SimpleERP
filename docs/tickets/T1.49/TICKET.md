# T1.49: Endpoints return Pydantic models

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.49](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-49) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, every file named after its entity, the folders grouped by domain, kebab-case values and file names, no kind suffix in file names, every endpoint to the FastAPI standard, kebab-case tags with `api/v1/` mirroring `service/`, and every endpoint returning a Pydantic model

## What it delivers

- In `backend/devops`, after T1.48 is merged, every endpoint returns a Pydantic model of `erp_models`, or a `List` of one, and never a dictionary, a `JsonValue`, a `JSONResponse` or another `Response`, as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- The 19 endpoints that return `Dict[str, JsonValue]` or a list of dictionaries converted: `api/v1/github/vulnerability_case.py` (`create_case`, `list_cases`, `case`, `history`, `change`, `confirm`, `close`, `send_report`, `record_fix` and `disclose`), `api/v1/spend/budget.py` (`set_budget`, `budget`, `run_admission` and `notices`), `api/v1/spend/cost.py` (`page` and `request_costs`), `api/v1/agent/devops_agent.py` (`list_runs`), `api/v1/agent/quality.py` (`report`) and `api/v1/request/status.py` (`record_event`), as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- The 8 endpoints that build a `JSONResponse` converted: `api/v1/copy/copy.py` (`refresh`, `status` and `mcp_config`, whose aliases are kept through `serialize_by_alias` or `response_model_by_alias`), `api/v1/agent/devops_agent.py` (`record_run`, `authorise_read` and `get_run`), `api/v1/request/vote.py` (`cast`) and `api/v1/request/status.py` (`offer_factory`); a fixed status code is set on the decorator and one that depends on the outcome on an injected `response: Response` parameter, as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- `withdraw` of `api/v1/request/vote.py` returns `None` with `status_code=204` on its decorator, as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- The response models added to `backend/models/src/erp_models/schema/responses/<domain>/`, or an existing model of `records/` returned when it is the whole answer, each new model with its `Test<Model>` and its six tests, and `backend/models/importers.yaml` regenerated, as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- The exception handlers of `api/exception_handlers/` and the A2A and MCP endpoints left as they are, as [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- A test of `tests/conventions/` that fails on an endpoint whose return annotation is not a `BaseModel` subclass or a `List` of one, on an endpoint that builds and returns a `JSONResponse(...)`, and on a `None` return without `status_code=204`, each on a fixture of its breach, as [the conventions page](../../technical/architecture/conventions.md).
- Every path, method, role, status code, field name and value, problem, summary, tag and `operationId` of the OpenAPI document unchanged, `backend/devops/tests/api/openapi-before.json` regenerated for the response schemas only.
- `AGENT.md`'s Layout and Rules a test enforces and [the conventions page](../../technical/architecture/conventions.md) updated; the README of `devops` and its graph redrawn (TKT-29).

## Features, use cases and business rules

- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): every endpoint returns a Pydantic model.
- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md): every endpoint follows the FastAPI standard, which D587 completes with the return type.
- [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): the paths of the routers that D587 names.
- [📜 D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no `Any` and no `object` in type annotations, the rule that a dictionary of `JsonValue` worked around.

## Technical pages it builds on

- [🏗️ Conventions](../../technical/architecture/conventions.md): the rules a test enforces, which the new test and the rewritten rules update.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the `schema/responses/<domain>/` kind of `erp_models` that receives the new response models.

## Screens touched

- ➖ No screen: the ticket changes only the response types of back-end endpoints and builds no screen.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the new test of `tests/conventions/`, **when** it runs on fixtures of an endpoint whose return annotation is not a `BaseModel` subclass or a `List` of one, of an endpoint that builds and returns a `JSONResponse(...)`, and of a `None` return without `status_code=204`, **then** each fails, and **when** it runs on the repository, **then** it passes. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
2. **Given** `backend/devops`, **when** its endpoints are read, **then** none returns a dictionary, a `JsonValue`, a `JSONResponse` or another `Response`, and only a `204` endpoint returns `None`. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
3. **Given** the 19 endpoints that returned dictionaries, **when** they answer, **then** each returns a model of `erp_models` with the former keys as its fields under the same names. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
4. **Given** the 8 endpoints that built a `JSONResponse`, **when** they answer, **then** each returns a model, its status code set on the decorator when fixed or on an injected `response: Response` when it depends on the outcome, and `copy`'s aliases are kept. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
5. **Given** `withdraw` of `api/v1/request/vote.py`, **when** it answers, **then** it returns `None` with `status_code=204` on its decorator. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
6. **Given** each new response model, **when** the tests of `backend/models` run, **then** its `Test<Model>` passes with the six tests, and `tests/ci/models/test_model_importers.py` passes with `importers.yaml` regenerated. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
7. **Given** the OpenAPI document of `devops`, **when** it is regenerated, **then** it is unchanged but for its response schemas, and `backend/devops/tests/api/` passes. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
8. **Given** the exception handlers of `api/exception_handlers/` and the A2A and MCP endpoints, **when** they answer, **then** they are unchanged. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
9. **Given** `readmes.py check` and the CI jobs, **when** they run, **then** the first prints nothing (TKT-29) and every CI job passes. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))

## Out of scope

- The A2A and MCP endpoints and the exception handlers, which D587 leaves out, see [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- The tickets that wait for this one and are planned again on its style, see [T1.29](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-29), [T1.30](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-30) and [T1.31](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-31).
- The shape of the routers, done before, see [T1.48](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-48).

## Assumptions

- The ticket starts after T1.48 is merged, as the roadmap row states.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; the criteria cite the decisions.
- A `204 No Content` endpoint returns `None`, as D587 assumes; the owner may forbid it.
- The A2A and MCP endpoints are out of the rule, as D587 assumes.
- An existing record of `erp_models` that is the whole answer is returned as it is, rather than copied into `schema/responses/`, as D587 assumes.
- The `<domain>` folders and names of the new response models, and the exact path of each router after T1.48, are fixed by the plan.
- The request in the workflow's task to approve the T1.49 plan and start running was addressed to the coordinator, not to this step; nothing was changed for it (TKT-19).
