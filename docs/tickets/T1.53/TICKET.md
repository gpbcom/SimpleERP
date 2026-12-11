# T1.53: The DevOps service's data in PostgreSQL

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, the data in PostgreSQL and never in files, a route for every operation an entity supports, with the database's chart beside the logs and then one task per repository

## What it delivers

- A database section in the configuration of `backend/devops`, the asynchronous engine of SQLAlchemy and its connection pool opened and closed by the application's lifespan, Alembic migrations applied from the code once each at startup, and a SQLAlchemy base of the repositories in the place of `JsonLinesRepository`, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- The tables of [the DevOps database](../../specs/03-technical/data-model/devops-database.md) that name T1.53, as SQLAlchemy tables in `storage/tables/` with their migrations in `storage/migrations/`, as [the data model](../../specs/03-technical/data-model/README.md#how-the-repositories-are-held-to-it).
- The tests of `tests/conventions/` that hold every service to its page, as [D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md): the SQLAlchemy tables against the page (columns, types, constraints, keys, indexes), the migrated database against the SQLAlchemy tables, the rights of the service's user against the page, and the repositories (no SQL written as text, no list without a limit, no table of another service).
- The repositories of the requests, the request statuses (with their notices, webhooks, comments, ratings and offer choices), the votes, the agent runs and rights, the audit trail, the budgets, the vulnerability cases, the masked copies and the hosted companies' source data (in its own schema, read-only for the service) converted, one task each, their public methods, their logs ([D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)) and their opaque ids ([D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)) kept.
- The services that load every record to filter, sort, page, count or sum in Python ask the database instead, with the indexes and the query rules of [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- The file paths of the stores removed from the configuration, and the volumes of the sources and the copies removed from the chart.
- `GET /v1/budget-notices` answered through `BudgetService` and no longer through its repository, with a test of `tests/conventions/` that fails on an endpoint that calls a repository, even through a service's attribute, as [D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md).
- The models refuse what the columns cannot hold: the NUL character in any text, and a company id or the run id of `RefreshRequest` of more than 128 characters, as [the data model's rules](../../specs/03-technical/data-model/README.md#rules).
- The database created with the built-in locale `C.UTF-8`, in the chart and in the Compose file, as [the data model's rules](../../specs/03-technical/data-model/README.md#rules).
- A test of `tests/conventions/` that fails on a service that stores its data in a JSON, JSON lines or SQLite file, as [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- `AGENT.md`, [the conventions page](../../technical/architecture/conventions.md), [the storage page](../../technical/data/storage.md) and the README of `devops` with its graph updated (TKT-29).

## Features, use cases and business rules

- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md): data is stored in PostgreSQL, never in files; SQLAlchemy and Alembic; the queries are optimised; what is append-only stays so, enforced by the database.
- [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md): the tables are written on the page of the database before their code, and tests compare the page, the SQLAlchemy tables and the migrated database.
- [📜 D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md): every operation an entity supports has its route; here `GET /v1/budget-notices` goes through `BudgetService`.
- [📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md): the converted repositories keep their `INFO` log at each entry.
- [📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md): the converted repositories keep their opaque ids.
- [📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md): 95 % of the API calls within 300 ms, and the lists paged on the server.
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md): PostgreSQL is the database choice, which D593 completes for the closed service.

## Technical pages it builds on

- [🗃️ The DevOps database](../../specs/03-technical/data-model/devops-database.md): every table, column, rule, key, index and right that the code is checked against; the tables marked "Built by T1.53".
- [🗃️ Data model](../../specs/03-technical/data-model/README.md#rules): the rules of every table, the locale `C.UTF-8` and the checks that hold the repositories to the pages.
- [🏗️ Storage](../../technical/data/storage.md#today): where the data is kept, to update.
- [🏗️ Rules a test enforces](../../technical/architecture/conventions.md): the conventions page to update with the new tests.
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md): the shape of the repositories and services that are converted.

## Screens touched

- ➖ No screen: the ticket changes the storage layer of `backend/devops`, its models, its chart and its tests, and no front end.

## Budgets touched

- [⏱️ Performance](../../specs/05-non-functional/performance.md#measures): API calls answer within 300 ms for 95 % of them, and lists are paged on the server, measured here on a table of 100,000 rows.

## Acceptance criteria

1. **Given** every repository converted, **when** its tests run, **then** they run against a real PostgreSQL server. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
2. **Given** the application stopped and started again, **when** a record written before is read, **then** it is still there, and no file is written under `data/`. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
3. **Given** two changes of one record at the same time, **when** both are applied, **then** neither is lost. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
4. **Given** the service's database user, **when** it changes or deletes an audit entry, or writes anything in the source data, **then** the database refuses it. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md))
5. **Given** each list, count and sum, **when** it runs on 10 rows and on 1,000 rows, **then** the number of statements is the same, a page reads no more rows than it returns and its filters need, and the query plan on a table of 100,000 rows uses an index. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
6. **Given** a table of 100,000 rows, **when** the API is called, **then** 95 % of the calls answer within 300 ms. ([📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md), [⏱️ Performance](../../specs/05-non-functional/performance.md#measures))
7. **Given** the migrations applied twice, **when** the second run ends, **then** it has changed nothing. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
8. **Given** a column, a type, a constraint, a key, an index or a right that differs between the page, the code and the database, **when** the tests of `tests/conventions/` run, **then** one fails. ([📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md))
9. **Given** the new conventions tests, **when** each runs on a fixture of its breach and on the repository, **then** it fails on the fixture and passes on the repository, for a SQL text, a list without a limit, a table of another service, an endpoint that calls a repository and a JSON, JSON lines or SQLite store. ([📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), [📜 D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md))
10. **Given** a text with the NUL character, or a company id or a `RefreshRequest` run id of more than 128 characters, **when** a model reads it, **then** the model refuses it and the API answers 422. ([📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md))
11. **Given** the converted repositories, **when** their public methods are read, **then** each keeps its `INFO` log at entry and its opaque ids. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), [📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md))
12. **Given** `GET /v1/budget-notices`, **when** the endpoint is read, **then** it calls `BudgetService` and no repository. ([📜 D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md))
13. **Given** the OpenAPI document of `devops`, **when** it is compared with the one before, **then** every path, status code and body is unchanged, but for the 422 on a text that the models newly refuse. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
14. **Given** the chart and the Compose file, **when** they are read, **then** the database is created with the locale `C.UTF-8` and the chart mounts no volume for the sources or the copies. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), [📜 D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md))
15. **Given** the ticket is done, **when** `readmes.py check` runs and every CI job runs, **then** the README of `devops` has its graph redrawn, `AGENT.md`, the conventions page and the storage page are updated, and all pass. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))

## Out of scope

- The chart's PostgreSQL server, its three users and its network policies, see [T1.52](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-52).
- The outbox and the metering in PostgreSQL, see [T1.54](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54).
- The missing operations, the deletion of customer data and the table `devops.triage`, see [T1.55](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-55).
- The tables of the public roadmap, the beta programme and the report credits, see [T1.29](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-29), [T1.30](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-30) and [T1.31](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-31).

## Assumptions

- The relayed user request ("Plan T1.53 and T1.54 in parallel") asks for this ticket to be planned; the ticket states only what the roadmap row and the specifications state.
- The roadmap row names no business rule or use case, so the acceptance criteria cite the decisions and pages that settle the ticket (D593, D596, D594, D589, D591, D408).
- "One task each" for the repositories is a rule for the plan, not for this ticket's criteria.
- T1.52 and T1.50 are taken as merged, as the row states ("after T1.50 and T1.52 are merged"); the package dependencies of D593 are taken as added by T1.50, as its row states.
- The source data is loaded by the hosting side with the loader user, as the assumptions of D593 state; the service has no route to write it.
- The paths of the tables and migrations, `storage/tables/` and `storage/migrations/`, are the ones the data model page gives, under the service package.
