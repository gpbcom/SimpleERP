# Graph Report - shared

## Corpus Check
- 356 files · ~33,298 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1750 nodes · 3443 edges · 190 communities (47 shown, 143 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 126 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_config_loader.py
- testing_plugin.py
- UserContext
- CompanyContextService
- Runnable
- typing
- country_rules.py
- synthetic_user.py
- Problem
- SELoggingConfigInvalidError
- refusals/exceptions/__init__.py
- SEInvalidPaidCallException
- MeteringServerRepository
- SEInvalidRefusalCodeException
- StandInHandler
- rights_decision.py
- country_pack.py
- synthetic/exceptions/__init__.py
- PostgresTestServer
- SEInvalidUsageEventException
- postgres_test_server.py
- OutboxStore
- CompanyContextMiddleware
- erp_country_rules/models/exceptions/__init__.py
- erp_models_exceptions
- RuleVersion
- postgres/exceptions/__init__.py
- SyntheticCatalog
- SEInvalidContextConfigException
- pydantic
- metering/exceptions/__init__.py
- SEInvalidPostgresServerConfigException
- LogContext
- PaidCall
- UsageEvent
- PostgresConnection
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- StandInServer
- SEInvalidRequestContextException
- OutboxRelay
- PostgresServerConfig
- stand_in/exceptions/__init__.py
- PostgresBinaries
- StandInRoute
- RefusalCode
- SECountryRulesError
- Publisher
- stand_in_server.py
- SEStandInServerError
- ContextConfig
- SEInvalidRecordRefException
- SEInvalidRefusalCatalogException
- logger.yaml
- user_builder.py
- StandInAnswer
- StandInRequest
- SEInvalidSyntheticCompanyException
- BaseRepository
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- calls/exceptions/__init__.py
- SEInvalidReservationException
- SyntheticCompany
- context/exceptions/__init__.py
- BaseService
- SEOutboxStoreError
- UsageEventWriter
- entries
- file
- file
- json
- json_lines_formatter.py
- log_colors
- SESyntheticDataError
- console
- console
- synthetic.yaml

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 23 edges
2. `SyntheticCatalog` - 23 edges
3. `StandInServer` - 23 edges
4. `RequestContext` - 22 edges
5. `UserContext` - 22 edges
6. `PaidCall` - 22 edges
7. `PostgresTestServer` - 22 edges
8. `SEInvalidProblemException` - 20 edges
9. `Problem` - 20 edges
10. `SEInvalidPaidCallException` - 20 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `UserContext`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/models/context/user_context.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py
- `HelperFactory` --uses--> `Runnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/runnable.py
- `UsageEventWriter` --uses--> `OutboxStore`  [INFERRED]
  metering/src/erp_metering/storage/events/usage_event_writer.py → outbox/src/erp_outbox/storage/outbox_store.py
- `SyntheticCompanyContext` --uses--> `RequestContext`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/models/context/request_context.py

## Import Cycles
- None detected.

## Communities (190 total, 143 thin omitted)

### Community 0 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 1 - "testing_plugin.py"
Cohesion: 0.06
Nodes (7): HelperFactory, PostgresTestServerFactory, StandInServerFactory, LogCapture, TestingPlugin, CompanyBuilder, UserBuilder

### Community 2 - "UserContext"
Cohesion: 0.09
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 3 - "CompanyContextService"
Cohesion: 0.09
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 4 - "Runnable"
Cohesion: 0.07
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 5 - "typing"
Cohesion: 0.11
Nodes (6): ProblemBuilder, RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 6 - "country_rules.py"
Cohesion: 0.10
Nodes (5): CountryRulesConfig, CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 7 - "synthetic_user.py"
Cohesion: 0.10
Nodes (6): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticUser

### Community 8 - "Problem"
Cohesion: 0.08
Nodes (4): OperationNotSupportedHandler, ProblemResponse, RefusalHandler, Problem

### Community 9 - "SELoggingConfigInvalidError"
Cohesion: 0.10
Nodes (4): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 10 - "refusals/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 11 - "SEInvalidPaidCallException"
Cohesion: 0.17
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 12 - "MeteringServerRepository"
Cohesion: 0.11
Nodes (3): BudgetCheck, Reservation, MeteringServerRepository

### Community 13 - "SEInvalidRefusalCodeException"
Cohesion: 0.14
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 15 - "rights_decision.py"
Cohesion: 0.15
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 16 - "country_pack.py"
Cohesion: 0.16
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 17 - "synthetic/exceptions/__init__.py"
Cohesion: 0.20
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 19 - "SEInvalidUsageEventException"
Cohesion: 0.23
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 20 - "postgres_test_server.py"
Cohesion: 0.16
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 23 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.22
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 24 - "erp_models_exceptions"
Cohesion: 0.23
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 26 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 28 - "SEInvalidContextConfigException"
Cohesion: 0.18
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 32 - "metering/exceptions/__init__.py"
Cohesion: 0.23
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 33 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 38 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 39 - "SEInvalidStandInRouteException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 41 - "SEInvalidRequestContextException"
Cohesion: 0.17
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 43 - "OutboxRelay"
Cohesion: 0.19
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 45 - "stand_in/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 49 - "SECountryRulesError"
Cohesion: 0.29
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 52 - "SEStandInServerError"
Cohesion: 0.29
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 54 - "SEInvalidRecordRefException"
Cohesion: 0.23
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 55 - "SEInvalidRefusalCatalogException"
Cohesion: 0.21
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 56 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 61 - "SEInvalidSyntheticCompanyException"
Cohesion: 0.23
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 65 - "calls/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 68 - "context/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 70 - "SEOutboxStoreError"
Cohesion: 0.35
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 72 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 77 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 78 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 79 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 84 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 89 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 90 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 91 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **143 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SyntheticCatalog` connect `SyntheticCatalog` to `testing_plugin.py`, `synthetic_user.py`, `.__init__`, `synthetic/exceptions/__init__.py`, `user_builder.py`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0517503805175038 - nodes in this community are weakly interconnected._
- **Why does `LogCapture` connect `testing_plugin.py` to `.contains`, `.emit`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SyntheticCatalog` (e.g. with `SyntheticUser` and `TestingPlugin`) actually correct?**
  _`SyntheticCatalog` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `testing_plugin.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05576441102756892 - nodes in this community are weakly interconnected._
- **Why does `StandInServer` connect `StandInServer` to `testing_plugin.py`, `Runnable`, `StandInHandler`, `StandInRoute`, `stand_in_server.py`, `StandInAnswer`, `StandInRequest`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._