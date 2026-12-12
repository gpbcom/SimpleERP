<p align="center">
  <h1 align="center">🗄️ common-storage-lib</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/store-PostgreSQL-4169E1?logo=postgresql&logoColor=white">
  <img alt="SQLAlchemy" src="https://img.shields.io/badge/ORM-SQLAlchemy%202-D71F00">
  <img alt="Alembic" src="https://img.shields.io/badge/migrations-Alembic-6BA81E">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>common_storage_lib</b> is the <b>PostgreSQL storage library</b> every SimpleERP service shares. It declares the
  <b>tables</b>, the <b>database settings</b>, the <b>adapters</b> that turn a table's rows into a model and back, and the
  <b>migrations</b> of each schema, <b>once</b>, so that no service writes them again. It holds <b>no JSON</b>: every
  value has its own type, check and index.
</p>

> [!NOTE]
> **Status:** created by [T1.57](../../../docs/tickets/T1.57/TICKET.md), under
> [D601](../../../docs/specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md). It holds the
> tables of the [DevOps database](../../../docs/specs/03-technical/data-model/devops-database.md), the
> [outbox](../outbox/README.md) table of every schema and the copy tables of the company sources. The
> [`devops`](../../../docs/specs/03-technical/data-model/README.md) service and the [outbox](../outbox/README.md) import it
> through their `storage/` layer. The other tables arrive with the tickets that build their services.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

`common_storage_lib` sits in `backend/shared/`, the service kit of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It is the one place where a table, a
database setting or a migration is declared. A layer only calls the one below it:

`api` → `service` → `storage` → **`common_storage_lib`** → `erp_models`

| Layer | Holds | Never holds |
| --- | --- | --- |
| `storage/` of a service | The repositories and their queries | A table, a setting, a conversion |
| `common_storage_lib` | The tables, the database settings, the migrations, the adapters | A business rule, a query of one service |
| `erp_models` | The Pydantic models | SQLAlchemy |

It imports `erp_models` and no service. The services that import its tables are listed in
[`importers.yaml`](importers.yaml), which the CI reads, so that a service never imports the tables of a schema that is
not its own. The licence is AGPL-3.0-only, as [D601](../../../docs/specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)
says for the closed services that import it.

## 💼 Business logic

- **One data model, one declaration.** A table is declared once, so that two services never disagree on the shape of a
  column ([D596](../../../docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
- **No JSON in PostgreSQL** ([D601](../../../docs/specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).
  A known shape becomes real columns or a child table, a text in several languages a translation table, the custom
  fields of a company one row per value, and a shape really unknown (an event payload, a masked record) typed value rows.
  The database can then check and index what it holds.
- **Settings declared once.** The database of each schema, its users and the names of its secrets are written in
  [`conf/databases.yaml`](conf/databases.yaml). A password is never in it, only the name of its secret.
- **The outbox in every schema.** The table `outbox_event` and its value rows are written here once, and created in the
  schema of each service ([the outbox](../../../docs/specs/03-technical/data-model/README.md#the-outbox-in-every-schema)).
- **The copies of a company are masked.** The copy tables keep the masked records and events of a company's copy, never
  the raw personal data ([D593](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).

## ⚙️ How it works

```mermaid
flowchart TB
    api[api] --> service[service]
    service --> storage[storage of a service]
    storage --> lib[common_storage_lib]
    lib --> models[erp_models]
    lib --> db[(PostgreSQL, one schema per service)]
    subgraph lib_parts[common_storage_lib]
        settings[DatabaseSettings] --> database[Database]
        database --> statements[Statements]
        migrator[Migrator] --> db
        tables[tables, one per file] --> adapters[adapters, one per table]
        adapters --> models
    end
```

**Opening a database.**

1. [`DatabaseSettings`](src/common_storage_lib/database/settings.py) reads
   [`conf/databases.yaml`](conf/databases.yaml) and returns the `DatabaseConfig` of the database chosen by the service
   (the `DatabaseChoice` of `erp_models`). It merges the common values with those of the database.
2. [`Database`](src/common_storage_lib/database/database.py) opens the pooled asynchronous engine. It reads the password
   from its secret file when the pool opens, and never keeps it. The open transaction of each task is in a
   `ContextVar`, so two tasks never share a connection.
3. [`Statements`](src/common_storage_lib/database/statements.py) reads and writes rows: `rows`, `first`, `execute`,
   `add` and `records`, in the open transaction of the service. Errors are the `SEDatabase` family of
   [`database_errors.py`](src/common_storage_lib/database/exceptions/database_errors.py).

**Migrating.** [`Migrator`](src/common_storage_lib/database/migrator.py) applies the revisions of one schema with
Alembic, run from the code, on a connection of that schema's owner. Each schema has its own folder under
[`migrations/`](src/common_storage_lib/migrations/), and the service never runs a migration itself.

**Storing a model.** A table is a `TableBase` subclass of [`tables/`](src/common_storage_lib/tables/), one table per
file. Its [adapter](src/common_storage_lib/adapters/) is the only code that knows both the table and its model:

1. `to_rows(model)` gives the rows of the table and of its child tables.
2. `to_model(rows)` builds the model back, so that a model is equal to itself after the two.
3. A `DocumentAdapter` or a `TranslationAdapter` of [`adapters/base/`](src/common_storage_lib/adapters/base/) does the
   same for a free-form document or a text in several languages.

No SQLAlchemy row leaves the `storage/` layer of a service.

**Typed value rows.** A shape really unknown is stored in a child table of value rows. Each row has its parent's keys,
its `path` (the JSON Pointer of the value from the document root), its `kind` and the value in the column of that kind:
text, number, boolean or date ([`columns/value.py`](src/common_storage_lib/columns/value.py)). An empty list, an empty
object and a null have their own kind, so the document is built back exactly. The value rows are those of the outbox
event, of the masked copy records and events, and of the company source.

| Shared columns | Holds |
| --- | --- |
| [`columns/record.py`](src/common_storage_lib/columns/record.py) | The keys and the timestamps of a record |
| [`columns/line.py`](src/common_storage_lib/columns/line.py) | The lines of a document, with their order |
| [`columns/entry.py`](src/common_storage_lib/columns/entry.py) | The entries of a history, such as the audit trail |
| [`columns/file.py`](src/common_storage_lib/columns/file.py) | A stored file: its `s3://` address, its size and its SHA-256 hash |
| [`columns/value.py`](src/common_storage_lib/columns/value.py) | The typed value rows, with their checks |

## 🕸️ Code graph

![graphify graph of backend/shared/common-storage-lib](.graphify/graph.svg)

Each node is a class or a function, and each edge a call or an import. The colour is the community that graphify found,
and a dashed edge is an inference rather than a direct call. The most connected nodes (the *god nodes*) and the
communities are listed in [`.graphify/GRAPH_REPORT.md`](.graphify/GRAPH_REPORT.md). It is redrawn with:

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/common-storage-lib
```

## 📁 Structure

```text
backend/shared/common-storage-lib/
├── README.md                               # This page
├── importers.yaml                          # The packages that import each part, generated, checked by the CI
├── conf/databases.yaml                     # The settings of every database, declared once, with no password
├── pyproject.toml                          # The uv package common-storage-lib (alembic, psycopg, pyyaml, sqlalchemy)
├── src/common_storage_lib/
│   ├── database/                           # Database, Migrator, DatabaseSettings and Statements, with their exceptions
│   ├── columns/                            # The columns shared by several tables: record, line, entry, file, value
│   ├── tables/
│   │   ├── base/                           # TableBase and ValueKind
│   │   ├── outbox/                         # The outbox table and its value rows, for every schema
│   │   ├── source/                         # The copy of a company source
│   │   └── devops/<domain>/<entity>.py     # One table per file, grouped by domain
│   ├── adapters/
│   │   ├── base/                           # TableAdapter, DocumentAdapter and TranslationAdapter
│   │   ├── outbox/ source/ devops/         # The adapter of the table at the same path
│   ├── migrations/<schema>/versions/       # The revisions of each schema
└── tests/                                  # Mirrors src/common_storage_lib/, with a PostgreSQL database
```

## 🚀 Usage

**Adding a database.** Add a block under `databases:` in [`conf/databases.yaml`](conf/databases.yaml), with its owner,
service and loader users and the names of their secrets. The service then names it in its `conf/app.yaml`, and never
declares the connection itself.

**Adding a table.**

1. Write its class in `tables/<schema>/<domain>/<entity>.py`, on `TableBase`, with its `SCHEMA`, its columns and its
   constraints. Use the shared columns of `columns/` rather than writing them again.
2. Write its adapter at the same path under `adapters/`, with `to_rows` and `to_model`, and test that a model is equal to
   itself after the two.
3. Add its migration under `migrations/<schema>/versions/`, with `revision`, `down_revision`, `upgrade` and `downgrade`
   as module-level names, and no other module-level code.
4. Add the importing package to [`importers.yaml`](importers.yaml), by running the generator, never by hand.

**Opening a database from a service.** The service builds a `Database` from its `DatabaseChoice` through
`DatabaseSettings.config`, awaits `open`, runs its `Statements` in a `transaction`, and awaits `close` when it stops.

## 🔧 Configuration

| Key | Default | Meaning |
| --- | --- | --- |
| `common.host` | `localhost` | The host of every database, overridden by the environment |
| `common.port` | `5432` | The port of every database |
| `common.pool_size` | `10` | The connections kept by the pool |
| `common.pool_timeout_s` | `10` | The seconds a request waits for a connection |
| `common.connect_timeout_s` | `10` | The seconds a connection attempt waits |
| `databases.<name>.owner_user` | `devops-owner` (devops) | The user that migrates the schema |
| `databases.<name>.service_user` | `devops-service` (devops) | The user the service runs with |
| `databases.<name>.loader_user` | `devops-loader` (devops) | The user that loads the data of the schema |
| `databases.<name>.*_password_key` | `database/owner-password` (devops) | The name of the secret, never the password |

## ✅ Testing

The tests run against a PostgreSQL database, the one of the Compose image, and fail rather than skip when it is not
reachable.

```bash
uv run --package common-storage-lib pytest backend/shared/common-storage-lib/tests -n 2
```

## 📖 Related documentation

- [D601 One storage library, `common-storage-lib`, and no JSON in PostgreSQL](../../../docs/specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)
- [D593 Data in PostgreSQL, never in files](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [D596 One data model, enforced by the repositories](../../../docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)
- [The data model](../../../docs/specs/03-technical/data-model/README.md) and [the repository layout](../../../docs/technical/architecture/repository-layout.md)
- [The outbox](../outbox/README.md), [the models](../../models/README.md) and [the back end](../../README.md)

<p align="center">
  <sub>Part of <a href="../../../README.md">SimpleERP</a>, licensed AGPL-3.0-only.</sub>
</p>
