# Graph Report - shared

## Corpus Check
- 107 files · ~17,537 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 888 nodes · 1305 edges · 117 communities (12 shown, 105 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 69 edges (avg confidence: 0.91)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- Runnable
- StandInHandler
- erp_testing/postgres/postgres_test_server.py
- EnvironmentOverrides
- country_rules.py
- user_builder.py
- LogCapture
- BaseService
- BaseRepository
- testing_plugin.py
- TestingPlugin
- MeteringServerRepository
- SqliteOutboxStore
- RightsService
- LoggingSetup
- StandInServer
- OutboxStore
- OutboxRelay
- CompanyContextService
- erp_models_exceptions_errors
- ContextFilter
- logger.yaml
- MeteringClient
- Publisher
- api/company_context/company_context.py
- ProblemResponse
- UsageEventWriter
- SyntheticCompanyContext
- rights.py
- json_lines_formatter.py
- entries
- file
- file
- json
- UserBuilder
- typing
- LogContext
- log_colors
- console
- console
- synthetic.yaml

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

## Communities (117 total, 105 thin omitted)

### Community 0 - "Runnable"
Cohesion: 0.06
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 9 - "testing_plugin.py"
Cohesion: 0.16
Nodes (4): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresTestServer

### Community 17 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 22 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 35 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 37 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 38 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 39 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 46 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 47 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 48 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 49 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **105 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyContextService` connect `CompanyContextService` to `.bind`, `typing`, `erp_models_exceptions_errors`, `api/company_context/company_context.py`, `ProblemResponse`, `SyntheticCompanyContext`, `rights.py`, `.peek`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 6 INFERRED edges - model-reasoned connections that need verification._
- **Should `Runnable` be split into smaller, more focused modules?**
  _Cohesion score 0.05782312925170068 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `Runnable`, `testing_plugin.py`, `TestingPlugin`, `StandInHandler`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `PostgresTestServer` (e.g. with `PostgresTestServerFactory` and `TestingPlugin`) actually correct?**
  _`PostgresTestServer` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `StandInHandler` be split into smaller, more focused modules?**
  _Cohesion score 0.06382978723404255 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `testing_plugin.py` to `Runnable`, `erp_testing/postgres/postgres_test_server.py`, `TestingPlugin`, `._execute`, `.connection`, `.data_dir`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._