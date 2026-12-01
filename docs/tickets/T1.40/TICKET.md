# T1.40: DevOps services and repositories per entity

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.40](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground. Goal: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature.
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one `<Entity>Service` and one `<Entity>Repository` per entity on the bases of `erp-entities`, and `devops` on its own copies.

## What it delivers

- The `devops` service's 16 service classes become 8 services (requests, user tickets, user features, ticket drafts, triage, health, configuration, logs) and its storage 4 repositories (requests, user tickets, vulnerabilities, configuration), each in its entity's folder, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) decides for the services and repositories of an entity.
- `devops`'s own copies of `BaseService`, `BaseRepository`, `NoPayload`, the unsupported-operation error and its 405 handler, written separately because the closed service may not link or copy AGPL code, as [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md) and [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) say.
- Every helper becomes a private method of the service or repository that uses it.
- The triage of T1.11: `triage` becomes `create`, the time left and the target become fields of the triage, and `check`, `acknowledge`, `resolve` and `flag_late` stay named commands.
- The routers call the five methods, the file endpoints become `async`, and the router maps a request to the receipt `POST /v1/intake/requests` answers.
- The `devops` README and its graph, and every page that names a removed class, updated in the same pull request (TKT-29).

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the layout of the services and of their layers that the `devops` service follows.

## Screens touched

- ➖ No screen: the ticket restructures the `devops` back end and builds no screen; the Playwright tests of `frontend/devops` only have to keep passing.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the `devops` service after the change, **when** the layer rules of T1.39 run on it, **then** they find nothing. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** each service and repository of `devops`, **when** its tests run, **then** each class has one parametrised test of its unsupported operations, and `devops`'s pytest and mypy pass. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** the `devops` service's own copies of the bases, `NoPayload`, the error and its handler, **when** the AGPL boundary test runs, **then** it passes. ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md))
4. **Given** the routers after the change, **when** `openapi.json` and the Bruno collection are compared with those before, **then** neither changes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the change, **when** the `devops` image is built and the Playwright tests of `frontend/devops` run, **then** the image builds and the tests pass. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
6. **Given** the docs, specifications, READMEs with their graphs and infrastructure files its moves touch, **when** the pull request is made, **then** they are updated in it and `tests/layout/test_repository_paths.py` passes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The move of the services under `backend/`, see [T1.37](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37).
- The `enums.py` and grouped exceptions of `devops`, see [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-38).
- The `erp-entities` library, the layer rules and the 405 handler of the open product, see [T1.39](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-39).
- The same conversion of the open product, see [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-41).

## Assumptions

- The roadmap names no use case, business rule, entity or flow for this refactor; the criteria restate the roadmap's "done when" and cite D576 and D388, and add no fact.
- The roadmap row names `backend/devops` (`backend/services/devops` until T1.37); the ticket works on whichever path exists when it runs.
- Which of the 16 current classes merge into which of the 8 services is left to the plan, within the lists the roadmap gives.
