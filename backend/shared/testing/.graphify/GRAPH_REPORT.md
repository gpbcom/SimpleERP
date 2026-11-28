# Graph Report - testing

## Corpus Check
- 104 files · ~10,895 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 558 nodes · 1118 edges · 43 communities (9 shown, 34 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 36 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- synthetic/exceptions/__init__.py
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- PostgresBinaries
- SEInvalidPostgresServerConfigException
- SyntheticCatalog
- SEInvalidStandInRequestException
- testing_plugin.py
- LogCapture
- StandInHandler
- SEInvalidStandInAnswerException
- SyntheticUser
- stand_in_server.py
- SyntheticCompany
- StandInServerFactory
- synthetic_company_context.py
- TestingPlugin
- StandInServer
- StandInHttpServer
- UserBuilder
- synthetic.yaml
- StandInAnswer
- StandInRoute

## God Nodes (most connected - your core abstractions)
1. `SyntheticCatalog` - 23 edges
2. `StandInServer` - 23 edges
3. `PostgresTestServer` - 22 edges
4. `TestingPlugin` - 20 edges
5. `StandInHandler` - 20 edges
6. `PostgresServerConfig` - 19 edges
7. `SEInvalidSyntheticCatalogException` - 16 edges
8. `SyntheticCompany` - 15 edges
9. `LogCapture` - 14 edges
10. `SyntheticUser` - 14 edges

## Surprising Connections (you probably didn't know these)
- `TestingPlugin` --uses--> `SyntheticCompanyContext`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/context/synthetic_company_context.py
- `TestingPlugin` --uses--> `PostgresTestServerFactory`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/factories/postgres/postgres_test_server_factory.py
- `StandInServerFactory` --uses--> `StandInServer`  [INFERRED]
  src/erp_testing/factories/stand_in/stand_in_server_factory.py → src/erp_testing/stand_in/stand_in_server.py
- `TestingPlugin` --uses--> `StandInServerFactory`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/factories/stand_in/stand_in_server_factory.py
- `TestingPlugin` --uses--> `LogCapture`  [INFERRED]
  src/erp_testing/plugin/testing_plugin.py → src/erp_testing/logs/log_capture.py

## Import Cycles
- None detected.

## Communities (43 total, 34 thin omitted)

### Community 0 - "synthetic/exceptions/__init__.py"
Cohesion: 0.06
Nodes (18): SESyntheticDataError, SESyntheticSectorUnknownError, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors (+10 more)

### Community 1 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (10): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+2 more)

### Community 2 - "stand_in/exceptions/__init__.py"
Cohesion: 0.09
Nodes (9): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 4 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.14
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 6 - "SEInvalidStandInRequestException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 7 - "testing_plugin.py"
Cohesion: 0.12
Nodes (3): PostgresTestServerFactory, PostgresServerConfig, PostgresTestServer

### Community 10 - "SEInvalidStandInAnswerException"
Cohesion: 0.16
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 13 - "SyntheticCompany"
Cohesion: 0.18
Nodes (3): SyntheticCompany, CompanyBuilder, SyntheticBuilder

### Community 21 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StandInServer` connect `StandInServer` to `stand_in/exceptions/__init__.py`, `testing_plugin.py`, `StandInHandler`, `stand_in_server.py`, `StandInServerFactory`, `TestingPlugin`, `StandInHttpServer`, `StandInAnswer`, `StandInRoute`?**
  _High betweenness centrality (0.140) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SyntheticCatalog` (e.g. with `SyntheticUser` and `TestingPlugin`) actually correct?**
  _`SyntheticCatalog` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `synthetic/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.061971830985915494 - nodes in this community are weakly interconnected._
- **Why does `TestingPlugin` connect `TestingPlugin` to `SyntheticCatalog`, `testing_plugin.py`, `LogCapture`, `SyntheticCompany`, `StandInServerFactory`, `synthetic_company_context.py`, `StandInServer`, `UserBuilder`?**
  _High betweenness centrality (0.104) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `postgres/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06349206349206349 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `testing_plugin.py` to `TestingPlugin`, `postgres/exceptions/__init__.py`, `PostgresBinaries`?**
  _High betweenness centrality (0.094) - this node is a cross-community bridge._