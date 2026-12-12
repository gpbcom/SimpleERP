<p align="center">
  <h1 align="center">📏 erp_metering</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="httpx" src="https://img.shields.io/badge/HTTP-httpx-2E8B57">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_metering</b> is the <b>metering client</b> through which every <b>paid call</b> of SimpleERP goes. It
  <b>checks the budget</b>, <b>reserves</b> the cost, makes the call, <b>settles</b> the real cost and writes one
  <b>usage event</b>. A spent budget stops new paid calls, <b>except those a legal duty needs</b>.
</p>

> [!NOTE]
> **Status:** built by [T0.11](../../../docs/tickets/T0.11/TICKET.md), the client only. The **metering server** that
> holds the budgets and answers the four routes is not built here: the tests use a stand-in server. The budgets, their
> thresholds and their screens belong to [F22](../../../docs/specs/02-functional/f22-unified-cost-management/README.md),
> and the list of legal duties comes from the country pack, which this library never reads. T1.54 moves the usage
> events to the PostgreSQL outbox, as [D593](../../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
> T1.50 adds the `INFO` log of each route and the `X-Request-ID` header, as [D589](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md).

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

`erp_metering` sits in `backend/shared/`, the service kit of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), with no business rule of its own
([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md)). It imports `erp_logging` for the request
context, `erp_models` and [`erp_outbox`](../outbox/README.md), and no service. Its public models are no longer in the library: they live in the shared models of [`erp_models`](../../models/README.md) (D576), so that every service and plugin reads the same contract. A service wraps each paid call (an AI model, a connector, a
hosted service) in `MeteringClient.call`.

| Delivers | Specification |
| --- | --- |
| One library every paid call goes through: budget check, reservation, call, settlement, usage event | [TC-21](../../../docs/specs/03-technical/challenges/tc-21-metering-every-paid-call.md), [Architecture](../../../docs/technical/architecture/architecture.md) |
| A stop at 100 % of a budget, legal duties kept | [BR-F22-06](../../../docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md), [D398](../../../docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md) |
| One usage event per settled call, through the outbox | [D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md) |

## 💼 Business logic

- **Every paid call is metered.** There is one door, so a company's cost report ([F22](../../../docs/specs/02-functional/f22-unified-cost-management/README.md))
  leaves out no call.
- **A budget is a real limit.** A call without legal duty is refused before it is made when the budget is spent, so no
  money is spent past it ([BR-F22-06](../../../docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md)).
- **A legal duty is never blocked.** A call flagged `legal_duty` goes on, with or without budget, and even when the
  metering server is unreachable. Its usage event is flagged `over_budget` when the budget was spent, and a warning is
  logged. A company never misses a legal deadline because of a budget.
- **Reserve first.** The estimated cost is reserved before the call, so parallel calls cannot all spend the same room.
  This is the conservative reading of the open question of
  [TC-21](../../../docs/specs/03-technical/challenges/tc-21-metering-every-paid-call.md), not a proven exact count.
- **Pay only for what was done.** A call that fails releases its reservation and writes no usage event.
- **No call goes unrecorded.** A usage event that cannot be written is raised to the caller.

## ⚙️ How it works

```mermaid
sequenceDiagram
    participant Caller as Service
    participant Client as MeteringClient
    participant Server as Metering server
    participant Outbox as Outbox
    Caller->>Client: call(paid_call, work)
    Client->>Server: POST /v1/budget-checks
    alt budget spent and no legal duty
        Client-->>Caller: SEMeteringBudgetExhaustedError, work never awaited
    else budget left, or legal duty
        Client->>Server: POST /v1/reservations
        Client->>Caller: await work()
        Client->>Server: POST /v1/reservations/{id}/settlement
        Client->>Outbox: metering.usage event
        Client-->>Caller: result of work
    end
```

One call of [`MeteringClient.call`](src/erp_metering/service/metering/metering_client.py), in this order:

1. **Check.** The client asks the server whether the budget of the [`PaidCall`](../../models/src/erp_models/schema/metering/paid_call.py)
   has room (`POST /v1/budget-checks`). A spent budget raises
   [`SEMeteringBudgetExhaustedError`](../../models/src/erp_models/exceptions/errors/metering_errors.py)
   unless the call has a legal duty, which is flagged `over_budget` and goes on.
2. **Reserve.** The estimated cost is reserved (`POST /v1/reservations`). A `409` is a refusal, treated like a spent
   budget.
3. **Unavailable server.** A call without legal duty is refused with `SEMeteringServerUnavailableError`. A legal-duty
   call runs with no reservation and a warning.
4. **Call.** The `work` coroutine runs and returns its result with its real cost, as a `Money` value. If it raises, the
   reservation is released (`DELETE /v1/reservations/{id}`), a warning is logged and the error is raised unchanged.
5. **Settle.** The real cost is sent (`POST /v1/reservations/{id}/settlement`). If the settlement fails, a warning is
   logged, and the call still returns its result and still writes its event.
6. **Emit.** [`UsageEventWriter`](src/erp_metering/storage/usage_event/usage_event_writer.py) wraps the
   [`UsageEvent`](../../models/src/erp_models/events/usage.py) in an `EventEnvelope` of type `metering.usage` and adds
   it to the [outbox](../outbox/README.md) in its own transaction, in the table `outbox_event` of the service's schema.
   The write runs in a worker thread, so the event loop is never blocked. An event that cannot be written raises
   [`SEMeteringUsageEventNotWrittenError`](../../models/src/erp_models/exceptions/errors/metering_errors.py). Only
   identifiers are logged, never the cost.

The HTTP side is the [`MeteringServerRepository`](src/erp_metering/storage/metering_server/metering_server.py), an
`httpx` client for the four routes. It is built on `BaseRepository` of `erp_entities` (D602), so its four steps are the
five repository operations: the budget check is `read`, the reservation is `create`, the settlement is `update` and the
release is `delete`. When a request is bound in the log context, its id goes to the metering server in
the `X-Request-ID` header, so one call can be traced across both servers ([D589](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)).
Every route logs an `INFO` line when it starts (`Start reading a budget check.`, `Start reserving for company ...`, `Start settling ...`,
`Start releasing ...`) and another when it succeeds, and the client logs the outcome of each paid call. Only ids and
outcomes are logged, never a cost.

| Method and path | Use |
| --- | --- |
| `POST /v1/budget-checks` | Asks whether the budget has room for the paid call |
| `POST /v1/reservations` | Reserves the cost, and answers `409` when refused |
| `POST /v1/reservations/{id}/settlement` | Settles the reservation with the real cost |
| `DELETE /v1/reservations/{id}` | Releases the reservation when the work fails |

## 🕸️ Code graph

![graphify graph of backend/shared/metering](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and
a dashed edge a link graphify inferred rather than read. Its most connected nodes are `MeteringServerRepository` (12 edges), `MeteringClient` (10 edges) and
`UsageEventWriter` (8 edges). Most of the other nodes are methods of these three classes and the Pydantic models they
use. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/metering
```

## 📁 Structure

```text
backend/shared/metering/
├── pyproject.toml                        # The uv package erp-metering (erp-logging, erp-models, erp-outbox, httpx, pydantic, sqlalchemy)
├── src/erp_metering/
│   ├── service/
│   │   └── metering/                     # MeteringClient, the flow of one paid call
│   └── storage/
│       ├── metering_server/              # MeteringServerRepository, the HTTP client of the server
│       └── usage_event/                  # UsageEventWriter, writes through the outbox
└── tests/                                # Mirrors src/erp_metering/, with the stand-in metering server (stand_in/stand_in_metering_server.py, stand_in_metering.py)
```

## 🚀 Usage

```python
paid_call = PaidCall(company_id=company_id, module="assistant", feature="summary", estimated_cost=estimate)
result = await client.call(paid_call, work)  # work returns (result, real cost)
```

`PaidCall` carries the company (a `CompanyId`), the module, the feature, an optional connector and user (a `UserId`),
the estimated cost and the `legal_duty` flag. The reservation and settlement ids are `RecordId` values, typed in
`erp_models` ([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).

| Failure | What the client does |
| --- | --- |
| The work raises | Releases the reservation, writes no event, raises the error unchanged |
| The server is unreachable, normal call | Refuses with `SEMeteringServerUnavailableError`, work never awaited |
| The server is unreachable, legal duty | Runs the work, writes one event with no reservation |
| The settlement fails | Returns the result and writes the event with the reservation id |
| The event cannot be written | Raises `SEMeteringUsageEventNotWrittenError` |

## ✅ Testing

```bash
uv run --all-packages pytest backend/shared/metering/tests -n 2
```

The outbox of the tests is a real PostgreSQL server. [`OutboxDatabase`](../outbox/tests/outbox_database/outbox_database.py)
starts it with Docker, from the image pinned in [`infra/compose/compose.yaml`](../../../infra/compose/compose.yaml), and
the tests fail when it cannot start.

The tests run against a real HTTP server on `127.0.0.1` with its budget held in memory, in
[`tests/stand_in/`](tests/stand_in/). The flows are in
[`tests/service/metering/metering_client/`](tests/service/metering/metering_client/): settled, failed, stopped at the
budget and unavailable server. The [`tests/storage/metering_server/`](tests/storage/metering_server/) tests check the
route logs and the forwarded `X-Request-ID` header.

## 📖 Related documentation

- [TC-21 Metering every paid call](../../../docs/specs/03-technical/challenges/tc-21-metering-every-paid-call.md) and
  [Architecture](../../../docs/technical/architecture/architecture.md), the design.
- [BR-F22-06](../../../docs/specs/02-functional/f22-unified-cost-management/business-rules/br-f22-06-stop-at-budget-legal-duties-kept.md)
  and [D398](../../../docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md), the stop and
  its exception.
- [D405](../../../docs/specs/06-decisions/technical/d405-architecture-and-scalability.md), the outbox.
- [T0.11 ticket](../../../docs/tickets/T0.11/TICKET.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
