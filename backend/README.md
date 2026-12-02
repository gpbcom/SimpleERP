<p align="center">
  <h1 align="center">🐍 backend</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="uv" src="https://img.shields.io/badge/packaging-uv-DE5FE9">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>backend</b> is the <b>Python 3.13 back end</b> of SimpleERP: the <b>shared models</b> of every public contract,
  the <b>shared libraries</b> the services build on, and the <b>micro-services</b> themselves, one image each. Every
  service is a regular <b>FastAPI</b> application, with no command line and no business rule hidden in a library.
</p>

> [!NOTE]
> **Status:** phase P0 built the base: [`models/`](models/README.md) (`erp_models`, T0.03 and T0.04), seven libraries
> in [`shared/`](shared/README.md) (T0.05 to T0.13) and the first service, [`platform`](platform/README.md)
> (T0.14 and T0.18). Phase P1 staged the closed [`devops`](devops/README.md) service (T1.06), its closed intake API (T1.08) and the triage of a request with its target times (T1.11), which imports
> neither `erp_models` nor `shared/`. The same service now records the agent runs with their reads and writes, the
> rights of the agents and the audit trail (T1.12), and the masked copies of the reporting companies that the agents
> read, with their MCP server (T1.20), and the costs, budgets and quality figures of the agents (T1.25). Epic E1.10 is moving the services up to `backend/<service>/`: T1.37 has moved
> them, and T1.38 to T1.44 are still to come. The business services (customers, accounting, stock and the others) are
> not built yet: they come from phase P2 onwards, following the [roadmap](../docs/specs/00-vision/roadmap/phases/README.md).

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

The back end is a Python mono-repo part of the layout of
[D438](../docs/specs/06-decisions/technical/d438-repository-layout.md): Python 3.13, one uv workspace, one lock
(`uv.lock` at the repository root) and one image per service
([D406](../docs/specs/06-decisions/technical/d406-back-end.md)). Its folders have three roles.

| Folder | Role | README |
| --- | --- | --- |
| [`models/`](models/) | `erp_models`: the Pydantic models of every public contract (resources, events, money, paging, errors), with their `SE` exceptions | [models](models/README.md) |
| [`shared/`](shared/) | Libraries the services share, with no business rules: lifecycle, logging, configuration, company context and rights, event outbox, metering client, country-pack rules, test helpers | [shared](shared/README.md) |
| [`platform/`](platform/) | The open service, recognised by its `Dockerfile`: the skeleton the next services copy (health check, problem+json errors, company context, OpenAPI contract check) | [platform](platform/README.md) |
| [`devops/`](devops/) | The closed DevOps service of the hosted edition ([D388](../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)), recognised by its `Dockerfile`: its closed intake API, triage, agent runs, rights and audit, the masked copies that agents read through MCP, and the costs, budgets and quality figures of the agents, third-party imports only | [devops](devops/README.md) |

**Layout revised ([D576](../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** Epic E1.10 of P1 moves each service to `backend/<service>/`, found by its
`Dockerfile`. T1.37 has moved the services, and T1.38 to T1.44 are still to come. Those tickets keep only the layers
`api`, `service` and `storage`: every model, enum and model exception of the open product goes into `models/`
(`erp_models`), organised by kind with `importers.yaml`, and each service holds one `<Entity>Service` and one
`<Entity>Repository` per entity on the bases of a new library, `shared/entities/` (`erp-entities`). The closed `devops`
keeps its own models and copies of the bases. Each ticket of E1.10 updates this README and its graph.

The libraries of `shared/` are [`config`](shared/config/README.md), [`context`](shared/context/README.md),
[`country-rules`](shared/country-rules/README.md), [`lifecycle`](shared/lifecycle/README.md),
[`logging`](shared/logging/README.md), [`metering`](shared/metering/README.md), [`outbox`](shared/outbox/README.md)
and [`testing`](shared/testing/README.md).

| Delivers | Specification |
| --- | --- |
| Back end in Python, FastAPI, layered services | [D406 Back end](../docs/specs/06-decisions/technical/d406-back-end.md) |
| The repository layout and its rules | [D438 Repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md) |
| Micro-services cut by domain, one image each | [D405 Architecture and scalability](../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md) |
| The closed DevOps service of the hosted edition | [D388 Hosted edition and open core](../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) |
| A documented REST API, versioned under `/v1` | [REQ-T05-01](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md) |
| Errors in problem+json | [REQ-T05-03](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| The API contract is checked in CI | [REQ-T05-05](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md) |
| A company context on every request | [REQ-T01-02](../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md) |

## 💼 Business logic

The back end carries the guarantees a company relies on, whatever the business area a service later adds.

- **One service per business domain.** A domain can be scaled, updated and restarted alone, and a fault in one does
  not stop the others ([D405](../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md)).
- **One company never sees another's data.** Every request carries a company, and a request without one is refused by
  the middleware of [`shared/context`](shared/context/README.md), except the public paths a service lists
  ([REQ-T01-02](../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)).
- **Services meet only through public contracts.** They call each other through their HTTP API for reads and commands,
  and publish what happened as events through their outbox, so a plugin sees the same surface as a service
  ([AGENT.md](../AGENT.md)). **A service never imports another service.**
- **A public contract is defined once.** An API resource, an event or an amount of money has one model in
  [`models/`](models/README.md), so a service, a plugin and the SDK read the same shape
  ([D406](../docs/specs/06-decisions/technical/d406-back-end.md)).
- **Every error is readable by a person.** Failures leave the API as `application/problem+json`, with a code, a
  title, a reason and an action, never a stack trace or a secret
  ([REQ-T05-03](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md),
  [D122](../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
- **An API change cannot break a client by accident.** Each service commits its OpenAPI document, and CI fails on a
  removed field while an added one passes
  ([REQ-T05-05](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).
- **What happened is published, not lost.** A service records its events in an outbox, and a relay publishes them ([`shared/outbox`](shared/outbox/README.md)).
- **Money is exact.** Amounts are decimals with a currency, never floats, and a sum across currencies is refused
  ([REQ-T10-03](../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    subgraph SV["One service: backend/NAME"]
        PLAT[platform, open]
        DEV[devops, closed: no shared import]
        NEXT[Business services, from P2]
    end
    subgraph SH["shared/"]
        CTX[context]
        CFG[config]
        LOG[logging]
        LIFE[lifecycle]
        OUT[outbox]
        MET[metering]
        CR[country-rules]
        TST[testing]
    end
    MODELS[["models/ : erp_models"]]

    PLAT --> CTX & CFG & LOG & LIFE
    NEXT -.-> CTX & CFG & LOG & LIFE & OUT & MET & CR
    CTX --> MODELS
    OUT --> LIFE & MODELS
    MET --> OUT & MODELS
    CR --> MODELS
    TST --> CTX & LIFE & MODELS
    PLAT --> MODELS
    NEXT -.-> MODELS
```

The dependencies point one way, down to the contracts:

1. **Models at the bottom.** [`models/`](models/README.md) imports no service and no shared library, only Pydantic and
   PyYAML ([`pyproject.toml`](models/pyproject.toml)).
2. **Libraries in the middle.** Each library of [`shared/`](shared/README.md) imports at most `erp_models` and one or two other
   libraries, as its own `pyproject.toml` declares. A library holds no business rule.
3. **Services on top.** A service imports `erp_models` and the libraries, never another service. Services call each
   other through their HTTP API for reads and commands, and publish what happened as events through their outbox
   ([AGENT.md](../AGENT.md)).
4. **Layers inside a service.** `api` calls `service`, `service` calls `storage`, and all three import the service's
   own `models`. The tests of [`tests/conventions/`](../tests/conventions/) fail on any other import.
5. **One application each.** A service is a regular FastAPI application: `api/app_factory.py` holds
   `AppFactory.create()`, which reads `conf/app.yaml`, configures the logs from `conf/logger.yaml` and returns the
   application, and uvicorn serves it with `--factory`. There is no `cli`, no `__main__.py` and no console script in
   any package of `backend/`.
6. **One image each.** Each service has one multi-stage `Dockerfile` in its own folder, built from the repository root
   because the shared `uv.lock` is there. Each service's tests run in CI, and `platform` commits its OpenAPI document.

Today the services are [`platform`](platform/README.md), the skeleton the next services copy, and the closed
[`devops`](devops/README.md) service, which depends on third-party packages only and copies no AGPL code
([D388](../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Its agents read only a masked copy of a
reporting company, never the live data ([D442](../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)),
as the [devops README](devops/README.md#masked-copies) explains. Its code belongs in a separate private
repository, as the [repository layout](../docs/technical/architecture/repository-layout.md) states, and it is staged
here until then.

## 🕸️ Code graph

![graphify graph of backend](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the `RequestService`,
`FrozenErpModel`, `SEInvalidModelException`, the `UserTicketService`, `NoPayload`, `ListPage`, the `UserFeatureService`,
the `UserTicketRepository` and the `IntakeRecord`. The main communities are the application factories and
problem handlers of the services, the request and user-ticket services, the logging setup, the company context, the
shared models and their exceptions, the outbox, and the test helpers. The [graph report](.graphify/GRAPH_REPORT.md) lists every community.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend
```

## 📁 Structure

```text
backend/
├── models/             # erp_models: the shared Pydantic models of every public contract
├── shared/             # The libraries the services share, with no business rules
│   ├── config/         # erp_config: typed configuration, with environment overrides
│   ├── context/        # erp_context: company context and rights middleware
│   ├── country-rules/  # erp_country_rules: the rules of country packs
│   ├── lifecycle/      # erp_lifecycle: Runnable, AsyncRunnable and factories
│   ├── logging/        # erp_logging: coloured console and rotating file logs
│   ├── metering/       # erp_metering: the client that reports paid usage
│   ├── outbox/         # erp_outbox: the event outbox and its relay
│   └── testing/        # erp_testing: helpers for the tests of every package
├── platform/           # The open service, recognised by its Dockerfile: the skeleton of the next ones
└── devops/             # The closed DevOps service of the hosted edition: its closed intake API, triage, agent runs, masked copies, costs and budgets, third-party imports only
```

## 🚀 Usage

```bash
uv sync --locked
cd backend/platform
uv run --package platform uvicorn --factory erp_platform.api.app_factory:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The closed `devops` service is served the same way, from its own folder:

```bash
cd backend/devops
uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8001
```

## ✅ Testing

Run one package at a time, from the repository root:

```bash
uv run ruff check backend
uv run mypy backend/models/src backend/shared/*/src backend/*/src
uv run --package platform pytest backend/platform/tests -n 2
uv run --package devops pytest backend/devops/tests -n 2
uv run pytest backend/models/tests -n 2
```

## 📖 Related documentation

- [D438 Repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md) and the
  [Repository layout](../docs/technical/architecture/repository-layout.md) page.
- [Backend](../docs/technical/architecture/backend.md) and [Configuration](../docs/technical/architecture/configuration.md)
  design pages.
- [AGENT.md](../AGENT.md), how code is written in SimpleERP.

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
