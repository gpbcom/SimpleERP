# T1.54: Implementation choices

**Ticket:** [TICKET.md](TICKET.md) · **How it works:** [EXPLAIN.md](EXPLAIN.md) · **Review:** [REVIEW.md](REVIEW.md)

## 🎯 Constraints

- The outbox is in PostgreSQL, in the transaction of the change it announces, and `SqliteOutboxStore` is removed ([D593](../../specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).
- The table, the lock, the batches and the 7 days of retention are those of [the data model](../../specs/03-technical/data-model/README.md#the-outbox-in-every-schema), which D596 makes binding ([D596](../../specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).
- The tests that need PostgreSQL run the same locally and in CI, from the Compose image, and fail instead of skipping (the owner's rule, recorded in [PROGRESS.md](PROGRESS.md)).
- The class layout of [`AGENT.md`](../../../AGENT.md): one class per file, no module constants, a log at each step.

## ⚖️ Choices at a glance

| # | Decision | Chosen | Main alternative | Trade-off accepted |
| --- | --- | --- | --- | --- |
| [D1](#d1) | What a relay pass does | One batch of at most 1,000 events | Publish everything that waits | The service must schedule another pass when the batch was full |
| [D2](#d2) | How a batch is marked | The exact sequences, in one statement | Mark a range up to the last sequence | A failure before the commit can send a batch again |
| [D3](#d3) | How one relay is chosen | Advisory lock of the transaction, without waiting | A waiting lock | A relay that finds it taken does nothing until its next pass |
| [D4](#d4) | Where the old events are deleted | By the relay, at the end of its pass, in its own transaction | A separate job | A failed deletion never undoes the marks |
| [D5](#d5) | How the table appears | The store creates it when missing | An Alembic migration | No migration and no right split yet |
| [D6](#d6) | Synchronous or asynchronous store | Synchronous, with `to_thread` and `run_sync` | An asynchronous store | Two paths to test |
| [D7](#d7) | PostgreSQL for the tests | The pinned image through Docker | Local PostgreSQL programs | Docker is required |
| [D8](#d8) | Type of the stored row | `OutboxEvent` `NamedTuple` in `erp_outbox` | A model of `erp_models` | The row cannot be shared |

## <a id="d1"></a>D1: What a relay pass does

**Chosen:** one batch, at most 1,000 events · **Where:** [`backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py:41`](../../../backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py#L41) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ One batch per pass | The default is the largest batch criterion 4 names, and a pass has a bounded transaction and lock time | The service must schedule another pass when the batch was full |
| Publish everything that waits | It was the old behaviour | The lock and the transaction would last as long as the backlog |

**Trade-off:** the throughput depends on how often the service schedules passes.

**Revisit when:** a service runs the relay and a measured backlog shows the batch is too small.

## <a id="d2"></a>D2: How a batch is marked

**Chosen:** exact sequences with `= ANY(...)` · **Where:** [`postgres_outbox.py:268`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L268) · **Source:** read from the diff, and the review

| Option | For | Against |
| --- | --- | --- |
| ✅ Exact sequences, one statement | An event whose transaction commits late, with a lower sequence, is not lost; the count is checked | The statement carries an array of up to a batch |
| A range up to the last sequence | A shorter statement | The docstring and the review name the loss it can cause |

**Trade-off:** the marks of a batch are committed together, so a failure before that commit can send up to a whole batch again, which the data model allows.

**Revisit when:** the data model asks for exactly-once publication.

## <a id="d3"></a>D3: How one relay is chosen

**Chosen:** `pg_try_advisory_xact_lock`, held for the transaction of the batch · **Where:** [`postgres_outbox.py:200`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L200) · **Source:** the data model and the plan

| Option | For | Against |
| --- | --- | --- |
| ✅ Lock without waiting | The data model asks for one relay at a time through a lock in the transaction; a crashed relay frees it at once | A second relay returns and waits for its next pass |
| A waiting lock | A second relay would take over at once | Open point: nobody recorded a reason for it in this ticket |

**Trade-off:** one relay publishes, the others do nothing in that pass.

**Revisit when:** the takeover delay of a second relay shows in a measure.

## <a id="d4"></a>D4: Where the old events are deleted

**Chosen:** the relay, in a second transaction · **Where:** [`outbox_relay.py:131`](../../../backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py#L131) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ In the relay | No other job is specified; a failed deletion never undoes the marks | The relay's database user needs the right to delete (follow-up 5) |
| A separate job | The data model gives the deletions to the owner | Not specified, so not built |

**Trade-off:** the rights split of the data model is not settled here.

**Revisit when:** the first service that uses the outbox settles its database users.

## <a id="d5"></a>D5: How the table appears

**Chosen:** `create_table` with `checkfirst`, never the schema · **Where:** [`postgres_outbox.py:146`](../../../backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py#L146) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ The store creates the table | No service runs the outbox yet, so there is no migration to attach to; a waiting advisory lock serialises two relays | D593 asks for migrations in the services |
| An Alembic migration | The model D593 describes | No service to hold it, and `alembic` stays declared but unused |

**Trade-off:** the table is outside any migration for now.

**Revisit when:** the first service uses the outbox: it puts the table in its migrations.

## <a id="d6"></a>D6: Synchronous or asynchronous store

**Chosen:** a synchronous store · **Where:** [`usage_event_writer.py:70`](../../../backend/shared/metering/src/erp_metering/storage/usage_event/usage_event_writer.py#L70) · **Source:** D593, reviewer

| Option | For | Against |
| --- | --- | --- |
| ✅ Synchronous, `asyncio.to_thread` for the writer, `run_sync` for an asynchronous service | D593 says so; the event loop is not blocked | Both paths are tested |
| An asynchronous store | Natural for an asynchronous service | Not what D593 says |

**Trade-off:** a thread per write in the usage event writer.

**Revisit when:** D593 changes.

## <a id="d7"></a>D7: PostgreSQL for the tests

**Chosen:** the image pinned in the Compose file, through Docker · **Where:** [`postgres_container.py:188`](../../../backend/shared/testing/src/erp_testing/postgres/postgres_container.py#L188) · **Source:** the person's approval at 17:48, in [PROGRESS.md](PROGRESS.md)

| Option | For | Against |
| --- | --- | --- |
| ✅ Docker container | Same locally and in CI, with no skip | The tests fail without Docker; the README command needs `--all-packages` |
| Local PostgreSQL programs | No Docker | The old helper, removed |

**Trade-off:** the change reaches `erp_testing` and `erp_models.testing`, outside the first scope (follow-up 6).

**Revisit when:** a machine without Docker must run the tests.

## <a id="d8"></a>D8: Type of the stored row

**Chosen:** `NamedTuple` in `erp_outbox` · **Where:** [`outbox_event.py`](../../../backend/shared/outbox/src/erp_outbox/storage/outbox_event/outbox_event.py) · **Source:** reviewer's accepted assumption

| Option | For | Against |
| --- | --- | --- |
| ✅ `NamedTuple` | The row never leaves the library | Not shareable |
| A model of `erp_models` | The shared place for models | Not needed for an internal row |

**Trade-off:** none outside the library.

**Revisit when:** another package needs the row.

## 📝 Assumptions behind the choices

- 1,000 events per batch, one batch per pass: supports [D1](#d1).
- A relay that fails mid-batch may republish: supports [D2](#d2).
- A relay that finds the lock taken returns at once: supports [D3](#d3).
- The relay deletes the old events: supports [D4](#d4).
- The store creates its table, no migration: supports [D5](#d5).
- The outbox stays synchronous: supports [D6](#d6).
- Docker for every PostgreSQL test: supports [D7](#d7).
- `OutboxEvent` is a `NamedTuple`, constraint names chosen in the code: supports [D8](#d8).
