# T1.39: The entities library and its rules

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.39](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-39) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one `<Entity>Service` and one `<Entity>Repository` per entity on `BaseService` and `BaseRepository` of `erp-entities`

## What it delivers

- The shared library `erp-entities` (`backend/shared/entities/`, import `erp_entities`, AGPL-3.0-only, depending on `erp-models` only), with the abstract generic bases in the syntax of PEP 695 and `async`: `BaseRepository` (`create`, `read`, `update`, `delete`, `list`) and `BaseService` (`create`, `get`, `update`, `delete`, `list`), as [One abstract generic base per layer](../../technical/architecture/repository-layout.md#target-design-specified-in-gh-2-not-built-yet) sets.
- `NoPayload` in `erp_models/base/`, `SEOperationNotSupportedError` in `erp_models/exceptions/errors/`, and its 405 problem+json handler in `erp_context` (`backend/shared/context`), as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) sets.
- The conventions rules of the layers in `tests/conventions/`: a service's `service/` holds only `<entity>/<entity>_service.py` with its `<Entity>Service` on `BaseService` (beside `exceptions/`, `factories/` and `jobs/`), its `storage/` only `<entity>/<entity>_repository.py` with its `<Entity>Repository` on `BaseRepository` and no other public method, the bases found in `erp_entities` or in the closed service's own copies; the shared-name rule scoped to one layer.
- `AGENT.md`'s rules of the layers and the bases, as [Consequences of D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) lists.
- The new member of the uv workspace and `uv.lock`, the `COPY` lines of the Dockerfiles that list every member, and `.github/dependabot.yml` if it lists the libraries one by one.
- The README of `erp-entities` and the READMEs of `backend/shared/`, `backend/models/` and `backend/shared/context/`, with their graphs (TKT-29).

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md#target-design-specified-in-gh-2-not-built-yet): the tree, the one service and one repository per entity rule, and the abstract generic base per layer in `erp-entities`.
- [🏗️ Back end](../../technical/architecture/backend.md): one service and one repository per entity, the five operations, `SEOperationNotSupportedError` answered 405, `get` answering `None` as 404.

## Screens touched

- ➖ No screen: the ticket builds a back-end library, its conventions tests and documentation, and changes no front end.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure of `docs/specs/05-non-functional/`.

## Acceptance criteria

1. **Given** `erp-entities`, **when** its pytest and mypy run, **then** both pass, and the library depends on `erp-models` only. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** fixtures of a helper class in a layer, a second class in a file, a service or a repository off its base, and a repository with another public method, **when** the layer rules of `tests/conventions/` run, **then** each fails on its fixture and a conforming service passes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** an operation an entity does not support, **when** it is called, **then** it logs at `ERROR` and raises `SEOperationNotSupportedError`, which the handler of `erp_context` answers 405 problem+json. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** a new service that follows the layers, **when** the conventions tests run, **then** no change to `tests/conventions/` is needed. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the new workspace member, **when** `uv lock --check` runs and the images are built, **then** the lock check passes and both images still build. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
6. **Given** the docs, specifications, READMEs and infrastructure files the ticket touches, **when** it is done, **then** they are updated in the same pull request, `tests/layout/test_repository_paths.py` passes and `readmes.py check` prints nothing. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The move of the services under `backend/`, see [T1.37](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37).
- The `enums.py` files and grouped exceptions, see [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-38) and [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-41).
- The `devops` services and repositories per entity and its own copies of the bases, see [T1.40](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).
- The models into `erp_models` by kind and `importers.yaml`, see [T1.42](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-42).
- The `platform` services and repositories per entity, see [T1.43](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43).

## Assumptions

- The roadmap row names no use case, business rule, entity or flow: D576 and the design pages are the sources, and the acceptance criteria cite D576 only.
- Until T1.37 merges, the services are in `backend/<service>/`; the ticket's paths follow the roadmap row.
- The roadmap row says "if it lists the libraries one by one" for `.github/dependabot.yml`: the ticket changes it only when it does.
- The layer rules skip the packages of the transition list of `tests/conventions/` (D576, Consequences), so `platform` and `devops` do not fail before T1.40 and T1.43.
