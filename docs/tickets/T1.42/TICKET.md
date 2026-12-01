# T1.42: Models into `erp_models` by kind

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.42](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-42) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared.
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, the repository layout.

## What it delivers

- The models of the open packages' `models/` layers (31 model classes and 5 enums, with their exceptions, `erp_testing`'s included) moved into `erp_models`, by kind, to the modules D576 lists, with every import rewritten by a codemod of the harness, as [Repository layout](../../technical/architecture/repository-layout.md) and [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) say.
- `erp-config` and `erp-logging` depending on `erp-models`, with `uv.lock` updated.
- `backend/models/importers.yaml` written by its generator, with a test that passes and fails on an import it does not list.
- The conventions rules: no Pydantic model outside `backend/models/src/` except in the closed service, and an open service holds the layers `api`, `service` and `storage`, in `tests/conventions/`.
- `AGENT.md`'s Models library section.
- The READMEs and graphs of `backend/models/` and of every library (TKT-29), and the pages of `docs/technical/` that name a moved model (configuration, data model, tests and traceability).

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "`backend/models/` is the one models library of the open product: every Pydantic model, enum and model exception is defined there once, by kind, never by the package that uses it, and `importers.yaml` says which packages import each module."
- [🏗️ Configuration](../../technical/architecture/configuration.md): names configuration models that move into `erp_models`.
- [🏗️ Data model](../../technical/data/data-model.md): "Models are Pydantic classes of the models library, `backend/models/src/erp_models/`, organised by kind."
- [🏗️ Tests and traceability](../../technical/delivery/tests-and-traceability.md): names the tests and models whose paths change.

## Screens touched

- ➖ No screen: the ticket moves back-end models and their conventions tests and changes no front end.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the open packages after the move, **when** their folders are listed, **then** none has a `models/` package and every model, enum and exception is in `erp_models` by kind. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** the conventions tests, **when** the models rule runs, **then** it finds no Pydantic model outside `backend/models/src/` except in the closed service, and an open service holds only the layers `api`, `service` and `storage`. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** `backend/models/importers.yaml`, **when** its test runs, **then** it passes, and it fails on an import the file does not list. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** every package, **when** mypy and pytest run, **then** they pass, and both images build. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the docs, specifications, READMEs with their graphs (TKT-29) and infrastructure files the moves touch, **when** the ticket is done, **then** they are updated in the same pull request, `tests/layout/test_repository_paths.py` passes and `readmes.py check` prints nothing. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The `enums.py` and grouped exceptions of the open packages, see [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06).
- The platform's services and repositories per entity, see [T1.43](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43).
- The end of the transition and the rewrite of done tickets' documents, see [T1.44](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The closed `devops` service's own models, see [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05).

## Assumptions

- The roadmap row names no use case, business rule, entity, flow or requirement; the criteria restate its "done when" and D576 without adding facts, and the plan reads D576 for the list of modules by kind.
- `backend/platform` is the folder until T1.37 merges; the plan uses whichever exists when it is made.
- The "31 model classes and 5 enums" count is the roadmap's, and the plan checks it against the code.
