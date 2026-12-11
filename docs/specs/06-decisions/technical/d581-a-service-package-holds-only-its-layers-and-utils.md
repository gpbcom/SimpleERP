🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D581 A service package holds only its layers and `utils/`

# 📜 D581 A service package holds only its layers and `utils/`

**Status:** ✅ decided

## Context

[D576](d576-repository-layout-after-mega-trends.md) gives a service's package the layers `api`, `service` and
`storage`, and puts every model of the open product in `erp_models`. It kept one exception: the closed `devops`
service keeps a `models/` package and its own copies of the bases, because it may not link or copy AGPL code
([D388](../vision/d388-hosted-edition-open-core.md), [D578](d578-every-service-and-repository-built-like-devops.md)).
`AGENT.md` says the same: "Only the closed devops service, at `backend/devops`, keeps its own `models/` package."

No rule says what else a service package may hold, and no test of `tests/conventions/` checks it:

- **On `develop`**, `backend/devops/src/erp_devops/` holds `api/`, `service/` and `storage/`, and three more folders:
  `models/` (its Pydantic models, enums and exceptions), `entities/` (its copy of the bases of `erp_entities`) and
  `lifecycle/` (its `Runnable` bases and their factory). The copy-refresh job, its factory, the masker, the health data
  guard and the quality helpers are in `service/` (`service/copies/`, `service/factories/`, `service/masking/`,
  `service/eligibility/`, `service/quality/`).
- **In the working tree of [T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44)**, running on
  3 December 2026 to apply [D580](d580-one-folder-per-entity.md), four more folders sit at the top of the package:
  `eligibility/`, `masking/`, `quality/` and `wiring/`, and `lifecycle/` also holds the copy-refresh job and its
  factory.
- **`backend/platform/src/erp_platform/`**, the only other service, holds only `api/`, `service/` and `storage/`.

Inside the layers, D576's "one `<Entity>Service` and one `<Entity>Repository` per entity" is read one operation at a
time. In T1.44's working tree, `devops`'s `service/` holds 37 folders for 15 services:

- one entity split across several services: `DevopsAgentRightsService` and `DevopsAgentRunService` for the agents,
  `CopyReadService` beside the `copy/` folder, `RunAdmissionService` beside `BudgetService`, `TicketDraftService`
  beside `UserTicketService`, and `TriageService` for the triage of a request beside `RequestService`;
- folders that hold only an error family (`intake/`, `screenshot/`, `read/`, `devops_config/`, `copy/`);
- folders left by renames, which only re-export the new folder (`budgets/`, `copies/`, `costs/`, `exceptions/`),
  or hold only Python's cache (`agent_rights/`, `logs/`, `reads/`...).

`storage/` repeats the split: `devops_agent_right/` and `devops_agent_run/`, `copy/` and `copy_read/`,
`request_budget/` and `budget_notice/`, `configuration/` and `config/`.

The imports, in T1.44's working tree, from outside each folder:

| Folder | Imported by |
| --- | --- |
| `models/` | `api/` (routers, exception handlers, the application factory), `service/`, `storage/`, and the folders below |
| `entities/` | `service/` and `storage/` |
| `lifecycle/` | `wiring/copy_services.py` only |
| `eligibility/` | `lifecycle/` (the copy-refresh job and its factory) and `wiring/copy_services.py` |
| `masking/` | `service/copy_read/`, `lifecycle/` (the job and its factory) and `wiring/copy_services.py` |
| `quality/` | `service/quality/` only |
| `wiring/` | `api/app_factory.py` and `api/v1/copies/copy_router.py` only |

`wiring/` holds `CopyServices` and `BudgetServices`: two classes outside the service layer that build the services of
the copies, the costs, the budgets, the run admission and the quality, and the repositories under them, so that `api/`
never imports `storage/`. `entities/` holds `BaseService` and `AuditingService`, the bases of every service, beside
`BaseRepository`. `backend/platform` builds no service outside `service/`: each service builds its own repository
from its configuration when none is given (`ProblemService`, `ContractService`).

## Options

- **Keep the folders as they are.** Nothing moves, but a service package grows one folder per helper, and a reader
  cannot tell from the tree which layer a folder belongs to.
- **Only the layers and `utils/`, with `devops`'s models in `erp_devops/utils/models/`.** The closed edition keeps its
  models apart and D388 is unchanged, but `utils/` holds a whole models library beside the shared one.
- **Only the layers and `utils/`, with `models/` kept as the one exception for `devops`.** D388 is unchanged, but the
  rule has an exception that a future closed service could also claim.
- **Only the layers and `utils/`, with `devops`'s models moved into `erp_models`.** One models library for every
  service, open and closed, and a rule with no exception, at the cost of revising D388 for the models.

## Choice

The fourth option: **a service package holds only `api/`, `service/` and `storage/`, plus `utils/` for the code several
layers share, and `devops`'s models move into `erp_models`.** The owner decided the same day that, inside
each layer, every operation on one entity is in one class and one file, and that no service lives outside the
service layer. The rules:

- **Scope.** Every service of `backend/`, present and future, recognised by its `Dockerfile` (D576), in
  `backend/<service>/src/<service_pkg>/`. The shared libraries of `backend/shared/`, `backend/models`, `plugins/`,
  `sdk/` and the harness keep their own layouts.
- **A folder used by one layer moves inside that layer.** It follows D580 there: one folder per entity, or a folder
  about no entity listed in `tests/conventions/helpers.py`.
- **A folder used by several layers moves into `utils/`**, the one shared folder of a service package. Every file of
  `utils/` but `__init__.py` sits in a folder named after one entity or one purpose, as D580 shapes every layer:
  `utils/entities/`.
- **No service outside the service layer.** Every class that is a service, holds services or builds them (a
  `<Entity>Service`, a base of the services, a container such as `wiring/`'s `CopyServices`) is in `service/`. A
  service builds its own repositories, and the other services it needs, from the configuration it is given, as
  `backend/platform`'s do, and takes them as optional constructor arguments so that tests can pass their own. `api/`
  builds the services from the configuration and never a repository, and `storage/` and `utils/` hold no service.
- **No `models/` in any service.** Every Pydantic model, enum and model exception of every service, the closed
  `devops` included, is in `erp_models`, by kind (`AGENT.md`, "Models library"), and `importers.yaml` maps the packages
  that import it.
- **What moves in `devops`:**

  | Folder | Goes to | Why |
  | --- | --- | --- |
  | `models/` | `erp_models`, by kind | The owner's choice: one models library for every component |
  | `entities/services/` | `service/` | `BaseService` and `AuditingService` are the bases of the services: no service outside the service layer. The copy itself stays (D578) |
  | `entities/repositories/` | `storage/` | `BaseRepository` is the base of the repositories, used by `storage/` only |
  | `entities/entity_operations.py` | `utils/entities/` | `EntityOperations`, the abstract base of `BaseService` and `BaseRepository`: two layers use it, and `storage/` may not import `service/`. The file is `utils/entities/operations.py` since 10 December 2026 ([D582](d582-folders-grouped-by-domain.md)) |
  | `wiring/` | Dissolved into `service/` | Its two classes build services: `CopyService` and `BudgetService` build their repositories, and the services they need, from their configuration, and `api/` builds the services, as in `backend/platform` |
  | `quality/` | `service/` | Only `service/quality/` imports it |
  | `lifecycle/` | `service/` | Its copy-refresh job and factories are runnables, which D576 puts in `service/factories/` and `service/jobs/`, with the `Runnable` bases they use. `api/` reaches the job's factory through `CopyService` |
  | `eligibility/` | `service/` | Once `wiring/` is dissolved, only the service layer imports it: the copy-refresh job and `CopyService` |
  | `masking/` | `service/` | Once `wiring/` is dissolved, only the service layer imports it: the copies and the copy-refresh job |

- **Moves keep the code.** A move changes paths and imports only, and each test folder follows its source.

**Every operation on one entity is in one class and one file**, in each layer. `service/<entity>/<entity>.py` holds
the one `<Entity>Service`, `storage/<entity>/<entity>.py` the one `<Entity>Repository`:

- **The main record of the entity keeps the CRUD methods of `BaseService` and `BaseRepository`.** Its other records
  and operations become named public methods of the same class: for example, the rights of the agents become
  `rights()` and `change_right()` of `DevOpsAgentService`, whose CRUD methods serve the agent runs.
- **A folder of `service/` or `storage/` names an entity that has a service or a repository.** An error family that
  only one entity raises goes in that entity's `exceptions/`, in a file named after the entity
  (`request/exceptions/request_intake_errors.py`). A family that several entities of one layer raise goes in the
  layer's `exceptions/`, the layer's folder about no entity (`service/exceptions/read_errors.py`).
- **No folder only re-exports another, and none holds only an `__init__.py`.**
- **In `devops`, applied by T1.46:**

  | Layer | One class | Merges |
  | --- | --- | --- |
  | `service/devops_agent/devops_agent.py` | `DevOpsAgentService` | `DevopsAgentRunService` (runs, read and write decisions) and `DevopsAgentRightsService` (rights) |
  | `service/budget/budget.py` | `BudgetService` | `RunAdmissionService`, as `admit()`, and `wiring/`'s `BudgetServices`: it builds its repository and its `CostService` from its configuration |
  | `service/copy/copy.py` | `CopyService` | `CopyReadService`, the `copy/` error family and `wiring/`'s `CopyServices`: it builds its repositories, its masker and its eligibility guard from its configuration, and gives the copy-refresh job's factory. The job stays a runnable built by its factory |
  | `service/request/request.py` | `RequestService` | `TriageService` (ranking, acknowledging, resolving, lateness), and the `intake/` and `screenshot/` error families |
  | `service/user_ticket/user_ticket.py` | `UserTicketService` | `TicketDraftService` |
  | `service/configuration/configuration.py` | `ConfigurationService` | The `devops_config/` error family: the errors of loading the service's own configuration |
  | `service/exceptions/read_errors.py` | (error family) | The `read/` family, raised by the requests, the USER tickets and the USER features |
  | `storage/devops_agent/devops_agent.py` | `DevOpsAgentRepository` | `DevopsAgentRunRepository` and `DevopsAgentRightRepository` |
  | `storage/copy/copy.py` | `CopyRepository` | `CopyReadRepository` |
  | `storage/budget/budget.py` | `BudgetRepository` | `RequestBudgetRepository` and `BudgetNoticeRepository` |
  | `storage/configuration/`, `storage/request/` | Their repository | The `config/` and `intake_record/` error families |
  | `storage/exceptions/` | (error families) | `github/` and `secret/`, raised by two repositories |
  | `api/v1/devops_agents/devops_agent_router.py` | One router | The routers of the agent runs and the agent rights. **The URLs do not change** |

  `AuditService`, `CostService`, `HealthService`, `LogService`, `QualityService` and `UserFeatureService` stay as they
  are: USER features keep their own service, apart from USER tickets, as their own screens and labels do.
  `QualityService` builds its own repository from its configuration, which `BudgetServices` built for it.
- **`DevOps`, not `Devops`, in every Python name of `devops`**: models, enums, exceptions, services and repositories
  (`DevOpsAgentRun`, `SEDevOpsAgentRunError`, `DevOpsConfig`). The front ends keep their own names.

## Decided by

The owner, on 3 December 2026, during phase P1, to be applied by
[T1.46](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-46), after
[T1.44](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-44) is merged: T1.44 holds `backend/devops` and
`tests/conventions` until then.

Revised by [D582](d582-folders-grouped-by-domain.md) on 4 December 2026: `utils/` is no longer only the folder at
the top of a service package. An entity folder may hold a `utils/` sub-folder for a helper that is not a service
class (`service/health_data_guard/health_data_guard.py` moves to `service/health_data_guard/utils/guard.py`), and the
folders of each layer are grouped by domain. Applied by
[T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47).

Revised by [D602](d602-repositories-have-five-operations-only.md) on 10 December 2026: a repository has no named method
beside the five operations. Its other records are typed options of these operations. Applied by
[T1.76](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-76). The services keep their named methods.

## Consequences

- **Revises [D388](../vision/d388-hosted-edition-open-core.md) for the models.** The closed edition's models live in
  the open library `erp_models`, under its licence, AGPL-3.0-only, and the closed `devops` service imports
  `erp_models`. D388's "never linking or copying AGPL code" no longer holds for the models. The rest of D388 stands:
  `devops` links and copies no other AGPL code. The lawyer who confirms the boundary before launch (D388) reviews this
  link too.
- **Revises [D576](d576-repository-layout-after-mega-trends.md) on the same point.** Its "the closed `devops` service
  keeps a `models/` package of its own" and `AGENT.md`'s "Only the closed devops service, at `backend/devops`, keeps
  its own `models/` package" no longer hold. `devops` keeps its own copies of the two bases (D576, D578): the base
  of the services in `service/`, the base of the repositories in `storage/`, and their common abstract base in
  `utils/entities/`.
- **The AGPL boundary test** of `backend/devops/tests/boundary/` lets `devops` import `erp_models` and still refuses
  every other AGPL package and every copied source. `devops`'s `pyproject.toml` depends on `erp-models`. Since
  [D601](d601-common-storage-lib-and-no-json-in-postgresql.md), it may also import `common-storage-lib`.
- **A test of `tests/conventions/`** fails on any folder of a service package other than `api`, `service`, `storage`
  and `utils` (`__pycache__` left out), and passes on the repository. It finds the services by their `Dockerfile`, so
  a new service needs no change to it (`AGENT.md`, "Mono-repo").
- **A second test of `tests/conventions/`**, on the same services, fails when, under `service/` or `storage/`: two
  folders name the same entity once made singular (`cost/` and `costs/`); two folders share an entity prefix of two
  words or more, or one is another's name and a suffix (`devops_agent_rights/` and `devops_agent_run/`, `copy/` and
  `copy_read/`); an entity folder holds no `<Entity>Service` (or `<Entity>Repository`) or more than one; or a package
  holds only an `__init__.py`. It also fails on a class outside `service/` whose name ends in `Service` or
  `Services`, or that subclasses a base of the services. The reviewer checks what no name can tell, such as two
  entities that share no prefix, or a class of another name that builds services.
- **`AGENT.md`'s "One service and one repository per entity"** gains "every operation on one entity in one class and
  one file", with the merged class's shape, and "no service outside the service layer": a service builds its own
  repositories from its configuration, and `api/` builds the services.
- **The renames change the names of the schemas** in `devops`'s OpenAPI document, but not its paths:
  `backend/devops/tests/api/openapi_before.json` is regenerated with them.
- **Entity folders are named in the singular** ([D580](d580-one-folder-per-entity.md), revised the same day):
  `service/devops_agent/`, `storage/budget/`. T1.46 renames every entity folder of `backend/`, `plugins/` and `sdk/`
  still in the plural, its test folder with it, and `AGENT.md`'s "A folder's entity is its name made singular, so
  `request_budgets/` holds the `request_budget` files" becomes "A folder's entity is its name, so `request_budget/`
  holds the `request_budget` files".
- **`AGENT.md`** changes with T1.46: Layout gains the `utils/` row and loses the `models/` row of the devops
  exception, Models library and Mono-repo lose that exception, and Rules a test enforces gains the new test.
- **[D578](d578-every-service-and-repository-built-like-devops.md) and [D580](d580-one-folder-per-entity.md) stand**:
  the shape of a service and a repository, and one folder per entity. Only the folders above the layers change.
- **[D438](d438-repository-layout.md)'s layers**, as D576 revised them, stand: `api`, `service`, `storage`.
- Rules out: a `models/` package in any service, any other folder at the top of a service package, a file directly
  in `utils/`, two services, two repositories or two routers for one entity, and a service, a base of the services
  or a class that builds services outside `service/`.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - "Used by several layers" is read literally: a folder that two layers import goes to `utils/`. Once `wiring/` is
    dissolved, `eligibility/` and `masking/` are imported by `service/` only, so they go to `service/`. `lifecycle/`
    goes to `service/`, because its runnables are the service layer's and `api/` reaches them only through
    `CopyService`.
  - "No service outside the service layer" covers the service packages only. The bases of `erp_entities`, a shared
    library of `backend/shared/` (D576, D578), stay where they are.
  - `api/` reads the configuration and passes each section to the service that needs it, as `backend/platform`'s
    application factory does: building a service from its configuration is not building its repositories.
  - Where a `devops` model has a twin in `erp_models` (on `develop`, `NoPayload` and `SEOperationNotSupportedError`),
    T1.46's plan names each twin and says which one is kept, and the owner approves it with the plan (TKT-3).
  - The exact sub-folders inside each layer and inside `erp_models` follow D580 and the kinds of D576, and are set by
    T1.46's plan.

## Related

- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the layers and the models
  library this decision completes.
- [D388 Hosted edition: closed services around the open core](../vision/d388-hosted-edition-open-core.md): revised
  for the models.
- [D578 Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md):
  the copies of the bases, split between `service/`, `storage/` and `utils/entities/`.
- [D580 One folder per entity, in the back end and the front ends](d580-one-folder-per-entity.md): how each layer and
  `utils/` are split.
- [D438 Repository layout](d438-repository-layout.md)
- [The repository layout](../../../technical/architecture/repository-layout.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D580 One folder per entity, in the back end and the front ends](d580-one-folder-per-entity.md) · ⬆️ [Up](README.md) · ➡️ [D582](d582-folders-grouped-by-domain.md)
