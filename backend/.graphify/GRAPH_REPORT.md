# Graph Report - backend

## Corpus Check
- 494 files · ~42,718 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2240 nodes · 4565 edges · 236 communities (76 shown, 160 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 184 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- calls/exceptions/__init__.py
- app_config_loader.py
- ProblemHandler
- LoggingSetup
- SyntheticCatalog
- PaidCall
- RequestContext
- testing_plugin.py
- UserContext
- typing
- app_builder.py
- SEPostgresTestServerError
- refusals/exceptions/__init__.py
- FrozenErpModel
- LogCapture
- SEInvalidPostgresServerConfigException
- HealthService
- SEInvalidRefusalCodeException
- StandInHandler
- company_context_middleware.py
- CompanyId
- ContractComparator
- rights_decision.py
- synthetic/exceptions/__init__.py
- rule_version.py
- codes
- money.py
- cursor_page.py
- synthetic_company.py
- codes
- SEInvalidCountryRuleException
- usage_event.py
- SEInvalidStandInAnswerException
- SEAccessError
- ErrorCodeEntry
- SEOutboxStoreError
- SEInvalidEventEnvelopeException
- SEInvalidRecordRefException
- erp_country_rules/models/exceptions/__init__.py
- Publisher
- Runnable
- ContractChange
- SEInvalidCountryPackException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- OutboxStore
- metering_client.py
- SEInvalidStandInRequestException
- error_code_entry.py
- pathlib
- platform_config.py
- context/exceptions/__init__.py
- PostgresConnection
- Money
- SEInvalidContractChangeException
- OutboxRelay
- SEStandInServerError
- synthetic_user.py
- PostgresBinaries
- ids/exceptions/__init__.py
- SEInvalidRequestContextException
- SEInvalidUserContextException
- AsyncRunnable
- StandInRoute
- error_catalog.py
- pydantic
- platform/conf/logger.yaml
- error_code_repository.py
- refusal_catalog.py
- logging/conf/logger.yaml
- StandInRequest
- event_envelope.py
- times/exceptions/__init__.py
- SEInvalidRefusalCatalogException
- erp_models/exceptions/__init__.py
- contracts/exceptions/__init__.py
- SEHealthStatusInvalidStatus
- SECountryRulesConfigInvalidPacksDir
- SECountryRulesError
- yaml_catalog.py
- file
- file
- json
- problem_service.py
- entries
- file
- file
- json
- SEInvalidOpaqueIdException
- SEInvalidIdempotencyKeyException
- contract_change.py
- SEOpenApiDocumentError
- log_colors
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- SESyntheticDataError
- JsonLinesFormatter
- app.yaml

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 37 edges
2. `SEInvalidModelException` - 33 edges
3. `EventEnvelope` - 24 edges
4. `PaidCall` - 24 edges
5. `UserContext` - 23 edges
6. `SyntheticCatalog` - 23 edges
7. `StandInServer` - 23 edges
8. `RequestContext` - 22 edges
9. `CompanyContextService` - 22 edges
10. `PostgresTestServer` - 22 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  services/platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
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

## Communities (236 total, 160 thin omitted)

### Community 0 - "calls/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException (+7 more)

### Community 1 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 2 - "ProblemHandler"
Cohesion: 0.07
Nodes (7): ProblemHandler, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 3 - "LoggingSetup"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 4 - "SyntheticCatalog"
Cohesion: 0.08
Nodes (6): SyntheticCatalog, SyntheticCompany, SyntheticUser, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 5 - "PaidCall"
Cohesion: 0.09
Nodes (6): BudgetCheck, PaidCall, Reservation, Settlement, MeteringClient, MeteringServerRepository

### Community 6 - "RequestContext"
Cohesion: 0.09
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 7 - "testing_plugin.py"
Cohesion: 0.09
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 8 - "UserContext"
Cohesion: 0.11
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 9 - "typing"
Cohesion: 0.10
Nodes (4): HttpMethod, StandInAnswer, StandInHttpServer, StandInServer

### Community 10 - "app_builder.py"
Cohesion: 0.09
Nodes (4): AppFactory, AppBuilder, PlatformConfig, ProblemService

### Community 11 - "SEPostgresTestServerError"
Cohesion: 0.10
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 12 - "refusals/exceptions/__init__.py"
Cohesion: 0.17
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 13 - "FrozenErpModel"
Cohesion: 0.11
Nodes (5): FrozenErpModel, EventEnvelope, UtcTimestamp, UsageEvent, UsageEventWriter

### Community 15 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.14
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 16 - "HealthService"
Cohesion: 0.12
Nodes (4): HealthRouter, HealthState, HealthStatus, HealthService

### Community 17 - "SEInvalidRefusalCodeException"
Cohesion: 0.15
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 19 - "company_context_middleware.py"
Cohesion: 0.14
Nodes (4): ProblemBuilder, ProblemResponse, RefusalHandler, Problem

### Community 20 - "CompanyId"
Cohesion: 0.13
Nodes (3): CompanyId, CompanyContextMiddleware, ContextConfig

### Community 22 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 23 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 24 - "rule_version.py"
Cohesion: 0.19
Nodes (4): CountryPack, CountryRule, RuleVersion, CountryRules

### Community 25 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 26 - "money.py"
Cohesion: 0.17
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 27 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 28 - "synthetic_company.py"
Cohesion: 0.14
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 29 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 30 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 31 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 32 - "SEInvalidStandInAnswerException"
Cohesion: 0.16
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 33 - "SEAccessError"
Cohesion: 0.14
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 34 - "ErrorCodeEntry"
Cohesion: 0.13
Nodes (3): YamlCatalog, ErrorCatalog, ErrorCodeEntry

### Community 35 - "SEOutboxStoreError"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 36 - "SEInvalidEventEnvelopeException"
Cohesion: 0.21
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 37 - "SEInvalidRecordRefException"
Cohesion: 0.15
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 38 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.22
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 41 - "ContractChange"
Cohesion: 0.15
Nodes (4): ContractChange, ContractReport, ContractService, OpenApiDocumentRepository

### Community 42 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 43 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 44 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 47 - "metering_client.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 48 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 49 - "error_code_entry.py"
Cohesion: 0.27
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 50 - "pathlib"
Cohesion: 0.15
Nodes (3): CountryRulesConfig, SECountryPackNotFoundError, CountryPackRepository

### Community 51 - "platform_config.py"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 52 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 55 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 57 - "OutboxRelay"
Cohesion: 0.19
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 58 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 59 - "synthetic_user.py"
Cohesion: 0.22
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 61 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 62 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 63 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 66 - "error_catalog.py"
Cohesion: 0.32
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 69 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 70 - "error_code_repository.py"
Cohesion: 0.24
Nodes (3): ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 72 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 74 - "event_envelope.py"
Cohesion: 0.27
Nodes (3): OpaqueId, IdempotencyKey, RecordId

### Community 77 - "SEInvalidRefusalCatalogException"
Cohesion: 0.23
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 80 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 81 - "contracts/exceptions/__init__.py"
Cohesion: 0.40
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 84 - "SECountryRulesError"
Cohesion: 0.38
Nodes (3): SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 88 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 89 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 90 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 92 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 94 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 95 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 96 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 103 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 104 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 105 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 106 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 108 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 109 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 110 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **160 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `ProblemHandler`, `SyntheticCatalog`, `PaidCall`, `RequestContext`, `UserContext`, `HealthService`, `company_context_middleware.py`, `rule_version.py`, `money.py`, `cursor_page.py`, `ErrorCodeEntry`, `ContractChange`, `error_code_entry.py`, `pathlib`, `Money`, `pydantic`, `refusal_catalog.py`, `event_envelope.py`, `yaml_catalog.py`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `EventEnvelope` (e.g. with `CompanyId` and `RecordId`) actually correct?**
  _`EventEnvelope` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `calls/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.058496853017400964 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `erp_models/exceptions/__init__.py` to `calls/exceptions/__init__.py`, `ProblemHandler`, `refusals/exceptions/__init__.py`, `SEInvalidRefusalCodeException`, `rights_decision.py`, `synthetic/exceptions/__init__.py`, `synthetic_company.py`, `SEInvalidCountryRuleException`, `usage_event.py`, `SEInvalidRecordRefException`, `erp_country_rules/models/exceptions/__init__.py`, `SEInvalidCountryPackException`, `error_code_entry.py`, `platform_config.py`, `context/exceptions/__init__.py`, `SEInvalidContractChangeException`, `synthetic_user.py`, `SEInvalidRequestContextException`, `SEInvalidUserContextException`, `error_catalog.py`, `SEInvalidRefusalCatalogException`, `contracts/exceptions/__init__.py`, `SEHealthStatusInvalidStatus`, `SECountryRulesConfigInvalidPacksDir`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0517503805175038 - nodes in this community are weakly interconnected._
- **Why does `PaidCall` connect `PaidCall` to `calls/exceptions/__init__.py`, `pydantic`, `FrozenErpModel`, `metering_client.py`, `CompanyId`, `Money`, `usage_event.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `ProblemHandler` be split into smaller, more focused modules?**
  _Cohesion score 0.07346938775510205 - nodes in this community are weakly interconnected._