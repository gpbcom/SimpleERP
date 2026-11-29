# Graph Report - outbox

## Corpus Check
- 18 files · ~1,883 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 108 nodes · 164 edges · 18 communities (1 shown, 17 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- OutboxRelay
- SqliteOutboxStore
- outbox_relay.py
- Publisher
- SEOutboxStoreError
- SqliteRelayFactory

## God Nodes (most connected - your core abstractions)
1. `OutboxRelay` - 14 edges
2. `OutboxStore` - 13 edges
3. `Publisher` - 12 edges
4. `SqliteOutboxStore` - 12 edges
5. `SEOutboxStoreError` - 11 edges
6. `SqliteRelayFactory` - 8 edges
7. `SEOutboxError` - 6 edges
8. `RelayFactory` - 6 edges
9. `SEOutboxPublishError` - 5 edges
10. `RecordingPublisher` - 5 edges

## Surprising Connections (you probably didn't know these)
- `SqliteRelayFactory` --uses--> `OutboxRelay`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/service/relay/outbox_relay.py
- `SqliteRelayFactory` --uses--> `Publisher`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/storage/publishers/publisher.py
- `SqliteRelayFactory` --uses--> `SqliteOutboxStore`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/storage/sqlite/sqlite_outbox_store.py
- `OutboxRelay` --uses--> `OutboxStore`  [INFERRED]
  src/erp_outbox/service/relay/outbox_relay.py → src/erp_outbox/storage/outbox_store.py
- `OutboxRelay` --uses--> `Publisher`  [INFERRED]
  src/erp_outbox/service/relay/outbox_relay.py → src/erp_outbox/storage/publishers/publisher.py

## Import Cycles
- None detected.

## Communities (18 total, 17 thin omitted)

### Community 5 - "SEOutboxStoreError"
Cohesion: 0.31
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

## Knowledge Gaps
- **17 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `OutboxStore` connect `outbox_relay.py` to `OutboxRelay`, `SqliteOutboxStore`, `ConnectionT`?**
  _High betweenness centrality (0.260) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `OutboxRelay` (e.g. with `RelayFactory` and `SqliteRelayFactory`) actually correct?**
  _`OutboxRelay` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `OutboxRelay` be split into smaller, more focused modules?**
  _Cohesion score 0.13333333333333333 - nodes in this community are weakly interconnected._
- **Why does `SqliteOutboxStore` connect `SqliteOutboxStore` to `.__init__`, `outbox_relay.py`, `SqliteRelayFactory`?**
  _High betweenness centrality (0.228) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Publisher` (e.g. with `SqliteRelayFactory` and `OutboxRelay`) actually correct?**
  _`Publisher` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Publisher` connect `Publisher` to `OutboxRelay`, `outbox_relay.py`, `SqliteRelayFactory`, `.publish`?**
  _High betweenness centrality (0.223) - this node is a cross-community bridge._