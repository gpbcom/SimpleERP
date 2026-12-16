<p align="center">
  <h1 align="center">🪵 erp_logging</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/http-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="colorlog" src="https://img.shields.io/badge/console-colorlog-2E8B57">
  <img alt="YAML" src="https://img.shields.io/badge/config-YAML-CB171E?logo=yaml&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_logging</b> is the <b>logging library</b> every SimpleERP back-end service shares. It configures the logs once,
  at start-up, from the service's <b>conf/logger.yaml</b>, and tags every line with the <b>service</b>, the
  <b>company</b>, the <b>request</b>, the <b>feature</b> and the <b>endpoint</b> it belongs to. A person reads the
  coloured console and file, and a collector reads the <b>JSON lines</b>.
</p>

> [!NOTE]
> **Status:** built by [T0.06](../../../docs/tickets/T0.06/TICKET.md) and used today by the platform service
> ([T0.14](../../../docs/tickets/T0.14/TICKET.md)), which calls `LoggingSetup` in its application factory. The
> `RequestContextMiddleware` binds the context of each HTTP request, and a service mounts it on its FastAPI application
> (see [Usage](#-usage)). The collection stack (Loki, Prometheus, Tempo, Grafana) is not built yet: this library only
> writes the lines it will collect.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

`erp_logging` sits in `backend/shared/`, the service kit of the layout fixed by
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It holds no business rules
([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). It imports no service and no other library of the
kit. Each service imports it, calls `LoggingSetup` once when it starts, mounts `RequestContextMiddleware` on its FastAPI
application, and then logs with the standard `logging` module.

| Delivers | Specification |
| --- | --- |
| One logging set-up for every service: coloured console, coloured rotating file, JSON lines | [D416](../../../docs/specs/06-decisions/technical/d416-observability-design.md), [Observability](../../../docs/technical/operations/observability.md) |
| Every line tagged with the service, the company, the request, the feature and the endpoint | [Observability requirement](../../../docs/specs/05-non-functional/observability.md), [D589](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md) |
| Feature tags in kebab case, as the routes of `api/v1/` carry them | [D586](../../../docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) |
| Company and request identifiers typed, never plain text | [D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md) |
| Logs that never carry a secret | [D240](../../../docs/specs/06-decisions/security-and-compliance/d240-credential-vault.md) |

## 💼 Business logic

- **One line, one owner.** Whoever reads a line can tell which service wrote it, for which company, in which request,
  and which feature and endpoint of that service handled it. An operator hosting many companies
  ([D1](../../../docs/specs/06-decisions/foundations/d01-runs-for-a-company-or-a-provider.md)) filters one company's
  lines out of a shared stream without opening any data.
- **Every entry is traced.** The request middleware binds the context of each HTTP request before the application runs,
  so every line written while it is served carries the same request ([D589](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)).
- **Opaque company id.** The company is written as the identifier it is given, never a name or a number a person could
  read as personal data ([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
- **No secret in a log.** The JSON formatter writes only a fixed list of keys, so an extra field of a record, such as a
  `_key` entry, never leaks ([D240](../../../docs/specs/06-decisions/security-and-compliance/d240-credential-vault.md)).
  A refused header value is never logged, and a failed request is logged by the type of its error only.
- **No record is lost to the tagging.** The filter always lets a record through. A value that is not bound shows `-`.
- **Same set-up everywhere.** A service never writes outside its own `logs/` folder, and keeps a rotating file of 10 MiB
  and five backups, so a log never fills a disk unnoticed.

## ⚙️ How it works

```mermaid
flowchart LR
    yaml[conf/logger.yaml] --> setup[LoggingSetup.configure]
    setup --> dict[dictConfig]
    dict --> filter[ContextFilter]
    http[HTTP request] --> middleware[RequestContextMiddleware]
    middleware --> ctx[LogContext: company, request, feature, endpoint]
    ctx --> filter
    filter --> console[Coloured console]
    filter --> file[Coloured file simpleerp.log]
    filter --> json[JsonLinesFormatter simpleerp.jsonl]
```

The set-up runs once, when the service starts:

1. **Read the file.** [`LoggingSetup`](src/erp_logging/setup/logging_setup.py) reads the YAML with `yaml.safe_load`. A
   file that cannot be read, or that is not a mapping, raises
   [`SELoggingConfigUnreadableError`](../../models/src/erp_models/exceptions/errors/configuration/logging_setup_errors.py).
2. **Inject the service.** It writes the service name into the `context` filter, so one reference file serves every
   service. A file with no `context` filter raises
   [`SELoggingConfigInvalidError`](../../models/src/erp_models/exceptions/errors/configuration/logging_setup_errors.py).
3. **Move the files.** Every handler file is moved into the `logs_dir` folder, which is created, so a service never
   writes elsewhere.
4. **Apply it.** `dictConfig` installs the three handlers of the reference file on the root logger at `DEBUG`. A refusal
   is reported as `SELoggingConfigInvalidError`, with its cause kept.

Then, for each request of the service:

5. **Accept the request id.** [`RequestContextMiddleware`](src/erp_logging/middlewares/context.py) is a pure ASGI
   class, so the context is bound in the task that runs the route. It reads the `X-Request-ID` header. A value that
   matches the whole pattern `[A-Za-z0-9][A-Za-z0-9._:-]{0,127}` is kept; an absent or refused value is replaced by a new
   random id (`uuid4().hex`).
6. **Accept the company.** It reads the company header named at construction (`company_header`), under the same pattern.
   An absent, blank or refused value binds no company, and the line shows `-`.
7. **Find the feature and the endpoint.** Before the application runs, it walks the routes of the scope's application,
   into the included routers, to the first route that fully matches. The feature is the first tag of that route, and the
   endpoint is its name. A **mounted application** is matched as a `Mount`: it has no feature, and its endpoint is its
   path without the first slash.
8. **Bind and serve.** [`LogContext`](src/erp_logging/context/log_context.py) keeps the company, the request, the feature
   and the endpoint in `contextvars`, so each asyncio task and each thread reads its own values, and a value bound in a
   child task never leaks to its caller. The application receives the request id as its `X-Request-ID` header, and the
   response carries the same header back.
9. **Restore.** Whatever the outcome, the previous values are bound again. A failure is logged at `ERROR` by its type,
   and raised again.
10. **Tag each record.** [`ContextFilter`](src/erp_logging/filters/context_filter.py) is attached to the handlers, so
    every propagated record is tagged, those of third-party libraries included. It sets five tags: `service`,
    `company`, `request`, `feature` and `endpoint`, reading the last four from `LogContext`.
11. **Write the line.** The console and file use `colorlog`, with colour forced in the file (read it with `less -R`).
    [`JsonLinesFormatter`](src/erp_logging/formatters/json_lines_formatter.py) writes one JSON object per line, with the
    keys `time` (UTC, milliseconds), `level`, `logger`, `message`, `service`, `company`, `request`, `feature` and
    `endpoint`, plus `exception` when there is one.

### Levels

The services and libraries that log follow one scale, set by [AGENT.md](../../../AGENT.md#logging), so that a level
means the same thing everywhere:

| Level | For |
| --- | --- |
| `DEBUG` | Decisions and small steps |
| `INFO` | What was actually done |
| `WARNING` | A degraded result the code recovers from |
| `ERROR` | A failure, logged just before it is raised |

Every method logs at each level that applies to it. The exempt kinds stay silent, because they have nothing to report:
one-line getters and predicates, data holders, and code that runs for every event, whose outcome is logged one level
up. The `models` layer never logs; it raises. Logs use lazy arguments, never an f-string, and never carry a secret or
a typed value.

### The three handlers of the reference

[`conf/logger.yaml`](conf/logger.yaml) defines three handlers, each filtered by `context`:

| Handler | Class | Formatter | Output |
| --- | --- | --- | --- |
| `console` | `logging.StreamHandler` | `console`, coloured | Standard output |
| `file` | `logging.handlers.RotatingFileHandler` | `file`, coloured with colour forced | `logs/simpleerp.log`, 10 MiB, five backups |
| `json` | `logging.handlers.RotatingFileHandler` | `json`, `JsonLinesFormatter` | `logs/simpleerp.jsonl`, 10 MiB, five backups |

The root logger writes to all three at `DEBUG`, and `asyncio` is held at `WARNING`.

## 🕸️ Code graph

![graphify graph of backend/shared/logging](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `LogContext`,
`RequestContextMiddleware`, the `file` and `console` handlers of the YAML, and `LoggingSetup`. The [graph report](.graphify/GRAPH_REPORT.md)
lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/logging
```

## 📁 Structure

```text
backend/shared/logging/
├── pyproject.toml                    # The uv package erp-logging (colorlog, erp-models, fastapi, pyyaml)
├── conf/
│   └── logger.yaml                   # The reference configuration every service copies
├── src/erp_logging/
│   ├── setup/                        # LoggingSetup: reads, adapts and applies the YAML
│   ├── context/                      # LogContext: company, request, feature and endpoint in contextvars
│   ├── filters/                      # ContextFilter: tags each record with the five tags
│   ├── formatters/                   # JsonLinesFormatter: one JSON object per line
│   ├── error_handlers/               # context.py: answers the errors of the request context
│   └── middlewares/                  # context.py: RequestContextMiddleware binds the context of each HTTP request
└── tests/                            # Mirrors src/erp_logging/
```

Its `SELoggingSetupError` family moved to `erp_models.exceptions.errors.configuration` (`logging_setup_errors.py`).

## 🚀 Usage

Each service keeps its own `conf/logger.yaml`, copied from the reference of this library, and configures logging when
it starts. Its application factory does it, as [AGENT.md](../../../AGENT.md) describes, and then mounts the request
middleware, with the name of its company header:

```python
from pathlib import Path

from fastapi import FastAPI
from erp_logging.middlewares.context import RequestContextMiddleware
from erp_logging.setup.logging_setup import LoggingSetup

LoggingSetup(Path("conf/logger.yaml"), "customers", Path("logs")).configure()
application = FastAPI()
application.add_middleware(RequestContextMiddleware, company_header="X-Company-Id")
```

The middleware is added once, to the root application, so that every route of it, its included routers and its mounts
are bound. The company header is optional: a request without it logs `-` as its company.

| Output | Where | For |
| --- | --- | --- |
| Console | standard output | a person, in a terminal or a container |
| Coloured file | `logs/simpleerp.log`, 10 MiB, 5 backups | a person, with `tail -f` or `less -R` |
| JSON lines | `logs/simpleerp.jsonl`, 10 MiB, 5 backups | a collector, and any tool that parses logs |

## ✅ Testing

```bash
uv run --package erp-logging pytest backend/shared/logging/tests -n 2
```

## 📖 Related documentation

- [D416 Observability design](../../../docs/specs/06-decisions/technical/d416-observability-design.md) and
  [Observability](../../../docs/technical/operations/observability.md), the design and the operating view.
- [Observability requirement](../../../docs/specs/05-non-functional/observability.md), the tags every signal carries.
- [D589 Logs trace every entry and case](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)
  and [D591 Identifiers are typed](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md),
  the rules the tags follow.
- [Configuration](../../../docs/technical/architecture/configuration.md), where `conf/logger.yaml` is described.
- [T0.06 ticket](../../../docs/tickets/T0.06/TICKET.md), which built this library with [`config`](../config/README.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
