# T1.43: Platform services and repositories per entity

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.43](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one `<Entity>Service` and one `<Entity>Repository` per entity on `BaseService` and `BaseRepository` of `erp-entities`, and `devops` on its own copies

## What it delivers

First, the bases of `erp-entities` aligned with the `devops` copies of T1.40 ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)):

- `_unsupported(operation)` logs at `ERROR` and returns the `SEOperationNotSupportedError` that each unsupported operation raises, `raise self._unsupported("<operation>")`, in place of `_not_supported` raising it, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- No `__init__` in the bases, each subclass setting its logger in its own constructor, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- The same message text and docstring sections as the `devops` copies (`Raises: SEOperationNotSupportedError: Always.`), as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- The open product keeps its own page type (`CursorPage` of `erp_models`) and its own import of the error, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- The tests of the bases, and the `erp-entities` README and graph (TKT-29).

Then `platform`, built in the shape of D578 from the start:

- The `platform` service's 4 service classes become 3 services (contracts, health, problems), each one `<Entity>Service` on `BaseService` of `erp-entities`, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- The `platform` storage becomes 2 repositories (contracts, problems), each one `<Entity>Repository` on `BaseRepository` of `erp-entities`, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- The five operations are `async`: `get` in a service and `read` in a repository, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- Every class has its `__init__`, whose last parameter is `logger: Optional[Logger] = None`, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- Each repository a service uses is an `Optional` constructor parameter, built by default inside the constructor with the service's logger, in an attribute named after its entity, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- The unsupported operations and the commands beyond the five are listed in the class's `Notes:`, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- Blocking work sits in private sync helpers called through `asyncio.to_thread`, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- `api/dependencies.py` holds one `get_<entity>_service(request)` per service, reading the service the application factory builds once, as [D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- The contract comparator's methods become private methods of the contract service, with no collaborator class left, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- `GET /v1/health` calls `get(None)` of the health service, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) (a single resource answers `get(None)`).
- The application factory registers the 405 handler for `SEOperationNotSupportedError`, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- The `platform` README and its graph (TKT-29), and the pages of `docs/technical/` that name a removed class (the API page), as [API](../../technical/interfaces/api.md).
- Every document, specification, README, infrastructure file and workflow its moves touch, updated in the same pull request, with `tests/layout/test_repository_paths.py` passing.

## Features, use cases and business rules

- [D578 Every service and repository built like devops's](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md): the shape of every service and repository, the bases of `erp-entities` aligned with the `devops` copies, applied first to `erp-entities` and then to `platform` by this ticket.
- [D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md): one service and one repository per entity, the two abstract generic bases, `SEOperationNotSupportedError` answered 405, `get(None)`.
- [REQ-T05-03 problem+json errors](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md): errors are problem+json, which the 405 answer keeps.

## Technical pages it builds on

- [The service and repository layers](../../technical/architecture/service-and-repository-layers.md): the design page of the bases and the layers, which D578 says T1.44 brings up to date.
- [🏗️ Back end](../../technical/architecture/backend.md#target-design-specified-in-gh-2-not-built-yet): one `<Entity>Service` and one `<Entity>Repository` per entity, on the bases of `erp-entities`, with the five operations and the 405 answer.
- [🏗️ API](../../technical/interfaces/api.md#how-a-service-is-served): every resource is answered through one `<Entity>Service`; `openapi.json` and the Bruno collection of `platform`.

## Screens touched

- ➖ No screen: the ticket changes the `erp-entities` bases and the `platform` back end only, and its health and problem endpoints have no screen.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the bases of `erp-entities` after the alignment, **when** `erp-entities`'s pytest and mypy run, **then** they pass, the bases hold no `__init__`, and `_unsupported(operation)` logs at `ERROR` and returns the `SEOperationNotSupportedError` with the message text of `devops`'s copies. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
2. **Given** an operation a subclass of the aligned bases does not support, **when** it is called, **then** its body is `raise self._unsupported("<operation>")`, its docstring has `Raises: SEOperationNotSupportedError: Always.`, and each subclass sets its own logger in its constructor. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
3. **Given** the open product, **when** the aligned bases are read, **then** they keep their own page type (`CursorPage` of `erp_models`) and their own import of the error, and the `erp-entities` README and graph (TKT-29) are updated. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
4. **Given** the `platform` service after the change, **when** the layer rules of T1.39 run on it, **then** they find nothing: 3 services (contracts, health, problems) and 2 repositories (contracts, problems), each one class per entity on `BaseService` or `BaseRepository`. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** every service and repository of `platform`, **when** it is read, **then** it has the traits of D578: the five operations `async`, `get` in a service and `read` in a repository, an `__init__` ending with `logger: Optional[Logger] = None`, each repository a service uses an `Optional` constructor parameter built by default with the service's logger in an attribute named after its entity, the unsupported operations and the commands beyond the five listed in its `Notes:`, and blocking work in private sync helpers called through `asyncio.to_thread`. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
6. **Given** `api/dependencies.py` and the application factory of `platform`, **when** they are read, **then** there is one `get_<entity>_service(request)` per service, reading the service the factory builds once, and the factory registers the 405 handler. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
7. **Given** the contract comparator, **when** the contract service is read, **then** the comparator's methods are private methods of the contract service and no collaborator class remains. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
8. **Given** `GET /v1/health`, **when** it is called, **then** the router calls `get(None)` of the health service and answers as before. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
9. **Given** each service and repository class, **when** `platform`'s pytest runs, **then** it passes, each class with one parametrised test of its unsupported operations, and a repository's also asserting the `ERROR` log and that a refused `delete` keeps the record. ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))
10. **Given** an operation an entity does not support, **when** it is reached, **then** the 405 handler registered by the application factory answers a problem+json error, and its test passes. ([REQ-T05-03](../../specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md), [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
11. **Given** the committed API, **when** the contract tests and the Bruno collection run, **then** `openapi.json` and the Bruno collection do not change. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
12. **Given** the `platform` image and `compose.e2e.yaml`, **when** the image is built and the Playwright tests run, **then** the image builds and the tests pass. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
13. **Given** the pull request, **when** the documents are checked, **then** the docs, specifications, READMEs with their graphs (TKT-29) and infrastructure files its moves touch are updated, and `tests/layout/test_repository_paths.py` passes. ([D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The move of the services under `backend/`, see [T1.37](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37).
- The layer rules and the first two bases of `erp-entities`, see [T1.39](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-39); this ticket only aligns them with D578.
- The models into `erp_models` by kind, see [T1.42](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-42).
- The `devops` service's services, repositories and copies of the bases, built by [T1.40](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40); this ticket does not change them.
- The tests of `tests/conventions/` that enforce each trait of D578 everywhere, the conversion of every remaining service and repository, `devops` leaving `ENTITY_LAYERS_PENDING`, the update of the design page, the end of the transition and the rewrite of done tickets' documents, see [T1.44](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44).

## Assumptions

- The roadmap names no use case, business rule, entity or flow for this ticket, so its criteria cite D578, D576 and the problem+json requirement, the pages that settle what it builds.
- T1.37 to T1.40 and T1.41 to T1.42 are taken as merged when this ticket runs (ticket graph dependencies T1.39, T1.40 and T1.42); until T1.37 merges, `platform` is at `backend/platform` (`backend/services/platform` until T1.37), as the roadmap row says.
- The roadmap does not name the entities' resource paths beyond health; the contracts and problems services keep the routes and responses `openapi.json` already has, since it must not change.
- The technical pages' "Target design" headings are written as they are today ("specified in GH-2, not built yet"); anchors follow them.
- The design page [The service and repository layers](../../technical/architecture/service-and-repository-layers.md) still describes the raising `_not_supported`; D578 leaves its update to T1.44, so this ticket does not rewrite it.
