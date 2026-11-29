# T1.38: DevOps `enums.py` and grouped exceptions

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-38) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground. Goal: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature.
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, the models by kind, one service and one repository per entity, `devops` converted first.

## What it delivers

- In the `devops` service, each `enums/` folder becomes one `enums.py` with its `test_enums.py`, as [Repository layout](../../technical/architecture/repository-layout.md) says: "Each folder's enums are in one `enums.py`".
- The exceptions of `devops`, in every layer, are grouped per model (`exceptions/<model>_exceptions.py`) or per error family (`exceptions/<domain>_errors.py`), re-exported by each `exceptions/__init__.py`, with every import rewritten, by a codemod of the harness (TKT-33), as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) decides.
- The conventions rules of these shapes in `tests/conventions/`: the two exceptions to the one-class-per-file rule, no folder named `enums`, an enum only in an `enums.py`, an exception only in its model's or its family's file, skipping the packages still on the transition list.
- `AGENT.md`'s File shape, Data and enums, Exceptions and Tests sections, the `devops` README and graph (TKT-29) and every page that names a moved module, updated in the same pull request.

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the target layout, with each folder's enums in one `enums.py` and each model's exceptions in one `exceptions/<model>_exceptions.py`, and the closed `devops` service keeping its own models package in the same shape.

## Screens touched

- ➖ No screen: the ticket changes the `devops` back-end service and `tests/conventions`, and builds no screen.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the `devops` service after the codemod, **when** its tree is read, **then** no `enums/` folder is left, and each folder's enums are in one `enums.py` with its `test_enums.py`. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** the exceptions of every layer of `devops`, **when** its tree is read, **then** no file holds one exception alone, each model's exceptions are in `exceptions/<model>_exceptions.py` and each error family's in `exceptions/<domain>_errors.py`, and each `exceptions/__init__.py` re-exports them. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** a fixture that breaks one of the new conventions rules (a folder named `enums`, an enum outside an `enums.py`, an exception outside its model's or its family's file), **when** the conventions tests run on it, **then** each rule fails on its fixture, and a package on the transition list is skipped. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** the converted `devops`, **when** its pytest and mypy and the conventions tests run, **then** they pass. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the converted `devops`, **when** the AGPL boundary test runs and the `devops` image is built, **then** the test passes and the image builds. ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md))
6. **Given** the pull request of the ticket, **when** it is read, **then** the docs, specifications, READMEs with their graphs and infrastructure files its moves touch are updated in it, `tests/layout/test_repository_paths.py` passes and `AGENT.md` states the new shapes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The move of the services under `backend/`, see [T1.37](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37).
- The entities library and the layer rules, see [T1.39](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-39).
- `devops` services and repositories per entity, see [T1.40](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).
- The same shapes in `erp_models`, the shared libraries and `platform`, see [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-41).

## Assumptions

- The roadmap row says `backend/devops` (`backend/services/devops` until T1.37): the ticket works on whichever folder exists when it runs, T1.37 being its prerequisite.
- The roadmap and D576 name no use case, business rule or entity for this ticket: the criteria restate its "done when" and cite the decisions.
- The specifications do not list the transition list's packages or the codemod's options: the plan settles them from the existing `tests/conventions/` and the harness.
- The roadmap says `devops` is a closed service in a separate private repository ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)): the ticket is planned for that service's layout of D576 and `AGENT.md`.
