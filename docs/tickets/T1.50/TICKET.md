# T1.50: Every entry and every case logs, with the request's context

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.50](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-50) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.10 Layout after mega-trends](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the services under `backend/`, every model of the open product in `erp_models` by kind, one service and one repository per entity, the folders grouped by domain, the endpoints in the FastAPI standard, returning and taking models, the data in PostgreSQL, and the logs that trace every entry

## What it delivers

- In `backend/devops`, `backend/platform` and `backend/shared`, after T1.51 is merged, the first statement (after the docstring) of every endpoint of an `api/` layer, the A2A and MCP endpoints included, of every public method of a `<Entity>Service` and of every public method of a `<Entity>Repository` is one `INFO` log naming the operation and its non-secret ids, with lazy arguments; properties, abstract methods and constructors are left out, as [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- Every `case` block of a `match` in `backend/` (but `erp_models`), `plugins/` and `sdk/` holds one `INFO` log naming its branch, a `case` of code marked `- Runs for every event` logging at `DEBUG`, as [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- The four levels kept everywhere else as `AGENT.md`'s Logging states, and nothing logged in `erp_models`, as [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- `erp_logging` gains the feature and the endpoint in `LogContext`, `ContextFilter` and the `FIELDS` of `JsonLinesFormatter`, and a request-context middleware, which `platform` mounts; `devops`, a closed service that may link no shared library but `erp_models` ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)), mounts its own, written apart. Each binds the request id (the incoming `X-Request-ID`, or a new one, sent back on the response and forwarded on every call to another service), the company's opaque id when the request has one, the feature (the route's kebab-case tag) and the endpoint (the route's name), as [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md) and [D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md).
- Each service's `conf/logger.yaml` adds a JSON-lines file handler and the context filter beside its coloured console and file, as [Observability](../../technical/operations/observability.md#today).
- Three tests of `tests/conventions/logs/`, each failing on a fixture of its breach: an entry point whose first statement is not an `INFO` log, a `case` with no `INFO` log, and a service's `conf/logger.yaml` without the JSON-lines handler and the context filter, as [the conventions page](../../technical/architecture/conventions.md).
- Every identifier held as text, the 115 sites of the table of D591 recounted on the ticket's own base, typed with its opaque id: the companies (`company`, `company_id`, `companies`, `voter`) a `CompanyId`, the user ids a new `UserId`, the request ids a new `RequestId`, and `RecordRef.record_id`, the run, reservation, submission and audit entry ids and the F25 customer references (`customer_ref`, `run_customer_ref`, `target_customer_ref`) a `RecordId`, as [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).
- `OpaqueId` reading and writing plain text, with a plain string as its JSON schema, so that the HTTP contract stays, as [D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md).
- The description of `vote_threshold` (`erp_models/configuration/request/status.py`) corrected to [📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): the votes past which a declined request, already public, is studied again.
- The packages of [D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) (`sqlalchemy`, `psycopg` and `alembic`) added to the dependencies of `devops`, `erp_outbox` and `erp_metering` that need them, with `uv.lock`, so that T1.53 and T1.54 share no file.
- `AGENT.md`'s Logging and Naming and [the conventions page](../../technical/architecture/conventions.md) updated; the READMEs of `devops`, `platform` and `erp_logging` and their graphs redrawn (TKT-29).

## Features, use cases and business rules

- [📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md): an `INFO` line at the start of every entry point and in every `case`, with the request's context.
- [📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md): every identifier typed with its opaque id, never held as plain text.
- [📜 D586](../../specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md): the kebab-case tags that name the features of the log context.
- [📜 D576](../../specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md): the logging rule that D589 refines.
- [📜 D416](../../specs/06-decisions/technical/d416-observability-design.md): the observability stack these lines feed.
- [📜 D587](../../specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md): the response-model rule, from which the A2A and MCP endpoints are left out but not from D589.
- [📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md): the packages added to the dependencies by this ticket.
- [📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): declined requests stay public as votes, the rule the `vote_threshold` description follows.

## Technical pages it builds on

- [🏗️ Observability](../../technical/operations/observability.md#today): the logging library, its `LogContext` and its JSON-lines file, which gain the feature and the endpoint.
- [🏗️ Conventions](../../technical/architecture/conventions.md): the rules a test enforces, which the three new tests update.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the `ids/` kind of `erp_models` that receives `UserId` and `RequestId`.

## Screens touched

- ➖ No screen: the ticket changes back-end logs, identifiers' types and tests, and builds no screen.

## Budgets touched

- [🔭 Observability](../../specs/05-non-functional/observability.md#measures): every signal tagged with the service, the company (an opaque id) and the request, and the API calls that keep their 95 % within 300 ms.

## Acceptance criteria

1. **Given** the three new tests of `tests/conventions/logs/`, **when** each runs on a fixture of its breach (an entry point whose first statement is not an `INFO` log, a `case` with no `INFO` log, a `conf/logger.yaml` without the JSON-lines handler and the context filter), **then** it fails, and **when** they run on the repository, **then** they pass. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))
2. **Given** `backend/devops`, `backend/platform` and `backend/shared`, **when** an endpoint (the A2A and MCP ones included), a public method of a `<Entity>Service` or of a `<Entity>Repository` is read, **then** its first statement after the docstring is one `INFO` log naming the operation and its non-secret ids with lazy arguments. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))
3. **Given** `backend/` (but `erp_models`), `plugins/` and `sdk/`, **when** a `case` block of a `match` is read, **then** it holds one `INFO` log naming its branch, or a `DEBUG` log in code marked `- Runs for every event`. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))
4. **Given** one request to an endpoint of `devops`, **when** it is served, **then** the JSON lines carry the same `request`, `feature` and `endpoint` from the endpoint's start through its service and repository, and the response carries `X-Request-ID`. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))
5. **Given** a request with an incoming `X-Request-ID`, or none, **when** the middleware binds the context, **then** it keeps an incoming id it accepts or makes a new one, and forwards it on every call to another service. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md), [📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md))
6. **Given** the log lines of a service, **when** they are read, **then** none holds a secret or a typed value, and `erp_models` and the Pydantic models log nothing. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))
7. **Given** the 115 sites of the table of D591, recounted on the ticket's own base, **when** they are read, **then** no identifier of a company, a record, a user or a request is held as `str`, each being a `CompanyId`, `RecordId`, `UserId` or `RequestId`. ([📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md))
8. **Given** an opaque id, **when** it is written and read back, **then** it is written as its text, read from its text (and still from `{"value": ...}`), its JSON schema is a plain string, and every path, status code and body of the OpenAPI documents is unchanged. ([📜 D591](../../specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md))
9. **Given** the description of `vote_threshold`, **when** it is read, **then** it states the votes past which a declined request, already public, is studied again. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md))
10. **Given** the dependencies of `devops`, `erp_outbox` and `erp_metering`, **when** they are read with `uv.lock`, **then** `sqlalchemy`, `psycopg` and `alembic` are in those that need them. ([📜 D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md))
11. **Given** `AGENT.md`, the conventions page and the READMEs of `devops`, `platform` and `erp_logging`, **when** `readmes.py check` runs, **then** it prints nothing (TKT-29), and every CI job passes. ([📜 D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md))

## Out of scope

- The final signatures that the logs wrap, taken before, see [T1.51](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-51).
- The PostgreSQL chart, the data of `devops` in PostgreSQL and the outbox and metering stores, see [T1.52](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-52), [T1.53](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-53) and [T1.54](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-54).
- The Prometheus counters and the OpenTelemetry spans of D416, the observability capability's work, see [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).
- The harness (`.claude/`, `.github/scripts/`), which keeps the T1.45 rule, see [D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).

## Assumptions

- T1.51, which the roadmap row asks for first, is merged: its final signatures are on `origin/develop` and `feature/tickets`, and the ticket is planned on them.
- "Each service entry" means each public method of a `<Entity>Service`, and "each repository method" each public method of a `<Entity>Repository`; a property, an abstract method and the constructor are left out, as D589 assumes.
- The `match` rule covers `backend/` (but `erp_models`), `plugins/` and `sdk/`; the harness keeps the T1.45 rule, as D589 assumes.
- The roadmap row names no use case, entity or flow, so none is linked beyond BR-F25-17; the criteria cite the decisions.
- The F25 customer is a `RecordId`, not a `CompanyId`, and no conventions test is added for D591, as D591 assumes.
- Ids of other systems (a GitHub login, an issue number, `ghsa_id`, a request number held as an `int`) stay as they are, as D591 assumes.
- The observability budget page holds no measure of its own for logs: the criteria keep the context tags D416 requires and the 300 ms API target of D408 it points to.
