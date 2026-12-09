🏠 [Specs](../../README.md) › 📜 [Decisions](../README.md) › ⚙️ [Decisions: Technical](README.md) ›
📜 D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context

# 📜 D589 Every endpoint, service and repository entry, and every case, logs at INFO, with the request's context

**Status:** ✅ decided

## Context

[D576](d576-repository-layout-after-mega-trends.md) set the logging rule that
[T1.45](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-45) applied: every endpoint logs at `INFO`, at least
once, what it did; every other function logs at each level that applies; the Pydantic models never log. It did not say
where in a function the log sits, nor what context a line carries. On 9 December 2026, in `backend/devops`,
`backend/platform` and `backend/shared`:

| What | Count | Starts with an `INFO` log |
| --- | --- | --- |
| Endpoints of an `api/` layer | 50 | 2 |
| Public methods of the `service/` layers | 180 | 0 |
| Public methods of the `storage/` layers | 121 | 0 |
| `case` blocks of a `match` | 43 | 2 hold an `INFO` log |

Most endpoints log once, at their end, after the work: a request that fails half-way leaves no line saying it started,
so a reader cannot follow one request from the endpoint through the service to the repository, nor across services.
The shared logging library `erp_logging` has a `LogContext` (company, request), a `ContextFilter` (service, company,
request) and a `JsonLinesFormatter`, but no service uses them: `conf/logger.yaml` of `devops` writes coloured text with
no request id, and nothing binds the context.

[The observability page](../../05-non-functional/observability.md) ([D416](d416-observability-design.md)) asks for
logs, metrics and traces on one stack (Loki, Prometheus, OpenTelemetry and Tempo, Grafana), every signal tagged with
the service, the company (an opaque id) and the request.

## Options

- **Keep the T1.45 rule.** One `INFO` line somewhere per endpoint. Nothing follows a request, and nothing counts calls
  per feature.
- **Trace only with OpenTelemetry spans**, when the observability stack lands in P2. The spans follow a request, but
  until then nothing does, and the logs still do not say which branch a `match` took.
- **An `INFO` line at the start of every entry point and in every `case`, each carrying the request's context**, so
  that the logs alone follow a request across layers and services, and count calls per feature and endpoint, now; the
  spans of D416 add timings later on the same ids.

## Choice

**An `INFO` line at the start of every entry point and in every `case`, with the request's context**:

- **The start of an entry point.** The first statement of every endpoint of an `api/` layer, of every public method
  of a `<Entity>Service` of `service/` and of every public method of a `<Entity>Repository` of `storage/` (after its
  docstring) is one `INFO` log naming the operation and its non-secret ids, with lazy arguments: `Start <operation>
  ...`. The `INFO` line that says what was done stays at the end, as [D576](d576-repository-layout-after-mega-trends.md)
  wants.
- **Every `case`.** Every `case` block of a `match` holds one `INFO` log naming the branch taken, in `backend/`,
  `plugins/` and `sdk/`.
- **The four levels everywhere else, as today.** `DEBUG` for decisions and small steps, `INFO` for what was done,
  `WARNING` for a degraded result recovered from, `ERROR` just before a `raise`, in every function of `backend/`,
  `plugins/` and `sdk/`.
- **Never in the models.** `erp_models` and every Pydantic model stay silent and raise.
- **The request's context on every line.** Each service binds, at the start of each HTTP request, through a middleware
  of its `api/` layer: the request id (the incoming `X-Request-ID` header, or a new one, sent back on the response and
  forwarded on every call the service makes to another service), the company (its opaque id, when the request has one),
  the feature (the route's kebab-case tag, [D586](d586-kebab-case-tags-and-api-mirrors-service.md)) and the endpoint
  (the route's name). `LogContext`, `ContextFilter` and `JsonLinesFormatter` of `erp_logging` carry the four, and the
  service's `conf/logger.yaml` adds a JSON-lines file handler, written for collection, beside the coloured console
  and file.
- **No secret and no personal data**: the lines carry ids, never a value typed by a person, a token or a personal
  field ([D240](../security-and-compliance/d240-credential-vault.md) for the secrets, and the masking of D416).

## Decided by

The owner, on 9 December 2026, during phase P1, while T1.49 was in its review, in these words: "Add a comprehensive
set of logs (INFO, ERROR, WARNING, DEBUG) throughout the project (except in the models). I want one info log at the
beginning of each API endpoint, each service entry and each repository method. I want one log info in the match/case
patterns for all cases. The aim is to ensure a good traceability/observability across microservices when the
observability will be ready. The aim is also to have metrics by feature/endpoints." A new ticket applies it:
[T1.50](../../00-vision/roadmap/phases/02-p1-devops-agents.md#t1-50).

## Consequences

- **Refines [D576](d576-repository-layout-after-mega-trends.md)'s logging rule**, which T1.45 enforces: its three
  tests of `tests/conventions/logs/` stay.
- **Three new tests of `tests/conventions/logs/`** fail, each on a fixture of its breach, and pass on the repository:
  an endpoint, a public service method or a public repository method whose first statement after its docstring is not
  an `INFO` log; a `case` block with no `INFO` log; a service's `conf/logger.yaml` without the JSON-lines handler and
  the context filter.
- **`erp_logging` gains the feature and the endpoint** in `LogContext`, `ContextFilter` and the `FIELDS` of
  `JsonLinesFormatter`, and a request-context middleware that each service mounts.
- **Metrics by feature and endpoint come from these lines** until the Prometheus metrics of D416 exist: the JSON lines
  carry `service`, `feature`, `endpoint`, `request` and `level`, which Loki counts by label. The Prometheus counters
  and the OpenTelemetry spans are the observability capability's work, and reuse the same request id.
- **`AGENT.md`'s Logging and [the conventions page](../../../technical/architecture/conventions.md) are updated by
  T1.50**, not with this decision: on 9 December 2026, T1.49 is changing both in the main checkout.
- **T1.29, T1.30 and T1.31 wait for T1.50**, so that their new endpoints, services and repositories follow the rule
  from the start.
- Rules out: an endpoint, a service entry or a repository method that starts its work before it logs, a `case` that
  takes its branch silently, a log line without the request's context in a service, and a log in a Pydantic model.
- **Assumptions**, the most conservative option where the owner did not say (TKT-8):
  - "Each service entry" means each public method of a `<Entity>Service` (a name without a leading underscore), and
    "each repository method" each public method of a `<Entity>Repository`. A `@property`, an abstract method and the
    constructor are left out: they do no work to trace.
  - The `match` rule covers the product code: `backend/` (but `erp_models`), `plugins/` and `sdk/`. The harness
    (`.claude/`, `.github/scripts/`) is no micro-service and keeps the T1.45 rule; the owner can extend it.
  - The A2A and MCP endpoints, out of the response-model rule of [D587](d587-endpoints-return-pydantic-models.md),
    are in this one: they are entry points too, and their first statement is an `INFO` log.
  - Code that runs for every event and is marked so (`- Runs for every event: ...`) keeps its exemption: a `case`
    there logs at `DEBUG`.

## Related

- [D576 Repository layout after the mega-trends](d576-repository-layout-after-mega-trends.md): the logging rule that
  D589 refines.
- [D416 Observability design](d416-observability-design.md): the stack these lines feed.
- [D586 Kebab-case router tags, and `api/v1/` mirrors `service/`](d586-kebab-case-tags-and-api-mirrors-service.md):
  the tags that name the features.
- [D587 Every endpoint returns a Pydantic model](d587-endpoints-return-pydantic-models.md): the ticket before.
- [P1 DevOps agents](../../00-vision/roadmap/phases/02-p1-devops-agents.md), epic E1.10

---

⬅️ [D588 `erp_models` is grouped by domain and entity, as the service layer, with one model per entity](d588-erp-models-grouped-by-entity.md) · ⬆️ [Up](README.md)
