# Graph Report - shared

## Corpus Check
- 107 files · ~17,537 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 888 nodes · 1305 edges · 127 communities (13 shown, 114 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 69 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- EnvironmentOverrides
- country_rules.py
- LogCapture
- user_builder.py
- BaseService
- BaseRepository
- LogContext
- StandInHandler
- MeteringServerRepository
- SqliteOutboxStore
- StandInServer
- RightsService
- CompanyContextService
- LoggingSetup
- PostgresBinaries
- OutboxStore
- testing_plugin.py
- SyntheticCompanyContext
- CompanyBuilder
- OutboxRelay
- logger.yaml
- MeteringClient
- Publisher
- ProblemResponse
- erp_testing/stand_in/stand_in_server.py
- UsageEventWriter
- erp_models_exceptions_errors
- rights.py
- entries
- AsyncRunnable
- Runnable
- file
- file
- json
- UserBuilder
- runnables/runnable.py
- typing
- factories/runnable.py
- log_colors
- console
- console
- synthetic.yaml
- HelperFactory

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 22 edges
2. `PostgresTestServer` - 20 edges
3. `StandInServer` - 20 edges
4. `TestingPlugin` - 18 edges
5. `StandInHandler` - 18 edges
6. `OutboxStore` - 15 edges
7. `Runnable` - 14 edges
8. `OutboxRelay` - 14 edges
9. `LogCapture` - 14 edges
10. `ProblemResponse` - 12 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `CompanyContextService`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/company_context/company_context.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/request_context/request_context.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py
- `HelperFactory` --uses--> `Runnable`  [INFERRED]
  testing/src/erp_testing/factories/helper.py → lifecycle/src/erp_lifecycle/runnables/runnable.py
- `UsageEventWriter` --uses--> `OutboxStore`  [INFERRED]
  metering/src/erp_metering/storage/usage_event/usage_event_writer.py → outbox/src/erp_outbox/storage/outbox.py

## Import Cycles
- None detected.

## Communities (127 total, 114 thin omitted)

### Community 1 - "country_rules.py"
Cohesion: 0.06
Nodes (3): CountryRules, CountryPackRepository, JsonLinesFormatter

### Community 12 - "CompanyContextService"
Cohesion: 0.13
Nodes (3): CompanyContextMiddleware, RightsGuard, CompanyContextService

### Community 16 - "testing_plugin.py"
Cohesion: 0.20
Nodes (3): PostgresTestServerFactory, TestingPlugin, PostgresTestServer

### Community 19 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 21 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 36 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 40 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 41 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 42 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 50 - "log_colors"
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
- **114 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `.bind`, `erp_models_exceptions_errors`, `typing`, `SyntheticCompanyContext`, `api/company_context/company_context.py`, `ProblemResponse`, `.__init__`, `.peek`, `rights.py`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `EnvironmentOverrides` be split into smaller, more focused modules?**
  _Cohesion score 0.06666666666666667 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `.__init__`, `.__init__`, `Runnable`, `StandInHandler`, `testing_plugin.py`, `CompanyBuilder`, `HelperFactory`, `erp_testing/stand_in/stand_in_server.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `country_rules.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05758582502768549 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `testing_plugin.py` to `.__init__`, `.connection`, `.data_dir`, `Runnable`, `PostgresBinaries`, `._execute`, `erp_testing/postgres/postgres_test_server.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._