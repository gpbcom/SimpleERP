# Graph Report - testing

## Corpus Check
- 25 files · ~5,762 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 282 nodes · 422 edges · 21 communities (3 shown, 18 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 18 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- testing_plugin.py
- StandInServer
- TestingPlugin
- PostgresTestServer
- StandInHandler
- LogCapture
- user_builder.py
- PostgresBinaries
- SyntheticCompanyContext
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `PostgresTestServer` - 20 edges
2. `StandInServer` - 20 edges
3. `TestingPlugin` - 18 edges
4. `StandInHandler` - 18 edges
5. `LogCapture` - 14 edges
6. `PostgresBinaries` - 11 edges
7. `StandInHttpServer` - 10 edges
8. `UserBuilder` - 10 edges
9. `SyntheticCompanyContext` - 9 edges
10. `PostgresTestServerFactory` - 9 edges

## Surprising Connections (you probably didn't know these)
- `TestingPlugin` --uses--> `SyntheticCompanyContext`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/context/synthetic_company_context.py
- `PostgresTestServerFactory` --uses--> `PostgresTestServer`  [INFERRED]
  src/erp_testing/factories/postgres/postgres_test_server_factory.py → src/erp_testing/postgres/postgres_test_server.py
- `TestingPlugin` --uses--> `PostgresTestServerFactory`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/factories/postgres/postgres_test_server_factory.py
- `TestingPlugin` --uses--> `StandInServerFactory`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/factories/stand_in/stand_in_server_factory.py
- `TestingPlugin` --uses--> `LogCapture`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/logs/log_capture.py

## Import Cycles
- None detected.

## Communities (21 total, 18 thin omitted)

### Community 0 - "testing_plugin.py"
Cohesion: 0.08
Nodes (3): HelperFactory, PostgresTestServerFactory, StandInHttpServer

### Community 2 - "TestingPlugin"
Cohesion: 0.09
Nodes (3): TestingPlugin, CompanyBuilder, UserBuilder

### Community 10 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **18 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StandInServer` connect `StandInServer` to `testing_plugin.py`, `TestingPlugin`, `StandInHandler`?**
  _High betweenness centrality (0.252) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `testing_plugin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08140610545790934 - nodes in this community are weakly interconnected._
- **Why does `TestingPlugin` connect `TestingPlugin` to `testing_plugin.py`, `StandInServer`, `PostgresTestServer`, `LogCapture`, `SyntheticCompanyContext`?**
  _High betweenness centrality (0.239) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `StandInServer` be split into smaller, more focused modules?**
  _Cohesion score 0.06451612903225806 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `PostgresTestServer` to `testing_plugin.py`, `TestingPlugin`, `PostgresBinaries`?**
  _High betweenness centrality (0.225) - this node is a cross-community bridge._