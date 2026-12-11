# T1.53: The DevOps service's data in PostgreSQL, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [the DevOps database](../../specs/03-technical/data-model/devops-database.md)
- [the data model](../../specs/03-technical/data-model/README.md#how-the-repositories-are-held-to-it)
- [D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)
- [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)
- [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)
- [D594](../../specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md)
- [the data model's rules](../../specs/03-technical/data-model/README.md#rules)
- [the conventions page](../../technical/architecture/conventions.md)
- [the storage page](../../technical/data/storage.md)
- [📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [📜 D409](../../specs/06-decisions/technical/d409-storage-choices.md)
- [🏗️ Storage](../../technical/data/storage.md#today)
- [🏗️ The service and repository layers](../../technical/architecture/service-and-repository-layers.md)
- [⏱️ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.53 moves every store of backend/devops from files to PostgreSQL. Wave 1 writes all the tests against pinned interfaces. The code then follows its dependencies: configuration and query models, the database foundation, the tables, the migration, one task per repository, the services, the API, then the chart and Compose, and the documents. The relayed message 'Plan T1.53 and T1.54 in parallel' was addressed to the coordinator: this plan covers T1.53 only, and shares no file with backend/shared/outbox or backend/shared/metering.

Between the configuration task (K15) and the API task (K42) the service does not start as a whole. Each task is judged on its own tests, and K42 on the whole package.

## Assumptions

- The relayed request ("Plan T1.53 and T1.54 in parallel") asks for planning; the ticket states only what the roadmap row and the specifications state.
- The roadmap row names no business rule or use case, so the criteria cite the decisions and pages that settle the ticket (D593, D596, D594, D589, D591, D408).
- "One task each" for the repositories is a rule for the plan, not for the criteria.
- T1.50 and T1.52 are taken as merged, as the row states; the D593 packages are taken as added by T1.50.
- The source data is loaded by the hosting side with the loader user, per D593's assumptions; the service has no route to write it.
- storage/tables/ and storage/migrations/ are the paths given by the data model page, under the service package.
- The anchor #how-the-repositories-are-held-to-it and #today were read from page headings, not verified by check_ticket.py.
- T1.50 and T1.52 are merged before the run starts. T1.50 still holds many of these files, so T1.53 cannot run beside it. This plan was made on T1.50's uncommitted result in the main checkout.
- T1.54 runs beside this ticket. It leaves docs/technical/data/storage.md to T1.53, or changes it after. The scanner of the file stores reads the services only, not backend/shared, which T1.54 converts.
- To confirm by the person: the total and the facets of the unfiltered list of requests read every row, and the page gives no index on the kind. The plan checks them by one statement and by the 300 ms, not by the use of an index. Every other list, count and sum must use one, but for the vulnerability cases, whose page says their lists need none.
- The public methods of the repositories are kept, but for those that returned a list without a limit: list_latest is replaced by narrower queries, list_notices and the lists of votes, runs, copy reads and cases take a page or a parent. New methods follow the names <operation>_<record>.
- A list that returns the rows of one parent, of the keys given or of a group says so in a Notes line that the scanner reads, as the silent functions do today. No specification gives the way to tell them apart.
- Alembic needs names at module level in its revisions, so the conventions accept them in storage/migrations/versions/ only. The migrations run from the code, without env.py or an ini file.
- The tables of a ticket none of whose tables is in the code are left out of the comparison with the page, so devops.triage waits for T1.55 without a list of exceptions.
- The SQL of each rule of the page is pinned in the plan, since the page gives the rules in words.
- The version table of Alembic is devops.alembic_version. It is not on the page, and the tests leave it out.
- devops reads ERP__<SECTION>__<FIELD> from the environment with its own code: the chart and Compose already set them, and the closed service may not link erp_config.
- The quality figures are computed in the database, so EvaluationSetBuilder and EvaluationCase are removed. IntakeRecordQuery is replaced by ListingQuery.
- Nothing is imported from the old files, as D593 says. A database created before this change must be created again to get the locale C.UTF-8.
- The tests start the pinned PostgreSQL 18 image with docker, because uuidv7() does not exist in older servers. They run the same way locally and in the CI: without docker they fail, and are never skipped.
- The database not answering gives the 500 of today's error handler, since the OpenAPI document may not change.
- Between K15 and K42 the devops service does not start as a whole, and type errors in files of later tasks are expected.
- Compose changes with the chart and the Dockerfile, in K43, with its tests in tests/infra/compose/devops.
- The relayed user request also names T1.54, which has its own planner. Nothing was planned for it here.
- The convention tests start PostgreSQL with PostgresContainer of erp_testing, which T1.54 writes in its first wave. Both tickets may run at once, K17 starts once T1.54's K01 is integrated, and T1.54 is merged first.
- The connection to the database is not encrypted: no specification asks for it, and the chart of T1.52 lets only the pods of the DevOps service reach the database.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 8 of 14 |
| 2 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | 4 of 4 |
| 3 | [K19](#k19), [K20](#k20), [K21](#k21) | 3 of 3 |
| 4 | [K22](#k22), [K23](#k23), [K24](#k24) | 3 of 3 |
| 5 | [K25](#k25) | 1 of 1 |
| 6 | [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34) | 8 of 9 |
| 7 | [K35](#k35), [K36](#k36), [K38](#k38), [K39](#k39), [K40](#k40), [K41](#k41) | 6 of 6 |
| 8 | [K37](#k37) | 1 of 1 |
| 9 | [K42](#k42) | 1 of 1 |
| 10 | [K43](#k43), [K45](#k45), [K47](#k47) | 3 of 3 |
| 11 | [K44](#k44), [K46](#k46) | 2 of 2 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the database foundation, and the PostgreSQL fixtures of devops | 🧪 test-writer | none | [K19](#k19), [K25](#k25) |
| 1 | [K02](#k02) Tests of the database configuration and of the query models | 🧪 test-writer | none | [K15](#k15), [K16](#k16) |
| 1 | [K03](#k03) Tests of the NUL character and of the 128 characters | 🧪 test-writer | none | [K20](#k20) |
| 1 | [K04](#k04) Tests of the scanners that hold the tables, the database and the rights to the page | 🧪 test-writer | none | [K17](#k17), [K22](#k22), [K23](#k23), [K24](#k24) |
| 1 | [K05](#k05) Tests of the scanners of the queries, the endpoints and the file stores | 🧪 test-writer | none | [K18](#k18) |
| 1 | [K06](#k06) Tests of the request repository and of the request, USER ticket and USER feature services | 🧪 test-writer | none | [K26](#k26), [K35](#k35) |
| 1 | [K07](#k07) Tests of the status and vote repositories and services | 🧪 test-writer | none | [K27](#k27), [K28](#k28), [K36](#k36), [K37](#k37) |
| 1 | [K08](#k08) Tests of the agent and audit repositories and services | 🧪 test-writer | none | [K29](#k29), [K30](#k30), [K38](#k38) |
| 1 | [K09](#k09) Tests of the budget repository and of the budget, cost and quality services | 🧪 test-writer | none | [K29](#k29), [K31](#k31), [K39](#k39) |
| 1 | [K10](#k10) Tests of the vulnerability case repository, service and job | 🧪 test-writer | none | [K32](#k32), [K40](#k40) |
| 1 | [K11](#k11) Tests of the masked copy and company source repositories, the copy service and its job | 🧪 test-writer | none | [K33](#k33), [K34](#k34), [K41](#k41) |
| 1 | [K12](#k12) Tests of the API on PostgreSQL, the configuration and the environment overrides | 🧪 test-writer | none | [K21](#k21), [K42](#k42) |
| 1 | [K13](#k13) Tests of the plans and the answer times on 100,000 rows | 🧪 test-writer | none | [K42](#k42) |
| 1 | [K14](#k14) Tests of the locale and of the removed volumes in the chart, Compose and the image | 🧪 test-writer | none | [K43](#k43) |
| 2 | [K15](#k15) The database section, and the file paths out of the configuration models | 🐍 implementer | [K02](#k02) | [K19](#k19), [K21](#k21) |
| 2 | [K16](#k16) The models of the queries, the counts and the totals | 🐍 implementer | [K02](#k02) | [K20](#k20), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K32](#k32) |
| 2 | [K17](#k17) The scanners of the tables, the migrated database and the rights | 🐍 implementer | [K04](#k04) | [K25](#k25), [K42](#k42) |
| 2 | [K18](#k18) The scanners of the queries, the endpoints and the file stores | 🐍 implementer | [K05](#k05) | [K42](#k42) |
| 3 | [K19](#k19) The database, the base of the SQL repositories and the storage errors | 🐍 implementer | [K01](#k01), [K15](#k15) | [K22](#k22), [K23](#k23), [K24](#k24) |
| 3 | [K20](#k20) The models refuse the NUL character and the ids that are too long | 🐍 implementer | [K03](#k03), [K16](#k16) | [K35](#k35), [K39](#k39), [K42](#k42) |
| 3 | [K21](#k21) The environment overrides and the configuration file of devops | 🐍 implementer | [K12](#k12), [K15](#k15) | [K42](#k42) |
| 4 | [K22](#k22) The tables of the requests | 🐍 implementer | [K04](#k04), [K19](#k19) | [K25](#k25) |
| 4 | [K23](#k23) The tables of the agents, the audit, the budgets and the vulnerability cases | 🐍 implementer | [K04](#k04), [K19](#k19) | [K25](#k25) |
| 4 | [K24](#k24) The tables of the masked copies and of the source data | 🐍 implementer | [K04](#k04), [K19](#k19) | [K25](#k25) |
| 5 | [K25](#k25) The migrations, and the job that migrates and opens the database | 🐍 implementer | [K01](#k01), [K17](#k17), [K22](#k22), [K23](#k23), [K24](#k24) | [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34) |
| 6 | [K26](#k26) The request repository in PostgreSQL | 🐍 implementer | [K06](#k06), [K16](#k16), [K25](#k25) | [K35](#k35), [K36](#k36) |
| 6 | [K27](#k27) The request status repository in PostgreSQL | 🐍 implementer | [K07](#k07), [K16](#k16), [K25](#k25) | [K36](#k36) |
| 6 | [K28](#k28) The vote repository in PostgreSQL | 🐍 implementer | [K07](#k07), [K16](#k16), [K25](#k25) | [K36](#k36), [K37](#k37) |
| 6 | [K29](#k29) The agent run and right repository in PostgreSQL | 🐍 implementer | [K08](#k08), [K09](#k09), [K16](#k16), [K25](#k25) | [K38](#k38), [K39](#k39) |
| 6 | [K30](#k30) The audit repository in PostgreSQL | 🐍 implementer | [K08](#k08), [K25](#k25) | [K38](#k38) |
| 6 | [K31](#k31) The budget repository in PostgreSQL | 🐍 implementer | [K09](#k09), [K25](#k25) | [K39](#k39) |
| 6 | [K32](#k32) The vulnerability case repository in PostgreSQL | 🐍 implementer | [K10](#k10), [K16](#k16), [K25](#k25) | [K40](#k40) |
| 6 | [K33](#k33) The masked copy repository in PostgreSQL | 🐍 implementer | [K11](#k11), [K25](#k25) | [K41](#k41) |
| 6 | [K34](#k34) The company source repository in PostgreSQL | 🐍 implementer | [K11](#k11), [K25](#k25) | [K41](#k41) |
| 7 | [K35](#k35) The request, USER ticket and USER feature services ask the database | 🐍 implementer | [K06](#k06), [K20](#k20), [K26](#k26) | [K42](#k42) |
| 7 | [K36](#k36) The request status service asks the database | 🐍 implementer | [K07](#k07), [K26](#k26), [K27](#k27), [K28](#k28) | [K37](#k37), [K42](#k42) |
| 7 | [K38](#k38) The agent and audit services ask the database | 🐍 implementer | [K08](#k08), [K29](#k29), [K30](#k30) | [K42](#k42) |
| 7 | [K39](#k39) The cost, budget and quality services ask the database | 🐍 implementer | [K09](#k09), [K20](#k20), [K29](#k29), [K31](#k31) | [K42](#k42) |
| 7 | [K40](#k40) The vulnerability case service asks the database | 🐍 implementer | [K10](#k10), [K32](#k32) | [K42](#k42) |
| 7 | [K41](#k41) The copy service and its job on PostgreSQL | 🐍 implementer | [K11](#k11), [K33](#k33), [K34](#k34) | [K42](#k42) |
| 8 | [K37](#k37) The vote service asks the database | 🐍 implementer | [K07](#k07), [K28](#k28), [K36](#k36) | [K42](#k42) |
| 9 | [K42](#k42) The application on PostgreSQL, the refused texts and the end of the JSON lines | 🐍 implementer | [K12](#k12), [K13](#k13), [K17](#k17), [K18](#k18), [K20](#k20), [K21](#k21), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39), [K40](#k40), [K41](#k41) | [K43](#k43), [K45](#k45), [K47](#k47) |
| 10 | [K43](#k43) The locale and the removed volumes in the chart, Compose and the image | 🐍 implementer | [K14](#k14), [K42](#k42) | [K44](#k44), [K46](#k46) |
| 10 | [K45](#k45) README and graph of backend/models | 📝 doc-writer | [K42](#k42) | none |
| 10 | [K47](#k47) AGENT.md and the design pages | 📝 doc-writer | [K42](#k42) | none |
| 11 | [K44](#k44) README and graph of backend/devops | 📝 doc-writer | [K43](#k43) | none |
| 11 | [K46](#k46) READMEs and graphs of the chart and of Compose | 📝 doc-writer | [K43](#k43) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the database foundation, and the PostgreSQL fixtures of devops"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the database configuration and of the query models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the NUL character and of the 128 characters"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the scanners that hold the tables, the database and the rights to the page"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the scanners of the queries, the endpoints and the file stores"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the request repository and of the request, USER ticket and USER feature services"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of the status and vote repositories and services"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of the agent and audit repositories and services"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests of the budget repository and of the budget, cost and quality services"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests of the vulnerability case repository, service and job"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests of the masked copy and company source repositories, the copy service and its job"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests of the API on PostgreSQL, the configuration and the environment overrides"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Tests of the plans and the answer times on 100,000 rows"]:::test_writer
    K14["K14 · 🧪 test-writer<br/>Tests of the locale and of the removed volumes in the chart, Compose and the image"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K15["K15 · 🐍 implementer<br/>The database section, and the file paths out of the configuration models"]:::implementer
    K16["K16 · 🐍 implementer<br/>The models of the queries, the counts and the totals"]:::implementer
    K17["K17 · 🐍 implementer<br/>The scanners of the tables, the migrated database and the rights"]:::implementer
    K18["K18 · 🐍 implementer<br/>The scanners of the queries, the endpoints and the file stores"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K19["K19 · 🐍 implementer<br/>The database, the base of the SQL repositories and the storage errors"]:::implementer
    K20["K20 · 🐍 implementer<br/>The models refuse the NUL character and the ids that are too long"]:::implementer
    K21["K21 · 🐍 implementer<br/>The environment overrides and the configuration file of devops"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K22["K22 · 🐍 implementer<br/>The tables of the requests"]:::implementer
    K23["K23 · 🐍 implementer<br/>The tables of the agents, the audit, the budgets and the vulnerability cases"]:::implementer
    K24["K24 · 🐍 implementer<br/>The tables of the masked copies and of the source data"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K25["K25 · 🐍 implementer<br/>The migrations, and the job that migrates and opens the database"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K26["K26 · 🐍 implementer<br/>The request repository in PostgreSQL"]:::implementer
    K27["K27 · 🐍 implementer<br/>The request status repository in PostgreSQL"]:::implementer
    K28["K28 · 🐍 implementer<br/>The vote repository in PostgreSQL"]:::implementer
    K29["K29 · 🐍 implementer<br/>The agent run and right repository in PostgreSQL"]:::implementer
    K30["K30 · 🐍 implementer<br/>The audit repository in PostgreSQL"]:::implementer
    K31["K31 · 🐍 implementer<br/>The budget repository in PostgreSQL"]:::implementer
    K32["K32 · 🐍 implementer<br/>The vulnerability case repository in PostgreSQL"]:::implementer
    K33["K33 · 🐍 implementer<br/>The masked copy repository in PostgreSQL"]:::implementer
    K34["K34 · 🐍 implementer<br/>The company source repository in PostgreSQL"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K35["K35 · 🐍 implementer<br/>The request, USER ticket and USER feature services ask the database"]:::implementer
    K36["K36 · 🐍 implementer<br/>The request status service asks the database"]:::implementer
    K38["K38 · 🐍 implementer<br/>The agent and audit services ask the database"]:::implementer
    K39["K39 · 🐍 implementer<br/>The cost, budget and quality services ask the database"]:::implementer
    K40["K40 · 🐍 implementer<br/>The vulnerability case service asks the database"]:::implementer
    K41["K41 · 🐍 implementer<br/>The copy service and its job on PostgreSQL"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K37["K37 · 🐍 implementer<br/>The vote service asks the database"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K42["K42 · 🐍 implementer<br/>The application on PostgreSQL, the refused texts and the end of the JSON lines"]:::implementer
  end
  subgraph W10["Wave 10"]
    direction TB
    K43["K43 · 🐍 implementer<br/>The locale and the removed volumes in the chart, Compose and the image"]:::implementer
    K45["K45 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
    K47["K47 · 📝 doc-writer<br/>AGENT.md and the design pages"]:::doc_writer
  end
  subgraph W11["Wave 11"]
    direction TB
    K44["K44 · 📝 doc-writer<br/>README and graph of backend/devops"]:::doc_writer
    K46["K46 · 📝 doc-writer<br/>READMEs and graphs of the chart and of Compose"]:::doc_writer
  end
  K02 --> K15
  K02 --> K16
  K04 --> K17
  K05 --> K18
  K01 --> K19
  K15 --> K19
  K03 --> K20
  K16 --> K20
  K12 --> K21
  K15 --> K21
  K04 --> K22
  K19 --> K22
  K04 --> K23
  K19 --> K23
  K04 --> K24
  K19 --> K24
  K01 --> K25
  K17 --> K25
  K22 --> K25
  K23 --> K25
  K24 --> K25
  K06 --> K26
  K16 --> K26
  K25 --> K26
  K07 --> K27
  K16 --> K27
  K25 --> K27
  K07 --> K28
  K16 --> K28
  K25 --> K28
  K08 --> K29
  K09 --> K29
  K16 --> K29
  K25 --> K29
  K08 --> K30
  K25 --> K30
  K09 --> K31
  K25 --> K31
  K10 --> K32
  K16 --> K32
  K25 --> K32
  K11 --> K33
  K25 --> K33
  K11 --> K34
  K25 --> K34
  K06 --> K35
  K20 --> K35
  K26 --> K35
  K07 --> K36
  K26 --> K36
  K27 --> K36
  K28 --> K36
  K08 --> K38
  K29 --> K38
  K30 --> K38
  K09 --> K39
  K20 --> K39
  K29 --> K39
  K31 --> K39
  K10 --> K40
  K32 --> K40
  K11 --> K41
  K33 --> K41
  K34 --> K41
  K07 --> K37
  K28 --> K37
  K36 --> K37
  K12 --> K42
  K13 --> K42
  K17 --> K42
  K18 --> K42
  K20 --> K42
  K21 --> K42
  K35 --> K42
  K36 --> K42
  K37 --> K42
  K38 --> K42
  K39 --> K42
  K40 --> K42
  K41 --> K42
  K14 --> K43
  K42 --> K43
  K42 --> K45
  K42 --> K47
  K43 --> K44
  K43 --> K46
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the database foundation, and the PostgreSQL fixtures of devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/conftest.py`
- `backend/devops/tests/support/postgres/**`
- `backend/devops/tests/support/json_lines/**`
- `backend/devops/tests/storage/bases/**`
- `backend/devops/tests/storage/migrations/**`
- `backend/devops/tests/service/jobs/test_database_job.py`
- `backend/devops/tests/service/factories/test_database_job.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/bases backend/devops/tests/storage/migrations` fails only on the modules of the interface not written yet.

**Brief:**

Write the PostgreSQL test support that every other devops test uses, and the tests of the database foundation.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

- Support: start the PostgreSQL 18 image that infra/compose/compose.yaml pins, with docker, on a free local port, data in tmpfs, locale C.UTF-8, once per pytest worker, with --memory 512m, shared_buffers at 32MB and fsync off, so that several agents can test at once on one laptop. Create the owner, service and loader users, migrate one template database, and give each test its own copy of it. Remove the container whatever happens. Without docker, fail with a clear message, locally as in the CI: never skip.
- devops is closed: never import or copy erp_testing (backend/devops/tests/boundary/agpl_boundary_scanner.py refuses 20 equal lines).
- Convert the fixtures copies and sources of the conftest to the database (the three JSON files of the fixtures folder are loaded with the loader user). Remove source_dir, copies_dir and audit_path.
- Delete the tests and the support of JsonLinesRepository.
- The password files of the tests end with a line break, as those of infra/compose/README.md do: the service must connect all the same.
- Test: open, close twice, use before open, unreachable server, commit, rollback, nested transactions that join, two tasks that do not share a connection, migrations applied twice that change nothing, two migrations at once, and a job whose close is safe after a failed initialize.

Interface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)
- engine: Optional[AsyncEngine], None until open and after close
- async open() -> None: pool with the service user; async close() -> None: safe twice
- async migrate() -> List[str]: not here, see DatabaseJob
- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task
- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own
erp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).
erp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).
erp_devops.storage.tables.base.TableBase(DeclarativeBase).
erp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.
erp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.
erp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.
erp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.
New storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).
Fixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database (open, migrated, empty), statements (count: int, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature) adds a ticket and its submission with the owner user), copies, sources.

### <a id="k02"></a>K02: Tests of the database configuration and of the query models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/configuration/platform/**`
- `backend/models/tests/configuration/copy/test_copies.py`
- `backend/models/tests/configuration/request/test_intake.py`
- `backend/models/tests/configuration/request/test_status.py`
- `backend/models/tests/configuration/github/test_vulnerability_case.py`
- `backend/models/tests/paging/test_listing_query.py`
- `backend/models/tests/paging/test_listing_counts.py`
- `backend/models/tests/records/agent/test_quality_totals.py`
- `backend/models/tests/records/request/vote/test_tally.py`
- `backend/models/tests/records/request/intake/test_filing.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/configuration backend/models/tests/paging` fails only on the models of the interface not written yet.

**Brief:**

Write the six model tests of AGENT.md (Tests) for each new model, and convert the configuration tests: the file paths leave the sections, StoreConfig and its test go, DevOpsConfig has a database section, and a removed key is refused as unknown.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md. The keys of the section are the ones infra/compose/compose.yaml sets as ERP__DATABASE__&lt;FIELD>.

Interface (the tests and the code meet on it): erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid&lt;Field>.
DevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.
Removed fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.
erp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid&lt;Field>.
erp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid&lt;Field>.
erp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.
erp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.
erp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.
The last three have the exceptions SEInvalid&lt;Model>Exception and SE&lt;Model>Invalid&lt;Field>.

### <a id="k03"></a>K03: Tests of the NUL character and of the 128 characters

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/base/**`
- `backend/models/tests/ids/test_company_id.py`
- `backend/models/tests/schema/requests/copy/test_refresh.py`
- `backend/models/tests/layout/test_stored_text.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/models/tests/base backend/models/tests/layout/test_stored_text.py` fails only on the modules of the interface not written yet.

**Brief:**

Test that the models refuse what a column cannot hold.

Specifications: the rules of docs/specs/03-technical/data-model/README.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.

- A NUL in a text, in a nested list, in a key or a value of a nested mapping is refused, and the same input without it passes.
- test_stored_text.py walks erp_models.records and erp_models.schema.requests, and fails on a Pydantic model that is neither an ErpModel nor a RootModel that calls the guard.
- A company id and the run id of RefreshRequest of 128 characters pass, and of 129 are refused.
- backend/models/tests/base is at four files: add one only.

Interface (the tests and the code meet on it): erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.
erp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.
erp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.
erp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.
erp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.

### <a id="k04"></a>K04: Tests of the scanners that hold the tables, the database and the rights to the page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17), [K22](#k22), [K23](#k23), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `tests/conventions/sql_tables/test_sql_table_scanner.py`
- `tests/conventions/sql_tables/test_sql_tables.py`
- `tests/conventions/sql_database/test_sql_database_scanner.py`
- `tests/conventions/sql_database/test_sql_databases.py`
- `tests/conventions/sql_database/conftest.py`
- `tests/conventions/migration_files/test_migration_files.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/sql_tables tests/conventions/sql_database tests/conventions/migration_files` fails only on the modules of the interface not written yet.

**Brief:**

Write, for each scanner, the tests on fixtures of each breach with their clean twin, and the test that runs it on the repository.

Specifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/README.md, docs/specs/03-technical/data-model/devops-database.md, docs/technical/architecture/conventions.md.

- Breaches of the tables: a missing or extra table or column, another type, another emptiness, default or check, another key, foreign key or index (columns, order, condition, uniqueness).
- Breaches of the database: a migration that forgets a column, a check or an index, a right too many or too few, the loader in the schema devops, the service writing in the schema source.
- migration_files: the module-level names of an Alembic revision are accepted in storage/migrations/versions only.
- Use tests/conventions/kebab_case as the shape to follow.

Interface (the tests and the code meet on it): tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below &lt;package>.storage.tables is imported, from &lt;package>.storage.tables.base.TableBase.
tests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.
tests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).
tests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].
The migrations are run with &lt;package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].
One CheckConstraint per column, named &lt;table>_&lt;column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:
- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x
- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'
- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) &lt;= 5242880
- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'
- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'
- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL
- set with `x`: (c IS NULL) = (x IS NULL)
- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.

### <a id="k05"></a>K05: Tests of the scanners of the queries, the endpoints and the file stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `tests/conventions/sql_queries/test_sql_query_scanner.py`
- `tests/conventions/sql_queries/test_sql_queries.py`
- `tests/conventions/endpoint_repositories/test_endpoint_repository_scanner.py`
- `tests/conventions/endpoint_repositories/test_endpoint_repositories.py`
- `tests/conventions/file_stores/test_file_store_scanner.py`
- `tests/conventions/file_stores/test_file_stores.py`

**Done when:** `uv run --all-packages pytest --collect-only -q tests/conventions/sql_queries tests/conventions/endpoint_repositories tests/conventions/file_stores` fails only on the modules of the interface not written yet.

**Brief:**

Write, for each scanner, the tests on fixtures of each breach with their clean twin, and the test that runs it on the repository.

Specifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.

- Endpoints: a direct call, a call through a service's attribute, through a local variable, and an import of storage. A call of the service itself passes.
- File stores: writing JSON, JSON lines or SQLite in storage/ or service/. Reading conf/, the secrets and writing the logs pass.

Interface (the tests and the code meet on it): Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '&lt;path>:&lt;line> &lt;reason>' texts, [] when clean.
tests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).
lists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: &lt;parent>.', '- Rows of the keys given: &lt;keys>.' (both need a where()), '- Aggregated rows: &lt;group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.
tests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().
tests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).

### <a id="k06"></a>K06: Tests of the request repository and of the request, USER ticket and USER feature services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K26](#k26), [K35](#k35) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/request/**`
- `backend/devops/tests/service/request/request/**`
- `backend/devops/tests/service/github/user/**`
- `backend/models/tests/records/request/intake/test_query.py`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/request/request backend/devops/tests/service/request/request backend/devops/tests/service/github/user` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from folders to PostgreSQL, keep what they assert on behaviour, logs and ids, drop what is about files, and delete the test of IntakeRecordQuery, which ListingQuery replaces.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Add: a record read by a second Database after the first closed; two updates at once that lose no step; the same number of statements for 10 and 1,000 rows for each list and count; a page that returns only its rows; the images never read by a list.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:
- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored
- read(key) -> Optional[IntakeRecord], with its screenshot
- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id
- delete: unsupported
- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)
- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows
- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company
- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id
- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report
- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature
- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket
erp_devops.storage.request.exceptions is unchanged for this repository.
Services, database: Database added after the configurations, the repositories still optional after it:
- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)
- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)
- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)
Their public methods, pages, cursors and facets are unchanged.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.

### <a id="k07"></a>K07: Tests of the status and vote repositories and services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K27](#k27), [K28](#k28), [K36](#k36), [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/status/**`
- `backend/devops/tests/storage/request/vote/**`
- `backend/devops/tests/service/request/status/**`
- `backend/devops/tests/service/request/vote/**`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/request/status backend/devops/tests/storage/request/vote backend/devops/tests/service/request/status backend/devops/tests/service/request/vote` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from files to PostgreSQL, keep what they assert on behaviour, logs and ids, and drop what is about files.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Add: the current status and its history written together or not at all; two changes of status at once, both applied or the second refused by the transitions; two votes of one company at once that count once; a second offer choice refused; a status change whose notices fail leaves nothing behind; the same number of statements for 10 and 1,000 rows for each list, count and notification.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
Database.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.
erp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:
- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row
- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked
- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported
- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after
- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int
- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts
- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer
- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)
- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)
list_latest is removed.
erp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:
- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row
- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int
- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]
- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int
Services: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None), RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.
RequestRepository gives read_reported(request, company) -> Optional[IntakeRecord] and list_reporters(request) -> List[IntakeRecord]. ListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.

### <a id="k08"></a>K08: Tests of the agent and audit repositories and services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K29](#k29), [K30](#k30), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/agent/**`
- `backend/devops/tests/storage/platform/audit/**`
- `backend/devops/tests/service/agent/devops_agent/**`
- `backend/devops/tests/service/platform/audit/**`
- `backend/devops/tests/service/bases/test_auditing.py`
- `backend/devops/tests/support/audit/**`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/agent backend/devops/tests/storage/platform/audit backend/devops/tests/service/agent/devops_agent` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from files to PostgreSQL, keep what they assert on behaviour, logs and ids, and drop what is about files.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Add: the service user refused when it changes or deletes an audit entry; a run and its audit stored together or not at all; the same run sent twice at once stored once; the same number of statements for a run of 1 and of 100 reads, and for each list and count on 10 and 1,000 rows; the cases of the quality totals that the removed EvaluationSetBuilder had.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:
- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id
- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported
- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)
- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int
- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run
- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one
erp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:
- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported
erp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.
Services: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.
QualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.

### <a id="k09"></a>K09: Tests of the budget repository and of the budget, cost and quality services

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K29](#k29), [K31](#k31), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/spend/**`
- `backend/devops/tests/service/spend/**`
- `backend/devops/tests/service/agent/quality/**`
- `backend/devops/tests/service/agent/kpi_calculator/**`
- `backend/devops/tests/service/agent/evaluation_set_builder/**`
- `backend/models/tests/records/agent/test_evaluation_case.py`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/spend backend/devops/tests/service/spend backend/devops/tests/service/agent/quality backend/devops/tests/service/agent/kpi_calculator` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from files to PostgreSQL, keep the figures, the logs and the ids they assert, and drop what is about files. The database now builds the cases: delete the tests of EvaluationSetBuilder and EvaluationCase.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Add: two budgets set at once, both in the history; a notice raised twice at once stored once; the same number of statements for 10 and 1,000 rows for each list, count and sum.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:
- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported
- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned
- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first
erp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.
erp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.
erp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.
erp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.
DevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.
QualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.
Removed: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.

### <a id="k10"></a>K10: Tests of the vulnerability case repository, service and job

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K32](#k32), [K40](#k40) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/github/vulnerability/case/**`
- `backend/devops/tests/service/github/vulnerability_case/**`
- `backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py`
- `backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/github/vulnerability/case backend/devops/tests/service/github/vulnerability_case` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from files to PostgreSQL, keep what they assert on behaviour and logs, and drop what is about files.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Add: two changes of one case at once that lose neither; a case and its history written together; a deadline alerted once when two services check it at once; the same number of statements for 10 and 1,000 cases for the list and its counts; no transaction open while GitHub is called.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
Database.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.
erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:
- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory
- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported
- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)
- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included
- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after
- history(key: str) -> List[VulnerabilityCase], oldest first
- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first
erp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.

### <a id="k11"></a>K11: Tests of the masked copy and company source repositories, the copy service and its job

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K33](#k33), [K34](#k34), [K41](#k41) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/copy/**`
- `backend/devops/tests/service/copy/**`
- `backend/devops/tests/service/jobs/test_copy_refresh_job.py`
- `backend/devops/tests/service/factories/test_copy_refresh_job.py`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/storage/copy backend/devops/tests/service/copy` fails only on the modules of the interface not written yet.

**Brief:**

Convert these tests from folders to PostgreSQL, keep what they assert on masking, refusals, logs and ids, and drop what is about files.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Add: the service user refused when it adds, changes or deletes a source; a tool that reads only its part; a copy replaced whole or not at all; a record type without a record kept; a run id of 600 characters cut to 512 in the trail of the reads; the same number of statements for 10 and 1,000 records.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).
erp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:
- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement
- read(key) -> Optional[MaskedCopy], whole
- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them
- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first
- update, delete and list: unsupported
erp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.
erp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.
CopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.

### <a id="k12"></a>K12: Tests of the API on PostgreSQL, the configuration and the environment overrides

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/**`
- `backend/devops/tests/conf/**`
- `backend/devops/tests/storage/platform/configuration/**`
- `backend/devops/tests/service/platform/configuration/**`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/api backend/devops/tests/conf backend/devops/tests/storage/platform/configuration` fails only on the modules of the interface not written yet.

**Brief:**

Convert the API tests to an application on a real PostgreSQL, started with its lifespan, and write the tests of the configuration.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, the rules of docs/specs/03-technical/data-model/README.md.

- A record written is still read once the application is stopped and started again, and nothing is written below data/.
- A NUL in a body, a query, a path or the company header, a company id of 129 characters and a refresh run id of 129 characters answer 422, the text never quoted.
- openapi-before.json stays as it is, and the document equals it.
- GET /v1/budget-notices gives the same page as before, and the endpoint calls the service.
- app.yaml has the database section with every default, and no path below data/.
- No folder passes five Python files.

Interface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets &lt;section>.&lt;field> from each ERP__&lt;SECTION>__&lt;FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.
erp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.
erp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.
erp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.
SETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.
erp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.
The services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).

### <a id="k13"></a>K13: Tests of the plans and the answer times on 100,000 rows

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/performance/**`

**Done when:** `uv run --package devops pytest --collect-only -q backend/devops/tests/performance` fails only on the modules of the interface not written yet.

**Brief:**

Measure the service on tables of 100,000 rows, filled once for the module with the owner user, then analysed.

Specifications: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md, docs/specs/05-non-functional/performance.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md.

- For each list, count and sum of the repositories below, capture the statements run and ask PostgreSQL for their plan: each uses an index. The vulnerability cases are left out, since their page says their lists need none. The facets of the unfiltered list of requests read every row by nature: check that they are one statement, and their time.
- For each GET route that lists, counts or sums, 95 % of 100 calls through the application answer within 300 ms. GitHub is the stand-in server of the tests.
- Spare the machine: one container, one filling, and everything removed at the end.

Interface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database, statements (count, reset()).
erp_devops.api.app.AppFactory(config: DevOpsConfig).build() -> FastAPI, with config.database: DatabaseConfig and config.intake.secrets_dir.
Every repository takes (database: Database). Methods measured:
- RequestRepository: list(ListingQuery), read_counts(ListingQuery), read_reported(request, company), list_reporters(request), read_waiting(), list_ticket_filings(tickets), list_feature_filings(features)
- RequestStatusRepository: list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(ListingQuery), read_company_counts(ListingQuery), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), list_comments(request, company), list_webhooks(request)
- RequestVoteRepository: list(int), read_vote_count(request), list_tallies(requests, company), list_lines(ListingQuery), read_line_counts(ListingQuery)
- DevOpsAgentRepository: list(int), list_request_numbers(offset, limit), read_request_count(), list_costs(requests, eur_per_usd), read_cost_total(request, eur_per_usd), list_quality_totals(period_from, period_to)
- AuditRepository: list(AuditQuery), read_count(AuditQuery)
- BudgetRepository: list(int), list_notices((offset, limit)), read_notice_count(), list_request_notices(request)
- CopyRepository: read_part(run_id, tool, page), list_copy_reads(run_id)
ListingQuery(view, company, filters, offset, limit) is in erp_models.paging.listing_query.

### <a id="k14"></a>K14: Tests of the locale and of the removed volumes in the chart, Compose and the image

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K43](#k43) |

**Files** (only this task may change them in its wave):

- `tests/infra/helm/devops/**`
- `tests/infra/compose/devops/**`
- `backend/devops/tests/image/test_dockerfile.py`

**Done when:** `uv run pytest --collect-only -q tests/infra/helm/devops tests/infra/compose/devops` passes, and the new tests fail on today's files.

**Brief:**

Test what the deployments must now say.

Specifications: the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.

- The chart and the devops profile of Compose create the database with the built-in locale C.UTF-8, in UTF-8, with the same variable.
- The chart mounts no volume for the sources or the copies, and its values name no source claim. Compose has no devops-data volume. The image makes no data folder.
- On the started stack, the database's provider is builtin and its locale C.UTF-8, and a record written is still there once the containers are replaced.
- tests/infra/helm/devops/database is at five files: change them, add none.

Interface (the tests and the code meet on it): No Python module. The variable is POSTGRES_INITDB_ARGS with the value --encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8, on the database of infra/helm/charts/devops/templates/database-statefulset.yaml and on the service devops-database of infra/compose/compose.yaml. Removed: source and copies of the chart's deployment, source of its values.yaml, devops-data of Compose, data of backend/devops/Dockerfile.

### <a id="k15"></a>K15: The database section, and the file paths out of the configuration models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K19](#k19), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/configuration/**`

**Done when:** `uv run --package erp-models pytest backend/models/tests/configuration -n 2` and `uv run mypy backend/models/src` pass.

**Brief:**

Write DatabaseConfig, put it in DevOpsConfig in the place of store, and remove StoreConfig and every file path of the stores, with their exceptions. Follow AGENT.md, Pydantic models. No password is ever a field: the keys name files of the secrets folder.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.

The code of backend/devops that reads the removed fields is converted by later tasks: its errors are expected. Only the configuration part of the interface is yours.

Interface (the tests and the code meet on it): erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid&lt;Field>.
DevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.
Removed fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.

### <a id="k16"></a>K16: The models of the queries, the counts and the totals

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K20](#k20), [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K32](#k32) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/paging/listing_query.py`
- `backend/models/src/erp_models/paging/listing_counts.py`
- `backend/models/src/erp_models/paging/exceptions/**`
- `backend/models/src/erp_models/records/agent/quality_totals.py`
- `backend/models/src/erp_models/records/agent/exceptions/**`
- `backend/models/src/erp_models/records/request/vote/tally.py`
- `backend/models/src/erp_models/records/request/vote/exceptions/**`
- `backend/models/src/erp_models/records/request/intake/filing.py`
- `backend/models/src/erp_models/records/request/intake/exceptions/**`

**Done when:** `uv run --package erp-models pytest backend/models/tests/paging backend/models/tests/records/agent/test_quality_totals.py backend/models/tests/records/request/vote backend/models/tests/records/request/intake -n 2` passes.

**Brief:**

Write the models that the repositories take and return, so that the database filters, sorts, pages, counts and sums. Follow AGENT.md, Pydantic models: a description and a validator with its own exception for each field.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Interface (the tests and the code meet on it): erp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid&lt;Field>.
erp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid&lt;Field>.
erp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.
erp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.
erp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.
The last three have the exceptions SEInvalid&lt;Model>Exception and SE&lt;Model>Invalid&lt;Field>.

### <a id="k17"></a>K17: The scanners of the tables, the migrated database and the rights

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K04](#k04) | [K25](#k25), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `tests/conventions/sql_tables/service_tables.py`
- `tests/conventions/sql_tables/sql_table_scanner.py`
- `tests/conventions/sql_database/convention_database.py`
- `tests/conventions/sql_database/sql_database_scanner.py`
- `tests/conventions/data_model/data_model_scanner.py`
- `tests/conventions/data_model/database_table.py`
- `tests/conventions/helpers.py`
- `tests/conventions/convention_scanner.py`
- `tests/conventions/logs/silent_functions/silent_function_scanner.py`

**Done when:** `uv run pytest tests/conventions/sql_tables/test_sql_table_scanner.py tests/conventions/sql_database/test_sql_database_scanner.py tests/conventions/migration_files tests/conventions/data_model tests/conventions/scanner -n 2` passes.

**Brief:**

Write the scanners that compare the page, the SQLAlchemy tables and the migrated database.

Specifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/README.md, docs/specs/03-technical/data-model/devops-database.md.

- DataModelScanner already reads the page: give it a public tables() and add to DatabaseTable the cells Empty and Rule of each column and the ticket of Built by.
- helpers.py: add tables and migrations to the folders of the storage areas of devops (source and tests) in DOMAIN_AREAS.
- convention_scanner.py and silent_function_scanner.py: accept, in storage/migrations/versions/ only, the module-level revision, down_revision, branch_labels, depends_on, upgrade and downgrade, which Alembic asks for. Nothing else.
- ConventionDatabase starts the server with erp_testing.postgres.postgres_container.PostgresContainer, which T1.54 writes, on the image that infra/compose/compose.yaml pins. It adds only the roles and the databases: no docker command is written here. The devops tests have their own support, because closed code may not use erp_testing. Without docker, fail with a clear message, locally as in the CI: never skip.

Interface (the tests and the code meet on it): tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below &lt;package>.storage.tables is imported, from &lt;package>.storage.tables.base.TableBase.
tests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.
tests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).
tests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].
The migrations are run with &lt;package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].
One CheckConstraint per column, named &lt;table>_&lt;column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:
- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x
- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'
- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) &lt;= 5242880
- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'
- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'
- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL
- set with `x`: (c IS NULL) = (x IS NULL)
- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.

### <a id="k18"></a>K18: The scanners of the queries, the endpoints and the file stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K05](#k05) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `tests/conventions/sql_queries/sql_query_scanner.py`
- `tests/conventions/endpoint_repositories/endpoint_repository_scanner.py`
- `tests/conventions/file_stores/file_store_scanner.py`

**Done when:** `uv run pytest tests/conventions/sql_queries/test_sql_query_scanner.py tests/conventions/endpoint_repositories/test_endpoint_repository_scanner.py tests/conventions/file_stores/test_file_store_scanner.py -n 2` passes.

**Brief:**

Write the three scanners, with the AST, in the shape of tests/conventions/kebab_case/kebab_case_scanner.py. They read the services only: the shared libraries are the work of another ticket. No list of exceptions by file: a service that breaks the rule is fixed.

Specifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.

The tests that run them on the repository pass only once devops is converted.

Interface (the tests and the code meet on it): Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '&lt;path>:&lt;line> &lt;reason>' texts, [] when clean.
tests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).
lists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: &lt;parent>.', '- Rows of the keys given: &lt;keys>.' (both need a where()), '- Aggregated rows: &lt;group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.
tests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().
tests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).

### <a id="k19"></a>K19: The database, the base of the SQL repositories and the storage errors

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K01](#k01), [K15](#k15) | [K22](#k22), [K23](#k23), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/bases/database.py`
- `backend/devops/src/erp_devops/storage/bases/sql.py`
- `backend/devops/src/erp_devops/storage/bases/exceptions/**`
- `backend/devops/src/erp_devops/storage/tables/__init__.py`
- `backend/devops/src/erp_devops/storage/tables/base.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/**`
- `backend/devops/src/erp_devops/storage/github/exceptions/**`

**Done when:** `uv run mypy backend/devops/src/erp_devops/storage/bases backend/devops/src/erp_devops/storage/tables` reports nothing in these files, and the tests of backend/devops/tests/storage/bases that need no migration pass.

**Brief:**

Write the asynchronous engine (SQLAlchemy with psycopg) with its pool, the transactions, the base of the repositories, the declarative base of the tables, and the new errors. The migrator, DatabaseJob and the fixtures of the interface belong to other tasks.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

- The passwords are read from the secrets folder when the pool opens, without the line break that ends the file (create-users.sh drops it too). Neither they nor the values of a statement are ever logged or shown in an error (hide_parameters).
- The open transaction is kept in a ContextVar of the instance.
- JsonLinesRepository and its errors stay until the API task removes them.
- No Any and no object in an annotation, no SQL as text.

Interface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)
- engine: Optional[AsyncEngine], None until open and after close
- async open() -> None: pool with the service user; async close() -> None: safe twice
- async migrate() -> List[str]: not here, see DatabaseJob
- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task
- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own
erp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).
erp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).
erp_devops.storage.tables.base.TableBase(DeclarativeBase).
erp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.
New storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).

### <a id="k20"></a>K20: The models refuse the NUL character and the ids that are too long

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K16](#k16) | [K35](#k35), [K39](#k39), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/base/**`
- `backend/models/src/erp_models/ids/**`
- `backend/models/src/erp_models/records/**`
- `backend/models/src/erp_models/schema/requests/**`

**Done when:** `uv run --package erp-models pytest backend/models/tests -n 2` passes but for the files other tasks of this plan own, and `uv run mypy backend/models/src` passes.

**Brief:**

Write the guard once, call it from ErpModel, and move every model of records/ and schema/requests/ that extends BaseModel to ErpModel or FrozenErpModel, its configuration, fields, descriptions and validators unchanged: the OpenAPI document must not change.

Specifications: the rules of docs/specs/03-technical/data-model/README.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

A model that today accepts unknown keys keeps doing so. Check that each package importing these models still passes its tests.

Interface (the tests and the code meet on it): erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.
erp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.
erp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.
erp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.
erp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.

### <a id="k21"></a>K21: The environment overrides and the configuration file of devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K12](#k12), [K15](#k15) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/platform/configuration.py`
- `backend/devops/conf/app.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/conf backend/devops/tests/storage/platform/configuration backend/devops/tests/service/platform/configuration -n 2` passes.

**Brief:**

The chart and Compose already set ERP__DATABASE__&lt;FIELD>, and devops does not read them: apply them over the file. Write the database section in app.yaml with every default, and remove the store section and every path below data/.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.

devops is closed: write it without importing or copying erp_config.

Interface (the tests and the code meet on it): erp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets &lt;section>.&lt;field> from each ERP__&lt;SECTION>__&lt;FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.

### <a id="k22"></a>K22: The tables of the requests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K19](#k19) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/tables/request/**`

**Done when:** SqlTableScanner lists no difference for these twelve tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.

**Brief:**

Write the twelve tables of the requests, column by column as docs/specs/03-technical/data-model/devops-database.md gives them: types, emptiness, defaults, checks, keys, foreign keys (deleted with their parent where the page says so) and indexes. devops.triage is left to T1.55.

Specifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.

One class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.

Interface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.request:
- ticket.user_ticket.UserTicketTable, ticket.user_ticket_history.UserTicketHistoryTable
- submission.request.RequestTable, submission.screenshot.RequestScreenshotTable, submission.screenshot_region.RequestScreenshotRegionTable
- notice.notice.RequestNoticeTable, notice.webhook.RequestWebhookTable
- feedback.comment.RequestCommentTable, feedback.rating.RequestRatingTable, feedback.offer_choice.RequestOfferChoiceTable
- vote.vote.RequestVoteTable, vote.vote_history.RequestVoteHistoryTable
One CheckConstraint per column, named &lt;table>_&lt;column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:
- N or more: c >= N ; A to B: c BETWEEN A AND B ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1
- one of a, b: c IN ('a', 'b') ; 5 MiB at most: octet_length(c) &lt;= 5242880 ; like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$'
- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$'
- default v: a server default ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.

### <a id="k23"></a>K23: The tables of the agents, the audit, the budgets and the vulnerability cases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K19](#k19) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/tables/agent/**`
- `backend/devops/src/erp_devops/storage/tables/platform/**`
- `backend/devops/src/erp_devops/storage/tables/spend/**`
- `backend/devops/src/erp_devops/storage/tables/github/**`

**Done when:** SqlTableScanner lists no difference for these twelve tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.

**Brief:**

Write the twelve tables, column by column as docs/specs/03-technical/data-model/devops-database.md gives them: types, emptiness, defaults, checks, keys, foreign keys and indexes, with their conditions.

Specifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.

One class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.

Interface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables:
- agent.run.AgentRunTable, agent.run_request.AgentRunRequestTable, agent.run_read.AgentRunReadTable, agent.run_write.AgentRunWriteTable, agent.right.AgentRightTable
- platform.audit_entry.AuditEntryTable
- spend.budget.RequestBudgetTable, spend.budget_history.RequestBudgetHistoryTable, spend.budget_notice.BudgetNoticeTable
- github.vulnerability_case.VulnerabilityCaseTable, github.vulnerability_case_history.VulnerabilityCaseHistoryTable, github.vulnerability_notice.VulnerabilityNoticeTable
One CheckConstraint per column, named &lt;table>_&lt;column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:
- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x
- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]' ; one of a, b: c IN ('a', 'b')
- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'
- set with `x`: (c IS NULL) = (x IS NULL) ; default v: a server default. Any other words are no constraint.

### <a id="k24"></a>K24: The tables of the masked copies and of the source data

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K19](#k19) | [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/tables/copy/**`

**Done when:** SqlTableScanner lists no difference for these seven tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.

**Brief:**

Write the seven tables, column by column as docs/specs/03-technical/data-model/devops-database.md gives them. company_source is in the schema source, the others in devops.

Specifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.

One class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.

Interface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.copy:
- masked.copy.MaskedCopyTable, masked.record.MaskedCopyRecordTable, masked.log.MaskedCopyLogTable, masked.event.MaskedCopyEventTable, masked.metric.MaskedCopyMetricTable
- read.CopyReadTable, company_source.CompanySourceTable
One CheckConstraint per column, named &lt;table>_&lt;column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:
- N or more: c >= N ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; one of a, b: c IN ('a', 'b')
- two capital letters: c ~ '^[A-Z]{2}$' ; an object: jsonb_typeof(c) = 'object' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL
- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors'. Any other words are no constraint.

### <a id="k25"></a>K25: The migrations, and the job that migrates and opens the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K01](#k01), [K17](#k17), [K22](#k22), [K23](#k23), [K24](#k24) | [K26](#k26), [K27](#k27), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/migrations/**`
- `backend/devops/src/erp_devops/service/jobs/database_job.py`
- `backend/devops/src/erp_devops/service/factories/database_job.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/bases backend/devops/tests/storage/migrations backend/devops/tests/service/jobs/test_database_job.py backend/devops/tests/service/factories/test_database_job.py -n 2` and `uv run pytest tests/conventions/sql_tables tests/conventions/sql_database tests/conventions/migration_files -n 2` pass.

**Brief:**

Write the first migration, which creates the two schemas, the 31 tables and the rights of the service and loader users as docs/specs/03-technical/data-model/devops-database.md gives them, the migrator and the job of the lifespan.

Specifications: that page, the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.

- The revision is storage/migrations/versions/v0001_first_tables.py. It writes every table out with Alembic's operations, never from the metadata, so that a later change of a table does not change it.
- Run Alembic from the code with EnvironmentContext, with no env.py, no ini file and no command line. The names of the two users reach the revision through the attributes of the Alembic configuration, quoted as identifiers.
- Take the advisory lock first, set a lock timeout, and run in one transaction.
- The owner's connection is closed before the pool opens. Its password is read as the pool reads its own, without the line break that ends the file, with the same code.

Interface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)
- engine: Optional[AsyncEngine], None until open and after close
- async open() -> None: pool with the service user; async close() -> None: safe twice
- transaction() -> AsyncContextManager[None]; connection() -> AsyncContextManager[AsyncConnection]
erp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError.
erp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.
erp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.
erp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.
erp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.

### <a id="k26"></a>K26: The request repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K06](#k06), [K16](#k16), [K25](#k25) | [K35](#k35), [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/request.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/request -n 2` passes.

**Brief:**

Convert RequestRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

sub_issue_linked is the column linked_to_feature. The total and the facets are one statement (grouping sets). Each public method starts with its INFO log, and no text, company or reporter is logged. A list without a limit has the Notes line '- Rows of one parent: ...' or '- Rows of the keys given: ...'. Its callers are converted by later tasks.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:
- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored
- read(key) -> Optional[IntakeRecord], with its screenshot
- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id
- delete: unsupported
- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)
- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows
- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company
- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id
- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report
- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature
- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket
erp_devops.storage.request.exceptions is unchanged for this repository.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.

### <a id="k27"></a>K27: The request status repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K07](#k07), [K16](#k16), [K25](#k25) | [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/status.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/status -n 2` passes.

**Brief:**

Convert RequestStatusRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Each public method starts with its INFO log, and no company, reporter, reason or text is logged. A list without a limit has the Notes line '- Rows of one parent: ...'. A total and its facets are one statement. Its callers are converted by later tasks.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:
- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row
- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked
- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported
- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after
- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int
- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts
- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer
- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)
- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)
list_latest is removed.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.

### <a id="k28"></a>K28: The vote repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K07](#k07), [K16](#k16), [K25](#k25) | [K36](#k36), [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request/vote -n 2` passes.

**Brief:**

Convert RequestVoteRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.vote. The primary key decides between two votes sent at once: insert, or change the row only when its state differs.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Each public method starts with its INFO log, and no company is logged. A list without a limit has the Notes line '- Rows of one parent: ...' or '- Rows of the keys given: ...'. Its callers are converted by later tasks.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:
- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row
- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int
- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]
- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int
ListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.

### <a id="k29"></a>K29: The agent run and right repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K08](#k08), [K09](#k09), [K16](#k16), [K25](#k25) | [K38](#k38), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/agent/devops_agent.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/agent -n 2` passes.

**Brief:**

Convert DevOpsAgentRepository to SqlRepository, on the tables of erp_devops.storage.tables.agent. Read backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py and kpi_calculator.py first: list_quality_totals does their grouping, sums and medians in the database.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

The reads and the writes of several runs are one statement each. Each public method starts with its INFO log, and no reference is logged. A list without a limit has the Notes line '- Rows of one parent: ...', '- Rows of the keys given: ...' or '- Aggregated rows: ...'.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:
- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id
- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported
- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)
- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int
- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run
- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one
QualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.

### <a id="k30"></a>K30: The audit repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K08](#k08), [K25](#k25) | [K38](#k38) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/platform/audit.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/platform/audit -n 2` passes.

**Brief:**

Convert AuditRepository to SqlRepository, on erp_devops.storage.tables.platform.audit_entry. The column entry_id is a uuid, shown as 32 hexadecimal digits. The database refuses any change of an entry: the repository offers none.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Each public method starts with its INFO log, and no subject is logged.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:
- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported

### <a id="k31"></a>K31: The budget repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K09](#k09), [K25](#k25) | [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/spend/budget.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/spend -n 2` passes.

**Brief:**

Convert BudgetRepository to SqlRepository, on the tables of erp_devops.storage.tables.spend. A notice is stored once by its primary key, never by a read before the write.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Each public method starts with its INFO log. A list without a limit has the Notes line '- Rows of one parent: ...'.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:
- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported
- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned
- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first

### <a id="k32"></a>K32: The vulnerability case repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K10](#k10), [K16](#k16), [K25](#k25) | [K40](#k40) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/github/vulnerability/case.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/github/vulnerability/case -n 2` passes.

**Brief:**

Convert VulnerabilityCaseRepository to SqlRepository, on the tables of erp_devops.storage.tables.github. The partial unique index decides that a deadline alerts once.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Each public method starts with its INFO log. A list without a limit has the Notes line '- Rows of one parent: ...'. The total and the facets are one statement.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:
- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory
- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported
- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)
- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included
- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after
- history(key: str) -> List[VulnerabilityCase], oldest first
- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.

### <a id="k33"></a>K33: The masked copy repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K11](#k11), [K25](#k25) | [K41](#k41) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copy/copy.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/copy/copy -n 2` passes.

**Brief:**

Convert CopyRepository to SqlRepository, on the tables of erp_devops.storage.tables.copy. record_types keeps a type without a record.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Each public method starts with its INFO log, and no value of a copy is logged. A list without a limit has the Notes line '- Rows of one parent: ...'.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository).
erp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:
- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement
- read(key) -> Optional[MaskedCopy], whole
- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them
- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first
- update, delete and list: unsupported

### <a id="k34"></a>K34: The company source repository in PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K11](#k11), [K25](#k25) | [K41](#k41) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/copy/company_source.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/copy/company_source -n 2` passes.

**Brief:**

Convert CompanySourceRepository to SqlRepository, on erp_devops.storage.tables.copy.company_source. The hosting side loads this data with the loader user: the service only reads it.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.

Each public method starts with its INFO log, and nothing of the document is logged.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).
erp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.

### <a id="k35"></a>K35: The request, USER ticket and USER feature services ask the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K06](#k06), [K20](#k20), [K26](#k26) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/src/erp_devops/service/github/user/feature.py`
- `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/service/bases/user_issue.py`
- `backend/models/src/erp_models/records/request/intake/query.py`
- `backend/models/src/erp_models/records/request/intake/exceptions/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request/request backend/devops/tests/service/github/user -n 2` passes.

**Brief:**

Replace every loading of all the records by the query that answers it. The page, its total and its facets come from list and read_counts. USER tickets and features ask the filings of the issues GitHub gave, in one statement. Remove _public_records and, once nothing uses it, IntakeRecordQuery with its exceptions.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.

No transaction is open while GitHub is called. Never pass a logger when a class is created. The answers, the cursors and the logs at entry stay the same.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None): create, read, update, list(query: ListingQuery) -> List[IntakeRecord], read_counts(query: ListingQuery) -> ListingCounts, read_reported(request, company), list_reporters(request), read_waiting() -> Optional[IntakeRecord], list_ticket_filings(tickets: List[int]) -> List[IntakeFiling], list_feature_filings(features: List[int]) -> List[IntakeFiling].
Services, database: Database added after the configurations, the repositories still optional after it:
- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)
- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)
- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)
Their public methods, pages, cursors and facets are unchanged.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.

### <a id="k36"></a>K36: The request status service asks the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K07](#k07), [K26](#k26), [K27](#k27), [K28](#k28) | [K37](#k37), [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/status.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request/status -n 2` passes.

**Brief:**

Replace every loading of all the records by the query that answers it. A change locks the ticket with read_for_update, checks the transition, then writes the status, the notices and the webhooks in one Database.transaction(), the notices and the webhooks in one statement each. A release ships its planned requests batch by batch with list_planned.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.

A second offer choice raises SERequestStatusOfferChoiceMadeError, also when two are sent at once. The answers, the cursors and the logs at entry stay the same.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
Database.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.
RequestStatusRepository(database): create (SERequestStatusTicketMissingError), read, read_for_update(key), list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(query: ListingQuery) -> List[RequestStatusItem], read_company_counts(query) -> ListingCounts, create_notice, create_notices(List[RequestNotice]), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), create_webhook, create_webhooks(List[RequestWebhook]), list_webhooks(request), create_comment, list_comments(request, company), create_rating, read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError).
RequestVoteRepository(database): list(request: int) -> List[RequestVote], the counted votes.
RequestRepository(database): read_reported(request, company) -> Optional[IntakeRecord], list_reporters(request) -> List[IntakeRecord].
Services: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.
ListingQuery and ListingCounts are in erp_models.paging.

### <a id="k38"></a>K38: The agent and audit services ask the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K08](#k08), [K29](#k29), [K30](#k30) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/agent/devops_agent.py`
- `backend/devops/src/erp_devops/service/platform/audit.py`
- `backend/devops/src/erp_devops/service/bases/auditing.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/agent/devops_agent backend/devops/tests/service/platform/audit backend/devops/tests/service/bases/test_auditing.py -n 2` passes.

**Brief:**

Store a run and its audit in one Database.transaction(): read the rights of the repository once, decide each read and write from them, and insert the entries in one statement. A change of right and its entry are one transaction too. The audit page is cut and counted by the database.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, the keys of docs/specs/03-technical/data-model/README.md (UUID of version 7), D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Python 3.13 has no uuid7: build it from the time in milliseconds and random bits. A refused grant stays audited. The answers and the logs at entry stay the same.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
DevOpsAgentRepository(database): create (SEDevOpsAgentRunAlreadyStoredError), read(key), list(query: int), create_right(right), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str).
AuditRepository(database): create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry], read(key), list(query: AuditQuery) -> List[AuditEntry], one page, read_count(query: AuditQuery) -> int.
erp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.
Services: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.

### <a id="k39"></a>K39: The cost, budget and quality services ask the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K09](#k09), [K20](#k20), [K29](#k29), [K31](#k31) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/spend/cost.py`
- `backend/devops/src/erp_devops/service/spend/budget.py`
- `backend/devops/src/erp_devops/service/agent/quality.py`
- `backend/devops/src/erp_devops/service/agent/kpi_calculator.py`
- `backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py`
- `backend/models/src/erp_models/records/agent/evaluation_case.py`
- `backend/models/src/erp_models/records/agent/exceptions/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/spend backend/devops/tests/service/agent/quality backend/devops/tests/service/agent/kpi_calculator -n 2` passes.

**Brief:**

Page the requests, sum the costs and compute the quality in the database. The figures stay the same to the last decimal. Remove EvaluationSetBuilder and EvaluationCase, which the database replaces. The notices earned by an evaluation are one statement, and only the ones stored now are logged as sent.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

The answers and the logs at entry stay the same.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
BudgetRepository(database): create, read, list(int), create_notice, create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice] (only the ones stored now), read_notice, list_notices(query: Tuple[int, int]), read_notice_count() -> int, list_request_notices(request: int).
erp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.
erp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.
erp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.
erp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.
DevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.
QualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.
Removed: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.

### <a id="k40"></a>K40: The vulnerability case service asks the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K10](#k10), [K32](#k32) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/github/vulnerability_case.py`
- `backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/github/vulnerability_case backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py -n 2` passes.

**Brief:**

Page, filter and count the cases in the database, and alert the deadlines batch by batch with list_alerted and create_notices. Each change of a case opens a Database.transaction(), locks the case with read_for_update, checks the transition again and builds the next version from the locked one, so that two changes at once lose neither. GitHub is still called first, outside the transaction.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

The answers, the cursors and the logs at entry stay the same.

The deadline alert job (backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py) catches SEDatabaseError of erp_devops.storage.bases.exceptions in the place of SEJsonLinesFileError, in its code and its Notes, so that a pass that fails because PostgreSQL does not answer logs a warning and the loop goes on.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).
Database.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.
VulnerabilityCaseRepository(database): create (SEVulnerabilityCaseAlreadyStoredError, which becomes SEVulnerabilityCaseDuplicateError), read(key), read_for_update(key), update(key, change), list(query: ListingQuery) -> List[VulnerabilityCase], read_counts(query: ListingQuery) -> ListingCounts, list_alerted(after: str, limit: int), history(key), create_notice(notice), create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice] (only the ones stored now), list_notices(advisory: str).
erp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.
ListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.

### <a id="k41"></a>K41: The copy service and its job on PostgreSQL

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K11](#k11), [K33](#k33), [K34](#k34) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/copy/copy.py`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`
- `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs/test_copy_refresh_job.py backend/devops/tests/service/factories/test_copy_refresh_job.py -n 2` passes.

**Brief:**

Build the two repositories from the database, and read only the part a tool asks for. The job reads only the state of the existing copy, not its content.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.

Every read stays audited, served or refused, and masked again on its way out. No value of a copy is logged.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).
CopyRepository(database): create(payload) -> MaskedCopy, read(key) -> Optional[MaskedCopy], read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy], create_copy_read(read), read_copy_read(run_id), list_copy_reads(run_id).
CompanySourceRepository(database): read(key) -> Optional[CompanySource].
erp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.
CopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.

### <a id="k37"></a>K37: The vote service asks the database

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K07](#k07), [K28](#k28), [K36](#k36) | [K42](#k42) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request/vote -n 2` passes.

**Brief:**

Read the votes of a page of declined requests in one statement, and page, count and filter the company's votes in the database. The vote, its count and the request studied again are one transaction. A vote already stored becomes SERequestVoteDuplicateError, and a withdrawal already stored SERequestVoteNotFoundError, also when two are sent at once.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.

The answers, the cursors and the logs at entry stay the same.

Interface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
Database.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.
RequestVoteRepository(database): create (SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError), read(key), list(int), read_vote_count(request) -> int, list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally], list_lines(query: ListingQuery) -> List[RequestVote], read_line_counts(query) -> ListingCounts, read_dated_count(query, since: datetime, until: datetime) -> int.
RequestStatusService: list_declined(offset: int, limit: int) -> List[RequestStatus], count_declined() -> int, get, study_again.
Services: RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged.
ListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.

### <a id="k42"></a>K42: The application on PostgreSQL, the refused texts and the end of the JSON lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K12](#k12), [K13](#k13), [K17](#k17), [K18](#k18), [K20](#k20), [K21](#k21), [K35](#k35), [K36](#k36), [K37](#k37), [K38](#k38), [K39](#k39), [K40](#k40), [K41](#k41) | [K43](#k43), [K45](#k45), [K47](#k47) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/src/erp_devops/api/lifespan.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/exception_handlers/**`
- `backend/devops/src/erp_devops/api/v1/**`
- `backend/devops/src/erp_devops/storage/bases/json_lines.py`
- `backend/devops/src/erp_devops/storage/bases/exceptions/**`
- `backend/devops/tests/api/v1/record_filer.py`
- `backend/devops/tests/performance/data_filler.py`
- `backend/devops/tests/support/postgres/ticket_filer.py`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2`, `uv run pytest tests/conventions -n 2` and `uv run mypy backend/devops/src` pass.

**Brief:**

Wire the database: the job first in the lifespan, its database given to every service. Answer GET /v1/budget-notices through BudgetService.list_notices. Answer 422 for the texts the models refuse. Remove JsonLinesRepository and its errors.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.

- api never imports storage. An endpoint never calls a repository.
- The OpenAPI document does not change.
- This task is the first where the whole service runs: run every test of the package, the performance ones included, and the conventions. A failure in a file you do not own goes back to its task in blocked_by.
- Plan change of 2026-12-10 22:30 (person): K42 also owns the test seeds record_filer.py (K12), data_filler.py (K13) and ticket_filer.py (K01), whose fixes were blocked by api/app.py while K42 was blocked by them. Make them file what the models and the tables require (no ticket number for a record with no ticket, a reason for a declined request, the recipients 'maintainers'), without weakening any test. Add erp-testing to the dev group of the root pyproject.toml, with its workspace source, and lock, so that tests/conventions/sql_database runs in the root environment.

Interface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).
erp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.
erp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.
erp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.
SETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.
erp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.
The services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).

### <a id="k43"></a>K43: The locale and the removed volumes in the chart, Compose and the image

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 10 | [K14](#k14), [K42](#k42) | [K44](#k44), [K46](#k46) |

**Files** (only this task may change them in its wave):

- `infra/helm/charts/devops/templates/database-statefulset.yaml`
- `infra/helm/charts/devops/templates/deployment.yaml`
- `infra/helm/charts/devops/values.yaml`
- `infra/compose/compose.yaml`
- `backend/devops/Dockerfile`

**Done when:** `uv run pytest tests/infra/helm/devops tests/infra/compose -n 2` passes with docker running, the stack start included, and `uv run --package devops pytest backend/devops/tests/image` passes.

**Brief:**

Create the database in UTF-8 with the built-in locale C.UTF-8, with the variable POSTGRES_INITDB_ARGS set to `--encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8`, the same in the chart and in the devops profile of Compose. Remove the volumes source and copies of the chart with source in its values, the volume devops-data of Compose with its comment, and the data folder of the image. Keep the passwords and the database volume.

Specifications: the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.

Start the real stack, then remove its containers, volumes and images.

### <a id="k45"></a>K45: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 10 | [K42](#k42) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update the README with the readme skill (.claude/skills/readme/): DatabaseConfig in the place of StoreConfig, ListingQuery and ListingCounts, the guard that refuses the NUL character, and the models removed. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. backend/models/importers.yaml is not yours.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/README.md.

### <a id="k47"></a>K47: AGENT.md and the design pages

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 10 | [K42](#k42) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/architecture/service-and-repository-layers.md`
- `docs/technical/data/storage.md`
- `pyproject.toml`
- `uv.lock`

**Done when:** `uv run pytest tests/conventions tests/harness -n 2` passes, and every link of the four pages leads to a file that exists.

**Brief:**

Write the rules as they now are.

- AGENT.md has no room left: with CLAUDE.md and .claude/rules/tickets.md it is at 48,499 of the 48,500 bytes that a test of tests/harness allows. Shorten it by as much as you add, by moving detail to the design pages below, and lose no rule.
- AGENT.md, in a few lines: storage/tables/ and storage/migrations/, the module-level names allowed in storage/migrations/versions/, data in PostgreSQL only, no SQL as text, every list with a limit, and the three Notes lines that allow a list without one.
- conventions.md: each new test with its folder: tests/conventions/sql_tables, sql_database, sql_queries, endpoint_repositories, file_stores and migration_files.
- service-and-repository-layers.md: the database pages the lists now, SqlRepository, and Database.transaction() for what several repositories write together.
- storage.md: what devops keeps, and where. Leave what it says of the outbox and the metering to T1.54.
- Plan change of 2026-12-10 22:58 (person): K47 now owns the root pyproject.toml and uv.lock (K42's, which is done). Add erp-devops to the dev group of the root pyproject.toml, with its workspace source, and run uv lock, so that the root environment installs sqlalchemy, alembic, psycopg and mcp: tests/conventions/sql_tables and sql_database import them, and tests/conventions/imports reads mcp as a third-party module only when it is installed. Change nothing else in them.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md.

### <a id="k44"></a>K44: README and graph of backend/devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K43](#k43) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update the README with the readme skill (.claude/skills/readme/): the data in PostgreSQL, the two schemas and the three users, the database section and its ERP__DATABASE__&lt;FIELD> overrides, the migrations at startup, how to run it with Compose, and how the tests start PostgreSQL. Remove what it says of files below data/. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md.

### <a id="k46"></a>K46: READMEs and graphs of the chart and of Compose

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 11 | [K43](#k43) | none |

**Files** (only this task may change them in its wave):

- `infra/helm/README.md`
- `infra/helm/.graphify/**`
- `infra/compose/README.md`
- `infra/compose/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra/compose` print nothing.

**Brief:**

Update both READMEs: the locale of the devops database, the volumes removed, and that only the database keeps data. Say that a database created before this change must be created again, since a locale is set once. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

Specifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the database foundation, and the PostgreSQL fixtures of devops",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/conftest.py",
      "backend/devops/tests/support/postgres/**",
      "backend/devops/tests/support/json_lines/**",
      "backend/devops/tests/storage/bases/**",
      "backend/devops/tests/storage/migrations/**",
      "backend/devops/tests/service/jobs/test_database_job.py",
      "backend/devops/tests/service/factories/test_database_job.py"
    ],
    "brief": "Write the PostgreSQL test support that every other devops test uses, and the tests of the database foundation.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\n- Support: start the PostgreSQL 18 image that infra/compose/compose.yaml pins, with docker, on a free local port, data in tmpfs, locale C.UTF-8, once per pytest worker, with --memory 512m, shared_buffers at 32MB and fsync off, so that several agents can test at once on one laptop. Create the owner, service and loader users, migrate one template database, and give each test its own copy of it. Remove the container whatever happens. Without docker, fail with a clear message, locally as in the CI: never skip.\n- devops is closed: never import or copy erp_testing (backend/devops/tests/boundary/agpl_boundary_scanner.py refuses 20 equal lines).\n- Convert the fixtures copies and sources of the conftest to the database (the three JSON files of the fixtures folder are loaded with the loader user). Remove source_dir, copies_dir and audit_path.\n- Delete the tests and the support of JsonLinesRepository.\n- The password files of the tests end with a line break, as those of infra/compose/README.md do: the service must connect all the same.\n- Test: open, close twice, use before open, unreachable server, commit, rollback, nested transactions that join, two tasks that do not share a connection, migrations applied twice that change nothing, two migrations at once, and a job whose close is safe after a failed initialize.\n\nInterface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- async migrate() -> List[str]: not here, see DatabaseJob\n- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task\n- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).\nerp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).\nerp_devops.storage.tables.base.TableBase(DeclarativeBase).\nerp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.\nerp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.\nerp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.\nNew storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).\nFixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database (open, migrated, empty), statements (count: int, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature) adds a ticket and its submission with the owner user), copies, sources.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/storage/bases backend/devops/tests/storage/migrations` fails only on the modules of the interface not written yet.",
    "interface": "erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- async migrate() -> List[str]: not here, see DatabaseJob\n- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task\n- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).\nerp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).\nerp_devops.storage.tables.base.TableBase(DeclarativeBase).\nerp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.\nerp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.\nerp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.\nNew storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).\nFixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database (open, migrated, empty), statements (count: int, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature) adds a ticket and its submission with the owner user), copies, sources.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the database configuration and of the query models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/configuration/platform/**",
      "backend/models/tests/configuration/copy/test_copies.py",
      "backend/models/tests/configuration/request/test_intake.py",
      "backend/models/tests/configuration/request/test_status.py",
      "backend/models/tests/configuration/github/test_vulnerability_case.py",
      "backend/models/tests/paging/test_listing_query.py",
      "backend/models/tests/paging/test_listing_counts.py",
      "backend/models/tests/records/agent/test_quality_totals.py",
      "backend/models/tests/records/request/vote/test_tally.py",
      "backend/models/tests/records/request/intake/test_filing.py"
    ],
    "brief": "Write the six model tests of AGENT.md (Tests) for each new model, and convert the configuration tests: the file paths leave the sections, StoreConfig and its test go, DevOpsConfig has a database section, and a removed key is refused as unknown.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md. The keys of the section are the ones infra/compose/compose.yaml sets as ERP__DATABASE__<FIELD>.\n\nInterface (the tests and the code meet on it): erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid<Field>.\nDevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.\nRemoved fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.\nerp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid<Field>.\nerp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid<Field>.\nerp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.\nerp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.\nerp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.\nThe last three have the exceptions SEInvalid<Model>Exception and SE<Model>Invalid<Field>.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/configuration backend/models/tests/paging` fails only on the models of the interface not written yet.",
    "interface": "erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid<Field>.\nDevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.\nRemoved fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.\nerp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid<Field>.\nerp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid<Field>.\nerp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.\nerp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.\nerp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.\nThe last three have the exceptions SEInvalid<Model>Exception and SE<Model>Invalid<Field>.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the NUL character and of the 128 characters",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/base/**",
      "backend/models/tests/ids/test_company_id.py",
      "backend/models/tests/schema/requests/copy/test_refresh.py",
      "backend/models/tests/layout/test_stored_text.py"
    ],
    "brief": "Test that the models refuse what a column cannot hold.\n\nSpecifications: the rules of docs/specs/03-technical/data-model/README.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.\n\n- A NUL in a text, in a nested list, in a key or a value of a nested mapping is refused, and the same input without it passes.\n- test_stored_text.py walks erp_models.records and erp_models.schema.requests, and fails on a Pydantic model that is neither an ErpModel nor a RootModel that calls the guard.\n- A company id and the run id of RefreshRequest of 128 characters pass, and of 129 are refused.\n- backend/models/tests/base is at four files: add one only.\n\nInterface (the tests and the code meet on it): erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.\nerp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.\nerp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.\nerp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.\nerp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/models/tests/base backend/models/tests/layout/test_stored_text.py` fails only on the modules of the interface not written yet.",
    "interface": "erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.\nerp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.\nerp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.\nerp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.\nerp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the scanners that hold the tables, the database and the rights to the page",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/sql_tables/test_sql_table_scanner.py",
      "tests/conventions/sql_tables/test_sql_tables.py",
      "tests/conventions/sql_database/test_sql_database_scanner.py",
      "tests/conventions/sql_database/test_sql_databases.py",
      "tests/conventions/sql_database/conftest.py",
      "tests/conventions/migration_files/test_migration_files.py"
    ],
    "brief": "Write, for each scanner, the tests on fixtures of each breach with their clean twin, and the test that runs it on the repository.\n\nSpecifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/README.md, docs/specs/03-technical/data-model/devops-database.md, docs/technical/architecture/conventions.md.\n\n- Breaches of the tables: a missing or extra table or column, another type, another emptiness, default or check, another key, foreign key or index (columns, order, condition, uniqueness).\n- Breaches of the database: a migration that forgets a column, a check or an index, a right too many or too few, the loader in the schema devops, the service writing in the schema source.\n- migration_files: the module-level names of an Alembic revision are accepted in storage/migrations/versions only.\n- Use tests/conventions/kebab_case as the shape to follow.\n\nInterface (the tests and the code meet on it): tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below <package>.storage.tables is imported, from <package>.storage.tables.base.TableBase.\ntests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.\ntests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).\ntests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].\nThe migrations are run with <package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'\n- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) <= 5242880\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'\n- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- set with `x`: (c IS NULL) = (x IS NULL)\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/sql_tables tests/conventions/sql_database tests/conventions/migration_files` fails only on the modules of the interface not written yet.",
    "interface": "tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below <package>.storage.tables is imported, from <package>.storage.tables.base.TableBase.\ntests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.\ntests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).\ntests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].\nThe migrations are run with <package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'\n- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) <= 5242880\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'\n- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- set with `x`: (c IS NULL) = (x IS NULL)\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the scanners of the queries, the endpoints and the file stores",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/sql_queries/test_sql_query_scanner.py",
      "tests/conventions/sql_queries/test_sql_queries.py",
      "tests/conventions/endpoint_repositories/test_endpoint_repository_scanner.py",
      "tests/conventions/endpoint_repositories/test_endpoint_repositories.py",
      "tests/conventions/file_stores/test_file_store_scanner.py",
      "tests/conventions/file_stores/test_file_stores.py"
    ],
    "brief": "Write, for each scanner, the tests on fixtures of each breach with their clean twin, and the test that runs it on the repository.\n\nSpecifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.\n\n- Endpoints: a direct call, a call through a service's attribute, through a local variable, and an import of storage. A call of the service itself passes.\n- File stores: writing JSON, JSON lines or SQLite in storage/ or service/. Reading conf/, the secrets and writing the logs pass.\n\nInterface (the tests and the code meet on it): Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '<path>:<line> <reason>' texts, [] when clean.\ntests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).\nlists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: <parent>.', '- Rows of the keys given: <keys>.' (both need a where()), '- Aggregated rows: <group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.\ntests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().\ntests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).",
    "done_when": "`uv run --all-packages pytest --collect-only -q tests/conventions/sql_queries tests/conventions/endpoint_repositories tests/conventions/file_stores` fails only on the modules of the interface not written yet.",
    "interface": "Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '<path>:<line> <reason>' texts, [] when clean.\ntests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).\nlists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: <parent>.', '- Rows of the keys given: <keys>.' (both need a where()), '- Aggregated rows: <group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.\ntests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().\ntests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the request repository and of the request, USER ticket and USER feature services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/request/**",
      "backend/devops/tests/service/request/request/**",
      "backend/devops/tests/service/github/user/**",
      "backend/models/tests/records/request/intake/test_query.py"
    ],
    "brief": "Convert these tests from folders to PostgreSQL, keep what they assert on behaviour, logs and ids, drop what is about files, and delete the test of IntakeRecordQuery, which ListingQuery replaces.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nAdd: a record read by a second Database after the first closed; two updates at once that lose no step; the same number of statements for 10 and 1,000 rows for each list and count; a page that returns only its rows; the images never read by a list.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:\n- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored\n- read(key) -> Optional[IntakeRecord], with its screenshot\n- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id\n- delete: unsupported\n- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows\n- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company\n- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id\n- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report\n- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature\n- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket\nerp_devops.storage.request.exceptions is unchanged for this repository.\nServices, database: Database added after the configurations, the repositories still optional after it:\n- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)\n- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)\n- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)\nTheir public methods, pages, cursors and facets are unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/request/request backend/devops/tests/service/request/request backend/devops/tests/service/github/user` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:\n- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored\n- read(key) -> Optional[IntakeRecord], with its screenshot\n- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id\n- delete: unsupported\n- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows\n- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company\n- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id\n- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report\n- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature\n- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket\nerp_devops.storage.request.exceptions is unchanged for this repository.\nServices, database: Database added after the configurations, the repositories still optional after it:\n- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)\n- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)\n- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)\nTheir public methods, pages, cursors and facets are unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of the status and vote repositories and services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/status/**",
      "backend/devops/tests/storage/request/vote/**",
      "backend/devops/tests/service/request/status/**",
      "backend/devops/tests/service/request/vote/**"
    ],
    "brief": "Convert these tests from files to PostgreSQL, keep what they assert on behaviour, logs and ids, and drop what is about files.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nAdd: the current status and its history written together or not at all; two changes of status at once, both applied or the second refused by the transitions; two votes of one company at once that count once; a second offer choice refused; a status change whose notices fail leaves nothing behind; the same number of statements for 10 and 1,000 rows for each list, count and notification.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nerp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:\n- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row\n- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked\n- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported\n- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after\n- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int\n- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts\n- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer\n- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)\n- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)\nlist_latest is removed.\nerp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:\n- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row\n- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int\n- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]\n- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int\nServices: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None), RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.\nRequestRepository gives read_reported(request, company) -> Optional[IntakeRecord] and list_reporters(request) -> List[IntakeRecord]. ListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/request/status backend/devops/tests/storage/request/vote backend/devops/tests/service/request/status backend/devops/tests/service/request/vote` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nerp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:\n- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row\n- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked\n- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported\n- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after\n- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int\n- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts\n- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer\n- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)\n- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)\nlist_latest is removed.\nerp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:\n- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row\n- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int\n- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]\n- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int\nServices: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None), RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.\nRequestRepository gives read_reported(request, company) -> Optional[IntakeRecord] and list_reporters(request) -> List[IntakeRecord]. ListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of the agent and audit repositories and services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/agent/**",
      "backend/devops/tests/storage/platform/audit/**",
      "backend/devops/tests/service/agent/devops_agent/**",
      "backend/devops/tests/service/platform/audit/**",
      "backend/devops/tests/service/bases/test_auditing.py",
      "backend/devops/tests/support/audit/**"
    ],
    "brief": "Convert these tests from files to PostgreSQL, keep what they assert on behaviour, logs and ids, and drop what is about files.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nAdd: the service user refused when it changes or deletes an audit entry; a run and its audit stored together or not at all; the same run sent twice at once stored once; the same number of statements for a run of 1 and of 100 reads, and for each list and count on 10 and 1,000 rows; the cases of the quality totals that the removed EvaluationSetBuilder had.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:\n- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id\n- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported\n- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)\n- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int\n- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run\n- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one\nerp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:\n- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported\nerp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.\nServices: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/agent backend/devops/tests/storage/platform/audit backend/devops/tests/service/agent/devops_agent` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:\n- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id\n- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported\n- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)\n- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int\n- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run\n- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one\nerp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:\n- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported\nerp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.\nServices: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests of the budget repository and of the budget, cost and quality services",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/spend/**",
      "backend/devops/tests/service/spend/**",
      "backend/devops/tests/service/agent/quality/**",
      "backend/devops/tests/service/agent/kpi_calculator/**",
      "backend/devops/tests/service/agent/evaluation_set_builder/**",
      "backend/models/tests/records/agent/test_evaluation_case.py"
    ],
    "brief": "Convert these tests from files to PostgreSQL, keep the figures, the logs and the ids they assert, and drop what is about files. The database now builds the cases: delete the tests of EvaluationSetBuilder and EvaluationCase.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nAdd: two budgets set at once, both in the history; a notice raised twice at once stored once; the same number of statements for 10 and 1,000 rows for each list, count and sum.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:\n- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported\n- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned\n- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first\nerp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.\nerp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.\nerp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.\nerp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.\nDevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.\nRemoved: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/spend backend/devops/tests/service/spend backend/devops/tests/service/agent/quality backend/devops/tests/service/agent/kpi_calculator` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:\n- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported\n- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned\n- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first\nerp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.\nerp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.\nerp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.\nerp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.\nDevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.\nRemoved: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests of the vulnerability case repository, service and job",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/github/vulnerability/case/**",
      "backend/devops/tests/service/github/vulnerability_case/**",
      "backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py",
      "backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py"
    ],
    "brief": "Convert these tests from files to PostgreSQL, keep what they assert on behaviour and logs, and drop what is about files.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nAdd: two changes of one case at once that lose neither; a case and its history written together; a deadline alerted once when two services check it at once; the same number of statements for 10 and 1,000 cases for the list and its counts; no transaction open while GitHub is called.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nerp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:\n- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory\n- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported\n- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included\n- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after\n- history(key: str) -> List[VulnerabilityCase], oldest first\n- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first\nerp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/github/vulnerability/case backend/devops/tests/service/github/vulnerability_case` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nerp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:\n- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory\n- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported\n- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included\n- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after\n- history(key: str) -> List[VulnerabilityCase], oldest first\n- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first\nerp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests of the masked copy and company source repositories, the copy service and its job",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/copy/**",
      "backend/devops/tests/service/copy/**",
      "backend/devops/tests/service/jobs/test_copy_refresh_job.py",
      "backend/devops/tests/service/factories/test_copy_refresh_job.py"
    ],
    "brief": "Convert these tests from folders to PostgreSQL, keep what they assert on masking, refusals, logs and ids, and drop what is about files.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nAdd: the service user refused when it adds, changes or deletes a source; a tool that reads only its part; a copy replaced whole or not at all; a record type without a record kept; a run id of 600 characters cut to 512 in the trail of the reads; the same number of statements for 10 and 1,000 records.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nerp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:\n- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement\n- read(key) -> Optional[MaskedCopy], whole\n- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them\n- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first\n- update, delete and list: unsupported\nerp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.\nerp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.\nCopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/storage/copy backend/devops/tests/service/copy` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nerp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:\n- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement\n- read(key) -> Optional[MaskedCopy], whole\n- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them\n- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first\n- update, delete and list: unsupported\nerp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.\nerp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.\nCopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests of the API on PostgreSQL, the configuration and the environment overrides",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/**",
      "backend/devops/tests/conf/**",
      "backend/devops/tests/storage/platform/configuration/**",
      "backend/devops/tests/service/platform/configuration/**"
    ],
    "brief": "Convert the API tests to an application on a real PostgreSQL, started with its lifespan, and write the tests of the configuration.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, the rules of docs/specs/03-technical/data-model/README.md.\n\n- A record written is still read once the application is stopped and started again, and nothing is written below data/.\n- A NUL in a body, a query, a path or the company header, a company id of 129 characters and a refresh run id of 129 characters answer 422, the text never quoted.\n- openapi-before.json stays as it is, and the document equals it.\n- GET /v1/budget-notices gives the same page as before, and the endpoint calls the service.\n- app.yaml has the database section with every default, and no path below data/.\n- No folder passes five Python files.\n\nInterface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets <section>.<field> from each ERP__<SECTION>__<FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.\nerp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.\nerp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.\nerp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.\nSETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.\nerp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.\nThe services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/api backend/devops/tests/conf backend/devops/tests/storage/platform/configuration` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets <section>.<field> from each ERP__<SECTION>__<FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.\nerp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.\nerp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.\nerp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.\nSETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.\nerp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.\nThe services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Tests of the plans and the answer times on 100,000 rows",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/performance/**"
    ],
    "brief": "Measure the service on tables of 100,000 rows, filled once for the module with the owner user, then analysed.\n\nSpecifications: D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md, docs/specs/05-non-functional/performance.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md.\n\n- For each list, count and sum of the repositories below, capture the statements run and ask PostgreSQL for their plan: each uses an index. The vulnerability cases are left out, since their page says their lists need none. The facets of the unfiltered list of requests read every row by nature: check that they are one statement, and their time.\n- For each GET route that lists, counts or sums, 95 % of 100 calls through the application answer within 300 ms. GitHub is the stand-in server of the tests.\n- Spare the machine: one container, one filling, and everything removed at the end.\n\nInterface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database, statements (count, reset()).\nerp_devops.api.app.AppFactory(config: DevOpsConfig).build() -> FastAPI, with config.database: DatabaseConfig and config.intake.secrets_dir.\nEvery repository takes (database: Database). Methods measured:\n- RequestRepository: list(ListingQuery), read_counts(ListingQuery), read_reported(request, company), list_reporters(request), read_waiting(), list_ticket_filings(tickets), list_feature_filings(features)\n- RequestStatusRepository: list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(ListingQuery), read_company_counts(ListingQuery), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), list_comments(request, company), list_webhooks(request)\n- RequestVoteRepository: list(int), read_vote_count(request), list_tallies(requests, company), list_lines(ListingQuery), read_line_counts(ListingQuery)\n- DevOpsAgentRepository: list(int), list_request_numbers(offset, limit), read_request_count(), list_costs(requests, eur_per_usd), read_cost_total(request, eur_per_usd), list_quality_totals(period_from, period_to)\n- AuditRepository: list(AuditQuery), read_count(AuditQuery)\n- BudgetRepository: list(int), list_notices((offset, limit)), read_notice_count(), list_request_notices(request)\n- CopyRepository: read_part(run_id, tool, page), list_copy_reads(run_id)\nListingQuery(view, company, filters, offset, limit) is in erp_models.paging.listing_query.",
    "done_when": "`uv run --package devops pytest --collect-only -q backend/devops/tests/performance` fails only on the modules of the interface not written yet.",
    "interface": "Fixtures of backend/devops/tests/conftest.py: postgres_server (session), database_config, secrets_dir, database, statements (count, reset()).\nerp_devops.api.app.AppFactory(config: DevOpsConfig).build() -> FastAPI, with config.database: DatabaseConfig and config.intake.secrets_dir.\nEvery repository takes (database: Database). Methods measured:\n- RequestRepository: list(ListingQuery), read_counts(ListingQuery), read_reported(request, company), list_reporters(request), read_waiting(), list_ticket_filings(tickets), list_feature_filings(features)\n- RequestStatusRepository: list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(ListingQuery), read_company_counts(ListingQuery), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), list_comments(request, company), list_webhooks(request)\n- RequestVoteRepository: list(int), read_vote_count(request), list_tallies(requests, company), list_lines(ListingQuery), read_line_counts(ListingQuery)\n- DevOpsAgentRepository: list(int), list_request_numbers(offset, limit), read_request_count(), list_costs(requests, eur_per_usd), read_cost_total(request, eur_per_usd), list_quality_totals(period_from, period_to)\n- AuditRepository: list(AuditQuery), read_count(AuditQuery)\n- BudgetRepository: list(int), list_notices((offset, limit)), read_notice_count(), list_request_notices(request)\n- CopyRepository: read_part(run_id, tool, page), list_copy_reads(run_id)\nListingQuery(view, company, filters, offset, limit) is in erp_models.paging.listing_query.",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Tests of the locale and of the removed volumes in the chart, Compose and the image",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/infra/helm/devops/**",
      "tests/infra/compose/devops/**",
      "backend/devops/tests/image/test_dockerfile.py"
    ],
    "brief": "Test what the deployments must now say.\n\nSpecifications: the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.\n\n- The chart and the devops profile of Compose create the database with the built-in locale C.UTF-8, in UTF-8, with the same variable.\n- The chart mounts no volume for the sources or the copies, and its values name no source claim. Compose has no devops-data volume. The image makes no data folder.\n- On the started stack, the database's provider is builtin and its locale C.UTF-8, and a record written is still there once the containers are replaced.\n- tests/infra/helm/devops/database is at five files: change them, add none.\n\nInterface (the tests and the code meet on it): No Python module. The variable is POSTGRES_INITDB_ARGS with the value --encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8, on the database of infra/helm/charts/devops/templates/database-statefulset.yaml and on the service devops-database of infra/compose/compose.yaml. Removed: source and copies of the chart's deployment, source of its values.yaml, devops-data of Compose, data of backend/devops/Dockerfile.",
    "done_when": "`uv run pytest --collect-only -q tests/infra/helm/devops tests/infra/compose/devops` passes, and the new tests fail on today's files.",
    "interface": "No Python module. The variable is POSTGRES_INITDB_ARGS with the value --encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8, on the database of infra/helm/charts/devops/templates/database-statefulset.yaml and on the service devops-database of infra/compose/compose.yaml. Removed: source and copies of the chart's deployment, source of its values.yaml, devops-data of Compose, data of backend/devops/Dockerfile.",
    "wave": 1
  },
  {
    "id": "K15",
    "title": "The database section, and the file paths out of the configuration models",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/configuration/**"
    ],
    "brief": "Write DatabaseConfig, put it in DevOpsConfig in the place of store, and remove StoreConfig and every file path of the stores, with their exceptions. Follow AGENT.md, Pydantic models. No password is ever a field: the keys name files of the secrets folder.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.\n\nThe code of backend/devops that reads the removed fields is converted by later tasks: its errors are expected. Only the configuration part of the interface is yours.\n\nInterface (the tests and the code meet on it): erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid<Field>.\nDevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.\nRemoved fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/configuration -n 2` and `uv run mypy backend/models/src` pass.",
    "interface": "erp_models.configuration.platform.database.DatabaseConfig, a frozen section like its neighbours, every field with a default: host str = localhost, port int 1..65535 = 5432, name = devops, owner_user = devops-owner, service_user = devops-service, loader_user = devops-loader, owner_password_key = database/owner-password, service_password_key = database/service-password, pool_size int 1..100 = 10, pool_timeout_s int 1..300 = 10, connect_timeout_s int 1..300 = 10. Whole-number text is accepted for the numbers, since the environment gives text. Exceptions: SEInvalidDatabaseConfigException and SEDatabaseConfigInvalid<Field>.\nDevOpsConfig: database: DatabaseConfig in the place of store. StoreConfig and its exceptions are removed.\nRemoved fields, with their exceptions: intake.records_dir; copies.source_dir, copies_dir, audit_path; request_status statuses_path, notices_path, webhooks_path, votes_path, comments_path, ratings_path, offer_choices_path; vulnerability_cases.cases_path, notices_path.",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "The models of the queries, the counts and the totals",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/paging/listing_query.py",
      "backend/models/src/erp_models/paging/listing_counts.py",
      "backend/models/src/erp_models/paging/exceptions/**",
      "backend/models/src/erp_models/records/agent/quality_totals.py",
      "backend/models/src/erp_models/records/agent/exceptions/**",
      "backend/models/src/erp_models/records/request/vote/tally.py",
      "backend/models/src/erp_models/records/request/vote/exceptions/**",
      "backend/models/src/erp_models/records/request/intake/filing.py",
      "backend/models/src/erp_models/records/request/intake/exceptions/**"
    ],
    "brief": "Write the models that the repositories take and return, so that the database filters, sorts, pages, counts and sums. Follow AGENT.md, Pydantic models: a description and a validator with its own exception for each field.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nInterface (the tests and the code meet on it): erp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid<Field>.\nerp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid<Field>.\nerp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.\nerp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.\nerp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.\nThe last three have the exceptions SEInvalid<Model>Exception and SE<Model>Invalid<Field>.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/paging backend/models/tests/records/agent/test_quality_totals.py backend/models/tests/records/request/vote backend/models/tests/records/request/intake -n 2` passes.",
    "interface": "erp_models.paging.listing_query.ListingQuery(FrozenErpModel): view: Optional[ReadView] = None, company: Optional[CompanyId] = None, filters: Dict[str, str] = {}, offset: int >= 0 = 0, limit: int 1..200 = 50. Exceptions SEInvalidListingQueryException, SEListingQueryInvalid<Field>.\nerp_models.paging.listing_counts.ListingCounts(FrozenErpModel): total: int >= 0 = 0, facets: Dict[str, Dict[str, int]] = {}. Exceptions SEInvalidListingCountsException, SEListingCountsInvalid<Field>.\nerp_models.records.request.vote.tally.RequestVoteTally(FrozenErpModel): request int >= 1, votes int >= 0 = 0, voted bool = False.\nerp_models.records.request.intake.filing.IntakeFiling(FrozenErpModel): ticket Optional[int] >= 1 = None, feature Optional[int] >= 1 = None, reporters int >= 0 = 0.\nerp_models.records.agent.quality_totals.QualityTotals(FrozenErpModel): kind: Optional[str] = None (None is the whole period); integers >= 0 with default 0: run_count, case_count, approval_known, approval_yes, triage_known, ship_known, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs; triage_median_h and ship_median_h: Optional[float] = None.\nThe last three have the exceptions SEInvalid<Model>Exception and SE<Model>Invalid<Field>.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "The scanners of the tables, the migrated database and the rights",
    "agent": "implementer",
    "depends_on": [
      "K04"
    ],
    "files": [
      "tests/conventions/sql_tables/service_tables.py",
      "tests/conventions/sql_tables/sql_table_scanner.py",
      "tests/conventions/sql_database/convention_database.py",
      "tests/conventions/sql_database/sql_database_scanner.py",
      "tests/conventions/data_model/data_model_scanner.py",
      "tests/conventions/data_model/database_table.py",
      "tests/conventions/helpers.py",
      "tests/conventions/convention_scanner.py",
      "tests/conventions/logs/silent_functions/silent_function_scanner.py"
    ],
    "brief": "Write the scanners that compare the page, the SQLAlchemy tables and the migrated database.\n\nSpecifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, docs/specs/03-technical/data-model/README.md, docs/specs/03-technical/data-model/devops-database.md.\n\n- DataModelScanner already reads the page: give it a public tables() and add to DatabaseTable the cells Empty and Rule of each column and the ticket of Built by.\n- helpers.py: add tables and migrations to the folders of the storage areas of devops (source and tests) in DOMAIN_AREAS.\n- convention_scanner.py and silent_function_scanner.py: accept, in storage/migrations/versions/ only, the module-level revision, down_revision, branch_labels, depends_on, upgrade and downgrade, which Alembic asks for. Nothing else.\n- ConventionDatabase starts the server with erp_testing.postgres.postgres_container.PostgresContainer, which T1.54 writes, on the image that infra/compose/compose.yaml pins. It adds only the roles and the databases: no docker command is written here. The devops tests have their own support, because closed code may not use erp_testing. Without docker, fail with a clear message, locally as in the CI: never skip.\n\nInterface (the tests and the code meet on it): tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below <package>.storage.tables is imported, from <package>.storage.tables.base.TableBase.\ntests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.\ntests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).\ntests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].\nThe migrations are run with <package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'\n- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) <= 5242880\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'\n- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- set with `x`: (c IS NULL) = (x IS NULL)\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "done_when": "`uv run pytest tests/conventions/sql_tables/test_sql_table_scanner.py tests/conventions/sql_database/test_sql_database_scanner.py tests/conventions/migration_files tests/conventions/data_model tests/conventions/scanner -n 2` passes.",
    "interface": "tests.conventions.sql_tables.service_tables.ServiceTables(root: Path): services() -> List[str], the packages of the services with storage/tables/; metadata(package: str) -> MetaData, once every module below <package>.storage.tables is imported, from <package>.storage.tables.base.TableBase.\ntests.conventions.sql_tables.sql_table_scanner.SqlTableScanner(root: Path): differences(metadata: MetaData, page: str) -> List[str], page being the file name on docs/specs/03-technical/data-model; [] when equal. The tables of a ticket ('Built by') none of whose tables is in the code are left out.\ntests.conventions.sql_database.convention_database.ConventionDatabase, which holds a PostgresContainer made by the PostgresContainerFactory of erp_testing (T1.54): start() -> None, stop() -> None, create_database() -> Engine (owner user, with the roles service_user and loader_user).\ntests.conventions.sql_database.sql_database_scanner.SqlDatabaseScanner(root: Path): schema_differences(migrated: Engine, created: Engine) -> List[str], which compares the catalogues of a migrated database and of one made by metadata.create_all (columns, types, defaults, generated, storage, constraints, indexes), alembic_version left out; right_differences(migrated: Engine, page: str, service_user: str, loader_user: str) -> List[str].\nThe migrations are run with <package>.storage.migrations.migrator.Migrator(service_user: str, loader_user: str).migrate(connection: Connection) -> List[str].\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]'\n- one of a, b: c IN ('a', 'b') ; an object: jsonb_typeof(c) = 'object' ; 5 MiB at most: octet_length(c) <= 5242880\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; two capital letters: c ~ '^[A-Z]{2}$'\n- 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- set with `x`: (c IS NULL) = (x IS NULL)\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors' ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "wave": 2
  },
  {
    "id": "K18",
    "title": "The scanners of the queries, the endpoints and the file stores",
    "agent": "implementer",
    "depends_on": [
      "K05"
    ],
    "files": [
      "tests/conventions/sql_queries/sql_query_scanner.py",
      "tests/conventions/endpoint_repositories/endpoint_repository_scanner.py",
      "tests/conventions/file_stores/file_store_scanner.py"
    ],
    "brief": "Write the three scanners, with the AST, in the shape of tests/conventions/kebab_case/kebab_case_scanner.py. They read the services only: the shared libraries are the work of another ticket. No list of exceptions by file: a service that breaks the rule is fixed.\n\nSpecifications: D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.\n\nThe tests that run them on the repository pass only once devops is converted.\n\nInterface (the tests and the code meet on it): Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '<path>:<line> <reason>' texts, [] when clean.\ntests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).\nlists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: <parent>.', '- Rows of the keys given: <keys>.' (both need a where()), '- Aggregated rows: <group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.\ntests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().\ntests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).",
    "done_when": "`uv run pytest tests/conventions/sql_queries/test_sql_query_scanner.py tests/conventions/endpoint_repositories/test_endpoint_repository_scanner.py tests/conventions/file_stores/test_file_store_scanner.py -n 2` passes.",
    "interface": "Each scanner takes root: Path, reads the services of service_folders(root) with the AST, and returns sorted '<path>:<line> <reason>' texts, [] when clean.\ntests.conventions.sql_queries.sql_query_scanner.SqlQueryScanner, on storage/ but storage/tables/ and storage/migrations/: sql_texts() (text(), literal_column(), exec_driver_sql(), a string given to execute()); lists_without_limit(); tables_of_other_services() (an import of another package's storage.tables, or a Table() built in a repository).\nlists_without_limit reports a public method of a SqlRepository subclass that returns a List of rows it selects and calls limit() neither itself nor in a private helper it calls. It passes when its Notes hold one of these lines: '- Rows of one parent: <parent>.', '- Rows of the keys given: <keys>.' (both need a where()), '- Aggregated rows: <group>.' (needs a group_by()). A method whose List comes from its own argument, as an insert of several rows, passes.\ntests.conventions.endpoint_repositories.endpoint_repository_scanner.EndpointRepositoryScanner, on api/: repository_calls().\ntests.conventions.file_stores.file_store_scanner.FileStoreScanner, on storage/ and service/: file_stores() (an import of sqlite3 or aiosqlite, a path literal in .jsonl, .sqlite or .db, a file opened for writing or appending, write_text or write_bytes), and configured_paths() (a value of conf/app.yaml below data/).",
    "wave": 2
  },
  {
    "id": "K19",
    "title": "The database, the base of the SQL repositories and the storage errors",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/bases/database.py",
      "backend/devops/src/erp_devops/storage/bases/sql.py",
      "backend/devops/src/erp_devops/storage/bases/exceptions/**",
      "backend/devops/src/erp_devops/storage/tables/__init__.py",
      "backend/devops/src/erp_devops/storage/tables/base.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/**",
      "backend/devops/src/erp_devops/storage/github/exceptions/**"
    ],
    "brief": "Write the asynchronous engine (SQLAlchemy with psycopg) with its pool, the transactions, the base of the repositories, the declarative base of the tables, and the new errors. The migrator, DatabaseJob and the fixtures of the interface belong to other tasks.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\n- The passwords are read from the secrets folder when the pool opens, without the line break that ends the file (create-users.sh drops it too). Neither they nor the values of a statement are ever logged or shown in an error (hide_parameters).\n- The open transaction is kept in a ContextVar of the instance.\n- JsonLinesRepository and its errors stay until the API task removes them.\n- No Any and no object in an annotation, no SQL as text.\n\nInterface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- async migrate() -> List[str]: not here, see DatabaseJob\n- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task\n- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).\nerp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).\nerp_devops.storage.tables.base.TableBase(DeclarativeBase).\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.\nNew storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).",
    "done_when": "`uv run mypy backend/devops/src/erp_devops/storage/bases backend/devops/src/erp_devops/storage/tables` reports nothing in these files, and the tests of backend/devops/tests/storage/bases that need no migration pass.",
    "interface": "erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- async migrate() -> List[str]: not here, see DatabaseJob\n- transaction() -> AsyncContextManager[None]: for services; nested calls join the open one, per asyncio task\n- connection() -> AsyncContextManager[AsyncConnection]: for repositories; joins the open transaction or opens and commits its own\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError (file database_errors.py). connection() turns an SQLAlchemy error into NotAnswering (cannot connect, timeout) or Refused (the rest).\nerp_devops.storage.bases.sql.SqlRepository[RecordT, KeyT, CreateT, ChangeT, QueryT](BaseRepository[...]): __init__(database: Database, logger: Optional[Logger] = None); attribute database; private async helpers _all(statement) -> List[RowMapping], _one(statement) -> Optional[RowMapping], _run(statement) -> int (rows changed).\nerp_devops.storage.tables.base.TableBase(DeclarativeBase).\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.\nNew storage errors, each in the existing family of its entity and exported by its package: SERequestStatusTicketMissingError, SERequestOfferChoiceAlreadyStoredError (request status family), SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError (vote family), SEVulnerabilityCaseAlreadyStoredError (case family).",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "The models refuse the NUL character and the ids that are too long",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K16"
    ],
    "files": [
      "backend/models/src/erp_models/base/**",
      "backend/models/src/erp_models/ids/**",
      "backend/models/src/erp_models/records/**",
      "backend/models/src/erp_models/schema/requests/**"
    ],
    "brief": "Write the guard once, call it from ErpModel, and move every model of records/ and schema/requests/ that extends BaseModel to ErpModel or FrozenErpModel, its configuration, fields, descriptions and validators unchanged: the OpenAPI document must not change.\n\nSpecifications: the rules of docs/specs/03-technical/data-model/README.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nA model that today accepts unknown keys keeps doing so. Check that each package importing these models still passes its tests.\n\nInterface (the tests and the code meet on it): erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.\nerp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.\nerp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.\nerp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.\nerp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests -n 2` passes but for the files other tasks of this plan own, and `uv run mypy backend/models/src` passes.",
    "interface": "erp_models.base.text_guard.TextGuard: refuse_nul(value: JsonValue) -> JsonValue, a static method that walks lists and mappings (keys included), lets any other object pass, returns the value unchanged, and raises SETextGuardNulCharacter.\nerp_models.base.exceptions: SEInvalidTextGuardException, SETextGuardNulCharacter (file text_guard_exceptions.py). The message never quotes the text.\nerp_models.base.erp_model.ErpModel: a model validator in mode before that calls the guard. Every model of erp_models.records and erp_models.schema.requests extends ErpModel or FrozenErpModel with its configuration kept, or is a RootModel whose validator calls the guard.\nerp_models.ids.company_id.CompanyId: VALUE_MAX: ClassVar[int] = 128, a longer value raises its existing invalid-value exception.\nerp_models.schema.requests.copy.refresh.RefreshRequest: RUN_ID_MAX: ClassVar[int] = 128, a longer run_id raises its existing run-id exception.",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "The environment overrides and the configuration file of devops",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/platform/configuration.py",
      "backend/devops/conf/app.yaml"
    ],
    "brief": "The chart and Compose already set ERP__DATABASE__<FIELD>, and devops does not read them: apply them over the file. Write the database section in app.yaml with every default, and remove the store section and every path below data/.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.\n\ndevops is closed: write it without importing or copying erp_config.\n\nInterface (the tests and the code meet on it): erp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets <section>.<field> from each ERP__<SECTION>__<FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/conf backend/devops/tests/storage/platform/configuration backend/devops/tests/service/platform/configuration -n 2` passes.",
    "interface": "erp_devops.storage.platform.configuration.ConfigurationRepository(path: Path, environment: Optional[Mapping[str, str]] = None, logger: Optional[Logger] = None): read(None) gives the file, then sets <section>.<field> from each ERP__<SECTION>__<FIELD> of the environment (os.environ by default). A name without exactly a section and a field is ignored with a WARNING, and no value is logged. ConfigurationService is unchanged.",
    "wave": 3
  },
  {
    "id": "K22",
    "title": "The tables of the requests",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/tables/request/**"
    ],
    "brief": "Write the twelve tables of the requests, column by column as docs/specs/03-technical/data-model/devops-database.md gives them: types, emptiness, defaults, checks, keys, foreign keys (deleted with their parent where the page says so) and indexes. devops.triage is left to T1.55.\n\nSpecifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.\n\nOne class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.\n\nInterface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.request:\n- ticket.user_ticket.UserTicketTable, ticket.user_ticket_history.UserTicketHistoryTable\n- submission.request.RequestTable, submission.screenshot.RequestScreenshotTable, submission.screenshot_region.RequestScreenshotRegionTable\n- notice.notice.RequestNoticeTable, notice.webhook.RequestWebhookTable\n- feedback.comment.RequestCommentTable, feedback.rating.RequestRatingTable, feedback.offer_choice.RequestOfferChoiceTable\n- vote.vote.RequestVoteTable, vote.vote_history.RequestVoteHistoryTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1\n- one of a, b: c IN ('a', 'b') ; 5 MiB at most: octet_length(c) <= 5242880 ; like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$'\n- default v: a server default ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "done_when": "SqlTableScanner lists no difference for these twelve tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.",
    "interface": "Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.request:\n- ticket.user_ticket.UserTicketTable, ticket.user_ticket_history.UserTicketHistoryTable\n- submission.request.RequestTable, submission.screenshot.RequestScreenshotTable, submission.screenshot_region.RequestScreenshotRegionTable\n- notice.notice.RequestNoticeTable, notice.webhook.RequestWebhookTable\n- feedback.comment.RequestCommentTable, feedback.rating.RequestRatingTable, feedback.offer_choice.RequestOfferChoiceTable\n- vote.vote.RequestVoteTable, vote.vote_history.RequestVoteHistoryTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1\n- one of a, b: c IN ('a', 'b') ; 5 MiB at most: octet_length(c) <= 5242880 ; like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; 1 to 64 letters, digits or hyphens: c ~ '^[A-Za-z0-9-]{1,64}$'\n- each like SC01: array_position(c, NULL) IS NULL AND array_to_string(c, ',') ~ '^(SC[0-9]{2}(,SC[0-9]{2})*)?$'\n- default v: a server default ; stored uncompressed: STORAGE EXTERNAL, set by a DDL event after create. Any other words are no constraint.",
    "wave": 4
  },
  {
    "id": "K23",
    "title": "The tables of the agents, the audit, the budgets and the vulnerability cases",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/tables/agent/**",
      "backend/devops/src/erp_devops/storage/tables/platform/**",
      "backend/devops/src/erp_devops/storage/tables/spend/**",
      "backend/devops/src/erp_devops/storage/tables/github/**"
    ],
    "brief": "Write the twelve tables, column by column as docs/specs/03-technical/data-model/devops-database.md gives them: types, emptiness, defaults, checks, keys, foreign keys and indexes, with their conditions.\n\nSpecifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.\n\nOne class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.\n\nInterface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables:\n- agent.run.AgentRunTable, agent.run_request.AgentRunRequestTable, agent.run_read.AgentRunReadTable, agent.run_write.AgentRunWriteTable, agent.right.AgentRightTable\n- platform.audit_entry.AuditEntryTable\n- spend.budget.RequestBudgetTable, spend.budget_history.RequestBudgetHistoryTable, spend.budget_notice.BudgetNoticeTable\n- github.vulnerability_case.VulnerabilityCaseTable, github.vulnerability_case_history.VulnerabilityCaseHistoryTable, github.vulnerability_notice.VulnerabilityNoticeTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]' ; one of a, b: c IN ('a', 'b')\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- set with `x`: (c IS NULL) = (x IS NULL) ; default v: a server default. Any other words are no constraint.",
    "done_when": "SqlTableScanner lists no difference for these twelve tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.",
    "interface": "Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables:\n- agent.run.AgentRunTable, agent.run_request.AgentRunRequestTable, agent.run_read.AgentRunReadTable, agent.run_write.AgentRunWriteTable, agent.right.AgentRightTable\n- platform.audit_entry.AuditEntryTable\n- spend.budget.RequestBudgetTable, spend.budget_history.RequestBudgetHistoryTable, spend.budget_notice.BudgetNoticeTable\n- github.vulnerability_case.VulnerabilityCaseTable, github.vulnerability_case_history.VulnerabilityCaseHistoryTable, github.vulnerability_notice.VulnerabilityNoticeTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B: c BETWEEN A AND B ; from 0 to `x`: c BETWEEN 0 AND x ; not before `x`: c >= x\n- A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; no space: c !~ '[[:space:]]' ; one of a, b: c IN ('a', 'b')\n- like 3.4.0: c ~ '^[0-9]+[.][0-9]+[.][0-9]+$' ; like owner/name: c ~ '^[^/[:space:]]+/[^/[:space:]]+$' ; 1 to 128 letters, digits, . _ : -: c ~ '^[A-Za-z0-9._:-]{1,128}$'\n- set with `x`: (c IS NULL) = (x IS NULL) ; default v: a server default. Any other words are no constraint.",
    "wave": 4
  },
  {
    "id": "K24",
    "title": "The tables of the masked copies and of the source data",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/tables/copy/**"
    ],
    "brief": "Write the seven tables, column by column as docs/specs/03-technical/data-model/devops-database.md gives them. company_source is in the schema source, the others in devops.\n\nSpecifications: that page and D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md.\n\nOne class per file, at most five files per folder, no relationship between the classes. A table's docstring gives its attributes.\n\nInterface (the tests and the code meet on it): Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.copy:\n- masked.copy.MaskedCopyTable, masked.record.MaskedCopyRecordTable, masked.log.MaskedCopyLogTable, masked.event.MaskedCopyEventTable, masked.metric.MaskedCopyMetricTable\n- read.CopyReadTable, company_source.CompanySourceTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; one of a, b: c IN ('a', 'b')\n- two capital letters: c ~ '^[A-Z]{2}$' ; an object: jsonb_typeof(c) = 'object' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors'. Any other words are no constraint.",
    "done_when": "SqlTableScanner lists no difference for these seven tables (`uv run pytest tests/conventions/sql_tables/test_sql_tables.py` names none of them), once K17 is integrated; `uv run mypy backend/devops/src/erp_devops/storage/tables` passes.",
    "interface": "Each class extends erp_devops.storage.tables.base.TableBase, names its columns as the page, and sits below erp_devops.storage.tables.copy:\n- masked.copy.MaskedCopyTable, masked.record.MaskedCopyRecordTable, masked.log.MaskedCopyLogTable, masked.event.MaskedCopyEventTable, masked.metric.MaskedCopyMetricTable\n- read.CopyReadTable, company_source.CompanySourceTable\nOne CheckConstraint per column, named <table>_<column>_check, its rules joined by AND in the order of the page. SQL of each rule, c being the column:\n- N or more: c >= N ; A to B characters: char_length(c) BETWEEN A AND B ; not empty: char_length(c) >= 1 ; one of a, b: c IN ('a', 'b')\n- two capital letters: c ~ '^[A-Z]{2}$' ; an object: jsonb_typeof(c) = 'object' ; each not empty: array_position(c, NULL) IS NULL AND array_position(c, '') IS NULL\n- default v: a server default ; computed from document and stored: a stored Computed, document ->> 'country' and document -> 'sectors'. Any other words are no constraint.",
    "wave": 4
  },
  {
    "id": "K25",
    "title": "The migrations, and the job that migrates and opens the database",
    "agent": "implementer",
    "depends_on": [
      "K01",
      "K17",
      "K22",
      "K23",
      "K24"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/migrations/**",
      "backend/devops/src/erp_devops/service/jobs/database_job.py",
      "backend/devops/src/erp_devops/service/factories/database_job.py"
    ],
    "brief": "Write the first migration, which creates the two schemas, the 31 tables and the rights of the service and loader users as docs/specs/03-technical/data-model/devops-database.md gives them, the migrator and the job of the lifespan.\n\nSpecifications: that page, the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md.\n\n- The revision is storage/migrations/versions/v0001_first_tables.py. It writes every table out with Alembic's operations, never from the metadata, so that a later change of a table does not change it.\n- Run Alembic from the code with EnvironmentContext, with no env.py, no ini file and no command line. The names of the two users reach the revision through the attributes of the Alembic configuration, quoted as identifiers.\n- Take the advisory lock first, set a lock timeout, and run in one transaction.\n- The owner's connection is closed before the pool opens. Its password is read as the pool reads its own, without the line break that ends the file, with the same code.\n\nInterface (the tests and the code meet on it): erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- transaction() -> AsyncContextManager[None]; connection() -> AsyncContextManager[AsyncConnection]\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError.\nerp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.\nerp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.\nerp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/bases backend/devops/tests/storage/migrations backend/devops/tests/service/jobs/test_database_job.py backend/devops/tests/service/factories/test_database_job.py -n 2` and `uv run pytest tests/conventions/sql_tables tests/conventions/sql_database tests/conventions/migration_files -n 2` pass.",
    "interface": "erp_devops.storage.bases.database.Database(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None)\n- engine: Optional[AsyncEngine], None until open and after close\n- async open() -> None: pool with the service user; async close() -> None: safe twice\n- transaction() -> AsyncContextManager[None]; connection() -> AsyncContextManager[AsyncConnection]\nerp_devops.storage.bases.exceptions: SEDatabaseError, SEDatabaseNotOpenError, SEDatabaseNotAnsweringError, SEDatabaseRefusedError, SEDatabaseMigrationError.\nerp_devops.storage.migrations.migrator.Migrator(service_user: str, loader_user: str, logger: Optional[Logger] = None): migrate(connection: Connection) -> List[str], the revisions applied now, [] when none. It takes an advisory lock, and its version table is devops.alembic_version.\nerp_devops.service.jobs.database_job.DatabaseJob(AsyncRunnable): __init__(config: DatabaseConfig, secrets_dir: Path, database: Optional[Database] = None, logger: Optional[Logger] = None); attribute database. initialize() migrates with the owner user on its own connection, then opens the pool. run() waits until closed. close() closes the pool.\nerp_devops.service.factories.database_job.DatabaseJobFactory(config: DatabaseConfig, secrets_dir: Path, logger: Optional[Logger] = None).create() -> DatabaseJob.\nerp_models.configuration.platform.database.DatabaseConfig: host, port, name, owner_user, service_user, loader_user, owner_password_key, service_password_key, pool_size, pool_timeout_s, connect_timeout_s.",
    "wave": 5
  },
  {
    "id": "K26",
    "title": "The request repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K16",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/request.py"
    ],
    "brief": "Convert RequestRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nsub_issue_linked is the column linked_to_feature. The total and the facets are one statement (grouping sets). Each public method starts with its INFO log, and no text, company or reporter is logged. A list without a limit has the Notes line '- Rows of one parent: ...' or '- Rows of the keys given: ...'. Its callers are converted by later tasks.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:\n- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored\n- read(key) -> Optional[IntakeRecord], with its screenshot\n- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id\n- delete: unsupported\n- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows\n- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company\n- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id\n- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report\n- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature\n- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket\nerp_devops.storage.request.exceptions is unchanged for this repository.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/request -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, ListingQuery]:\n- create(payload) -> IntakeRecord: the submission, its image and its regions in one transaction; a submission already stored is returned as stored\n- read(key) -> Optional[IntakeRecord], with its screenshot\n- update(key, change) -> IntakeRecord: changes only the progress (feature, ticket, advisory, link, filed) and changed_at, and never erases a step already stored; a ticket number with its id adds the user_ticket row, once. Raises SERequestIntakeRecordUnwritableError for an unknown submission or a ticket number without its id\n- delete: unsupported\n- list(query: ListingQuery) -> List[IntakeRecord]: one page without screenshots, by submission id, or last changed first for ReadView.RECENTLY_CHANGED; filters state, company, kind (any state but Active gives nothing)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, company, kind of the filtered rows\n- read_reported(request: int, company: CompanyId) -> Optional[IntakeRecord]: the first public submission of the company\n- list_reporters(request: int) -> List[IntakeRecord]: the public submissions of a ticket, by submission id\n- read_waiting() -> Optional[IntakeRecord]: the first one neither filed nor a security report\n- list_ticket_filings(tickets: List[int]) -> List[IntakeFiling]: per ticket, its submissions that are no security report, and its first feature\n- list_feature_filings(features: List[int]) -> List[IntakeFiling]: per feature, its first ticket\nerp_devops.storage.request.exceptions is unchanged for this repository.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "wave": 6
  },
  {
    "id": "K27",
    "title": "The request status repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K16",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/status.py"
    ],
    "brief": "Convert RequestStatusRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nEach public method starts with its INFO log, and no company, reporter, reason or text is logged. A list without a limit has the Notes line '- Rows of one parent: ...'. A total and its facets are one statement. Its callers are converted by later tasks.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:\n- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row\n- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked\n- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported\n- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after\n- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int\n- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts\n- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer\n- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)\n- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)\nlist_latest is removed.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/status -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.status.RequestStatusRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestStatus, int, RequestStatus, NoPayload, int]:\n- create(payload) -> RequestStatus: the ticket's current status and its history row; SERequestStatusTicketMissingError when the ticket has no row\n- read(key) -> Optional[RequestStatus]: None until the first change; read_for_update(key), the same with the row locked\n- list(query: int) -> List[RequestStatus]: the past of one request, oldest first; update and delete: unsupported\n- list_planned(release: str, after: int, limit: int) -> List[RequestStatus]: by number, above after\n- list_declined(offset: int, limit: int) -> List[RequestStatus]: last declined first; read_declined_count() -> int\n- list_company_items(query: ListingQuery) -> List[RequestStatusItem]: the public submissions of query.company, last changed first, or by status change, newest first and unchanged last, for ReadView.RECENTLY_CHANGED; filters state and status; read_company_counts(query) -> ListingCounts\n- create_notice(notice), create_notices(notices: List[RequestNotice]) -> List[RequestNotice] in one statement; list_notices(company: CompanyId, channel: NoticeChannel, offset: int, limit: int) -> List[RequestNotice], newest first; read_notice_count(company, channel) -> int; read_offer_notice(request: int, company: CompanyId) -> Optional[RequestNotice], the newest app offer\n- create_webhook(webhook), create_webhooks(webhooks: List[RequestWebhook]) -> List[RequestWebhook], list_webhooks(request)\n- create_comment, list_comments(request, company), create_rating (the last wins), read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError the second time)\nlist_latest is removed.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "wave": 6
  },
  {
    "id": "K28",
    "title": "The vote repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K16",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/vote.py"
    ],
    "brief": "Convert RequestVoteRepository to SqlRepository, on the tables of erp_devops.storage.tables.request.vote. The primary key decides between two votes sent at once: insert, or change the row only when its state differs.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nEach public method starts with its INFO log, and no company is logged. A list without a limit has the Notes line '- Rows of one parent: ...' or '- Rows of the keys given: ...'. Its callers are converted by later tasks.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:\n- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row\n- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int\n- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]\n- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int\nListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request/vote -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.vote.RequestVoteRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestVote, Tuple[int, CompanyId], RequestVote, NoPayload, int]:\n- create(payload) -> RequestVote: the vote as it stands and its history row; SERequestVoteAlreadyStoredError when it is already in that state, SERequestVoteTicketMissingError when the ticket has no row\n- read(key), list(query: int), the counted votes oldest first; update and delete: unsupported; read_vote_count(request: int) -> int\n- list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally]\n- list_lines(query: ListingQuery) -> List[RequestVote]: the votes of query.company, oldest first, newest first for RECENTLY_CHANGED, counted only for OPEN_COUNTED; filters state, request, company; read_line_counts(query) -> ListingCounts with these facets; read_dated_count(query, since: datetime, until: datetime) -> int\nListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "wave": 6
  },
  {
    "id": "K29",
    "title": "The agent run and right repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K09",
      "K16",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/agent/devops_agent.py"
    ],
    "brief": "Convert DevOpsAgentRepository to SqlRepository, on the tables of erp_devops.storage.tables.agent. Read backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py and kpi_calculator.py first: list_quality_totals does their grouping, sums and medians in the database.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nThe reads and the writes of several runs are one statement each. Each public method starts with its INFO log, and no reference is logged. A list without a limit has the Notes line '- Rows of one parent: ...', '- Rows of the keys given: ...' or '- Aggregated rows: ...'.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:\n- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id\n- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported\n- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)\n- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int\n- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run\n- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/agent -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int]:\n- create(payload) -> DevOpsAgentRun: the run, its reads, its writes and the last start of its request in one transaction; SEDevOpsAgentRunAlreadyStoredError for a known run id\n- read(key); list(query: int) -> List[DevOpsAgentRun], the runs of one request in recorded order; update and delete: unsupported\n- create_right(right) (the last wins), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str)\n- list_request_numbers(offset: int, limit: int) -> List[int], the last run first; read_request_count() -> int\n- list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], in recorded order, each run rounded to two decimals, half up; read_cost_total(request: int, eur_per_usd: Decimal) -> Decimal, the sum of the rounded runs, 0.00 without a run\n- list_quality_totals(period_from: datetime, period_to: datetime) -> List[QualityTotals]: the whole period first (kind None), then each kind by name. run_count counts the runs by work_kind, else workflow. The other figures count one case per repository and request, under the rules of EvaluationSetBuilder: the first run that states a fact gives it, a request without requested_at is left out, the rejected candidates are known when a run states first_candidate_passed or rejected one\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.",
    "wave": 6
  },
  {
    "id": "K30",
    "title": "The audit repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/platform/audit.py"
    ],
    "brief": "Convert AuditRepository to SqlRepository, on erp_devops.storage.tables.platform.audit_entry. The column entry_id is a uuid, shown as 32 hexadecimal digits. The database refuses any change of an entry: the repository offers none.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nEach public method starts with its INFO log, and no subject is logged.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:\n- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/platform/audit -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.platform.audit.AuditRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[AuditEntry, RecordId, AuditEntry, NoPayload, AuditQuery]:\n- create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry] in one statement and in order; read(key), None for an id that is no 32 hexadecimal digits; list(query: AuditQuery) -> List[AuditEntry], one page, oldest first; read_count(query: AuditQuery) -> int; update and delete: unsupported",
    "wave": 6
  },
  {
    "id": "K31",
    "title": "The budget repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/spend/budget.py"
    ],
    "brief": "Convert BudgetRepository to SqlRepository, on the tables of erp_devops.storage.tables.spend. A notice is stored once by its primary key, never by a read before the write.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nEach public method starts with its INFO log. A list without a limit has the Notes line '- Rows of one parent: ...'.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:\n- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported\n- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned\n- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/spend -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.spend.budget.BudgetRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[RequestBudget, int, RequestBudget, NoPayload, int]:\n- create(payload) -> RequestBudget: the budget in force and its history row in one transaction; read(key); list(query: int), every version, oldest first; update and delete: unsupported\n- create_notice(notice) -> BudgetNotice: once per key, the stored one is returned the second time; create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice]: one statement, only the ones stored now are returned\n- read_notice(key: Tuple[int, BudgetNoticeKind, int, Decimal]); list_notices(query: Tuple[int, int]) -> List[BudgetNotice], (offset, limit), newest first; read_notice_count() -> int; list_request_notices(request: int) -> List[BudgetNotice], oldest first",
    "wave": 6
  },
  {
    "id": "K32",
    "title": "The vulnerability case repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K16",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/github/vulnerability/case.py"
    ],
    "brief": "Convert VulnerabilityCaseRepository to SqlRepository, on the tables of erp_devops.storage.tables.github. The partial unique index decides that a deadline alerts once.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nEach public method starts with its INFO log. A list without a limit has the Notes line '- Rows of one parent: ...'. The total and the facets are one statement.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:\n- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory\n- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported\n- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included\n- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after\n- history(key: str) -> List[VulnerabilityCase], oldest first\n- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/github/vulnerability/case -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nerp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[VulnerabilityCase, str, VulnerabilityCase, VulnerabilityCase, ListingQuery]:\n- create(payload) -> VulnerabilityCase, with its history row; SEVulnerabilityCaseAlreadyStoredError for a known advisory\n- read(key); read_for_update(key), the same with the row locked; update(key, change) -> VulnerabilityCase, with its history row; delete: unsupported\n- list(query: ListingQuery) -> List[VulnerabilityCase]: one page, newest reported first, newest changed first for ReadView.RECENTLY_CHANGED, neither closed nor disclosed for ReadView.OPEN; filters state, severity, advisory, exploited (True or False as text)\n- read_counts(query: ListingQuery) -> ListingCounts: the total and the facets state, advisory, severity, exploited, notification_sent_at, fix, disclosed_month, with the same texts as today, None included\n- list_alerted(after: str, limit: int) -> List[VulnerabilityCase]: the confirmed, fixed or disclosed cases, by advisory, above after\n- history(key: str) -> List[VulnerabilityCase], oldest first\n- create_notice(notice) -> VulnerabilityNotice; create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice]: one statement, a deadline already alerted is skipped, only the ones stored now are returned; list_notices(advisory: str) -> List[VulnerabilityNotice], oldest first\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "wave": 6
  },
  {
    "id": "K33",
    "title": "The masked copy repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/copy/copy.py"
    ],
    "brief": "Convert CopyRepository to SqlRepository, on the tables of erp_devops.storage.tables.copy. record_types keeps a type without a record.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nEach public method starts with its INFO log, and no value of a copy is logged. A list without a limit has the Notes line '- Rows of one parent: ...'.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository).\nerp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:\n- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement\n- read(key) -> Optional[MaskedCopy], whole\n- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them\n- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first\n- update, delete and list: unsupported",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/copy/copy -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository).\nerp_devops.storage.copy.copy.CopyRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]:\n- create(payload) -> MaskedCopy: replaces the copy of the run and its four parts in one transaction, each part in one statement\n- read(key) -> Optional[MaskedCopy], whole\n- read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy]: the copy with only what the tool asks: nothing for COPY_STATUS, the logs, the events, the metrics, or for COPY_BROWSE each record type with an empty list and the records of page when it is one of them\n- create_copy_read(read: CopyRead) -> CopyRead, a run id above 512 characters being cut; read_copy_read(run_id: RecordId) -> Optional[CopyRead], the last one; list_copy_reads(run_id: RecordId) -> List[CopyRead], oldest first\n- update, delete and list: unsupported",
    "wave": 6
  },
  {
    "id": "K34",
    "title": "The company source repository in PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K25"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/copy/company_source.py"
    ],
    "brief": "Convert CompanySourceRepository to SqlRepository, on erp_devops.storage.tables.copy.company_source. The hosting side loads this data with the loader user: the service only reads it.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, D591 docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md.\n\nEach public method starts with its INFO log, and nothing of the document is logged.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nerp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/copy/company_source -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nerp_devops.storage.copy.company_source.CompanySourceRepository(database: Database, logger: Optional[Logger] = None), a SqlRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]: read(key) -> Optional[CompanySource], with the errors it raises today for a missing or unreadable source; every other operation: unsupported.",
    "wave": 6
  },
  {
    "id": "K35",
    "title": "The request, USER ticket and USER feature services ask the database",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K20",
      "K26"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/src/erp_devops/service/github/user/feature.py",
      "backend/devops/src/erp_devops/service/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/service/bases/user_issue.py",
      "backend/models/src/erp_models/records/request/intake/query.py",
      "backend/models/src/erp_models/records/request/intake/exceptions/**"
    ],
    "brief": "Replace every loading of all the records by the query that answers it. The page, its total and its facets come from list and read_counts. USER tickets and features ask the filings of the issues GitHub gave, in one statement. Remove _public_records and, once nothing uses it, IntakeRecordQuery with its exceptions.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.\n\nNo transaction is open while GitHub is called. Never pass a logger when a class is created. The answers, the cursors and the logs at entry stay the same.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None): create, read, update, list(query: ListingQuery) -> List[IntakeRecord], read_counts(query: ListingQuery) -> ListingCounts, read_reported(request, company), list_reporters(request), read_waiting() -> Optional[IntakeRecord], list_ticket_filings(tickets: List[int]) -> List[IntakeFiling], list_feature_filings(features: List[int]) -> List[IntakeFiling].\nServices, database: Database added after the configurations, the repositories still optional after it:\n- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)\n- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)\n- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)\nTheir public methods, pages, cursors and facets are unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request/request backend/devops/tests/service/github/user -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.storage.request.request.RequestRepository(database: Database, logger: Optional[Logger] = None): create, read, update, list(query: ListingQuery) -> List[IntakeRecord], read_counts(query: ListingQuery) -> ListingCounts, read_reported(request, company), list_reporters(request), read_waiting() -> Optional[IntakeRecord], list_ticket_filings(tickets: List[int]) -> List[IntakeFiling], list_feature_filings(features: List[int]) -> List[IntakeFiling].\nServices, database: Database added after the configurations, the repositories still optional after it:\n- RequestService(intake, github, targets, database, requests=None, user_tickets=None, vulnerabilities=None, clock=None, logger=None)\n- UserTicketService(intake, github, database, user_tickets=None, requests=None, logger=None)\n- UserFeatureService(intake, github, database, user_tickets=None, requests=None, logger=None)\nTheir public methods, pages, cursors and facets are unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts; IntakeFiling(ticket, feature, reporters) in erp_models.records.request.intake.filing.",
    "wave": 7
  },
  {
    "id": "K36",
    "title": "The request status service asks the database",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K26",
      "K27",
      "K28"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/status.py"
    ],
    "brief": "Replace every loading of all the records by the query that answers it. A change locks the ticket with read_for_update, checks the transition, then writes the status, the notices and the webhooks in one Database.transaction(), the notices and the webhooks in one statement each. A release ships its planned requests batch by batch with list_planned.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.\n\nA second offer choice raises SERequestStatusOfferChoiceMadeError, also when two are sent at once. The answers, the cursors and the logs at entry stay the same.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nRequestStatusRepository(database): create (SERequestStatusTicketMissingError), read, read_for_update(key), list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(query: ListingQuery) -> List[RequestStatusItem], read_company_counts(query) -> ListingCounts, create_notice, create_notices(List[RequestNotice]), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), create_webhook, create_webhooks(List[RequestWebhook]), list_webhooks(request), create_comment, list_comments(request, company), create_rating, read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError).\nRequestVoteRepository(database): list(request: int) -> List[RequestVote], the counted votes.\nRequestRepository(database): read_reported(request, company) -> Optional[IntakeRecord], list_reporters(request) -> List[IntakeRecord].\nServices: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.\nListingQuery and ListingCounts are in erp_models.paging.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request/status -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nRequestStatusRepository(database): create (SERequestStatusTicketMissingError), read, read_for_update(key), list(int), list_planned(release, after, limit), list_declined(offset, limit), read_declined_count(), list_company_items(query: ListingQuery) -> List[RequestStatusItem], read_company_counts(query) -> ListingCounts, create_notice, create_notices(List[RequestNotice]), list_notices(company, channel, offset, limit), read_notice_count(company, channel), read_offer_notice(request, company), create_webhook, create_webhooks(List[RequestWebhook]), list_webhooks(request), create_comment, list_comments(request, company), create_rating, read_rating(request, company), read_offer_choice(request, company), create_offer_choice (SERequestOfferChoiceAlreadyStoredError).\nRequestVoteRepository(database): list(request: int) -> List[RequestVote], the counted votes.\nRequestRepository(database): read_reported(request, company) -> Optional[IntakeRecord], list_reporters(request) -> List[IntakeRecord].\nServices: RequestStatusService(config, intake, database, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None). Public methods unchanged, but list_declined(offset: int, limit: int) -> List[RequestStatus] and the new count_declined() -> int.\nListingQuery and ListingCounts are in erp_models.paging.",
    "wave": 7
  },
  {
    "id": "K38",
    "title": "The agent and audit services ask the database",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K29",
      "K30"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/agent/devops_agent.py",
      "backend/devops/src/erp_devops/service/platform/audit.py",
      "backend/devops/src/erp_devops/service/bases/auditing.py"
    ],
    "brief": "Store a run and its audit in one Database.transaction(): read the rights of the repository once, decide each read and write from them, and insert the entries in one statement. A change of right and its entry are one transaction too. The audit page is cut and counted by the database.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, the keys of docs/specs/03-technical/data-model/README.md (UUID of version 7), D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nPython 3.13 has no uuid7: build it from the time in milliseconds and random bits. A refused grant stays audited. The answers and the logs at entry stay the same.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDevOpsAgentRepository(database): create (SEDevOpsAgentRunAlreadyStoredError), read(key), list(query: int), create_right(right), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str).\nAuditRepository(database): create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry], read(key), list(query: AuditQuery) -> List[AuditEntry], one page, read_count(query: AuditQuery) -> int.\nerp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.\nServices: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/agent/devops_agent backend/devops/tests/service/platform/audit backend/devops/tests/service/bases/test_auditing.py -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDevOpsAgentRepository(database): create (SEDevOpsAgentRunAlreadyStoredError), read(key), list(query: int), create_right(right), read_right(key: Tuple[str, AgentPermission]), list_rights(repository: str).\nAuditRepository(database): create(payload), create_entries(entries: List[AuditEntry]) -> List[AuditEntry], read(key), list(query: AuditQuery) -> List[AuditEntry], one page, read_count(query: AuditQuery) -> int.\nerp_devops.service.bases.auditing.AuditingService(audit: AuditRepository, logger=None): _entry(...) builds an entry with an id of a UUID of version 7 as 32 hexadecimal digits; _record(...) stores one; both take the parameters _record has today.\nServices: DevOpsAgentService(database, devops_agent_repository=None, audit_repository=None, logger=None), AuditService(database, audits=None, logger=None). Public methods and answers unchanged. A run is audited with one read of the rights and one insert.",
    "wave": 7
  },
  {
    "id": "K39",
    "title": "The cost, budget and quality services ask the database",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K20",
      "K29",
      "K31"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/spend/cost.py",
      "backend/devops/src/erp_devops/service/spend/budget.py",
      "backend/devops/src/erp_devops/service/agent/quality.py",
      "backend/devops/src/erp_devops/service/agent/kpi_calculator.py",
      "backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py",
      "backend/models/src/erp_models/records/agent/evaluation_case.py",
      "backend/models/src/erp_models/records/agent/exceptions/**"
    ],
    "brief": "Page the requests, sum the costs and compute the quality in the database. The figures stay the same to the last decimal. Remove EvaluationSetBuilder and EvaluationCase, which the database replaces. The notices earned by an evaluation are one statement, and only the ones stored now are logged as sent.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nThe answers and the logs at entry stay the same.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nBudgetRepository(database): create, read, list(int), create_notice, create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice] (only the ones stored now), read_notice, list_notices(query: Tuple[int, int]), read_notice_count() -> int, list_request_notices(request: int).\nerp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.\nerp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.\nerp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.\nerp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.\nDevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.\nRemoved: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/spend backend/devops/tests/service/agent/quality backend/devops/tests/service/agent/kpi_calculator -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nBudgetRepository(database): create, read, list(int), create_notice, create_notices(notices: List[BudgetNotice]) -> List[BudgetNotice] (only the ones stored now), read_notice, list_notices(query: Tuple[int, int]), read_notice_count() -> int, list_request_notices(request: int).\nerp_devops.service.spend.cost.CostService(database, devops_agent_repository=None, logger=None): public methods unchanged, and request_total(request: int) -> Decimal, with the same SECostRequestUnknownError as request_costs.\nerp_devops.service.spend.budget.BudgetService(config, database, budget_repository=None, cost_service=None, logger=None): public methods unchanged, NOTICES_LIMIT removed, and list_notices(page: int, size: int) -> BudgetNoticePage, newest first. status uses request_total.\nerp_devops.service.agent.quality.QualityService(config, database, devops_agent_repository=None, logger=None): report unchanged; builder removed.\nerp_devops.service.agent.kpi_calculator.KpiCalculator(config, logger=None): figures(totals: QualityTotals) -> List[KpiFigure], the same figures, units, samples and order as today.\nDevOpsAgentRepository gives list_request_numbers(offset, limit) -> List[int], read_request_count() -> int, list_costs(requests: List[int], eur_per_usd: Decimal) -> List[RunCost], read_cost_total(request, eur_per_usd) -> Decimal, list_quality_totals(period_from, period_to) -> List[QualityTotals], the whole period first (kind None), then each kind by name.\nQualityTotals is in erp_models.records.agent.quality_totals: kind, run_count, case_count, approval_known, approval_yes, triage_known, triage_median_h, ship_known, ship_median_h, rejected_known, rejected_sum, first_known, first_yes, checks_cases, checks_run, checks_passed, revision_runs.\nRemoved: erp_devops.service.agent.evaluation_set_builder, erp_models.records.agent.evaluation_case and its exceptions.",
    "wave": 7
  },
  {
    "id": "K40",
    "title": "The vulnerability case service asks the database",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K32"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/github/vulnerability_case.py",
      "backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py"
    ],
    "brief": "Page, filter and count the cases in the database, and alert the deadlines batch by batch with list_alerted and create_notices. Each change of a case opens a Database.transaction(), locks the case with read_for_update, checks the transition again and builds the next version from the locked one, so that two changes at once lose neither. GitHub is still called first, outside the transaction.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nThe answers, the cursors and the logs at entry stay the same.\n\nThe deadline alert job (backend/devops/src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py) catches SEDatabaseError of erp_devops.storage.bases.exceptions in the place of SEJsonLinesFileError, in its code and its Notes, so that a pass that fails because PostgreSQL does not answer logs a warning and the loop goes on.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nVulnerabilityCaseRepository(database): create (SEVulnerabilityCaseAlreadyStoredError, which becomes SEVulnerabilityCaseDuplicateError), read(key), read_for_update(key), update(key, change), list(query: ListingQuery) -> List[VulnerabilityCase], read_counts(query: ListingQuery) -> ListingCounts, list_alerted(after: str, limit: int), history(key), create_notice(notice), create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice] (only the ones stored now), list_notices(advisory: str).\nerp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/github/vulnerability_case backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py backend/devops/tests/service/factories/test_vulnerability_deadline_alert_job.py -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nVulnerabilityCaseRepository(database): create (SEVulnerabilityCaseAlreadyStoredError, which becomes SEVulnerabilityCaseDuplicateError), read(key), read_for_update(key), update(key, change), list(query: ListingQuery) -> List[VulnerabilityCase], read_counts(query: ListingQuery) -> ListingCounts, list_alerted(after: str, limit: int), history(key), create_notice(notice), create_notices(notices: List[VulnerabilityNotice]) -> List[VulnerabilityNotice] (only the ones stored now), list_notices(advisory: str).\nerp_devops.service.github.vulnerability_case.VulnerabilityCaseService(config, intake, github, database, cases=None, advisories=None, clock=None, logger=None): public methods and answers unchanged.\nListingQuery(view, company, filters, offset, limit) and ListingCounts(total, facets) are in erp_models.paging.listing_query and erp_models.paging.listing_counts.",
    "wave": 7
  },
  {
    "id": "K41",
    "title": "The copy service and its job on PostgreSQL",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K33",
      "K34"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/copy/copy.py",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py",
      "backend/devops/src/erp_devops/service/factories/copy_refresh_job.py"
    ],
    "brief": "Build the two repositories from the database, and read only the part a tool asks for. The job reads only the state of the existing copy, not its content.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md.\n\nEvery read stays audited, served or refused, and masked again on its way out. No value of a copy is logged.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nCopyRepository(database): create(payload) -> MaskedCopy, read(key) -> Optional[MaskedCopy], read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy], create_copy_read(read), read_copy_read(run_id), list_copy_reads(run_id).\nCompanySourceRepository(database): read(key) -> Optional[CompanySource].\nerp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.\nCopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs/test_copy_refresh_job.py backend/devops/tests/service/factories/test_copy_refresh_job.py -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), copies (CopyRepository), sources (CompanySourceRepository, with the three seeded companies C-laptop-seeded, C-laptop-health and C-laptop-unknown).\nCopyRepository(database): create(payload) -> MaskedCopy, read(key) -> Optional[MaskedCopy], read_part(run_id: RecordId, tool: CopyTool, page: Optional[str]) -> Optional[MaskedCopy], create_copy_read(read), read_copy_read(run_id), list_copy_reads(run_id).\nCompanySourceRepository(database): read(key) -> Optional[CompanySource].\nerp_devops.service.copy.copy.CopyService(config, database, copy_repository=None, company_source_repository=None, masker=None, guard=None, logger=None): public methods and answers unchanged; get uses read_part.\nCopyRefreshJob and CopyRefreshJobFactory keep their constructors and their behaviour.",
    "wave": 7
  },
  {
    "id": "K37",
    "title": "The vote service asks the database",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K28",
      "K36"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/vote.py"
    ],
    "brief": "Read the votes of a page of declined requests in one statement, and page, count and filter the company's votes in the database. The vote, its count and the request studied again are one transaction. A vote already stored becomes SERequestVoteDuplicateError, and a withdrawal already stored SERequestVoteNotFoundError, also when two are sent at once.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D589 docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md, docs/technical/architecture/service-and-repository-layers.md.\n\nThe answers, the cursors and the logs at entry stay the same.\n\nInterface (the tests and the code meet on it): Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nRequestVoteRepository(database): create (SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError), read(key), list(int), read_vote_count(request) -> int, list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally], list_lines(query: ListingQuery) -> List[RequestVote], read_line_counts(query) -> ListingCounts, read_dated_count(query, since: datetime, until: datetime) -> int.\nRequestStatusService: list_declined(offset: int, limit: int) -> List[RequestStatus], count_declined() -> int, get, study_again.\nServices: RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged.\nListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request/vote -n 2` passes.",
    "interface": "Fixtures: database (Database, open, migrated, empty), statements (count, reset()), tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nDatabase.transaction() -> AsyncContextManager[None]; the calls of repositories inside it share one transaction.\nRequestVoteRepository(database): create (SERequestVoteAlreadyStoredError, SERequestVoteTicketMissingError), read(key), list(int), read_vote_count(request) -> int, list_tallies(requests: List[int], company: CompanyId) -> List[RequestVoteTally], list_lines(query: ListingQuery) -> List[RequestVote], read_line_counts(query) -> ListingCounts, read_dated_count(query, since: datetime, until: datetime) -> int.\nRequestStatusService: list_declined(offset: int, limit: int) -> List[RequestStatus], count_declined() -> int, get, study_again.\nServices: RequestVoteService(config, intake, database, votes=None, statuses=None, clock=None, logger=None). Public methods unchanged.\nListingQuery and ListingCounts are in erp_models.paging; RequestVoteTally(request, votes, voted) in erp_models.records.request.vote.tally.",
    "wave": 8
  },
  {
    "id": "K42",
    "title": "The application on PostgreSQL, the refused texts and the end of the JSON lines",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K13",
      "K17",
      "K18",
      "K20",
      "K21",
      "K35",
      "K36",
      "K37",
      "K38",
      "K39",
      "K40",
      "K41"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/src/erp_devops/api/lifespan.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/exception_handlers/**",
      "backend/devops/src/erp_devops/api/v1/**",
      "backend/devops/src/erp_devops/storage/bases/json_lines.py",
      "backend/devops/src/erp_devops/storage/bases/exceptions/**",
      "backend/devops/tests/api/v1/record_filer.py",
      "backend/devops/tests/performance/data_filler.py",
      "backend/devops/tests/support/postgres/ticket_filer.py"
    ],
    "brief": "Wire the database: the job first in the lifespan, its database given to every service. Answer GET /v1/budget-notices through BudgetService.list_notices. Answer 422 for the texts the models refuse. Remove JsonLinesRepository and its errors.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D408 docs/specs/06-decisions/technical/d408-performance-and-profiles.md.\n\n- api never imports storage. An endpoint never calls a repository.\n- The OpenAPI document does not change.\n- This task is the first where the whole service runs: run every test of the package, the performance ones included, and the conventions. A failure in a file you do not own goes back to its task in blocked_by.\n- Plan change of 2026-12-10 22:30 (person): K42 also owns the test seeds record_filer.py (K12), data_filler.py (K13) and ticket_filer.py (K01), whose fixes were blocked by api/app.py while K42 was blocked by them. Make them file what the models and the tables require (no ticket number for a record with no ticket, a reason for a declined request, the recipients 'maintainers'), without weakening any test. Add erp-testing to the dev group of the root pyproject.toml, with its workspace source, and lock, so that tests/conventions/sql_database runs in the root environment.\n\nInterface (the tests and the code meet on it): Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.\nerp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.\nerp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.\nSETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.\nerp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.\nThe services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2`, `uv run pytest tests/conventions -n 2` and `uv run mypy backend/devops/src` pass.",
    "interface": "Fixtures of backend/devops/tests/conftest.py: database_config (DatabaseConfig of a new migrated database), secrets_dir (Path with the passwords), database, tickets (async file(number, company, reporter, submission_id, route, kind, feature)).\nerp_devops.api.app.AppFactory(config: DevOpsConfig, logger=None).build() -> FastAPI: connects to nothing; builds one DatabaseJobFactory(config.database, Path(config.intake.secrets_dir)).create(), gives job.database to every service, and puts the job first in the lifespan's jobs.\nerp_devops.api.lifespan.AppLifespan(mcp_server=None, jobs=None, mounted=None, logger=None): each job is closed and its task awaited before the job started before it is closed, so the database closes last.\nerp_devops.api.dependencies.refuse_nul_text(request: Request) -> None: an application-wide dependency that checks the path, the query and the company header with erp_models.base.text_guard.TextGuard.refuse_nul.\nSETextGuardNulCharacter (erp_models.base.exceptions), and the exceptions of CompanyId, are answered 422 by the problem handlers, as any invalid field.\nerp_devops.service.spend.budget.BudgetService.list_notices(page: int, size: int) -> BudgetNoticePage.\nThe services take database: Database in the place of StoreConfig: RequestService(intake, github, targets, database), UserTicketService(intake, github, database), UserFeatureService(intake, github, database), RequestStatusService(config, intake, database), RequestVoteService(config, intake, database, statuses=None), DevOpsAgentService(database), AuditService(database), CostService(database), BudgetService(config, database), QualityService(config, database), VulnerabilityCaseService(config, intake, github, database), CopyService(config, database).",
    "wave": 9
  },
  {
    "id": "K43",
    "title": "The locale and the removed volumes in the chart, Compose and the image",
    "agent": "implementer",
    "depends_on": [
      "K14",
      "K42"
    ],
    "files": [
      "infra/helm/charts/devops/templates/database-statefulset.yaml",
      "infra/helm/charts/devops/templates/deployment.yaml",
      "infra/helm/charts/devops/values.yaml",
      "infra/compose/compose.yaml",
      "backend/devops/Dockerfile"
    ],
    "brief": "Create the database in UTF-8 with the built-in locale C.UTF-8, with the variable POSTGRES_INITDB_ARGS set to `--encoding=UTF8 --locale-provider=builtin --locale=C.UTF-8 --builtin-locale=C.UTF-8`, the same in the chart and in the devops profile of Compose. Remove the volumes source and copies of the chart with source in its values, the volume devops-data of Compose with its comment, and the data folder of the image. Keep the passwords and the database volume.\n\nSpecifications: the rules of docs/specs/03-technical/data-model/README.md, D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.\n\nStart the real stack, then remove its containers, volumes and images.",
    "done_when": "`uv run pytest tests/infra/helm/devops tests/infra/compose -n 2` passes with docker running, the stack start included, and `uv run --package devops pytest backend/devops/tests/image` passes.",
    "interface": "",
    "wave": 10
  },
  {
    "id": "K45",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K42"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/**"
    ],
    "brief": "Update the README with the readme skill (.claude/skills/readme/): DatabaseConfig in the place of StoreConfig, ListingQuery and ListingCounts, the guard that refuses the NUL character, and the models removed. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`. backend/models/importers.yaml is not yours.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/README.md.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 10
  },
  {
    "id": "K47",
    "title": "AGENT.md and the design pages",
    "agent": "doc-writer",
    "depends_on": [
      "K42"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/architecture/service-and-repository-layers.md",
      "docs/technical/data/storage.md",
      "pyproject.toml",
      "uv.lock"
    ],
    "brief": "Write the rules as they now are.\n\n- AGENT.md has no room left: with CLAUDE.md and .claude/rules/tickets.md it is at 48,499 of the 48,500 bytes that a test of tests/harness allows. Shorten it by as much as you add, by moving detail to the design pages below, and lose no rule.\n- AGENT.md, in a few lines: storage/tables/ and storage/migrations/, the module-level names allowed in storage/migrations/versions/, data in PostgreSQL only, no SQL as text, every list with a limit, and the three Notes lines that allow a list without one.\n- conventions.md: each new test with its folder: tests/conventions/sql_tables, sql_database, sql_queries, endpoint_repositories, file_stores and migration_files.\n- service-and-repository-layers.md: the database pages the lists now, SqlRepository, and Database.transaction() for what several repositories write together.\n- storage.md: what devops keeps, and where. Leave what it says of the outbox and the metering to T1.54.\n- Plan change of 2026-12-10 22:58 (person): K47 now owns the root pyproject.toml and uv.lock (K42's, which is done). Add erp-devops to the dev group of the root pyproject.toml, with its workspace source, and run uv lock, so that the root environment installs sqlalchemy, alembic, psycopg and mcp: tests/conventions/sql_tables and sql_database import them, and tests/conventions/imports reads mcp as a third-party module only when it is installed. Change nothing else in them.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D596 docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md, D594 docs/specs/06-decisions/technical/d594-every-supported-operation-has-its-route.md.",
    "done_when": "`uv run pytest tests/conventions tests/harness -n 2` passes, and every link of the four pages leads to a file that exists.",
    "interface": "",
    "wave": 10
  },
  {
    "id": "K44",
    "title": "README and graph of backend/devops",
    "agent": "doc-writer",
    "depends_on": [
      "K43"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/**"
    ],
    "brief": "Update the README with the readme skill (.claude/skills/readme/): the data in PostgreSQL, the two schemas and the three users, the database section and its ERP__DATABASE__<FIELD> overrides, the migrations at startup, how to run it with Compose, and how the tests start PostgreSQL. Remove what it says of files below data/. Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, docs/specs/03-technical/data-model/devops-database.md.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 11
  },
  {
    "id": "K46",
    "title": "READMEs and graphs of the chart and of Compose",
    "agent": "doc-writer",
    "depends_on": [
      "K43"
    ],
    "files": [
      "infra/helm/README.md",
      "infra/helm/.graphify/**",
      "infra/compose/README.md",
      "infra/compose/.graphify/**"
    ],
    "brief": "Update both READMEs: the locale of the devops database, the volumes removed, and that only the database keeps data. Say that a database created before this change must be created again, since a locale is set once. Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n\nSpecifications: D593 docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md, D595 docs/specs/06-decisions/technical/d595-everything-runs-locally-from-one-compose-file.md.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder infra/helm` and `python3 .claude/scripts/docs/readmes.py check --folder infra/compose` print nothing.",
    "interface": "",
    "wave": 11
  }
]
```

</details>
