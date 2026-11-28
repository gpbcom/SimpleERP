# Graph Report - metering

## Corpus Check
- 54 files · ~4,639 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 240 nodes · 506 edges · 22 communities (6 shown, 16 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- PaidCall
- calls/exceptions/__init__.py
- usage_event.py
- SEInvalidUsageEventException
- SEInvalidSettlementException
- metering/exceptions/__init__.py
- UsageEvent
- SEInvalidReservationException
- erp_models_exceptions
- UsageEventWriter

## God Nodes (most connected - your core abstractions)
1. `PaidCall` - 22 edges
2. `SEInvalidPaidCallException` - 20 edges
3. `MeteringServerRepository` - 16 edges
4. `SEInvalidUsageEventException` - 15 edges
5. `UsageEvent` - 15 edges
6. `MeteringClient` - 13 edges
7. `SEMeteringError` - 12 edges
8. `Settlement` - 11 edges
9. `SEInvalidSettlementException` - 9 edges
10. `UsageEventWriter` - 9 edges

## Surprising Connections (you probably didn't know these)
- `MeteringServerRepository` --uses--> `BudgetCheck`  [INFERRED]
  src/erp_metering/storage/servers/metering_server_repository.py → src/erp_metering/models/calls/budget_check.py
- `UsageEvent` --uses--> `PaidCall`  [INFERRED]
  src/erp_metering/models/events/usage_event.py → src/erp_metering/models/calls/paid_call.py
- `MeteringServerRepository` --uses--> `Reservation`  [INFERRED]
  src/erp_metering/storage/servers/metering_server_repository.py → src/erp_metering/models/calls/reservation.py
- `MeteringClient` --uses--> `UsageEvent`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/models/events/usage_event.py
- `UsageEventWriter` --uses--> `UsageEvent`  [INFERRED]
  src/erp_metering/storage/events/usage_event_writer.py → src/erp_metering/models/events/usage_event.py

## Import Cycles
- None detected.

## Communities (22 total, 16 thin omitted)

### Community 0 - "PaidCall"
Cohesion: 0.09
Nodes (4): PaidCall, Settlement, MeteringClient, MeteringServerRepository

### Community 1 - "calls/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 3 - "SEInvalidUsageEventException"
Cohesion: 0.23
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 5 - "SEInvalidSettlementException"
Cohesion: 0.18
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 6 - "metering/exceptions/__init__.py"
Cohesion: 0.24
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 8 - "SEInvalidReservationException"
Cohesion: 0.18
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PaidCall` connect `PaidCall` to `usage_event.py`, `field_validator`, `UsageEvent`?**
  _High betweenness centrality (0.202) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PaidCall` (e.g. with `UsageEvent` and `MeteringClient`) actually correct?**
  _`PaidCall` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `PaidCall` be split into smaller, more focused modules?**
  _Cohesion score 0.08771929824561403 - nodes in this community are weakly interconnected._
- **Why does `MeteringServerRepository` connect `PaidCall` to `SEInvalidReservationException`, `usage_event.py`, `.__init__`?**
  _High betweenness centrality (0.118) - this node is a cross-community bridge._
- **Are the 5 inferred relationships involving `MeteringServerRepository` (e.g. with `MeteringClient` and `BudgetCheck`) actually correct?**
  _`MeteringServerRepository` has 5 INFERRED edges - model-reasoned connections that need verification._
- **Why does `UsageEvent` connect `UsageEvent` to `PaidCall`, `usage_event.py`, `UsageEventWriter`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `UsageEvent` (e.g. with `PaidCall` and `MeteringClient`) actually correct?**
  _`UsageEvent` has 3 INFERRED edges - model-reasoned connections that need verification._