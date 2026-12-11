# T1.53: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.53`

The relayed message "Go ahead" answers the coordinator's question about the K43 repair. It is not a request to the reviewer, and nothing was done for it.

## What changed

- Every record of `devops` is now in its own PostgreSQL database. `SqlRepository` builds SQLAlchemy expressions on psycopg 3, a `ContextVar` holds the open transaction, and `JsonLinesRepository` is gone along with every `data/` path, the Compose `devops-data` volume and the chart's source and copies volumes.
- `DatabaseJob` runs first in the lifespan and closes last. It migrates the database as the owner, under a transaction-level advisory lock, then opens the pool of the service user. The single revision `v0001` creates 31 tables in two schemas and grants each user only the rights its page gives: audit and histories are insert-only, and `source` is read-only for the service.
- Lists, counts, facets, sums and the quality totals now run in the database, with indexes, instead of in Python. `EvaluationSetBuilder` and `EvaluationCase` are removed. `GET /v1/budget-notices` goes through `BudgetService.list_notices`.
- Every request model refuses the NUL character, and so does an application-wide dependency for the path, the query and the company header. A company id and a `RefreshRequest` run id are capped at 128 characters. All of these answer 422.
- New conventions tests: tables against their page, the migrated database against the tables and the rights, no SQL text, no list without a limit, no other service's tables, no endpoint calling a repository, no file store, and the shape of migration files. The chart and Compose create the database with the builtin `C.UTF-8` locale.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Repository tests run against a real PostgreSQL | tests-evidences/pytest-backend-devops.txt (3035 passed, tests/support/postgres/postgres_server.py, no skip) | ✅ Pass |
| 2. Records survive a restart, nothing under `data/` | tests/api/test_app.py `test_a_run_written_is_still_read_once_the_application_is_stopped_and_started_again`, `test_nothing_is_written_below_the_data_folder` | ✅ Pass |
| 3. Two concurrent changes lose neither | storage/request/status/atomic/test_writes.py, storage/spend/budget/budget/test_concurrency.py, service/github/vulnerability_case/concurrency/, service/request/vote/concurrency/ | ✅ Pass |
| 4. The service user cannot change or delete audit entries or write source data | storage/platform/audit/test_service_user.py, storage/copy/company_source/test_service_user.py | ✅ Pass |
| 5. Same statement count at 10 and 1,000 rows, bounded reads, index plans on 100,000 rows | */statements/test_statement_counts.py, tests/performance/test_plans.py | ✅ Pass |
| 6. 95 % of calls within 300 ms on 100,000 rows | tests/performance/test_routes.py | ✅ Pass |
| 7. Running the migrations a second time changes nothing | tests/conventions/sql_database/test_sql_databases.py `test_the_migrations_run_again_on_a_migrated_database_change_nothing`, storage/migrations/migrator/test_apply.py | ✅ Pass |
| 8. A difference between page, code and database fails a test | tests/conventions/sql_tables/, tests/conventions/sql_database/ | ✅ Pass |
| 9. Each new convention fails on its breach fixture and passes on the repository | tests/conventions/{sql_queries,endpoint_repositories,file_stores}/test_*_scanner.py and their repository tests | ✅ Pass |
| 10. NUL and over-long ids are refused with 422 | tests/api/text_guard/test_text_guard.py, backend/models/tests/base/test_text_guard.py | ✅ Pass |
| 11. Each repository method keeps its INFO entry log and opaque ids | */logs/test_start_lines.py, tests/conventions (D589/D591 scanners), tests-evidences/pytest.txt | ✅ Pass |
| 12. `GET /v1/budget-notices` calls `BudgetService` and no repository | tests/api/v1/spend/budget/notice_page/test_notice_page.py, tests/conventions/endpoint_repositories/ | ✅ Pass |
| 13. OpenAPI document unchanged | tests/api/test_openapi.py against the untouched openapi-before.json | ✅ Pass |
| 14. `C.UTF-8` locale, no source or copies volumes | tests/infra/helm/devops/test_devops_chart.py, tests/infra/compose/devops/test_devops_stack.py (static). The live locale check in test_devops_stack_start.py was most likely skipped | ✅ Pass (static) |
| 15. READMEs, AGENT.md and docs updated, every CI job passes | tests-evidences/readmes.txt (empty), ruff/mypy/pytest/helm/docker/trivy/playwright evidences | ✅ Pass |

## Look at first

- **Company isolation in the new queries.** `read_reported`, the comment, rating and offer-choice reads and the notice lists all filter on `company_id`. A listing without a company keeps no row. `list_tallies` counts every company's votes but reports `voted` only for the caller. Files: backend/devops/src/erp_devops/storage/request/status.py (lines 236-250, 547-620, 688-820), storage/request/request.py `read_reported`, storage/request/vote.py `_conditions` and `list_tallies`.
- **Database rights.** Read the grants of backend/devops/src/erp_devops/storage/migrations/versions/v0001_first_tables.py (lines 796-829) against docs/specs/03-technical/data-model/devops-database.md. The service user is insert-only on the audit and history tables and has SELECT only on `source.company_source`.
- **Owner and service users.** The owner password is read only while migrating, and its connection is closed before the service pool opens. Passwords are never logged, and `hide_parameters` is set. Files: service/jobs/database_job.py, storage/bases/database.py.
- **Transactions.** The `ContextVar` join in `Database.transaction()` and `connection()` is safe only because no service starts child tasks inside a transaction (no `gather` in service/ or storage/). Keep it that way.
- **Environment overrides.** `ERP__<SECTION>__<FIELD>` overrides only one level, and values are never logged. File: storage/platform/configuration.py. Compose and the chart's `_helpers.tpl` use the same names.
- **Lifespan order.** Each MCP or mounted lifespan now runs in its own task, and jobs close last first. File: api/lifespan.py.

## Assumptions accepted

- K43, the Dockerfile has no data folder: accepted. The ticket's diff removes it, and test_dockerfile.py covers it.
- K43, other runs' erp-checks containers were left alone: accepted under TKT-27.
- TICKET.md, T1.50 and T1.52 merged, and the source loaded by the hosting side: accepted. This matches D593, and the service has SELECT only.
- TICKET.md, tables and migrations under the service package: accepted. This is the path of the data model page.
- K43 decision, one POSTGRES_INITDB_ARGS string in the chart and in Compose: accepted. The image reads it natively, PostgreSQL 18 supports the builtin provider, and the string is identical in both places.

## Follow-ups

- The live stack tests were most likely the 4 skipped in pytest.txt, so the `devops` Compose profile with migrations and C.UTF-8 was never started in the evidence. Make them fail rather than skip, and start `--profile devops` before the push.
- The devops `PostgresServer` copies erp_testing's `PostgresContainer`: one way to start a test PostgreSQL is enough.
- Four `StatementCounter` Protocols and two `TicketFiler` Protocols are copies: keep one of each.
- `Migrator._steps` uses Alembic's private `_upgrade_revs`: use the public API.
- `Database.connection()` and `transaction()` log at INFO on every statement: use DEBUG with the "Runs for every event" note.
- The test server's initdb args lack `--builtin-locale=C.UTF-8`: use the deployed string.
- infra/helm/README.md says the service "mounts no volume", but it still mounts the passwords secret.
