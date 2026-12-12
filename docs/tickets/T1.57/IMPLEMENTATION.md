# T1.57: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- No JSON in any table, migration or text column, and the conventions test fails on a fixture ([D601](../../specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md), criterion 1).
- A free-form document with `[]`, `{}` and null survives `to_rows` then `to_model` (criterion 4).
- The same number of queries for 10 and for 1,000 documents (criterion 7, [performance](../../specs/05-non-functional/performance.md#measures)).
- Tables, engines and settings only in the library; the library imported only in `storage/` and the startup job (criteria 2 and 8).
- The OpenAPI document of `devops` unchanged and the rights of its database users unchanged (criteria 6 and 9).
- Every service runs locally from the one Compose file ([D595](../../specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md)).
- AGENT.md: one class per file, no kind suffix, no `Any` or JSON dictionary in public signatures ([`AGENT.md`](../../../AGENT.md)).

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | How a free-form document is stored | Typed value rows | A JSON or text column | More rows and an adapter to write |
| [D2](#d2) | Where the database settings live | One `conf/databases.yaml` in the library | Each service's `app.yaml` | A service's image must carry the file |
| [D3](#d3) | What a service names | A new `DatabaseChoice` (name, host) | `DatabaseConfig` itself | One more model, and a lossy convenience |
| [D4](#d4) | The first migration | Edited in place | A new revision after it | The history of `v0001` no longer matches an old install |
| [D5](#d5) | The outbox table | Written once, translated to each schema | One copy per service | A schema translation on every statement |
| [D6](#d6) | Reading a batch with its values | Two statements per batch | One query per event | Values joined in memory |
| [D7](#d7) | The library's import boundary | `storage/` and the startup job, with an empty `Database` alias | The service layer imports it | An empty subclass to retire later |
| [D8](#d8) | `importers.yaml` | Written by hand, checked by a test | Generated | The file can be edited to make an import legal |
| [D9](#d9) | The log level of the per-row column read | DEBUG in `column_values`, INFO once per batch in `add` | An INFO line per row | No per-row trace at INFO |

## <a id="d1"></a>D1: How a free-form document is stored

**Chosen:** one row per leaf, with a JSON Pointer path, a kind and one typed column · **Where:** [`columns/value.py:16`](../../../backend/shared/common-storage-lib/src/common_storage_lib/columns/value.py#L16), [`adapters/base/document.py:373`](../../../backend/shared/common-storage-lib/src/common_storage_lib/adapters/base/document.py#L373) · **Source:** PLAN.md, D601

| Option | For | Against |
| --- | --- | --- |
| ✅ Typed value rows | AGENT.md "Storage" and D601 forbid `JSON` and `JSONB`; CHECK constraints keep the kind and column consistent; the page and the tables can be compared | An adapter must escape paths, keep `[]`, `{}` and null, and rebuild from unordered rows |
| A JSON or text column | The five columns already existed and needed no adapter | Refused by D601 and by criterion 1, whose scanner fails on it |

**Trade-off:** more rows and code in [`document.py`](../../../backend/shared/common-storage-lib/src/common_storage_lib/adapters/base/document.py), for the rule that no JSON is stored.

**Revisit when:** D601 changes, or a measure shows the row count costs too much.

## <a id="d2"></a>D2: Where the database settings live

**Chosen:** `conf/databases.yaml` of the library, and `devops` names only its database · **Where:** [`backend/shared/common-storage-lib/conf/databases.yaml`](../../../backend/shared/common-storage-lib/conf/databases.yaml), [`settings.py:102`](../../../backend/shared/common-storage-lib/src/common_storage_lib/database/settings.py#L102) · **Source:** D601, PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ One file in the library | Settings declared once, as criterion 2 requires; Compose and Helm set only host and name | The path is found from the source tree, so an image must copy the file into the working folder (a follow-up) |
| Settings in each service's `app.yaml` | No file lookup | A setting declared outside the library, which criterion 2 refuses |

**Trade-off:** a fallback path that works from a checkout but not from a `--no-editable` install, accepted because the `devops` Dockerfile copies the file.

**Revisit when:** a second service opens a database: ship the file as package data.

## <a id="d3"></a>D3: What a service names

**Chosen:** a new `DatabaseChoice` model · **Where:** [`database_choice.py:16`](../../../backend/models/src/erp_models/configuration/platform/database_choice.py#L16) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ `DatabaseChoice` (name, host, `extra="forbid"`) | Refuses the other `ERP__DATABASE__*` variables, so Compose and Helm cannot drift from the file | A new model; `DevOpsConfig.validate_database` converts a `DatabaseConfig` and drops its port, users and pool (a follow-up) |
| Keep `DatabaseConfig` in `DevOpsConfig` | No new model | A second place where users and keys are set, against D601 |

**Trade-off:** the lossy conversion is a convenience for tests, left for the follow-up.

**Revisit when:** a service needs more than a name and a host from its environment.

## <a id="d4"></a>D4: The first migration

**Chosen:** `v0001_first_tables` edited in place, keeping its revision id · **Where:** [`v0001_first_tables.py`](../../../backend/shared/common-storage-lib/src/common_storage_lib/migrations/devops/versions/v0001_first_tables.py) · **Source:** PLAN.md, accepted by the reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ Edit in place | Criterion 1 forbids JSON in any migration; D601 says no installation runs these tables | An existing database built by the old revision would not match |
| A new revision that drops the JSON columns | Keeps the history of what ran | The old revision would still hold JSON, failing criterion 1 |

**Trade-off:** history is kept by id only, accepted because no installation runs these tables and no data is converted.

**Revisit when:** a real installation holds data in these tables.

## <a id="d5"></a>D5: The outbox table

**Chosen:** declared once in a placeholder schema and translated per service · **Where:** [`postgres_outbox.py:74`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L74), [`:155`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L155) · **Source:** PLAN.md, D601

| Option | For | Against |
| --- | --- | --- |
| ✅ One declaration, `schema_translate_map` | "The outbox in every schema" is written once; criterion 2 allows no table outside the library | Every statement and `add` carries the translation; two tables are created under the advisory lock |
| One table declaration per service | Plain statements | Repeats the table in each service, which D601 forbids |

**Trade-off:** a translation step on the engine for one declaration.

**Revisit when:** a service needs an outbox with another shape.

## <a id="d6"></a>D6: Reading a batch with its values

**Chosen:** pending events, then all their values with `IN` · **Where:** [`postgres_outbox.py:250`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L250), [`company_source.py:69`](../../../backend/devops/src/erp_devops/storage/copy/company_source.py#L69) · **Source:** criterion 7

| Option | For | Against |
| --- | --- | --- |
| ✅ Two statements per batch | The count does not grow with documents, tested in [`test_statement_counts.py`](../../../backend/devops/tests/storage/copy/copy/statements/test_statement_counts.py) | Values are grouped in memory by the adapter |
| One query per document | Simple loop | Fails criterion 7 |

**Trade-off:** memory for a fixed query count.

**Revisit when:** a batch is large enough that the `IN` list is a measured cost. No measurement was made in this ticket.

## <a id="d7"></a>D7: The library's import boundary

**Chosen:** the library only in `storage/` and `database_job.py`, with an empty `Database` subclass and a re-export of the database errors for old importers · **Where:** [`bases/database.py`](../../../backend/devops/src/erp_devops/storage/bases/database.py), [`database_job.py:41`](../../../backend/devops/src/erp_devops/service/jobs/database_job.py#L41) · **Source:** PLAN.md, D601

| Option | For | Against |
| --- | --- | --- |
| ✅ Alias kept | The many existing importers keep their paths; the service layer never imports the library | An empty class, flagged by the review as a follow-up |
| Update every importer now | No alias | A larger diff over files that criterion 10 wants changed only for paths, settings and JSON |

**Trade-off:** one empty class for a smaller diff.

**Revisit when:** the follow-up removing the alias is done.

## <a id="d8"></a>D8: `importers.yaml`

**Chosen:** written by hand, recomputed and checked by a test · **Where:** [`importers.yaml`](../../../backend/shared/common-storage-lib/importers.yaml), [`storage_import_scanner.py`](../../../tests/conventions/storage_imports/storage_import_scanner.py) · **Source:** PLAN.md

| Option | For | Against |
| --- | --- | --- |
| ✅ Hand-written and checked | No generator needed, and D601 names none | D601 says generated; the scanner trusts the list as an allow-list (a follow-up) |
| A generator script | Matches D601's wording | None is specified, and the CI does not yet use the file |

**Trade-off:** a list that a reviewer must read.

**Revisit when:** the CI selects tests from the file, or the cross-check follow-up is done.

## <a id="d9"></a>D9: The log level of the per-row column read

**Chosen:** `column_values` logs at DEBUG and both it and `_values` are marked `Runs for every event`; `add` logs one INFO line for the batch · **Where:** [`statements.py:45-92`](../../../backend/shared/common-storage-lib/src/common_storage_lib/database/statements.py#L45-L92), [`statements.py:155`](../../../backend/shared/common-storage-lib/src/common_storage_lib/database/statements.py#L155) · **Source:** review (blocking finding of round 1)

| Option | For | Against |
| --- | --- | --- |
| ✅ DEBUG per row, INFO per batch | AGENT.md "Logging" lets code that runs for every event log at DEBUG, with its outcome logged by the caller; a masked copy of 1,000 value rows writes no INFO line per row; tested by [`test_column_values.py`](../../../backend/shared/common-storage-lib/tests/database/statements/test_column_values.py) with 1 and 25 rows | A single row's column read is visible only when DEBUG is on |
| An INFO line per row | Every step is traced at INFO | It was the first version: 1,000 value rows wrote 1,000 INFO lines, which the review refused |

**Trade-off:** `_values` has no log line of its own, since `column_values`, which it calls, keeps the DEBUG line. The test counts only the `Statements` logger, which is the scope of the finding.

**Revisit when:** an INFO trace of each row is needed to diagnose a copy, or the sample tables gain a column with a client-side default (see the follow-up on `test_column_values.py`).

## 📝 Assumptions behind the choices

- The first migration keeps its revision history and is edited in place: supports [D4](#d4).
- The acceptance criteria cite D601, D596, D598 and D595: supports [D1](#d1) and [D2](#d2).
- The rights of the database users are compared through the page: supports [D2](#d2).
- T1.57 starts once T1.53 and T1.54 are merged: supports [D7](#d7).
- Leaving out `_values`'s own DEBUG line, and counting only the `Statements` logger in the test: supports [D9](#d9).
