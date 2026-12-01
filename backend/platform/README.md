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
> OpenAPI document and the contract check). It holds no business feature yet: the platform core (companies,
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
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and the
[back-end architecture](../../docs/technical/architecture/backend.md). Its package is `erp_platform`, not
`platform`, which would shadow the standard-library module.

**Layout revised ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** T1.37 has moved this service to `backend/platform/`, as D576 decides. T1.41 groups its enums in one `enums.py` per model folder and its exceptions in grouped files under `exceptions/`. T1.42 has moved its models into [`erp_models`](../models/README.md) by kind, so the service has no `models/` layer any more and keeps `api/`, `service/` and `storage/`. T1.43 is still to come: it makes its `service/` and `storage/` three services and two repositories on `BaseService` and `BaseRepository`, and it updates this README and its graph.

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
- **A client written today still works tomorrow.** The committed `openapi.json` must equal the one the application
  generates, and a field removed from the baseline is a breaking change that fails CI. A field added passes
  ([REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).

### Errors

| Code | Status | Raised when |
| --- | --- | --- |
| `PLATFORM-ROUTE-01` | 404 | No route matches the path |
| `PLATFORM-METHOD-01` | 405 | The route exists, but not for this method |
| `PLATFORM-REQUEST-01` | 422 | The request is not valid |
| `PLATFORM-INTERNAL-01` | 500 | An unexpected failure, reported without its cause |

The codes and their message keys are in [`conf/catalogs/error_codes.yaml`](conf/catalogs/error_codes.yaml).

## ⚙️ How it works

```mermaid
flowchart TD
    uvicorn[uvicorn --factory] --> AF[AppFactory.create]
    AF -->|reads| CONF[conf/app.yaml and logger.yaml]
    AF -->|validates into| PC[PlatformConfig, erp_models]
    AF --> AB[AppFactory.build]
    AB --> HR[api/v1/health.py, GET /v1/health]
    AB --> PH[ProblemHandler]
    AB --> MW[CompanyContextMiddleware, from erp_context]
    HR -->|Depends get_health_service| HS[HealthService]
    PH --> PS[ProblemService]
    PS --> ERP[ErrorCodeRepository]
    ERP --> YAML[(error_codes.yaml)]
    CS[ContractService] --> CC[ContractComparator]
    CS --> OR[OpenApiDocumentRepository]
    OR --> JSON[(openapi.json)]
    HS -.->|returns| HSM[HealthStatus, erp_models]
    PS -.->|returns| PDM[ProblemDetails, erp_models]
    CS -.->|returns| CRM[ContractReport, erp_models]
```

Each layer calls only the one below it: `api` calls `service`, and `service` calls `storage`. The models they pass
are not in this service: they are the shared contracts of [`erp_models`](../models/README.md), which `api`, `service`
and `storage` all import. `api` never imports `storage`.

1. **Start.** uvicorn calls [`AppFactory.create`](src/erp_platform/api/app_factory.py), which sets up the logs, reads
   `conf/app.yaml` with the environment overrides, validates it into a
   [`PlatformConfig`](../models/src/erp_models/configuration/platform_config.py) of `erp_models` and hands it to `build`.
   An invalid configuration raises its own exception before the application exists, so uvicorn exits without serving.
2. **Build.** [`AppFactory.build`](src/erp_platform/api/app_factory.py) creates the `FastAPI` application, stores
   the health service and the logger on `app.state`, includes the routers of [`api/v1/`](src/erp_platform/api/v1/),
   registers the problem handlers and adds the company-context middleware with the configured public paths.
3. **Health.** The router of [`api/v1/health.py`](src/erp_platform/api/v1/health.py), with its own `/v1/health`
   prefix and its `Health` tag, serves `GET /v1/health`. Its endpoint gets the service from the `get_health_service`
   provider of [`api/dependencies.py`](src/erp_platform/api/dependencies.py), which reads it from `app.state`, and is
   answered by [`HealthService`](src/erp_platform/service/health/health_service.py) with a
   [`HealthStatus`](../models/src/erp_models/schema/responses/health/health_status.py) of `{"status": "ok"}`.
4. **Errors.** [`ProblemHandler`](src/erp_platform/api/exception_handlers/problem_handler.py), registered once by the
   factory, turns an unknown path, a wrong method, an invalid request or any other failure into a
   [`ProblemDetails`](../models/src/erp_models/schema/responses/problems/problem_details.py) built by
   [`ProblemService`](src/erp_platform/service/problems/problem_service.py) from a code. The code is looked up in the
   catalogue read by [`ErrorCodeRepository`](src/erp_platform/storage/catalogs/error_code_repository.py), and an unknown
   code raises `SEProblemUnknownCodeError`.
5. **Contract.** [`ContractService.check`](src/erp_platform/service/contracts/contract_service.py) reads the committed
   document through
   [`OpenApiDocumentRepository`](src/erp_platform/storage/contracts/open_api_document_repository.py), says it is stale
   when it differs from the live one by JSON equality, and, given a baseline, asks
   [`ContractComparator`](src/erp_platform/service/contracts/contract_comparator.py) for the breaking changes. It
   returns a [`ContractReport`](../models/src/erp_models/outputs/contracts/contract_report.py) of
   [`ContractChange`](../models/src/erp_models/outputs/contracts/contract_change.py) entries.
6. **Committed document.** There is no `export` in the service. The script
   [`.github/scripts/api/export_openapi.py`](../../.github/scripts/api/export_openapi.py) writes
   [`openapi.json`](openapi.json) from `app.openapi()`, and the tests of `tests/contracts/` fail when it is stale.

## 🕸️ Code graph

![graphify graph of backend/platform](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `ContractComparator`, `ProblemHandler`, `HealthService`, `ProblemService`, `file`, `AppFactory`, `get_health` and `ErrorCodeRepository`. Its main communities are the contract check, the problem handling, the application factory with the health router and its providers, and the error catalogue. The
[graph report](.graphify/GRAPH_REPORT.md) lists every community.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/platform
```

## 📁 Structure

```text
backend/platform/
├── Dockerfile                    # Multi-stage image, built from the repository root
├── pyproject.toml                # The uv package platform (module erp_platform)
├── openapi.json                  # The committed OpenAPI document, written by export_openapi.py
├── conf/
│   ├── app.yaml                  # Every default of the configuration
│   ├── logger.yaml               # Coloured console and rotating file in logs/
│   └── catalogs/error_codes.yaml # The error-code catalogue
├── src/erp_platform/
│   ├── api/                      # app_factory.py, dependencies.py, exception_handlers/ (ProblemHandler), v1/health.py
│   ├── service/                  # health/, problems/ and contracts/ (HealthService, ProblemService, ContractService)
│   │   ├── problems/exceptions/  # problem_errors.py, the SEProblem* error family
│   ├── storage/                  # catalogs/ (ErrorCodeRepository) and contracts/ (OpenApiDocumentRepository)
│   │   ├── catalogs/exceptions/  # error_code_storage_errors.py, the SEStorage* error family
└── tests/                        # Mirrors src/erp_platform/, plus conf, contracts and image
```

The models of the service are in [`erp_models`](../models/README.md), not here: `PlatformConfig` in
`configuration/`, `HealthStatus` and `HealthState` in `schema/responses/health/`, `ProblemDetails` in
`schema/responses/problems/`, and `ContractChange`, `ContractReport` and `ContractChangeKind` in `outputs/contracts/`.

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) holds every default of the service:

| Key | Default | Holds |
| --- | --- | --- |
| `public_paths` | `/v1/health` | The paths that need no company |
| `error_codes_path` | `conf/catalogs/error_codes.yaml` | The catalogue of error codes |

Each key can be overridden by an environment variable with the prefix `ERP`, read through the configuration library
of [`backend/shared/config`](../shared/config/README.md). [`conf/logger.yaml`](conf/logger.yaml) configures the
coloured console and the rotating file in `logs/`.

The address and the port are not configuration. They are uvicorn's options (`--host`, `--port`), so the same image runs
anywhere. See [configuration](../../docs/technical/architecture/configuration.md).

## 🚀 Usage

From `backend/platform/`, uvicorn serves the application factory:

```bash
cd backend/platform
uv run --package platform uvicorn --factory erp_platform.api.app_factory:AppFactory.create --port 8000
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

- [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) and
  [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md).
- [Backend](../../docs/technical/architecture/backend.md) and
  [Configuration](../../docs/technical/architecture/configuration.md) design pages.
- [REQ-T05-01](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md),
  [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) and
  [REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
