# Graph Report - outbox

## Corpus Check
- 16 files · ~1,811 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 99 nodes · 142 edges · 16 communities (0 shown, 16 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- SqliteOutboxStore
- OutboxStore
- Publisher
- OutboxRelay
- SqliteRelayFactory

## God Nodes (most connected - your core abstractions)
1. `OutboxRelay` - 14 edges
2. `OutboxStore` - 13 edges
3. `Publisher` - 12 edges
4. `SqliteOutboxStore` - 12 edges
5. `SqliteRelayFactory` - 8 edges
6. `RelayFactory` - 6 edges
7. `RecordingPublisher` - 5 edges
8. `Abstract factory that builds the outbox relay. Attributes: logger (Logger):…` - 1 edges
9. `Build relays that read the outbox of a SQLite database. Attributes:…` - 1 edges
10. `Create the factory. Args: database_path (Path): The database file the relays…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `RelayFactory` --uses--> `OutboxRelay`  [INFERRED]
  src/erp_outbox/service/factories/relay_factory.py → src/erp_outbox/service/outbox_relays/outbox_relay.py
- `SqliteRelayFactory` --uses--> `OutboxRelay`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/service/outbox_relays/outbox_relay.py
- `SqliteRelayFactory` --uses--> `Publisher`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/storage/publishers/publisher.py
- `SqliteRelayFactory` --uses--> `SqliteOutboxStore`  [INFERRED]
  src/erp_outbox/service/factories/sqlite/sqlite_relay_factory.py → src/erp_outbox/storage/sqlite/sqlite_outbox.py
- `OutboxRelay` --uses--> `OutboxStore`  [INFERRED]
  src/erp_outbox/service/outbox_relays/outbox_relay.py → src/erp_outbox/storage/outbox.py

## Import Cycles
- None detected.

## Communities (16 total, 16 thin omitted)

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SqliteOutboxStore` connect `SqliteOutboxStore` to `OutboxStore`, `sqlite_relay_factory.py`, `SqliteRelayFactory`?**
  _High betweenness centrality (0.304) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `OutboxRelay` (e.g. with `RelayFactory` and `SqliteRelayFactory`) actually correct?**
  _`OutboxRelay` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `SqliteOutboxStore` be split into smaller, more focused modules?**
  _Cohesion score 0.13450292397660818 - nodes in this community are weakly interconnected._
- **Why does `OutboxStore` connect `OutboxStore` to `SqliteOutboxStore`, `sqlite_relay_factory.py`, `OutboxRelay`?**
  _High betweenness centrality (0.283) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Publisher` (e.g. with `SqliteRelayFactory` and `OutboxRelay`) actually correct?**
  _`Publisher` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Why does `Publisher` connect `Publisher` to `sqlite_relay_factory.py`, `OutboxRelay`, `SqliteRelayFactory`, `.publish`?**
  _High betweenness centrality (0.232) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `SqliteRelayFactory` (e.g. with `OutboxRelay` and `Publisher`) actually correct?**
  _`SqliteRelayFactory` has 3 INFERRED edges - model-reasoned connections that need verification._