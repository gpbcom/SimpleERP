# Graph Report - shared

## Corpus Check
- 198 files · ~31,190 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1592 nodes · 2985 edges · 165 communities (42 shown, 123 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 139 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_config_loader.py
- SELoggingConfigInvalidError
- Runnable
- UserContext
- postgres/exceptions/__init__.py
- testing_plugin.py
- typing
- refusals/exceptions/__init__.py
- SEAccessError
- CountryPack
- erp_country_rules/models/exceptions/__init__.py
- LogCapture
- PostgresConnection
- company_context_middleware.py
- StandInHandler
- CountryRule
- MeteringServerRepository
- SEInvalidStandInRequestException
- Problem
- rights_decision.py
- stand_in/exceptions/__init__.py
- country_pack_repository.py
- PaidCall
- RequestContext
- refusal_code.py
- RefusalCode
- UserBuilder
- StandInServer
- SyntheticCatalog
- usage_event.py
- SEInvalidPaidCallException
- ProblemResponse
- stand_in_server.py
- UsageEvent
- Publisher
- synthetic/exceptions/__init__.py
- CompanyContextService
- OutboxStore
- CompanyContextMiddleware
- RuleVersion
- outbox_relay.py
- metering_client.py
- OutboxRelay
- PostgresBinaries
- SEInvalidUserContextException
- SEInvalidRuleVersionException
- SEInvalidSettlementException
- StandInRoute
- SyntheticUser
- context_config.py
- ContextConfig
- logger.yaml
- SyntheticCompanyContext
- StandInAnswer
- SEInvalidStandInRouteException
- SEInvalidSyntheticUserException
- SyntheticCompany
- context/exceptions/__init__.py
- BaseService
- BaseRepository
- SEReservationInvalidReservationId
- UsageEventWriter
- SEInvalidSyntheticCompanyException
- entries
- file
- file
- json
- SEInvalidRequestContextException
- calls/exceptions/__init__.py
- log_colors
- console
- console
- synthetic.yaml
- SESyntheticSectorUnknownError
- JsonLinesFormatter

## God Nodes (most connected - your core abstractions)
1. `CompanyContextService` - 24 edges
2. `StandInServer` - 24 edges
3. `SyntheticCatalog` - 23 edges
4. `RequestContext` - 22 edges
5. `UserContext` - 22 edges
6. `PaidCall` - 22 edges
7. `PostgresTestServer` - 22 edges
8. `RefusalReason` - 21 edges
9. `StandInHandler` - 21 edges
10. `Problem` - 20 edges

## Surprising Connections (you probably didn't know these)
- `SyntheticCompanyContext` --uses--> `RequestContext`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/models/context/request_context.py
- `SyntheticCompanyContext` --uses--> `UserContext`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/models/context/user_context.py
- `SyntheticCompanyContext` --uses--> `CompanyContextService`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/service/context/company_context_service.py
- `SyntheticCompanyContext` --uses--> `RequestContextStore`  [INFERRED]
  testing/src/erp_testing/context/synthetic_company_context.py → context/src/erp_context/storage/context/request_context_store.py
- `HelperFactory` --uses--> `AsyncRunnable`  [INFERRED]
  testing/src/erp_testing/factories/helper_factory.py → lifecycle/src/erp_lifecycle/runnables/async_runnable.py

## Import Cycles
- None detected.

## Communities (165 total, 123 thin omitted)

### Community 0 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 1 - "SELoggingConfigInvalidError"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 2 - "Runnable"
Cohesion: 0.06
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 3 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 4 - "postgres/exceptions/__init__.py"
Cohesion: 0.11
Nodes (9): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 5 - "testing_plugin.py"
Cohesion: 0.11
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 7 - "refusals/exceptions/__init__.py"
Cohesion: 0.13
Nodes (12): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+4 more)

### Community 8 - "SEAccessError"
Cohesion: 0.09
Nodes (5): ProblemBuilder, RefusalHandler, SEAccessDeniedError, SEAccessError, RefusalCatalog

### Community 9 - "CountryPack"
Cohesion: 0.10
Nodes (6): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, CountryPack

### Community 10 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SECountryPackNotFoundError, SECountryRuleNotFoundError (+2 more)

### Community 12 - "PostgresConnection"
Cohesion: 0.11
Nodes (6): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, PostgresConnection

### Community 13 - "company_context_middleware.py"
Cohesion: 0.13
Nodes (4): RefusalReason, SEAccessNoCompanyError, SEAccessNoUserError, RequestContextStore

### Community 16 - "MeteringServerRepository"
Cohesion: 0.13
Nodes (3): BudgetCheck, Reservation, MeteringServerRepository

### Community 17 - "SEInvalidStandInRequestException"
Cohesion: 0.13
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 19 - "rights_decision.py"
Cohesion: 0.15
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 20 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 22 - "PaidCall"
Cohesion: 0.15
Nodes (3): PaidCall, Settlement, MeteringClient

### Community 24 - "refusal_code.py"
Cohesion: 0.18
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 29 - "usage_event.py"
Cohesion: 0.22
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 30 - "SEInvalidPaidCallException"
Cohesion: 0.16
Nodes (8): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId

### Community 36 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 41 - "outbox_relay.py"
Cohesion: 0.25
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 42 - "metering_client.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 43 - "OutboxRelay"
Cohesion: 0.19
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 45 - "SEInvalidUserContextException"
Cohesion: 0.17
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 46 - "SEInvalidRuleVersionException"
Cohesion: 0.17
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 47 - "SEInvalidSettlementException"
Cohesion: 0.17
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 50 - "context_config.py"
Cohesion: 0.22
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 53 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 57 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 58 - "SEInvalidSyntheticUserException"
Cohesion: 0.23
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 60 - "context/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 67 - "SEInvalidSyntheticCompanyException"
Cohesion: 0.27
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 68 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 71 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 72 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 73 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 75 - "SEInvalidRequestContextException"
Cohesion: 0.32
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 77 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 81 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 82 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 83 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **123 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `StandInServer` connect `StandInServer` to `stand_in_server.py`, `Runnable`, `testing_plugin.py`, `StandInHandler`, `StandInRoute`, `StandInAnswer`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `CompanyContextService` (e.g. with `CompanyContextMiddleware` and `OperationNotSupportedHandler`) actually correct?**
  _`CompanyContextService` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.052214452214452214 - nodes in this community are weakly interconnected._
- **Why does `TestingPlugin` connect `testing_plugin.py` to `LogCapture`, `.__init__`, `SyntheticCompanyContext`, `UserBuilder`, `StandInServer`, `SyntheticCatalog`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `SELoggingConfigInvalidError` be split into smaller, more focused modules?**
  _Cohesion score 0.06105457909343201 - nodes in this community are weakly interconnected._
- **Why does `LogCapture` connect `LogCapture` to `testing_plugin.py`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._