# Graph Report - outbox

## Corpus Check
- 18 files · ~3,363 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 133 nodes · 191 edges · 17 communities (1 shown, 16 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 9 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- OutboxStore
- PostgresOutboxStore
- Publisher
- OutboxRelay

## God Nodes (most connected - your core abstractions)
1. `PostgresOutboxStore` - 20 edges
2. `OutboxStore` - 19 edges
3. `OutboxRelay` - 15 edges
4. `Publisher` - 12 edges
5. `OutboxEvent` - 9 edges
6. `PostgresRelayFactory` - 8 edges
7. `RelayFactory` - 6 edges
8. `RecordingPublisher` - 5 edges
9. `Build relays that read the outbox of a schema of a PostgreSQL database.…` - 1 edges
10. `Create the factory and its store. Args: database_url (str): The URL of the…` - 1 edges

## Surprising Connections (you probably didn't know these)
- `PostgresRelayFactory` --uses--> `OutboxRelay`  [INFERRED]
  src/erp_outbox/service/factories/postgres/postgres_relay.py → src/erp_outbox/service/outbox_relay/outbox_relay.py
- `PostgresRelayFactory` --uses--> `PostgresOutboxStore`  [INFERRED]
  src/erp_outbox/service/factories/postgres/postgres_relay.py → src/erp_outbox/storage/postgres/postgres_outbox.py
- `RelayFactory` --uses--> `OutboxRelay`  [INFERRED]
  src/erp_outbox/service/factories/relay.py → src/erp_outbox/service/outbox_relay/outbox_relay.py
- `OutboxRelay` --uses--> `OutboxStore`  [INFERRED]
  src/erp_outbox/service/outbox_relay/outbox_relay.py → src/erp_outbox/storage/outbox.py
- `OutboxRelay` --uses--> `Publisher`  [INFERRED]
  src/erp_outbox/service/outbox_relay/outbox_relay.py → src/erp_outbox/storage/publisher/publisher.py

## Import Cycles
- None detected.

## Communities (17 total, 16 thin omitted)

### Community 2 - "Publisher"
Cohesion: 0.16
Nodes (4): PostgresRelayFactory, RelayFactory, Publisher, RecordingPublisher

## Knowledge Gaps
- **16 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PostgresOutboxStore` connect `PostgresOutboxStore` to `OutboxStore`, `Publisher`, `postgres_outbox.py`?**
  _High betweenness centrality (0.360) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `PostgresOutboxStore` (e.g. with `PostgresRelayFactory` and `OutboxEvent`) actually correct?**
  _`PostgresOutboxStore` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `OutboxStore` be split into smaller, more focused modules?**
  _Cohesion score 0.09247311827956989 - nodes in this community are weakly interconnected._
- **Why does `OutboxStore` connect `OutboxStore` to `PostgresOutboxStore`, `Publisher`, `OutboxRelay`, `postgres_outbox.py`?**
  _High betweenness centrality (0.338) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `OutboxStore` (e.g. with `OutboxRelay` and `OutboxEvent`) actually correct?**
  _`OutboxStore` has 2 INFERRED edges - model-reasoned connections that need verification._
- **Should `PostgresOutboxStore` be split into smaller, more focused modules?**
  _Cohesion score 0.0896551724137931 - nodes in this community are weakly interconnected._
- **Why does `OutboxRelay` connect `OutboxRelay` to `OutboxStore`, `Publisher`?**
  _High betweenness centrality (0.181) - this node is a cross-community bridge._