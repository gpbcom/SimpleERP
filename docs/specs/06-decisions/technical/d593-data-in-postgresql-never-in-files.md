🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D593 Data is stored in PostgreSQL, never in files

# 📜 D593 Data is stored in PostgreSQL, never in files

**Status:** ✅ decided

## Context

[D409](d409-storage-choices.md) chose PostgreSQL for every company database. It did not name the database of the closed
`devops` service (F25, [D388](../vision/d388-hosted-edition-open-core.md)), which serves the publisher and not one
company. T1.08 therefore kept its records in files "until the service has a database", T1.12 did the same because no
specification named one, and the later tickets followed. On 10 December 2026 these data are in files:

| What | Where | Form |
| --- | --- | --- |
| Customer requests, with what was typed | `RequestRepository` | One JSON file per request |
| Request statuses, notices, webhooks, comments, ratings and offer choices | `RequestStatusRepository` | JSON lines |
| Votes | `RequestVoteRepository` | JSON lines |
| Agent runs and rights | `DevOpsAgentRepository` | JSON lines |
| The audit trail | `AuditRepository` | JSON lines |
| Budgets and their notices | `BudgetRepository` | JSON lines |
| Vulnerability cases and their notices | `VulnerabilityCaseRepository` | JSON lines |
| Masked copies and the log of their reads | `CopyRepository` | JSON files and JSON lines |
| The source data of the hosted companies, from which the copies are made | `CompanySourceRepository`, which only reads it | One JSON file per company, mounted |
| The events waiting to be published, for every service | `SqliteOutboxStore` of `erp_outbox`, also used by `erp_metering` | A SQLite file |

A file has no transaction and no index: two changes at the same time can conflict, the service cannot run twice, and
each read loads a whole file. The `devops` chart mounts no lasting volume for these files either, so replacing the pod
would lose them.

Because a file cannot be queried, the services also do the database's work. They load every record, then filter, sort,
cut a page or count in Python: the votes of one request, the runs of one agent, one page of the audit trail.

## Options

- **Keep the files, on a lasting volume.** Nothing is lost with the pod, but there is still no transaction or index.
- **SQLite.** Transactions and indexes, but still one file, for one copy of the service.
- **PostgreSQL**, as for the company databases: one engine to run, back up and secure. The code reaches it through plain
  SQL, or through SQLAlchemy.

## Choice

**Data is stored in PostgreSQL, never in files**:

- **The rule.** No service and no shared library of `backend/` stores its data in a file: no JSON, no JSON lines, no
  SQLite.
- **The `devops` service has its own PostgreSQL database**, apart from the company databases. Every repository of the
  table above is converted, and `JsonLinesRepository` and the paths of its stores are removed.
- **The outbox is in PostgreSQL**, in the same transaction as the change it announces. `SqliteOutboxStore` is removed.
- **The hosted companies' source data is in PostgreSQL now**, without waiting for P2: in its own schema of the `devops`
  database, which the service's database user can read and never write.
- **The database is reached through SQLAlchemy**, its asynchronous engine in the services. A repository still takes and
  returns the models of `erp_models`, and no SQLAlchemy class leaves the storage layer.
- **The queries are optimised**:
  - the database filters, sorts, pages, counts and sums, and no service loads a table to do it in Python;
  - a query reads only the rows and the columns that its caller needs;
  - the number of queries of a call does not grow with the number of rows: related rows come with a join or in one more
    query, never one query per row;
  - every column that a query filters or sorts on has its index, and no index is added without a query that uses it;
  - several rows are written in one statement, and the connections are pooled.
- **What is append-only stays so, enforced by the database**: the service's own database user cannot change or delete an
  audit entry.

## Decided by

The owner, on 10 December 2026, during phase P1: "The storage is never in files, and the DevOps service MUST store it's
data in PostgreSQL." The owner also asked for this work to run in parallel with other tickets, then, the same day, for
the hosted companies' source data to be in the database now, without waiting for P2, for SQLAlchemy, and for optimised
queries.

## Consequences

- **Completes [D409](d409-storage-choices.md)** for the closed service and the shared libraries.
- **Completed by [D601](d601-common-storage-lib-and-no-json-in-postgresql.md) on 2026-12-10**: the tables, the engine,
  the settings and the migrations are declared once, in `common-storage-lib`, and no JSON is stored in PostgreSQL.
- **Three tickets, cut to run beside others** under the start rule (TKT-16):

  | Ticket | Delivers | Runs beside |
  | --- | --- | --- |
  | [T1.52](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-52) | PostgreSQL in the `devops` chart | T1.50 |
  | [T1.53](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) | The `devops` repositories in PostgreSQL | T1.54 |
  | [T1.54](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54) | The outbox and the metering in PostgreSQL | T1.53, then T1.29, T1.30 or T1.31 |

- **T1.53 waits for T1.50**, which changes the same repositories and the services that build them.
- **T1.29, T1.30 and T1.31 wait for T1.53**, and are planned again: their plans add new JSON lines files.
- **The HTTP contract does not change.** The storage layer does, and so do the services that filter, page or count in
  Python today.
- **The targets of [D408](d408-performance-and-profiles.md) apply**: 95 % of the API calls within 300 ms, and the lists
  paged on the server.
- Rules out: a JSON, JSON lines or SQLite store in `backend/`, and a volume that holds a service's records as files.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - **These are not data, and stay files**: the configuration and the catalogues of `conf/`, the logs, and the secrets
    mounted by the platform. Documents and media go to the object storage of D409.
  - **The source data is loaded by the hosting side**, with a database user that writes nothing else. The
    service gets no route to write it, so it stays read-only for the service and for the agents.
  - **The driver under SQLAlchemy is `psycopg` 3**, which serves both the asynchronous repositories and the synchronous
    outbox.
  - **The schema is created by Alembic migrations**, SQLAlchemy's own tool, applied from the code when the service
    starts, each once. They use the database's owner, and everything else uses the service's restricted user.
  - **Nothing is imported from the files**: the service has never been deployed.
  - **The chart runs its own PostgreSQL**, on a lasting volume, unless it is given the address of another one. The
    operators of [T2.08](../../00-vision/roadmap/phases/03-p2-platform-core.md#t2-08) may replace it later.

## Related

- [D409 Storage choices](d409-storage-choices.md): PostgreSQL for every company database.
- [D408 Performance targets and resource profiles](d408-performance-and-profiles.md): the targets of the queries.
- [D596 One data model, written in the specifications and enforced by the repositories](d596-one-data-model-enforced-by-the-repositories.md): the tables
  themselves.
- [BR-F25-04](../../02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md):
  production is read-only, with its personal data masked.
- [D388 Hosted edition: closed services around the open core](../vision/d388-hosted-edition-open-core.md): why the
  service has its own database code.
- [D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context](d589-logs-trace-every-entry-and-case.md)
  and [D591 Every identifier is typed with its opaque id, never held as plain text](d591-identifiers-are-typed-never-plain-text.md):
  the converted repositories keep both rules.
- [Storage](../../../technical/data/storage.md), the design page
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D592 The caller comes from a verified token, never from a header](d592-caller-from-a-verified-token-never-a-header.md) · ⬆️ [Up](README.md) ·
➡️ [D594 Every operation an entity supports has its route, and customer data can be deleted](d594-every-supported-operation-has-its-route.md)
