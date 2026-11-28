# Graph Report - backend

## Corpus Check
- 585 files · ~48,466 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2626 nodes · 5246 edges · 263 communities (77 shown, 186 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 195 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- postgres/exceptions/__init__.py
- requests/exceptions/__init__.py
- github/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- company_context_middleware.py
- ProblemHandler
- LoggingSetup
- metering_client.py
- SEInvalidRefusalCodeException
- CompanyId
- UserContext
- synthetic/exceptions/__init__.py
- testing_plugin.py
- Problem
- country_rules.py
- SEInvalidEventEnvelopeException
- Money
- file
- HealthService
- refusals/exceptions/__init__.py
- calls/exceptions/__init__.py
- typing
- company_id.py
- pydantic
- HealthService
- LogCapture
- StandInHandler
- MeteringServerRepository
- erp_devops/api/http/app_builder.py
- logging
- FrozenErpModel
- SyntheticCatalog
- user_builder.py
- ContractComparator
- rights_decision.py
- codes
- cursor_page.py
- codes
- SEInvalidCountryRuleException
- usage_event.py
- record_ref.py
- erp_country_rules/models/exceptions/__init__.py
- settlement.py
- ErrorCatalog
- SEAccessError
- CompanyContextMiddleware
- OutboxStore
- SEInvalidCountryPackException
- StandInServer
- synthetic_company.py
- Runnable
- SEAppConfigError
- PaidCall
- error_code_entry.py
- platform_config.py
- EnvironmentOverrides
- context/exceptions/__init__.py
- SqliteOutboxStore
- stand_in/exceptions/__init__.py
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- app_config_loader.py
- ids/exceptions/__init__.py
- SEInvalidContractReportException
- SEOpenApiDocumentError
- AppConfigLoader
- user_context.py
- PostgresBinaries
- SEInvalidRequestContextException
- AsyncRunnable
- OutboxRelay
- error_catalog.py
- SEInvalidStandInAnswerException
- sqlite_outbox_store.py
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- ErrorCodeEntry
- SEInvalidServiceHealthException
- SEInvalidRefusalCatalogException
- Publisher
- erp_models/exceptions/__init__.py
- LoggingService
- contracts/exceptions/__init__.py
- SEHealthStatusInvalidStatus
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- SEInvalidReservationException
- SEDevopsConfigError
- ConfigSection
- yaml_catalog.py
- file
- file
- json
- problem_service.py
- error_code_repository.py
- entries
- file
- file
- json
- SELoggingConfigInvalidError
- SEInvalidConfigSectionException
- log_colors
- log_colors
- console
- console
- ContractChangeKind
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 37 edges
2. `SEInvalidModelException` - 33 edges
3. `SEInvalidVulnerabilityCaseException` - 25 edges
4. `EventEnvelope` - 24 edges
5. `PaidCall` - 24 edges
6. `UserContext` - 23 edges
7. `SyntheticCatalog` - 23 edges
8. `StandInServer` - 23 edges
9. `RequestContext` - 22 edges
10. `CompanyContextService` - 22 edges

## Surprising Connections (you probably didn't know these)
- `UsageEventWriter` --uses--> `EventEnvelope`  [INFERRED]
  shared/metering/src/erp_metering/storage/events/usage_event_writer.py → models/src/erp_models/events/event_envelope.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py
- `RecordingPublisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/recording_publisher.py → models/src/erp_models/events/event_envelope.py
- `SqliteOutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox_store.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (263 total, 186 thin omitted)

### Community 0 - "postgres/exceptions/__init__.py"
Cohesion: 0.05
Nodes (15): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost (+7 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 2 - "github/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): UserFeatureLabel, UserTicketLabel, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel (+4 more)

### Community 3 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 4 - "company_context_middleware.py"
Cohesion: 0.07
Nodes (7): AppBuilder, ProblemService, ContextConfig, RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 5 - "ProblemHandler"
Cohesion: 0.07
Nodes (7): ProblemHandler, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 6 - "LoggingSetup"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 7 - "metering_client.py"
Cohesion: 0.09
Nodes (8): UsageEvent, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, MeteringClient, UsageEventWriter

### Community 8 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 9 - "CompanyId"
Cohesion: 0.08
Nodes (6): CompanyId, RecordId, SyntheticCompany, SyntheticUser, CompanyBuilder, UserBuilder

### Community 10 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 11 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticUserException (+4 more)

### Community 12 - "testing_plugin.py"
Cohesion: 0.10
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 13 - "Problem"
Cohesion: 0.08
Nodes (6): ProblemBuilder, ProblemResponse, RefusalHandler, Problem, RefusalCatalog, RefusalCode

### Community 14 - "country_rules.py"
Cohesion: 0.11
Nodes (6): CountryRulesConfig, CountryPack, CountryRule, RuleVersion, CountryRules, CountryPackRepository

### Community 15 - "SEInvalidEventEnvelopeException"
Cohesion: 0.12
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 16 - "Money"
Cohesion: 0.11
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 17 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 18 - "HealthService"
Cohesion: 0.10
Nodes (4): HealthRouter, HealthState, HealthStatus, HealthService

### Community 19 - "refusals/exceptions/__init__.py"
Cohesion: 0.17
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 20 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 21 - "typing"
Cohesion: 0.15
Nodes (4): HttpMethod, StandInAnswer, StandInRequest, StandInRoute

### Community 22 - "company_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 23 - "pydantic"
Cohesion: 0.14
Nodes (5): ErpModel, ContractChange, ContractReport, ContractService, OpenApiDocumentRepository

### Community 24 - "HealthService"
Cohesion: 0.12
Nodes (4): HealthRouter, ServiceHealthState, ServiceHealth, HealthService

### Community 27 - "MeteringServerRepository"
Cohesion: 0.12
Nodes (3): BudgetCheck, Reservation, MeteringServerRepository

### Community 28 - "erp_devops/api/http/app_builder.py"
Cohesion: 0.12
Nodes (3): AppBuilder, AppLifespan, DevopsConfig

### Community 29 - "logging"
Cohesion: 0.18
Nodes (5): AppFactory, ConfigService, ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 30 - "FrozenErpModel"
Cohesion: 0.14
Nodes (5): FrozenErpModel, EventEnvelope, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 32 - "user_builder.py"
Cohesion: 0.11
Nodes (3): SESyntheticDataError, SESyntheticSectorUnknownError, SyntheticBuilder

### Community 34 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 35 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 36 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 37 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 38 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 39 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 40 - "record_ref.py"
Cohesion: 0.15
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 41 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.22
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 42 - "settlement.py"
Cohesion: 0.17
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 44 - "SEAccessError"
Cohesion: 0.15
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 47 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 49 - "synthetic_company.py"
Cohesion: 0.16
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 51 - "SEAppConfigError"
Cohesion: 0.25
Nodes (5): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError

### Community 54 - "error_code_entry.py"
Cohesion: 0.27
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 55 - "platform_config.py"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 57 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 59 - "stand_in/exceptions/__init__.py"
Cohesion: 0.24
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 60 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 61 - "SEInvalidStandInRouteException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 63 - "ids/exceptions/__init__.py"
Cohesion: 0.22
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 64 - "SEInvalidContractReportException"
Cohesion: 0.22
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 67 - "user_context.py"
Cohesion: 0.18
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 69 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 71 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 72 - "error_catalog.py"
Cohesion: 0.32
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 73 - "SEInvalidStandInAnswerException"
Cohesion: 0.29
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 75 - "sqlite_outbox_store.py"
Cohesion: 0.28
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 76 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 77 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 78 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 81 - "SEInvalidRefusalCatalogException"
Cohesion: 0.23
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 85 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 87 - "contracts/exceptions/__init__.py"
Cohesion: 0.40
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 98 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 99 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 100 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 103 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 106 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 107 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 108 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 113 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 114 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 116 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 117 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 120 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 121 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 122 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **186 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `company_context_middleware.py`, `ProblemHandler`, `metering_client.py`, `CompanyId`, `UserContext`, `Problem`, `country_rules.py`, `Money`, `HealthService`, `company_id.py`, `pydantic`, `MeteringServerRepository`, `SyntheticCatalog`, `cursor_page.py`, `settlement.py`, `PaidCall`, `error_code_entry.py`, `ErrorCodeEntry`, `yaml_catalog.py`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Should `postgres/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.050949367088607596 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `erp_models/exceptions/__init__.py` to `ProblemHandler`, `SEInvalidRefusalCodeException`, `synthetic/exceptions/__init__.py`, `refusals/exceptions/__init__.py`, `calls/exceptions/__init__.py`, `rights_decision.py`, `SEInvalidCountryRuleException`, `usage_event.py`, `record_ref.py`, `erp_country_rules/models/exceptions/__init__.py`, `settlement.py`, `SEInvalidCountryPackException`, `synthetic_company.py`, `error_code_entry.py`, `platform_config.py`, `context/exceptions/__init__.py`, `SEInvalidContractReportException`, `user_context.py`, `SEInvalidRequestContextException`, `error_catalog.py`, `SEInvalidRefusalCatalogException`, `contracts/exceptions/__init__.py`, `SEHealthStatusInvalidStatus`, `SECountryRulesConfigInvalidPacksDir`, `SEBudgetCheckInvalidWithinBudget`, `SEInvalidReservationException`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05213089802130898 - nodes in this community are weakly interconnected._
- **Why does `EventEnvelope` connect `FrozenErpModel` to `.publish`, `metering_client.py`, `CompanyId`, `OutboxStore`, `SEInvalidEventEnvelopeException`, `Publisher`, `SqliteOutboxStore`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `github/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05961538461538462 - nodes in this community are weakly interconnected._
- **Should `SEInvalidVulnerabilityCaseException` be split into smaller, more focused modules?**
  _Cohesion score 0.06821787414066631 - nodes in this community are weakly interconnected._