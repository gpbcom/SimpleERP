🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D582 Folders grouped by domain in the service, storage and models layers

# 📜 D582 Folders grouped by domain in the service, storage and models layers

**Status:** ✅ decided

## Context

[D580](d580-one-folder-per-entity.md) puts one folder per entity below each layer, every file's name starting with the
entity's name, and [D581](d581-a-service-package-holds-only-its-layers-and-utils.md) leaves only `api/`, `service/`,
`storage/` and `utils/` in a service package, `utils/` being the one folder of a package for what several layers share.
Applied to the closed `devops` service by [T1.46](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-46), they
give each layer one flat row of entity folders:

- **The owner counted, on 4 December 2026**, 22 entity folders in `backend/devops/src/erp_devops/service/` and 14 in
  `storage/`, and in `erp_models` 27 folders in `records/` and 16 in `configuration/`.
- **Related entities sit apart.** The request, its triage and its intake are three sibling folders of `service/`, as
  are the budget and the cost, the copy and its masker, and the USER tickets, their drafts and the USER features.
- **A helper that is not a service class has no place of its own.** `HealthDataGuard`, the health-data check of the
  copies, is in `service/health_data_guard/health_data_guard.py`, beside the entity folders, and D581 allows a
  `utils/` folder only at the top of the service package.

## Options

- **Keep one folder per entity (D580).** Nothing moves, but each layer keeps one long flat list, and a reader cannot
  tell from the tree which entities belong together.
- **Option A, by domain.** The folders below a layer are grouped by domain: a domain folder may hold sub-domain
  folders and entity files, and a file is named after its entity without repeating its folders' prefix. `storage/`
  and `erp_models` mirror the domains of `service/`.

## Choice

Option A: **the folders of the service, storage and models layers are grouped by domain.** The rules:

- **A domain folder groups related entities.** It may hold sub-domain folders and entity files, after the owner's own
  example for GitHub: `service/github/user/ticket/ticket.py`, `service/github/user/ticket/draft.py` and
  `service/github/user/feature.py`.
- **A file is named after its entity without repeating its folders' prefix**: `request/triage.py`, not
  `request/request_triage.py`.
- **An entity folder may hold a `utils/` sub-folder** for a helper that is not a service class:
  `service/health_data_guard/health_data_guard.py` moves to `service/health_data_guard/utils/guard.py`.
  [D586](d586-kebab-case-tags-and-api-mirrors-service.md) supersedes this example: the guard is in `service/platform/utils/guard.py`.
- **`storage/` and `erp_models` mirror the same domain groups**: its `records/`, `schema/requests/`,
  `schema/responses/`, `configuration/` and `catalogs/` (for example `erp_models/records/github/user/ticket/ticket.py`).
- **At most five Python files per folder** still holds (`AGENT.md`, "File shape").
- **The decided target for the service layer of `devops`** is these top folders:

  | Folder | Groups |
  | --- | --- |
  | `github/` | The USER tickets, their drafts and the USER features; in `storage/`, the GitHub issues, advisories and installation tokens |
  | `request/` | The request, its triage and its intake |
  | `agent/` | The DevOps agent, the evaluation set builder, the quality and the KPIs |
  | `spend/` | The budget and the cost |
  | `copy/` | The copy and its masker |
  | `health_data_guard/` | The health-data check, in `utils/guard.py` |
  | `platform/` | The audit, the logs, the health and the configuration |
  | `bases/`, `factories/`, `jobs/`, `runnables/`, `exceptions/` | The folders about no entity |

  The exact mapping of every current folder, in `service/`, `storage/` and `erp_models`, is fixed by the plan of
  [T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47), which the owner approves (TKT-3).

## Decided by

The owner, on 4 December 2026, during phase P1, to be applied by
[T1.47](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-47), a new ticket after
[T1.46](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-46) is merged, and not inside T1.46.

The owner extended it on 8 December 2026 to the routers of `api/v1/` in `devops`, applied by
[T1.26](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26): "All request related folders will be merged
into one folder: `backend/devops/src/erp_devops/api/v1/request`. Remove the `request_` prefix."

The owner extended it on 10 December 2026 to the files of `utils/` in `devops`, whose names drop the prefixes
`json_lines_formatter_`, `log_context_` and `entity_`. Applied by
[T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53).

## Consequences

- **Revises [D580](d580-one-folder-per-entity.md)**: below the service, storage and models layers, a folder is no
  longer one entity's, holding only files whose names start with the entity's name. A domain folder groups related
  entities, in sub-domain folders and entity files, and a file is named after its entity without its folders' prefix.
- **Revises [D581](d581-a-service-package-holds-only-its-layers-and-utils.md)**: `utils/` is no longer only the
  folder at the top of a service package. An entity folder may hold its own `utils/` for a helper that is not a
  service class.
- **The rest of D580 and D581 stands**, as do [D576](d576-repository-layout-after-mega-trends.md),
  [D578](d578-every-service-and-repository-built-like-devops.md) and
  [D579](d579-product-file-names-name-the-entity-not-the-layer.md): the layers, the only folders of a service package,
  the shape of a service and a repository, and the five Python files per folder.
- **The tests of `tests/conventions/` that enforce D580 and D581** (the entity-folder test, and the test of two
  folders of one entity) are revised to D582 in T1.47: they judge the domain tree of `service/`, `storage/` and
  `erp_models`, and each fails on a fixture of its breach and passes on the repository.
- **`AGENT.md`'s File shape** (one folder per entity) and Layout (`utils/`) change with T1.47, and Rules a test
  enforces follows the revised tests.
- **Moves keep the code**: as in D580 and D581, a move changes paths and imports only, each test folder follows its
  source, and the READMEs and graphs of the packages it touches are redrawn (TKT-29).
- **Extended to `api/v1/` of `devops` on 8 December 2026**
  ([T1.26](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26)): the routers of one domain share its folder, as
  `api/v1/request/request.py`, `api/v1/request/status.py` and `api/v1/request/vote.py`, and their tests mirror them in
  `tests/api/v1/request/request/`, `status/` and `vote/`. A router is `api/v1/<entity>/<entity>.py`, or
  `api/v1/<domain>/<entity>.py` in a folder grouped by domain, and the routers' URL paths and class names do not
  change. `tests/conventions/` lists `api/v1/` of `devops` and its tests among the areas grouped by domain.
  [D586](d586-kebab-case-tags-and-api-mirrors-service.md) aligns `api/v1/` on the folders and file names of `service/`.
- **Extended to `utils/` of `devops` on 10 December 2026**: a file of `utils/` does not repeat the name of its folder
  either. The classes keep their names, and the tests follow:

  | Before, in `utils/` | After |
  | --- | --- |
  | `entities/entity_operations.py` | `entities/operations.py` |
  | `json_lines_formatter/json_lines_formatter.py` | `json_lines_formatter/formatter.py` |
  | `log_context/log_context.py` | `log_context/context.py` |
  | `log_context/log_context_filter.py` | `log_context/filter.py` |

- Rules out: a file that repeats its folders' prefix (`request/request_triage.py`), and a flat row of entity folders
  in the service layer of `devops`.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - D582 covers the layers the owner named: `service/` and `storage/` of `devops`, the kinds of `erp_models` named
    above, since 8 December 2026 `api/v1/` of `devops`, and since 10 December 2026 its `utils/`.
    [D600](d600-one-layout-for-the-api-layer.md) gives the rest of `api/` its own layout. The shared libraries of
    `backend/shared/`, `backend/platform`, `plugins/`, `sdk/` and the front ends keep D580's folders until a decision
    of the owner says otherwise, so the revised tests accept both shapes.
  - The class names do not change: a move renames files and folders, never a class (D579 keeps `UserTicketService`
    whatever its file is called).
  - The structural file names of `AGENT.md` (`exceptions/<model>_exceptions.py`, `exceptions/<domain>_errors.py`,
    `enums.py`, `conftest.py`, `helpers.py`) keep their shape. Whether the prefix of a domain is dropped from them is
    set by T1.47's plan.
  - The owner's example puts the ticket draft in `github/user/ticket/draft.py`, beside `ticket.py`, while D581 merged
    `TicketDraftService` into `UserTicketService`. What `draft.py` holds is set by T1.47's plan, and the owner
    approves it with the plan (TKT-3).

## Related

- [D580 One folder per entity, in the back end and the front ends](d580-one-folder-per-entity.md): revised for the
  folders of the service, storage and models layers.
- [D581 A service package holds only its layers and `utils/`](d581-a-service-package-holds-only-its-layers-and-utils.md):
  revised for `utils/`.
- [D576 Repository layout after mega-trends](d576-repository-layout-after-mega-trends.md): the layers and the models
  library whose folders this decision groups.
- [D579 Product file names name the entity, not the layer](d579-product-file-names-name-the-entity-not-the-layer.md)
- [The repository layout](../../../technical/architecture/repository-layout.md)
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D581 A service package holds only its layers and `utils/`](d581-a-service-package-holds-only-its-layers-and-utils.md) · ⬆️ [Up](README.md) · ➡️ [D583 Hyphens, not underscores, in values and file names](d583-hyphens-not-underscores-in-values-and-file-names.md)
