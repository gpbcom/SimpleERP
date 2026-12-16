# Observability

Logs, metrics and dashboards (Loki, Prometheus, Grafana), alerts. Only the logging library is built; the rest is not yet.

## Today

The logging library `backend/shared/logging` (package `erp_logging`, [pyproject](../../../backend/shared/logging/pyproject.toml))
writes every log line in three places, configured by the reference
[`logger.yaml`](../../../backend/shared/logging/conf/logger.yaml) and applied by `erp_logging.setup.logging_setup.LoggingSetup`:

- a coloured console;
- a coloured rotating file, `logs/simpleerp.log`;
- `logs/simpleerp.jsonl`, written by `JsonLinesFormatter` as one JSON object per line with the time, the level, the
  logger, the message and the three tags.

Each line carries five tags: `service`, `company` (an opaque id), `request`, `feature` (the route's kebab-case tag) and
`endpoint` (the route's name), as [D416](../../specs/06-decisions/technical/d416-observability-design.md) and
[D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md) require. The company, the request,
the feature and the endpoint come from `LogContext`, bound for each HTTP request by a request-context middleware.

- **`erp_logging`** provides `RequestContextMiddleware`, which reads or makes the request id (`X-Request-ID`), binds the
  four tags, and is the outermost middleware of a service, after the company one. It forwards the request id on every
  call a service makes to the metering server.
- **`devops`** mounts its own `RequestContextMiddleware` in `erp_devops/api/middlewares/context.py`, with its own
  `LogContext`. The closed service links no AGPL library but `erp_models`
  ([D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)), so it cannot import `erp_logging`.
- **`platform`** mounts the `erp_logging` middleware, with `logs/platform.jsonl`.

Each service writes one JSON-lines file, one object per line, for a collector, as its `conf/logger.yaml` sets: the
reference file `logs/simpleerp.jsonl` of `erp_logging`, `logs/devops.jsonl` for `devops` and `logs/platform.jsonl` for
`platform`. The collector counts the lines by `feature` and `endpoint`, which gives the calls per feature and per
endpoint. Every endpoint, service entry, repository entry and `case` logs at `INFO`
([D589](../../specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)).

```mermaid
flowchart LR
    Request[HTTP request] --> Middleware[Request-context middleware: request id, company, feature, endpoint]
    Middleware --> Code[Log call in a service]
    Code --> Context[LogContext: service, company, request, feature, endpoint]
    Context --> Console[Coloured console]
    Context --> File[logs/service.log]
    Context --> Json[logs/service.jsonl, one object per line]
    Json --> Collector[Collector counts calls by feature and endpoint]
```

## Target design (specified in GH-2, not built yet)

**Signals (D416).** Logs to Loki, metrics to Prometheus, traces through OpenTelemetry to Tempo, dashboards and alerts in
Grafana; every signal tagged with the service, the company (as an opaque id) and the request; personal data and secrets
masked at collection; the same stack, smaller, on the laptop profile.

**What customers see.** A public status page for the hosted edition; each company sees its own service health, usage and
incidents in the app; IT providers see their clients'; raw logs stay with operators and the hosted support assistant
(F20).

**Service levels.** Service level objectives per user journey (sign-in, invoicing, till, assistant) with error budgets;
alerts on symptoms users feel, routed to on-call ([DevOps](devops.md)); the hosted edition's target is 99.5 %
available each month, planned maintenance left out
([Availability](../../specs/05-non-functional/availability.md), D599).

**AI.** Each AI call is traced with its model, prompt template version, tools used, tokens, cost, latency and outcome
(inputs masked), linked to the user's request; quality scores from evaluations and user ratings sit on the same
dashboards.

Decided in [D416](../../specs/06-decisions/technical/d416-observability-design.md).

Last reviewed: 2026-12-10 (T1.50, GH-2)
