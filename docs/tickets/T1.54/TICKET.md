# T1.54: The event outbox and the metering in PostgreSQL

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.54](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, every file named after its entity, the folders grouped by domain, the data in PostgreSQL and never in files, with the database's chart beside the logs, then one task per repository, beside the outbox, then the missing operations

## What it delivers

- A PostgreSQL outbox store on SQLAlchemy and its relay factory in `erp_outbox`, in the place of `SqliteOutboxStore` and `SqliteRelayFactory`, which are removed, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md#choice).
- The table `outbox_event` in the schema of each service, with the columns, keys and indexes the data model gives it, as [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema).
- An event added in the same transaction as the change it announces, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md#choice).
- The published events deleted after the delay the data model gives (7 days), and the waiting events read in batches through an index and marked published in one statement, as [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema).
- One relay publishing at a time, through a lock taken in the transaction of each batch, as [the outbox in every schema](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema).
- The usage event writer of `erp_metering` on the new store, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md#choice).
- The READMEs of `erp_outbox` and `erp_metering` and their graphs updated (TKT-29).

## Features, use cases and business rules

- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md): data is stored in PostgreSQL, never in files; the outbox is in PostgreSQL, in the same transaction as the change it announces, and `SqliteOutboxStore` is removed.
- [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md): the tables are written in the data model first, and the code is held to it.
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md): PostgreSQL is the database choice, which D593 completes for the shared libraries.

## Technical pages it builds on

- [🗃️ Data model](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema): the table `outbox_event`, its columns, keys and indexes, the one relay at a time and the deletion of published events after 7 days.
- [🏗️ Storage](../../technical/data/storage.md#target-design-specified-in-gh-2-not-built-yet): PostgreSQL as the database, with logical replication for the event outbox.

## Screens touched

- ➖ No screen: the ticket changes two shared libraries of `backend/shared/` and no front end.

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): the queries keep the D408 targets that D593 applies, and a pass over a batch makes the same number of statements whatever its size.

## Acceptance criteria

1. **Given** a real PostgreSQL server and a change that is rolled back, **when** the event added with it is looked for, **then** none is left. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
2. **Given** a change that is committed, **when** the outbox is read, **then** it holds exactly one event for it. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
3. **Given** two relays running at the same time and no failure, **when** they publish, **then** no event is published twice. ([🗃️ Data model](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema))
4. **Given** a batch of 10 events and a batch of 1,000, **when** a relay passes over each, **then** it makes the same number of statements for both. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
5. **Given** a database with no outbox, **when** the store creates its table, **then** it is the `outbox_event` of the data model: its columns, types, keys and indexes. ([📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md))
6. **Given** a published event older than the delay and a waiting event of the same age, **when** the old published events are deleted, **then** the published one is gone and the waiting one is never deleted. ([🗃️ Data model](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema))
7. **Given** the usage event writer of `erp_metering`, **when** it records an event, **then** it writes it through the PostgreSQL store. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
8. **Given** the repository, **when** `backend/` is searched, **then** no `sqlite3` import is left, and `SqliteOutboxStore` and `SqliteRelayFactory` are removed. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
9. **Given** the ticket is done, **when** every CI job and `readmes.py check` run, **then** they pass and print nothing. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))

## Out of scope

- The database section, the engine, the migrations and the converted repositories of `backend/devops`, see [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53).
- The PostgreSQL server in the chart, see [T1.52](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-52).
- The tests of `tests/conventions/` that hold the services' tables to the data model, see [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53).
- Any change to `backend/devops` or `backend/models`, which T1.53 owns.

## Assumptions

- The relayed user request ("Plan T1.53 and T1.54 in parallel") was addressed to the coordinator and asks nothing more of this ticket; nothing was changed for it (TKT-19).
- The roadmap row names no business rule or use case, so the acceptance criteria cite D593, D596 and the data model, the pages that settle the ticket.
- The data model says "Nothing checks this table yet. The tests of T1.54 compare it with the one the code creates", so criterion 5 is a test of the code's table against that page.
- The delay for deleting published events is the 7 days the data model gives; whether it is configurable is not stated, so it is a default.
- The driver under SQLAlchemy is `psycopg` 3 and the packages are already added to `erp_outbox` and `erp_metering` by T1.50, as D593 and the roadmap row of T1.50 state; the ticket adds no dependency.
- The `outbox_event` table is created by the store's own code, since the roadmap row names no migration for the libraries.
