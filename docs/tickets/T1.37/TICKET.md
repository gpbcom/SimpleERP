# T1.37: Services under `backend/`

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.37](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-37) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity on the bases of `erp-entities`, `devops` on its own copies

## What it delivers

- The move of `platform` and `devops` from `backend/services/<service>/` to `backend/<service>/`, each recognised by its `Dockerfile`, by a codemod of the harness (TKT-33), package and import names unchanged, with their sources, tests, `conf/`, `openapi.json`, READMEs and graphs, and `backend/services/README.md` merged into `backend/README.md`, as [D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) decides.
- Every file that names the old folders, in the same pull request: the uv workspace (`pyproject.toml`'s members and its per-file ignores of `api/v1/**`, `uv.lock`); both Dockerfiles; `compose.e2e.yaml`; `.github/workflows/python.yml` and `.github/dependabot.yml`; `bruno/platform/collection.bru`, regenerated with `--service backend/platform`; `frontend/packages/api-client/package.json` (`--input`), `frontend/packages/i18n/tests/errors/errorCatalog.test.ts` and the comments of `frontend/devops/e2e/fixtures/`.
- The tests that name the folders: `tests/layout/test_folder_readmes.py`, `tests/layout/test_uv_workspace.py`, `tests/infra/compose/e2e/helpers.py`, the services' `tests/image/` and `tests/contracts/`, and the AGPL boundary test.
- `AGENT.md`'s Commands, Layout, Mono-repo and Services; every page of `docs/specs/` (the roadmap and its ticket graph included) and of `docs/technical/`, and the open tickets' documents, as [Repository layout](../../technical/architecture/repository-layout.md) describes.
- The new test `tests/layout/test_repository_paths.py`: it scans `docs/specs/`, `docs/technical/`, every `README.md`, `AGENT.md`, `CLAUDE.md`, `infra/`, `compose.e2e.yaml`, the Dockerfiles, `.github/workflows/`, `.github/dependabot.yml`, `bruno/`, `pyproject.toml` and the `package.json` files, and fails on a relative link to a missing file, on a build or configuration path that does not exist (a Dockerfile `COPY` source, a Compose `context` or `dockerfile`, a Dependabot directory, a `package.json` `--input`) and on a retired path of its list (`backend/services/`); it reuses the link check of `ticket_tree.py docs`.
- The profiles of `infra/compose/`, the Helm charts and the Terraform modules name images, not source folders, and stay as they are.

## Features, use cases and business rules

- [📜 D576 Repository layout after mega-trends](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md): "Every micro-service sits directly under `backend/`, as `backend/<service>/`, and is recognised by its `Dockerfile`", and T1.37 rewrites `backend/services/<service>` as `backend/<service>` by script everywhere but in the documents of done tickets.
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md): the layout D576 revises; the rest of D438 stands.
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md): `devops` moves like `platform` and the AGPL boundary test keeps passing.

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the layout today and the target design; the page that names `backend/services/<service>/` and says T1.37 to T1.44 move the code into the new tree.

## Screens touched

- ➖ No screen: the ticket changes `frontend/packages` and the comments of `frontend/devops/e2e/fixtures/` only to rewrite folder paths, and builds no screen.

## Budgets touched

- The ticket touches no budget: the roadmap row and the specifications give it no measure.

## Acceptance criteria

1. **Given** the moved workspace, **when** `uv lock --check` runs, **then** it passes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
2. **Given** the moved services, **when** `docker compose -f compose.e2e.yaml build` runs, **then** every image builds, and the Playwright tests of `compose.e2e.yaml` pass on them. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
3. **Given** the infrastructure, **when** `helm lint infra/helm` and `terraform validate` of each root of `infra/terraform/` run, **then** they pass, unchanged. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
4. **Given** the pull request, **when** the CI runs, **then** every job passes. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
5. **Given** the repository after the move, **when** `backend/services/` is looked for, **then** no folder is left in it, and `grep -r backend/services` finds it only in the documents of done tickets. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
6. **Given** a fixture of each kind of dead path (a link to a missing file, a missing Dockerfile `COPY` source, a Compose `context` or `dockerfile`, a Dependabot directory, a `package.json` `--input`, a retired path), **when** `tests/layout/test_repository_paths.py` runs on it, **then** it fails on each, and it passes on the repository. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))
7. **Given** the moved `devops` service, **when** the AGPL boundary test runs, **then** it passes. ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md))
8. **Given** the docs, specifications, READMEs and infrastructure files the move touches, **when** the pull request is made, **then** they are updated in it, the READMEs with their graphs (TKT-29), and `readmes.py check` prints nothing. ([📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md))

## Out of scope

- `enums.py` and the grouped exceptions of `devops`, see [T1.38](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-38).
- The entities library and the layer rules, see [T1.39](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-39).
- The services and repositories per entity of `devops`, see [T1.40](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-40).
- The open product's conversion, see [T1.41](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-41), [T1.42](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-42) and [T1.43](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-43).
- The rewrite of the done tickets' documents and the end of the transition, see [T1.44](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44).

## Assumptions

- The roadmap row says the documents of done tickets keep the old paths until T1.44, so the codemod and the new test skip them. Which tickets count as done is read from `done_tickets()` of `tickets.py` (TKT-23).
- The `devops` service lives in the private repository of the closed service (phase page, "Where the code lives"). Whether this checkout holds its folder is settled at planning.
- The roadmap row names `backend/services/README.md` merged into `backend/README.md` but not how the two texts are combined. The planner chooses it under the `readme` skill.
- The row names no use case, business rule or requirement, so the acceptance criteria verify the decisions D576 and D388 only.
- The ticket graph gives T1.37 the dependency T1.11 only; the open tickets' own plans are planned again by their owners (D576).
