🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D601 One storage library, `common-storage-lib`, and no JSON in PostgreSQL

# 📜 D601 One storage library, `common-storage-lib`, and no JSON in PostgreSQL

**Status:** ✅ decided

## Context

[D593](d593-data-in-postgresql-never-in-files.md) put the data in PostgreSQL and
[D596](d596-one-data-model-enforced-by-the-repositories.md) wrote one data model. On 10 December 2026:

- **Each package declares its own tables, engine and settings**: `devops` in its `storage/` layer, `erp_outbox` in its
  own. Each new service would do it again.
- **Each repository converts its rows to models by hand.**
- **The planned data model has 140 `jsonb` columns, in 123 tables**: the event payloads of 43 outbox tables (36
  schemas, some of them in two databases), 21 columns of custom fields and 76 others. The database can neither check nor index properly what they hold.

## Options

- **Each service keeps its tables.** Nothing moves, but the settings, the shared columns and the conversions are written
  once per service.
- **One library of tables, with `jsonb` kept for free-form data.** One declaration, and free-form documents stay fast,
  but their content stays unchecked.
- **One library of tables, with adapters and no JSON.** Every value has its type, its check and its index. A free-form
  document takes one row per value, so it is slower to read and write.

## Choice

The third option: **`common-storage-lib`, a shared library between the `storage/` layer of every service and
`erp_models`**. A layer still only calls the one below it: `api`, `service`, `storage`, `common-storage-lib`,
`erp_models`.

- **What each one holds:**

  | Layer | Holds | Never holds |
  | --- | --- | --- |
  | `storage/` of a service | The repositories and their queries | A table, a setting, a conversion |
  | `common-storage-lib` | The tables, the database settings, the migrations, the adapters | A business rule, a query of one service |
  | `erp_models` | The Pydantic models | SQLAlchemy |

- **The layout**, in `backend/shared/common-storage-lib/` (package `common-storage-lib`, import `common_storage_lib`):

  | Path | Holds |
  | --- | --- |
  | `conf/databases.yaml` | The settings of every database, declared once |
  | `importers.yaml` | Which package uses which schema, generated, so that the CI tests only those |
  | `database/` | `database.py`, `migrator.py`, `settings.py`, `statements.py` and their `exceptions/` |
  | `columns/` | The columns that several tables share: `record.py`, `line.py`, `entry.py`, `file.py`, `value.py` |
  | `tables/<schema>/<domain>/<entity>.py` | One table per file, on the base of `tables/base/table.py` |
  | `tables/outbox/event.py` | The outbox table, written once and created in the schema of each service |
  | `adapters/<schema>/<domain>/<entity>.py` | The adapter of the table at the same path |
  | `adapters/base/` | `table.py`, `document.py` and `translation.py`, the bases of the adapters |
  | `migrations/<schema>/versions/` | The migrations of each schema |

  All but the first two are in `src/common_storage_lib/`, and `tests/` mirrors it.

- **The settings are declared once.** `conf/databases.yaml` has the values common to all databases, then what differs for
  each one: its name, its users and the names of its secrets, never a password. A service's `conf/app.yaml` only names its
  database. The environment still overrides the host. The model stays `DatabaseConfig`, in `erp_models`.
- **An adapter is the only place that knows both a table and its model.** `to_rows(model)` gives the rows of the table
  and of its child tables, and `to_model(rows)` builds the model back. No SQLAlchemy row leaves `storage/`.
- **No JSON is stored in PostgreSQL**: no `json` or `jsonb` column, and no JSON text in a `text` or `bytea` column. The
  API, the events sent and the logs still use JSON. What was JSON becomes:

  | What it is | Becomes |
  | --- | --- |
  | A known shape: an address, opening hours, price tiers, a quiz | Real columns, or a child table |
  | A text in several languages | A translation table: the language, the text |
  | The custom fields of a company | One row per value in `custom_field_value`, typed and indexed |
  | The before and after of a change, in the audit trail | One row per changed field |
  | A shape really unknown: an event payload, a masked customer record, the settings of a page block | Typed value rows, in a child table |

- **A typed value row** has its parent, its path in the document, its type, and the value in the column of that type:
  text, number, yes or no, date. An empty list, an empty object and a null have their own type, so that the document is
  built back exactly.
- **The closed services may import this library**, as they may import `erp_models`. Their tables are in it, under its
  licence, AGPL-3.0-only.

## Decided by

The owner, on 10 December 2026, during phase P1, who asked for a library named `common-storage-lib` between the `storage`
modules of each microservice and `erp_models`, with the tables and the database settings declared once for all the
projects, no JSON stored in PostgreSQL, and adapters. The owner approved the same day the layout above, the end of the
JSON custom fields, the import by the closed service, and the order of the tickets.

The library is created by [T1.57](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57).

## Consequences

- **Revises [D409](d409-storage-choices.md)**: the custom fields are typed rows, no longer JSONB.
- **Revises [D388](../vision/d388-hosted-edition-open-core.md) and
  [D581](d581-a-service-package-holds-only-its-layers-and-utils.md)**: `devops` may import `common-storage-lib` beside
  `erp_models`, and no other AGPL package. The lawyer who confirms the boundary before launch reviews this link too.
- **Completes [D593](d593-data-in-postgresql-never-in-files.md) and
  [D596](d596-one-data-model-enforced-by-the-repositories.md)**: where the tables, the engine and the migrations are.
- **T1.53 and T1.54 end as they were planned**, with five JSON columns: the content of the masked records and events, the
  company source document and its sectors, and the payload of the outbox. T1.57 removes them when it moves their tables.
  Their tests protect the move. No installation runs these tables, so no data is converted.
- **[The DevOps database](../../03-technical/data-model/devops-database.md) and
  [the outbox](../../03-technical/data-model/README.md#the-outbox-in-every-schema) are rewritten by T1.57**, in the pull
  request that changes their tables, because tests compare the two.
- **T1.55, T1.56, T1.29, T1.30 and T1.31 wait for T1.57**, since they add or change tables.
- **The other tables are designed without JSON from the start**, by the tickets that build them.
- **Tests fail on**: a JSON column in a table or a migration; a table, an engine or a database setting declared outside
  the library; a service that imports the tables or the adapters of a schema that is not its own; an import of the
  library outside `storage/` and the startup job that opens the database; a table without its adapter; a model that is
  not equal to itself after `to_rows` and `to_model`; an import of a service by the library.
- **The speed is measured**, against the targets of [D408](d408-performance-and-profiles.md): a free-form document of
  50 values is 50 rows, and a list filtered on three custom fields needs three joins. The number of queries still does
  not grow with the number of documents.
- Rules out: JSON in the database, and a table or a database setting declared in a service.

## Related

- [D409 Storage choices](d409-storage-choices.md): PostgreSQL for every company database.
- [D578 Every service and repository built like devops's](d578-every-service-and-repository-built-like-devops.md):
  the repositories, which keep their bases.
- [D590 No JSON dictionary in a public signature](d590-no-json-dictionaries-in-public-signatures.md):
  the same idea, in the code.
- [D598 Every table with its columns, keys and indexes](d598-every-table-with-its-columns-keys-and-indexes.md): the
  whole model, which loses its JSON columns.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.11

---

⬅️ [D600 One layout for the `api` layer](d600-one-layout-for-the-api-layer.md) · ⬆️ [Up](README.md) ·
➡️ [D602 A repository has only `create`, `read`, `update`, `delete` and `list`](d602-repositories-have-five-operations-only.md)
