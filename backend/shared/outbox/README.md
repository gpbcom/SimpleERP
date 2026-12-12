<p align="center">
  <h1 align="center">📬 erp_outbox</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/store-PostgreSQL-4169E1?logo=postgresql&logoColor=white">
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
> **Status:** built by [T0.10](../../../docs/tickets/T0.10/TICKET.md), and moved to PostgreSQL by
> [T1.54](../../../docs/tickets/T1.54/TICKET.md). The store is a table `outbox_event` in the schema of each service, of
> the database of [D593](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md). The
> relay makes one pass per run, and a publisher for tests records the events. The event bus is chosen in P2, and the
> audit writer that will use the outbox is not built. The [metering client](../metering/README.md) is its first user.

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
([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). It knows how to store an event in the database of
its service, read the events still to publish, publish them through an interface and mark them published. What an event
means is decided by the service that writes it. It imports [`erp_lifecycle`](../lifecycle/README.md) and the shared
[`erp_models`](../../models/src/erp_models/events/envelope.py) envelope, and no service.

| Delivers | Specification |
| --- | --- |
| One outbox per service, so that "no event is lost", kept in PostgreSQL with the data of the service | [D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md), [D593](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md), [Architecture, Messaging](../../../docs/technical/architecture/architecture.md) |
| A relay that publishes behind an interface, with a recording publisher for tests | [D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md) |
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
- **Published events are kept for a while, then deleted.** A published event stays 7 days, then the relay deletes it,
  so the table does not grow without limit.
- **A payload is never logged.** It may carry a cost or a person's data.

## ⚙️ How it works

```mermaid
flowchart LR
    change[Service change] -->|same transaction| add[PostgresOutboxStore.add]
    add --> table[(outbox_event table)]
    table --> pending[pending, in write order]
    pending --> relay[OutboxRelay.run]
    relay --> publisher[Publisher.publish]
    publisher --> bus[(Event bus, P2)]
    relay -->|after publish| mark[mark_published, one statement]
    mark --> table
    relay -->|after the batch| purge[delete_published, 7 days]
    purge --> table
```

**Writing.**

1. **Open.** The caller takes a pooled connection with
   [`PostgresOutboxStore.connect()`](src/erp_outbox/storage/postgres/postgres_outbox.py). The connection runs in
   READ COMMITTED, and the caller commits its own transactions.
2. **Change and add.** It makes its change, then calls `add(connection, envelope)` in the same transaction. A service
   with asynchronous code calls `await connection.run_sync(store.add, envelope)`. The envelope is the
   [`EventEnvelope`](../../models/src/erp_models/events/envelope.py) of `erp_models`: an `event_id`, an `event_type`, a
   `company_id`, an `occurred_at` in UTC and a `payload` whose schema belongs to the event type. The payload is stored
   as one typed row per value in `outbox_event_value`, never as JSON.
3. **Commit or roll back both.** `add` never commits or rolls back. A failed write, or an `event_id` already in the
   table, raises [`SEOutboxStoreError`](../../models/src/erp_models/exceptions/errors/outbox_errors.py). After a refused
   write, PostgreSQL accepts only a rollback of the transaction.

The tables `outbox_event` and `outbox_event_value` are declared in [`common-storage-lib`](../common-storage-lib/README.md),
which holds the tables of every schema, and the store creates them, with `create_table`, when they are missing. They are
written in a placeholder schema, and the store translates it to the schema of the service, which belongs to the service:
the store never creates the schema itself. `outbox_event` keeps the write order in `sequence`, the unique `event_id`, the
`event_type`, the `company_id`, the `occurred_at` instant, and `published_at`, empty
until the event is published. The `event_id` column holds the id as plain text, the value of its typed `RecordId`
([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).

**Relaying.** [`OutboxRelay`](src/erp_outbox/service/outbox_relay/outbox_relay.py) is a `Runnable` of
[`erp_lifecycle`](../lifecycle/README.md), built by a
[`PostgresRelayFactory`](src/erp_outbox/service/factories/postgres/postgres_relay.py), a `RelayFactory` of
`erp_outbox.service.factories`. The factory builds one store, which it owns, and shares it between its relays.

1. **Initialise.** `initialize()` opens the connection and creates the table when it is missing.
2. **Lock.** `run()` takes the relay lock of the schema, a PostgreSQL advisory lock held until the end of the transaction,
   without waiting. **One relay at a time publishes**: when another relay holds the lock, this run returns at once, with
   nothing read or deleted.
3. **Read.** The run reads at most 1,000 pending events, the `batch_size` of the relay, in write order.
4. **Publish.** Each event goes through the [`Publisher`](src/erp_outbox/storage/publisher/publisher.py), which
   returns only once the bus has taken it.
5. **Refusal.** A refused publish raises `SEOutboxPublishError` from the publisher. The batch stops there, so no later
   event overtakes it, and the refused event stays pending.
6. **Mark.** The events published in the batch are marked with one statement, which sets `published_at` from the clock
   of the database. The marks are committed with the batch. A stop before that commit leaves the events pending, so they
   are published again: that is the at-least-once guarantee.
7. **Delete.** The relay then deletes the events published more than 7 days ago, in a transaction of its own, so that a
   failed deletion never undoes the marks.
8. **Schedule.** The relay makes one pass and does not loop, retry or wait. The service schedules the passes, and runs
   another one when the batch was full, that is when `published_count` reached `batch_size`.
9. **Close.** `close()` releases the connection and is safe after a failed `initialize()` and when called twice. The
   factory's store is released by its caller, when the factory is done.

**Logging.** The relay logs each batch rather than each event: one `DEBUG` line with the number of pending events it
found, a `WARNING` for a refused event, and one `INFO` line with the number it published. The store logs each add
and each mark at `DEBUG`, and an `ERROR` just before it raises. **The database URL is never kept nor logged**, since it
may hold a password, and a payload is never logged either: the store hides the parameters of its statements, so that a
SQLAlchemy error does not quote them.

## 🕸️ Code graph

![graphify graph of backend/shared/outbox](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `PostgresOutboxStore`,
`OutboxStore`, `OutboxRelay`, `Publisher` and `OutboxEvent`. The inferred links show the PostgreSQL relay factory using
the relay and its store, and the relay using the abstract store and the publisher. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/outbox
```

## 📁 Structure

```text
backend/shared/outbox/
├── pyproject.toml                          # The uv package erp-outbox (erp-lifecycle, erp-models, alembic, psycopg and sqlalchemy)
├── src/erp_outbox/
│   ├── service/
│   │   ├── factories/                      # RelayFactory, and postgres/PostgresRelayFactory
│   │   └── outbox_relay/                   # OutboxRelay, one publishing pass
│   └── storage/
│       ├── outbox.py                       # OutboxStore, the abstract store
│       ├── outbox_event/                   # OutboxEvent, a waiting event (its table is in common-storage-lib)
│       ├── postgres/                       # PostgresOutboxStore, the table in PostgreSQL
│       ├── publisher/                      # Publisher, the interface the relay publishes through
│       └── recording_publisher/            # RecordingPublisher, for tests
└── tests/                                  # Mirrors src/erp_outbox/, with refusing and unmarkable stand-ins and a PostgreSQL database
```

Its `SEOutboxError` family is in `erp_models.exceptions.errors` (`outbox_errors.py`).

## 🚀 Usage

```python
store = PostgresOutboxStore(database_url, schema="audit")
connection = store.connect()
store.create_table(connection)
# ... the service's own change on the same connection ...
store.add(connection, EventEnvelope(event_type="audit.entry.appended", company_id=company_id, payload={}))
store.commit(connection)
store.disconnect(connection)

PostgresRelayFactory(database_url, "audit", RecordingPublisher()).create().execute()
```

| Exception | Raised when |
| --- | --- |
| `SEOutboxError` | The base of every error of the library |
| `SEOutboxStoreError` | The store cannot be opened, prepared, written or read, an event cannot be marked, or the URL is not a PostgreSQL one |
| `SEOutboxPublishError` | The publisher refuses an event |

Not built yet: the event bus (P2), the scheduling of the passes, which the service does, and any retry, backoff or
ordering rule beyond the single pass.

## ✅ Testing

```bash
uv run --all-packages pytest backend/shared/outbox/tests -n 2
```

The tests start a real PostgreSQL server for each session. They start it with Docker, from the image
pinned in [`infra/compose/compose.yaml`](../../../infra/compose/compose.yaml), on a laptop as in the CI. They fail when
Docker gives no server, so a missing database is never a silent skip. The recording publisher and the stand-ins are real
objects, with no mock library
([D426](../../../docs/specs/06-decisions/technical/d426-testing-strategy.md)).

## 📖 Related documentation

- [D405 Architecture and scalability](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md)
  and [Architecture](../../../docs/technical/architecture/architecture.md), the outbox and the event bus.
- [D593 Data in PostgreSQL](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) and
  [D596 One data model](../../../docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md),
  the store and its table.
- [D406 Back end](../../../docs/specs/06-decisions/technical/d406-back-end.md) and
  [Back end](../../../docs/technical/architecture/backend.md), the service kit.
- [I-T03-01 Audit writer](../../../docs/specs/03-technical/t03-audit-trail/interfaces/i-t03-01-audit-writer.md), the
  future user.
- [T0.10 ticket](../../../docs/tickets/T0.10/TICKET.md) and [T1.54 ticket](../../../docs/tickets/T1.54/TICKET.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
