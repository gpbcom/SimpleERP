<p align="center">
  <h1 align="center">♻️ erp_lifecycle</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="No dependency" src="https://img.shields.io/badge/dependencies-none-2E8B57">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_lifecycle</b> holds the <b>base classes</b> every runnable of SimpleERP extends: <b>Runnable</b> and
  <b>AsyncRunnable</b>, with the same three steps <b>initialize, run, close</b>, and the abstract <b>factory</b> that
  builds them. Whatever happens in a run, <b>close is called</b>, so a job never leaves a connection, a port or a
  folder behind.
</p>

> [!NOTE]
> **Status:** built by [T0.05](../../../docs/tickets/T0.05/TICKET.md) and used today by the platform service
> ([T0.14](../../../docs/tickets/T0.14/TICKET.md)), the [outbox](../outbox/README.md) relay and the
> [testing](../testing/README.md) servers. The metering client does not use it: it is a plain object whose calls are
> awaited by its caller. Each job to come (a consumer, a scheduler, an import) subclasses it in its own ticket.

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

`erp_lifecycle` sits in `backend/shared/`, the service kit of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It has no dependency and no business
rule ([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). Every library and service that has a job
imports it. The convention tests of `tests/conventions/` fail on a class with `run` and no lifecycle base, and on a
runnable constructed outside a factory, so this library is the one place the rule is anchored.

| Delivers | Specification |
| --- | --- |
| `Runnable`, the synchronous lifecycle | [Architecture](../../../docs/technical/architecture/architecture.md): "Every runnable class has the `initialize()`, `run()`, `close()` lifecycle" |
| `AsyncRunnable`, the same lifecycle awaited | [D406](../../../docs/specs/06-decisions/technical/d406-back-end.md) |
| `RunnableFactory`, the abstract factory | [AGENT.md](../../../AGENT.md), "Lifecycle and factories" |

## 💼 Business logic

- **Nothing is left behind.** A job that fails halfway still closes what it opened. An operator running SimpleERP on one
  server does not find a stuck port or an open database after a failed import.
- **A service is serving when it is initialised.** `initialize` returns only when the work can start, so a health check
  that follows it tells the truth.
- **One shape for every job.** A consumer, a scheduler, an outbox relay and a test server all have the same three
  methods, so an operator, a developer or an agent learns them once.
- **Created in one place.** A runnable is built by its factory, so how it is wired (which store, which publisher) is
  decided once and replaced in a test without touching the caller.

## ⚙️ How it works

```mermaid
sequenceDiagram
    participant Caller
    participant R as Runnable
    Caller->>R: execute()
    R->>R: initialize()
    R->>R: run()
    alt initialize or run raised
        R-->>Caller: error logged, then raised unchanged
    end
    R->>R: close() in finally
```

1. **Subclass it.** A job extends [`Runnable`](src/erp_lifecycle/runnables/runnable.py) or
   [`AsyncRunnable`](src/erp_lifecycle/runnables/async_runnable.py) and writes the three abstract methods. Inputs go to
   the constructor, and results are read from attributes afterwards, such as the relay's `published_count`.
2. **Execute.** `execute()` calls `initialize()` then `run()`, inside a `try`. A service blocks in `run()` until it is
   closed, and a job returns when it is done.
3. **Log and re-raise.** An error of `initialize()` or `run()` is logged at `ERROR` with its type and raised unchanged.
4. **Always close.** `close()` runs in the `finally` block, so it must be safe after a failed or partial `initialize()`
   and when called twice. In `AsyncRunnable` all three are awaited.
5. **Build through a factory.** [`RunnableFactory`](src/erp_lifecycle/factories/runnable_factory.py) is generic over
   the kind of runnable. A concrete factory takes the runnable's inputs at its own constructor, so `create()` takes no
   argument and returns a runnable that is not yet initialised.
   [`SqliteRelayFactory`](../outbox/src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py) is an example.

## 🕸️ Code graph

![graphify graph of backend/shared/lifecycle](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `AsyncRunnable`, `Runnable` and
`RunnableFactory`, and the only inferred links are the factory using the two runnables. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/lifecycle
```

## 📁 Structure

```text
backend/shared/lifecycle/
├── pyproject.toml                    # The uv package erp-lifecycle, with no dependency
├── src/erp_lifecycle/
│   ├── runnables/                    # BaseRunnable, Runnable (sync) and AsyncRunnable
│   └── factories/                    # RunnableFactory, the abstract factory
└── tests/                            # Mirrors src/erp_lifecycle/, with recording stand-in runnables
```

## 🚀 Usage

```python
class ImportJob(Runnable):
    def initialize(self) -> None: ...
    def run(self) -> None: ...
    def close(self) -> None: ...


class ImportJobFactory(RunnableFactory[ImportJob]):
    def create(self) -> ImportJob:
        return ImportJob(self.logger)


ImportJobFactory().create().execute()
```

An application's lifespan initialises a job that runs beside it, and closes it when the lifespan ends
([AGENT.md](../../../AGENT.md)).

## ✅ Testing

```bash
uv run --package erp-lifecycle pytest backend/shared/lifecycle/tests -n 2
```

The tests use recording runnables that note the order of the calls, and prove that `close()` runs after a failed
`initialize()` in both the sync and the async class.

## 📖 Related documentation

- [Architecture](../../../docs/technical/architecture/architecture.md) and
  [Back end](../../../docs/technical/architecture/backend.md), the lifecycle and the service kit.
- [D406 Back end](../../../docs/specs/06-decisions/technical/d406-back-end.md) and
  [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md).
- [T0.05 ticket](../../../docs/tickets/T0.05/TICKET.md) and its [explanation](../../../docs/tickets/T0.05/EXPLAIN.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
