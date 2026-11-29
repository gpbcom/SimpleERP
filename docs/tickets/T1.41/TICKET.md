# T1.41: Open product `enums.py` and grouped exceptions

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-41) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared.
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, the repository layout.

## What it delivers

- The shapes of T1.38 in every open package: `erp_models`, the libraries of `backend/shared/` and `platform`. Each `enums/` folder becomes one `enums.py`, sorted by name, with its `test_enums.py`, and the exceptions are grouped per model or per error family, with every import rewritten by the codemod of T1.38, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) decides.
- These packages leave the transition list of the conventions rules of T1.38, and the `StrEnum` conventions test of `backend/models/` checks `enums.py`, as [Repository layout](../../technical/architecture/repository-layout.md) describes.
- The READMEs and graphs of the touched packages (TKT-29), and every page of `docs/` that names a moved module.

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "`backend/models/` (package `erp_models`)" holds the models of the open product organised by kind, and the page describes the layout that epic E1.10 builds.

## Screens touched

- ➖ No screen: the ticket reshapes back-end packages and their conventions tests and changes no front end.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** `erp_models`, the libraries of `backend/shared/` and `platform` after the codemod, **when** their folders are listed, **then** no `enums/` folder and no one-exception file is left, each folder's enums are in one `enums.py` with its `test_enums.py`, and the exceptions are grouped per model or per error family and re-exported by each `exceptions/__init__.py`. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** the conventions tests, **when** they run with these packages off the transition list, **then** they pass, and the `StrEnum` conventions test of `backend/models/` checks `enums.py`. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** each touched package, **when** pytest and mypy run, **then** they pass and the `platform` image builds. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** the docs, specifications, READMEs with their graphs (TKT-29) and infrastructure files the moves touch, **when** the ticket is done, **then** they are updated in the same pull request and `tests/layout/test_repository_paths.py` passes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- The `enums.py` and grouped exceptions of the closed `devops` service, see [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-38).
- The models of the open packages moved into `erp_models` by kind, see [T1.42](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-42).
- The platform's services and repositories per entity, see [T1.43](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43).
- The end of the transition and the removal of the transition list, see [T1.44](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap row names no use case, business rule, entity, flow or requirement; the criteria restate its "done when" and D576 without adding facts.
- The codemod and the transition list are those T1.38 delivers; the plan reads them as they stand when it is made, and T1.38 is a prerequisite.
- `backend/platform` is the folder until T1.37 merges; the plan uses whichever exists when it is made.
- The "transition list" is the one D576 names; T1.44 removes it for good, so this ticket only takes these packages off it.
