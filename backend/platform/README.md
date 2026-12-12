<p align="center">
  <h1 align="center">🏛️ Platform service</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  The <b>platform service</b> is the first <b>back-end service</b> of SimpleERP and the <b>skeleton</b> the next
  services copy: the same layers, the same configuration files, the same <b>problem+json</b> errors, the same image
  and the same <b>OpenAPI contract check</b>. It answers <code>GET /v1/health</code> and a company is required for
  every other request.
</p>

> [!NOTE]
> **Status:** built by T0.14 (the skeleton, its health check, its error format and its image) and T0.18 (the committed
> OpenAPI document and the contract check). T1.43 has made its `service/` and `storage/` three services and two
> repositories on `BaseService` and `BaseRepository`. It holds no business feature yet: the platform core (companies,
> identity, audit, configuration, modules) comes in phase P2 ([roadmap](../../docs/specs/00-vision/roadmap/phases/README.md)).
> The typed client, the Compose profiles, the Helm chart and the Bruno collection are built by their own tickets
> (T0.19 to T0.24), outside this folder.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🔧 Configuration](#-configuration)
- [🚀 Usage](#-usage)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The service is a regular FastAPI application, built by its application factory and served by uvicorn, with no command
line ([D406](../../docs/specs/06-decisions/technical/d406-back-end.md)). It follows the layout of
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md), its revision
[D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), and the
[back-end architecture](../../docs/technical/architecture/backend.md). Its package is `erp_platform`, not `platform`,
which would shadow the standard-library module.

Its `service/` layer holds three services, one per entity, on [`BaseService`](../shared/entities/README.md):
[`ContractService`](src/erp_platform/service/contract/contract.py), which checks the OpenAPI contract,
[`HealthService`](src/erp_platform/service/health/health.py), which answers the health check, and
[`ProblemService`](src/erp_platform/service/problem/problem.py), which builds the problem bodies. Its `storage/`
layer holds two repositories on `BaseRepository`: [`ContractRepository`](src/erp_platform/storage/contract/contract.py)
reads the committed OpenAPI document as an `OpenApiDocument`, and [`ProblemRepository`](src/erp_platform/storage/problem/problem.py)
reads the error-code catalogue. Each of them answers only the operations it supports, and any other is refused as an
unsupported operation.

It imports [`erp_models`](../models/README.md), where its configuration, its health and problem responses, and its contract outputs are defined, and four libraries of [`backend/shared/`](../shared/README.md):
[`config`](../shared/config/README.md), [`context`](../shared/context/README.md),
[`lifecycle`](../shared/lifecycle/README.md) and [`logging`](../shared/logging/README.md) (see its
[`pyproject.toml`](pyproject.toml)). No other service imports it.

| Delivers | Specification |
| --- | --- |
| A regular FastAPI application with an application factory | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| A REST API under `/v1`, documented by a committed OpenAPI document | [REQ-T05-01](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md) |
| Every error as problem+json with a code | [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| Messages that follow the error standard | [D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md) |
| A company on every request but the public paths | [REQ-T01-02](../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md) |
| A contract test that fails on a removed field and passes on an added one | [REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md) |

The tickets that built it are [T0.14](../../docs/tickets/T0.14/TICKET.md) and
[T0.18](../../docs/tickets/T0.18/TICKET.md), each with its `EXPLAIN.md` beside it.

## 💼 Business logic

- **No request without a company.** The company-context middleware of `erp_context` refuses a request that names no
  company, so a service built on this skeleton cannot answer anyone without knowing whose data is concerned. Only the
  paths of `public_paths` are open, and today that is `/v1/health`
  ([REQ-T01-02](../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)).
- **A failure never leaks.** Every error is `application/problem+json` with `title`, `status`, `detail` and `code`.
  The body and the logs never hold a secret, because an unexpected failure is reported by its type name only
  ([REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)).
- **Each code explains itself.** A person gets a title, a reason and an action for each code, taken from the
  catalogue of error codes ([D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
- **An operation not supported is refused, never guessed.** An entity exposes only the operations it supports. Any
  other is answered 405 in problem+json, with the code `OPERATION-NOT-SUPPORTED-01`
  ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- **A client written today still works tomorrow.** The committed `openapi.json` must equal the one the application
  generates, and a field removed from the baseline is a breaking change that fails CI. A field added passes
  ([REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).

### Errors

| Code | Status | Raised when |
| --- | --- | --- |
| `PLATFORM-ROUTE-01` | 404 | No route matches the path |
| `PLATFORM-METHOD-01` | 405 | The route exists, but not for this method |
| `OPERATION-NOT-SUPPORTED-01` | 405 | An entity is asked for an operation it does not support |
| `PLATFORM-REQUEST-01` | 422 | The request is not valid |
| `PLATFORM-INTERNAL-01` | 500 | An unexpected failure, reported without its cause |

The codes and their message keys are in [`conf/catalogs/error-codes.yaml`](conf/catalogs/error-codes.yaml).

## ⚙️ How it works

```mermaid
flowchart TD
    client[Client request] --> RCM[RequestContextMiddleware, erp_logging, outermost]
    RCM -->|binds request id, company, feature, endpoint| CCM[CompanyContextMiddleware, erp_context]
    CCM -->|refuses a request without a company| PB[ProblemBuilder, problem+json]
    CCM --> R[FastAPI router, api/v1/]
    R --> HR[api/v1/health/health.py, GET /v1/health]
    HR -->|Depends get_health_service| HS[HealthService]
    HS -.->|returns| HSM[HealthStatus, erp_models]
    uvicorn[uvicorn --factory] --> AF[AppFactory.create]
    AF -->|reads| CONF[conf/app.yaml and logger.yaml]
    AF -->|validates into| PC[PlatformConfig, erp_models]
    AF --> AB[AppFactory.build]
    AB --> PH[ProblemHandler]
    AB --> OH[OperationNotSupportedHandler, erp_context]
    PH -->|built with app.state.problem_service| PS[ProblemService]
    PS --> PR[ProblemRepository]
    PR --> YAML[(error-codes.yaml)]
    CS[ContractService] --> CR[ContractRepository]
    CR --> JSON[(openapi.json)]
    PS -.->|returns| PDM[ProblemDetails, erp_models]
    CS -.->|returns| CRM[ContractReport, erp_models]
```

Each layer calls only the one below it: `api` calls `service`, and `service` calls `storage`. The models they pass
are not in this service: they are the shared contracts of [`erp_models`](../models/README.md), which `api`, `service`
and `storage` all import. `api` never imports `storage`.

1. **Start.** uvicorn calls [`AppFactory.create`](src/erp_platform/api/app.py), which sets up the logs, reads
   `conf/app.yaml` with the environment overrides, validates it into a
   [`PlatformConfig`](../models/src/erp_models/configuration/platform/platform.py) of `erp_models` and hands it to `build`.
   An invalid configuration raises its own exception before the application exists, so uvicorn exits without serving.
2. **Build.** [`AppFactory.build`](src/erp_platform/api/app.py) creates the `FastAPI` application, builds the
   three services and stores them on `app.state`, includes the router of [`api/v1/`](src/erp_platform/api/v1/),
   registers the problem handler and the 405 handler of an unsupported operation, then adds the company-context
   middleware and, last, the request-context middleware, so that it is the outermost.
3. **Request context.** [`RequestContextMiddleware`](../shared/logging/src/erp_logging/middlewares/request_context.py)
   of `erp_logging` reads the `X-Request-ID` header of the request, or makes a new id when the header is missing or
   not accepted. It binds that one id, with the company, the feature and the endpoint, to every log record of the
   request ([D589](../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)). The same id is
   passed inwards, so the company middleware and the endpoint see the one request id, and it is written back as the
   `X-Request-ID` header of the response.
4. **Company.** The [`CompanyContextMiddleware`](../shared/context/src/erp_context/api/company_context/company_context.py)
   of `erp_context` refuses a request that names no company, except on the paths of `public_paths`, and binds the
   company for the endpoint. Its refusal is answered in problem+json by the `ProblemBuilder`.
5. **Providers.** [`api/dependencies.py`](src/erp_platform/api/dependencies.py) holds the `get_<x>` providers that
   read the services and the logger from `app.state`: `get_health_service`, `get_problem_service`,
   `get_contract_service` and `get_logger`. Only the endpoint of `api/v1/health/health.py` uses them, `get_health_service` and `get_logger` through `Depends`. No handler uses a provider, and nothing calls `get_problem_service` or `get_contract_service` yet.
6. **Health.** The router of [`api/v1/health/health.py`](src/erp_platform/api/v1/health/health.py), with its own `/v1/health`
   prefix and its kebab-case `health` tag, serves `GET /v1/health`. It mirrors
   [`service/health/health.py`](src/erp_platform/service/health/health.py), as
   [D586](../../docs/specs/06-decisions/technical/d586-kebab-case-tags-and-api-mirrors-service.md) requires. Its endpoint logs
   `Start GET /v1/health.` at `INFO` (line 37), calls `get(None)` on the
   [`HealthService`](src/erp_platform/service/health/health.py), which answers a
   [`HealthStatus`](../models/src/erp_models/schema/responses/platform/health/status.py) of `{"status": "ok"}`, and logs
   the answer at `INFO` (line 42).
7. **Errors.** [`ProblemHandler`](src/erp_platform/api/exception_handlers/problem.py), registered once by the
   factory, turns an unknown path, a wrong method, an invalid request or any other failure into a
   [`ProblemDetails`](../models/src/erp_models/schema/problem/details.py), built by `problem` on the
   [`ProblemService`](src/erp_platform/service/problem/problem.py) from a code. The code is looked up in the
   catalogue read by the [`ProblemRepository`](src/erp_platform/storage/problem/problem.py), and an unknown
   code raises `SEProblemUnknownCodeError`.
8. **Unsupported operations.** When an entity is asked for an operation it does not support, `SEOperationNotSupportedError`
   is raised, and the factory has registered the `OperationNotSupportedHandler` of `erp_context` for it. That handler
   answers 405 in problem+json with the `OPERATION-NOT-SUPPORTED-01` entry of
   [`error-codes.yaml`](conf/catalogs/error-codes.yaml).
9. **Contract.** [`ContractService.check`](src/erp_platform/service/contract/contract.py) takes the live document as an
   [`OpenApiDocument`](../models/src/erp_models/outputs/contract/document.py), a `RootModel` of `erp_models` (D590, so no
   JSON dictionary crosses the signature), reads the committed document through the
   [`ContractRepository`](src/erp_platform/storage/contract/contract.py), says it is
   stale when it differs from the live one by JSON equality, and, given a baseline, compares the two with its private
   comparison methods (operations, parameters, schemas and properties) to find the breaking changes. It returns a
   [`ContractReport`](../models/src/erp_models/outputs/contract/report.py) of
   [`ContractChange`](../models/src/erp_models/outputs/contract/change.py) entries.
10. **Committed document.** There is no `export` in the service. The script
    [`.github/scripts/api/export_openapi.py`](../../.github/scripts/api/export_openapi.py) writes
    [`openapi.json`](openapi.json) from `app.openapi()`, and the tests of `tests/contracts/` fail when it is stale.

### Logging

Every entry is logged at `INFO` ([D589](../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)):
each endpoint, service and repository method starts with a `Start ...` line, and each case of a `match` logs what it
decided. Each class takes its logger in its constructor, or falls back to `getLogger(__name__)`. Identifiers are typed
opaque ids, never plain text ([D591](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)),
so a log line shows the id, not a free-form string.

| Where | Line of the `Start` log | Level |
| --- | --- | --- |
| Endpoint [`get_health`](src/erp_platform/api/v1/health/health.py) | 37 | `INFO` |
| Service [`HealthService.get`](src/erp_platform/service/health/health.py) | 62 | `INFO` |
| Service [`ContractService.get`](src/erp_platform/service/contract/contract.py) | 288 | `INFO` |
| Service [`ProblemService.problem`](src/erp_platform/service/problem/problem.py) | 145 | `INFO` |
| Repository [`ContractRepository.read`](src/erp_platform/storage/contract/contract.py) | 88 | `INFO` |
| Repository [`ProblemRepository.read`](src/erp_platform/storage/problem/problem.py) | 84 | `INFO` |

Every log line carries the same tags, written by the `ContextFilter` of `erp_logging`: the `service` (`platform`), the
`company`, the `request` (the request id), the `feature` and the `endpoint`. A line outside a request shows the unset
value for the company, the request, the feature and the endpoint. The records go to three handlers, set by
[`conf/logger.yaml`](conf/logger.yaml):

| Handler | File | Format |
| --- | --- | --- |
| `console` | standard output | coloured, for a person at a terminal |
| `file` | `logs/platform.log` | coloured text, rotated at 10 MiB, 5 backups |
| `json` | `logs/platform.jsonl` | one JSON object per record, for a collector, rotated at 10 MiB, 5 backups |

The `logs/` folder is created in the working folder. A secret is never logged: an unexpected failure is reported by its
type name only.

## 🕸️ Code graph

![graphify graph of backend/platform](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `ContractService`,
`ProblemService`, `HealthService`, `ContractRepository`, `ProblemRepository`, `ProblemHandler`, `AppFactory` and
`get_health`. Its main communities are the contract check, the problem handling, the application factory with the
health router and its providers, and the error catalogue. The [graph report](.graphify/GRAPH_REPORT.md) lists every
community.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/platform
```

## 📁 Structure

```text
backend/platform/
├── Dockerfile                    # Multi-stage image, built from the repository root; it copies the pyproject.toml of the devops package and of common-storage-lib, the workspace members the lock checks
├── pyproject.toml                # The uv package platform (module erp_platform)
├── openapi.json                  # The committed OpenAPI document, written by export_openapi.py
├── .graphify/                    # The code graph (graph.svg) and its report, drawn by readmes.py
├── conf/
│   ├── app.yaml                  # Every default of the configuration
│   ├── logger.yaml               # Coloured console and rotating file in logs/
│   └── catalogs/error-codes.yaml # The error-code catalogue
├── logs/                         # Written at run time: platform.log and platform.jsonl, not committed
├── src/erp_platform/
│   ├── api/                      # The application, its providers and its handlers
│   │   ├── app.py               # AppFactory: create() and build() the FastAPI application
│   │   ├── dependencies.py       # The get_<x> providers read from app.state
│   │   ├── exception_handlers/   # problem.py: ProblemHandler, the problem+json answers
│   │   └── v1/health/health.py   # GET /v1/health, its router
│   ├── service/                  # One service per entity, on BaseService
│   │   ├── contract/             # ContractService: check, with its comparison as private methods
│   │   ├── health/               # HealthService: get(None) answers the health status
│   │   └── problem/              # ProblemService: problem, and its exceptions/ (problem_errors.py)
│   └── storage/                  # One repository per entity, on BaseRepository
│       ├── contract/             # ContractRepository: reads the committed OpenAPI document
│       └── problem/              # ProblemRepository: reads the error-code catalogue, and its exceptions/
└── tests/                        # Mirrors src/erp_platform/, plus conf, contracts and image
```

The models of the service are in [`erp_models`](../models/README.md), not here: `PlatformConfig` in
`configuration/platform/platform.py`, `HealthStatus` and `HealthState` in `schema/responses/platform/health/`, `ProblemDetails` in
`schema/problem/`, and `ContractChange`, `ContractReport` and `ContractChangeKind` in `outputs/contract/`.

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) holds every default of the service:

| Key | Default | Holds |
| --- | --- | --- |
| `public_paths` | `/v1/health` | The paths that need no company |
| `error_codes_path` | `conf/catalogs/error-codes.yaml` | The catalogue of error codes |

Each key can be overridden by an environment variable with the prefix `ERP`, read through the configuration library
of [`backend/shared/config`](../shared/config/README.md). [`conf/logger.yaml`](conf/logger.yaml) configures the
coloured console and the rotating file in `logs/`.

The address and the port are not configuration. They are uvicorn's options (`--host`, `--port`), so the same image runs
anywhere. See [configuration](../../docs/technical/architecture/configuration.md).

## 🚀 Usage

From `backend/platform/`, uvicorn serves the application factory:

```bash
cd backend/platform
uv run --package platform uvicorn --factory erp_platform.api.app:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The image is built from the repository root, because the shared `uv.lock` is there. It runs uvicorn on the factory,
listening on `0.0.0.0` inside the container, with a health check on `/v1/health` and no console script:

```bash
docker build -f backend/platform/Dockerfile -t simpleerp-platform .
docker run -p 8000:8000 simpleerp-platform
```

To write the committed OpenAPI document again after an API change, from the repository root, with the service folder
`backend/platform`:

```bash
uv run --package platform python .github/scripts/api/export_openapi.py backend/platform
```

## ✅ Testing

Run one folder at a time, from the repository root:

```bash
uv run --package platform pytest backend/platform/tests/<folder> -n 2
```

Run the whole service with `uv run --package platform pytest backend/platform/tests -n 2`.

The folders mirror the source (`api`, `service` and `storage`), plus `conf`, `contracts` and `image`. The
`contracts` folder checks that the application serves its document, that the committed one is not stale, and, when
`ERP_CONTRACT_BASELINE` names a base document, that nothing it holds was removed. The `image` folder builds the image
and calls the health check, and it is skipped where Docker is absent.

## 📖 Related documentation

- [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md),
  [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and
  [D576 Repository layout after mega trends](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md).
- [Backend](../../docs/technical/architecture/backend.md) and
  [Configuration](../../docs/technical/architecture/configuration.md) design pages.
- [REQ-T05-01](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md),
  [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) and
  [REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
