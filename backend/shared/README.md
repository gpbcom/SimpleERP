<p align="center">
  <h1 align="center">🧰 backend/shared</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="uv workspace" src="https://img.shields.io/badge/packaging-uv-DE5FE9">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>backend/shared</b> holds the <b>eight libraries</b> that every SimpleERP back-end service shares: lifecycle,
  logging, configuration, company context and rights, event outbox, metering client, country-pack rules and test
  helpers. They carry <b>no business rules</b> of a domain, so that a service never has to import another service.
</p>

> [!NOTE]
> **Status:** all eight libraries are built, by the tickets of phase P0 (`T0.05` to `T0.13`). They are used by the
> platform service skeleton (`T0.14`). The domain services of later phases will use them in the same way, and no
> library calls the network or a database on its own.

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

A service never imports another service. What two services both need goes here, and the contracts they exchange go in
[`backend/models/`](../models/) ([D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md)). Each
library is one uv package, with its own `pyproject.toml`, and follows the same layers as a service, without an `api`
layer unless it serves requests ([AGENT.md](../../AGENT.md#layout)).

**Layout revised ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** With T1.42, the libraries hold no models: their models, enums and model
exceptions move into `erp_models`, by kind (`erp_testing`'s included). T1.39 adds the library `entities/`
(`erp-entities`), with the abstract bases `BaseRepository` and `BaseService` every service builds on. The rule of one
service and one repository per entity applies to the services, not to these libraries.

| Library | Package | What it does | Ticket | README |
| --- | --- | --- | --- | --- |
| Lifecycle | `erp_lifecycle` | The `Runnable` and `AsyncRunnable` base classes and the factories that create them | `T0.05` | [`lifecycle/`](lifecycle/README.md) |
| Logging | `erp_logging` | Coloured console, rotating file and JSON lines, tagged with service, company and request | `T0.06` | [README](logging/README.md) |
| Configuration | `erp_config` | Typed sections read from `conf/app.yaml`, with environment overrides | `T0.06` | [README](config/README.md) |
| Context | `erp_context` | The company and user of a request, and the rights decision | `T0.09` | [README](context/README.md) |
| Outbox | `erp_outbox` | Events written with the change, published later by a relay | `T0.10` | [README](outbox/README.md) |
| Metering | `erp_metering` | The client through which every paid call goes | `T0.11` | [README](metering/README.md) |
| Country rules | `erp_country_rules` | The value of a legal rule in force on the date of a fact | `T0.12` | [README](country-rules/README.md) |
| Testing | `erp_testing` | Synthetic companies, a stand-in server, a PostgreSQL test server and a pytest plugin | `T0.13` | [`testing/`](testing/README.md) |

## 💼 Business logic

The libraries turn the promises of the specifications into code that every service gets for free.

- **One company never sees another's data.** The company of each request is read once and carried to storage
  ([REQ-T01-02](../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)),
  and rights are decided in one library
  ([REQ-T02-02](../../docs/specs/03-technical/t02-identity-and-access/requirements/req-t02-02-policies-one-library.md)).
  See [`context`](context/README.md).
- **The law is read by the date of the fact.** An invoice of last year uses last year's rate
  ([REQ-T11-02](../../docs/specs/03-technical/t11-legal-corpora/requirements/req-t11-02-rules-library.md)).
  See [`country-rules`](country-rules/README.md).
- **Every setting is visible, and no secret is written in it.** See [`config`](config/README.md) and
  [D413](../../docs/specs/06-decisions/technical/d413-configuration-layers.md).
- **Nothing is lost, and nothing is paid without a budget.** See [`outbox`](outbox/README.md) and
  [`metering`](metering/README.md).

The choice of a shared library, rather than a service, is that of the back-end decision
[D406](../../docs/specs/06-decisions/technical/d406-back-end.md) and of the architecture
[D405](../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md).

## ⚙️ How it works

The arrows show which library imports which, read from each `pyproject.toml`. Only `erp-models` sits outside this
folder. Configuration, logging and lifecycle import no other library of SimpleERP.

```mermaid
flowchart LR
    models[["erp-models (backend/models)"]]
    lifecycle[erp_lifecycle]
    logging[erp_logging]
    config[erp_config]
    context[erp_context]
    outbox[erp_outbox]
    metering[erp_metering]
    rules[erp_country_rules]
    testing[erp_testing]
    outbox --> lifecycle
    outbox --> models
    metering --> outbox
    metering --> models
    context --> models
    rules --> models
    testing --> context
    testing --> lifecycle
    testing --> models
    service[A back-end service] --> config
    service --> logging
    service --> context
    service --> outbox
    service --> metering
    service --> rules
```

1. **A service starts.** [`erp_config`](config/README.md) reads `conf/app.yaml`, then [`erp_logging`](logging/README.md)
   applies `conf/logger.yaml`.
2. **Its jobs are runnables.** Each job subclasses a base class of [`lifecycle/`](lifecycle/README.md) and is created by a
   factory.
3. **A request arrives.** The [`context`](context/README.md) middleware binds the company and the user, and the rights
   guard decides each action.
4. **A change is made.** The service writes its event into the [`outbox`](outbox/README.md) in the same transaction,
   and a relay publishes it later.
5. **A paid call is made.** It goes through the [`metering`](metering/README.md) client, which checks the budget first.
6. **A legal value is needed.** The service asks [`country-rules`](country-rules/README.md) for it, with the date of
   the fact.
7. **A test runs.** [`testing/`](testing/README.md) provides the synthetic companies and the real stand-ins that the tests use
   instead of mocks.

## 🕸️ Code graph

![graphify graph of backend/shared](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `SyntheticCatalog`,
`StandInServer`, `RequestContext`, `UserContext`, `PaidCall` and `PostgresTestServer`. Its main communities follow the
libraries: configuration (`app_config_loader.py`), the logging errors, `Runnable`, the refusals of the context, the
country rules and the outbox relay. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared
```

## 📁 Structure

```text
backend/shared/
├── config/          # erp_config: configuration sections, loader and environment overrides
├── context/         # erp_context: company context, rights, refusals as problem+json
├── country-rules/   # erp_country_rules: legal values by date, read from the country packs
├── lifecycle/       # erp_lifecycle: Runnable, AsyncRunnable and their factories
├── logging/         # erp_logging: logger set-up, context tags, test capture
├── metering/        # erp_metering: the client of every paid call
├── outbox/          # erp_outbox: event store and relay
└── testing/         # erp_testing: synthetic data, stand-in server, PostgreSQL test server, pytest plugin
```

Each library has `pyproject.toml`, `src/<package>/` and `tests/`, which mirrors `src/`.

## 🚀 Usage

A service lists the libraries it needs in its own `pyproject.toml` and imports them by their package name:

```python
from erp_config.loading.app_config_loader import AppConfigLoader
from erp_context.api.middleware.company_context_middleware import CompanyContextMiddleware
```

## ✅ Testing

Run one library at a time, from the root of the repository:

```bash
uv run --package erp-config pytest backend/shared/config/tests -n 2
uv run --package erp-context pytest backend/shared/context/tests -n 2
uv run --package erp-country-rules pytest backend/shared/country-rules/tests -n 2
```

## 📖 Related documentation

- [D438, the repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and the
  [layout page](../../docs/technical/architecture/repository-layout.md).
- [D406, the back end](../../docs/specs/06-decisions/technical/d406-back-end.md) and the
  [back-end design](../../docs/technical/architecture/backend.md).
- [T1 Companies and data isolation](../../docs/specs/03-technical/t01-companies-and-data-isolation/README.md),
  [T2 Identity and access](../../docs/specs/03-technical/t02-identity-and-access/README.md) and
  [T11 Legal corpora](../../docs/specs/03-technical/t11-legal-corpora/README.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
