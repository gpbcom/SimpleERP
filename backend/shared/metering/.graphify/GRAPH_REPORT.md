# Graph Report - metering

## Corpus Check
- 12 files · ~2,156 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 103 nodes · 142 edges · 23 communities (0 shown, 23 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.89)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UsageEventWriter
- MeteringClient
- MeteringServerRepository
- MeteringServerReadOptions

## God Nodes (most connected - your core abstractions)
1. `MeteringServerRepository` - 15 edges
2. `MeteringClient` - 10 edges
3. `UsageEventWriter` - 8 edges
4. `MeteringServerReadOptions` - 6 edges
5. `The client every paid call goes through: check, reserve, call, settle, emit.…` - 1 edges
6. `Keep the server and the event writer. Args: server (MeteringServerRepository):…` - 1 edges
7. `Stop a call that meets a spent budget, unless it is a legal duty. Args:…` - 1 edges
8. `Check the budget and reserve the estimated cost. Args: paid_call (PaidCall):…` - 1 edges
9. `Release a reservation after a failed call, without ever raising. Args:…` - 1 edges
10. `Settle a reservation with the real cost, without ever raising. Args:…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `MeteringClient` --uses--> `MeteringServerRepository`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/storage/metering_server/metering_server.py
- `MeteringClient` --uses--> `UsageEventWriter`  [INFERRED]
  src/erp_metering/service/metering/metering_client.py → src/erp_metering/storage/usage_event/usage_event_writer.py
- `MeteringServerRepository` --uses--> `MeteringServerReadOptions`  [INFERRED]
  src/erp_metering/storage/metering_server/metering_server.py → src/erp_metering/storage/metering_server/internals/metering_server/read.py

## Import Cycles
- None detected.

## Communities (23 total, 23 thin omitted)

## Knowledge Gaps
- **23 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MeteringServerRepository` connect `MeteringServerRepository` to `UsageEventWriter`, `MeteringClient`, `metering_server.py`, `metering_client.py`, `.update`, `.read`, `.__init__`, `._send`, `.list`, `._failure`, `.create`, `MeteringServerReadOptions`?**
  _High betweenness centrality (0.380) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MeteringServerRepository` (e.g. with `MeteringClient` and `MeteringServerReadOptions`) actually correct?**
  _`MeteringServerRepository` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `UsageEventWriter` be split into smaller, more focused modules?**
  _Cohesion score 0.125 - nodes in this community are weakly interconnected._
- **Why does `UsageEventWriter` connect `UsageEventWriter` to `MeteringClient`, `usage_event_writer.py`, `metering_client.py`?**
  _High betweenness centrality (0.191) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MeteringClient` (e.g. with `MeteringServerRepository` and `UsageEventWriter`) actually correct?**
  _`MeteringClient` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `MeteringClient` connect `MeteringClient` to `UsageEventWriter`, `metering_client.py`, `MeteringServerRepository`?**
  _High betweenness centrality (0.176) - this node is a cross-community bridge._