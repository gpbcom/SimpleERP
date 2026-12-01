# Repository layout

How the SimpleERP repository is organised: back end, front end, shared models and libraries, plugins, SDK,
infrastructure, packs, documentation and workflows.

## Today

The repository follows the layout of D438 for its first folders. Every folder of the tree exists, with a README saying
what it holds:

- [`backend/`](../../../backend/README.md), with [`backend/models/`](../../../backend/models/README.md) (package
  `erp_models`, which holds every model of the open product), [`backend/shared/`](../../../backend/shared/README.md), and the services T1.37 moved up
  from the former services folder: [`backend/platform/`](../../../backend/platform/README.md) and
  [`backend/devops/`](../../../backend/devops/README.md), each with its README;
- [`frontend/`](../../../frontend/README.md), with [`frontend/backoffice/`](../../../frontend/backoffice/README.md),
  [`frontend/mobile/`](../../../frontend/mobile/README.md) and [`frontend/packages/`](../../../frontend/packages/README.md);
- [`plugins/`](../../../plugins/README.md) and [`sdk/`](../../../sdk/README.md), the plugin SDK;
- [`infra/`](../../../infra/README.md), with [`infra/compose/`](../../../infra/compose/README.md),
  [`infra/helm/`](../../../infra/helm/README.md) and [`infra/terraform/`](../../../infra/terraform/README.md);
- [`packs/`](../../../packs/README.md), with [`packs/countries/`](../../../packs/countries/README.md) and
  [`packs/sectors/`](../../../packs/sectors/README.md).

The uv workspace (`pyproject.toml` at the root) has as members `backend/models`, `backend/shared/*`, `backend/*`,
`plugins/*` and `sdk`. Those that exist on disk are `backend/models`, `backend/platform`, `backend/devops` and `sdk`; the
other members come with the tickets that create them. The pnpm workspace (`pnpm-workspace.yaml`) has two members that exist on disk: `frontend/backoffice` and
`frontend/mobile`. `frontend/portals/` and the front-end packages of `frontend/packages/` come with the later tickets of
the roadmap, as do the services, the shared libraries and the plugins.

The import rules of the layout are enforced by the tests of `tests/conventions/`, through the rules of its
`ConventionScanner` (`tests/conventions/convention_scanner.py`): `shared_models_imports`, where `erp_models` imports no
other package of the repository; `shared_library_imports`, where a library of `backend/shared/` imports only `erp_models`
and other libraries; and `plugin_and_sdk_imports`, where `plugins/` and `sdk/` import only `erp_models`. Two more rules hold the models:
`models_outside_the_library`, where a Pydantic model lives only in `backend/models/`, and
`models_packages_outside_the_library`, where a `models` package lives only there too. The packages are
found from the folders, so a new library or plugin needs no change to the tests.

## Target design (specified in GH-2, not built yet)

**Layout (D438, revised by D576).** One mono-repo, the back end and the front end separated. Epic E1.10 of P1 (T1.37
to T1.44) moves the code into this tree. T1.37 has moved the services from the former services folder to
`backend/<service>/`; T1.38 to T1.44 move the rest, the shared libraries and the packages' `models/` layers:

```text
backend/
  models/            erp_models: every Pydantic model, enum and model exception of the open product, organised by
                     kind (base, exceptions, ids, money, times, idempotency, paging, events, catalogs, configuration,
                     context, schema/requests, schema/responses, outputs, records, testing); imported by the services,
                     the libraries, plugins and the SDK
    importers.yaml   the workspace packages that import each module of erp_models; generated, read by CI and the
                     start rule
  shared/            shared libraries imported by the services (lifecycle, logging, configuration, company context and
                     rights, event outbox, metering client, country-pack rules library, test helpers, and entities:
                     BaseRepository and BaseService); no business rules and no models
  <service>/         one service per folder, recognised by its Dockerfile: Dockerfile, pyproject.toml, conf/, tests/
    src/erp_<service>/
      storage/       one <entity>/<entity>_repository.py per entity with stored data, on BaseRepository
      service/       one <entity>/<entity>_service.py per entity, on BaseService; factories/ and jobs/ for the runnables
      api/           the FastAPI application: routers, handlers, the app factory
frontend/
  backoffice/        one web app (D407)
  portals/           customer and supplier portals
  mobile/            the offline-first app
plugins/             first-party plugins, built on backend/models/
sdk/                 the plugin SDK (D425), built on backend/models/
infra/
  compose/           laptop and one-server profiles (D408, D421)
  helm/              an umbrella chart and a chart per service
  terraform/         modules/, ovhcloud/ and scaleway/: fully working deployments (REQ-T09-08)
packs/
  countries/         signed country packs as data (T11)
  sectors/           sector packs
docs/                specs/, functional/, technical/
.github/workflows/   ci, stage, release, and the DevOps agents' workflows (D437)
.claude/             the Claude Code harness
pyproject.toml, uv.lock   the uv workspace root: backend/models, backend/shared/*, backend/* (but backend/shared),
                     plugins/*, sdk
compose.e2e.yaml     the real images for Playwright (AGENT.md)
```

**Rules.**

- Each back-end micro-service sits directly under `backend/`, as `backend/<service>/`, recognised by its `Dockerfile`.
  Its package, `erp_<service>` (`erp_<service>_service` when a library already holds that name, as for the `config`
  service), is layered: storage (the repositories), service (the business logic), api (the endpoints); each layer calls
  only the one below, and all three import `erp_models` (AGENT.md, D576).
- **One service and one repository per entity**, an entity being a resource of the API: one `<Entity>Service` in
  `service/<entity>/<entity>_service.py` and one `<Entity>Repository` in `storage/<entity>/<entity>_repository.py`,
  each folder holding nothing else but its `exceptions/`. Every helper is a private method of the class that uses it,
  and a service may call another entity's repository. An entity with no stored data has no repository (D576).
- **One abstract generic base per layer**, in the shared library `erp-entities` (`backend/shared/entities/`):
  `BaseRepository` (`create`, `read`, `update`, `delete`, `list`) and `BaseService` (`create`, `get`, `update`,
  `delete`, `list`), generic in the syntax of PEP 695 and `async`. Every repository and every service implements the
  five; an operation the entity does not support raises `SEOperationNotSupportedError`, answered 405 problem+json, and
  its route is not exposed; `get` answers `None` as 404, and a single resource answers `get(None)` (D576).
- `backend/models/` is the one models library of the open product: every Pydantic model, enum and model exception is
  defined there once, by kind, never by the package that uses it, and `importers.yaml` says which packages import each
  module. Each folder's enums are in one `enums.py`, and each model's exceptions in one
  `exceptions/<model>_exceptions.py` (D576).
- What several business domains share is a library under `backend/shared/`, imported by the services; a service never
  imports another service. The one-service-per-entity and one-repository-per-entity rules do not apply to the
  libraries.
- Plugins and the SDK are separate: `plugins/` holds first-party plugins, `sdk/` the plugin SDK.
- No package has a command line: every service is a regular FastAPI application, built by its application factory and
  served by uvicorn, and no package of `backend/`, `plugins/` or `sdk/` holds a `cli` module, a `__main__.py` or a
  console script ([D406](../../specs/06-decisions/technical/d406-back-end.md), `AGENT.md`, "Layout").
- Outside this repository: the closed hosted services (D388, D415), the store's plugins and generated features, and the
  private GitOps repository of the hosted clusters (D420). The closed `devops` service keeps its own `models/` package
  and its own copies of the two bases, in the same shape, because it may not link AGPL code (D388, D576).
- Left out of the mega-trends layout: a shared storage library, shared Docker base images, a single root `tests/`,
  `__main__.py` and console scripts (D576).
- AGENT.md's "Mono-repo" section and the conventions tests (`tests/conventions/`) follow this layout since
  2026-11-27; the first tickets of phase P0 create its folders, and the tickets of E1.10 bring AGENT.md and the
  conventions tests to D576, rule by rule.

Decided in [D438](../../specs/06-decisions/technical/d438-repository-layout.md), revised by
[D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).

Last reviewed: 2026-11-29 (T1.42, T1.37, D576)
