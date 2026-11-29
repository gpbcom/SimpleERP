<p align="center">
  <h1 align="center">🧱 backend/services</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>services</b> holds the <b>micro-services</b> of SimpleERP, one folder and <b>one image</b> each. Every service is
  a regular <b>FastAPI</b> application served by uvicorn, cut in four layers that call downwards only.
</p>

> [!NOTE]
> **Status:** two services exist. [`platform`](platform/README.md), built by T0.14 as the skeleton the others copy and
> extended by T0.18 with the OpenAPI contract check, and [`devops`](devops/README.md), the closed DevOps service of
> the hosted edition, staged here by T1.06 with its skeleton and request models, given its closed intake API by T1.08, and its triage of a request (severity, priority from reach and target times) by
> T1.11. Unlike `platform`, `devops` imports
> neither `erp_models` nor [`backend/shared/`](../shared/README.md): its code is closed
> ([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). The domain services (sales, purchasing and stock, accounting, HR,
> AI and the others) are added from phase P2 onwards, each by its own tickets
> ([roadmap](../../docs/specs/00-vision/roadmap/phases/README.md)).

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

A service is one deployable unit: its own `Dockerfile`, its own uv package, its own configuration and its own tests
([D405](../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md),
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md)). It imports
[`erp_models`](../models/README.md) and the libraries of [`backend/shared/`](../shared/README.md), never another
service.

**Layout revised ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** This folder is today's. T1.37 moves each service to `backend/<service>/`
and merges this README into [`backend/README.md`](../README.md). The tickets of epic E1.10 then give each service the
layers `api`, `service` and `storage` only: its models go into `erp_models` (except in the closed `devops`), its
enums into one `enums.py` per folder and its exceptions into one file per model, and its `service/` and `storage/`
hold one `<Entity>Service` and one `<Entity>Repository` per entity, on `BaseService` and `BaseRepository`.

| Service | Role | Built by |
| --- | --- | --- |
| [`platform`](platform/README.md) | The skeleton: health check, problem+json errors, company context, OpenAPI contract check | T0.14, T0.18 |
| [`devops`](devops/README.md) | The closed DevOps service of the hosted edition: request models, skeleton, the closed intake API and the triage of a request, imports neither `erp_models` nor `backend/shared/` | T1.06, T1.08, T1.11 |
| Domain services | Business areas of phases P2 to P8 | not built yet |

| Delivers | Specification |
| --- | --- |
| Every service a regular FastAPI application | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| A REST API versioned under `/v1`, described by OpenAPI | [REQ-T05-01](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md) |
| Errors in problem+json | [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |

## 💼 Business logic

- **One service per business domain.** A domain can be scaled, updated and restarted alone, and a fault in one does
  not stop the others ([D405](../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md)).
- **Services meet only through public contracts.** They call each other through their HTTP API and publish events
  through their outbox, so a plugin sees the same surface as a service ([AGENT.md](../../AGENT.md)).
- **Every request has a company.** The middleware refuses a request without one, except the public paths a service
  lists ([REQ-T01-02](../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)).
- **The API contract is stable.** A service commits its OpenAPI document, and CI fails on a removed field
  ([REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).

## ⚙️ How it works

```mermaid
flowchart TD
    subgraph SVC["One service: backend/services/NAME"]
        api["api: routers, middlewares, app factory"] --> service["service: business rules"]
        service --> storage["storage: repositories"]
        api --> models["models: own models, enums, exceptions"]
        service --> models
        storage --> models
    end
    api --> CTX[shared/context]
    api --> CFG[shared/config and logging]
    SVC --> EM[["backend/models: erp_models"]]
    uvicorn[uvicorn --factory] --> api
```

1. **Layers.** `api` imports `service`, `service` imports `storage`, and all three import the service's `models`.
   `api` never imports `storage`. A top-level `api`, `service`, `storage` or `models` package is forbidden, since
   services share one uv environment ([AGENT.md](../../AGENT.md)).
2. **Application.** `api/app_factory.py` holds `AppFactory.create()`, which reads `conf/app.yaml`, configures the
   logs from `conf/logger.yaml` and returns the `FastAPI` application. See the
   [platform factory](platform/src/erp_platform/api/app_factory.py).
3. **Serving.** uvicorn serves it with `--factory`. The address and the port are uvicorn's options, never the
   service's configuration.
4. **Image.** One multi-stage `Dockerfile` per service, built from the repository root because the shared `uv.lock`
   is there ([platform Dockerfile](platform/Dockerfile)).
5. **Adding a service.** Copy the shape of [`platform`](platform/README.md). Adding one needs no change to
   [`tests/conventions/`](../../tests/conventions/), whose rules cover new code automatically.

## 🕸️ Code graph

![graphify graph of backend/services](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. It holds the platform and devops services, whose most
connected nodes are the `GithubAppClient`, the `IntakeService`, the `IssueReader` and `RequestReader` readers and the
intake models (`IntakeRecord`, `IntakeSubmission`, `IntakeConfig`, `ListPage`). The triage (`TriageService`,
`TriagePrioritiser`, `Triage`) is a community of its own. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/services
```

## 📁 Structure

```text
backend/services/
└── <service>/
    ├── Dockerfile          # Multi-stage image, built from the repository root
    ├── pyproject.toml      # The service's uv package
    ├── conf/               # app.yaml, logger.yaml and catalogs/
    ├── src/<service_pkg>/
    │   ├── api/            # FastAPI application, routers, middlewares, app factory
    │   ├── service/        # Business rules, one package per concern
    │   ├── storage/        # Repositories
    │   └── models/         # Own Pydantic models, enums, exceptions
    └── tests/              # Mirrors src/<service_pkg>/
```

Today the services are [`platform`](platform/README.md) and the closed [`devops`](devops/README.md). `devops` differs
from the layout above in one respect: it depends on third-party packages only, never on `erp_models` or on
`backend/shared/`, as its `pyproject.toml` states.

## 🚀 Usage

From the folder of a service, uvicorn serves its application factory:

```bash
cd backend/services/platform
uv run --package platform uvicorn --factory erp_platform.api.app_factory:AppFactory.create --port 8000
```

## ✅ Testing

```bash
uv run --package <service> pytest backend/services/<service>/tests -n 2
```

## 📖 Related documentation

- [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and the
  [Repository layout](../../docs/technical/architecture/repository-layout.md) page.
- [Backend](../../docs/technical/architecture/backend.md) design page.
- [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
