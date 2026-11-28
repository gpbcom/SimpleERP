<p align="center">
  <h1 align="center">🛠️ backend/services/devops</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence proprietary, closed hosted edition" src="https://img.shields.io/badge/licence-proprietary%20(closed%20hosted%20edition)-red">
</p>

<p align="center">
  <b>devops</b> is the <b>closed DevOps service</b> of the hosted edition of SimpleERP: the service that takes a
  customer's <b>bug or feature request</b>, turns it into one <b>GitHub ticket</b> for the maintainers, and tells the
  customer what happens to it. Its <b>models</b> are the contract of that flow, and it copies and links <b>no AGPL
  code</b>, so that the open-source core stays free.
</p>

> [!NOTE]
> **Status:** skeleton and request models by T1.06: the `devops` FastAPI application with its health route, its
> configuration and logs, and the models of the requests, the GitHub tickets, the request status and the vulnerability
> case. The intake API comes with T1.08, the triage targets with T1.11 and the agent run record with T1.12, all in
> phase P1 ([roadmap](../../../docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md)).

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The service is one of the micro-services of [`backend/services/`](../README.md). It is a regular FastAPI application,
built and served like the [platform](../platform/README.md) service: one uv package, one multi-stage
[`Dockerfile`](Dockerfile), one application factory that uvicorn serves. It imports
[`erp_models`](../../models/README.md) only, and no library of [`backend/shared/`](../../shared/README.md) and no other
service, so that its code stays closed and its licence stays its own.

It is staged in this repository under `backend/services/devops` because the ticket graph names it there. Its code is
the closed hosted service of [D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and it
belongs in a separate private repository, outside this one, as the
[repository layout](../../../docs/technical/architecture/repository-layout.md) states. It is laid out as
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md) asks.

| Delivers | Specification |
| --- | --- |
| The bug or feature request a customer sends | [E-F25-01](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md) |
| The link between a customer feature and its ticket | [E-F25-02](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) |
| The ticket that gathers duplicate requests | [E-F25-03](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md) |
| What the customer is told about the progress | [E-F25-09](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) |
| A reported vulnerability, with its deadlines | [E-F25-12](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md) |
| Open-core boundary of the hosted edition | [D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) |
| Supply-chain controls and licence checks | [D415](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md) |

## 💼 Business logic

The service enforces the rules that keep customer requests honest and the maintainers' tickets clean.

- **One request, one ticket.** Each customer request becomes one GitHub feature of the USER family with exactly one
  ticket, labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`
  ([BR-F25-02](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md),
  [E-F25-02](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)).
- **Duplicates are merged, not filed twice.** A request that matches an open USER ticket is linked to it as one more
  reporter, so that three companies reporting the same bug make one ticket with three reporters
  ([BR-F25-03](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md),
  [E-F25-03](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)).
- **The customer is told in plain words.** The customer follows the request in the app as received, studied, planned,
  shipped or declined, with the reason when it is declined
  ([BR-F25-09](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md),
  [E-F25-09](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)).
- **Security reports stay private.** A vulnerability is handled in a private advisory under the deadlines of the CRA,
  and the model refuses a case disclosed without a fix or with deadlines but no exploitation
  ([E-F25-12](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)).
- **The open core stays open.** No AGPL source of SimpleERP is copied or linked into this service, so the hosted
  edition can sell its services without changing the licence of the core
  ([D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md),
  [D415](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md)). The boundary test of
  [`tests/boundary/`](tests/boundary/) fails on a copied file, and CI runs it.

The other models of the flow (the agents' run record, the triage targets and the work contracts) come with their
tickets in phase P1.

## ⚙️ How it works

```mermaid
flowchart TD
    UV["uvicorn --factory"] --> AF["AppFactory.create()"]
    AF --> LS["LoggingService.configure()"]
    AF --> CS["ConfigService.load()"]
    CS --> CR["ConfigFileRepository.read()"]
    AF --> AB["AppBuilder.build()"]
    AB --> AL["AppLifespan"]
    AB --> HR["HealthRouter, GET /v1/health"]
    HR --> HS["HealthService.check()"]
```

1. **Start.** uvicorn calls [`AppFactory.create()`](src/erp_devops/api/app_factory.py), a class method that takes no
   argument. The factory is the only place that reads the working folder's `conf/` files.
2. **Logging.** [`LoggingService`](src/erp_devops/service/logs/logging_service.py) creates the log folders and applies
   [`conf/logger.yaml`](conf/logger.yaml) with `dictConfig`, so the rest of the start is logged.
3. **Configuration.** [`ConfigService`](src/erp_devops/service/config/config_service.py) asks
   [`ConfigFileRepository`](src/erp_devops/storage/config/config_file_repository.py) for the YAML of
   [`conf/app.yaml`](conf/app.yaml), then validates it into a
   [`DevopsConfig`](src/erp_devops/models/config/devops_config.py). An invalid file raises before any application exists,
   so uvicorn exits and never listens.
4. **Application.** [`AppBuilder`](src/erp_devops/api/http/app_builder.py) creates the FastAPI application, titled
   `SimpleERP devops`, with [`AppLifespan`](src/erp_devops/api/http/app_lifespan.py) as its lifespan, and mounts the
   [`HealthRouter`](src/erp_devops/api/http/health_router.py) under the `/v1` prefix.
5. **Health.** `GET /v1/health` calls [`HealthService.check()`](src/erp_devops/service/health/health_service.py) and
   answers a [`ServiceHealth`](src/erp_devops/models/health/service_health.py) model.
6. **Lifespan.** `AppLifespan` logs the start and the stop of the service. The skeleton runs no job, so there is nothing
   to initialise or close yet; the agent workers of later tickets will be runnables started here.

The models are plain Pydantic classes, each in its own file under [`src/erp_devops/models/`](src/erp_devops/models/),
with their `SE` exceptions beside them. They only load and validate, and never log.

## 🕸️ Code graph

![graphify graph of backend/services/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the request, GitHub ticket,
status and vulnerability models, and the application builder. The [graph report](.graphify/GRAPH_REPORT.md) lists its
communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/services/devops
```

## 📁 Structure

```text
devops/
├── Dockerfile                  # Multi-stage image of the service, built from the repository root
├── pyproject.toml              # The uv package, with the third-party dependencies only
├── conf/                       # app.yaml (no setting yet) and logger.yaml
├── src/erp_devops/
│   ├── api/                    # The FastAPI application
│   │   ├── app_factory.py      # AppFactory.create(), served by uvicorn
│   │   └── http/               # AppBuilder, AppLifespan and HealthRouter
│   ├── models/                 # The Pydantic models and their SE exceptions
│   │   ├── config/             # DevopsConfig
│   │   ├── github/             # UserFeature and UserTicket, their labels
│   │   ├── health/             # ServiceHealth and its state
│   │   ├── requests/           # BugOrFeatureRequest, RequestStatus, their enums
│   │   └── vulnerabilities/    # VulnerabilityCase and its severity
│   ├── service/                # The business rules
│   │   ├── config/             # ConfigService
│   │   ├── health/             # HealthService
│   │   └── logs/               # LoggingService
│   └── storage/                # Reading and writing data
│       └── config/             # ConfigFileRepository
└── tests/                      # Mirrors src/erp_devops/, and boundary/ checks the open-core boundary
```

## 🚀 Usage

From the folder of the service, uvicorn serves its application factory:

```bash
cd backend/services/devops
uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The image is built from the repository root, as every service's is:

```bash
docker build -f backend/services/devops/Dockerfile -t simpleerp-devops .
```

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) holds no setting yet, and the host and the port are uvicorn's options, never the
service's. Logging is set in [`conf/logger.yaml`](conf/logger.yaml): a coloured console and a coloured rotating file in
`logs/`. Secrets, such as the GitHub App key, will come from a secret store and never from this file.

## ✅ Testing

Run the tests from the repository root, one package at a time:

```bash
uv run --package devops pytest backend/services/devops/tests -n 2
uv run ruff check backend/services/devops
uv run mypy backend/services/devops/src
```

The boundary test of [`tests/boundary/`](tests/boundary/) needs the open-source SimpleERP sources, given by
`ERP_AGPL_SOURCES`, or run from inside the repository.

## 📖 Related documentation

- [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md) and the
  [repository layout](../../../docs/technical/architecture/repository-layout.md) page.
- [D388 Hosted edition open core](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and
  [D415 Supply-chain controls](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md).
- [Supply chain and licences](../../../docs/technical/security/supply-chain-and-licences.md) design page.
- [F25 DevOps agents](../../../docs/specs/02-functional/f25-devops-agents/README.md) and the
  [data pages](../../../docs/specs/02-functional/f25-devops-agents/data/README.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · closed hosted service, not AGPL-3.0</sub></p>
