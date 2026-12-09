# T1.48: Endpoints in the FastAPI standard

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.48](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-48) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, every file named after its entity, the folders grouped by domain, kebab-case values and file names, no kind suffix in file names, every endpoint to the FastAPI standard, and kebab-case tags with `api/v1/` mirroring `service/`

## What it delivers

- In `backend/devops`, after T1.35 is merged (T1.35 converts `api/v1/request/status.py` and `api/v1/request/vote.py` in its task K36), the five other routers that inherit from `ResourceRouter` (`api/v1/budget/budget.py`, `api/v1/copy/copy.py`, `api/v1/cost/cost.py`, `api/v1/quality/quality.py` and `api/v1/vulnerability_case/vulnerability_case.py`) converted to the FastAPI standard of `api/v1/devops_agent/devops_agent.py`: a module-level `router = APIRouter(prefix=...)`, module-level decorated `async def` endpoints, and the services through `Depends(get_<x>)` providers of `api/dependencies.py` that read what `AppFactory` stores on `app.state`, `AppFactory` no longer building a router with its services passed in, as [D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).
- `api/v1/resource.py` removed once no subclass is left; a router that truly cannot be converted moved to `api/v1/routers/<entity>.py`, just under `api/v1/`, with the reason in its docstring `Notes:`, as [D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md).
- A test of `tests/conventions/` that fails on a class that inherits from `ResourceRouter` outside `api/v1/routers/` and on a router module that holds a class, each on a fixture of its breach, as [the conventions page](../../technical/architecture/conventions.md).
- Every endpoint of `backend/devops` and `backend/platform` with one kebab-case tag (`health`, `audit`, `costs`, `budgets`, `copies`, `quality`, `agent-runs`, `agent-rights`, `intake-requests`, `user-features`, `user-tickets`, `request-statuses`, `request-votes`, `vulnerability-cases`), set once on `APIRouter(tags=[...])` but in `api/v1/agent/devops_agent.py`, which keeps `agent-runs` and `agent-rights` on its decorators, and `AppFactory.TAGS` of each `api/app.py` naming the same tags, as [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- `api/v1/` of `devops` aligned on the folders and file names of `service/` (`api/v1/platform/audit.py`, `api/v1/platform/health.py`, `api/v1/spend/budget.py`, `api/v1/spend/cost.py`, `api/v1/agent/devops_agent.py`, `api/v1/agent/quality.py`, `api/v1/github/user/feature.py`, `api/v1/github/user/ticket/ticket.py`, `api/v1/github/vulnerability_case.py`, `api/v1/copy/copy.py` and `api/v1/request/` unchanged), `api/v1/resource.py` and `api/v1/routers/` the only exceptions, and its tests mirroring it, as [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- `service/health_data_guard/utils/guard.py` moved to `service/platform/utils/guard.py`, `service/health_data_guard/` removed, and its test moved to `tests/service/platform/utils/test_guard.py`, as [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- Tests of `tests/conventions/` that fail on a tag not in kebab case, on an endpoint without exactly one tag, on a tag missing from `AppFactory.TAGS` and on a router module of `api/v1/` with no service module at the same path, each on a fixture of its breach, with the domain areas of `tests/conventions/helpers.py` and the guard's layout test following the moves; `backend/devops/tests/api/openapi-before.json` and `backend/platform/openapi.json` regenerated for the tags only, as [the conventions page](../../technical/architecture/conventions.md).
- Every path, method, role, status code, body, problem, summary and `operationId` of the OpenAPI document unchanged (`backend/devops/tests/api/openapi-before.json` regenerated only for a description that follows a docstring).
- `AGENT.md`'s Layout, File shape and Rules a test enforces and [the conventions page](../../technical/architecture/conventions.md) updated; the README of `devops` and its graph redrawn (TKT-29); the documents that name a moved or removed file updated.

## Features, use cases and business rules

- [📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md): every endpoint follows the FastAPI standard, and a router class lives in `api/v1/routers/`.
- [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): kebab-case router tags, and `api/v1/` mirrors `service/`.
- [📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md): the repository layout after mega-trends, which D585 refines (every endpoint is an `async def`).
- [📜 D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md): no kind suffix in file names, which D585 and D586 refine for the routers.
- [📜 D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md): folders grouped by domain, which D586 refines for `api/v1/`.

## Technical pages it builds on

- [🏗️ Conventions](../../technical/architecture/conventions.md): the rules a test enforces, which the new tests and the rewritten rules update.
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md): the shape of the services that the `Depends` providers hand to the routers.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the layout of a service's `api/` layer, which the moves change.

## Screens touched

- ➖ No screen: the ticket changes only the back-end routers and their tags, and builds no screen.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the new test of `tests/conventions/` on `ResourceRouter`, **when** it runs on fixtures of a class that inherits from `ResourceRouter` outside `api/v1/routers/` and of a router module that holds a class, **then** each fails, and **when** it runs on the repository, **then** it passes. ([📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md))
2. **Given** `backend/devops`, **when** its classes are searched, **then** no class inherits from `ResourceRouter` outside `api/v1/routers/`, and `api/v1/resource.py` is gone unless a router lives in `api/v1/routers/`. ([📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md))
3. **Given** the five routers `budget`, `copy`, `cost`, `quality` and `vulnerability_case`, **when** they are read, **then** each is a module-level `APIRouter` with decorated `async def` endpoints and `Depends` providers of `api/dependencies.py`. ([📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md))
4. **Given** the OpenAPI document of `devops`, **when** it is regenerated, **then** it is unchanged but for its tags, and `backend/devops/tests/api/` passes. ([📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))
5. **Given** the new tests of `tests/conventions/` for the tags, **when** they run on fixtures of a tag not in kebab case, an endpoint without exactly one tag, and a tag missing from `AppFactory.TAGS`, **then** each fails, and **when** they run on the repository, **then** they pass. ([📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))
6. **Given** every endpoint of `devops` and `platform`, **when** its tags are read, **then** it has one kebab-case tag named in `AppFactory.TAGS`. ([📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))
7. **Given** the test of `tests/conventions/` that `api/v1/` mirrors `service/`, **when** it runs on a fixture of a router module with no service module at the same path, **then** it fails, and **when** it runs on the repository, **then** it passes, every router module of `api/v1/` but `resource.py` and `routers/` sitting at the path of a module of `service/`. ([📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))
8. **Given** `HealthDataGuard`, **when** its file is looked up, **then** `service/platform/utils/guard.py` holds it and `service/health_data_guard/` is gone. ([📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))
9. **Given** `tests/layout/test_repository_paths.py`, `readmes.py check` and the CI jobs, **when** they run, **then** the first passes, the second prints nothing (TKT-29), and every CI job passes. ([📜 D585](../../specs/06-decisions/technical/d585-endpoints-follow-the-fastapi-standard.md), [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md))

## Out of scope

- The two routers `api/v1/request/status.py` and `api/v1/request/vote.py`, converted by T1.35 in its task K36, see [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-35).
- The tickets that wait for this one and are planned again on the new style, see [T1.29](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-29), [T1.30](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-30) and [T1.31](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-31).
- The folders grouped by domain, the kebab-case values and the file names without kind suffix, done before, see [T1.47](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47).

## Assumptions

- The ticket starts after T1.35 is merged, as the roadmap row states.
- The roadmap row names no use case, business rule, entity, flow or budget, so none is linked; the criteria cite the decisions.
- Which router, if any, truly cannot be converted is settled by the plan; the conservative option is to convert all five and keep `api/v1/routers/` empty.
- The exact mapping of the current `api/v1/` folders (`devops_agent/`, `vulnerability_case/`) to the paths the roadmap lists is fixed by the plan, which follows the roadmap's list.
