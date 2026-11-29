# Graph Report - testing

## Corpus Check
- 52 files · ~10,177 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 506 nodes · 964 edges · 41 communities (9 shown, 32 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 40 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- synthetic/exceptions/__init__.py
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- SyntheticCompany
- PostgresTestServer
- PostgresConnection
- testing_plugin.py
- StandInHandler
- SEInvalidStandInRouteException
- SyntheticCatalog
- LogCapture
- StandInServer
- stand_in_server.py
- PostgresBinaries
- TestingPlugin
- SEStandInServerError
- StandInHttpServer
- synthetic.yaml
- UserBuilder
- StandInRoute

## God Nodes (most connected - your core abstractions)
1. `StandInServer` - 24 edges
2. `SyntheticCatalog` - 23 edges
3. `PostgresTestServer` - 22 edges
4. `StandInHandler` - 21 edges
5. `TestingPlugin` - 20 edges
6. `PostgresServerConfig` - 19 edges
7. `SyntheticCompany` - 15 edges
8. `LogCapture` - 14 edges
9. `HttpMethod` - 14 edges
10. `StandInRoute` - 14 edges

## Surprising Connections (you probably didn't know these)
- `PostgresTestServerFactory` --uses--> `PostgresTestServer`  [INFERRED]
  src/erp_testing/factories/postgres/postgres_test_server_factory.py → src/erp_testing/postgres/postgres_test_server.py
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

## Communities (41 total, 32 thin omitted)

### Community 0 - "synthetic/exceptions/__init__.py"
Cohesion: 0.07
Nodes (18): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+10 more)

### Community 1 - "postgres/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 2 - "stand_in/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod (+1 more)

### Community 5 - "PostgresConnection"
Cohesion: 0.12
Nodes (6): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, PostgresConnection

### Community 6 - "testing_plugin.py"
Cohesion: 0.14
Nodes (4): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig

### Community 8 - "SEInvalidStandInRouteException"
Cohesion: 0.13
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 9 - "SyntheticCatalog"
Cohesion: 0.16
Nodes (3): SyntheticCatalog, CompanyBuilder, SyntheticBuilder

### Community 16 - "SEStandInServerError"
Cohesion: 0.21
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 19 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **32 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StandInServer` connect `StandInServer` to `testing_plugin.py`, `StandInHandler`, `stand_in_server.py`, `TestingPlugin`, `SEStandInServerError`, `StandInHttpServer`, `StandInRoute`?**
  _High betweenness centrality (0.162) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `synthetic/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07372549019607844 - nodes in this community are weakly interconnected._
- **Why does `TestingPlugin` connect `TestingPlugin` to `PostgresTestServer`, `testing_plugin.py`, `SyntheticCatalog`, `LogCapture`, `StandInServer`, `UserBuilder`, `.__init__`?**
  _High betweenness centrality (0.125) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SyntheticCatalog` (e.g. with `SyntheticUser` and `TestingPlugin`) actually correct?**
  _`SyntheticCatalog` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `postgres/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07878787878787878 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `PostgresTestServer` to `postgres/exceptions/__init__.py`, `PostgresConnection`, `testing_plugin.py`, `PostgresBinaries`, `TestingPlugin`?**
  _High betweenness centrality (0.106) - this node is a cross-community bridge._