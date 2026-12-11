# Graph Report - metering

## Corpus Check
- 9 files · ~1,873 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 86 nodes · 118 edges · 19 communities (0 shown, 19 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.88)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- MeteringClient
- UsageEventWriter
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

## Communities (19 total, 19 thin omitted)

## Knowledge Gaps
- **19 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `MeteringServerRepository` connect `MeteringServerRepository` to `MeteringClient`, `UsageEventWriter`, `metering_server.py`, `metering_client.py`, `.__init__`, `.check_budget`, `._unsupported`, `.reserve`, `._send`, `.settle`?**
  _High betweenness centrality (0.349) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `MeteringClient` (e.g. with `MeteringServerRepository` and `UsageEventWriter`) actually correct?**
  _`MeteringClient` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `UsageEventWriter` connect `UsageEventWriter` to `MeteringClient`, `usage_event_writer.py`, `metering_client.py`, `.__init__`?**
  _High betweenness centrality (0.231) - this node is a cross-community bridge._
- **Why does `MeteringClient` connect `MeteringClient` to `UsageEventWriter`, `metering_client.py`, `MeteringServerRepository`?**
  _High betweenness centrality (0.214) - this node is a cross-community bridge._