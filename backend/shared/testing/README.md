<p align="center">
  <h1 align="center">🧪 erp_testing</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/plugin-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/test%20server-PostgreSQL-4169E1?logo=postgresql&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_testing</b> is the <b>test helpers</b> library every SimpleERP package shares: a <b>local HTTP stand-in
  server</b>, a throw-away <b>PostgreSQL test server</b>, a <b>company-context fixture</b>, <b>log capture</b> and
  <b>synthetic data builders</b>. Tests use <b>real stand-ins, never mocks</b>, and <b>only synthetic data</b>, never
  production data.
</p>

> [!NOTE]
> **Status:** built by [T0.13](../../../docs/tickets/T0.13/TICKET.md). Every helper exists and the library's own tests
> use them. The Playwright scaffold and the Bruno collection are not here, they are planned in sprint S04 of
> [P0](../../../docs/specs/00-vision/roadmap/phases/01-p0-foundations.md). The synthetic catalogue holds a first
> vocabulary of 20 sector codes, not the seeded sector data of [D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md).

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

`erp_testing` sits in `backend/shared/`, the service kit of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), and holds no business rule
([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). It imports [`erp_lifecycle`](../lifecycle/README.md),
[`erp_context`](../context/README.md) and `erp_models`, and no service. A service, a library or a plugin lists it in its
test dependencies and registers its pytest plugin.

| Delivers | Specification |
| --- | --- |
| Real stand-ins instead of mocks: a local HTTP server, a PostgreSQL test server | [Tests and traceability](../../../docs/technical/delivery/tests-and-traceability.md) |
| Synthetic data builders, seeded and repeatable | [D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md) |
| A default answer that is a valid empty value of the real model | [T0.13](../../../docs/tickets/T0.13/TICKET.md), criterion 2 |

## 💼 Business logic

- **A test proves the real thing.** A stand-in speaks HTTP on a real port and a test database is a real PostgreSQL, so a
  passing test says the code works with the real protocol ([D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md)).
- **No customer data in a test.** Names, e-mail addresses and identifiers are made from a catalogue of invented words,
  so a test log, a report or a failing run never exposes a person's data
  ([Tests and traceability](../../../docs/technical/delivery/tests-and-traceability.md)).
- **No mock library.** A test of the library fails if one is listed as a dependency or imported.
- **Repeatable.** The same sector and seed give the same companies and users, so a failure can be reproduced.
- **A stand-in cannot drift.** Its default answer is built from the real model of the route, so a change of the model
  shows in the tests.

## ⚙️ How it works

```mermaid
flowchart LR
    conftest[conftest registers TestingPlugin] --> fixtures[Fixtures]
    fixtures --> standin[stand_in_server]
    fixtures --> pg[postgres_server, per session]
    fixtures --> ctx[company_context]
    fixtures --> logs[log_capture]
    ctx --> builders[CompanyBuilder, UserBuilder]
    builders --> catalog[(synthetic.yaml)]
    standin --> factory[StandInServerFactory]
    pg --> pgfactory[PostgresTestServerFactory]
```

A `conftest.py` registers one [`TestingPlugin`](src/erp_testing/plugin/testing_plugin.py) with
`config.pluginmanager.register(TestingPlugin(), "erp-testing")`. It then offers these fixtures.

1. **`stand_in_server`.** A [`StandInServer`](src/erp_testing/stand_in/stand_in_server.py) is a `Runnable` built by its
   [factory](src/erp_testing/factories/stand_in/stand_in_server_factory.py). It binds `127.0.0.1` on a free port and
   serves from a background thread, already serving when `initialize()` returns. A test registers a
   [`StandInRoute`](src/erp_testing/models/stand_in/stand_in_route.py) with its real model, and sets an answer with
   `answer()`. The [`StandInHandler`](src/erp_testing/stand_in/stand_in_handler.py) records each request and answers
   with the set answer, or, when none is set, with the valid empty value of the route's model (`[]` for a list route).
2. **`postgres_server`.** A [`PostgresTestServer`](src/erp_testing/postgres/postgres_test_server.py) finds the
   binaries with [`PostgresBinaries`](src/erp_testing/postgres/postgres_binaries.py) (the `search_dirs` of
   `PostgresServerConfig`, then `PATH`, then `pg_config`), runs `initdb` in a temporary folder, starts the server on a free local
   port, waits with `pg_isready`, creates the database, and on `close()` stops it and removes the folder. It is session
   scoped, so one server serves every test. It trusts local connections and holds no password. When the binaries are
   missing it raises `SEPostgresBinariesNotFoundError`.
3. **`synthetic_catalog`, `company_builder`, `user_builder`.** The
   [`SyntheticCatalog`](src/erp_testing/models/synthetic/synthetic_catalog.py) loads
   [`conf/catalogs/synthetic.yaml`](conf/catalogs/synthetic.yaml). The
   [`CompanyBuilder`](src/erp_testing/synthetic/company_builder.py) and
   [`UserBuilder`](src/erp_testing/synthetic/user_builder.py) draw from it with a generator seeded by the sector and the
   seed.
4. **`company_context`.** [`SyntheticCompanyContext`](src/erp_testing/context/synthetic_company_context.py) makes a
   synthetic company and user the current request context for the test, using the context of
   [`erp_context`](../context/README.md), and restores the previous one afterwards.
5. **`log_capture`.** [`LogCapture`](src/erp_testing/logs/log_capture.py) is a handler that collects the records of a
   logger, with `messages()` and `contains()`, and detaches itself, restoring the level.

Every runnable is built through its factory and closed in a `finally` block.

## 🕸️ Code graph

![graphify graph of backend/shared/testing](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are the exception packages of the
stand-in, PostgreSQL and synthetic models, then `SyntheticCompany`, `PostgresTestServer`, `PostgresConnection`,
`TestingPlugin`, `StandInHandler` and `SyntheticCatalog`. Most of the graph is the models and their exceptions. The inferred links show `TestingPlugin` using the factories, the context and the
log capture. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/testing
```

## 📁 Structure

```text
backend/shared/testing/
├── pyproject.toml                        # The uv package erp-testing, with the pytest settings
├── conf/catalogs/
│   └── synthetic.yaml                    # The invented words, names and sector codes of the builders
├── src/erp_testing/
│   ├── plugin/                           # TestingPlugin: the fixtures
│   ├── stand_in/                         # StandInServer, its HTTP server and its handler
│   ├── postgres/                         # PostgresTestServer and PostgresBinaries
│   ├── synthetic/                        # SyntheticBuilder, CompanyBuilder, UserBuilder
│   ├── context/                          # SyntheticCompanyContext
│   ├── logs/                             # LogCapture
│   ├── factories/                        # HelperFactory, and the stand_in and postgres factories
│   └── models/                           # The Pydantic models of each helper, and their exceptions
│       ├── stand_in/
│       │   ├── enums.py                  # HttpMethod, the methods a stand-in route answers
│       │   ├── stand_in_answer.py        # StandInAnswer, the answer set for a route
│       │   ├── stand_in_request.py       # StandInRequest, a request the stand-in recorded
│       │   ├── stand_in_route.py         # StandInRoute, a route with its real model
│       │   └── exceptions/               # The stand-in's grouped exceptions: answer, request, route, server
│       ├── postgres/
│       │   ├── postgres_connection.py    # PostgresConnection, the connection of the test server
│       │   ├── postgres_server_config.py # PostgresServerConfig, the binaries and ports of the server
│       │   └── exceptions/               # The PostgreSQL grouped exceptions: config, connection, server
│       └── synthetic/                    # SyntheticCatalog, SyntheticCompany, SyntheticUser and their exceptions
└── tests/                                # Mirrors src/erp_testing/, plus test_no_mock_library.py
```

## 🚀 Usage

```python
# conftest.py
def pytest_configure(config: pytest.Config) -> None:
    config.pluginmanager.register(TestingPlugin(), "erp-testing")


# a test
def test_the_client_reads_the_answer(stand_in_server: StandInServer) -> None:
    stand_in_server.route(StandInRoute(method=HttpMethod.GET, path="/v1/things", model=Thing, many=True))
    assert httpx.get(f"{stand_in_server.url}/v1/things").json() == []
```

## ✅ Testing

```bash
uv run --package erp-testing pytest backend/shared/testing/tests -n 2
```

The library's own tests use its helpers. The PostgreSQL tests use a fake binaries folder, and
[`test_no_mock_library.py`](tests/test_no_mock_library.py) fails if a mock library is declared or imported.

## 📖 Related documentation

- [D426 Testing strategy](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md) and
  [Tests and traceability](../../../docs/technical/delivery/tests-and-traceability.md).
- [Back end](../../../docs/technical/architecture/backend.md) and
  [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), the service kit.
- [T0.13 ticket](../../../docs/tickets/T0.13/TICKET.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
