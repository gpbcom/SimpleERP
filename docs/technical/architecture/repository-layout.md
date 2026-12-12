# Repository layout

How the SimpleERP repository is organised: back end, front end, shared models and libraries, plugins, SDK,
infrastructure, packs, documentation and workflows.

## The transition is over

The move to the layout of [D438](../../specs/06-decisions/technical/d438-repository-layout.md), revised by
[D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), is complete. Every service sits at
`backend/<service>/`, and the shared models, libraries and entity layers follow the rules below. One layout is read by
the harness, by CI and by the start rule of the ticket graph, so no path has two spellings. The layout codemods that moved
the files are removed, and no test or script still maps an old path to a new one.

The tests of `tests/conventions/` and `tests/layout/` enforce the layout on every package:

- the file-name rules: a product file is named after its entity or action, and a class keeps its suffix, with the four
  exceptions of `ENTITY_NAMED_FILES` in `tests/conventions/helpers.py` ([service and repository layers](service-and-repository-layers.md));
- the package rules of `tests/conventions/service_packages/`, under which a service package holds only `api/`, `service/`,
  `storage/` and `utils/`, and of `tests/conventions/service_entities/`, under which an entity has one service class and
  one repository class;
- the endpoint rules: a router holds its `router` and the endpoints it decorates, and no service has a command line
  ([AGENT.md](../../../AGENT.md#layout));
- the docstring rules: a Google docstring on every class and method of `src/`;
- the typing rules: no `|` in a type, and no `Any` or `object` in a type annotation
  ([D577](../../specs/06-decisions/technical/d577-no-any-and-no-object-in-type-annotations.md));
- the path rules of `tests/layout/test_repository_paths.py`, which reject a link to a missing file and a retired path.

The old services folder is named here only once, as `backend/services/<service>`, which is now `backend/<service>`.

## Repository operations and their options

The bases of `erp_entities` (`storage/base.py`, `BaseRepository`) give every repository five async operations, `create`,
`read`, `update`, `delete` and `list`, and no other public method
([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md), which completes
[D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)). Each operation ends with
`**kwargs: Unpack[RepositoryOptions]`, the empty `TypedDict` of `erp_entities.storage.internals.options`. A repository
that needs options extends that `TypedDict` and overrides the operation, with one `@overload` per kind of result.

The options live below the folder of `storage/` that holds the repositories, in `internals/`:

```text
storage/
  agent/
    devops_agent.py          DevOpsAgentRepository
    internals/
      enums.py               AgentRecord: the kinds of results of the repositories of this folder
      devops_agent/
        read.py              AgentReadOptions
        list.py              AgentListOptions
```

One `TypedDict` is one file, named after its operation. `internals/` is private to its folder, but for `enums.py`, the one
module that the services import to say what they want. A folder whose repositories take options has one `internals/<entity>/`
folder per entity, as `request/` has `internals/request/`, `internals/status/` and `internals/vote/`. The tests of
`tests/conventions/repository_options/` enforce these rules, and the layers and conventions are described in
[the service and repository layers](service-and-repository-layers.md) and [the rules a test enforces](conventions.md).

## Today

The repository follows the layout of D438 for all its folders. Every folder of the tree exists, with a README saying what
it holds:

- [`backend/`](../../../backend/README.md), with [`backend/models/`](../../../backend/models/README.md) (package
  `erp_models`, which holds every model of the open product), [`backend/shared/`](../../../backend/shared/README.md), and
  the services [`backend/platform/`](../../../backend/platform/README.md) and
  [`backend/devops/`](../../../backend/devops/README.md), each with its README;
- [`frontend/`](../../../frontend/README.md), with [`frontend/backoffice/`](../../../frontend/backoffice/README.md),
  [`frontend/mobile/`](../../../frontend/mobile/README.md) and [`frontend/packages/`](../../../frontend/packages/README.md);
- [`plugins/`](../../../plugins/README.md) and [`sdk/`](../../../sdk/README.md), the plugin SDK;
- [`infra/`](../../../infra/README.md), with [`infra/compose/`](../../../infra/compose/README.md),
  [`infra/helm/`](../../../infra/helm/README.md) and [`infra/terraform/`](../../../infra/terraform/README.md);
- [`packs/`](../../../packs/README.md), with [`packs/countries/`](../../../packs/countries/README.md) and
  [`packs/sectors/`](../../../packs/sectors/README.md).

The uv workspace (`pyproject.toml` at the root) has as members `backend/models`, `backend/shared/*`, `backend/*`,
`plugins/*` and `sdk`. The pnpm workspace (`pnpm-workspace.yaml`) has `frontend/backoffice` and `frontend/mobile`.
`frontend/portals/` and the front-end packages of `frontend/packages/` come with later tickets of the roadmap.

The import rules of the layout are enforced by the tests of `tests/conventions/`, through the rules of its
`ConventionScanner` (`tests/conventions/convention_scanner.py`): `shared_models_imports`, where `erp_models` imports no
other package of the repository; `shared_library_imports`, where a library of `backend/shared/` imports only `erp_models`
and other libraries; and `plugin_and_sdk_imports`, where `plugins/` and `sdk/` import only `erp_models`. Two more rules hold
the models: `models_outside_the_library`, where a Pydantic model lives only in `backend/models/`, and
`models_packages_outside_the_library`, where a `models` package lives only there too. The packages are found from the
folders, so a new library or plugin needs no change to the tests.

## The layout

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
                     the abstract bases BaseService and BaseRepository); no business rules and no models
  <service>/         one service per folder, recognised by its Dockerfile: Dockerfile, pyproject.toml, conf/, tests/
    src/erp_<service>/
      storage/       one <entity>/<entity>.py per entity with stored data, holding its <Entity>Repository
      service/       one <entity>/<entity>.py per entity, holding its <Entity>Service; factories/ and jobs/ for the
                     runnables
      api/           the FastAPI application: routers, handlers, the app factory
      utils/         the code several layers share, such as the bases of a closed service; no other folder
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

## Rules

- Each back-end micro-service sits directly under `backend/`, as `backend/<service>/`, recognised by its `Dockerfile`.
  Its package, `erp_<service>` (`erp_<service>_service` when a library already holds that name, as for the `config`
  service), holds only four folders: storage (the repositories), service (the business logic), api (the endpoints) and
  utils (the code several layers share), as [D581](../../specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)
  sets. Each layer calls only the one below, and all of them import `erp_models` (AGENT.md, D576).
- **One service and one repository per entity**, an entity being a resource of the API: one `<Entity>Service` in
  `service/<entity>/<entity>.py` and one `<Entity>Repository` in `storage/<entity>/<entity>.py`, each folder holding
  nothing else but its `exceptions/`. The file is named after the entity, and its class keeps its suffix
  ([D579](../../specs/06-decisions/technical/d579-product-file-names-name-the-entity-not-the-layer.md)). Every helper is a
  private method of the class that uses it, and a service may call another entity's repository. An entity with no stored
  data has no repository (D576).
- **The abstract bases**, in the shared library `erp-entities` (`backend/shared/entities/`): `BaseService`, in
  `erp_entities/service/base.py`, and `BaseRepository`, in `erp_entities/storage/base.py`. They have no `__init__`, are
  generic in the syntax of PEP 695 and `async`, and declare five operations each: `create`, `get`, `update`, `delete` and
  `list` for a service, `create`, `read`, `update`, `delete` and `list` for a repository. An operation the entity does not
  support is refused through `_unsupported(operation)`, which logs at `ERROR` and returns `SEOperationNotSupportedError`
  to raise; each edition answers it with its own 405 handler, `erp_context`'s for the open product and `devops`'s own
  copy. `get` answers `None` as 404, and a single resource answers `get(None)` (D576, D578).
- **One shape for every class** ([D578](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)):
  the constructor takes its logger last, each repository it uses is a constructor parameter named after its entity, and
  each class has a parametrised `test_unsupported_operations.py`. Its `Notes:` lists its commands and its unsupported
  operations.
- `backend/models/` is the one models library of the open product: every Pydantic model, enum and model exception is
  defined there once, by kind, never by the package that uses it, and `importers.yaml` says which packages import each
  module. It holds the models of every service, the closed `devops` one included, so that a service package has no
  `models/` folder: the records and the `schema/requests` and `schema/responses` of each entity are in their kind's
  folder of `erp_models`. Each folder's enums are in one `enums.py`, and each model's exceptions in one `exceptions/<model>_exceptions.py`
  (D576).
- What several business domains share is a library under `backend/shared/`, imported by the services; a service never
  imports another service. The one-service-per-entity and one-repository-per-entity rules do not apply to the libraries.
- **The tables are in one library, `common-storage-lib`** (`backend/shared/common-storage-lib/`, package
  `common_storage_lib`), between the `storage` layer of every service and `erp_models`. It holds the tables
  (`tables/`), the database and its settings (`database/`, with `conf/databases.yaml`), the migrations
  (`migrations/<schema>/versions/`) and the adapters (`adapters/`), one per table, which turn a model into rows and rows
  into a model ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).
  Only the `storage/` layer of a service and the startup job of its `service/jobs/database_job.py` may import it, and
  `importers.yaml` lists the packages allowed to import each part (`devops`, `outbox` and `source`). The `api` and
  `service` layers never import it, and `erp_models` never does.
- **A repository has only `create`, `read`, `update`, `delete` and `list`** (specified, not built yet:
  [T1.76](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)). What else it did is a typed option of one of
  the five, whose `TypedDict` is in the `internals/` folder beside the repository, as
  `storage/agent/internals/devops_agent/list.py`
  ([D602](../../specs/06-decisions/technical/d602-repositories-have-five-operations-only.md)).
- **One layout for the `api` layer** (specified, not built yet:
  [T1.75](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)): beside `app.py`, `dependencies.py`, `lifespan.py`
  and `v1/`, it holds only `exception_handlers/`, `error_handlers/`, `middlewares/` and `ai/`
  ([D600](../../specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md)).
- **One folder per entity, in the back end and the front ends** ([D580](../../specs/06-decisions/technical/d580-one-folder-per-entity.md)).
  Below each layer of a package (below each kind folder of `erp_models`), a folder is named after one entity and holds
  only that entity's files, each file's name starting with the entity's name. A folder's entity is its name made singular, and an entity folder is
  never named in the plural (`service/customer/`, not `service/customers/`).
  A domain that mixes entities is split into sibling folders. The folders about no entity are listed in
  `tests/conventions/helpers.py`.
- **Folders grouped by domain** ([D582](../../specs/06-decisions/technical/d582-folders-grouped-by-domain.md)). The
  folders of `service/`, `storage/` and the `erp_models` kinds `records/`, `schema/requests/`, `schema/responses/`,
  `configuration/` and `catalogs/` sit under domain folders, which hold related entities and may hold sub-domain
  folders. A file is named after its entity without its folders' prefix (`request/triage.py`, not
  `request/request_triage.py`), in `utils/` too (`utils/log_context/context.py`). An entity folder may hold its own `utils/` for a helper that is not a service class, as
  `service/platform/utils/guard.py`, the health-data check of the `platform` domain. The target groups of `devops` are:

  ```text
  backend/devops/src/erp_devops/
    service/
      github/        the USER tickets (github/user/ticket/), their drafts and the USER features (github/user/feature.py)
      request/       the request, its triage and its intake
      agent/         the DevOps agent, the evaluation set builder, the quality and the KPIs
      spend/         the budget and the cost
      copy/          the copy and its masker
      platform/      the audit, the logs, the health, the configuration and the health-data check (utils/guard.py)
      bases/ factories/ jobs/ runnables/ exceptions/   the folders about no entity
    storage/         the same domain groups, with the GitHub issues, advisories and installation tokens under github/
  erp_models/
    records/github/user/ticket/ticket.py     the same domain groups in records/, schema/requests/, schema/responses/,
                                             configuration/ and catalogs/
  ```

  The exact mapping of every current folder is fixed by the plan of T1.47, which the owner approves.
- **Kebab case in values and non-Python names** ([D583](../../specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md)).
  Enum values, string codes, the keys of `conf/catalogs/` and the message keys of the translation catalogues use hyphens,
  as do the names of YAML, JSON, template, Markdown, Docker and front-end files (`error-codes.yaml`,
  `openapi-before.json`). Python modules, packages and identifiers keep snake case. The tests are
  `tests/conventions/kebab_case/`.
- **No kind suffix in a file name** ([D584](../../specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md)).
  A router mirrors its service, `api/v1/<domain>/<entity>.py` for `service/<domain>/<entity>.py`, the application is
  `api/app.py` (`AppFactory`), and the handlers, the middleware and the factories drop their kind word
  (`api/exception_handlers/run_problem.py`, `factories/runnable.py`). The class keeps its name. The tests are
  `tests/conventions/file_names/`.
- **The API tree mirrors the services** ([D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md)).
  `api/v1/` follows the domains of `service/`: `api/v1/spend/budget.py` serves `service/spend/budget.py`. The only
  exceptions are `api/v1/resource.py` and `api/v1/routers/`. Checked by `tests/conventions/api_mirror/`.
- **Kebab-case router tags** (D586). Each endpoint has one tag in kebab case, set once on `APIRouter(tags=[...])`, and
  `AppFactory.TAGS` names the same tags. Checked by `tests/conventions/tags/`, and the router classes by
  `tests/conventions/routers/`.

  In a front end's `api/`, `components/`, `composables/`, `stores/`, `views/` and
  `locales/`, each file sits in an entity sub-folder or in `shared/`, and no two files of one app's `src/` share a name,
  except `index.ts`. The rule is checked by `tests/conventions/entity_folders/test_entity_folders.py`, whose scanner
  `tests/conventions/entity_folders/entity_folder_scanner.py` reads every package of the tree, and by the tests of
  `tests/conventions/entity_folders/test_entity_folder_scanner.py` that pin the scanner's own behaviour.
- Plugins and the SDK are separate: `plugins/` holds first-party plugins, `sdk/` the plugin SDK.
- No package has a command line: every service is a regular FastAPI application, built by its application factory and
  served by uvicorn, and no package of `backend/`, `plugins/` or `sdk/` holds a `cli` module, a `__main__.py` or a
  console script ([D406](../../specs/06-decisions/technical/d406-back-end.md), `AGENT.md`, "Layout").
- Outside this repository: the closed hosted services (D388, D415), the store's plugins and generated features, and the
  private GitOps repository of the hosted clusters (D420). The closed `devops` service keeps its own copies of the two bases,
  in `service/bases/`, `storage/bases/` and `utils/entities/`, in the same shape, because it may not link AGPL code (D388,
  D576, D581). Its models are in `erp_models`, as every other service's.
- Left out of the layout: shared Docker base images, a single root `tests/`, `__main__.py` and
  console scripts (D576).

Decided in [D438](../../specs/06-decisions/technical/d438-repository-layout.md), revised by
[D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).

Last reviewed: 2026-12-04 (T1.46, D576, D578, D579, D580, D581)
