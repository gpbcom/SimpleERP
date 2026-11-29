# Graph Report - metering

## Corpus Check
- 27 files · ~4,201 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 213 nodes · 408 edges · 21 communities (5 shown, 16 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- PaidCall
- calls/exceptions/__init__.py
- UsageEvent
- metering/exceptions/__init__.py
- Reservation
- UsageEventWriter
- Settlement
- BudgetCheck

## God Nodes (most connected - your core abstractions)
1. `PaidCall` - 22 edges
2. `MeteringServerRepository` - 16 edges
3. `UsageEvent` - 15 edges
4. `MeteringClient` - 13 edges
5. `SEInvalidPaidCallException` - 12 edges
6. `Settlement` - 11 edges
7. `SEInvalidUsageEventException` - 9 edges
8. `UsageEventWriter` - 9 edges
9. `SEMeteringError` - 8 edges
10. `BudgetCheck` - 7 edges

## Surprising Connections (you probably didn't know these)
- `MeteringServerRepository` --uses--> `BudgetCheck`  [INFERRED]
  src/erp_metering/storage/servers/metering_server_repository.py → src/erp_metering/models/calls/budget_check.py
- `UsageEvent` --uses--> `PaidCall`  [INFERRED]
  src/erp_metering/models/events/usage_event.py → src/erp_metering/models/calls/paid_call.py
- `MeteringServerRepository` --uses--> `Reservation`  [INFERRED]
  src/erp_metering/storage/servers/metering_server_repository.py → src/erp_metering/models/calls/reservation.py
- `MeteringClient` --uses--> `Settlement`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/models/calls/settlement.py
- `MeteringServerRepository` --uses--> `Settlement`  [INFERRED]
  src/erp_metering/storage/servers/metering_server_repository.py → src/erp_metering/models/calls/settlement.py

## Import Cycles
- None detected.

## Communities (21 total, 16 thin omitted)

### Community 0 - "PaidCall"
Cohesion: 0.09
Nodes (3): PaidCall, MeteringClient, MeteringServerRepository

### Community 1 - "calls/exceptions/__init__.py"
Cohesion: 0.10
Nodes (13): SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty (+5 more)

### Community 2 - "UsageEvent"
Cohesion: 0.11
Nodes (7): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent

### Community 5 - "metering/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 6 - "Reservation"
Cohesion: 0.17
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PaidCall` connect `PaidCall` to `UsageEvent`, `usage_event.py`, `field_validator`?**
  _High betweenness centrality (0.223) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PaidCall` (e.g. with `UsageEvent` and `MeteringClient`) actually correct?**
  _`PaidCall` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `PaidCall` be split into smaller, more focused modules?**
  _Cohesion score 0.09365079365079365 - nodes in this community are weakly interconnected._
- **Why does `MeteringServerRepository` connect `PaidCall` to `usage_event.py`, `Reservation`, `Settlement`, `BudgetCheck`, `.__init__`?**
  _High betweenness centrality (0.135) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `MeteringServerRepository` (e.g. with `MeteringClient` and `BudgetCheck`) actually correct?**
  _`MeteringServerRepository` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Should `calls/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.10338680926916222 - nodes in this community are weakly interconnected._
- **Why does `UsageEvent` connect `UsageEvent` to `PaidCall`, `usage_event.py`, `UsageEventWriter`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._