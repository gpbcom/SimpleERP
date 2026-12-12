# Data model

The business data of SimpleERP, its models and what stores them.

## Models

Models are Pydantic classes of the models library, `backend/models/src/erp_models/`, organised by kind
(business records in `records/<domain>/`, HTTP bodies in `schema/requests/` and `schema/responses/`). The kinds that
hold models now are `configuration` (the configuration sections), `context` (the request and user context, record
references and rights decisions), `catalogs` (the refusal and country-pack catalogues), `schema/responses` (problems and
health), `outputs` (contract reports) and `testing` (the test helpers' models). Each field with
a description and a validator that raises its own exception, the exceptions of a model grouped in
`exceptions/<model>_exceptions.py` (`AGENT.md`, "Pydantic models",
[D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)). No service holds a models layer.

## Storage

Which table holds each entity, and the rules of every table, are in the specifications:
[Data model](../../specs/03-technical/data-model/README.md)
([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)). The tables of
[the DevOps database](../../specs/03-technical/data-model/devops-database.md) are built in the storage library
`common-storage-lib` (`backend/shared/common-storage-lib/`), one table per entity, with its adapter
([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

The value rows, as built: a free-form document is never a JSON column. Each of its values is one row of a value table
(`ValueColumns` of `columns/value.py`), keyed by its parent's keys and its JSON Pointer `path` from the document root.
The row's `kind` is one of `text`, `number`, `boolean`, `date`, `null`, `empty-list` or `empty-object`, and only the value
column of that kind is set (`text_value`, `number_value`, `boolean_value` or `date_value`). The table's check constraints
enforce this, so a row cannot hold two kinds of value. The adapter of the model turns the rows back into the model
([Storage](storage.md#today)).

Each service stores an entity's data through one `<Entity>Repository`, in `storage/<entity>/<entity>.py`, named
after its entity (D579), on the abstract base `BaseRepository` of `erp-entities`, with no `__init__`; a repository only
reads and writes data, and refuses an unsupported operation through `_unsupported` (D576, D578).

## Storage, as built

The tables of the `devops` service and of the outbox are declared once, in `common-storage-lib`, each with its adapter
in `adapters/`. A free-form value is not a JSON column: it is one typed row per value, keyed by its parent and its JSON
Pointer path, with a `kind` and one value column of that kind. The rules and the tests that enforce them are in
[Storage](storage.md#today) ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

## Target design (specified in GH-2, not built yet)

**Where the data lives (D409).** Each company has its own PostgreSQL database (D19); every business domain service owns
its tables in it, in its own schema, and no service reads another service's tables: it calls that service's API or
listens to its events.

**Entities.** The entities specified per capability (the `data/` pages of `docs/specs/02-functional/`) map to tables of
their domain service. Every record carries its id, its company (also guarded by row-level security), its creation and
change times and authors (for the audit trail, T3). Its custom fields, defined by typed field definitions (TC-03), are one
typed row per value, and no column holds JSON ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).

**Legal records (TC-05).** Posted entries, invoices and till data are append-only and hash-chained per company (and per
till); personal data that may need erasure is kept in separate tables referenced by id, so that erasing it leaves the
books whole.

**Other stores.** Files in the company's object-storage bucket, vectors in its Milvus collection, read models and time
series in the reporting store, events in the bus; each is rebuilt from the company's database and events when needed
([Storage](storage.md)).

Decided in [D409](../../specs/06-decisions/technical/d409-storage-choices.md).

Last reviewed: 2026-12-11 (D596, D598, D601, T1.44, T1.42, GH-2, D576, D578, D579)
