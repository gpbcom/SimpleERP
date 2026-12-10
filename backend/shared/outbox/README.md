<p align="center">
  <h1 align="center">📬 erp_outbox</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="SQLite" src="https://img.shields.io/badge/store-SQLite-003B57?logo=sqlite&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/envelope-Pydantic%202-E92063">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_outbox</b> is the <b>event outbox</b> library every SimpleERP service shares. A service writes the event of a
  change <b>in the same transaction as the change</b>, and a <b>relay</b> publishes it later to the event bus, <b>at
  least once</b>. An event that happened is never lost, even when the bus is down at the moment of the change.
</p>

> [!NOTE]
> **Status:** built by [T0.10](../../../docs/tickets/T0.10/TICKET.md). It holds a SQLite store, one relay pass and a
> recording publisher for tests. The event bus is chosen in P2, a PostgreSQL store is not built, and the audit writer that will use the outbox is not built. The [metering
> client](../metering/README.md) is its first user. T1.50 changes no store: the three database packages of
> [D593](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) (`alembic`, `psycopg`
> and `sqlalchemy`) are listed in `pyproject.toml` for T1.54, and the store is still SQLite.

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

`erp_outbox` sits in `backend/shared/`, the service kit of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), and holds no business rule
([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). It knows how to store an event, read the events
still to publish, publish them through an interface and mark them published. What an event means is decided by the
service that writes it. It imports [`erp_lifecycle`](../lifecycle/README.md) and the shared
[`erp_models`](../../models/src/erp_models/events/envelope.py) envelope, and no service.

| Delivers | Specification |
| --- | --- |
| One outbox per service, so that "no event is lost" | [D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md), [Architecture, Messaging](../../../docs/technical/architecture/architecture.md) |
| A relay that publishes behind an interface, with a stand-in bus for tests | [D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md) |
| The library the audit writer will write its entries through | [I-T03-01](../../../docs/specs/03-technical/t03-audit-trail/interfaces/i-t03-01-audit-writer.md) |

## 💼 Business logic

- **A change and its event stand or fall together.** If the change is rolled back, no event exists. If it is
  committed, its event is kept even when the process stops straight after
  ([D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md)). A company never sees a
  record changed without the audit entry or the usage event that says so.
- **At least once.** An event is published again after a stop, never dropped. Consumers tolerate a duplicate and
  recognise it by its `event_id`.
- **Order is kept.** Events leave in write order, and a refused event holds back the later ones, so a consumer never
  sees a later change before an earlier one.
- **The bus can change.** The relay depends on the `Publisher` interface only, so the choice of the bus in P2 touches
  one adapter.
- **A payload is never logged.** It may carry a cost or a person's data.

## ⚙️ How it works

```mermaid
flowchart LR
    change[Service change] -->|same transaction| add[SqliteOutboxStore.add]
    add --> table[(outbox table)]
    table --> pending[pending, in write order]
    pending --> relay[OutboxRelay.run]
    relay --> publisher[Publisher.publish]
    publisher --> bus[(Event bus, P2)]
    relay -->|after publish| mark[mark_published]
    mark --> table
```

**Writing.**

1. **Open.** The caller opens a connection with
   [`SqliteOutboxStore.connect()`](src/erp_outbox/storage/sqlite/sqlite_outbox.py), which uses
   `autocommit=False`, so the caller owns the transaction.
2. **Change and add.** It makes its change, then calls `add(connection, envelope)` in the same transaction. The
   envelope is the [`EventEnvelope`](../../models/src/erp_models/events/envelope.py) of `erp_models`: an
   `event_id`, an `event_type`, a `company_id`, an `occurred_at` in UTC and a JSON `payload` whose schema belongs to the
   event type.
3. **Commit or roll back both.** `add` never commits or rolls back. A failed write, or an `event_id` already in the
   table, raises [`SEOutboxStoreError`](../../models/src/erp_models/exceptions/errors/outbox_errors.py).

The table keeps the write order in `sequence`, the unique `event_id`, the envelope as JSON, and `published_at`, empty
until the event is published. The `event_id` column holds the id as plain text, the value of its typed `RecordId`
([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)). An envelope stored
with a plain-text id in the older form is still read, because the envelope validator accepts a text and types it.

**Relaying.** [`OutboxRelay`](src/erp_outbox/service/outbox_relay/outbox_relay.py) is a `Runnable` of
[`erp_lifecycle`](../lifecycle/README.md), built by a
[`SqliteRelayFactory`](src/erp_outbox/service/factories/sqlite/sqlite_relay.py), a `RelayFactory` of
`erp_outbox.service.factories`.

1. **Initialise.** `initialize()` opens the connection and creates the table when it is missing.
2. **Read.** `run()` reads the pending events in write order.
3. **Publish.** Each event goes through the [`Publisher`](src/erp_outbox/storage/publisher/publisher.py), which
   returns only once the bus has taken it.
4. **Mark.** Only then does `mark_published` set `published_at` and commit. A stop between the publish and the mark
   leaves the event pending, so it is published again: that is the at-least-once guarantee.
5. **Refusal.** A refused publish raises `SEOutboxPublishError` from the publisher. The relay stops the pass, so no later
   event overtakes it, and the event stays pending.
6. **Close.** `close()` releases the connection and is safe after a failed `initialize()` and when called twice.

The relay makes one pass and does not loop, retry or wait. The service schedules its passes.

**Logging.** The relay logs each batch rather than each event: one `DEBUG` line with the number of pending events it
found, a `WARNING` for a refused event, and one `INFO` line with the number it published. The store logs each add
and each mark at `DEBUG` or `INFO`, and an `ERROR` just before it raises. A payload is never logged.

## 🕸️ Code graph

![graphify graph of backend/shared/outbox](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `OutboxRelay`, `OutboxStore`,
`Publisher`, `SqliteOutboxStore` and the exception `SEOutboxStoreError`, whose base is `SEOutboxError`. The inferred links show the relay using
the store and the publisher, and the SQLite factory wiring them together. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox
```

## 📁 Structure

```text
backend/shared/outbox/
├── pyproject.toml                          # The uv package erp-outbox (erp-lifecycle, erp-models; alembic, psycopg and sqlalchemy, not used yet)
├── src/erp_outbox/
│   ├── service/
│   │   ├── factories/                      # RelayFactory, and sqlite/SqliteRelayFactory
│   │   └── outbox_relay/                   # OutboxRelay, one publishing pass
│   └── storage/
│       ├── outbox.py                       # OutboxStore, the abstract store
│       ├── sqlite/                         # SqliteOutboxStore, the table in SQLite
│       ├── publisher/                      # Publisher, the interface the relay publishes through
│       └── recording_publisher/            # RecordingPublisher, for tests
└── tests/                                  # Mirrors src/erp_outbox/, with refusing and unmarkable stand-ins
```

Its `SEOutboxError` family moved to `erp_models.exceptions.errors` (`outbox_errors.py`).

## 🚀 Usage

```python
store = SqliteOutboxStore(Path("outbox.db"))
connection = store.connect()
store.create_table(connection)
# ... the service's own change on the same connection ...
store.add(connection, EventEnvelope(event_type="audit.entry.appended", company_id=company_id, payload={}))
connection.commit()

SqliteRelayFactory(Path("outbox.db"), RecordingPublisher()).create().execute()
```

| Exception | Raised when |
| --- | --- |
| `SEOutboxError` | The base of every error of the library |
| `SEOutboxStoreError` | The store cannot be opened, prepared, written or read, or an event cannot be marked |
| `SEOutboxPublishError` | The publisher refuses an event |

Not built yet: the event bus (P2), a PostgreSQL store (T1.54, which will use the three database packages), the scheduling of the passes, and any retry, backoff or ordering
rule beyond the single pass.

## ✅ Testing

```bash
uv run --package erp-outbox pytest backend/shared/outbox/tests -n 2
```

The tests use real SQLite files and a recording publisher, with no mock library
([D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md)).

## 📖 Related documentation

- [D405 Architecture and scalability](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md)
  and [Architecture](../../../docs/technical/architecture/architecture.md), the outbox and the event bus.
- [D406 Back end](../../../docs/specs/06-decisions/technical/d406-back-end.md) and
  [Back end](../../../docs/technical/architecture/backend.md), the service kit.
- [I-T03-01 Audit writer](../../../docs/specs/03-technical/t03-audit-trail/interfaces/i-t03-01-audit-writer.md), the
  future user.
- [T0.10 ticket](../../../docs/tickets/T0.10/TICKET.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
