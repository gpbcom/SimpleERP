🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D588 `erp_models` is grouped by domain and entity, as the service layer, with one model per entity

# 📜 D588 `erp_models` is grouped by domain and entity, as the service layer, with one model per entity

**Status:** ✅ decided

## Context

[D580](d580-one-folder-per-entity.md) put every file in a folder named after its entity, each file's name starting
with the entity's name, and [D582](d582-folders-grouped-by-domain.md) grouped the folders of `service/`, `storage/` and
the `erp_models` kinds by domain. On 9 December 2026, during the review of
[T1.49](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-49), `backend/models/src/erp_models/` held 359 modules
in 327 folders, 125 of them holding a single file:

- **One theme spread over many one-file folders.** `schema/responses/agent/` held `kind_quality/`, `kpi_figure/`,
  `quality_report/` and `quality_summary/`, each with one file, for one entity, the quality of the agents.
  `schema/responses/spend/` held 14 one-file folders for two entities, the budget and the cost.
- **Copies of one model.** T1.49's response models copied existing ones under another name: `RequestBudgetStatus` and
  `BudgetStatus`, `RequestRunAdmission` and `RunAdmission`, `CostsPage` and `RequestCostsPage`, `RequestCostsItem` and
  `RequestCosts`, `KindCostItem` and `KindCost`, `RunCostItem` and the record `RunCost`, `BudgetNoticeItem` and the
  record `BudgetNotice`, and `ServiceHealth` and `HealthStatus`.
- **The service layer reads differently.** `service/agent/quality.py` serves the quality, and `service/spend/` the
  budget and the cost, while their models sat in a dozen folders whose names repeated the entity's.

## Options

- **Keep D580's folders.** One folder per model, each file starting with the folder's name: many one-file folders, and
  a reader cannot see which models make one entity.
- **Flat domain folders**, every model of a domain side by side: few folders, but a domain passes five files at once.
- **Kind, domain and entity folders, as the service layer**, the files of one entity in its folder without the prefix,
  and one model per entity.

## Choice

**Kind, domain and entity folders, as the service layer, with one model per entity**:

- **The tree.** Below each kind of `erp_models` (`records/`, `schema/requests/`, `schema/responses/`,
  `configuration/`, `catalogs/`, `outputs/`, `testing/`...), the domain folders are those of the services' `service/`
  (`agent/`, `copy/`, `github/`, `platform/`, `request/`, `spend/`), and below them one folder per entity:
  `schema/responses/agent/quality/`, `schema/responses/spend/budget/`, `records/request/vote/`.
- **The file names drop the entity's prefix.** Every file of one entity sits in its entity folder, named after what it
  holds without repeating its folders' names: `quality_report.py` and `quality_summary.py` become `quality/report.py`
  and `quality/summary.py`. A file named exactly as its folder holds the entity's own model
  (`vulnerability_case/vulnerability_case.py`). **Class names do not change** (`QualityReport`, `QualitySummary`).
- **Composition makes a sub-folder**: a model and the models it alone is made of share a sub-folder
  (`run/run.py`, `run/read.py`, `run/write.py`). A part that several models use stays one level up, shared
  (`quality/kpi_figure.py`).
- **Enums and exceptions follow their model**: `<entity>/enums.py`, `<entity>/exceptions/<model>_exceptions.py`.
- **Five Python files at most per folder**, as [AGENT.md](../../../../AGENT.md)'s File shape states.
- **One model per entity.** A copy of a model is merged into the model it copies, its fields renamed there and its
  callers following, and the copy is deleted.
- **What is about no entity stays where it is**: `base/`, the error families of `exceptions/`, `ids/`, `money/`,
  `times/`, `idempotency/` and `paging/`.

## Decided by

The owner, on 9 December 2026, during phase P1, in the review of T1.49, in these words: "There are far too many folders
related to the same theme and/or entity that have only one file: fix that. Create sub-folders where there is a
composition between two classes, except if one is used by several modules." Then: "I want a fine-grained arborescence:
for example, quality_report and quality_summary must be merged into one singular quality folder with a report.py and
summary.py file. Apply this rule throughout all the erp_models package and take inspiration from the service layer
layout." The owner approved the whole layout on the same day, and chose that T1.49 applies it in its review.

## Consequences

- **Supersedes [D580](d580-one-folder-per-entity.md)'s file-name clause in `erp_models`**: a file of an entity folder
  of `backend/models` no longer starts with the entity's name. D580's other rules stay, and its file-name clause stays
  in the services' layers. **Completes [D582](d582-folders-grouped-by-domain.md)** for the kinds of `erp_models`.
- **`tests/conventions/entity_folders/`** stops requiring the entity prefix in `backend/models` and still fails on a
  name that repeats a folder's name, each on a fixture.
- **The tests of `backend/models/tests/` mirror the new tree**, and `backend/models/importers.yaml` is regenerated.
- **The eight copies are merged**: `RequestBudgetStatus` into `BudgetStatus`, `RequestRunAdmission` into
  `RunAdmission`, `CostsPage` into `RequestCostsPage`, `RequestCostsItem` into `RequestCosts`, `KindCostItem` into
  `KindCost`, `RunCostItem` into `RunCost`, `BudgetNoticeItem` into `BudgetNotice`, and `ServiceHealth` with
  `ServiceHealthState` into `HealthStatus` with `HealthState`. **The HTTP contract does not change**: every path,
  status code, field name and value of the OpenAPI documents stays.
- **`McpConfig` moves to `schema/responses/copy/mcp/`**: it is the answer of `GET /v1/copies/{run_id}/mcp-config`,
  not a configuration section.
- **The metering client's contracts** (`BudgetCheck`, `PaidCall`, `Reservation`, `Settlement`) share a new domain,
  `schema/metering/`.
- **`AGENT.md` and [the conventions page](../../../technical/architecture/conventions.md)** are updated by T1.49.
- **T1.29, T1.30 and T1.31** write their new models in this tree.
- Rules out: a one-file folder for a model that belongs to an entity folder, a file name that repeats its folder's
  name, and two models of one entity that hold the same fields under two names.

## Related

- [D580 One folder per entity](d580-one-folder-per-entity.md): the file-name clause D588 supersedes in `erp_models`.
- [D582 Folders grouped by domain](d582-folders-grouped-by-domain.md): the domains D588 takes from the service layer.
- [D587 Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md): the ticket whose response
  models D588 regroups.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D587 Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md) · ➡️ [D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md) · ⬆️ [Up](README.md)
