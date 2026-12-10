# Graph Report - shared

## Corpus Check
- 110 files · ~19,176 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 943 nodes · 1414 edges · 121 communities (15 shown, 106 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 73 edges (avg confidence: 0.92)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Runnable
- app_config_loader.py
- country_rules.py
- erp_testing/postgres/postgres_test_server.py
- LogCapture
- PostgresTestServer
- BaseService
- BaseRepository
- MeteringServerRepository
- rights.py
- TestingPlugin
- .__call__
- api/company_context/company_context.py
- StandInHandler
- SqliteOutboxStore
- StandInServer
- LoggingSetup
- OutboxStore
- user_builder.py
- MeteringClient
- SyntheticCompanyContext
- OutboxRelay
- CompanyContextService
- LogContext
- logger.yaml
- Publisher
- testing_plugin.py
- erp_testing/stand_in/stand_in_server.py
- UsageEventWriter
- .__call__
- entries
- file
- file
- json
- UserBuilder
- typing
- CompanyContextMiddleware
- log_colors
- ContextFilter
- console
- console
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 22 edges
2. `PostgresTestServer` - 20 edges
3. `StandInServer` - 20 edges
4. `TestingPlugin` - 18 edges
5. `StandInHandler` - 18 edges
6. `LogContext` - 15 edges
7. `OutboxStore` - 15 edges
8. `Runnable` - 14 edges
9. `OutboxRelay` - 14 edges
10. `LogCapture` - 14 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `CompanyContextService`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/company_context/company_context.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/request_context/request_context.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py
- `HelperFactory` --uses--> `Runnable`  [INFERRED]
  testing/src/erp_testing/factories/helper.py → lifecycle/src/erp_lifecycle/runnables/runnable.py
- `MeteringServerRepository` --uses--> `LogContext`  [INFERRED]
  metering/src/erp_metering/storage/metering_server/metering_server.py → logging/src/erp_logging/context/log_context.py

## Import Cycles
- None detected.

## Communities (121 total, 106 thin omitted)

### Community 0 - "Runnable"
Cohesion: 0.06
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 2 - "country_rules.py"
Cohesion: 0.05
Nodes (3): CountryRules, CountryPackRepository, JsonLinesFormatter

### Community 9 - "rights.py"
Cohesion: 0.14
Nodes (3): RightsGuard, Policy, RightsService

### Community 12 - "api/company_context/company_context.py"
Cohesion: 0.18
Nodes (3): ProblemBuilder, ProblemResponse, RefusalHandler

### Community 22 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 25 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 28 - "testing_plugin.py"
Cohesion: 0.29
Nodes (3): HelperFactory, PostgresTestServerFactory, StandInServerFactory

### Community 38 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 41 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 42 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 43 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 49 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 52 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 53 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 54 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **106 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `.peek`, `.bind`, `rights.py`, `api/company_context/company_context.py`, `typing`, `CompanyContextMiddleware`, `SyntheticCompanyContext`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `Runnable` be split into smaller, more focused modules?**
  _Cohesion score 0.05782312925170068 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `PostgresTestServer` to `Runnable`, `TestingPlugin`, `erp_testing/postgres/postgres_test_server.py`, `testing_plugin.py`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06290471785383904 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `Runnable`, `TestingPlugin`, `StandInHandler`, `testing_plugin.py`, `erp_testing/stand_in/stand_in_server.py`, `.__init__`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._