# Graph Report - shared

## Corpus Check
- 350 files · ~32,131 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1681 nodes · 3346 edges · 181 communities (50 shown, 131 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 122 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- app_config_loader.py
- SELoggingConfigInvalidError
- Runnable
- refusals/exceptions/__init__.py
- testing_plugin.py
- country_rules.py
- LogCapture
- stand_in_server.py
- SEInvalidPaidCallException
- CompanyContextService
- SEInvalidRefusalCodeException
- SEInvalidStandInAnswerException
- SyntheticCompany
- StandInHandler
- rights_decision.py
- country_pack.py
- synthetic/exceptions/__init__.py
- Problem
- SEAccessError
- PaidCall
- SEInvalidUsageEventException
- MeteringServerRepository
- OutboxStore
- country_pack_repository.py
- CompanyContextMiddleware
- erp_models_exceptions
- typing
- RequestContext
- RuleVersion
- pydantic
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- SyntheticCatalog
- metering/exceptions/__init__.py
- SEInvalidPostgresServerConfigException
- SEInvalidStandInRouteException
- synthetic_user.py
- SEInvalidUserContextException
- UsageEvent
- SEPostgresTestServerError
- PostgresConnection
- SEInvalidContextConfigException
- SEInvalidRequestContextException
- UserContext
- erp_country_rules/models/exceptions/__init__.py
- OutboxRelay
- SEStandInServerError
- PostgresBinaries
- refusal_catalog.py
- context/exceptions/__init__.py
- synthetic_company.py
- StandInRoute
- SyntheticUser
- SECountryRulesError
- Publisher
- ContextConfig
- SEInvalidRefusalCatalogException
- logger.yaml
- SyntheticCompanyContext
- StandInRequest
- SEBudgetCheckInvalidWithinBudget
- calls/exceptions/__init__.py
- SEInvalidReservationException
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
1. `SyntheticCatalog` - 23 edges
2. `StandInServer` - 23 edges
3. `RequestContext` - 22 edges
4. `UserContext` - 22 edges
5. `PaidCall` - 22 edges
6. `PostgresTestServer` - 22 edges
7. `SEInvalidProblemException` - 20 edges
8. `CompanyContextService` - 20 edges
9. `SEInvalidPaidCallException` - 20 edges
10. `TestingPlugin` - 20 edges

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

## Communities (181 total, 131 thin omitted)

### Community 0 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 1 - "SELoggingConfigInvalidError"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 2 - "Runnable"
Cohesion: 0.07
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 3 - "refusals/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 4 - "testing_plugin.py"
Cohesion: 0.12
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 5 - "country_rules.py"
Cohesion: 0.11
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 7 - "stand_in_server.py"
Cohesion: 0.11
Nodes (3): HttpMethod, StandInHttpServer, StandInServer

### Community 8 - "SEInvalidPaidCallException"
Cohesion: 0.17
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 9 - "CompanyContextService"
Cohesion: 0.13
Nodes (5): RightsGuard, RecordRef, RightsDecision, CompanyContextService, RightsService

### Community 10 - "SEInvalidRefusalCodeException"
Cohesion: 0.14
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 11 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 12 - "SyntheticCompany"
Cohesion: 0.13
Nodes (4): SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 14 - "rights_decision.py"
Cohesion: 0.15
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 15 - "country_pack.py"
Cohesion: 0.16
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 16 - "synthetic/exceptions/__init__.py"
Cohesion: 0.20
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 17 - "Problem"
Cohesion: 0.12
Nodes (4): ProblemBuilder, ProblemResponse, RefusalHandler, Problem

### Community 18 - "SEAccessError"
Cohesion: 0.13
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 19 - "PaidCall"
Cohesion: 0.13
Nodes (3): PaidCall, Reservation, MeteringClient

### Community 20 - "SEInvalidUsageEventException"
Cohesion: 0.23
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 23 - "country_pack_repository.py"
Cohesion: 0.13
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 25 - "erp_models_exceptions"
Cohesion: 0.21
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 30 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 31 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 35 - "metering/exceptions/__init__.py"
Cohesion: 0.23
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 36 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 37 - "SEInvalidStandInRouteException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 38 - "synthetic_user.py"
Cohesion: 0.18
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 39 - "SEInvalidUserContextException"
Cohesion: 0.16
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 41 - "SEPostgresTestServerError"
Cohesion: 0.21
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 43 - "SEInvalidContextConfigException"
Cohesion: 0.19
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 44 - "SEInvalidRequestContextException"
Cohesion: 0.17
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 45 - "UserContext"
Cohesion: 0.21
Nodes (3): UserContext, PolicyEffect, Policy

### Community 47 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 48 - "OutboxRelay"
Cohesion: 0.19
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 49 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 52 - "context/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 53 - "synthetic_company.py"
Cohesion: 0.21
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 56 - "SECountryRulesError"
Cohesion: 0.29
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 60 - "SEInvalidRefusalCatalogException"
Cohesion: 0.21
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 61 - "logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 66 - "calls/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 68 - "SEOutboxStoreError"
Cohesion: 0.35
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 71 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 74 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 75 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 76 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 83 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 87 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 88 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 89 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **131 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `PaidCall` connect `PaidCall` to `UsageEvent`, `field_validator`, `MeteringServerRepository`, `pydantic`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `SyntheticCatalog` (e.g. with `SyntheticUser` and `TestingPlugin`) actually correct?**
  _`SyntheticCatalog` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0517503805175038 - nodes in this community are weakly interconnected._
- **Why does `SyntheticCompanyContext` connect `SyntheticCompanyContext` to `testing_plugin.py`, `CompanyContextService`, `SyntheticCompany`, `UserContext`, `typing`, `RequestContext`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Are the 7 inferred relationships involving `StandInServer` (e.g. with `StandInServerFactory` and `TestingPlugin`) actually correct?**
  _`StandInServer` has 7 INFERRED edges - model-reasoned connections that need verification._
- **Should `SELoggingConfigInvalidError` be split into smaller, more focused modules?**
  _Cohesion score 0.061224489795918366 - nodes in this community are weakly interconnected._
- **Why does `RequestContext` connect `RequestContext` to `CompanyContextService`, `SEInvalidRequestContextException`, `UserContext`, `CompanyContextMiddleware`, `typing`, `SyntheticCompanyContext`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._