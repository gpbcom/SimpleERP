# Graph Report - metering

## Corpus Check
- 9 files · ~1,853 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 85 nodes · 118 edges · 16 communities (0 shown, 16 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UsageEventWriter
- MeteringClient
- MeteringServerRepository

## God Nodes (most connected - your core abstractions)
1. `MeteringServerRepository` - 12 edges
2. `MeteringClient` - 10 edges
3. `UsageEventWriter` - 8 edges
4. `The client every paid call goes through: check, reserve, call, settle, emit.…` - 1 edges
5. `Keep the server and the event writer. Args: server (MeteringServerRepository):…` - 1 edges
6. `Stop a call that meets a spent budget, unless it is a legal duty. Args:…` - 1 edges
7. `Check the budget and reserve the estimated cost. Args: paid_call (PaidCall):…` - 1 edges
8. `Release a reservation after a failed call, without ever raising. Args:…` - 1 edges
9. `Settle a reservation with the real cost, without ever raising. Args:…` - 1 edges
10. `Make one paid call under the metering flow. Args: paid_call (PaidCall): The…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `MeteringClient` --uses--> `MeteringServerRepository`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/storage/metering_server/metering_server.py
- `MeteringClient` --uses--> `UsageEventWriter`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/storage/usage_event/usage_event_writer.py

## Import Cycles
- None detected.

## Communities (16 total, 16 thin omitted)

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MeteringServerRepository` connect `MeteringServerRepository` to `metering_client.py`, `UsageEventWriter`, `MeteringClient`, `.__init__`, `.check_budget`, `._unsupported`, `.reserve`, `._send`, `.settle`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MeteringClient` (e.g. with `MeteringServerRepository` and `UsageEventWriter`) actually correct?**
  _`MeteringClient` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `metering_client.py` be split into smaller, more focused modules?**
  _Cohesion score 0.14285714285714285 - nodes in this community are weakly interconnected._
- **Why does `UsageEventWriter` connect `UsageEventWriter` to `metering_client.py`, `MeteringClient`?**
  _High betweenness centrality (0.217) - this node is a cross-community bridge._
- **Should `UsageEventWriter` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `MeteringClient` connect `MeteringClient` to `metering_client.py`, `UsageEventWriter`, `MeteringServerRepository`?**
  _High betweenness centrality (0.208) - this node is a cross-community bridge._