# T1.75: One layout for the `api` layer

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.75](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-75) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: govern, tell, and build a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the layout of the services, their models, layers and files, with one layout for the `api` layer ([D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md)) among its decisions

## What it delivers

- Everything in the `api/` layer of `backend/devops` but `app.py`, `dependencies.py`, `lifespan.py` and `v1/` moved into `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (`a2a/`, `mcp/`, `tool/` and `bases/`), each file at the path and under the name that the tables of D600 give, as [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md#choice). The class names do not change.
- The classes of `backend/shared/context` and `backend/shared/logging` moved the same way, as the second table of [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md#choice).
- The import lines of the files that stay, `backend/platform` included, following the moves.
- The tests mirroring the new tree.
- The conventions test of the `api/` layer, and the scanner of the endpoints' answers reading the new folders, as [D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md#consequences) and [D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md).
- `AGENT.md`, the documents that name a moved file, and the READMEs with their graphs updated (TKT-29), as [the repository layout](../../technical/architecture/repository-layout.md).

## Features, use cases and business rules

- [📜 D600: One layout for the `api` layer](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md)
- [📜 D580: One folder per entity](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)
- [📜 D584: No kind suffix in file names, in every layer](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)
- [📜 D587: Endpoints return Pydantic models](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): says that beside `app.py`, `dependencies.py`, `lifespan.py` and `v1/`, the `api` layer holds only `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/` (specified, not built yet).
- [🏗️ Rules a test enforces](../../technical/architecture/conventions.md): the rules the conventions test of the `api/` layer joins.

## Screens touched

- ➖ No screen: the ticket moves Python files of the back end and the shared libraries, and changes no front end.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** the tables of D600, **when** the ticket is done, **then** each file of `backend/devops`, `backend/shared/context` and `backend/shared/logging` is at its new path under its new name, and its old path does not exist. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
2. **Given** `app.py`, `dependencies.py`, `lifespan.py` and the files of `v1/`, **when** compared with their state before, **then** they differ only in their import lines. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
3. **Given** the moved classes, **when** they are read, **then** their class names are unchanged. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
4. **Given** the OpenAPI documents of `devops` and `platform`, the A2A card and the list of MCP tools, **when** generated after the moves, **then** they are unchanged. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
5. **Given** a fixture with another file or folder directly in `api/` or in `ai/`, **when** the conventions test runs, **then** it fails, and it passes on the repository. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
6. **Given** the scanner of the endpoints' answers, **when** it runs, **then** it reads the new folders, leaving out `ai/` and `exception_handlers/`. ([📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md))
7. **Given** the documents, **when** they are read, **then** none names an old path as the present one, and the READMEs and graphs of the folders changed are updated. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))
8. **Given** the pull request, **when** CI runs, **then** every job passes. ([📜 D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md))

## Out of scope

- The five operations of the repositories, see [T1.76](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-76), which is merged first.
- The missing operations of the DevOps service, see [T1.55](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55), which waits for T1.75.
- The tickets T1.29 and T1.31, which wait for T1.75.
- Any change to an HTTP path, method, role, status code, body or tag.

## Assumptions

- The roadmap row says T1.75 runs after T1.53 and T1.76 are merged, and D600 says T1.75 runs after T1.53 and T1.76. Both are taken as prerequisites.
- The roadmap names no use case, business rule or entity for this ticket, so the acceptance criteria cite D600 and D587, the pages it delivers.
- The epic row has no anchor of its own, so the link goes to the epics table.
- The ticket touches no budget of `docs/specs/05-non-functional/`, as the roadmap row gives none.
