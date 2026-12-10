# Graph Report - testing

## Corpus Check
- 24 files · ~5,277 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 262 nodes · 388 edges · 24 communities (2 shown, 22 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 17 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- testing_plugin.py
- StandInHandler
- synthetic_company_context.py
- LogCapture
- StandInServer
- UserBuilder
- erp_testing/stand_in/stand_in_server.py
- SyntheticCompanyContext
- StandInServerFactory
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `StandInServer` - 20 edges
2. `TestingPlugin` - 18 edges
3. `PostgresContainer` - 18 edges
4. `StandInHandler` - 18 edges
5. `LogCapture` - 14 edges
6. `PostgresContainerFactory` - 10 edges
7. `StandInHttpServer` - 10 edges
8. `UserBuilder` - 10 edges
9. `SyntheticCompanyContext` - 9 edges
10. `StandInServerFactory` - 9 edges

## Surprising Connections (you probably didn't know these)
- `TestingPlugin` --uses--> `SyntheticCompanyContext`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/context/synthetic_company_context.py
- `StandInServerFactory` --uses--> `StandInServer`  [INFERRED]
  src/erp_testing/factories/stand_in/stand_in_server.py → src/erp_testing/stand_in/stand_in_server.py
- `TestingPlugin` --uses--> `StandInServerFactory`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/factories/stand_in/stand_in_server.py
- `TestingPlugin` --uses--> `LogCapture`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/logs/log_capture.py
- `TestingPlugin` --uses--> `StandInServer`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/stand_in/stand_in_server.py

## Import Cycles
- None detected.

## Communities (24 total, 22 thin omitted)

### Community 0 - "testing_plugin.py"
Cohesion: 0.09
Nodes (3): PostgresContainerFactory, TestingPlugin, PostgresContainer

### Community 11 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StandInServer` connect `StandInServer` to `testing_plugin.py`, `StandInHandler`, `UserBuilder`, `erp_testing/stand_in/stand_in_server.py`, `StandInServerFactory`?**
  _High betweenness centrality (0.273) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `testing_plugin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.08571428571428572 - nodes in this community are weakly interconnected._
- **Why does `TestingPlugin` connect `testing_plugin.py` to `LogCapture`, `StandInServer`, `UserBuilder`, `SyntheticCompanyContext`, `StandInServerFactory`?**
  _High betweenness centrality (0.247) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `TestingPlugin` (e.g. with `SyntheticCompanyContext` and `PostgresContainerFactory`) actually correct?**
  _`TestingPlugin` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `StandInHandler` be split into smaller, more focused modules?**
  _Cohesion score 0.09885057471264368 - nodes in this community are weakly interconnected._
- **Why does `StandInHandler` connect `StandInHandler` to `StandInServer`, `erp_testing/stand_in/stand_in_server.py`?**
  _High betweenness centrality (0.183) - this node is a cross-community bridge._