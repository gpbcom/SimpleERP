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
[`erp_context`](../context/README.md) and `erp_models`, and no service. Its models are in `erp_models.testing`
(`postgres/`, `stand_in/` and `synthetic/`), so that a test reads the same contract as the services (D576). A service, a library or a plugin lists it in its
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
    pg --> pgfactory[PostgresContainerFactory]
    pgfactory --> compose[(compose.yaml)]
```

A `conftest.py` registers one [`TestingPlugin`](src/erp_testing/plugin/testing_plugin.py) with
`config.pluginmanager.register(TestingPlugin(), "erp-testing")`. It then offers these fixtures.

1. **`stand_in_server`.** A [`StandInServer`](src/erp_testing/stand_in/stand_in_server.py) is a `Runnable` built by its
   [factory](src/erp_testing/factories/stand_in/stand_in_server.py). It binds `127.0.0.1` on a free port and
   serves from a background thread, already serving when `initialize()` returns. A test registers a
   [`StandInRoute`](../../models/src/erp_models/testing/stand_in/route.py) with its real model, and sets an answer with
   `answer()`. The [`StandInHandler`](src/erp_testing/stand_in/stand_in.py) records each request and answers
   with the set answer, or, when none is set, with the valid empty value of the route's model (`[]` for a list route).
2. **`postgres_server`.** A [`PostgresContainer`](src/erp_testing/postgres/postgres_container.py) is a `Runnable` that
   starts a real PostgreSQL server with Docker. Its
   [factory](src/erp_testing/factories/postgres/postgres_container.py) reads the image from the `postgres` service of
   [`infra/compose/compose.yaml`](../../../infra/compose/compose.yaml), so every test runs on the product's own version,
   on a laptop as in the CI. The container keeps its data in memory, publishes its port on `127.0.0.1` only, trusts
   every connection and holds no password. `initialize()` waits with `pg_isready`, and `close()` removes the container.
   The fixture is session scoped, so one server serves every test. **When Docker cannot start it, the tests fail with
   `SEPostgresTestServerStartFailedError`: they are never skipped.**
3. **`synthetic_catalog`, `company_builder`, `user_builder`.** The
   [`SyntheticCatalog`](../../models/src/erp_models/testing/synthetic/catalog.py) loads
   [`conf/catalogs/synthetic.yaml`](conf/catalogs/synthetic.yaml). The
   [`CompanyBuilder`](src/erp_testing/synthetic/company_builder.py) and
   [`UserBuilder`](src/erp_testing/synthetic/user_builder.py) draw from it with a generator seeded by the sector and the
   seed. The builders return typed identifiers: a `CompanyId` `C-` and a `UserId` `U-`, each followed by 16 hexadecimal
   digits, so a synthetic id is recognisable in a log and never looks like a real one
   ([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
4. **`company_context`.** [`SyntheticCompanyContext`](src/erp_testing/context/synthetic_company_context.py) makes a
   synthetic company and user the current request context for the test, using the context of
   [`erp_context`](../context/README.md): its `UserId` and `CompanyId` are those of the builders, and its `RequestId` is
   `synthetic-` followed by the company id. It restores the previous context afterwards.
5. **`log_capture`.** [`LogCapture`](src/erp_testing/logs/log_capture.py) is a handler that collects the records of a
   logger, with `messages()` and `contains()`, and detaches itself, restoring the level.

Every runnable is built through its factory and closed in a `finally` block.

**Logging.** Each fixture and builder logs its steps at `DEBUG`, and what it did at `INFO`, such as a started
server. A failure is logged at `ERROR` just before it is raised, so a failing test names the step that broke.

## 🕸️ Code graph

![graphify graph of backend/shared/testing](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `StandInServer`, `TestingPlugin`, `PostgresContainer`, `StandInHandler` and `LogCapture`.
The inferred links show `TestingPlugin` using the factories, the context and the log capture. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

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
│   ├── stand_in/                         # StandInServer, StandInHttpServer and StandInHandler (stand_in.py)
│   ├── postgres/                         # PostgresContainer, a PostgreSQL server in Docker
│   ├── synthetic/                        # SyntheticBuilder, CompanyBuilder, UserBuilder
│   ├── context/                          # SyntheticCompanyContext
│   ├── logs/                             # LogCapture
│   └── factories/                        # HelperFactory, and the stand_in and postgres factories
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

The library's own tests use its helpers. The PostgreSQL tests need Docker, and
[`test_no_mock_library.py`](tests/test_no_mock_library.py) fails if a mock library is declared or imported.

## 📖 Related documentation

- [D591 Identifiers are typed](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md),
  the typed ids of the synthetic data.
- [D426 Testing strategy](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md) and
  [Tests and traceability](../../../docs/technical/delivery/tests-and-traceability.md).
- [Back end](../../../docs/technical/architecture/backend.md) and
  [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), the service kit.
- [T0.13 ticket](../../../docs/tickets/T0.13/TICKET.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
