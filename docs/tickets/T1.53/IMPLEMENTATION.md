# T1.53: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- Data is in PostgreSQL, never in a file, with SQLAlchemy and Alembic, and what is append-only stays so, enforced by the database ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- The page of the database, the SQLAlchemy tables and the migrated database must agree, and a test fails when they do not ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md), [the DevOps database](../../specs/03-technical/data-model/devops-database.md)).
- 95 % of the calls within 300 ms on 100,000 rows, and lists paged on the server ([D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)).
- Repositories keep their INFO entry log and opaque ids ([D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
- An endpoint reaches the data through a service ([D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md)), and the OpenAPI document does not change (acceptance criterion 13 of [TICKET.md](TICKET.md)).
- The database is created with the builtin `C.UTF-8` locale in the chart and Compose ([the data model's rules](../../specs/03-technical/data-model/README.md#rules)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How the locale reaches the new database | One `POSTGRES_INITDB_ARGS` string in the chart and Compose | Separate env per option, or an initdb script | A string to keep identical in two files, pinned by tests |
| [D2](#d2) | Who migrates and when | The service migrates at startup as owner, under an advisory lock, then opens the service pool | Not recorded in the plan or the review | Not known, open point |
| [D3](#d3) | Where the `ContextVar` transaction lives | Open connection in a `ContextVar` of `Database` | Not recorded in the plan or the review | Safe only without child tasks inside a transaction |

## <a id="d1"></a>D1: How the locale reaches the new database

**Chosen:** one `POSTGRES_INITDB_ARGS` env string · **Where:** [`database-statefulset.yaml:46`](../../../infra/helm/charts/devops/templates/database-statefulset.yaml#L46), [`compose.yaml:94`](../../../infra/compose/compose.yaml#L94) · **Source:** K43

| Option | For | Against |
| --- | --- | --- |
| ✅ One `POSTGRES_INITDB_ARGS` string | The image entrypoint reads it natively, so it is the simplest, and it is identical in both places. The builtin provider exists since PostgreSQL 17, and the same image starts with these arguments in the 3,035 PostgreSQL-backed tests. | The string is copied in two files, so static tests pin it in both. |
| Separate env per option | Named by the worker as an alternative. | No reason against it was recorded beyond the simplicity of the string. |
| An initdb script in the create-users ConfigMap | Named by the worker as an alternative. | Adds a script to maintain where the entrypoint already does the work. |

**Trade-off:** the string is duplicated between the chart and Compose, in return for no script and no custom wiring.

**Revisit when:** the chart and Compose share one source of values, or a second option is needed. A database created before this change must be created again to get the locale.

## <a id="d2"></a>D2: Who migrates and when

**Chosen:** [`DatabaseJob`](../../../backend/devops/src/erp_devops/service/jobs/database_job.py#L17) migrates as the owner at startup, then opens the service pool · **Where:** [`database_job.py:78`](../../../backend/devops/src/erp_devops/service/jobs/database_job.py#L78), [`migrator.py:111`](../../../backend/devops/src/erp_devops/storage/migrations/migrator.py#L111) · **Source:** PLAN.md, read from the diff

| Option | For | Against |
| --- | --- | --- |
| ✅ Migrate in the lifespan, under a transaction-level advisory lock | TICKET.md asks for migrations applied once from the code at startup, and the lock makes a second replica wait. The owner connection is closed before the service pool opens, so the service never holds the owner password open. | Startup waits for the migration. |
| Another way to migrate | No alternative was named by a worker, the plan or the review. | Open point: the reason for rejecting a separate migration step is not recorded. |

**Trade-off:** startup time for a database that is always at the revision the code expects.

**Revisit when:** more than one service shares a database, or a migration becomes long.

## <a id="d3"></a>D3: Where the open transaction lives

**Chosen:** a `ContextVar` of the instance · **Where:** [`database.py:59`](../../../backend/devops/src/erp_devops/storage/bases/database.py#L59), [`database.py:155`](../../../backend/devops/src/erp_devops/storage/bases/database.py#L155) · **Source:** read from the diff, flagged by the review

| Option | For | Against |
| --- | --- | --- |
| ✅ `ContextVar` join | Repositories written together share one transaction with no connection argument in their public methods, and two tasks never share a connection. | The review notes it is safe only because no service starts child tasks inside a transaction (no `gather` in `service/` or `storage/`). |
| Passing a connection to each method | Not named by a worker or the review. | Open point: not recorded. |

**Trade-off:** an implicit rule (no child tasks in a transaction) for clean public signatures.

**Revisit when:** a service needs `gather` inside a transaction.

## 📝 Assumptions behind the choices

- K43 decision, one `POSTGRES_INITDB_ARGS` string: the `postgres:18-alpine` entrypoint reads it natively and static tests pin it in both files. Supports [D1](#d1).
- TICKET.md, the source data is loaded by the hosting side and the service has SELECT only: supports [D2](#d2), whose owner and service users are separate.
- TICKET.md, tables and migrations under the service package: supports [D2](#d2).
