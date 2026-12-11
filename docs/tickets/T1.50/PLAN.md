# T1.50: Every entry and every case logs, with the request's context, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)
- [D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md)
- [Observability](../../technical/operations/observability.md#today)
- [the conventions page](../../technical/architecture/conventions.md)
- [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)
- [📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)
- [📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
- [📜 D416](../../specs/06-decisions/technical/d416-observability-design.md)
- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🔭 Observability](../../specs/05-non-functional/observability.md#measures)
<!-- /ticket:specs -->

## Summary

T1.50 as 40 tasks. 14 test-writer tasks form the first wave: the conventions scanners, erp_models, erp_logging, erp_context and erp_testing, erp_metering and country-rules, platform, six slices of devops, and the dependencies.

The code then follows in this order:
1. OpaqueId as plain text with UserId and RequestId, the scanners, and the packages with uv.lock.
2. The erp_models conversions (context and metering, records, schemas) and the erp_logging middleware.
3. The shared libraries, platform and the devops foundation (its own log context, middleware and typed providers).
4. The devops slices in parallel, one per domain (protocol servers, agent and platform, copy, request, github, spend). Each applies the Start line, the case logs and the typed ids together, because both rules touch the same signatures.

Documents come last: AGENT.md with the conventions, observability and API pages, then one README task per package or small group.

Two points need the person's attention at approval:
- devops cannot import erp_logging. D388 and the test in backend/devops/tests/boundary forbid linking an AGPL library other than erp_models, so devops cannot mount the erp_logging middleware. The plan gives devops its own separately written middleware, context, filter and formatter, as D578 did for its bases.
- FastAPI refuses a Pydantic model as a path or query scalar, so the raw text of a path or query id is read in a provider of api/dependencies.py, and the endpoints receive typed ids.

No task touches the two files T1.36 holds. The relayed user message (T1.55, and gap 5 of T1.53) is addressed to the coordinator; nothing in this plan was changed for it. I had read-only tools, so check_plan.py has not been run on this graph.

## Assumptions

- The relayed user request ('Go for T1.55 and the gap 5 for T1.53') was addressed to the coordinator, not to this ticket step; nothing was changed for it.
- TICKET.md did not exist, so it was written; PROGRESS.md and tests-evidences/ already existed and were kept unchanged.
- T1.51, which the roadmap row asks for first, is merged: its final signatures are on origin/develop and feature/tickets, and the ticket is planned on them.
- Service entry means each public method of a <Entity>Service, repository method each public method of a <Entity>Repository; properties, abstract methods and constructors are left out (D589).
- The match rule covers backend (but erp_models), plugins and sdk; the harness keeps the T1.45 rule (D589).
- The F25 customer is a RecordId, not a CompanyId, and no conventions test is added for D591 (D591).
- Ids of other systems (GitHub login, issue number, ghsa_id, int request numbers) stay as they are (D591).
- The roadmap row names no use case, entity or flow; only BR-F25-17 is linked, from the vote_threshold description fix.
- The observability budget page holds no measure of its own for logs; the budget line cites the context tags D416 requires and the 300 ms API target of D408 that it points to.
- devops does not mount the middleware of erp_logging, as TICKET.md now says. D388 and backend/devops/tests/boundary forbid the closed service to link or copy an AGPL library other than erp_models. devops therefore gets its own context, filter, formatter and middleware, written apart, as D578 did for its bases and runnables. D589 itself asks only for a middleware of each service's api/ layer.
- FastAPI refuses a Pydantic model as a path or query scalar, and an opaque id is one. The raw text of a path or query id is therefore read as str in the providers of api/dependencies.py only, which hand typed ids to the endpoints. The OpenAPI documents stay identical, and openapi-before.json is not regenerated.
- The recount on this base covers more than the names in D591's table. The `reference` of RequestItem, IntakeReceipt, RequestStatusItem and TicketDraft is taken as the submission id and becomes a RecordId. So do the `key` parameters of the services and repositories that name a run, a submission, an audit entry or a company, with CompanyId for the last. SyntheticUser.id, a RecordId today, becomes a UserId. The exact number of sites was not recounted to a total: the model tasks grep again and report any site left.
- An incoming X-Request-ID is accepted when its whole text is 1 to 128 letters, digits, dots, underscores, colons or hyphens, starting with a letter or a digit. D589 and D591 leave the rule to the middleware. The company header is bound to the log context under the same rule, so that no free text reaches the logs.
- A mounted application (MCP and A2A) has no tag, so its lines carry no feature, and its mount path as the endpoint.
- 'Another service' means a service of SimpleERP. The metering server and the in-process calls of the assistant's tools receive X-Request-ID, and GitHub does not.
- Unsupported operations are public methods, and D589 does not exempt them. They log their Start line before `raise self._unsupported(...)`, and the conventions rule on their exact body is relaxed to accept that one log.
- Only classes named *Service in service/ and *Repository in storage/ are entry points. MeteringClient, UsageEventWriter, the outbox stores, the jobs and RequestContextStore keep the T1.45 rule.
- The entry-point test also checks that the message starts with 'Start ', the form D589 gives, and that its text is a constant with lazy arguments.
- The company is never written in a log message, only in the context tag, so the existing rule of devops that the company is never logged in a message stays.
- A 500 answered by Starlette's outermost error handler is sent outside every user middleware, so it may lack the X-Request-ID header. The middleware logs the failure's type at ERROR with the request's context before raising it again.
- For D593, devops and erp_outbox get sqlalchemy, psycopg (binary) and alembic. erp_metering gets sqlalchemy only, because it writes through the outbox's connection. The minimum versions and the binary extra are the plan's choice, since no specification fixes them.
- erp_logging gains fastapi for its middleware, and erp_metering gains erp-logging to read the bound request id. No specification names these two dependencies.
- The three conventions tests on the whole repository, and the mypy run on all of backend/devops, pass only once every domain task of devops is integrated. Each task is judged on its own files before that.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 8 of 14 |
| 2 | [K15](#k15), [K16](#k16), [K17](#k17), [K22](#k22) | 4 of 4 |
| 3 | [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21) | 4 of 4 |
| 4 | [K23](#k23), [K24](#k24), [K25](#k25), [K27](#k27), [K35](#k35), [K38](#k38) | 6 of 6 |
| 5 | [K26](#k26), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K39](#k39), [K40](#k40) | 8 of 9 |
| 6 | [K34](#k34), [K36](#k36), [K37](#k37) | 3 of 3 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the three log scanners of D589 and of the unsupported operations that log first | 🧪 test-writer | none | [K15](#k15) |
| 1 | [K02](#k02) Tests of OpaqueId as plain text, UserId, RequestId and the context, event, metering and synthetic models | 🧪 test-writer | none | [K16](#k16), [K18](#k18) |
| 1 | [K03](#k03) Tests of the records, schemas and vote_threshold description converted to opaque ids | 🧪 test-writer | none | [K19](#k19), [K20](#k20) |
| 1 | [K04](#k04) Tests of erp_logging: feature and endpoint in the context, and the request-context middleware | 🧪 test-writer | none | [K21](#k21) |
| 1 | [K05](#k05) Tests of erp_context and erp_testing with typed ids, Start lines and case logs | 🧪 test-writer | none | [K23](#k23), [K24](#k24) |
| 1 | [K06](#k06) Tests of erp_metering and erp_country_rules: typed reservations, forwarded X-Request-ID, Start lines | 🧪 test-writer | none | [K22](#k22), [K25](#k25) |
| 1 | [K07](#k07) Tests of platform: Start lines, the mounted middleware and the logger file | 🧪 test-writer | none | [K26](#k26) |
| 1 | [K08](#k08) Tests of the devops foundation: its own log context, middleware, logger file, typed providers and one traced request | 🧪 test-writer | none | [K27](#k27) |
| 1 | [K09](#k09) Tests of the A2A agent, the MCP servers' base, the assistant MCP server and the tool runner | 🧪 test-writer | none | [K28](#k28) |
| 1 | [K10](#k10) Tests of the agent and platform domains of devops: typed ids, Start lines and case logs | 🧪 test-writer | none | [K29](#k29) |
| 1 | [K11](#k11) Tests of the copy domain of devops: typed ids, Start lines and case logs | 🧪 test-writer | none | [K30](#k30) |
| 1 | [K12](#k12) Tests of the request domain of devops: typed ids, Start lines and case logs | 🧪 test-writer | none | [K31](#k31) |
| 1 | [K13](#k13) Tests of the github and spend domains of devops: typed ids, Start lines and case logs | 🧪 test-writer | none | [K32](#k32), [K33](#k33) |
| 1 | [K14](#k14) Test of the database and middleware packages in the manifests and uv.lock | 🧪 test-writer | none | [K17](#k17) |
| 2 | [K15](#k15) Write the three log scanners of D589 and accept a log before an unsupported operation | 🐍 implementer | [K01](#k01) | [K34](#k34) |
| 2 | [K16](#k16) OpaqueId read and written as plain text, with UserId and RequestId | 🐍 implementer | [K02](#k02) | [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K27](#k27), [K34](#k34) |
| 2 | [K17](#k17) Add sqlalchemy, psycopg, alembic and the middleware's packages to the manifests and uv.lock | 🐍 implementer | [K14](#k14) | [K21](#k21), [K40](#k40), [K37](#k37) |
| 2 | [K22](#k22) Start line of the country pack repository | 🐍 implementer | [K06](#k06) | [K40](#k40) |
| 3 | [K18](#k18) Type the ids of the context, event, metering and synthetic models | 🐍 implementer | [K02](#k02), [K16](#k16) | [K23](#k23), [K24](#k24), [K25](#k25), [K38](#k38) |
| 3 | [K19](#k19) Type the ids of the records of erp_models | 🐍 implementer | [K03](#k03), [K16](#k16) | [K38](#k38), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) |
| 3 | [K20](#k20) Type the ids of the request and response schemas, and correct the description of vote_threshold | 🐍 implementer | [K03](#k03), [K16](#k16) | [K27](#k27), [K38](#k38), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32) |
| 3 | [K21](#k21) erp_logging: feature and endpoint in the context, and the request-context middleware | 🐍 implementer | [K04](#k04), [K16](#k16), [K17](#k17) | [K25](#k25), [K35](#k35), [K26](#k26), [K34](#k34) |
| 4 | [K23](#k23) erp_context with typed ids, Start lines and case logs | 🐍 implementer | [K05](#k05), [K18](#k18) | [K26](#k26), [K39](#k39) |
| 4 | [K24](#k24) erp_testing builds typed ids | 🐍 implementer | [K05](#k05), [K18](#k18) | [K39](#k39) |
| 4 | [K25](#k25) erp_metering: typed reservations, forwarded X-Request-ID and Start lines | 🐍 implementer | [K06](#k06), [K18](#k18), [K21](#k21) | [K40](#k40) |
| 4 | [K27](#k27) devops foundation: its own log context and middleware, the logger file and the typed providers | 🐍 implementer | [K08](#k08), [K16](#k16), [K20](#k20) | [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34) |
| 4 | [K35](#k35) README and graph of backend/shared/logging | 📝 doc-writer | [K21](#k21) | none |
| 4 | [K38](#k38) README and graph of backend/models | 📝 doc-writer | [K18](#k18), [K19](#k19), [K20](#k20) | none |
| 5 | [K26](#k26) platform: Start lines, the mounted request-context middleware and its logger file | 🐍 implementer | [K07](#k07), [K21](#k21), [K23](#k23) | [K34](#k34), [K36](#k36) |
| 5 | [K28](#k28) devops A2A agent, assistant MCP server and tool runner: Start lines, typed company, forwarded request id | 🐍 implementer | [K09](#k09), [K20](#k20), [K27](#k27) | [K37](#k37) |
| 5 | [K29](#k29) devops agent and platform domains: typed ids, Start lines and case logs | 🐍 implementer | [K10](#k10), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |
| 5 | [K30](#k30) devops copy domain: typed ids, Start lines and case logs | 🐍 implementer | [K11](#k11), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |
| 5 | [K31](#k31) devops request domain: typed ids, Start lines and case logs | 🐍 implementer | [K12](#k12), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |
| 5 | [K32](#k32) devops github domain: Start lines, case logs and the typed draft reference | 🐍 implementer | [K13](#k13), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |
| 5 | [K33](#k33) devops spend domain: typed run ids, Start lines and case logs | 🐍 implementer | [K13](#k13), [K19](#k19), [K27](#k27) | [K37](#k37) |
| 5 | [K39](#k39) READMEs and graphs of backend/shared/context and backend/shared/testing | 📝 doc-writer | [K23](#k23), [K24](#k24) | none |
| 5 | [K40](#k40) READMEs and graphs of backend/shared/metering, outbox and country-rules | 📝 doc-writer | [K17](#k17), [K22](#k22), [K25](#k25) | none |
| 6 | [K34](#k34) AGENT.md (Logging, Naming), the conventions page, the observability page and the API page | 📝 doc-writer | [K15](#k15), [K16](#k16), [K21](#k21), [K26](#k26), [K27](#k27) | none |
| 6 | [K36](#k36) README and graph of backend/platform | 📝 doc-writer | [K26](#k26) | none |
| 6 | [K37](#k37) README and graph of backend/devops | 📝 doc-writer | [K17](#k17), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the three log scanners of D589 and of the unsupported operations that log first"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of OpaqueId as plain text, UserId, RequestId and the context, event, metering and synthetic models"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the records, schemas and vote_threshold description converted to opaque ids"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of erp_logging: feature and endpoint in the context, and the request-context middleware"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of erp_context and erp_testing with typed ids, Start lines and case logs"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of erp_metering and erp_country_rules: typed reservations, forwarded X-Request-ID, Start lines"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of platform: Start lines, the mounted middleware and the logger file"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests of the devops foundation: its own log context, middleware, logger file, typed providers and one traced request"]:::test_writer
    K09["K09 · 🧪 test-writer<br/>Tests of the A2A agent, the MCP servers' base, the assistant MCP server and the tool runner"]:::test_writer
    K10["K10 · 🧪 test-writer<br/>Tests of the agent and platform domains of devops: typed ids, Start lines and case logs"]:::test_writer
    K11["K11 · 🧪 test-writer<br/>Tests of the copy domain of devops: typed ids, Start lines and case logs"]:::test_writer
    K12["K12 · 🧪 test-writer<br/>Tests of the request domain of devops: typed ids, Start lines and case logs"]:::test_writer
    K13["K13 · 🧪 test-writer<br/>Tests of the github and spend domains of devops: typed ids, Start lines and case logs"]:::test_writer
    K14["K14 · 🧪 test-writer<br/>Test of the database and middleware packages in the manifests and uv.lock"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Write the three log scanners of D589 and accept a log before an unsupported operation"]:::implementer
    K16["K16 · 🐍 implementer<br/>OpaqueId read and written as plain text, with UserId and RequestId"]:::implementer
    K17["K17 · 🐍 implementer<br/>Add sqlalchemy, psycopg, alembic and the middleware's packages to the manifests and uv.lock"]:::implementer
    K22["K22 · 🐍 implementer<br/>Start line of the country pack repository"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K18["K18 · 🐍 implementer<br/>Type the ids of the context, event, metering and synthetic models"]:::implementer
    K19["K19 · 🐍 implementer<br/>Type the ids of the records of erp_models"]:::implementer
    K20["K20 · 🐍 implementer<br/>Type the ids of the request and response schemas, and correct the description of vote_threshold"]:::implementer
    K21["K21 · 🐍 implementer<br/>erp_logging: feature and endpoint in the context, and the request-context middleware"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K23["K23 · 🐍 implementer<br/>erp_context with typed ids, Start lines and case logs"]:::implementer
    K24["K24 · 🐍 implementer<br/>erp_testing builds typed ids"]:::implementer
    K25["K25 · 🐍 implementer<br/>erp_metering: typed reservations, forwarded X-Request-ID and Start lines"]:::implementer
    K27["K27 · 🐍 implementer<br/>devops foundation: its own log context and middleware, the logger file and the typed providers"]:::implementer
    K35["K35 · 📝 doc-writer<br/>README and graph of backend/shared/logging"]:::doc_writer
    K38["K38 · 📝 doc-writer<br/>README and graph of backend/models"]:::doc_writer
  end
  subgraph W5["Wave 5"]
    direction TB
    K26["K26 · 🐍 implementer<br/>platform: Start lines, the mounted request-context middleware and its logger file"]:::implementer
    K28["K28 · 🐍 implementer<br/>devops A2A agent, assistant MCP server and tool runner: Start lines, typed company, forwarded request id"]:::implementer
    K29["K29 · 🐍 implementer<br/>devops agent and platform domains: typed ids, Start lines and case logs"]:::implementer
    K30["K30 · 🐍 implementer<br/>devops copy domain: typed ids, Start lines and case logs"]:::implementer
    K31["K31 · 🐍 implementer<br/>devops request domain: typed ids, Start lines and case logs"]:::implementer
    K32["K32 · 🐍 implementer<br/>devops github domain: Start lines, case logs and the typed draft reference"]:::implementer
    K33["K33 · 🐍 implementer<br/>devops spend domain: typed run ids, Start lines and case logs"]:::implementer
    K39["K39 · 📝 doc-writer<br/>READMEs and graphs of backend/shared/context and backend/shared/testing"]:::doc_writer
    K40["K40 · 📝 doc-writer<br/>READMEs and graphs of backend/shared/metering, outbox and country-rules"]:::doc_writer
  end
  subgraph W6["Wave 6"]
    direction TB
    K34["K34 · 📝 doc-writer<br/>AGENT.md (Logging, Naming), the conventions page, the observability page and the API page"]:::doc_writer
    K36["K36 · 📝 doc-writer<br/>README and graph of backend/platform"]:::doc_writer
    K37["K37 · 📝 doc-writer<br/>README and graph of backend/devops"]:::doc_writer
  end
  K01 --> K15
  K02 --> K16
  K14 --> K17
  K06 --> K22
  K02 --> K18
  K16 --> K18
  K03 --> K19
  K16 --> K19
  K03 --> K20
  K16 --> K20
  K04 --> K21
  K16 --> K21
  K17 --> K21
  K05 --> K23
  K18 --> K23
  K05 --> K24
  K18 --> K24
  K06 --> K25
  K18 --> K25
  K21 --> K25
  K08 --> K27
  K16 --> K27
  K20 --> K27
  K21 --> K35
  K18 --> K38
  K19 --> K38
  K20 --> K38
  K07 --> K26
  K21 --> K26
  K23 --> K26
  K09 --> K28
  K20 --> K28
  K27 --> K28
  K10 --> K29
  K19 --> K29
  K20 --> K29
  K27 --> K29
  K11 --> K30
  K19 --> K30
  K20 --> K30
  K27 --> K30
  K12 --> K31
  K19 --> K31
  K20 --> K31
  K27 --> K31
  K13 --> K32
  K19 --> K32
  K20 --> K32
  K27 --> K32
  K13 --> K33
  K19 --> K33
  K27 --> K33
  K23 --> K39
  K24 --> K39
  K17 --> K40
  K22 --> K40
  K25 --> K40
  K15 --> K34
  K16 --> K34
  K21 --> K34
  K26 --> K34
  K27 --> K34
  K26 --> K36
  K17 --> K37
  K28 --> K37
  K29 --> K37
  K30 --> K37
  K31 --> K37
  K32 --> K37
  K33 --> K37
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the three log scanners of D589 and of the unsupported operations that log first

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/entry_logs/helpers.py`
- `tests/conventions/logs/entry_logs/test_entry_log_scanner.py`
- `tests/conventions/logs/entry_logs/test_entry_logs.py`
- `tests/conventions/logs/case_logs/helpers.py`
- `tests/conventions/logs/case_logs/test_case_log_scanner.py`
- `tests/conventions/logs/case_logs/test_case_logs.py`
- `tests/conventions/logs/logger_files/helpers.py`
- `tests/conventions/logs/logger_files/test_logger_file_scanner.py`
- `tests/conventions/logs/logger_files/test_logger_files.py`
- `tests/conventions/entities/operations/test_entity_operation_scanner.py`

**Done when:** `uv run pytest tests/conventions/logs tests/conventions/entities/operations --collect-only -q` fails only on the imports of the scanner modules of the pinned interface. Once they exist, every scanner test on fixtures passes.

**Brief:**

Write the tests of three new scanners, in the shape of tests/conventions/logs/endpoint_logs/ (a helpers.py that writes a small tree in tmp_path, a test of the scanner on fixtures, a test on the repository ROOT).

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). Rules: AGENT.md, Tests and Logging; the list of rules in docs/technical/architecture/conventions.md.

Entry logs. Fixtures that breach: a decorated endpoint, a public method of a Service class in service/, a public method of a Repository class in storage/ and a public async method of a mounted application (A2A or MCP) whose first statement after the docstring is another statement, a DEBUG log, an INFO log with an f-string, or an INFO log whose text does not start with 'Start '. Fixtures that pass: the same with the INFO log first, with and without a docstring; a property, an abstract method, __init__, a name with a leading underscore; a class whose name ends neither in Service nor in Repository; a mounted-application method whose docstring holds '- Runs for every event'; a file of erp_models. Cover a shared library (backend/shared/&lt;lib>) as well as a service.

Case logs. Breach: a case block with no INFO log (one of several cases, and the wildcard case). Pass: each case with an INFO log, also nested in an if; a case with a DEBUG log in a function whose docstring holds '- Runs for every event'; erp_models; the harness folders.

Logger files. Breach, one fixture each: no context filter, no JSON-lines formatter, no handler writing a .jsonl file with that formatter, that handler absent from root.handlers, a handler without the context filter, a missing or unreadable conf/logger.yaml. Pass: a complete file whose classes come from erp_logging, and one whose classes come from the service's own package.

Unsupported operations. In test_entity_operation_scanner.py, add that an operation made of an optional docstring, one INFO log and `raise self._unsupported("<its name>")` is accepted, as is the former body without the log, and that any other statement is still reported.

The three tests on ROOT (test_entry_logs.py, test_case_logs.py, test_logger_files.py) assert `breaches() == []`. They fail until the code tasks of this ticket are integrated: that is expected, report it.

Interface (the tests and the code meet on it): tests/conventions/logs/entry_logs/entry_log_scanner.py
  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner
    def __init__(self, root: Path) -> None
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:&lt;line> &lt;qualified name>: the first statement is not an INFO log that starts with Start'
  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.
  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.
  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.

tests/conventions/logs/case_logs/case_log_scanner.py
  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:&lt;line> &lt;qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.
  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.

tests/conventions/logs/logger_files/logger_file_scanner.py
  class LoggerFileScanner(LogScanner)
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:1 &lt;handler, filter or file name>: &lt;reason>'
  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.

tests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported("&lt;its name>").

### <a id="k02"></a>K02: Tests of OpaqueId as plain text, UserId, RequestId and the context, event, metering and synthetic models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K16](#k16), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/base/test_opaque_id.py`
- `backend/models/tests/ids/test_company_id.py`
- `backend/models/tests/ids/test_record_id.py`
- `backend/models/tests/ids/test_user_id.py`
- `backend/models/tests/ids/test_request_id.py`
- `backend/models/tests/idempotency/test_key.py`
- `backend/models/tests/context/test_record_ref.py`
- `backend/models/tests/context/test_request.py`
- `backend/models/tests/context/test_user.py`
- `backend/models/tests/events/test_envelope.py`
- `backend/models/tests/events/test_usage.py`
- `backend/models/tests/schema/metering/test_paid_call.py`
- `backend/models/tests/schema/metering/test_reservation.py`
- `backend/models/tests/schema/metering/test_settlement.py`
- `backend/models/tests/testing/synthetic/test_company.py`
- `backend/models/tests/testing/synthetic/test_user.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/base backend/models/tests/ids backend/models/tests/idempotency backend/models/tests/context backend/models/tests/events backend/models/tests/schema/metering backend/models/tests/testing/synthetic --collect-only -q` fails only on the imports of the user_id and request_id modules of the pinned interface.

**Brief:**

Write or update the tests of the opaque ids and of the shared models that hold them.

Specifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Tests (the six tests of each model) and Pydantic models.

Cover for OpaqueId and each subclass: built from value=, read from a plain text with model_validate and model_validate_json, still read from {"value": "C-12"}; written as its text by model_dump, model_dump(mode="json") and model_dump_json; str() gives the text; blank, non-text and boolean values refused with the type's own INVALID_VALUE exception, from a text as from a mapping; unknown keys refused; equality, hash and frozen behaviour kept; an id of one kind refused where another kind is expected.
Cover the JSON schema: model_json_schema() of an id is of type string, and a sample model with an id field and an Optional id field has no $defs and no $ref, in validation and in serialization mode, and the field keeps the title a str field would have (for example 'Run Id'). Define that sample model in test_opaque_id.py only through pydantic.create_model, so that the file keeps one class.
Cover text_of as the interface states.

For each converted model: the field is the typed id, whether given as a text, a mapping or an instance; model_dump writes the text; a blank or wrong value still raises the exception the field raises today; None still becomes the default where there is one. IdempotencyKey inherits from OpaqueId: update its round trip.

UserId and RequestId get their Test&lt;Model> with the six tests, in the shape of test_record_id.py.

Interface (the tests and the code meet on it): erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)
  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue
  value: str
  def __str__(self) -> str                       # the value
  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue
      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged
  Reads a text, {"value": text} or an instance. Is written as its text by model_dump, model_dump(mode="json") and model_dump_json. Its JSON schema is an inline {"type": "string"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.
erp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.
erp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue
erp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue
erp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)
erp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)
Both pairs re-exported by erp_models.ids.exceptions.

erp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId
erp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId
erp_models.context.request.RequestContext: request_id: RequestId; user: UserContext
erp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId
erp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None
erp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None
erp_models.schema.metering.reservation.Reservation: reservation_id: RecordId
erp_models.schema.metering.settlement.Settlement: reservation_id: RecordId
erp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId
erp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId
Each field accepts a text, {"value": text} or an instance of its type, and raises the same field exception as today for anything else.

### <a id="k03"></a>K03: Tests of the records, schemas and vote_threshold description converted to opaque ids

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K19](#k19), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/records/agent/devops_agent/**`
- `backend/models/tests/records/copy/**`
- `backend/models/tests/records/platform/audit/**`
- `backend/models/tests/records/request/**`
- `backend/models/tests/records/spend/cost/**`
- `backend/models/tests/schema/requests/assistant/**`
- `backend/models/tests/schema/requests/copy/**`
- `backend/models/tests/schema/requests/github/read/**`
- `backend/models/tests/schema/requests/platform/audit/**`
- `backend/models/tests/schema/requests/request/**`
- `backend/models/tests/schema/responses/copy/**`
- `backend/models/tests/schema/responses/github/user/ticket/**`
- `backend/models/tests/schema/responses/request/**`
- `backend/models/tests/configuration/request/test_status.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/records backend/models/tests/schema backend/models/tests/configuration/request --collect-only -q` collects with no error. They pass once the models are converted.

**Brief:**

Update the existing tests of the erp_models records and schemas whose identifiers become opaque ids. Change only the test files of the models listed in the interface, and add no new file to a folder that already holds five.

Specifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Tests and Pydantic models.

For each listed field:
- built from a plain text, it holds the typed id (assert the instance, for example `record.company == CompanyId(value="C-1")`), and it also takes an instance of its type;
- model_dump and model_dump_json write the plain text, so a record stored today is read back unchanged;
- the checks of the field stay: the same patterns, lengths and exceptions for the same bad values (a run_id or submission_id that names a file keeps its pattern);
- None still becomes the default where the field has one;
- an id of another kind is refused with the field's own exception.
For RequestFilter, its `filters` still gives plain texts. For the reference of a GitHub advisory (ghsa_id, advisory_id), a request number held as an int, and the `reference` of DevOpsAgentRead, DevOpsAgentWrite and ReadRequest (what was read or written, not an id), nothing changes: leave their tests.

vote_threshold: in tests/configuration/request/test_status.py, assert that the description of the field is the text of the interface.

Interface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId: built with value=, read from a text or {"value": text}, written as their text, str() gives the text.

Each field below accepts a text, {"value": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.
records.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]
records.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]
records.copy.company.profile.CompanyProfile: company_id: CompanyId
records.copy.company.snapshot.CompanySnapshot: company_id: CompanyId
records.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId
records.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId
records.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]
records.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId
records.spend.cost.run.RunCost: run_id: RecordId
schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]
schema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId
schema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]
schema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]
schema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId
schema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts
schema.requests.request.status.query.RequestStatusQuery: company: CompanyId
schema.requests.request.vote.casting.VoteCasting: company: CompanyId
schema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]
schema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId
schema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId
schema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId
schema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId
schema.responses.request.status.item.RequestStatusItem: reference: RecordId
(all under erp_models)

erp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'

### <a id="k04"></a>K04: Tests of erp_logging: feature and endpoint in the context, and the request-context middleware

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/tests/context/test_log_context.py`
- `backend/shared/logging/tests/context/conftest.py`
- `backend/shared/logging/tests/filters/test_context_filter.py`
- `backend/shared/logging/tests/filters/conftest.py`
- `backend/shared/logging/tests/formatters/test_json_lines_formatter.py`
- `backend/shared/logging/tests/setup/test_logging_setup.py`
- `backend/shared/logging/tests/setup/conftest.py`
- `backend/shared/logging/tests/middlewares/helpers.py`
- `backend/shared/logging/tests/middlewares/conftest.py`
- `backend/shared/logging/tests/middlewares/test_request_context.py`
- `backend/shared/logging/tests/middlewares/test_request_context_route.py`
- `backend/shared/logging/tests/middlewares/test_request_context_error.py`

**Done when:** `uv run --all-packages pytest backend/shared/logging/tests --collect-only -q` fails only on the import of the middleware module of the pinned interface.

**Brief:**

Write and update the tests of the shared logging library.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), the observability budget (docs/specs/05-non-functional/observability.md), the design page docs/technical/operations/observability.md. Rules: AGENT.md, Tests; unittest.mock is not used.

Context, filter, formatter, reference file: the four tags are bound, read, cleared and kept apart between asyncio tasks; the filter writes the text of each id and '-' for an unbound tag; the formatter writes the fields in the order of FIELDS and nothing else; the reference conf/logger.yaml applied by LoggingSetup writes the feature and the endpoint in the JSON lines.

Middleware, against a small FastAPI application built in helpers.py with one tagged router and a Mount, called through httpx.ASGITransport:
- an accepted incoming X-Request-ID is kept, bound and sent back on the response;
- a missing, blank, over-long or badly formed one is replaced by a new one, and the refused text is never logged;
- the id is the one the inner application reads in its own request headers, whatever the case of the header's name;
- the company header binds a CompanyId when accepted, and nothing when absent or badly formed;
- the feature is the tag and the endpoint the name of the matched route, bound before the endpoint runs; an unknown path binds neither; a mounted application binds its mount path without slashes as endpoint and no feature;
- the previous context is restored after the call, also after a failure, and for a request made inside another one;
- a failure of the application is logged at ERROR by its type only and raised again;
- a scope that is not http passes through untouched;
- two requests at once keep their own tags.

Interface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.

erp_logging.context.log_context: class LogContext
  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]
  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None
  @classmethod def clear(cls) -> None
  @classmethod def company(cls) -> Optional[CompanyId]
  @classmethod def request(cls) -> Optional[RequestId]
  @classmethod def feature(cls) -> Optional[str]
  @classmethod def endpoint(cls) -> Optional[str]

erp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.

erp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)
  FIELDS = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint")

erp_logging.middlewares.request_context: class RequestContextMiddleware
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"   # full match, for the request id and for the company
  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None
  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
A new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.

### <a id="k05"></a>K05: Tests of erp_context and erp_testing with typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K23](#k23), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/tests/**`
- `backend/shared/testing/tests/context/test_synthetic_company_context.py`
- `backend/shared/testing/tests/plugin/test_testing_plugin.py`
- `backend/shared/testing/tests/synthetic/test_user_builder.py`
- `backend/shared/testing/tests/synthetic/test_company_builder.py`

**Done when:** `uv run --all-packages pytest backend/shared/context/tests backend/shared/testing/tests --collect-only -q` fails only on imports of erp_models.ids.user_id and erp_models.ids.request_id.

**Brief:**

Update the tests of the two shared libraries for the typed ids and the new logs. Change only the files that the change touches; add a file only to a folder with room (five Python files at most).

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Tests and Logging.

erp_context:
- the context bound by CompanyContextMiddleware holds a UserId, a CompanyId and a RequestId; a refusal's problem keeps the request id as plain text in `instance`, and every status, code and body stays as today;
- RightsGuard and the operation-not-supported handler work with a RecordRef whose record_id is a RecordId, and answer as today;
- the first record logged by each public method of CompanyContextService and RightsService is at INFO and starts with 'Start ';
- each vote of a policy (deny, allow, abstain) logs one INFO line that names the branch;
- a log line holds ids only, and never a token or a header value that was refused.

erp_testing: the builders give a SyntheticUser whose id is a UserId and a SyntheticCompany whose id is a CompanyId, with the same texts as today for the same seed, and SyntheticCompanyContext binds them in a RequestContext with a RequestId.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.
erp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)

erp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged
  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None
erp_context.api.problem.problem_builder.ProblemBuilder
  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id
erp_context.service.company_context.company_context.CompanyContextService
  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext
erp_context.service.rights.rights.RightsService
  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None
The first statement of each of these public service methods is self.logger.info("Start ...", ids).

erp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.
erp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value="synthetic-&lt;company id>").

### <a id="k06"></a>K06: Tests of erp_metering and erp_country_rules: typed reservations, forwarded X-Request-ID, Start lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K22](#k22), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/tests/**`
- `backend/shared/country-rules/tests/storage/country_pack/test_country_pack.py`
- `backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py`

**Done when:** `uv run --all-packages pytest backend/shared/metering/tests backend/shared/country-rules/tests backend/shared/outbox/tests --collect-only -q` fails only on imports of erp_models.ids.user_id and erp_models.ids.request_id.

**Brief:**

Update the tests of the shared libraries that call another service or hold a repository.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging; use the existing stand-in metering server, never unittest.mock.

erp_metering:
- reservations, settlements and usage events hold a RecordId, and a paid call a UserId; the paths and JSON bodies sent to the metering server are the plain texts they are today for reservation_id and user_id, and company ids are now plain texts too;
- when LogContext holds a request id, every call to the metering server (check, reserve, settle, release) carries it in X-Request-ID; when it holds none, the header is absent;
- the first record logged by each public method of MeteringServerRepository is at INFO and starts with 'Start ', and no log line holds a cost.

erp_country_rules: the first record logged by CountryPackRepository.get is at INFO and starts with 'Start '.

erp_outbox: an event written by SqliteOutboxStore is stored with its ids as plain texts, and an event stored earlier in the {"value": ...} form is still read by pending().

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.
erp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]
erp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)

erp_metering.storage.metering_server.metering_server.MeteringServerRepository
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck
  async def reserve(self, paid_call: PaidCall) -> Reservation
  async def settle(self, settlement: Settlement) -> Settlement
  async def release(self, reservation_id: RecordId) -> None
erp_metering.service.metering.metering_client.MeteringClient
  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged
erp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack
The first statement of each public method of the two repositories is self.logger.info("Start ...", ids).
erp_outbox.storage.sqlite.sqlite_outbox.SqliteOutboxStore: unchanged signatures.

### <a id="k07"></a>K07: Tests of platform: Start lines, the mounted middleware and the logger file

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `backend/platform/tests/api/test_app.py`
- `backend/platform/tests/api/request_context/test_request_context.py`
- `backend/platform/tests/api/v1/health/test_health.py`
- `backend/platform/tests/api/v1/health/health_recording.py`
- `backend/platform/tests/conf/test_logger_yaml.py`
- `backend/platform/tests/service/contract/contract/**`
- `backend/platform/tests/service/health/health/**`
- `backend/platform/tests/service/problem/problem/**`
- `backend/platform/tests/storage/contract/contract/**`
- `backend/platform/tests/storage/problem/problem/**`
- `backend/platform/tests/api/request_context/test_request_context_failure.py`

**Done when:** `uv run --package platform pytest backend/platform/tests --collect-only -q` collects with no error, but for an import of a module of the pinned interface that does not exist yet.

**Brief:**

Write the tests of the logs and the request context of the platform service. Keep each folder at five Python files at most: tests/service/contract/contract already holds four.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Tests and Logging.

- GET /v1/health answers with X-Request-ID: the incoming one when accepted, else a new one.
- The records logged while it is served, formatted by JsonLinesFormatter behind ContextFilter, carry the same request, the feature 'health' and the endpoint name of the route, from the endpoint's Start line through the service's.
- On a path that needs a company, the request id of the refusal's problem (`instance`) is the one of the response header, so that the two middlewares share one id, and the company tag is the header's opaque id when it is accepted.
- The first record logged by the endpoint and by each public method of HealthService, ContractService, ProblemService, ContractRepository and ProblemRepository, the unsupported operations included, is at INFO and starts with 'Start '; an unsupported operation still raises SEOperationNotSupportedError.
- conf/logger.yaml has the context filter on every handler, a handler writing logs/platform.jsonl with JsonLinesFormatter in root.handlers, and the feature and the endpoint in the coloured format.
- The committed OpenAPI document of platform stays as it is (the existing contract tests cover it).

Interface (the tests and the code meet on it): erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = "X-Request-ID"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex
erp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound
erp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint")

erp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig
erp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info("Start ...", ...), and an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k08"></a>K08: Tests of the devops foundation: its own log context, middleware, logger file, typed providers and one traced request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/utils/log_context/test_log_context.py`
- `backend/devops/tests/utils/log_context/test_log_context_filter.py`
- `backend/devops/tests/utils/json_lines_formatter/test_json_lines_formatter.py`
- `backend/devops/tests/api/request_context/helpers.py`
- `backend/devops/tests/api/request_context/conftest.py`
- `backend/devops/tests/api/request_context/test_request_context.py`
- `backend/devops/tests/api/request_context/test_request_context_trace.py`
- `backend/devops/tests/conf/test_logger_yaml.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/test_app.py`
- `backend/devops/tests/api/test_openapi.py`
- `backend/devops/tests/api/test_lifespan_run.py`
- `backend/devops/tests/api/v1/helpers.py`
- `backend/devops/tests/conftest.py`
- `backend/devops/tests/api/request_context/test_request_context_failure.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/utils backend/devops/tests/conf backend/devops/tests/api --collect-only -q` fails only on imports of the modules of the pinned interface.

**Brief:**

Write the tests of the request context of devops and of its typed providers. devops is a closed service: it links no AGPL library but erp_models (D388, checked by backend/devops/tests/boundary), so it has its own context, filter, formatter and middleware, and never imports erp_logging.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Tests and Logging; unittest.mock is not used.

- LogContext: enter and leave restore the previous context; two asyncio tasks keep their own tags; '-' for what is not bound.
- LogContextFilter and JsonLinesFormatter: the fields, in order, and nothing else; a line break stays in one line.
- Middleware: an accepted X-Request-ID kept and sent back; a missing, blank, over-long or badly formed one replaced and never logged; the company of X-SimpleERP-Company bound when accepted; the feature (the tag) and the endpoint (the name) of the matched route bound before the endpoint runs, also for agent-runs and agent-rights, whose tags are on the decorators; nothing for an unknown path; a mounted application (mcp, assistant/mcp, a2a) binds its mount path without its first slash as endpoint and no feature; the previous context restored after a nested call and after a failure, which is logged at ERROR by its type and raised again.
- Trace (acceptance criterion 4): build the real application on a temporary store, call GET /v1/agent-runs?request=1 through httpx, write the records with LogContextFilter and JsonLinesFormatter, and assert that the Start lines of the endpoint, of DevOpsAgentService and of DevOpsAgentRepository carry the same request, the feature 'agent-runs' and the endpoint 'list_runs', and that the response has that X-Request-ID. Assert too that a company sent in the header is in the company tag and in no message.
- Logger file: update test_logger_yaml.py (the folder holds five files, so add none). It has two rotating files now, logs/devops.log and logs/devops.jsonl; every handler has the context filter; the classes it names come from colorlog, logging or erp_devops only, in place of the test that refuses every 'erp_' text.
- Providers: each answers the typed id of the interface, and refuses a blank text with the status of today.
- OpenAPI: in test_openapi.py keep the comparison with openapi-before.json unchanged, and add that no component is named CompanyId, RecordId, UserId or RequestId. The snapshot itself is not regenerated.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.

erp_devops.utils.log_context.log_context: class LogContext
  UNSET: ClassVar[str] = "-"
  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]
  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]
  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None
  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound
  @classmethod def request(cls) -> Optional[RequestId]
erp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)
  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True
erp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)
  FIELDS: ClassVar[Tuple[str, ...]] = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one
erp_devops.api.request_context.request_context: class RequestContextMiddleware
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"; COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company"; ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"   # full match, for both headers
  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None
  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.

erp_devops.api.dependencies (functions)
  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today
  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank
  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank
  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias="company", description="The voting company to keep.")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank
  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it
SEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.

erp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.

### <a id="k09"></a>K09: Tests of the A2A agent, the MCP servers' base, the assistant MCP server and the tool runner

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K28](#k28) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/a2a_agent/**`
- `backend/devops/tests/api/assistant_mcp_server/**`
- `backend/devops/tests/api/mcp_server/**`
- `backend/devops/tests/api/mounted_app/**`
- `backend/devops/tests/api/tool_runner/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/a2a_agent backend/devops/tests/api/assistant_mcp_server backend/devops/tests/api/mcp_server backend/devops/tests/api/mounted_app backend/devops/tests/api/tool_runner --collect-only -q` fails only on imports of the modules of the pinned interface.

**Brief:**

Update the tests of the protocol classes of devops for D589 and D591. The folders a2a_agent, assistant_mcp_server and tool_runner already hold five Python files: extend the existing files and add none.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.

- The first record logged by A2aAgent.serve_card and serve_rpc, and by AssistantMcpServer.list_tools and call_tool, is at INFO and starts with 'Start '.
- The company of a call is a CompanyId, read from the X-SimpleERP-Company header of the caller, and None when the header is absent or blank; the endpoint reached by the tool receives the same text as today.
- ToolRunner.invoke forwards the bound request id: called inside LogContext.enter(...), the inner request carries X-Request-ID with that id and the same id is in the logs of the endpoint it reaches; outside any context it sends none.
- Neither the company, the arguments nor the content is in a log message.
- The tool input schemas stay the same documents, with plain strings for the ids.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.
erp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None
erp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]

erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged
erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'
The first statement of these four methods is self.logger.info("Start ...", ...).
erp_devops.api.tool_runner.tool_runner.ToolRunner
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged

### <a id="k10"></a>K10: Tests of the agent and platform domains of devops: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K29](#k29) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/agent/**`
- `backend/devops/tests/service/platform/**`
- `backend/devops/tests/service/bases/**`
- `backend/devops/tests/storage/agent/**`
- `backend/devops/tests/storage/platform/**`
- `backend/devops/tests/api/v1/agent/**`
- `backend/devops/tests/api/v1/platform/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/platform backend/devops/tests/service/bases backend/devops/tests/storage/agent backend/devops/tests/storage/platform backend/devops/tests/api/v1/agent backend/devops/tests/api/v1/platform --collect-only -q` collects with no error.

**Brief:**

Update the tests of the agent domain (runs, reads, rights, quality) and of the platform domain (audit, configuration, health, log, guard) of devops. Change the files the typed ids touch, and extend existing files where a folder already holds five.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Rules: AGENT.md, Tests and Logging.

- Services and repositories are called with RecordId where the interface says so, and return records whose ids are typed. The JSON lines files keep their content: ids as plain texts, and a line written before the change is read back.
- The customer references compared by decide_read and authorise are RecordId, with the decisions of today.
- Every path, status and body of the endpoints stays: an unknown or blank run answers 404, an invalid audit query 422.
- The first record logged by each endpoint and by each public method of the services and repositories, the unsupported operations included, is at INFO and starts with 'Start '; an unsupported operation still raises SEOperationNotSupportedError. A parametrised test per class is enough.
- Each branch of the three match statements of DevOpsAgentService logs one INFO line that names it.
- No message holds a customer reference, a company or the content of a read.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)

erp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])
  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged
erp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper
erp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId
erp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId
erp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId
QualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged
Endpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k11"></a>K11: Tests of the copy domain of devops: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K30](#k30) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/copy/**`
- `backend/devops/tests/service/jobs/test_copy_refresh_job.py`
- `backend/devops/tests/service/factories/test_copy_refresh_job.py`
- `backend/devops/tests/storage/copy/**`
- `backend/devops/tests/api/v1/copy/**`
- `backend/devops/tests/api/copy_mcp_server/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/service/factories backend/devops/tests/storage/copy backend/devops/tests/api/v1/copy backend/devops/tests/api/copy_mcp_server --collect-only -q` collects with no error.

**Brief:**

Update the tests of the masked copies of devops: the service, the masker, the refresh job and its factory, the two repositories, the endpoints and the copy MCP server.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.

- The calls take RecordId and CompanyId as in the interface, and the copies, reads and summaries hold them. The stored files keep their names and their content: ids as plain texts, and a file written before the change is read back. A run id that cannot name a file is refused as today.
- A copy_status answer, the MCP configuration (header X-SimpleERP-Run) and every HTTP body hold plain texts, with the statuses of today: 404 for an unknown or blank run and for an unknown company, 409, 502.
- The MCP tools keep an input schema where company_id is a plain string; a call without its run header is refused; an unknown tool is refused and audited with the company 'unknown' when it names none.
- The first record logged by each endpoint, each public method of CopyService, CopyRepository and CompanySourceRepository (the unsupported operations included), CopyMcpServer.call_tool and its five tool methods is at INFO and starts with 'Start '.
- Each branch of the match on CopyTool logs one INFO line that names it.
- No message holds a company or a value read from a copy.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)

erp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])
  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory
  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue
  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId
erp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy
erp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged
erp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]
erp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId
Endpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged
erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'
The first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k12"></a>K12: Tests of the request domain of devops: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K31](#k31) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/**`
- `backend/devops/tests/storage/request/**`
- `backend/devops/tests/api/v1/request/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request backend/devops/tests/api/v1/request --collect-only -q` collects with no error.

**Brief:**

Update the tests of the customer requests, their statuses and their votes in devops. Many of these folders already hold five Python files: extend the existing files, or use a sub-folder.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Tests and Logging.

- The calls take CompanyId for a company and RecordId for a submission, as in the interface, and the records hold them. The stored files keep their names and content: ids as plain texts, and a file written before the change is read back. A reference that cannot name a file still gives None.
- Every path, status and body stays: 403 without a company, 404 for an unknown or blank reference, 422 for a blank company filter of the votes, 409 for a second vote. Lists, facets, filters and views give the same plain texts.
- Past the vote threshold, a declined request, already public, is studied again, as today.
- The first record logged by each endpoint and by each public method of RequestService, RequestStatusService, RequestVoteService and their repositories, the sync methods and the unsupported operations included, is at INFO and starts with 'Start '. A parametrised test per class is enough.
- Each branch of the match statements of RequestService and RequestStatusService logs one INFO line that names it.
- No message holds a company, the text of a request, a comment or any other typed value: the company is in the context tag only.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.

erp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged
erp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged
erp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]
erp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId
erp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)
erp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)
Endpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k13"></a>K13: Tests of the github and spend domains of devops: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K32](#k32), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/github/**`
- `backend/devops/tests/service/spend/**`
- `backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py`
- `backend/devops/tests/storage/github/**`
- `backend/devops/tests/storage/spend/**`
- `backend/devops/tests/api/v1/github/**`
- `backend/devops/tests/api/v1/spend/**`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/service/spend backend/devops/tests/storage/github backend/devops/tests/storage/spend backend/devops/tests/api/v1/github backend/devops/tests/api/v1/spend --collect-only -q` collects with no error.

**Brief:**

Update the tests of the github domain (USER features, USER tickets, vulnerability cases) and of the spend domain (budgets, costs) of devops. Many of these folders already hold five Python files: extend the existing files, or use a sub-folder.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.

- A run is named by a RecordId in CostService and RunCost; the draft of a USER ticket names its waiting request by a RecordId. Issue numbers and request numbers stay ints, and the identifiers of GitHub (ghsa_id, advisory) stay texts.
- Every path, status and body stays, with plain texts in the JSON.
- The first record logged by each endpoint and by each public method of the services (UserFeatureService, UserTicketService, VulnerabilityCaseService, BudgetService, CostService) and repositories (UserTicketRepository, VulnerabilityCaseRepository, VulnerabilityRepository, BudgetRepository), the sync methods and the unsupported operations included, is at INFO and starts with 'Start '. A parametrised test per class is enough.
- Each branch of the match statements of UserTicketService, VulnerabilityCaseService and BudgetService logs one INFO line that names it.
- No message holds a token, an installation key, the text of an issue or an advisory. No X-Request-ID is sent to GitHub, which is not a service of SimpleERP.

Interface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.
Models: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId; TicketDraft.reference: RecordId

erp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged
erp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged
erp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged
Endpoints of api/v1/github and api/v1/spend: signatures unchanged
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k14"></a>K14: Test of the database and middleware packages in the manifests and uv.lock

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `tests/layout/dependencies/test_database_packages.py`

**Done when:** `uv run pytest tests/layout/dependencies --collect-only -q` collects with no error. The test fails until the manifests are changed.

**Brief:**

Write one test class that reads the pyproject.toml files and uv.lock with tomllib and checks the packages this ticket adds, so that T1.53 and T1.54 change no shared file.

Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Tests.

Check, by parametrised cases: the requirements of the interface are in the dependencies of each project; uv.lock holds each of these packages, and the entry of each workspace project lists them; devops depends on no workspace project but erp-models.

Interface (the tests and the code meet on it): Dependencies by manifest (names after normalisation, the extras in brackets):
backend/devops/pyproject.toml: sqlalchemy[asyncio], psycopg[binary], alembic
backend/shared/outbox/pyproject.toml: sqlalchemy, psycopg[binary], alembic
backend/shared/metering/pyproject.toml: sqlalchemy, erp-logging
backend/shared/logging/pyproject.toml: fastapi
uv.lock: packages sqlalchemy, psycopg, alembic; the packages devops, erp-outbox, erp-metering and erp-logging list them as above.

### <a id="k15"></a>K15: Write the three log scanners of D589 and accept a log before an unsupported operation

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `tests/conventions/logs/entry_logs/entry_log_scanner.py`
- `tests/conventions/logs/case_logs/case_log_scanner.py`
- `tests/conventions/logs/logger_files/logger_file_scanner.py`
- `tests/conventions/entities/operations/entity_operation_scanner.py`

**Done when:** `uv run pytest tests/conventions/logs/entry_logs/test_entry_log_scanner.py tests/conventions/logs/case_logs/test_case_log_scanner.py tests/conventions/logs/logger_files/test_logger_file_scanner.py tests/conventions/entities/operations -n 2` passes, and `uv run ruff check tests/conventions` passes.

**Brief:**

Write the scanners that the tests of tests/conventions/logs/entry_logs, case_logs and logger_files use, on the base LogScanner of tests/conventions/logs/log_scanner.py, in the shape of tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). Rules: AGENT.md, File shape, Typing (no Any, no object, no union written with a bar) and Harness code.

- EntryLogScanner finds the mounted applications by following the base names of the classes of the api/ folder up to MountedApp, across files.
- CaseLogScanner reads every ast.Match of source_folders(root), erp_models left out, and never the harness.
- LoggerFileScanner reads the YAML with yaml.safe_load and reports a missing or unreadable file instead of raising.
- In entity_operation_scanner.py, _is_exact_body accepts one INFO log between the docstring and the raise, and its docstrings say so. Nothing else of that rule changes.
The three existing log rules of T1.45 stay as they are. The tests on the whole repository stay red until the code tasks are integrated; do not touch the code they report.

Interface (the tests and the code meet on it): tests/conventions/logs/entry_logs/entry_log_scanner.py
  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner
    def __init__(self, root: Path) -> None
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:&lt;line> &lt;qualified name>: the first statement is not an INFO log that starts with Start'
  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.
  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.
  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.

tests/conventions/logs/case_logs/case_log_scanner.py
  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:&lt;line> &lt;qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.
  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.

tests/conventions/logs/logger_files/logger_file_scanner.py
  class LoggerFileScanner(LogScanner)
    def breaches(self, under: str = "") -> List[str]
  Text of a breach: '&lt;path>:1 &lt;handler, filter or file name>: &lt;reason>'
  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.

tests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported("&lt;its name>").

### <a id="k16"></a>K16: OpaqueId read and written as plain text, with UserId and RequestId

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K18](#k18), [K19](#k19), [K20](#k20), [K21](#k21), [K27](#k27), [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/base/opaque_id.py`
- `backend/models/src/erp_models/ids/user_id.py`
- `backend/models/src/erp_models/ids/request_id.py`
- `backend/models/src/erp_models/ids/exceptions/user_id_exceptions.py`
- `backend/models/src/erp_models/ids/exceptions/request_id_exceptions.py`
- `backend/models/src/erp_models/ids/exceptions/__init__.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/base backend/models/tests/ids backend/models/tests/idempotency -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.

**Brief:**

Make OpaqueId read and write plain text, and add the two new id types.

Specifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md). Design page: docs/technical/architecture/repository-layout.md (the ids kind). Rules: AGENT.md, Pydantic models, Exceptions and Docstrings; erp_models never logs.

OpaqueId stays a frozen Pydantic model with its one field. The installed versions are pydantic 2.14.4 and fastapi 0.165.1. The schema is the delicate part: a model has a reference in its core schema, so overriding __get_pydantic_json_schema__ alone still gives a $ref and a component, which would change the OpenAPI documents. One way that should work is to wrap the model's schema in __get_pydantic_core_schema__ in a core_schema.json_or_python_schema whose two branches are a before-validator (text to mapping) around it, with a serializer that gives the value, and to return {"type": "string"} from __get_pydantic_json_schema__ without calling its handler: the wrapper has no reference, so it stays inline, and a field keeps its title. Prove whatever you choose with the tests: no $ref and no $defs in either mode, the title kept, the constructor with value= still working, model_copy and hash unchanged. Use model_validator and model_serializer instead if they meet the same tests.

The type's own INVALID_VALUE exception is raised for a blank text, from a text as from a mapping. An id of another kind is refused.

UserId and RequestId are written as erp_models.ids.record_id.RecordId, with their exceptions as record_id_exceptions.py. Do not edit backend/models/importers.yaml: the integration redraws it.

Interface (the tests and the code meet on it): erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)
  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue
  value: str
  def __str__(self) -> str                       # the value
  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue
      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged
  Reads a text, {"value": text} or an instance. Is written as its text by model_dump, model_dump(mode="json") and model_dump_json. Its JSON schema is an inline {"type": "string"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.
erp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.
erp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue
erp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue
erp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)
erp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)
Both pairs re-exported by erp_models.ids.exceptions.

### <a id="k17"></a>K17: Add sqlalchemy, psycopg, alembic and the middleware's packages to the manifests and uv.lock

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K14](#k14) | [K21](#k21), [K40](#k40), [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/pyproject.toml`
- `backend/shared/outbox/pyproject.toml`
- `backend/shared/metering/pyproject.toml`
- `backend/shared/logging/pyproject.toml`
- `uv.lock`

**Done when:** `uv run pytest tests/layout/dependencies -n 2` and `uv run --package devops pytest backend/devops/tests/boundary` pass, and `uv lock --check` exits 0.

**Brief:**

Add the dependencies and lock them. This is the only task of the ticket that changes a manifest or uv.lock.

Specifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Mono-repo.

- backend/devops: sqlalchemy[asyncio]>=2.0, psycopg[binary]>=3.2, alembic>=1.14. devops links no AGPL library of the workspace but erp-models: never add erp-logging there.
- backend/shared/outbox: sqlalchemy>=2.0, psycopg[binary]>=3.2, alembic>=1.14.
- backend/shared/metering: sqlalchemy>=2.0, and erp-logging with its workspace source, for the request id it forwards.
- backend/shared/logging: fastapi>=0.115, for its request-context middleware, and a dev dependency group with the HTTP client that backend/shared/context/pyproject.toml uses for its own tests.
Then run `uv lock` and change no version that the new packages do not need. No code uses sqlalchemy, psycopg or alembic in this ticket: T1.53 and T1.54 do.

### <a id="k22"></a>K22: Start line of the country pack repository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K06](#k06) | [K40](#k40) |

**Files** (only this task may change them in its wave):

- `backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py`

**Done when:** `uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2` passes, as do `uv run mypy backend/shared/country-rules/src` and `uv run ruff check backend/shared/country-rules`.

**Brief:**

Make the first statement after the docstring of CountryPackRepository.get one INFO log that names the operation and the country, with lazy arguments, such as self.logger.info("Start reading the country pack %s.", country). Its other logs stay at their levels, and the line that says what was done stays at the end.

Specification: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Logging and Messages. Change no signature.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id): not used by this module.
erp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack
The first statement of each public method of the repository is self.logger.info("Start ...", ids).

### <a id="k18"></a>K18: Type the ids of the context, event, metering and synthetic models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K16](#k16) | [K23](#k23), [K24](#k24), [K25](#k25), [K38](#k38) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/context/record_ref.py`
- `backend/models/src/erp_models/context/request.py`
- `backend/models/src/erp_models/context/user.py`
- `backend/models/src/erp_models/events/envelope.py`
- `backend/models/src/erp_models/events/usage.py`
- `backend/models/src/erp_models/schema/metering/paid_call.py`
- `backend/models/src/erp_models/schema/metering/reservation.py`
- `backend/models/src/erp_models/schema/metering/settlement.py`
- `backend/models/src/erp_models/testing/synthetic/company.py`
- `backend/models/src/erp_models/testing/synthetic/user.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/context backend/models/tests/events backend/models/tests/schema/metering backend/models/tests/testing -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.

**Brief:**

Convert the identifiers of these models to their opaque ids.

Specification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.

In each mode="before" validator, start with `text = <IdType>.text_of(value)`, then keep the check and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. A field that already held an opaque id (company_id, event_id, the ids of the synthetic models) now also accepts a plain text, and still accepts the mapping and an instance. None still becomes the default where there is one. Update the type in the class docstring and in the validator's signature, where Union is written with typing. Keep every field name and exception.
Other packages still read these fields as text until their own tasks run: do not change them. Do not edit backend/models/importers.yaml: the integration redraws it.

Interface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {"value": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.
erp_models.ids: company_id.CompanyId, record_id.RecordId, user_id.UserId, request_id.RequestId

erp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId
erp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId
erp_models.context.request.RequestContext: request_id: RequestId; user: UserContext
erp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId
erp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None
erp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None
erp_models.schema.metering.reservation.Reservation: reservation_id: RecordId
erp_models.schema.metering.settlement.Settlement: reservation_id: RecordId
erp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId
erp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId
Each field accepts a text, {"value": text} or an instance of its type, and raises the same field exception as today for anything else.

### <a id="k19"></a>K19: Type the ids of the records of erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K16](#k16) | [K38](#k38), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/records/agent/devops_agent/run/run.py`
- `backend/models/src/erp_models/records/agent/devops_agent/run/read.py`
- `backend/models/src/erp_models/records/copy/company/profile.py`
- `backend/models/src/erp_models/records/copy/company/snapshot.py`
- `backend/models/src/erp_models/records/copy/masked.py`
- `backend/models/src/erp_models/records/copy/read.py`
- `backend/models/src/erp_models/records/platform/audit/entry.py`
- `backend/models/src/erp_models/records/request/comment.py`
- `backend/models/src/erp_models/records/request/rating.py`
- `backend/models/src/erp_models/records/request/intake/bug_or_feature_request.py`
- `backend/models/src/erp_models/records/request/notice/notice.py`
- `backend/models/src/erp_models/records/request/offer/choice.py`
- `backend/models/src/erp_models/records/request/vote/vote.py`
- `backend/models/src/erp_models/records/request/webhook/webhook.py`
- `backend/models/src/erp_models/records/spend/cost/run.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/records -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.

**Brief:**

Convert the identifiers of these records to their opaque ids.

Specification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.

In each mode="before" validator of a converted field, start with `text = <IdType>.text_of(value)`, then keep the pattern, the length and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. None still becomes the default where there is one. Update the class docstring and the signatures. Keep every field name, description and exception, so that the JSON schema and the stored JSON lines stay the same.
Model validators, properties and methods that compare or print these fields follow: compare ids with ids, and use .value where a text is needed.
Leave the ids of other systems and the numbers as they are: ghsa_id, advisory_id, request numbers, GitHub logins, and the `reference` of a read or a write, which names what was read and is no id.
Before you finish, grep the records folder for another company, record, user or request id held as str, convert it if it is in a file of this task, and report any other in your result. Do not edit backend/models/importers.yaml: the integration redraws it.

Interface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {"value": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.
erp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId

Each field below accepts a text, {"value": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.
records.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]
records.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]
records.copy.company.profile.CompanyProfile: company_id: CompanyId
records.copy.company.snapshot.CompanySnapshot: company_id: CompanyId
records.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId
records.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId
records.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]
records.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId
records.spend.cost.run.RunCost: run_id: RecordId
(all under erp_models)

### <a id="k20"></a>K20: Type the ids of the request and response schemas, and correct the description of vote_threshold

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K03](#k03), [K16](#k16) | [K27](#k27), [K38](#k38), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/requests/assistant/tool_call.py`
- `backend/models/src/erp_models/schema/requests/copy/refresh.py`
- `backend/models/src/erp_models/schema/requests/github/read/read.py`
- `backend/models/src/erp_models/schema/requests/platform/audit/query.py`
- `backend/models/src/erp_models/schema/requests/request/intake/submission.py`
- `backend/models/src/erp_models/schema/requests/request/request/filter.py`
- `backend/models/src/erp_models/schema/requests/request/status/query.py`
- `backend/models/src/erp_models/schema/requests/request/vote/casting.py`
- `backend/models/src/erp_models/schema/requests/request/vote/query.py`
- `backend/models/src/erp_models/schema/responses/copy/summary.py`
- `backend/models/src/erp_models/schema/responses/github/user/ticket/draft.py`
- `backend/models/src/erp_models/schema/responses/request/request/item.py`
- `backend/models/src/erp_models/schema/responses/request/request/intake_receipt.py`
- `backend/models/src/erp_models/schema/responses/request/status/item.py`
- `backend/models/src/erp_models/configuration/request/status.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/schema backend/models/tests/configuration -n 2` passes, but for the metering models of another task, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.

**Brief:**

Convert the identifiers of these schemas to their opaque ids, and correct one description.

Specifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.

In each mode="before" validator of a converted field, start with `text = <IdType>.text_of(value)`, then keep the pattern, the length and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. None still becomes the default where there is one. Update the class docstrings and signatures. Keep every field name, description, default and exception: the OpenAPI documents must not change.
RequestFilter is bound by FastAPI as a query model: its `company` is read from the text of the query, and its `filters` still give plain texts (use .value). In the same way, any property or method of these models that hands a text out uses .value.
The `reference` of RequestItem, IntakeReceipt, RequestStatusItem and TicketDraft holds the submission identifier, so it is a RecordId. The `reference` of ReadRequest names what is asked and stays a text.
vote_threshold: write the description of the interface in the Field and in the class docstring. No other text of that file changes.
Before you finish, grep the schema folder for another company, record, user or request id held as str, convert it if it is in a file of this task, and report any other in your result. Do not edit backend/models/importers.yaml: the integration redraws it.

Interface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {"value": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.
erp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId

Each field below accepts a text, {"value": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.
schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]
schema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId
schema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]
schema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]
schema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId
schema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts
schema.requests.request.status.query.RequestStatusQuery: company: CompanyId
schema.requests.request.vote.casting.VoteCasting: company: CompanyId
schema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]
schema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId
schema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId
schema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId
schema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId
schema.responses.request.status.item.RequestStatusItem: reference: RecordId
(all under erp_models)

erp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'

### <a id="k21"></a>K21: erp_logging: feature and endpoint in the context, and the request-context middleware

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K16](#k16), [K17](#k17) | [K25](#k25), [K35](#k35), [K26](#k26), [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/src/erp_logging/context/log_context.py`
- `backend/shared/logging/src/erp_logging/filters/context_filter.py`
- `backend/shared/logging/src/erp_logging/formatters/json_lines_formatter.py`
- `backend/shared/logging/src/erp_logging/middlewares/__init__.py`
- `backend/shared/logging/src/erp_logging/middlewares/request_context.py`
- `backend/shared/logging/conf/logger.yaml`
- `backend/shared/logging/src/erp_logging/middlewares/request_context_error.py`

**Done when:** `uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes, as do `uv run mypy backend/shared/logging/src`, `uv run ruff check backend/shared/logging` and `uv run pytest tests/conventions/loggers tests/conventions/shared_names -n 2`.

**Brief:**

Carry the feature and the endpoint in the log context, and write the middleware that binds the context of each HTTP request.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), the observability budget (docs/specs/05-non-functional/observability.md), the design page docs/technical/operations/observability.md. Rules: AGENT.md, Logging, File shape and Docstrings.

The middleware is a pure ASGI class, as CompanyContextMiddleware of backend/shared/context, so that the ContextVars are bound in the task that runs the route. For an http scope it:
1. keeps the incoming X-Request-ID when the whole text matches ACCEPTED_PATTERN, else makes a new one, then builds the RequestId;
2. builds the CompanyId of the company_header when its text matches, else binds none;
3. finds the route before the application runs, by asking each route of scope["app"] whether it fully matches the scope: the feature is its first tag and the endpoint its name. Check on the installed fastapi 0.165.1 and starlette 1.10.0 how included routers appear among the routes, and walk into them if they are nested. A Mount gives its path without its first slash as endpoint, and no feature. No match binds neither;
4. remembers the previous values, binds, calls the application with a copied scope whose only X-Request-ID header is the bound id, and adds the header to the response start message;
5. restores the previous values in a finally. On an exception, it logs at ERROR the type of the error, never its text, and raises it again.
Any other scope passes through untouched. A refused header text is never logged. The middleware runs for every event: say so in its Notes.

Add the feature and the endpoint to the coloured format of the reference conf/logger.yaml; its JSON-lines handler stays.

Interface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.

erp_logging.context.log_context: class LogContext
  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]
  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None
  @classmethod def clear(cls) -> None
  @classmethod def company(cls) -> Optional[CompanyId]
  @classmethod def request(cls) -> Optional[RequestId]
  @classmethod def feature(cls) -> Optional[str]
  @classmethod def endpoint(cls) -> Optional[str]

erp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.

erp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)
  FIELDS = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint")

erp_logging.middlewares.request_context: class RequestContextMiddleware
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"   # full match, for the request id and for the company
  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None
  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
A new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.

### <a id="k23"></a>K23: erp_context with typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K18](#k18) | [K26](#k26), [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/shared/context/src/erp_context/api/company_context/company_context.py`
- `backend/shared/context/src/erp_context/api/problem/problem_builder.py`
- `backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py`
- `backend/shared/context/src/erp_context/api/refusal/refusal.py`
- `backend/shared/context/src/erp_context/api/rights/rights_guard.py`
- `backend/shared/context/src/erp_context/service/company_context/company_context.py`
- `backend/shared/context/src/erp_context/service/rights/rights.py`

**Done when:** `uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, as do `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context`. `uv run pytest tests/conventions/logs` reports nothing under backend/shared/context.

**Brief:**

Apply the typed ids and the logs to the company context and rights library.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Logging, Messages and Typing.

- CompanyContextMiddleware builds the RequestId and the UserId from its headers as soon as they are read, and hands typed ids on. Its behaviour stays: the same refusals, codes and bodies. It already reads the request header, which the log middleware rewrites when a service mounts both, so the two share one id.
- ProblemBuilder and the handlers write the text of the request id (.value) in Problem.instance.
- RightsGuard builds its RecordRef with a RecordId.
- The first statement after the docstring of every public method of CompanyContextService and RightsService is one INFO log that starts with 'Start ', with lazy arguments and ids only. The one-line methods peek and allowed have it too.
- Each case of the match on the policy's vote holds one INFO log naming the branch (denied, allowed, abstained) with the action, never the content of a record.
- Docstrings that say a method stays silent, or that logs are at DEBUG, follow the code.
RequestContextStore is neither a Service nor a Repository: it does not change.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.
erp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)

erp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged
  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None
erp_context.api.problem.problem_builder.ProblemBuilder
  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id
erp_context.service.company_context.company_context.CompanyContextService
  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext
erp_context.service.rights.rights.RightsService
  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None
The first statement of each of these public service methods is self.logger.info("Start ...", ids).

### <a id="k24"></a>K24: erp_testing builds typed ids

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K18](#k18) | [K39](#k39) |

**Files** (only this task may change them in its wave):

- `backend/shared/testing/src/erp_testing/context/synthetic_company_context.py`
- `backend/shared/testing/src/erp_testing/synthetic/user_builder.py`
- `backend/shared/testing/src/erp_testing/synthetic/company_builder.py`

**Done when:** `uv run --package erp-testing pytest backend/shared/testing/tests/context backend/shared/testing/tests/synthetic backend/shared/testing/tests/plugin -n 2` passes, as do `uv run mypy backend/shared/testing/src` and `uv run ruff check backend/shared/testing`.

**Brief:**

Make the test helpers build the typed ids of the shared models.

Specification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Typing and Docstrings.

UserBuilder gives each SyntheticUser a UserId, with the same text as today for the same seed. SyntheticCompanyContext hands that UserId, the CompanyId and a RequestId to the context it binds. CompanyBuilder changes only if it passes an id as text. No other behaviour changes.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.
erp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId)

erp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.
erp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value="synthetic-&lt;company id>").

### <a id="k25"></a>K25: erp_metering: typed reservations, forwarded X-Request-ID and Start lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K06](#k06), [K18](#k18), [K21](#k21) | [K40](#k40) |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/src/erp_metering/storage/metering_server/metering_server.py`
- `backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py`
- `backend/shared/metering/src/erp_metering/service/metering/metering_client.py`

**Done when:** `uv run --package erp-metering pytest backend/shared/metering/tests -n 2` passes, as do `uv run mypy backend/shared/metering/src` and `uv run ruff check backend/shared/metering`. `uv run pytest tests/conventions/logs` reports nothing under backend/shared/metering.

**Brief:**

Apply the typed ids and the logs to the metering client, and forward the request id to the metering server.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md: the request id is forwarded on every call to another service), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages and Typing.

- MeteringServerRepository._send adds X-Request-ID with the text of LogContext.request() when one is bound, beside the content type, and nothing when none is.
- The first statement after the docstring of check_budget, reserve, settle and release is one INFO log that starts with 'Start ', with ids only and never a cost. The INFO line that says what was done stays at the end.
- reservation_id is a RecordId everywhere; the paths of the metering server use its text.
- UsageEventWriter changes only where it reads an id as text.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.
erp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]
erp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)

erp_metering.storage.metering_server.metering_server.MeteringServerRepository
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck
  async def reserve(self, paid_call: PaidCall) -> Reservation
  async def settle(self, settlement: Settlement) -> Settlement
  async def release(self, reservation_id: RecordId) -> None
erp_metering.service.metering.metering_client.MeteringClient
  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged
The first statement of each public method of the repository is self.logger.info("Start ...", ids).

### <a id="k27"></a>K27: devops foundation: its own log context and middleware, the logger file and the typed providers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K08](#k08), [K16](#k16), [K20](#k20) | [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33), [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/utils/log_context/__init__.py`
- `backend/devops/src/erp_devops/utils/log_context/log_context.py`
- `backend/devops/src/erp_devops/utils/log_context/log_context_filter.py`
- `backend/devops/src/erp_devops/utils/json_lines_formatter/__init__.py`
- `backend/devops/src/erp_devops/utils/json_lines_formatter/json_lines_formatter.py`
- `backend/devops/src/erp_devops/api/request_context/__init__.py`
- `backend/devops/src/erp_devops/api/request_context/request_context.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/conf/logger.yaml`
- `backend/devops/src/erp_devops/api/request_context/request_context_error.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/utils backend/devops/tests/conf backend/devops/tests/boundary backend/devops/tests/api/request_context/test_request_context.py backend/devops/tests/api/test_dependencies.py -n 2` passes, as does `uv run ruff check backend/devops`, and `uv run mypy backend/devops/src` shows no error in the files of this task. The trace test passes once the agent domain logs its Start lines.

**Brief:**

Give devops the request's context and the typed ids its endpoints depend on.

devops is a closed service: it may not import or copy erp_logging or any AGPL library but erp_models (D388). Write these classes apart, from the interface below and the Python and ASGI documentation, without opening or copying the files of backend/shared/logging: backend/devops/tests/boundary fails on 20 copied lines.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Layout, Logging, File shape and Docstrings. In devops, never pass a logger to a class you build.

- Middleware: a pure ASGI class. For an http scope it keeps an accepted X-Request-ID or makes one, binds the company of X-SimpleERP-Company when its text is accepted, finds the route among those of scope["app"] before the application runs (first tag as feature, name as endpoint; a Mount gives its path without its first slash as endpoint and no feature; no match gives neither), enters the context, hands on a copied scope whose only X-Request-ID header is the bound id, adds the header to the response start message, and leaves the context in a finally. On an exception it logs the type at ERROR and raises it again. Check on the installed fastapi 0.165.1 and starlette 1.10.0 how included routers appear among the routes, and walk into them if they are nested. Other scopes pass through. A refused header text is never logged. Mark it '- Runs for every event' in its Notes.
- app.py: mount it with application.add_middleware, and say so in the Notes.
- conf/logger.yaml: a context filter on every handler (LogContextFilter, service devops), the request, feature and endpoint in both coloured formats, and a rotating JSON-lines file logs/devops.jsonl in root.handlers, with the sizes of the existing file handler.
- dependencies.py: the providers of the interface. FastAPI refuses a Pydantic model as a path or a query scalar, so the raw text is read here and nowhere else, and the endpoints receive the typed id. Each provider logs at DEBUG like the others, at ERROR before it raises, and never the text or the company. get_audit_query takes over the try block of api/v1/platform/audit.py, with the same 422; the endpoint itself is changed by another task.
The OpenAPI document must stay equal to backend/devops/tests/api/openapi-before.json, parameter order included, once the endpoints use the providers.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.

erp_devops.utils.log_context.log_context: class LogContext
  UNSET: ClassVar[str] = "-"
  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]
  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]
  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None
  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound
  @classmethod def request(cls) -> Optional[RequestId]
erp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)
  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True
erp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)
  FIELDS: ClassVar[Tuple[str, ...]] = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one
erp_devops.api.request_context.request_context: class RequestContextMiddleware
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"; COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company"; ACCEPTED_PATTERN: ClassVar[str] = r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}"   # full match, for both headers
  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None
  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None
  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.

erp_devops.api.dependencies (functions)
  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today
  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank
  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank
  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias="company", description="The voting company to keep.")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank
  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it
SEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.

erp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.

### <a id="k35"></a>K35: README and graph of backend/shared/logging

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K21](#k21) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/logging/README.md`
- `backend/shared/logging/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` prints nothing.

**Brief:**

Update the README of erp_logging with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.

Say, from the code: the five tags of LogContext, ContextFilter and JsonLinesFormatter; what RequestContextMiddleware does step by step (which X-Request-ID it accepts, when it makes one, how it finds the feature and the endpoint, what it does for a mounted application, what it restores); how a service mounts it, with a short example; the three handlers of the reference conf/logger.yaml; the new fastapi dependency. Put the middleware in the Mermaid diagram.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). The READMEs' graphs of the container folders belong to no task.

### <a id="k38"></a>K38: README and graph of backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 4 | [K18](#k18), [K19](#k19), [K20](#k20) | none |

**Files** (only this task may change them in its wave):

- `backend/models/README.md`
- `backend/models/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.

**Brief:**

Update the README of erp_models with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`.

Say, from the code: the four opaque ids (CompanyId, RecordId, UserId, RequestId) and what each names; how an id is built, read from a text or from the {"value": ...} form, written as its text, and shown as a plain string in a JSON schema; OpaqueId.text_of, which the validators start with; that ids of other systems and request numbers are not opaque ids. Correct the examples that show an id as {"value": ...}, and the sentence on vote_threshold if it says a request is made public.

Specifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). backend/models/importers.yaml belongs to no task.

### <a id="k26"></a>K26: platform: Start lines, the mounted request-context middleware and its logger file

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K07](#k07), [K21](#k21), [K23](#k23) | [K34](#k34), [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/platform/src/erp_platform/api/app.py`
- `backend/platform/src/erp_platform/api/v1/health/health.py`
- `backend/platform/src/erp_platform/service/contract/contract.py`
- `backend/platform/src/erp_platform/service/health/health.py`
- `backend/platform/src/erp_platform/service/problem/problem.py`
- `backend/platform/src/erp_platform/storage/contract/contract.py`
- `backend/platform/src/erp_platform/storage/problem/problem.py`
- `backend/platform/conf/logger.yaml`

**Done when:** `uv run --package platform pytest backend/platform/tests -n 2` passes, as do `uv run mypy backend/platform/src` and `uv run ruff check backend/platform`. `uv run pytest tests/conventions/logs` reports nothing under backend/platform.

**Brief:**

Trace every entry point of platform with the request's context.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Logging and Messages.

- AppFactory.build mounts RequestContextMiddleware around CompanyContextMiddleware: the middleware added last is the outermost, so add it after. Build the ContextConfig once, and give its company_header to the new middleware.
- The first statement after the docstring of the health endpoint and of every public method of the three services and two repositories is one INFO log that starts with 'Start ', with lazy arguments. An unsupported operation is that log, then raise self._unsupported("&lt;its name>"). The INFO line that says what was done stays at the end. Log codes, paths of the contract and statuses, never the content of a document or a typed value.
- conf/logger.yaml already has the JSON-lines handler and the context filter: add the feature and the endpoint to its coloured format.
- Update the Notes of AppFactory. The OpenAPI document does not change.

Interface (the tests and the code meet on it): erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = "X-Request-ID"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex
erp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound
erp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = ("time", "level", "logger", "message", "service", "company", "request", "feature", "endpoint")

erp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig
erp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info("Start ...", ...), and an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k28"></a>K28: devops A2A agent, assistant MCP server and tool runner: Start lines, typed company, forwarded request id

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K09](#k09), [K20](#k20), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py`
- `backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py`
- `backend/devops/src/erp_devops/api/mcp_server/mcp_server.py`
- `backend/devops/src/erp_devops/api/tool_runner/tool_runner.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/api/a2a_agent backend/devops/tests/api/assistant_mcp_server backend/devops/tests/api/mcp_server backend/devops/tests/api/mounted_app backend/devops/tests/api/tool_runner -n 2` passes, but for a failure that comes from a domain file of another task, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs` reports none of them.

**Brief:**

Trace the protocol endpoints of devops and keep one request id across the in-process call of a tool.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md: the A2A and MCP endpoints are entry points), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages and Typing. In devops, never pass a logger to a class you build.

- The first statement after the docstring of serve_card, serve_rpc, list_tools and call_tool is one INFO log that starts with 'Start ', with lazy arguments: the method or the tool's name when it is known to the catalogue, never the arguments or the company. The abstract call_tool of McpServer has none, and `serve` stays marked '- Runs for every event'.
- The company of an AssistantToolCall is built as a CompanyId from the caller's header, None when absent or blank.
- ToolRunner.invoke sends the text of the company, and X-Request-ID with the text of LogContext.request() when one is bound, so that the inner request keeps the caller's id.
- The request_id parameter of A2aAgent._error is the JSON-RPC id of the caller's protocol, not a request id of SimpleERP: it stays a JsonValue.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.
erp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None
erp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]

erp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged
erp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'
The first statement of these four methods is self.logger.info("Start ...", ...).
erp_devops.api.tool_runner.tool_runner.ToolRunner
  REQUEST_HEADER: ClassVar[str] = "X-Request-ID"
  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged

### <a id="k29"></a>K29: devops agent and platform domains: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K10](#k10), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/agent/devops_agent.py`
- `backend/devops/src/erp_devops/service/agent/quality.py`
- `backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py`
- `backend/devops/src/erp_devops/service/bases/auditing.py`
- `backend/devops/src/erp_devops/service/platform/audit.py`
- `backend/devops/src/erp_devops/service/platform/configuration.py`
- `backend/devops/src/erp_devops/service/platform/health.py`
- `backend/devops/src/erp_devops/service/platform/log.py`
- `backend/devops/src/erp_devops/service/platform/utils/guard.py`
- `backend/devops/src/erp_devops/storage/agent/devops_agent.py`
- `backend/devops/src/erp_devops/storage/platform/audit.py`
- `backend/devops/src/erp_devops/storage/platform/configuration.py`
- `backend/devops/src/erp_devops/api/v1/agent/devops_agent.py`
- `backend/devops/src/erp_devops/api/v1/agent/quality.py`
- `backend/devops/src/erp_devops/api/v1/platform/audit.py`
- `backend/devops/src/erp_devops/api/v1/platform/health.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/platform backend/devops/tests/service/bases backend/devops/tests/storage/agent backend/devops/tests/storage/platform backend/devops/tests/api/v1/agent backend/devops/tests/api/v1/platform backend/devops/tests/api/request_context -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.

**Brief:**

Apply the typed ids and the logs to the agent runs, rights and quality, and to the audit, configuration, health and logging of devops, from the endpoint to the repository.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.

Logs:
- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids, with lazy arguments, such as self.logger.info("Start reading the run %s.", key). Properties, abstract methods and constructors have none. Replace a DEBUG line that said the same.
- An unsupported operation is that log, then raise self._unsupported("&lt;its name>").
- The INFO line that says what was done stays at the end, and the other levels stay as they are.
- Each case of the three match statements of DevOpsAgentService holds one INFO log naming its branch.
- Never log a company, a customer reference, a typed text or the content of a read.

Ids:
- Type them as the interface says. Where a text is needed (a file, a key of a stored line, an f-string with !r), use .value. A new audit entry gets RecordId(value=&lt;its new id>).
- get_run takes its id from get_run_id, and list_audit its query from get_audit_query, both of api/dependencies.py.
Every path, status, body and stored line stays. The OpenAPI document does not change.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)
erp_devops.api.dependencies: get_run_id(...) -> RecordId; get_audit_query(...) -> AuditQuery

erp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])
  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged
erp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper
erp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId
erp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId
erp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId
QualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged
Endpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k30"></a>K30: devops copy domain: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K11](#k11), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/copy/copy.py`
- `backend/devops/src/erp_devops/service/copy/masker.py`
- `backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py`
- `backend/devops/src/erp_devops/service/factories/copy_refresh_job.py`
- `backend/devops/src/erp_devops/storage/copy/copy.py`
- `backend/devops/src/erp_devops/storage/copy/company_source.py`
- `backend/devops/src/erp_devops/api/v1/copy/copy.py`
- `backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/service/factories backend/devops/tests/storage/copy backend/devops/tests/api/v1/copy backend/devops/tests/api/copy_mcp_server -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.

**Brief:**

Apply the typed ids and the logs to the masked copies of devops, from the endpoints and the MCP server to the repositories.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.

Logs:
- The first statement after the docstring of every endpoint, of every public method of CopyService, CopyRepository and CompanySourceRepository, and of call_tool and the five tool methods of CopyMcpServer is one INFO log that starts with 'Start ' and names the operation and its non-secret ids, with lazy arguments. An unsupported operation is that log, then raise self._unsupported("&lt;its name>"). The INFO line that says what was done stays at the end.
- Each case of the match on CopyTool holds one INFO log naming its branch. refuse_unknown_tool stays marked '- Runs for every event'.
- Never log a company or a value read: the run and the tool are enough.

Ids:
- Type them as the interface says. Use .value for a file name, a header, a JSON answer built by hand (copy_status, the X-SimpleERP-Run header of the MCP configuration) and an f-string with !r. The checks that keep a run id or a company from leaving its folder stay.
- The run header of the MCP server becomes a RecordId in _run_of_request, and the company of a call that names none is CompanyId(value=self.UNKNOWN_COMPANY).
- The SDK builds the input schema of a tool from its annotations: company_id typed CompanyId must give the same plain string property as today.
- status and mcp_config take their id from get_run_id of api/dependencies.py.
Every path, status, body and stored file stays.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)
erp_devops.api.dependencies: get_run_id(...) -> RecordId

erp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])
  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory
  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue
  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId
erp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy
erp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged
erp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]
erp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId
Endpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged
erp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'
The first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k31"></a>K31: devops request domain: typed ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K12](#k12), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/vote.py`
- `backend/devops/src/erp_devops/storage/request/request.py`
- `backend/devops/src/erp_devops/storage/request/status.py`
- `backend/devops/src/erp_devops/storage/request/vote.py`
- `backend/devops/src/erp_devops/api/v1/request/request.py`
- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request backend/devops/tests/api/v1/request -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.

**Brief:**

Apply the typed ids and the logs to the customer requests, their statuses and their votes, from the endpoint to the repository.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.

Logs:
- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync (rank, check, flag_late, acknowledge, resolve) or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (a request number, a ticket number, a submission id), with lazy arguments. Replace a DEBUG line that said the same; `submit` reworded to start with 'Start ' gains the INFO line that says what was done.
- An unsupported operation is that log, then raise self._unsupported("&lt;its name>"). The INFO line that says what was done stays at the end.
- Each case of the match statements of RequestService and RequestStatusService holds one INFO log naming its branch.
- Never log a company, the text of a request, a comment or a title: the company is in the context tag of the line. A refused reference is a typed value too: in RequestService.get and its endpoint, name the reference only once it matches REFERENCE_PATTERN, so the Start line says 'Start reading one request.'

Ids:
- Type them as the interface says; the local lists of companies are List[CompanyId]. Use .value for a file name, a pattern check, a facet, a sort key, a known value to mask, or an f-string with !r. The reference of a receipt and of an item is the submission's RecordId.
- The endpoints take the company from get_company, the vote filter from get_voter and the reference from get_reference, all of api/dependencies.py. Keep the order of the other parameters, so that the OpenAPI document does not change.
Every path, status, body and stored file stays.

Interface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.
Models: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.
erp_devops.api.dependencies: get_company(...) -> CompanyId; get_voter(...) -> Optional[CompanyId]; get_reference(...) -> RecordId

erp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged
erp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged
erp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]
erp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId
erp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)
erp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)
Endpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k32"></a>K32: devops github domain: Start lines, case logs and the typed draft reference

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K13](#k13), [K19](#k19), [K20](#k20), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/github/user/feature.py`
- `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/service/github/vulnerability_case.py`
- `backend/devops/src/erp_devops/storage/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/case.py`
- `backend/devops/src/erp_devops/storage/github/vulnerability/vulnerability.py`
- `backend/devops/src/erp_devops/api/v1/github/user/feature.py`
- `backend/devops/src/erp_devops/api/v1/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/storage/github backend/devops/tests/api/v1/github backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.

**Brief:**

Apply the logs to the USER features, the USER tickets and the vulnerability cases of devops, from the endpoint to the repository.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.

- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync (deadlines, item) or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (an issue number, an advisory already validated, a deadline), with lazy arguments. A raw query or path text that is not validated yet is a typed value: leave it out of the line.
- An unsupported operation is that log, then raise self._unsupported("&lt;its name>"). The INFO line that says what was done stays at the end.
- Each case of the match statements of UserTicketService and VulnerabilityCaseService holds one INFO log naming its branch.
- Never log a token, a key, the text of an issue or the content of an advisory.
- The reference of a TicketDraft is the RecordId of the waiting submission. The identifiers of GitHub (advisory, ghsa_id, issue numbers, logins) stay as they are, and changed_by stays a role.
- The calls to GitHub get no X-Request-ID: GitHub is not a service of SimpleERP.
Every path, status, body and stored line stays.

Interface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.
Models: TicketDraft.reference: RecordId; IntakeSubmission.submission_id: RecordId

erp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged
Endpoints of api/v1/github: signatures unchanged
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k33"></a>K33: devops spend domain: typed run ids, Start lines and case logs

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K13](#k13), [K19](#k19), [K27](#k27) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/spend/budget.py`
- `backend/devops/src/erp_devops/service/spend/cost.py`
- `backend/devops/src/erp_devops/storage/spend/budget.py`
- `backend/devops/src/erp_devops/api/v1/spend/budget.py`
- `backend/devops/src/erp_devops/api/v1/spend/cost.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/spend backend/devops/tests/storage/spend backend/devops/tests/api/v1/spend -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.

**Brief:**

Apply the typed ids and the logs to the budgets and the costs of devops, from the endpoint to the repository.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.

- The first statement after the docstring of every endpoint and of every public method of BudgetService, CostService and BudgetRepository is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (a request number, a run id), with lazy arguments, and never an amount typed by a person.
- An unsupported operation is that log, then raise self._unsupported("&lt;its name>"). The INFO line that says what was done stays at the end.
- Each case of the match on the state of a budget holds one INFO log naming its branch.
- A run is a RecordId; CostService reads it from DevOpsAgentRepository, whose read takes a RecordId. The request_id of the budgets and costs is a request number, an int, and stays one.
Every path, status, body and stored line stays, and so does the speed of the cost page, which tests/service/spend/cost checks.

Interface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.
Models: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId
erp_devops.storage.agent.devops_agent.DevOpsAgentRepository: async def read(self, key: RecordId) -> Optional[DevOpsAgentRun]

erp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged
erp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged
Endpoints of api/v1/spend: signatures unchanged
The first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported("&lt;its name>").

### <a id="k39"></a>K39: READMEs and graphs of backend/shared/context and backend/shared/testing

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K23](#k23), [K24](#k24) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/context/README.md`
- `backend/shared/context/.graphify/**`
- `backend/shared/testing/README.md`
- `backend/shared/testing/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/testing` print nothing.

**Brief:**

Update the two READMEs with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

erp_context, from the code: the UserId, CompanyId and RequestId of the bound context, the RecordId of a record reference, the Start line of each service method and the INFO line of each policy vote, and the order with the request-context middleware of erp_logging, which gives both one request id. erp_testing, from the code: the typed ids of the synthetic users, companies and context. Change only what the code changed.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).

### <a id="k40"></a>K40: READMEs and graphs of backend/shared/metering, outbox and country-rules

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 5 | [K17](#k17), [K22](#k22), [K25](#k25) | none |

**Files** (only this task may change them in its wave):

- `backend/shared/metering/README.md`
- `backend/shared/metering/.graphify/**`
- `backend/shared/outbox/README.md`
- `backend/shared/outbox/.graphify/**`
- `backend/shared/country-rules/README.md`
- `backend/shared/country-rules/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering`, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/country-rules` print nothing.

**Brief:**

Update the three READMEs with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.

erp_metering, from the code: X-Request-ID forwarded to the metering server when a request is bound, the typed reservation and user ids, the Start lines, and the new dependencies (erp-logging, and sqlalchemy for T1.54). erp_outbox: the ids of a stored event written as plain texts, the older form still read, and the three database packages added for T1.54 and not used yet: the store is still SQLite. erp_country_rules: the Start line of the repository. Change only what the ticket changed.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).

### <a id="k34"></a>K34: AGENT.md (Logging, Naming), the conventions page, the observability page and the API page

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K15](#k15), [K16](#k16), [K21](#k21), [K26](#k26), [K27](#k27) | none |

**Files** (only this task may change them in its wave):

- `AGENT.md`
- `docs/technical/architecture/conventions.md`
- `docs/technical/operations/observability.md`
- `docs/technical/interfaces/api.md`

**Done when:** `uv run pytest tests/layout tests/conventions/entities -n 2` passes, every relative link of the four files leads to an existing file, and each of the three new rules is in both AGENT.md and the conventions page.

**Brief:**

Write the new rules where the code's authors read them. Plain British English, lines of at most 120 characters, no em dash. The specifications are read-only.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md).

AGENT.md, every sentence of which each session loads, so keep it short:
- Logging: the first statement of every endpoint (A2A and MCP included), of every public method of a &lt;Entity>Service and of a &lt;Entity>Repository is one INFO log, 'Start &lt;operation> ...', with lazy arguments and non-secret ids; properties, abstract methods and constructors are left out, and an unsupported operation logs, then raises. Every case of a match holds one INFO log naming its branch, or DEBUG in code marked '- Runs for every event'. The INFO line of what was done stays at the end. Each service mounts a request-context middleware, and its conf/logger.yaml has the JSON-lines file and the context filter. The company is in the context tag, never in a message. Link D589.
- Naming: an identifier of a company, a record, a user or a request is a CompanyId, RecordId, UserId or RequestId of erp_models/ids/, never a str; ids of other systems and request numbers stay as they are; the raw text of a path or a query is read only in api/dependencies.py. Link D591.
- Correct any sentence these rules contradict, such as the one that says an endpoint logs at least once.

conventions.md: one entry for each of the three rules, with its folder in tests/conventions/logs/ (entry_logs, case_logs, logger_files); the entry on unsupported operations, whose body may start with one INFO log; and a line that no test checks D591, so the reviewer does.

observability.md, Today: the five tags, the middleware of erp_logging and the one devops has of its own because it links no AGPL library but erp_models, which service mounts what, the two JSON-lines files, X-Request-ID kept, made, sent back and forwarded to the metering server, and how lines are counted by feature and endpoint. Update the diagram and the review date. Remove the sentence that says the tags are empty until T0.09.

api.md: the sentence on the request id (X-Request-ID): accepted or made, and sent back on the response.

### <a id="k36"></a>K36: README and graph of backend/platform

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `backend/platform/README.md`
- `backend/platform/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.

**Brief:**

Update the README of platform with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.

Say, from the code: the two middlewares and their order (the request context outside, the company context inside, one request id for both); the X-Request-ID of the response; the Start line of each endpoint, service and repository method; the tags of a log line and the files under logs/. Update the diagram that shows the path of a request.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).

### <a id="k37"></a>K37: README and graph of backend/devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K17](#k17), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K32](#k32), [K33](#k33) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/**`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update the README of devops with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.

Say, from the code: RequestContextMiddleware of api/request_context/, LogContext and LogContextFilter of utils/log_context/ and JsonLinesFormatter of utils/json_lines_formatter/, written apart from erp_logging because the closed service links no AGPL library but erp_models; what each tag holds and how to follow one request in logs/devops.jsonl; the X-Request-ID of the response and of the in-process calls of the assistant's tools; the Start line of every entry point and the INFO line of every case; the typed ids, and the providers of api/dependencies.py that build them; the three database packages, added for T1.53 and not used yet. Check that the passage on vote_threshold says that past it a declined request, already public, is studied again. Correct any sentence the change makes false, such as one that says devops has no request id in its logs.

Specifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). The page of docs/technical/operations about DevOps is held by T1.36: do not change it.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the three log scanners of D589 and of the unsupported operations that log first",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/conventions/logs/entry_logs/helpers.py",
      "tests/conventions/logs/entry_logs/test_entry_log_scanner.py",
      "tests/conventions/logs/entry_logs/test_entry_logs.py",
      "tests/conventions/logs/case_logs/helpers.py",
      "tests/conventions/logs/case_logs/test_case_log_scanner.py",
      "tests/conventions/logs/case_logs/test_case_logs.py",
      "tests/conventions/logs/logger_files/helpers.py",
      "tests/conventions/logs/logger_files/test_logger_file_scanner.py",
      "tests/conventions/logs/logger_files/test_logger_files.py",
      "tests/conventions/entities/operations/test_entity_operation_scanner.py"
    ],
    "brief": "Write the tests of three new scanners, in the shape of tests/conventions/logs/endpoint_logs/ (a helpers.py that writes a small tree in tmp_path, a test of the scanner on fixtures, a test on the repository ROOT).\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). Rules: AGENT.md, Tests and Logging; the list of rules in docs/technical/architecture/conventions.md.\n\nEntry logs. Fixtures that breach: a decorated endpoint, a public method of a Service class in service/, a public method of a Repository class in storage/ and a public async method of a mounted application (A2A or MCP) whose first statement after the docstring is another statement, a DEBUG log, an INFO log with an f-string, or an INFO log whose text does not start with 'Start '. Fixtures that pass: the same with the INFO log first, with and without a docstring; a property, an abstract method, __init__, a name with a leading underscore; a class whose name ends neither in Service nor in Repository; a mounted-application method whose docstring holds '- Runs for every event'; a file of erp_models. Cover a shared library (backend/shared/<lib>) as well as a service.\n\nCase logs. Breach: a case block with no INFO log (one of several cases, and the wildcard case). Pass: each case with an INFO log, also nested in an if; a case with a DEBUG log in a function whose docstring holds '- Runs for every event'; erp_models; the harness folders.\n\nLogger files. Breach, one fixture each: no context filter, no JSON-lines formatter, no handler writing a .jsonl file with that formatter, that handler absent from root.handlers, a handler without the context filter, a missing or unreadable conf/logger.yaml. Pass: a complete file whose classes come from erp_logging, and one whose classes come from the service's own package.\n\nUnsupported operations. In test_entity_operation_scanner.py, add that an operation made of an optional docstring, one INFO log and `raise self._unsupported(\"<its name>\")` is accepted, as is the former body without the log, and that any other statement is still reported.\n\nThe three tests on ROOT (test_entry_logs.py, test_case_logs.py, test_logger_files.py) assert `breaches() == []`. They fail until the code tasks of this ticket are integrated: that is expected, report it.\n\nInterface (the tests and the code meet on it): tests/conventions/logs/entry_logs/entry_log_scanner.py\n  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner\n    def __init__(self, root: Path) -> None\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the first statement is not an INFO log that starts with Start'\n  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.\n  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.\n  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.\n\ntests/conventions/logs/case_logs/case_log_scanner.py\n  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.\n  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.\n\ntests/conventions/logs/logger_files/logger_file_scanner.py\n  class LoggerFileScanner(LogScanner)\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:1 <handler, filter or file name>: <reason>'\n  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.\n\ntests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run pytest tests/conventions/logs tests/conventions/entities/operations --collect-only -q` fails only on the imports of the scanner modules of the pinned interface. Once they exist, every scanner test on fixtures passes.",
    "interface": "tests/conventions/logs/entry_logs/entry_log_scanner.py\n  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner\n    def __init__(self, root: Path) -> None\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the first statement is not an INFO log that starts with Start'\n  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.\n  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.\n  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.\n\ntests/conventions/logs/case_logs/case_log_scanner.py\n  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.\n  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.\n\ntests/conventions/logs/logger_files/logger_file_scanner.py\n  class LoggerFileScanner(LogScanner)\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:1 <handler, filter or file name>: <reason>'\n  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.\n\ntests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of OpaqueId as plain text, UserId, RequestId and the context, event, metering and synthetic models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/base/test_opaque_id.py",
      "backend/models/tests/ids/test_company_id.py",
      "backend/models/tests/ids/test_record_id.py",
      "backend/models/tests/ids/test_user_id.py",
      "backend/models/tests/ids/test_request_id.py",
      "backend/models/tests/idempotency/test_key.py",
      "backend/models/tests/context/test_record_ref.py",
      "backend/models/tests/context/test_request.py",
      "backend/models/tests/context/test_user.py",
      "backend/models/tests/events/test_envelope.py",
      "backend/models/tests/events/test_usage.py",
      "backend/models/tests/schema/metering/test_paid_call.py",
      "backend/models/tests/schema/metering/test_reservation.py",
      "backend/models/tests/schema/metering/test_settlement.py",
      "backend/models/tests/testing/synthetic/test_company.py",
      "backend/models/tests/testing/synthetic/test_user.py"
    ],
    "brief": "Write or update the tests of the opaque ids and of the shared models that hold them.\n\nSpecifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Tests (the six tests of each model) and Pydantic models.\n\nCover for OpaqueId and each subclass: built from value=, read from a plain text with model_validate and model_validate_json, still read from {\"value\": \"C-12\"}; written as its text by model_dump, model_dump(mode=\"json\") and model_dump_json; str() gives the text; blank, non-text and boolean values refused with the type's own INVALID_VALUE exception, from a text as from a mapping; unknown keys refused; equality, hash and frozen behaviour kept; an id of one kind refused where another kind is expected.\nCover the JSON schema: model_json_schema() of an id is of type string, and a sample model with an id field and an Optional id field has no $defs and no $ref, in validation and in serialization mode, and the field keeps the title a str field would have (for example 'Run Id'). Define that sample model in test_opaque_id.py only through pydantic.create_model, so that the file keeps one class.\nCover text_of as the interface states.\n\nFor each converted model: the field is the typed id, whether given as a text, a mapping or an instance; model_dump writes the text; a blank or wrong value still raises the exception the field raises today; None still becomes the default where there is one. IdempotencyKey inherits from OpaqueId: update its round trip.\n\nUserId and RequestId get their Test<Model> with the six tests, in the shape of test_record_id.py.\n\nInterface (the tests and the code meet on it): erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)\n  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue\n  value: str\n  def __str__(self) -> str                       # the value\n  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue\n      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged\n  Reads a text, {\"value\": text} or an instance. Is written as its text by model_dump, model_dump(mode=\"json\") and model_dump_json. Its JSON schema is an inline {\"type\": \"string\"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.\nerp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.\nerp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue\nerp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue\nerp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)\nerp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)\nBoth pairs re-exported by erp_models.ids.exceptions.\n\nerp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId\nerp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId\nerp_models.context.request.RequestContext: request_id: RequestId; user: UserContext\nerp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId\nerp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None\nerp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None\nerp_models.schema.metering.reservation.Reservation: reservation_id: RecordId\nerp_models.schema.metering.settlement.Settlement: reservation_id: RecordId\nerp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId\nerp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId\nEach field accepts a text, {\"value\": text} or an instance of its type, and raises the same field exception as today for anything else.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/base backend/models/tests/ids backend/models/tests/idempotency backend/models/tests/context backend/models/tests/events backend/models/tests/schema/metering backend/models/tests/testing/synthetic --collect-only -q` fails only on the imports of the user_id and request_id modules of the pinned interface.",
    "interface": "erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)\n  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue\n  value: str\n  def __str__(self) -> str                       # the value\n  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue\n      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged\n  Reads a text, {\"value\": text} or an instance. Is written as its text by model_dump, model_dump(mode=\"json\") and model_dump_json. Its JSON schema is an inline {\"type\": \"string\"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.\nerp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.\nerp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue\nerp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue\nerp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)\nerp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)\nBoth pairs re-exported by erp_models.ids.exceptions.\n\nerp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId\nerp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId\nerp_models.context.request.RequestContext: request_id: RequestId; user: UserContext\nerp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId\nerp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None\nerp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None\nerp_models.schema.metering.reservation.Reservation: reservation_id: RecordId\nerp_models.schema.metering.settlement.Settlement: reservation_id: RecordId\nerp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId\nerp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId\nEach field accepts a text, {\"value\": text} or an instance of its type, and raises the same field exception as today for anything else.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the records, schemas and vote_threshold description converted to opaque ids",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/records/agent/devops_agent/**",
      "backend/models/tests/records/copy/**",
      "backend/models/tests/records/platform/audit/**",
      "backend/models/tests/records/request/**",
      "backend/models/tests/records/spend/cost/**",
      "backend/models/tests/schema/requests/assistant/**",
      "backend/models/tests/schema/requests/copy/**",
      "backend/models/tests/schema/requests/github/read/**",
      "backend/models/tests/schema/requests/platform/audit/**",
      "backend/models/tests/schema/requests/request/**",
      "backend/models/tests/schema/responses/copy/**",
      "backend/models/tests/schema/responses/github/user/ticket/**",
      "backend/models/tests/schema/responses/request/**",
      "backend/models/tests/configuration/request/test_status.py"
    ],
    "brief": "Update the existing tests of the erp_models records and schemas whose identifiers become opaque ids. Change only the test files of the models listed in the interface, and add no new file to a folder that already holds five.\n\nSpecifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Tests and Pydantic models.\n\nFor each listed field:\n- built from a plain text, it holds the typed id (assert the instance, for example `record.company == CompanyId(value=\"C-1\")`), and it also takes an instance of its type;\n- model_dump and model_dump_json write the plain text, so a record stored today is read back unchanged;\n- the checks of the field stay: the same patterns, lengths and exceptions for the same bad values (a run_id or submission_id that names a file keeps its pattern);\n- None still becomes the default where the field has one;\n- an id of another kind is refused with the field's own exception.\nFor RequestFilter, its `filters` still gives plain texts. For the reference of a GitHub advisory (ghsa_id, advisory_id), a request number held as an int, and the `reference` of DevOpsAgentRead, DevOpsAgentWrite and ReadRequest (what was read or written, not an id), nothing changes: leave their tests.\n\nvote_threshold: in tests/configuration/request/test_status.py, assert that the description of the field is the text of the interface.\n\nInterface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId: built with value=, read from a text or {\"value\": text}, written as their text, str() gives the text.\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nrecords.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]\nrecords.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]\nrecords.copy.company.profile.CompanyProfile: company_id: CompanyId\nrecords.copy.company.snapshot.CompanySnapshot: company_id: CompanyId\nrecords.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId\nrecords.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId\nrecords.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]\nrecords.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId\nrecords.spend.cost.run.RunCost: run_id: RecordId\nschema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]\nschema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId\nschema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]\nschema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]\nschema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId\nschema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts\nschema.requests.request.status.query.RequestStatusQuery: company: CompanyId\nschema.requests.request.vote.casting.VoteCasting: company: CompanyId\nschema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]\nschema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId\nschema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId\nschema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId\nschema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId\nschema.responses.request.status.item.RequestStatusItem: reference: RecordId\n(all under erp_models)\n\nerp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/records backend/models/tests/schema backend/models/tests/configuration/request --collect-only -q` collects with no error. They pass once the models are converted.",
    "interface": "erp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId: built with value=, read from a text or {\"value\": text}, written as their text, str() gives the text.\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nrecords.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]\nrecords.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]\nrecords.copy.company.profile.CompanyProfile: company_id: CompanyId\nrecords.copy.company.snapshot.CompanySnapshot: company_id: CompanyId\nrecords.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId\nrecords.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId\nrecords.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]\nrecords.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId\nrecords.spend.cost.run.RunCost: run_id: RecordId\nschema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]\nschema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId\nschema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]\nschema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]\nschema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId\nschema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts\nschema.requests.request.status.query.RequestStatusQuery: company: CompanyId\nschema.requests.request.vote.casting.VoteCasting: company: CompanyId\nschema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]\nschema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId\nschema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId\nschema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId\nschema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId\nschema.responses.request.status.item.RequestStatusItem: reference: RecordId\n(all under erp_models)\n\nerp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of erp_logging: feature and endpoint in the context, and the request-context middleware",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/logging/tests/context/test_log_context.py",
      "backend/shared/logging/tests/context/conftest.py",
      "backend/shared/logging/tests/filters/test_context_filter.py",
      "backend/shared/logging/tests/filters/conftest.py",
      "backend/shared/logging/tests/formatters/test_json_lines_formatter.py",
      "backend/shared/logging/tests/setup/test_logging_setup.py",
      "backend/shared/logging/tests/setup/conftest.py",
      "backend/shared/logging/tests/middlewares/helpers.py",
      "backend/shared/logging/tests/middlewares/conftest.py",
      "backend/shared/logging/tests/middlewares/test_request_context.py",
      "backend/shared/logging/tests/middlewares/test_request_context_route.py",
      "backend/shared/logging/tests/middlewares/test_request_context_error.py"
    ],
    "brief": "Write and update the tests of the shared logging library.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), the observability budget (docs/specs/05-non-functional/observability.md), the design page docs/technical/operations/observability.md. Rules: AGENT.md, Tests; unittest.mock is not used.\n\nContext, filter, formatter, reference file: the four tags are bound, read, cleared and kept apart between asyncio tasks; the filter writes the text of each id and '-' for an unbound tag; the formatter writes the fields in the order of FIELDS and nothing else; the reference conf/logger.yaml applied by LoggingSetup writes the feature and the endpoint in the JSON lines.\n\nMiddleware, against a small FastAPI application built in helpers.py with one tagged router and a Mount, called through httpx.ASGITransport:\n- an accepted incoming X-Request-ID is kept, bound and sent back on the response;\n- a missing, blank, over-long or badly formed one is replaced by a new one, and the refused text is never logged;\n- the id is the one the inner application reads in its own request headers, whatever the case of the header's name;\n- the company header binds a CompanyId when accepted, and nothing when absent or badly formed;\n- the feature is the tag and the endpoint the name of the matched route, bound before the endpoint runs; an unknown path binds neither; a mounted application binds its mount path without slashes as endpoint and no feature;\n- the previous context is restored after the call, also after a failure, and for a request made inside another one;\n- a failure of the application is logged at ERROR by its type only and raised again;\n- a scope that is not http passes through untouched;\n- two requests at once keep their own tags.\n\nInterface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.\n\nerp_logging.context.log_context: class LogContext\n  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]\n  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None\n  @classmethod def clear(cls) -> None\n  @classmethod def company(cls) -> Optional[CompanyId]\n  @classmethod def request(cls) -> Optional[RequestId]\n  @classmethod def feature(cls) -> Optional[str]\n  @classmethod def endpoint(cls) -> Optional[str]\n\nerp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.\n\nerp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_logging.middlewares.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for the request id and for the company\n  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\nA new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.",
    "done_when": "`uv run --all-packages pytest backend/shared/logging/tests --collect-only -q` fails only on the import of the middleware module of the pinned interface.",
    "interface": "erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.\n\nerp_logging.context.log_context: class LogContext\n  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]\n  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None\n  @classmethod def clear(cls) -> None\n  @classmethod def company(cls) -> Optional[CompanyId]\n  @classmethod def request(cls) -> Optional[RequestId]\n  @classmethod def feature(cls) -> Optional[str]\n  @classmethod def endpoint(cls) -> Optional[str]\n\nerp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.\n\nerp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_logging.middlewares.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for the request id and for the company\n  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\nA new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of erp_context and erp_testing with typed ids, Start lines and case logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/context/tests/**",
      "backend/shared/testing/tests/context/test_synthetic_company_context.py",
      "backend/shared/testing/tests/plugin/test_testing_plugin.py",
      "backend/shared/testing/tests/synthetic/test_user_builder.py",
      "backend/shared/testing/tests/synthetic/test_company_builder.py"
    ],
    "brief": "Update the tests of the two shared libraries for the typed ids and the new logs. Change only the files that the change touches; add a file only to a folder with room (five Python files at most).\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Tests and Logging.\n\nerp_context:\n- the context bound by CompanyContextMiddleware holds a UserId, a CompanyId and a RequestId; a refusal's problem keeps the request id as plain text in `instance`, and every status, code and body stays as today;\n- RightsGuard and the operation-not-supported handler work with a RecordRef whose record_id is a RecordId, and answer as today;\n- the first record logged by each public method of CompanyContextService and RightsService is at INFO and starts with 'Start ';\n- each vote of a policy (deny, allow, abstain) logs one INFO line that names the branch;\n- a log line holds ids only, and never a token or a header value that was refused.\n\nerp_testing: the builders give a SyntheticUser whose id is a UserId and a SyntheticCompany whose id is a CompanyId, with the same texts as today for the same seed, and SyntheticCompanyContext binds them in a RequestContext with a RequestId.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)\n\nerp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged\n  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None\nerp_context.api.problem.problem_builder.ProblemBuilder\n  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id\nerp_context.service.company_context.company_context.CompanyContextService\n  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext\nerp_context.service.rights.rights.RightsService\n  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None\nThe first statement of each of these public service methods is self.logger.info(\"Start ...\", ids).\n\nerp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.\nerp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value=\"synthetic-<company id>\").",
    "done_when": "`uv run --all-packages pytest backend/shared/context/tests backend/shared/testing/tests --collect-only -q` fails only on imports of erp_models.ids.user_id and erp_models.ids.request_id.",
    "interface": "erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)\n\nerp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged\n  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None\nerp_context.api.problem.problem_builder.ProblemBuilder\n  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id\nerp_context.service.company_context.company_context.CompanyContextService\n  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext\nerp_context.service.rights.rights.RightsService\n  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None\nThe first statement of each of these public service methods is self.logger.info(\"Start ...\", ids).\n\nerp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.\nerp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value=\"synthetic-<company id>\").",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of erp_metering and erp_country_rules: typed reservations, forwarded X-Request-ID, Start lines",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/shared/metering/tests/**",
      "backend/shared/country-rules/tests/storage/country_pack/test_country_pack.py",
      "backend/shared/outbox/tests/storage/sqlite/test_sqlite_outbox.py"
    ],
    "brief": "Update the tests of the shared libraries that call another service or hold a repository.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging; use the existing stand-in metering server, never unittest.mock.\n\nerp_metering:\n- reservations, settlements and usage events hold a RecordId, and a paid call a UserId; the paths and JSON bodies sent to the metering server are the plain texts they are today for reservation_id and user_id, and company ids are now plain texts too;\n- when LogContext holds a request id, every call to the metering server (check, reserve, settle, release) carries it in X-Request-ID; when it holds none, the header is absent;\n- the first record logged by each public method of MeteringServerRepository is at INFO and starts with 'Start ', and no log line holds a cost.\n\nerp_country_rules: the first record logged by CountryPackRepository.get is at INFO and starts with 'Start '.\n\nerp_outbox: an event written by SqliteOutboxStore is stored with its ids as plain texts, and an event stored earlier in the {\"value\": ...} form is still read by pending().\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.\nerp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]\nerp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)\n\nerp_metering.storage.metering_server.metering_server.MeteringServerRepository\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck\n  async def reserve(self, paid_call: PaidCall) -> Reservation\n  async def settle(self, settlement: Settlement) -> Settlement\n  async def release(self, reservation_id: RecordId) -> None\nerp_metering.service.metering.metering_client.MeteringClient\n  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged\nerp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack\nThe first statement of each public method of the two repositories is self.logger.info(\"Start ...\", ids).\nerp_outbox.storage.sqlite.sqlite_outbox.SqliteOutboxStore: unchanged signatures.",
    "done_when": "`uv run --all-packages pytest backend/shared/metering/tests backend/shared/country-rules/tests backend/shared/outbox/tests --collect-only -q` fails only on imports of erp_models.ids.user_id and erp_models.ids.request_id.",
    "interface": "erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.\nerp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]\nerp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)\n\nerp_metering.storage.metering_server.metering_server.MeteringServerRepository\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck\n  async def reserve(self, paid_call: PaidCall) -> Reservation\n  async def settle(self, settlement: Settlement) -> Settlement\n  async def release(self, reservation_id: RecordId) -> None\nerp_metering.service.metering.metering_client.MeteringClient\n  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged\nerp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack\nThe first statement of each public method of the two repositories is self.logger.info(\"Start ...\", ids).\nerp_outbox.storage.sqlite.sqlite_outbox.SqliteOutboxStore: unchanged signatures.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of platform: Start lines, the mounted middleware and the logger file",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/platform/tests/api/test_app.py",
      "backend/platform/tests/api/request_context/test_request_context.py",
      "backend/platform/tests/api/v1/health/test_health.py",
      "backend/platform/tests/api/v1/health/health_recording.py",
      "backend/platform/tests/conf/test_logger_yaml.py",
      "backend/platform/tests/service/contract/contract/**",
      "backend/platform/tests/service/health/health/**",
      "backend/platform/tests/service/problem/problem/**",
      "backend/platform/tests/storage/contract/contract/**",
      "backend/platform/tests/storage/problem/problem/**",
      "backend/platform/tests/api/request_context/test_request_context_failure.py"
    ],
    "brief": "Write the tests of the logs and the request context of the platform service. Keep each folder at five Python files at most: tests/service/contract/contract already holds four.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Tests and Logging.\n\n- GET /v1/health answers with X-Request-ID: the incoming one when accepted, else a new one.\n- The records logged while it is served, formatted by JsonLinesFormatter behind ContextFilter, carry the same request, the feature 'health' and the endpoint name of the route, from the endpoint's Start line through the service's.\n- On a path that needs a company, the request id of the refusal's problem (`instance`) is the one of the response header, so that the two middlewares share one id, and the company tag is the header's opaque id when it is accepted.\n- The first record logged by the endpoint and by each public method of HealthService, ContractService, ProblemService, ContractRepository and ProblemRepository, the unsupported operations included, is at INFO and starts with 'Start '; an unsupported operation still raises SEOperationNotSupportedError.\n- conf/logger.yaml has the context filter on every handler, a handler writing logs/platform.jsonl with JsonLinesFormatter in root.handlers, and the feature and the endpoint in the coloured format.\n- The committed OpenAPI document of platform stays as it is (the existing contract tests cover it).\n\nInterface (the tests and the code meet on it): erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = \"X-Request-ID\"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex\nerp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound\nerp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig\nerp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info(\"Start ...\", ...), and an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package platform pytest backend/platform/tests --collect-only -q` collects with no error, but for an import of a module of the pinned interface that does not exist yet.",
    "interface": "erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = \"X-Request-ID\"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex\nerp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound\nerp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig\nerp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info(\"Start ...\", ...), and an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests of the devops foundation: its own log context, middleware, logger file, typed providers and one traced request",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/utils/log_context/test_log_context.py",
      "backend/devops/tests/utils/log_context/test_log_context_filter.py",
      "backend/devops/tests/utils/json_lines_formatter/test_json_lines_formatter.py",
      "backend/devops/tests/api/request_context/helpers.py",
      "backend/devops/tests/api/request_context/conftest.py",
      "backend/devops/tests/api/request_context/test_request_context.py",
      "backend/devops/tests/api/request_context/test_request_context_trace.py",
      "backend/devops/tests/conf/test_logger_yaml.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/test_app.py",
      "backend/devops/tests/api/test_openapi.py",
      "backend/devops/tests/api/test_lifespan_run.py",
      "backend/devops/tests/api/v1/helpers.py",
      "backend/devops/tests/conftest.py",
      "backend/devops/tests/api/request_context/test_request_context_failure.py"
    ],
    "brief": "Write the tests of the request context of devops and of its typed providers. devops is a closed service: it links no AGPL library but erp_models (D388, checked by backend/devops/tests/boundary), so it has its own context, filter, formatter and middleware, and never imports erp_logging.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Tests and Logging; unittest.mock is not used.\n\n- LogContext: enter and leave restore the previous context; two asyncio tasks keep their own tags; '-' for what is not bound.\n- LogContextFilter and JsonLinesFormatter: the fields, in order, and nothing else; a line break stays in one line.\n- Middleware: an accepted X-Request-ID kept and sent back; a missing, blank, over-long or badly formed one replaced and never logged; the company of X-SimpleERP-Company bound when accepted; the feature (the tag) and the endpoint (the name) of the matched route bound before the endpoint runs, also for agent-runs and agent-rights, whose tags are on the decorators; nothing for an unknown path; a mounted application (mcp, assistant/mcp, a2a) binds its mount path without its first slash as endpoint and no feature; the previous context restored after a nested call and after a failure, which is logged at ERROR by its type and raised again.\n- Trace (acceptance criterion 4): build the real application on a temporary store, call GET /v1/agent-runs?request=1 through httpx, write the records with LogContextFilter and JsonLinesFormatter, and assert that the Start lines of the endpoint, of DevOpsAgentService and of DevOpsAgentRepository carry the same request, the feature 'agent-runs' and the endpoint 'list_runs', and that the response has that X-Request-ID. Assert too that a company sent in the header is in the company tag and in no message.\n- Logger file: update test_logger_yaml.py (the folder holds five files, so add none). It has two rotating files now, logs/devops.log and logs/devops.jsonl; every handler has the context filter; the classes it names come from colorlog, logging or erp_devops only, in place of the test that refuses every 'erp_' text.\n- Providers: each answers the typed id of the interface, and refuses a blank text with the status of today.\n- OpenAPI: in test_openapi.py keep the comparison with openapi-before.json unchanged, and add that no component is named CompanyId, RecordId, UserId or RequestId. The snapshot itself is not regenerated.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\n\nerp_devops.utils.log_context.log_context: class LogContext\n  UNSET: ClassVar[str] = \"-\"\n  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]\n  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]\n  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None\n  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound\n  @classmethod def request(cls) -> Optional[RequestId]\nerp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)\n  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True\nerp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS: ClassVar[Tuple[str, ...]] = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one\nerp_devops.api.request_context.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"; COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\"; ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for both headers\n  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.\n\nerp_devops.api.dependencies (functions)\n  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today\n  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank\n  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank\n  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias=\"company\", description=\"The voting company to keep.\")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank\n  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it\nSEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.\n\nerp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/utils backend/devops/tests/conf backend/devops/tests/api --collect-only -q` fails only on imports of the modules of the pinned interface.",
    "interface": "erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\n\nerp_devops.utils.log_context.log_context: class LogContext\n  UNSET: ClassVar[str] = \"-\"\n  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]\n  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]\n  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None\n  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound\n  @classmethod def request(cls) -> Optional[RequestId]\nerp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)\n  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True\nerp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS: ClassVar[Tuple[str, ...]] = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one\nerp_devops.api.request_context.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"; COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\"; ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for both headers\n  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.\n\nerp_devops.api.dependencies (functions)\n  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today\n  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank\n  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank\n  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias=\"company\", description=\"The voting company to keep.\")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank\n  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it\nSEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.\n\nerp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Tests of the A2A agent, the MCP servers' base, the assistant MCP server and the tool runner",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/a2a_agent/**",
      "backend/devops/tests/api/assistant_mcp_server/**",
      "backend/devops/tests/api/mcp_server/**",
      "backend/devops/tests/api/mounted_app/**",
      "backend/devops/tests/api/tool_runner/**"
    ],
    "brief": "Update the tests of the protocol classes of devops for D589 and D591. The folders a2a_agent, assistant_mcp_server and tool_runner already hold five Python files: extend the existing files and add none.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.\n\n- The first record logged by A2aAgent.serve_card and serve_rpc, and by AssistantMcpServer.list_tools and call_tool, is at INFO and starts with 'Start '.\n- The company of a call is a CompanyId, read from the X-SimpleERP-Company header of the caller, and None when the header is absent or blank; the endpoint reached by the tool receives the same text as today.\n- ToolRunner.invoke forwards the bound request id: called inside LogContext.enter(...), the inner request carries X-Request-ID with that id and the same id is in the logs of the endpoint it reaches; outside any context it sends none.\n- Neither the company, the arguments nor the content is in a log message.\n- The tool input schemas stay the same documents, with plain strings for the ids.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None\nerp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]\n\nerp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged\nerp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'\nThe first statement of these four methods is self.logger.info(\"Start ...\", ...).\nerp_devops.api.tool_runner.tool_runner.ToolRunner\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/a2a_agent backend/devops/tests/api/assistant_mcp_server backend/devops/tests/api/mcp_server backend/devops/tests/api/mounted_app backend/devops/tests/api/tool_runner --collect-only -q` fails only on imports of the modules of the pinned interface.",
    "interface": "erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None\nerp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]\n\nerp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged\nerp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'\nThe first statement of these four methods is self.logger.info(\"Start ...\", ...).\nerp_devops.api.tool_runner.tool_runner.ToolRunner\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged",
    "wave": 1
  },
  {
    "id": "K10",
    "title": "Tests of the agent and platform domains of devops: typed ids, Start lines and case logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/agent/**",
      "backend/devops/tests/service/platform/**",
      "backend/devops/tests/service/bases/**",
      "backend/devops/tests/storage/agent/**",
      "backend/devops/tests/storage/platform/**",
      "backend/devops/tests/api/v1/agent/**",
      "backend/devops/tests/api/v1/platform/**"
    ],
    "brief": "Update the tests of the agent domain (runs, reads, rights, quality) and of the platform domain (audit, configuration, health, log, guard) of devops. Change the files the typed ids touch, and extend existing files where a folder already holds five.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Rules: AGENT.md, Tests and Logging.\n\n- Services and repositories are called with RecordId where the interface says so, and return records whose ids are typed. The JSON lines files keep their content: ids as plain texts, and a line written before the change is read back.\n- The customer references compared by decide_read and authorise are RecordId, with the decisions of today.\n- Every path, status and body of the endpoints stays: an unknown or blank run answers 404, an invalid audit query 422.\n- The first record logged by each endpoint and by each public method of the services and repositories, the unsupported operations included, is at INFO and starts with 'Start '; an unsupported operation still raises SEOperationNotSupportedError. A parametrised test per class is enough.\n- Each branch of the three match statements of DevOpsAgentService logs one INFO line that names it.\n- No message holds a customer reference, a company or the content of a read.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)\n\nerp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])\n  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged\nerp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper\nerp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId\nerp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId\nQualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged\nEndpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/platform backend/devops/tests/service/bases backend/devops/tests/storage/agent backend/devops/tests/storage/platform backend/devops/tests/api/v1/agent backend/devops/tests/api/v1/platform --collect-only -q` collects with no error.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)\n\nerp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])\n  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged\nerp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper\nerp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId\nerp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId\nQualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged\nEndpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K11",
    "title": "Tests of the copy domain of devops: typed ids, Start lines and case logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/copy/**",
      "backend/devops/tests/service/jobs/test_copy_refresh_job.py",
      "backend/devops/tests/service/factories/test_copy_refresh_job.py",
      "backend/devops/tests/storage/copy/**",
      "backend/devops/tests/api/v1/copy/**",
      "backend/devops/tests/api/copy_mcp_server/**"
    ],
    "brief": "Update the tests of the masked copies of devops: the service, the masker, the refresh job and its factory, the two repositories, the endpoints and the copy MCP server.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.\n\n- The calls take RecordId and CompanyId as in the interface, and the copies, reads and summaries hold them. The stored files keep their names and their content: ids as plain texts, and a file written before the change is read back. A run id that cannot name a file is refused as today.\n- A copy_status answer, the MCP configuration (header X-SimpleERP-Run) and every HTTP body hold plain texts, with the statuses of today: 404 for an unknown or blank run and for an unknown company, 409, 502.\n- The MCP tools keep an input schema where company_id is a plain string; a call without its run header is refused; an unknown tool is refused and audited with the company 'unknown' when it names none.\n- The first record logged by each endpoint, each public method of CopyService, CopyRepository and CompanySourceRepository (the unsupported operations included), CopyMcpServer.call_tool and its five tool methods is at INFO and starts with 'Start '.\n- Each branch of the match on CopyTool logs one INFO line that names it.\n- No message holds a company or a value read from a copy.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)\n\nerp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])\n  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory\n  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue\n  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId\nerp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy\nerp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged\nerp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]\nerp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId\nEndpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged\nerp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'\nThe first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/service/factories backend/devops/tests/storage/copy backend/devops/tests/api/v1/copy backend/devops/tests/api/copy_mcp_server --collect-only -q` collects with no error.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)\n\nerp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])\n  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory\n  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue\n  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId\nerp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy\nerp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged\nerp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]\nerp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId\nEndpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged\nerp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'\nThe first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K12",
    "title": "Tests of the request domain of devops: typed ids, Start lines and case logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/**",
      "backend/devops/tests/storage/request/**",
      "backend/devops/tests/api/v1/request/**"
    ],
    "brief": "Update the tests of the customer requests, their statuses and their votes in devops. Many of these folders already hold five Python files: extend the existing files, or use a sub-folder.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Tests and Logging.\n\n- The calls take CompanyId for a company and RecordId for a submission, as in the interface, and the records hold them. The stored files keep their names and content: ids as plain texts, and a file written before the change is read back. A reference that cannot name a file still gives None.\n- Every path, status and body stays: 403 without a company, 404 for an unknown or blank reference, 422 for a blank company filter of the votes, 409 for a second vote. Lists, facets, filters and views give the same plain texts.\n- Past the vote threshold, a declined request, already public, is studied again, as today.\n- The first record logged by each endpoint and by each public method of RequestService, RequestStatusService, RequestVoteService and their repositories, the sync methods and the unsupported operations included, is at INFO and starts with 'Start '. A parametrised test per class is enough.\n- Each branch of the match statements of RequestService and RequestStatusService logs one INFO line that names it.\n- No message holds a company, the text of a request, a comment or any other typed value: the company is in the context tag only.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.\n\nerp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged\nerp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged\nerp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]\nerp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId\nerp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)\nerp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)\nEndpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request backend/devops/tests/api/v1/request --collect-only -q` collects with no error.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.\n\nerp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged\nerp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged\nerp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]\nerp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId\nerp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)\nerp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)\nEndpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K13",
    "title": "Tests of the github and spend domains of devops: typed ids, Start lines and case logs",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/github/**",
      "backend/devops/tests/service/spend/**",
      "backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py",
      "backend/devops/tests/storage/github/**",
      "backend/devops/tests/storage/spend/**",
      "backend/devops/tests/api/v1/github/**",
      "backend/devops/tests/api/v1/spend/**"
    ],
    "brief": "Update the tests of the github domain (USER features, USER tickets, vulnerability cases) and of the spend domain (budgets, costs) of devops. Many of these folders already hold five Python files: extend the existing files, or use a sub-folder.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Tests and Logging.\n\n- A run is named by a RecordId in CostService and RunCost; the draft of a USER ticket names its waiting request by a RecordId. Issue numbers and request numbers stay ints, and the identifiers of GitHub (ghsa_id, advisory) stay texts.\n- Every path, status and body stays, with plain texts in the JSON.\n- The first record logged by each endpoint and by each public method of the services (UserFeatureService, UserTicketService, VulnerabilityCaseService, BudgetService, CostService) and repositories (UserTicketRepository, VulnerabilityCaseRepository, VulnerabilityRepository, BudgetRepository), the sync methods and the unsupported operations included, is at INFO and starts with 'Start '. A parametrised test per class is enough.\n- Each branch of the match statements of UserTicketService, VulnerabilityCaseService and BudgetService logs one INFO line that names it.\n- No message holds a token, an installation key, the text of an issue or an advisory. No X-Request-ID is sent to GitHub, which is not a service of SimpleERP.\n\nInterface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId; TicketDraft.reference: RecordId\n\nerp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged\nerp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged\nerp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged\nEndpoints of api/v1/github and api/v1/spend: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/service/spend backend/devops/tests/storage/github backend/devops/tests/storage/spend backend/devops/tests/api/v1/github backend/devops/tests/api/v1/spend --collect-only -q` collects with no error.",
    "interface": "erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId; TicketDraft.reference: RecordId\n\nerp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged\nerp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged\nerp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged\nEndpoints of api/v1/github and api/v1/spend: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 1
  },
  {
    "id": "K14",
    "title": "Test of the database and middleware packages in the manifests and uv.lock",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "tests/layout/dependencies/test_database_packages.py"
    ],
    "brief": "Write one test class that reads the pyproject.toml files and uv.lock with tomllib and checks the packages this ticket adds, so that T1.53 and T1.54 change no shared file.\n\nSpecifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Tests.\n\nCheck, by parametrised cases: the requirements of the interface are in the dependencies of each project; uv.lock holds each of these packages, and the entry of each workspace project lists them; devops depends on no workspace project but erp-models.\n\nInterface (the tests and the code meet on it): Dependencies by manifest (names after normalisation, the extras in brackets):\nbackend/devops/pyproject.toml: sqlalchemy[asyncio], psycopg[binary], alembic\nbackend/shared/outbox/pyproject.toml: sqlalchemy, psycopg[binary], alembic\nbackend/shared/metering/pyproject.toml: sqlalchemy, erp-logging\nbackend/shared/logging/pyproject.toml: fastapi\nuv.lock: packages sqlalchemy, psycopg, alembic; the packages devops, erp-outbox, erp-metering and erp-logging list them as above.",
    "done_when": "`uv run pytest tests/layout/dependencies --collect-only -q` collects with no error. The test fails until the manifests are changed.",
    "interface": "Dependencies by manifest (names after normalisation, the extras in brackets):\nbackend/devops/pyproject.toml: sqlalchemy[asyncio], psycopg[binary], alembic\nbackend/shared/outbox/pyproject.toml: sqlalchemy, psycopg[binary], alembic\nbackend/shared/metering/pyproject.toml: sqlalchemy, erp-logging\nbackend/shared/logging/pyproject.toml: fastapi\nuv.lock: packages sqlalchemy, psycopg, alembic; the packages devops, erp-outbox, erp-metering and erp-logging list them as above.",
    "wave": 1
  },
  {
    "id": "K15",
    "title": "Write the three log scanners of D589 and accept a log before an unsupported operation",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "tests/conventions/logs/entry_logs/entry_log_scanner.py",
      "tests/conventions/logs/case_logs/case_log_scanner.py",
      "tests/conventions/logs/logger_files/logger_file_scanner.py",
      "tests/conventions/entities/operations/entity_operation_scanner.py"
    ],
    "brief": "Write the scanners that the tests of tests/conventions/logs/entry_logs, case_logs and logger_files use, on the base LogScanner of tests/conventions/logs/log_scanner.py, in the shape of tests/conventions/logs/endpoint_logs/endpoint_log_scanner.py.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md). Rules: AGENT.md, File shape, Typing (no Any, no object, no union written with a bar) and Harness code.\n\n- EntryLogScanner finds the mounted applications by following the base names of the classes of the api/ folder up to MountedApp, across files.\n- CaseLogScanner reads every ast.Match of source_folders(root), erp_models left out, and never the harness.\n- LoggerFileScanner reads the YAML with yaml.safe_load and reports a missing or unreadable file instead of raising.\n- In entity_operation_scanner.py, _is_exact_body accepts one INFO log between the docstring and the raise, and its docstrings say so. Nothing else of that rule changes.\nThe three existing log rules of T1.45 stay as they are. The tests on the whole repository stay red until the code tasks are integrated; do not touch the code they report.\n\nInterface (the tests and the code meet on it): tests/conventions/logs/entry_logs/entry_log_scanner.py\n  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner\n    def __init__(self, root: Path) -> None\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the first statement is not an INFO log that starts with Start'\n  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.\n  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.\n  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.\n\ntests/conventions/logs/case_logs/case_log_scanner.py\n  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.\n  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.\n\ntests/conventions/logs/logger_files/logger_file_scanner.py\n  class LoggerFileScanner(LogScanner)\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:1 <handler, filter or file name>: <reason>'\n  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.\n\ntests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run pytest tests/conventions/logs/entry_logs/test_entry_log_scanner.py tests/conventions/logs/case_logs/test_case_log_scanner.py tests/conventions/logs/logger_files/test_logger_file_scanner.py tests/conventions/entities/operations -n 2` passes, and `uv run ruff check tests/conventions` passes.",
    "interface": "tests/conventions/logs/entry_logs/entry_log_scanner.py\n  class EntryLogScanner(EndpointLogScanner)   # EndpointLogScanner of tests.conventions.logs.endpoint_logs.endpoint_log_scanner\n    def __init__(self, root: Path) -> None\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the first statement is not an INFO log that starts with Start'\n  An entry point is: an endpoint as EndpointLogScanner finds it; a public async method of a class of a service's api/ folder that inherits, directly or not, from a class named MountedApp; a public method (sync or async) of a class whose name ends in Service under a service/ folder, or in Repository under a storage/ folder, of any package of source_folders(root) but erp_models.\n  Left out: names starting with an underscore, methods decorated with property or abstractmethod, and the methods of a mounted application whose docstring holds '- Runs for every event'.\n  The log is a call of .info on an object whose name ends in logger, whose first argument is a plain string constant starting with 'Start '.\n\ntests/conventions/logs/case_logs/case_log_scanner.py\n  class CaseLogScanner(LogScanner)   # LogScanner of tests.conventions.logs.log_scanner\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:<line> <qualified name>: the case logs nothing at INFO' where the line is the one of the case pattern.\n  Reads source_folders(root) but erp_models, never the harness. In a function whose docstring holds '- Runs for every event', a DEBUG log is enough.\n\ntests/conventions/logs/logger_files/logger_file_scanner.py\n  class LoggerFileScanner(LogScanner)\n    def breaches(self, under: str = \"\") -> List[str]\n  Text of a breach: '<path>:1 <handler, filter or file name>: <reason>'\n  Reads conf/logger.yaml of each folder of service_folders(root). The context filter is a filter whose '()' names a class ending in ContextFilter; the JSON-lines formatter is one whose '()' names a class ending in JsonLinesFormatter.\n\ntests/conventions/entities/operations/entity_operation_scanner.py (existing EntityOperationScanner): an unsupported operation is an optional docstring, then an optional INFO log, then raise self._unsupported(\"<its name>\").",
    "wave": 2
  },
  {
    "id": "K16",
    "title": "OpaqueId read and written as plain text, with UserId and RequestId",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/base/opaque_id.py",
      "backend/models/src/erp_models/ids/user_id.py",
      "backend/models/src/erp_models/ids/request_id.py",
      "backend/models/src/erp_models/ids/exceptions/user_id_exceptions.py",
      "backend/models/src/erp_models/ids/exceptions/request_id_exceptions.py",
      "backend/models/src/erp_models/ids/exceptions/__init__.py"
    ],
    "brief": "Make OpaqueId read and write plain text, and add the two new id types.\n\nSpecifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md). Design page: docs/technical/architecture/repository-layout.md (the ids kind). Rules: AGENT.md, Pydantic models, Exceptions and Docstrings; erp_models never logs.\n\nOpaqueId stays a frozen Pydantic model with its one field. The installed versions are pydantic 2.14.4 and fastapi 0.165.1. The schema is the delicate part: a model has a reference in its core schema, so overriding __get_pydantic_json_schema__ alone still gives a $ref and a component, which would change the OpenAPI documents. One way that should work is to wrap the model's schema in __get_pydantic_core_schema__ in a core_schema.json_or_python_schema whose two branches are a before-validator (text to mapping) around it, with a serializer that gives the value, and to return {\"type\": \"string\"} from __get_pydantic_json_schema__ without calling its handler: the wrapper has no reference, so it stays inline, and a field keeps its title. Prove whatever you choose with the tests: no $ref and no $defs in either mode, the title kept, the constructor with value= still working, model_copy and hash unchanged. Use model_validator and model_serializer instead if they meet the same tests.\n\nThe type's own INVALID_VALUE exception is raised for a blank text, from a text as from a mapping. An id of another kind is refused.\n\nUserId and RequestId are written as erp_models.ids.record_id.RecordId, with their exceptions as record_id_exceptions.py. Do not edit backend/models/importers.yaml: the integration redraws it.\n\nInterface (the tests and the code meet on it): erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)\n  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue\n  value: str\n  def __str__(self) -> str                       # the value\n  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue\n      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged\n  Reads a text, {\"value\": text} or an instance. Is written as its text by model_dump, model_dump(mode=\"json\") and model_dump_json. Its JSON schema is an inline {\"type\": \"string\"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.\nerp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.\nerp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue\nerp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue\nerp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)\nerp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)\nBoth pairs re-exported by erp_models.ids.exceptions.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/base backend/models/tests/ids backend/models/tests/idempotency -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.",
    "interface": "erp_models.base.opaque_id: class OpaqueId(FrozenErpModel)\n  INVALID_VALUE: ClassVar[Type[Exception]] = SEOpaqueIdInvalidValue\n  value: str\n  def __str__(self) -> str                       # the value\n  @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue\n      # an instance of cls gives its value; a mapping whose only key is 'value' gives what it holds; anything else, an id of another kind included, is returned unchanged\n  Reads a text, {\"value\": text} or an instance. Is written as its text by model_dump, model_dump(mode=\"json\") and model_dump_json. Its JSON schema is an inline {\"type\": \"string\"} in both modes, never a $ref, and a field typed with it keeps the title of a str field.\nerp_models.ids.company_id.CompanyId(OpaqueId), erp_models.ids.record_id.RecordId(OpaqueId): unchanged names and exceptions.\nerp_models.ids.user_id: class UserId(OpaqueId), INVALID_VALUE = SEUserIdInvalidValue\nerp_models.ids.request_id: class RequestId(OpaqueId), INVALID_VALUE = SERequestIdInvalidValue\nerp_models.ids.exceptions.user_id_exceptions: class SEInvalidUserIdException(Exception); class SEUserIdInvalidValue(SEInvalidUserIdException)\nerp_models.ids.exceptions.request_id_exceptions: class SEInvalidRequestIdException(Exception); class SERequestIdInvalidValue(SEInvalidRequestIdException)\nBoth pairs re-exported by erp_models.ids.exceptions.",
    "wave": 2
  },
  {
    "id": "K17",
    "title": "Add sqlalchemy, psycopg, alembic and the middleware's packages to the manifests and uv.lock",
    "agent": "implementer",
    "depends_on": [
      "K14"
    ],
    "files": [
      "backend/devops/pyproject.toml",
      "backend/shared/outbox/pyproject.toml",
      "backend/shared/metering/pyproject.toml",
      "backend/shared/logging/pyproject.toml",
      "uv.lock"
    ],
    "brief": "Add the dependencies and lock them. This is the only task of the ticket that changes a manifest or uv.lock.\n\nSpecifications: D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Mono-repo.\n\n- backend/devops: sqlalchemy[asyncio]>=2.0, psycopg[binary]>=3.2, alembic>=1.14. devops links no AGPL library of the workspace but erp-models: never add erp-logging there.\n- backend/shared/outbox: sqlalchemy>=2.0, psycopg[binary]>=3.2, alembic>=1.14.\n- backend/shared/metering: sqlalchemy>=2.0, and erp-logging with its workspace source, for the request id it forwards.\n- backend/shared/logging: fastapi>=0.115, for its request-context middleware, and a dev dependency group with the HTTP client that backend/shared/context/pyproject.toml uses for its own tests.\nThen run `uv lock` and change no version that the new packages do not need. No code uses sqlalchemy, psycopg or alembic in this ticket: T1.53 and T1.54 do.",
    "done_when": "`uv run pytest tests/layout/dependencies -n 2` and `uv run --package devops pytest backend/devops/tests/boundary` pass, and `uv lock --check` exits 0.",
    "interface": "",
    "wave": 2
  },
  {
    "id": "K22",
    "title": "Start line of the country pack repository",
    "agent": "implementer",
    "depends_on": [
      "K06"
    ],
    "files": [
      "backend/shared/country-rules/src/erp_country_rules/storage/country_pack/country_pack.py"
    ],
    "brief": "Make the first statement after the docstring of CountryPackRepository.get one INFO log that names the operation and the country, with lazy arguments, such as self.logger.info(\"Start reading the country pack %s.\", country). Its other logs stay at their levels, and the line that says what was done stays at the end.\n\nSpecification: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md). Rules: AGENT.md, Logging and Messages. Change no signature.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id): not used by this module.\nerp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack\nThe first statement of each public method of the repository is self.logger.info(\"Start ...\", ids).",
    "done_when": "`uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2` passes, as do `uv run mypy backend/shared/country-rules/src` and `uv run ruff check backend/shared/country-rules`.",
    "interface": "erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id): not used by this module.\nerp_country_rules.storage.country_pack.country_pack.CountryPackRepository: def get(self, country: str) -> CountryPack\nThe first statement of each public method of the repository is self.logger.info(\"Start ...\", ids).",
    "wave": 2
  },
  {
    "id": "K18",
    "title": "Type the ids of the context, event, metering and synthetic models",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K16"
    ],
    "files": [
      "backend/models/src/erp_models/context/record_ref.py",
      "backend/models/src/erp_models/context/request.py",
      "backend/models/src/erp_models/context/user.py",
      "backend/models/src/erp_models/events/envelope.py",
      "backend/models/src/erp_models/events/usage.py",
      "backend/models/src/erp_models/schema/metering/paid_call.py",
      "backend/models/src/erp_models/schema/metering/reservation.py",
      "backend/models/src/erp_models/schema/metering/settlement.py",
      "backend/models/src/erp_models/testing/synthetic/company.py",
      "backend/models/src/erp_models/testing/synthetic/user.py"
    ],
    "brief": "Convert the identifiers of these models to their opaque ids.\n\nSpecification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.\n\nIn each mode=\"before\" validator, start with `text = <IdType>.text_of(value)`, then keep the check and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. A field that already held an opaque id (company_id, event_id, the ids of the synthetic models) now also accepts a plain text, and still accepts the mapping and an instance. None still becomes the default where there is one. Update the type in the class docstring and in the validator's signature, where Union is written with typing. Keep every field name and exception.\nOther packages still read these fields as text until their own tasks run: do not change them. Do not edit backend/models/importers.yaml: the integration redraws it.\n\nInterface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids: company_id.CompanyId, record_id.RecordId, user_id.UserId, request_id.RequestId\n\nerp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId\nerp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId\nerp_models.context.request.RequestContext: request_id: RequestId; user: UserContext\nerp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId\nerp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None\nerp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None\nerp_models.schema.metering.reservation.Reservation: reservation_id: RecordId\nerp_models.schema.metering.settlement.Settlement: reservation_id: RecordId\nerp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId\nerp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId\nEach field accepts a text, {\"value\": text} or an instance of its type, and raises the same field exception as today for anything else.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/context backend/models/tests/events backend/models/tests/schema/metering backend/models/tests/testing -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.",
    "interface": "erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids: company_id.CompanyId, record_id.RecordId, user_id.UserId, request_id.RequestId\n\nerp_models.context.record_ref.RecordRef: record_id: Optional[RecordId] = None; company_id: CompanyId\nerp_models.context.user.UserContext: user_id: UserId; company_id: CompanyId\nerp_models.context.request.RequestContext: request_id: RequestId; user: UserContext\nerp_models.events.envelope.EventEnvelope: event_id: RecordId; company_id: CompanyId\nerp_models.events.usage.UsageEvent: reservation_id: Optional[RecordId] = None\nerp_models.schema.metering.paid_call.PaidCall: user_id: Optional[UserId] = None\nerp_models.schema.metering.reservation.Reservation: reservation_id: RecordId\nerp_models.schema.metering.settlement.Settlement: reservation_id: RecordId\nerp_models.testing.synthetic.company.SyntheticCompany: id: CompanyId\nerp_models.testing.synthetic.user.SyntheticUser: id: UserId; company_id: CompanyId\nEach field accepts a text, {\"value\": text} or an instance of its type, and raises the same field exception as today for anything else.",
    "wave": 3
  },
  {
    "id": "K19",
    "title": "Type the ids of the records of erp_models",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K16"
    ],
    "files": [
      "backend/models/src/erp_models/records/agent/devops_agent/run/run.py",
      "backend/models/src/erp_models/records/agent/devops_agent/run/read.py",
      "backend/models/src/erp_models/records/copy/company/profile.py",
      "backend/models/src/erp_models/records/copy/company/snapshot.py",
      "backend/models/src/erp_models/records/copy/masked.py",
      "backend/models/src/erp_models/records/copy/read.py",
      "backend/models/src/erp_models/records/platform/audit/entry.py",
      "backend/models/src/erp_models/records/request/comment.py",
      "backend/models/src/erp_models/records/request/rating.py",
      "backend/models/src/erp_models/records/request/intake/bug_or_feature_request.py",
      "backend/models/src/erp_models/records/request/notice/notice.py",
      "backend/models/src/erp_models/records/request/offer/choice.py",
      "backend/models/src/erp_models/records/request/vote/vote.py",
      "backend/models/src/erp_models/records/request/webhook/webhook.py",
      "backend/models/src/erp_models/records/spend/cost/run.py"
    ],
    "brief": "Convert the identifiers of these records to their opaque ids.\n\nSpecification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.\n\nIn each mode=\"before\" validator of a converted field, start with `text = <IdType>.text_of(value)`, then keep the pattern, the length and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. None still becomes the default where there is one. Update the class docstring and the signatures. Keep every field name, description and exception, so that the JSON schema and the stored JSON lines stay the same.\nModel validators, properties and methods that compare or print these fields follow: compare ids with ids, and use .value where a text is needed.\nLeave the ids of other systems and the numbers as they are: ghsa_id, advisory_id, request numbers, GitHub logins, and the `reference` of a read or a write, which names what was read and is no id.\nBefore you finish, grep the records folder for another company, record, user or request id held as str, convert it if it is in a file of this task, and report any other in your result. Do not edit backend/models/importers.yaml: the integration redraws it.\n\nInterface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nrecords.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]\nrecords.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]\nrecords.copy.company.profile.CompanyProfile: company_id: CompanyId\nrecords.copy.company.snapshot.CompanySnapshot: company_id: CompanyId\nrecords.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId\nrecords.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId\nrecords.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]\nrecords.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId\nrecords.spend.cost.run.RunCost: run_id: RecordId\n(all under erp_models)",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/records -n 2` passes, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.",
    "interface": "erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nrecords.agent.devops_agent.run.run.DevOpsAgentRun: run_id: RecordId; customer_ref: Optional[RecordId]\nrecords.agent.devops_agent.run.read.DevOpsAgentRead: customer_ref: Optional[RecordId]\nrecords.copy.company.profile.CompanyProfile: company_id: CompanyId\nrecords.copy.company.snapshot.CompanySnapshot: company_id: CompanyId\nrecords.copy.masked.MaskedCopy: run_id: RecordId; company_id: CompanyId\nrecords.copy.read.CopyRead: run_id: RecordId; company_id: CompanyId\nrecords.platform.audit.entry.AuditEntry: entry_id: RecordId; run_id: Optional[RecordId]\nrecords.request.comment.RequestComment, records.request.rating.RequestRating, records.request.intake.bug_or_feature_request.BugOrFeatureRequest, records.request.notice.notice.RequestNotice, records.request.offer.choice.RequestOfferChoice, records.request.vote.vote.RequestVote, records.request.webhook.webhook.RequestWebhook: company: CompanyId\nrecords.spend.cost.run.RunCost: run_id: RecordId\n(all under erp_models)",
    "wave": 3
  },
  {
    "id": "K20",
    "title": "Type the ids of the request and response schemas, and correct the description of vote_threshold",
    "agent": "implementer",
    "depends_on": [
      "K03",
      "K16"
    ],
    "files": [
      "backend/models/src/erp_models/schema/requests/assistant/tool_call.py",
      "backend/models/src/erp_models/schema/requests/copy/refresh.py",
      "backend/models/src/erp_models/schema/requests/github/read/read.py",
      "backend/models/src/erp_models/schema/requests/platform/audit/query.py",
      "backend/models/src/erp_models/schema/requests/request/intake/submission.py",
      "backend/models/src/erp_models/schema/requests/request/request/filter.py",
      "backend/models/src/erp_models/schema/requests/request/status/query.py",
      "backend/models/src/erp_models/schema/requests/request/vote/casting.py",
      "backend/models/src/erp_models/schema/requests/request/vote/query.py",
      "backend/models/src/erp_models/schema/responses/copy/summary.py",
      "backend/models/src/erp_models/schema/responses/github/user/ticket/draft.py",
      "backend/models/src/erp_models/schema/responses/request/request/item.py",
      "backend/models/src/erp_models/schema/responses/request/request/intake_receipt.py",
      "backend/models/src/erp_models/schema/responses/request/status/item.py",
      "backend/models/src/erp_models/configuration/request/status.py"
    ],
    "brief": "Convert the identifiers of these schemas to their opaque ids, and correct one description.\n\nSpecifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Pydantic models and Docstrings; erp_models never logs.\n\nIn each mode=\"before\" validator of a converted field, start with `text = <IdType>.text_of(value)`, then keep the pattern, the length and the exception the field has today on that text, and return the stripped text for Pydantic to build the id. None still becomes the default where there is one. Update the class docstrings and signatures. Keep every field name, description, default and exception: the OpenAPI documents must not change.\nRequestFilter is bound by FastAPI as a query model: its `company` is read from the text of the query, and its `filters` still give plain texts (use .value). In the same way, any property or method of these models that hands a text out uses .value.\nThe `reference` of RequestItem, IntakeReceipt, RequestStatusItem and TicketDraft holds the submission identifier, so it is a RecordId. The `reference` of ReadRequest names what is asked and stays a text.\nvote_threshold: write the description of the interface in the Field and in the class docstring. No other text of that file changes.\nBefore you finish, grep the schema folder for another company, record, user or request id held as str, convert it if it is in a file of this task, and report any other in your result. Do not edit backend/models/importers.yaml: the integration redraws it.\n\nInterface (the tests and the code meet on it): erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nschema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]\nschema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId\nschema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]\nschema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]\nschema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId\nschema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts\nschema.requests.request.status.query.RequestStatusQuery: company: CompanyId\nschema.requests.request.vote.casting.VoteCasting: company: CompanyId\nschema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]\nschema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId\nschema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId\nschema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId\nschema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId\nschema.responses.request.status.item.RequestStatusItem: reference: RecordId\n(all under erp_models)\n\nerp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/schema backend/models/tests/configuration -n 2` passes, but for the metering models of another task, as do `uv run mypy backend/models/src` and `uv run ruff check backend/models`.",
    "interface": "erp_models.base.opaque_id.OpaqueId: @classmethod def text_of(cls, value: Union[JsonValue, OpaqueId]) -> JsonValue (an instance of cls gives its value, {\"value\": x} gives x, anything else is returned unchanged); str() gives the text; written as plain text.\nerp_models.ids.company_id.CompanyId, erp_models.ids.record_id.RecordId\n\nEach field below accepts a text, {\"value\": text} or an instance of its type, writes the text, and keeps its validator's checks and exception.\nschema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId]\nschema.requests.copy.refresh.RefreshRequest: run_id: RecordId; company_id: CompanyId\nschema.requests.github.read.read.ReadRequest: run_id: RecordId; run_customer_ref: Optional[RecordId]; target_customer_ref: Optional[RecordId]\nschema.requests.platform.audit.query.AuditQuery: run_id: Optional[RecordId]\nschema.requests.request.intake.submission.IntakeSubmission: submission_id: RecordId\nschema.requests.request.request.filter.RequestFilter: company: Optional[CompanyId]; its filters still hold plain texts\nschema.requests.request.status.query.RequestStatusQuery: company: CompanyId\nschema.requests.request.vote.casting.VoteCasting: company: CompanyId\nschema.requests.request.vote.query.RequestVoteQuery: company: CompanyId; voter: Optional[CompanyId]\nschema.responses.copy.summary.CopySummary: run_id: RecordId; company_id: CompanyId\nschema.responses.github.user.ticket.draft.TicketDraft: reference: RecordId\nschema.responses.request.request.item.RequestItem: reference: RecordId; company: CompanyId\nschema.responses.request.request.intake_receipt.IntakeReceipt: reference: RecordId\nschema.responses.request.status.item.RequestStatusItem: reference: RecordId\n(all under erp_models)\n\nerp_models.configuration.request.status.RequestStatusConfig.vote_threshold description: 'The votes past which a declined request, already public, is studied again.'",
    "wave": 3
  },
  {
    "id": "K21",
    "title": "erp_logging: feature and endpoint in the context, and the request-context middleware",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K16",
      "K17"
    ],
    "files": [
      "backend/shared/logging/src/erp_logging/context/log_context.py",
      "backend/shared/logging/src/erp_logging/filters/context_filter.py",
      "backend/shared/logging/src/erp_logging/formatters/json_lines_formatter.py",
      "backend/shared/logging/src/erp_logging/middlewares/__init__.py",
      "backend/shared/logging/src/erp_logging/middlewares/request_context.py",
      "backend/shared/logging/conf/logger.yaml",
      "backend/shared/logging/src/erp_logging/middlewares/request_context_error.py"
    ],
    "brief": "Carry the feature and the endpoint in the log context, and write the middleware that binds the context of each HTTP request.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md), the observability budget (docs/specs/05-non-functional/observability.md), the design page docs/technical/operations/observability.md. Rules: AGENT.md, Logging, File shape and Docstrings.\n\nThe middleware is a pure ASGI class, as CompanyContextMiddleware of backend/shared/context, so that the ContextVars are bound in the task that runs the route. For an http scope it:\n1. keeps the incoming X-Request-ID when the whole text matches ACCEPTED_PATTERN, else makes a new one, then builds the RequestId;\n2. builds the CompanyId of the company_header when its text matches, else binds none;\n3. finds the route before the application runs, by asking each route of scope[\"app\"] whether it fully matches the scope: the feature is its first tag and the endpoint its name. Check on the installed fastapi 0.165.1 and starlette 1.10.0 how included routers appear among the routes, and walk into them if they are nested. A Mount gives its path without its first slash as endpoint, and no feature. No match binds neither;\n4. remembers the previous values, binds, calls the application with a copied scope whose only X-Request-ID header is the bound id, and adds the header to the response start message;\n5. restores the previous values in a finally. On an exception, it logs at ERROR the type of the error, never its text, and raises it again.\nAny other scope passes through untouched. A refused header text is never logged. The middleware runs for every event: say so in its Notes.\n\nAdd the feature and the endpoint to the coloured format of the reference conf/logger.yaml; its JSON-lines handler stays.\n\nInterface (the tests and the code meet on it): erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.\n\nerp_logging.context.log_context: class LogContext\n  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]\n  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None\n  @classmethod def clear(cls) -> None\n  @classmethod def company(cls) -> Optional[CompanyId]\n  @classmethod def request(cls) -> Optional[RequestId]\n  @classmethod def feature(cls) -> Optional[str]\n  @classmethod def endpoint(cls) -> Optional[str]\n\nerp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.\n\nerp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_logging.middlewares.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for the request id and for the company\n  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\nA new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.",
    "done_when": "`uv run --package erp-logging pytest backend/shared/logging/tests -n 2` passes, as do `uv run mypy backend/shared/logging/src`, `uv run ruff check backend/shared/logging` and `uv run pytest tests/conventions/loggers tests/conventions/shared_names -n 2`.",
    "interface": "erp_models.ids.company_id.CompanyId, erp_models.ids.request_id.RequestId: opaque ids built with value=, str() gives the text.\n\nerp_logging.context.log_context: class LogContext\n  COMPANY: ClassVar[ContextVar[Optional[CompanyId]]]; REQUEST: ClassVar[ContextVar[Optional[RequestId]]]; FEATURE: ClassVar[ContextVar[Optional[str]]]; ENDPOINT: ClassVar[ContextVar[Optional[str]]]\n  @classmethod def bind(cls, company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None\n  @classmethod def clear(cls) -> None\n  @classmethod def company(cls) -> Optional[CompanyId]\n  @classmethod def request(cls) -> Optional[RequestId]\n  @classmethod def feature(cls) -> Optional[str]\n  @classmethod def endpoint(cls) -> Optional[str]\n\nerp_logging.filters.context_filter: class ContextFilter(Filter): sets record.service, record.company, record.request, record.feature, record.endpoint as texts, '-' when unbound.\n\nerp_logging.formatters.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_logging.middlewares.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for the request id and for the company\n  def __init__(self, app: ASGIApp, company_header: str, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\nA new request id is uuid4().hex. The middleware hands the inner application a copy of the scope whose only X-Request-ID header is the bound id, and adds X-Request-ID to the response start message.",
    "wave": 3
  },
  {
    "id": "K23",
    "title": "erp_context with typed ids, Start lines and case logs",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K18"
    ],
    "files": [
      "backend/shared/context/src/erp_context/api/company_context/company_context.py",
      "backend/shared/context/src/erp_context/api/problem/problem_builder.py",
      "backend/shared/context/src/erp_context/api/operation_not_supported/operation_not_supported.py",
      "backend/shared/context/src/erp_context/api/refusal/refusal.py",
      "backend/shared/context/src/erp_context/api/rights/rights_guard.py",
      "backend/shared/context/src/erp_context/service/company_context/company_context.py",
      "backend/shared/context/src/erp_context/service/rights/rights.py"
    ],
    "brief": "Apply the typed ids and the logs to the company context and rights library.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), E-T01-01 (docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md). Rules: AGENT.md, Logging, Messages and Typing.\n\n- CompanyContextMiddleware builds the RequestId and the UserId from its headers as soon as they are read, and hands typed ids on. Its behaviour stays: the same refusals, codes and bodies. It already reads the request header, which the log middleware rewrites when a service mounts both, so the two share one id.\n- ProblemBuilder and the handlers write the text of the request id (.value) in Problem.instance.\n- RightsGuard builds its RecordRef with a RecordId.\n- The first statement after the docstring of every public method of CompanyContextService and RightsService is one INFO log that starts with 'Start ', with lazy arguments and ids only. The one-line methods peek and allowed have it too.\n- Each case of the match on the policy's vote holds one INFO log naming the branch (denied, allowed, abstained) with the action, never the content of a record.\n- Docstrings that say a method stays silent, or that logs are at DEBUG, follow the code.\nRequestContextStore is neither a Service nor a Repository: it does not change.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)\n\nerp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged\n  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None\nerp_context.api.problem.problem_builder.ProblemBuilder\n  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id\nerp_context.service.company_context.company_context.CompanyContextService\n  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext\nerp_context.service.rights.rights.RightsService\n  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None\nThe first statement of each of these public service methods is self.logger.info(\"Start ...\", ids).",
    "done_when": "`uv run --package erp-context pytest backend/shared/context/tests -n 2` passes, as do `uv run mypy backend/shared/context/src` and `uv run ruff check backend/shared/context`. `uv run pytest tests/conventions/logs` reports nothing under backend/shared/context.",
    "interface": "erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId); RecordRef(record_type: str, company_id: CompanyId, record_id: Optional[RecordId] = None)\n\nerp_context.api.company_context.company_context.CompanyContextMiddleware: constructor unchanged\n  async def _refuse(self, scope, receive, send, error: SEAccessError, request_id: RequestId, user_id: Optional[UserId]) -> None\nerp_context.api.problem.problem_builder.ProblemBuilder\n  def build(self, error: SEAccessError, request_id: Optional[RequestId]) -> Problem      # Problem.instance is the text of the id\nerp_context.service.company_context.company_context.CompanyContextService\n  def bind(self, context: RequestContext) -> Token[Optional[RequestContext]]; def release(self, token) -> None; def peek(self) -> Optional[RequestContext]; def current(self) -> RequestContext\nerp_context.service.rights.rights.RightsService\n  def decide(self, user: UserContext, action: str, record: RecordRef) -> RightsDecision; def allowed(...) -> bool; def enforce(...) -> None\nThe first statement of each of these public service methods is self.logger.info(\"Start ...\", ids).",
    "wave": 4
  },
  {
    "id": "K24",
    "title": "erp_testing builds typed ids",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K18"
    ],
    "files": [
      "backend/shared/testing/src/erp_testing/context/synthetic_company_context.py",
      "backend/shared/testing/src/erp_testing/synthetic/user_builder.py",
      "backend/shared/testing/src/erp_testing/synthetic/company_builder.py"
    ],
    "brief": "Make the test helpers build the typed ids of the shared models.\n\nSpecification: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Typing and Docstrings.\n\nUserBuilder gives each SyntheticUser a UserId, with the same text as today for the same seed. SyntheticCompanyContext hands that UserId, the CompanyId and a RequestId to the context it binds. CompanyBuilder changes only if it passes an id as text. No other behaviour changes.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId)\n\nerp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.\nerp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value=\"synthetic-<company id>\").",
    "done_when": "`uv run --package erp-testing pytest backend/shared/testing/tests/context backend/shared/testing/tests/synthetic backend/shared/testing/tests/plugin -n 2` passes, as do `uv run mypy backend/shared/testing/src` and `uv run ruff check backend/shared/testing`.",
    "interface": "erp_models.ids: CompanyId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.context: UserContext(user_id: UserId, company_id: CompanyId); RequestContext(user: UserContext, request_id: RequestId)\n\nerp_testing.synthetic.user_builder.UserBuilder and company_builder.CompanyBuilder: signatures unchanged; SyntheticUser.id is a UserId, SyntheticCompany.id a CompanyId.\nerp_testing.context.synthetic_company_context.SyntheticCompanyContext.context: RequestContext with user_id = the user's UserId and request_id = RequestId(value=\"synthetic-<company id>\").",
    "wave": 4
  },
  {
    "id": "K25",
    "title": "erp_metering: typed reservations, forwarded X-Request-ID and Start lines",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K18",
      "K21"
    ],
    "files": [
      "backend/shared/metering/src/erp_metering/storage/metering_server/metering_server.py",
      "backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py",
      "backend/shared/metering/src/erp_metering/service/metering/metering_client.py"
    ],
    "brief": "Apply the typed ids and the logs to the metering client, and forward the request id to the metering server.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md: the request id is forwarded on every call to another service), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages and Typing.\n\n- MeteringServerRepository._send adds X-Request-ID with the text of LogContext.request() when one is bound, beside the content type, and nothing when none is.\n- The first statement after the docstring of check_budget, reserve, settle and release is one INFO log that starts with 'Start ', with ids only and never a cost. The INFO line that says what was done stays at the end.\n- reservation_id is a RecordId everywhere; the paths of the metering server use its text.\n- UsageEventWriter changes only where it reads an id as text.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.\nerp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]\nerp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)\n\nerp_metering.storage.metering_server.metering_server.MeteringServerRepository\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck\n  async def reserve(self, paid_call: PaidCall) -> Reservation\n  async def settle(self, settlement: Settlement) -> Settlement\n  async def release(self, reservation_id: RecordId) -> None\nerp_metering.service.metering.metering_client.MeteringClient\n  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged\nThe first statement of each public method of the repository is self.logger.info(\"Start ...\", ids).",
    "done_when": "`uv run --package erp-metering pytest backend/shared/metering/tests -n 2` passes, as do `uv run mypy backend/shared/metering/src` and `uv run ruff check backend/shared/metering`. `uv run pytest tests/conventions/logs` reports nothing under backend/shared/metering.",
    "interface": "erp_models.ids: CompanyId, RecordId, UserId (erp_models.ids.user_id), RequestId (erp_models.ids.request_id), built with value=, str() gives the text, written as plain text in JSON.\nerp_models.schema.metering: PaidCall.user_id: Optional[UserId]; Reservation.reservation_id: RecordId; Settlement.reservation_id: RecordId. erp_models.events.usage.UsageEvent.reservation_id: Optional[RecordId]\nerp_logging.context.log_context.LogContext: bind(company: Optional[CompanyId], request: Optional[RequestId], feature: Optional[str] = None, endpoint: Optional[str] = None) -> None; clear() -> None; request() -> Optional[RequestId] (class methods)\n\nerp_metering.storage.metering_server.metering_server.MeteringServerRepository\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def check_budget(self, paid_call: PaidCall) -> BudgetCheck\n  async def reserve(self, paid_call: PaidCall) -> Reservation\n  async def settle(self, settlement: Settlement) -> Settlement\n  async def release(self, reservation_id: RecordId) -> None\nerp_metering.service.metering.metering_client.MeteringClient\n  async def _release(self, reservation_id: Optional[RecordId]) -> None; async def _settle(self, reservation_id: Optional[RecordId], actual_cost: Money) -> None; call() unchanged\nThe first statement of each public method of the repository is self.logger.info(\"Start ...\", ids).",
    "wave": 4
  },
  {
    "id": "K27",
    "title": "devops foundation: its own log context and middleware, the logger file and the typed providers",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K16",
      "K20"
    ],
    "files": [
      "backend/devops/src/erp_devops/utils/log_context/__init__.py",
      "backend/devops/src/erp_devops/utils/log_context/log_context.py",
      "backend/devops/src/erp_devops/utils/log_context/log_context_filter.py",
      "backend/devops/src/erp_devops/utils/json_lines_formatter/__init__.py",
      "backend/devops/src/erp_devops/utils/json_lines_formatter/json_lines_formatter.py",
      "backend/devops/src/erp_devops/api/request_context/__init__.py",
      "backend/devops/src/erp_devops/api/request_context/request_context.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/conf/logger.yaml",
      "backend/devops/src/erp_devops/api/request_context/request_context_error.py"
    ],
    "brief": "Give devops the request's context and the typed ids its endpoints depend on.\n\ndevops is a closed service: it may not import or copy erp_logging or any AGPL library but erp_models (D388). Write these classes apart, from the interface below and the Python and ASGI documentation, without opening or copying the files of backend/shared/logging: backend/devops/tests/boundary fails on 20 copied lines.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Layout, Logging, File shape and Docstrings. In devops, never pass a logger to a class you build.\n\n- Middleware: a pure ASGI class. For an http scope it keeps an accepted X-Request-ID or makes one, binds the company of X-SimpleERP-Company when its text is accepted, finds the route among those of scope[\"app\"] before the application runs (first tag as feature, name as endpoint; a Mount gives its path without its first slash as endpoint and no feature; no match gives neither), enters the context, hands on a copied scope whose only X-Request-ID header is the bound id, adds the header to the response start message, and leaves the context in a finally. On an exception it logs the type at ERROR and raises it again. Check on the installed fastapi 0.165.1 and starlette 1.10.0 how included routers appear among the routes, and walk into them if they are nested. Other scopes pass through. A refused header text is never logged. Mark it '- Runs for every event' in its Notes.\n- app.py: mount it with application.add_middleware, and say so in the Notes.\n- conf/logger.yaml: a context filter on every handler (LogContextFilter, service devops), the request, feature and endpoint in both coloured formats, and a rotating JSON-lines file logs/devops.jsonl in root.handlers, with the sizes of the existing file handler.\n- dependencies.py: the providers of the interface. FastAPI refuses a Pydantic model as a path or a query scalar, so the raw text is read here and nowhere else, and the endpoints receive the typed id. Each provider logs at DEBUG like the others, at ERROR before it raises, and never the text or the company. get_audit_query takes over the try block of api/v1/platform/audit.py, with the same 422; the endpoint itself is changed by another task.\nThe OpenAPI document must stay equal to backend/devops/tests/api/openapi-before.json, parameter order included, once the endpoints use the providers.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\n\nerp_devops.utils.log_context.log_context: class LogContext\n  UNSET: ClassVar[str] = \"-\"\n  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]\n  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]\n  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None\n  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound\n  @classmethod def request(cls) -> Optional[RequestId]\nerp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)\n  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True\nerp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS: ClassVar[Tuple[str, ...]] = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one\nerp_devops.api.request_context.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"; COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\"; ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for both headers\n  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.\n\nerp_devops.api.dependencies (functions)\n  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today\n  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank\n  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank\n  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias=\"company\", description=\"The voting company to keep.\")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank\n  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it\nSEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.\n\nerp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/utils backend/devops/tests/conf backend/devops/tests/boundary backend/devops/tests/api/request_context/test_request_context.py backend/devops/tests/api/test_dependencies.py -n 2` passes, as does `uv run ruff check backend/devops`, and `uv run mypy backend/devops/src` shows no error in the files of this task. The trace test passes once the agent domain logs its Start lines.",
    "interface": "erp_models.ids: CompanyId, RecordId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\n\nerp_devops.utils.log_context.log_context: class LogContext\n  UNSET: ClassVar[str] = \"-\"\n  CURRENT: ClassVar[ContextVar[Optional[Dict[str, str]]]]\n  @classmethod def enter(cls, company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]\n  @classmethod def leave(cls, token: Token[Optional[Dict[str, str]]]) -> None\n  @classmethod def tags(cls) -> Dict[str, str]              # the keys company, request, feature, endpoint, UNSET for what is not bound\n  @classmethod def request(cls) -> Optional[RequestId]\nerp_devops.utils.log_context.log_context_filter: class LogContextFilter(logging.Filter)\n  def __init__(self, service: str, logger: Optional[Logger] = None) -> None; def filter(self, record: LogRecord) -> bool   # sets service and the four tags, always True\nerp_devops.utils.json_lines_formatter.json_lines_formatter: class JsonLinesFormatter(logging.Formatter)\n  FIELDS: ClassVar[Tuple[str, ...]] = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\"); def format(self, record: LogRecord) -> str   # plus 'exception' when the record has one\nerp_devops.api.request_context.request_context: class RequestContextMiddleware\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"; COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\"; ACCEPTED_PATTERN: ClassVar[str] = r\"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}\"   # full match, for both headers\n  def __init__(self, app: ASGIApp, logger: Optional[Logger] = None) -> None\n  async def __call__(self, scope: Scope, receive: Receive, send: Send) -> None\n  A new request id is uuid4().hex. The inner application gets a copy of the scope whose only X-Request-ID header is the bound id.\n\nerp_devops.api.dependencies (functions)\n  def get_company(request: Request) -> CompanyId                          # 403 HTTPException, detail SECompanyMissing, when missing or blank, as today\n  def get_run_id(run_id: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId          # SEReadNotFoundError (404) when blank\n  def get_reference(reference: Annotated[str, Path()], logger: Annotated[Logger, Depends(get_logger)]) -> RecordId    # SEReadNotFoundError (404) when blank\n  def get_voter(logger: Annotated[Logger, Depends(get_logger)], voter: Annotated[Optional[str], Query(alias=\"company\", description=\"The voting company to keep.\")] = None) -> Optional[CompanyId]   # SERequestVoteQueryInvalidVoter (422) when blank\n  def get_audit_query(logger: Annotated[Logger, Depends(get_logger)], kind: Optional[str] = None, request: Optional[int] = None, run_id: Optional[str] = None, since: Optional[str] = None, until: Optional[str] = None, offset: int = 0, limit: int = 50) -> AuditQuery   # HTTPException 422 when AuditQuery refuses it\nSEReadNotFoundError is of erp_devops.service.exceptions. The other providers are unchanged.\n\nerp_devops.api.app.AppFactory.build(): adds RequestContextMiddleware with application.add_middleware.",
    "wave": 4
  },
  {
    "id": "K35",
    "title": "README and graph of backend/shared/logging",
    "agent": "doc-writer",
    "depends_on": [
      "K21"
    ],
    "files": [
      "backend/shared/logging/README.md",
      "backend/shared/logging/.graphify/**"
    ],
    "brief": "Update the README of erp_logging with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging`.\n\nSay, from the code: the five tags of LogContext, ContextFilter and JsonLinesFormatter; what RequestContextMiddleware does step by step (which X-Request-ID it accepts, when it makes one, how it finds the feature and the endpoint, what it does for a mounted application, what it restores); how a service mounts it, with a short example; the three handlers of the reference conf/logger.yaml; the new fastapi dependency. Put the middleware in the Mermaid diagram.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). The READMEs' graphs of the container folders belong to no task.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/logging` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K38",
    "title": "README and graph of backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K18",
      "K19",
      "K20"
    ],
    "files": [
      "backend/models/README.md",
      "backend/models/.graphify/**"
    ],
    "brief": "Update the README of erp_models with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/models`.\n\nSay, from the code: the four opaque ids (CompanyId, RecordId, UserId, RequestId) and what each names; how an id is built, read from a text or from the {\"value\": ...} form, written as its text, and shown as a plain string in a JSON schema; OpaqueId.text_of, which the validators start with; that ids of other systems and request numbers are not opaque ids. Correct the examples that show an id as {\"value\": ...}, and the sentence on vote_threshold if it says a request is made public.\n\nSpecifications: D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). backend/models/importers.yaml belongs to no task.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/models` prints nothing.",
    "interface": "",
    "wave": 4
  },
  {
    "id": "K26",
    "title": "platform: Start lines, the mounted request-context middleware and its logger file",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K21",
      "K23"
    ],
    "files": [
      "backend/platform/src/erp_platform/api/app.py",
      "backend/platform/src/erp_platform/api/v1/health/health.py",
      "backend/platform/src/erp_platform/service/contract/contract.py",
      "backend/platform/src/erp_platform/service/health/health.py",
      "backend/platform/src/erp_platform/service/problem/problem.py",
      "backend/platform/src/erp_platform/storage/contract/contract.py",
      "backend/platform/src/erp_platform/storage/problem/problem.py",
      "backend/platform/conf/logger.yaml"
    ],
    "brief": "Trace every entry point of platform with the request's context.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), the observability budget (docs/specs/05-non-functional/observability.md). Rules: AGENT.md, Logging and Messages.\n\n- AppFactory.build mounts RequestContextMiddleware around CompanyContextMiddleware: the middleware added last is the outermost, so add it after. Build the ContextConfig once, and give its company_header to the new middleware.\n- The first statement after the docstring of the health endpoint and of every public method of the three services and two repositories is one INFO log that starts with 'Start ', with lazy arguments. An unsupported operation is that log, then raise self._unsupported(\"<its name>\"). The INFO line that says what was done stays at the end. Log codes, paths of the contract and statuses, never the content of a document or a typed value.\n- conf/logger.yaml already has the JSON-lines handler and the context filter: add the feature and the endpoint to its coloured format.\n- Update the Notes of AppFactory. The OpenAPI document does not change.\n\nInterface (the tests and the code meet on it): erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = \"X-Request-ID\"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex\nerp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound\nerp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig\nerp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info(\"Start ...\", ...), and an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package platform pytest backend/platform/tests -n 2` passes, as do `uv run mypy backend/platform/src` and `uv run ruff check backend/platform`. `uv run pytest tests/conventions/logs` reports nothing under backend/platform.",
    "interface": "erp_logging.middlewares.request_context.RequestContextMiddleware(app: ASGIApp, company_header: str, logger: Optional[Logger] = None); REQUEST_HEADER = \"X-Request-ID\"; a kept id fully matches [A-Za-z0-9][A-Za-z0-9._:-]{0,127}, a new one is uuid4().hex\nerp_logging.filters.context_filter.ContextFilter(service: str): tags service, company, request, feature, endpoint, '-' when unbound\nerp_logging.formatters.json_lines_formatter.JsonLinesFormatter: FIELDS = (\"time\", \"level\", \"logger\", \"message\", \"service\", \"company\", \"request\", \"feature\", \"endpoint\")\n\nerp_platform.api.app.AppFactory.build(): mounts RequestContextMiddleware as the outermost user middleware, around CompanyContextMiddleware, with company_header = the company_header of its ContextConfig\nerp_platform.service.health.health.HealthService, erp_platform.service.contract.contract.ContractService, erp_platform.service.problem.problem.ProblemService, erp_platform.storage.contract.contract.ContractRepository, erp_platform.storage.problem.problem.ProblemRepository: signatures unchanged; the first statement of each public method is self.logger.info(\"Start ...\", ...), and an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K28",
    "title": "devops A2A agent, assistant MCP server and tool runner: Start lines, typed company, forwarded request id",
    "agent": "implementer",
    "depends_on": [
      "K09",
      "K20",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/a2a_agent/a2a_agent.py",
      "backend/devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py",
      "backend/devops/src/erp_devops/api/mcp_server/mcp_server.py",
      "backend/devops/src/erp_devops/api/tool_runner/tool_runner.py"
    ],
    "brief": "Trace the protocol endpoints of devops and keep one request id across the in-process call of a tool.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md: the A2A and MCP endpoints are entry points), D587 (docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages and Typing. In devops, never pass a logger to a class you build.\n\n- The first statement after the docstring of serve_card, serve_rpc, list_tools and call_tool is one INFO log that starts with 'Start ', with lazy arguments: the method or the tool's name when it is known to the catalogue, never the arguments or the company. The abstract call_tool of McpServer has none, and `serve` stays marked '- Runs for every event'.\n- The company of an AssistantToolCall is built as a CompanyId from the caller's header, None when absent or blank.\n- ToolRunner.invoke sends the text of the company, and X-Request-ID with the text of LogContext.request() when one is bound, so that the inner request keeps the caller's id.\n- The request_id parameter of A2aAgent._error is the JSON-RPC id of the caller's protocol, not a request id of SimpleERP: it stays a JsonValue.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None\nerp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]\n\nerp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged\nerp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'\nThe first statement of these four methods is self.logger.info(\"Start ...\", ...).\nerp_devops.api.tool_runner.tool_runner.ToolRunner\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api/a2a_agent backend/devops/tests/api/assistant_mcp_server backend/devops/tests/api/mcp_server backend/devops/tests/api/mounted_app backend/devops/tests/api/tool_runner -n 2` passes, but for a failure that comes from a domain file of another task, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs` reports none of them.",
    "interface": "erp_models.ids: CompanyId, RequestId (erp_models.ids.request_id), built with value=, str() gives the text.\nerp_models.schema.requests.assistant.tool_call.AssistantToolCall: company: Optional[CompanyId] = None\nerp_devops.utils.log_context.log_context.LogContext (class methods): enter(company: Optional[CompanyId], request: RequestId, feature: Optional[str], endpoint: Optional[str]) -> Token[Optional[Dict[str, str]]]; leave(token) -> None; request() -> Optional[RequestId]\n\nerp_devops.api.a2a_agent.a2a_agent.A2aAgent(MountedApp): async def serve_card(self, request: Request) -> JSONResponse; async def serve_rpc(self, request: Request) -> JSONResponse; other signatures unchanged\nerp_devops.api.assistant_mcp_server.assistant_mcp_server.AssistantMcpServer(McpServer): async def list_tools(self) -> List[Tool]; async def call_tool(self, name: str, arguments: McpToolArguments) -> Sequence[ContentBlock]; serve stays marked '- Runs for every event'\nThe first statement of these four methods is self.logger.info(\"Start ...\", ...).\nerp_devops.api.tool_runner.tool_runner.ToolRunner\n  REQUEST_HEADER: ClassVar[str] = \"X-Request-ID\"\n  async def invoke(self, call: AssistantToolCall) -> AssistantToolOutcome; other signatures unchanged",
    "wave": 5
  },
  {
    "id": "K29",
    "title": "devops agent and platform domains: typed ids, Start lines and case logs",
    "agent": "implementer",
    "depends_on": [
      "K10",
      "K19",
      "K20",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/agent/devops_agent.py",
      "backend/devops/src/erp_devops/service/agent/quality.py",
      "backend/devops/src/erp_devops/service/agent/evaluation_set_builder.py",
      "backend/devops/src/erp_devops/service/bases/auditing.py",
      "backend/devops/src/erp_devops/service/platform/audit.py",
      "backend/devops/src/erp_devops/service/platform/configuration.py",
      "backend/devops/src/erp_devops/service/platform/health.py",
      "backend/devops/src/erp_devops/service/platform/log.py",
      "backend/devops/src/erp_devops/service/platform/utils/guard.py",
      "backend/devops/src/erp_devops/storage/agent/devops_agent.py",
      "backend/devops/src/erp_devops/storage/platform/audit.py",
      "backend/devops/src/erp_devops/storage/platform/configuration.py",
      "backend/devops/src/erp_devops/api/v1/agent/devops_agent.py",
      "backend/devops/src/erp_devops/api/v1/agent/quality.py",
      "backend/devops/src/erp_devops/api/v1/platform/audit.py",
      "backend/devops/src/erp_devops/api/v1/platform/health.py"
    ],
    "brief": "Apply the typed ids and the logs to the agent runs, rights and quality, and to the audit, configuration, health and logging of devops, from the endpoint to the repository.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D576 (docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.\n\nLogs:\n- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids, with lazy arguments, such as self.logger.info(\"Start reading the run %s.\", key). Properties, abstract methods and constructors have none. Replace a DEBUG line that said the same.\n- An unsupported operation is that log, then raise self._unsupported(\"<its name>\").\n- The INFO line that says what was done stays at the end, and the other levels stay as they are.\n- Each case of the three match statements of DevOpsAgentService holds one INFO log naming its branch.\n- Never log a company, a customer reference, a typed text or the content of a read.\n\nIds:\n- Type them as the interface says. Where a text is needed (a file, a key of a stored line, an f-string with !r), use .value. A new audit entry gets RecordId(value=<its new id>).\n- get_run takes its id from get_run_id, and list_audit its query from get_audit_query, both of api/dependencies.py.\nEvery path, status, body and stored line stays. The OpenAPI document does not change.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)\nerp_devops.api.dependencies: get_run_id(...) -> RecordId; get_audit_query(...) -> AuditQuery\n\nerp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])\n  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged\nerp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper\nerp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId\nerp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId\nQualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged\nEndpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/agent backend/devops/tests/service/platform backend/devops/tests/service/bases backend/devops/tests/storage/agent backend/devops/tests/storage/platform backend/devops/tests/api/v1/agent backend/devops/tests/api/v1/platform backend/devops/tests/api/request_context -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: DevOpsAgentRun(run_id: RecordId, customer_ref: Optional[RecordId]); DevOpsAgentRead(customer_ref: Optional[RecordId]); ReadRequest(run_id: RecordId, run_customer_ref and target_customer_ref: Optional[RecordId]); AuditEntry(entry_id: RecordId, run_id: Optional[RecordId]); AuditQuery(run_id: Optional[RecordId]); CompanyProfile(company_id: CompanyId)\nerp_devops.api.dependencies: get_run_id(...) -> RecordId; get_audit_query(...) -> AuditQuery\n\nerp_devops.service.agent.devops_agent: class DevOpsAgentService(AuditingService[DevOpsAgentRun, RecordId, DevOpsAgentRun, NoPayload, int])\n  decide_read: run_customer_ref: Optional[RecordId] and target_customer_ref: Optional[RecordId], its other parameters unchanged; get(key: RecordId) -> Optional[DevOpsAgentRun]; update(key: RecordId, change: NoPayload); delete(key: RecordId); the other public methods unchanged\nerp_devops.service.bases.auditing.AuditingService: run_id: Optional[RecordId] = None in its auditing helper\nerp_devops.service.platform.audit: class AuditService(AuditingService[AuditEntry, RecordId, NoPayload, NoPayload, AuditQuery]): record(..., run_id: Optional[RecordId] = None, ...); get, update and delete take key: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: read, update and delete take key: RecordId\nerp_devops.storage.platform.audit.AuditRepository: read, update and delete take key: RecordId\nQualityService, ConfigurationService, HealthService, LogService, ConfigurationRepository, HealthDataGuard: signatures unchanged\nEndpoints: get_run(run_id: Annotated[RecordId, Depends(get_run_id)], ...); list_audit(service, logger, query: Annotated[AuditQuery, Depends(get_audit_query)]) -> AuditPage; the others unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K30",
    "title": "devops copy domain: typed ids, Start lines and case logs",
    "agent": "implementer",
    "depends_on": [
      "K11",
      "K19",
      "K20",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/copy/copy.py",
      "backend/devops/src/erp_devops/service/copy/masker.py",
      "backend/devops/src/erp_devops/service/jobs/copy_refresh_job.py",
      "backend/devops/src/erp_devops/service/factories/copy_refresh_job.py",
      "backend/devops/src/erp_devops/storage/copy/copy.py",
      "backend/devops/src/erp_devops/storage/copy/company_source.py",
      "backend/devops/src/erp_devops/api/v1/copy/copy.py",
      "backend/devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py"
    ],
    "brief": "Apply the typed ids and the logs to the masked copies of devops, from the endpoints and the MCP server to the repositories.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.\n\nLogs:\n- The first statement after the docstring of every endpoint, of every public method of CopyService, CopyRepository and CompanySourceRepository, and of call_tool and the five tool methods of CopyMcpServer is one INFO log that starts with 'Start ' and names the operation and its non-secret ids, with lazy arguments. An unsupported operation is that log, then raise self._unsupported(\"<its name>\"). The INFO line that says what was done stays at the end.\n- Each case of the match on CopyTool holds one INFO log naming its branch. refuse_unknown_tool stays marked '- Runs for every event'.\n- Never log a company or a value read: the run and the tool are enough.\n\nIds:\n- Type them as the interface says. Use .value for a file name, a header, a JSON answer built by hand (copy_status, the X-SimpleERP-Run header of the MCP configuration) and an f-string with !r. The checks that keep a run id or a company from leaving its folder stay.\n- The run header of the MCP server becomes a RecordId in _run_of_request, and the company of a call that names none is CompanyId(value=self.UNKNOWN_COMPANY).\n- The SDK builds the input schema of a tool from its annotations: company_id typed CompanyId must give the same plain string property as today.\n- status and mcp_config take their id from get_run_id of api/dependencies.py.\nEvery path, status, body and stored file stays.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)\nerp_devops.api.dependencies: get_run_id(...) -> RecordId\n\nerp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])\n  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory\n  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue\n  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId\nerp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy\nerp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged\nerp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]\nerp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId\nEndpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged\nerp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'\nThe first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/copy backend/devops/tests/service/jobs backend/devops/tests/service/factories backend/devops/tests/storage/copy backend/devops/tests/api/v1/copy backend/devops/tests/api/copy_mcp_server -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: MaskedCopy, CopyRead, CopySummary and RefreshRequest (run_id: RecordId, company_id: CompanyId); CompanyProfile and CompanySnapshot (company_id: CompanyId)\nerp_devops.api.dependencies: get_run_id(...) -> RecordId\n\nerp_devops.service.copy.copy: class CopyService(BaseService[JsonValue, RecordId, NoPayload, NoPayload, NoPayload])\n  def refresh_factory(self, run_id: RecordId, company_id: CompanyId) -> CopyRefreshJobFactory\n  async def get(self, run_id: RecordId, tool: str, company_id: CompanyId, page: Optional[str] = None) -> JsonValue\n  async def copy_of(self, run_id: RecordId) -> MaskedCopy; update and delete take key: RecordId\nerp_devops.service.copy.masker.Masker: def mask(self, snapshot: CompanySnapshot, run_id: RecordId, refreshed_at: datetime) -> MaskedCopy\nerp_devops.service.factories.copy_refresh_job.CopyRefreshJobFactory and erp_devops.service.jobs.copy_refresh_job.CopyRefreshJob: run_id: RecordId, company_id: CompanyId, the other parameters unchanged\nerp_devops.storage.copy.copy: class CopyRepository(BaseRepository[MaskedCopy, RecordId, MaskedCopy, NoPayload, NoPayload]): read, update, delete and read_copy_read take key: RecordId; list_copy_reads(query: Optional[RecordId]) -> List[CopyRead]\nerp_devops.storage.copy.company_source: class CompanySourceRepository(BaseRepository[CompanySource, CompanyId, NoPayload, NoPayload, NoPayload]): read, update and delete take key: CompanyId\nEndpoints: status and mcp_config take run_id: Annotated[RecordId, Depends(get_run_id)]; refresh unchanged\nerp_devops.api.copy_mcp_server.copy_mcp_server.CopyMcpServer: copy_status, copy_logs, copy_events, copy_metrics (company_id: CompanyId, context: Context) -> str; copy_browse(company_id: CompanyId, context: Context, page: Optional[str] = None) -> str; refuse_unknown_tool stays marked '- Runs for every event'\nThe first statement of each endpoint, of each public method of a Service or Repository, and of call_tool and the five tool methods is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K31",
    "title": "devops request domain: typed ids, Start lines and case logs",
    "agent": "implementer",
    "depends_on": [
      "K12",
      "K19",
      "K20",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/vote.py",
      "backend/devops/src/erp_devops/storage/request/request.py",
      "backend/devops/src/erp_devops/storage/request/status.py",
      "backend/devops/src/erp_devops/storage/request/vote.py",
      "backend/devops/src/erp_devops/api/v1/request/request.py",
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py"
    ],
    "brief": "Apply the typed ids and the logs to the customer requests, their statuses and their votes, from the endpoint to the repository.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.\n\nLogs:\n- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync (rank, check, flag_late, acknowledge, resolve) or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (a request number, a ticket number, a submission id), with lazy arguments. Replace a DEBUG line that said the same; `submit` reworded to start with 'Start ' gains the INFO line that says what was done.\n- An unsupported operation is that log, then raise self._unsupported(\"<its name>\"). The INFO line that says what was done stays at the end.\n- Each case of the match statements of RequestService and RequestStatusService holds one INFO log naming its branch.\n- Never log a company, the text of a request, a comment or a title: the company is in the context tag of the line. A refused reference is a typed value too: in RequestService.get and its endpoint, name the reference only once it matches REFERENCE_PATTERN, so the Start line says 'Start reading one request.'\n\nIds:\n- Type them as the interface says; the local lists of companies are List[CompanyId]. Use .value for a file name, a pattern check, a facet, a sort key, a known value to mask, or an f-string with !r. The reference of a receipt and of an item is the submission's RecordId.\n- The endpoints take the company from get_company, the vote filter from get_voter and the reference from get_reference, all of api/dependencies.py. Keep the order of the other parameters, so that the OpenAPI document does not change.\nEvery path, status, body and stored file stays.\n\nInterface (the tests and the code meet on it): erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.\nerp_devops.api.dependencies: get_company(...) -> CompanyId; get_voter(...) -> Optional[CompanyId]; get_reference(...) -> RecordId\n\nerp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged\nerp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged\nerp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]\nerp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId\nerp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)\nerp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)\nEndpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request backend/devops/tests/api/v1/request -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.",
    "interface": "erp_models.ids: CompanyId, RecordId, built with value=, str() gives the text, written as plain text in JSON.\nModels: company: CompanyId in BugOrFeatureRequest, RequestNotice, RequestWebhook, RequestComment, RequestRating, RequestOfferChoice, RequestVote, RequestStatusQuery, VoteCasting, RequestVoteQuery and RequestItem; RequestFilter.company and RequestVoteQuery.voter: Optional[CompanyId]; IntakeSubmission.submission_id: RecordId; reference: RecordId in RequestItem, IntakeReceipt and RequestStatusItem. A request number stays an int.\nerp_devops.api.dependencies: get_company(...) -> CompanyId; get_voter(...) -> Optional[CompanyId]; get_reference(...) -> RecordId\n\nerp_devops.service.request.request: class RequestService(PagedService[RequestItem, RecordId, IntakeSubmission, NoPayload, RequestFilter]): get, update and delete take key: RecordId; the other public methods unchanged\nerp_devops.service.request.status.RequestStatusService: get_own(company: CompanyId, request: int); list_comments(company: CompanyId, request: int); add_comment(company: CompanyId, request: int, posting: CommentPosting); rate(company: CompanyId, request: int, giving: RatingGiving); get_factory_offer(company: CompanyId, request: int); choose_factory_offer(company: CompanyId, request: int, choosing: OfferChoosing); the other public methods unchanged\nerp_devops.service.request.vote: class RequestVoteService(PagedService[RequestVote, Tuple[int, CompanyId], VoteCasting, NoPayload, RequestStatusQuery]): get, update and delete take key: Tuple[int, CompanyId]\nerp_devops.storage.request.request: class RequestRepository(BaseRepository[IntakeRecord, RecordId, IntakeRecord, IntakeRecord, IntakeRecordQuery]): read, update and delete take key: RecordId\nerp_devops.storage.request.status.RequestStatusRepository: list_notices(company: CompanyId, channel: NoticeChannel); list_comments, read_rating and read_offer_choice (request: int, company: CompanyId)\nerp_devops.storage.request.vote.RequestVoteRepository: read, update and delete take key: Tuple[int, CompanyId]; list_lines(company: CompanyId)\nEndpoints: company: Annotated[CompanyId, Depends(get_company)]; company_votes also takes voter: Annotated[Optional[CompanyId], Depends(get_voter)]; get_request takes reference: Annotated[RecordId, Depends(get_reference)]\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K32",
    "title": "devops github domain: Start lines, case logs and the typed draft reference",
    "agent": "implementer",
    "depends_on": [
      "K13",
      "K19",
      "K20",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/github/user/feature.py",
      "backend/devops/src/erp_devops/service/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/service/github/vulnerability_case.py",
      "backend/devops/src/erp_devops/storage/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/case.py",
      "backend/devops/src/erp_devops/storage/github/vulnerability/vulnerability.py",
      "backend/devops/src/erp_devops/api/v1/github/user/feature.py",
      "backend/devops/src/erp_devops/api/v1/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/api/v1/github/vulnerability_case.py"
    ],
    "brief": "Apply the logs to the USER features, the USER tickets and the vulnerability cases of devops, from the endpoint to the repository.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.\n\n- The first statement after the docstring of every endpoint and of every public method of a Service or Repository, sync (deadlines, item) or async, is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (an issue number, an advisory already validated, a deadline), with lazy arguments. A raw query or path text that is not validated yet is a typed value: leave it out of the line.\n- An unsupported operation is that log, then raise self._unsupported(\"<its name>\"). The INFO line that says what was done stays at the end.\n- Each case of the match statements of UserTicketService and VulnerabilityCaseService holds one INFO log naming its branch.\n- Never log a token, a key, the text of an issue or the content of an advisory.\n- The reference of a TicketDraft is the RecordId of the waiting submission. The identifiers of GitHub (advisory, ghsa_id, issue numbers, logins) stay as they are, and changed_by stays a role.\n- The calls to GitHub get no X-Request-ID: GitHub is not a service of SimpleERP.\nEvery path, status, body and stored line stays.\n\nInterface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: TicketDraft.reference: RecordId; IntakeSubmission.submission_id: RecordId\n\nerp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged\nEndpoints of api/v1/github: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/github backend/devops/tests/storage/github backend/devops/tests/api/v1/github backend/devops/tests/service/jobs/test_vulnerability_deadline_alert_job.py -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.",
    "interface": "erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: TicketDraft.reference: RecordId; IntakeSubmission.submission_id: RecordId\n\nerp_devops.service.github.user.feature.UserFeatureService, erp_devops.service.github.user.ticket.ticket.UserTicketService, erp_devops.service.github.vulnerability_case.VulnerabilityCaseService, erp_devops.storage.github.user.ticket.ticket.UserTicketRepository, erp_devops.storage.github.vulnerability.case.VulnerabilityCaseRepository, erp_devops.storage.github.vulnerability.vulnerability.VulnerabilityRepository: signatures unchanged\nEndpoints of api/v1/github: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K33",
    "title": "devops spend domain: typed run ids, Start lines and case logs",
    "agent": "implementer",
    "depends_on": [
      "K13",
      "K19",
      "K27"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/spend/budget.py",
      "backend/devops/src/erp_devops/service/spend/cost.py",
      "backend/devops/src/erp_devops/storage/spend/budget.py",
      "backend/devops/src/erp_devops/api/v1/spend/budget.py",
      "backend/devops/src/erp_devops/api/v1/spend/cost.py"
    ],
    "brief": "Apply the typed ids and the logs to the budgets and the costs of devops, from the endpoint to the repository.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md). Rules: AGENT.md, Logging, Messages, Typing and Docstrings. In devops, never pass a logger to a class you build.\n\n- The first statement after the docstring of every endpoint and of every public method of BudgetService, CostService and BudgetRepository is one INFO log that starts with 'Start ' and names the operation and its non-secret ids (a request number, a run id), with lazy arguments, and never an amount typed by a person.\n- An unsupported operation is that log, then raise self._unsupported(\"<its name>\"). The INFO line that says what was done stays at the end.\n- Each case of the match on the state of a budget holds one INFO log naming its branch.\n- A run is a RecordId; CostService reads it from DevOpsAgentRepository, whose read takes a RecordId. The request_id of the budgets and costs is a request number, an int, and stays one.\nEvery path, status, body and stored line stays, and so does the speed of the cost page, which tests/service/spend/cost checks.\n\nInterface (the tests and the code meet on it): erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: async def read(self, key: RecordId) -> Optional[DevOpsAgentRun]\n\nerp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged\nerp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged\nEndpoints of api/v1/spend: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/spend backend/devops/tests/storage/spend backend/devops/tests/api/v1/spend -n 2` passes, but for a failure that comes from a file of another domain, reported in blocked_by. `uv run ruff check backend/devops` passes, `uv run mypy backend/devops/src` shows no error in the files of this task, and `uv run pytest tests/conventions/logs tests/conventions/entities` reports none of them.",
    "interface": "erp_models.ids.record_id.RecordId: built with value=, str() gives the text, written as plain text in JSON.\nModels: RunCost.run_id: RecordId; DevOpsAgentRun.run_id: RecordId\nerp_devops.storage.agent.devops_agent.DevOpsAgentRepository: async def read(self, key: RecordId) -> Optional[DevOpsAgentRun]\n\nerp_devops.service.spend.cost: class CostService(BaseService[RunCost, RecordId, NoPayload, NoPayload, Tuple[int, int]]): get, update and delete take key: RecordId; async def run_cost(self, run_id: RecordId) -> RunCost; request_costs and list unchanged\nerp_devops.service.spend.budget.BudgetService, erp_devops.storage.spend.budget.BudgetRepository: signatures unchanged\nEndpoints of api/v1/spend: signatures unchanged\nThe first statement of each endpoint and of each public method of a Service or Repository is an INFO log starting with 'Start '; an unsupported operation is that log then raise self._unsupported(\"<its name>\").",
    "wave": 5
  },
  {
    "id": "K39",
    "title": "READMEs and graphs of backend/shared/context and backend/shared/testing",
    "agent": "doc-writer",
    "depends_on": [
      "K23",
      "K24"
    ],
    "files": [
      "backend/shared/context/README.md",
      "backend/shared/context/.graphify/**",
      "backend/shared/testing/README.md",
      "backend/shared/testing/.graphify/**"
    ],
    "brief": "Update the two READMEs with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n\nerp_context, from the code: the UserId, CompanyId and RequestId of the bound context, the RecordId of a record reference, the Start line of each service method and the INFO line of each policy vote, and the order with the request-context middleware of erp_logging, which gives both one request id. erp_testing, from the code: the typed ids of the synthetic users, companies and context. Change only what the code changed.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/context` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/testing` print nothing.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K40",
    "title": "READMEs and graphs of backend/shared/metering, outbox and country-rules",
    "agent": "doc-writer",
    "depends_on": [
      "K17",
      "K22",
      "K25"
    ],
    "files": [
      "backend/shared/metering/README.md",
      "backend/shared/metering/.graphify/**",
      "backend/shared/outbox/README.md",
      "backend/shared/outbox/.graphify/**",
      "backend/shared/country-rules/README.md",
      "backend/shared/country-rules/.graphify/**"
    ],
    "brief": "Update the three READMEs with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n\nerp_metering, from the code: X-Request-ID forwarded to the metering server when a request is bound, the typed reservation and user ids, the Start lines, and the new dependencies (erp-logging, and sqlalchemy for T1.54). erp_outbox: the ids of a stored event written as plain texts, the older form still read, and the three database packages added for T1.54 and not used yet: the store is still SQLite. erp_country_rules: the Start line of the repository. Change only what the ticket changed.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/shared/metering`, `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/outbox` and `python3 .claude/scripts/docs/readmes.py check --folder backend/shared/country-rules` print nothing.",
    "interface": "",
    "wave": 5
  },
  {
    "id": "K34",
    "title": "AGENT.md (Logging, Naming), the conventions page, the observability page and the API page",
    "agent": "doc-writer",
    "depends_on": [
      "K15",
      "K16",
      "K21",
      "K26",
      "K27"
    ],
    "files": [
      "AGENT.md",
      "docs/technical/architecture/conventions.md",
      "docs/technical/operations/observability.md",
      "docs/technical/interfaces/api.md"
    ],
    "brief": "Write the new rules where the code's authors read them. Plain British English, lines of at most 120 characters, no em dash. The specifications are read-only.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D586 (docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), D416 (docs/specs/06-decisions/technical/d416-observability-design.md).\n\nAGENT.md, every sentence of which each session loads, so keep it short:\n- Logging: the first statement of every endpoint (A2A and MCP included), of every public method of a <Entity>Service and of a <Entity>Repository is one INFO log, 'Start <operation> ...', with lazy arguments and non-secret ids; properties, abstract methods and constructors are left out, and an unsupported operation logs, then raises. Every case of a match holds one INFO log naming its branch, or DEBUG in code marked '- Runs for every event'. The INFO line of what was done stays at the end. Each service mounts a request-context middleware, and its conf/logger.yaml has the JSON-lines file and the context filter. The company is in the context tag, never in a message. Link D589.\n- Naming: an identifier of a company, a record, a user or a request is a CompanyId, RecordId, UserId or RequestId of erp_models/ids/, never a str; ids of other systems and request numbers stay as they are; the raw text of a path or a query is read only in api/dependencies.py. Link D591.\n- Correct any sentence these rules contradict, such as the one that says an endpoint logs at least once.\n\nconventions.md: one entry for each of the three rules, with its folder in tests/conventions/logs/ (entry_logs, case_logs, logger_files); the entry on unsupported operations, whose body may start with one INFO log; and a line that no test checks D591, so the reviewer does.\n\nobservability.md, Today: the five tags, the middleware of erp_logging and the one devops has of its own because it links no AGPL library but erp_models, which service mounts what, the two JSON-lines files, X-Request-ID kept, made, sent back and forwarded to the metering server, and how lines are counted by feature and endpoint. Update the diagram and the review date. Remove the sentence that says the tags are empty until T0.09.\n\napi.md: the sentence on the request id (X-Request-ID): accepted or made, and sent back on the response.",
    "done_when": "`uv run pytest tests/layout tests/conventions/entities -n 2` passes, every relative link of the four files leads to an existing file, and each of the three new rules is in both AGENT.md and the conventions page.",
    "interface": "",
    "wave": 6
  },
  {
    "id": "K36",
    "title": "README and graph of backend/platform",
    "agent": "doc-writer",
    "depends_on": [
      "K26"
    ],
    "files": [
      "backend/platform/README.md",
      "backend/platform/.graphify/**"
    ],
    "brief": "Update the README of platform with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/platform`.\n\nSay, from the code: the two middlewares and their order (the request context outside, the company context inside, one request id for both); the X-Request-ID of the response; the Start line of each endpoint, service and repository method; the tags of a log line and the files under logs/. Update the diagram that shows the path of a request.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/platform` prints nothing.",
    "interface": "",
    "wave": 6
  },
  {
    "id": "K37",
    "title": "README and graph of backend/devops",
    "agent": "doc-writer",
    "depends_on": [
      "K17",
      "K28",
      "K29",
      "K30",
      "K31",
      "K32",
      "K33"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/**"
    ],
    "brief": "Update the README of devops with the readme skill (.claude/skills/readme/), in the shape of the root one (TKT-29), then redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`.\n\nSay, from the code: RequestContextMiddleware of api/request_context/, LogContext and LogContextFilter of utils/log_context/ and JsonLinesFormatter of utils/json_lines_formatter/, written apart from erp_logging because the closed service links no AGPL library but erp_models; what each tag holds and how to follow one request in logs/devops.jsonl; the X-Request-ID of the response and of the in-process calls of the assistant's tools; the Start line of every entry point and the INFO line of every case; the typed ids, and the providers of api/dependencies.py that build them; the three database packages, added for T1.53 and not used yet. Check that the passage on vote_threshold says that past it a declined request, already public, is studied again. Correct any sentence the change makes false, such as one that says devops has no request id in its logs.\n\nSpecifications: D589 (docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), D591 (docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), D593 (docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), D388 (docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). The page of docs/technical/operations about DevOps is held by T1.36: do not change it.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 6
  }
]
```

</details>
