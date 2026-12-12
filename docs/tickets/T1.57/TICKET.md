# T1.57: The tables, the database settings and the adapters in `common-storage-lib`

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.57](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-57) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.11 The data model in SQL](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the shared library of the tables, the database settings, the migrations and the adapters, between the `storage/` layer of every service and `erp_models`, with no JSON stored in PostgreSQL

## What it delivers

- The library `backend/shared/common-storage-lib`, package `common-storage-lib`, import `common_storage_lib`, with the layout D601 gives (`conf/databases.yaml`, `importers.yaml`, `database/`, `columns/`, `tables/`, `adapters/`, `migrations/`), as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The settings of every database in its `conf/databases.yaml`, and only the name of its database in the configuration of `devops`, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The database, the migrator and the helpers that run a statement, moved from `backend/devops`, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The columns that several tables share, written once, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The tables of `devops` and their migrations moved into the library, and the table `outbox_event` of `erp_outbox` written once for every schema, as [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema).
- One adapter per table, with `to_rows(model)` and `to_model(rows)`, which takes over the conversions written in the repositories, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The five JSON columns of these tables replaced: the content of the masked records and events, the company source document and the payload of an event by typed value rows, and the sectors of a company by a child table, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#choice).
- The repositories of `devops`, the outbox store and the usage event writer on the library.
- The import of the library allowed to the closed `devops` service and to no other AGPL package, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#consequences).
- The conventions tests of D601 in `tests/conventions`, as [D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md#consequences).
- The images, the one Compose file and the chart following the settings, as [D595](../../specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md#choice).
- [The DevOps database](../../specs/03-technical/data-model/devops-database.md), [the outbox](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema), the design pages and `AGENT.md` updated, and the READMEs with their graphs (TKT-29).

## Features, use cases and business rules

- [📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md): one storage library, `common-storage-lib`, and no JSON in PostgreSQL.
- [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md): the data model is in the specifications and the repositories enforce it.
- [📜 D598](../../specs/06-decisions/technical/d598-every-table-with-its-columns-keys-and-indexes.md): every table with its columns, keys and indexes.
- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md): data is stored in PostgreSQL, never in files.
- [📜 D595](../../specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md): everything runs locally from one Compose file with profiles.

## Technical pages it builds on

- [🗃️ The DevOps database](../../specs/03-technical/data-model/devops-database.md): the tables, columns, keys and indexes of the `devops` schema that move into the library, rewritten without their JSON columns.
- [🗃️ Data model](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema): the table `outbox_event`, written once and created in the schema of each service.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md#rules): the tables in one library between `storage` and `erp_models`, which the closed `devops` service may import.
- [🏗️ Data model](../../technical/data/data-model.md#storage): the custom fields as one typed row per value, and no column that holds JSON.

## Screens touched

- ➖ No screen: the ticket changes the back end, the shared libraries, the conventions tests and the infrastructure, and no front end.

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): D601 measures the speed against the D408 targets, and the number of queries does not grow with the number of documents.

## Acceptance criteria

1. **Given** the repository, **when** the tables, migrations and text columns of `backend/` are searched, **then** none holds JSON, and the conventions test of D601 fails on its fixture with a JSON column. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
2. **Given** the repository, **when** a table, an engine or a database setting is looked for outside the library, **then** none is found, and the test fails on its fixture. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
3. **Given** every table of the library, **when** the adapters are listed, **then** every table has its adapter. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
4. **Given** each model and a free-form document holding an empty list, an empty object and a null, **when** it goes through `to_rows` then `to_model`, **then** it is equal to itself. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
5. **Given** the page of the DevOps database, the SQLAlchemy tables and the migrated database, **when** they are compared, **then** they are the same. ([📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), [📜 D598](../../specs/06-decisions/technical/d598-every-table-with-its-columns-keys-and-indexes.md))
6. **Given** the database users of `devops`, **when** their rights are read before and after the move, **then** they are unchanged. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
7. **Given** 10 documents and 1,000 documents, **when** a list is read, **then** the number of queries is the same. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
8. **Given** a service that imports the tables or the adapters of a schema that is not its own, or the library imported outside `storage/` and the startup job that opens the database, or a service imported by the library, **when** the conventions tests run, **then** each fails on its fixture and passes on the repository. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
9. **Given** the OpenAPI document of `devops`, **when** it is generated after the move, **then** it is unchanged. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
10. **Given** the tests of T1.53 and T1.54, **when** they run, **then** they pass, changed only where a path, a setting or a JSON column changed. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))
11. **Given** the one Compose file, **when** `docker compose` starts the profile of `devops`, **then** everything starts. ([📜 D595](../../specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md))
12. **Given** the ticket is done, **when** every CI job and `readmes.py check` run, **then** they pass and print nothing. ([📜 D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md))

## Out of scope

- The missing operations of the DevOps service and the deletion of customer data, see [T1.55](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55).
- The DevOps screenshots in S3 and the isolation of its company rows, see [T1.56](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-56).
- Only five operations in a repository, see [T1.76](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-76).
- One layout for the `api` layer, see [T1.75](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-75).
- The tables of the other services, designed without JSON by the tickets that build them, see [P2](../../specs/00-vision/roadmap/phases/03-p2-platform-core.md).

## Assumptions

- The relayed user request ("Merge yourself, and plan T1.57") was addressed to the coordinator and asks nothing of this ticket; nothing was changed for it (TKT-19).
- The roadmap row names no business rule or use case, so the acceptance criteria cite D601, D596, D598 and D595, the pages that settle the ticket.
- The roadmap row says the library comes after T1.53 and T1.54 are merged; T1.53 is committed on the working branch, and T1.57 is assumed to start only once both are merged.
- The roadmap row says the rights of the database users are unchanged; how the test reads them is not stated, so it compares them before and after the move.
- Whether the migrations of the moved tables keep their revision history or start again is not stated; the most conservative option, keeping the history and changing only paths, is taken, since D601 says no installation runs these tables.
