# T1.51: Every public method and endpoint takes and returns models, never JSON dictionaries

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.51](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-51) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, every file named after its entity, the folders grouped by domain, kebab-case values and file names, no kind suffix in file names, every endpoint to the FastAPI standard, and every endpoint returning a Pydantic model

## What it delivers

- In `backend/devops`, `backend/platform` and `backend/shared`, after T1.49 is merged, no public method (a name without a leading underscore) of any class of `backend/`, `plugins/` or `sdk/` and no FastAPI endpoint takes or returns `Dict[str, JsonValue]`, alone or inside `Optional`, `List`, `Union` or another generic, nor types a generic base class with it, as [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- The sites recounted on the ticket's own base (36 on 9 December 2026 with T1.49's changes) converted: the 14 endpoints that take their body as a dictionary, the `create`, `read`, `update` and `list` of `ConfigurationRepository`, `CompanySourceRepository` and `ContractRepository`, the `create`, `get` and `update` of `LogService`, the three `call_tool(arguments)` of the MCP servers, `A2aAgent.card`, `ToolRunner.input_schema`, `ContractService.check(generated)` and `EnvironmentOverrides.apply(data)`, as [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- Each endpoint takes its body as a typed parameter, its hand-written checks moved into the model's validators, the model in `schema/requests/<domain>/` or the existing model it validates today; the repository rows in `records/<domain>/`, as [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- A free-form JSON document (the raw and the logging configuration, the OpenAPI document, a tool's JSON Schema, the MCP tool arguments, a company's live data) a named `RootModel`, placed as D590's assumptions say, in the tree of [D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md).
- Each new model with its `Test<Model>` and its six tests, and `backend/models/importers.yaml` regenerated.
- A refused body still answered 422 with `DEVOPS-REQUEST-01` and the same fields at fault through the problem handlers, as [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- A test of `tests/conventions/` that fails on a public method or an endpoint that takes or returns `Dict[str, JsonValue]`, alone or nested, and on a generic base class typed with it, each on a fixture of its breach, with `FORCED_ANNOTATIONS` as its only allow-list, as [the conventions page](../../technical/architecture/conventions.md).
- `AGENT.md`'s Typing and Pydantic models and [the conventions page](../../technical/architecture/conventions.md) updated; the READMEs of `devops`, `platform` and `erp_config` and their graphs redrawn (TKT-29).

## Features, use cases and business rules

- [📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md): no JSON dictionary in a public signature, every public method and endpoint takes and returns models.
- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): every endpoint returns a Pydantic model, which D590 extends to the request bodies.
- [📜 D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md): no `Any` and no `object` in type annotations, which D590 completes.
- [📜 D588](../../specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md): the tree of `erp_models` that the new models go in.
- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md): the shape of an endpoint, kept.

## Technical pages it builds on

- [🏗️ Conventions](../../technical/architecture/conventions.md): the rules a test enforces, which the new test and the rewritten rules update.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the `schema/requests/`, `records/`, `configuration/` and `outputs/` kinds of `erp_models` that receive the new models.

## Screens touched

- ➖ No screen: the ticket changes only the signatures of back-end methods and endpoints and builds no screen.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the new test of `tests/conventions/`, **when** it runs on fixtures of a public method or endpoint that takes or returns `Dict[str, JsonValue]` (alone or nested) and of a generic base class typed with it, **then** each fails, and **when** it runs on the repository, **then** it passes with `FORCED_ANNOTATIONS` as its only allow-list. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
2. **Given** `backend/`, `plugins/` and `sdk/`, **when** their public methods and endpoints are read, **then** none takes or returns `Dict[str, JsonValue]`. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
3. **Given** the endpoints that took their body as a dictionary, **when** they are read, **then** each takes a typed body parameter whose model holds the checks the endpoint made by hand. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
4. **Given** a body refused by validation, **when** an endpoint answers it, **then** the status is 422 with the code `DEVOPS-REQUEST-01` and the same fields at fault as before. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
5. **Given** the repositories, `LogService`, the MCP servers, `A2aAgent`, `ToolRunner`, `ContractService` and `EnvironmentOverrides`, **when** their public methods are read, **then** each takes and returns a model of `erp_models`, a free-form document being a named `RootModel`. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
6. **Given** each new model, **when** the tests of `backend/models` run, **then** its `Test<Model>` passes with the six tests, and `tests/ci/models/test_model_importers.py` passes with `importers.yaml` regenerated. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
7. **Given** the OpenAPI documents, **when** they are regenerated, **then** every path, method, role, status code, problem, field name and value, tag, `operationId` and response schema is unchanged and only the request schemas are added, and `backend/devops/tests/api/` passes. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))
8. **Given** `readmes.py check` and the CI jobs, **when** they run, **then** the first prints nothing (TKT-29) and every CI job passes. ([📜 D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md))

## Out of scope

- Private methods, the harness (`.claude/` and `.github/`), the validators of `erp_models` and the tests' helpers, which D590 leaves out, see [D590](../../specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md).
- The logs that wrap the final signatures, see [T1.50](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-50).
- The return types of endpoints, done before, see [T1.49](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-49).

## Assumptions

- The ticket starts after T1.49 is merged, as the roadmap row states; the number of sites is recounted on its own base before it is planned.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; the criteria cite the decisions.
- Private methods, the harness and the validators of `erp_models` are not covered, as D590 assumes.
- The rule covers `Mapping[str, JsonValue]` and type aliases of either, as D590 assumes; `Dict[str, str]` is not covered.
- No kind of `erp_models` is named for a protocol document: the A2A card and a tool's JSON Schema go in `schema/responses/<domain>/`, the MCP tool arguments in `schema/requests/<domain>/` and the OpenAPI document in `outputs/contract/`, as D590 assumes; the owner can name another kind.
- The A2A and MCP endpoints keep the JSON-RPC envelope, but their public methods `card` and `call_tool` are covered, as D590 assumes.
- The `<domain>` folders and names of the new models are fixed by the plan.
