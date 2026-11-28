# Graph Report - backend

## Corpus Check
- 724 files · ~63,604 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3333 nodes · 6745 edges · 310 communities (95 shown, 215 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 251 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- pydantic
- calls/exceptions/__init__.py
- app_config_loader.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- IntakeService
- intake_service.py
- erp_platform/api/http/app_builder.py
- stand_in_server.py
- LoggingSetup
- sanitiser_catalog.py
- models/intake/exceptions/__init__.py
- SEInvalidRefusalCodeException
- company_context_middleware.py
- UserContext
- OutboxRelay
- GithubAppClient
- MaskedScreenshot
- testing_plugin.py
- Problem
- CompanyId
- SEPostgresTestServerError
- logging
- file
- SEInvalidMaskRegionException
- context/exceptions/__init__.py
- SEInvalidProblemDetailsException
- refusals/exceptions/__init__.py
- intake_receipt.py
- SEInvalidPostgresServerConfigException
- LogCapture
- CompanyContextMiddleware
- EventEnvelope
- HealthService
- SEInvalidGithubIssueDraftException
- SEInvalidStandInAnswerException
- erp_devops/api/http/app_builder.py
- typing
- rule_version.py
- OutboxStore
- usage_event.py
- money/exceptions/__init__.py
- ContractComparator
- rights_decision.py
- synthetic/exceptions/__init__.py
- codes
- AsyncRunnable
- codes
- codes
- SEInvalidCountryRuleException
- refusal_catalog.py
- SEOutboxStoreError
- synthetic_company.py
- event_envelope.py
- SEInvalidEventEnvelopeException
- SecretFileReader
- ContractChange
- SEInvalidCountryPackException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- enum
- SEInvalidGithubAdvisoryDraftException
- ProblemHandler
- SEInvalidStandInRouteException
- SyntheticCatalog
- error_code_entry.py
- SEInvalidCursorPageException
- github
- platform_config.py
- erp_country_rules/models/exceptions/__init__.py
- Runnable
- metering/exceptions/__init__.py
- PostgresConnection
- SEInvalidContractChangeException
- SEStandInServerError
- synthetic_user.py
- PostgresBinaries
- github_app_client.py
- SEInvalidGithubIssueException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- SEInvalidRequestContextException
- SEInvalidUserContextException
- StandInRoute
- error_catalog.py
- intake_record_repository.py
- re
- models/github/exceptions/__init__.py
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- SyntheticUser
- ErrorCodeEntry
- times/exceptions/__init__.py
- SEInvalidGithubInstallationTokenException
- SEInvalidServiceHealthException
- ContextConfig
- GithubIssue
- UserFeature
- UserTicket
- service/intake/exceptions/__init__.py
- contracts/exceptions/__init__.py
- SEHealthStatusInvalidStatus
- SECountryRulesConfigInvalidPacksDir
- opaque_id.py
- ErrorCatalog
- ErrorCodeRepository
- DevopsConfig
- GithubAdvisory
- GithubInstallationToken
- file
- file
- json
- problem_service.py
- error_code_repository.py
- entries
- file
- file
- json
- SEInvalidOpaqueIdException
- erp_models/catalogs/exceptions/__init__.py
- SEInvalidIdempotencyKeyException
- SEDevopsConfigError
- SELoggingConfigInvalidError
- contract_change.py
- SEOpenApiDocumentError
- HttpMethod
- json_lines_formatter.py
- log_colors
- log_colors
- GithubAppConfig
- console
- console
- RefusalReason
- console
- console
- synthetic.yaml
- SESyntheticDataError
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 37 edges
2. `IntakeService` - 35 edges
3. `SEInvalidModelException` - 33 edges
4. `GithubAppClient` - 29 edges
5. `IntakeSubmission` - 27 edges
6. `SEInvalidVulnerabilityCaseException` - 25 edges
7. `EventEnvelope` - 24 edges
8. `PaidCall` - 24 edges
9. `UserContext` - 23 edges
10. `SyntheticCatalog` - 23 edges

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

## Communities (310 total, 215 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "pydantic"
Cohesion: 0.05
Nodes (13): ErpModel, FrozenErpModel, YamlCatalog, Money, CursorPage, UtcTimestamp, BudgetCheck, PaidCall (+5 more)

### Community 2 - "calls/exceptions/__init__.py"
Cohesion: 0.05
Nodes (15): SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException (+7 more)

### Community 3 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 4 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 5 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 6 - "IntakeService"
Cohesion: 0.06
Nodes (8): IntakeRouter, GithubAdvisoryDraft, GithubIssueDraft, IntakeReceipt, IntakeRecord, IntakeSubmission, IntakeService, IntakeRecordRepository

### Community 7 - "intake_service.py"
Cohesion: 0.06
Nodes (8): IntakeConfig, IntakeRoute, SecurityTermCatalog, SanitiserCatalog, CallRetrier, RouteSelector, SummarySanitiser, ScreenshotMasker

### Community 8 - "erp_platform/api/http/app_builder.py"
Cohesion: 0.06
Nodes (8): AppFactory, AppBuilder, HealthRouter, PlatformConfig, HealthState, HealthStatus, HealthService, ProblemService

### Community 9 - "stand_in_server.py"
Cohesion: 0.06
Nodes (4): StandInRequest, StandInHandler, StandInHttpServer, StandInServer

### Community 10 - "LoggingSetup"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 11 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 12 - "models/intake/exceptions/__init__.py"
Cohesion: 0.11
Nodes (13): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException (+5 more)

### Community 13 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (9): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException (+1 more)

### Community 14 - "company_context_middleware.py"
Cohesion: 0.09
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 15 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 16 - "OutboxRelay"
Cohesion: 0.08
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 18 - "MaskedScreenshot"
Cohesion: 0.09
Nodes (5): SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskedScreenshot, SEScreenshotError, SEScreenshotUnreadableError

### Community 19 - "testing_plugin.py"
Cohesion: 0.11
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 21 - "CompanyId"
Cohesion: 0.10
Nodes (5): CompanyId, SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 22 - "SEPostgresTestServerError"
Cohesion: 0.10
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 23 - "logging"
Cohesion: 0.14
Nodes (6): AppFactory, ConfigService, LoggingService, ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 24 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 25 - "SEInvalidMaskRegionException"
Cohesion: 0.11
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 26 - "context/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+1 more)

### Community 27 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 28 - "refusals/exceptions/__init__.py"
Cohesion: 0.17
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 29 - "intake_receipt.py"
Cohesion: 0.10
Nodes (5): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, RequestKind, RequestState

### Community 30 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.14
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 32 - "CompanyContextMiddleware"
Cohesion: 0.11
Nodes (3): CompanyContextMiddleware, ProblemBuilder, RefusalHandler

### Community 34 - "HealthService"
Cohesion: 0.12
Nodes (4): HealthRouter, ServiceHealthState, ServiceHealth, HealthService

### Community 35 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 36 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 37 - "erp_devops/api/http/app_builder.py"
Cohesion: 0.11
Nodes (3): AppBuilder, AppLifespan, ProblemHandler

### Community 38 - "typing"
Cohesion: 0.15
Nodes (7): SEError, SEException, SEInvalidModelException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 39 - "rule_version.py"
Cohesion: 0.17
Nodes (4): CountryPack, CountryRule, RuleVersion, CountryRules

### Community 41 - "usage_event.py"
Cohesion: 0.23
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 42 - "money/exceptions/__init__.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 44 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 45 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 46 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 48 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 49 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 50 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 51 - "refusal_catalog.py"
Cohesion: 0.12
Nodes (4): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, RefusalCatalog

### Community 52 - "SEOutboxStoreError"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 53 - "synthetic_company.py"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 54 - "event_envelope.py"
Cohesion: 0.18
Nodes (5): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 55 - "SEInvalidEventEnvelopeException"
Cohesion: 0.21
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 56 - "SecretFileReader"
Cohesion: 0.15
Nodes (3): SESecretError, SESecretUnreadableError, SecretFileReader

### Community 57 - "ContractChange"
Cohesion: 0.15
Nodes (4): ContractChange, ContractReport, ContractService, OpenApiDocumentRepository

### Community 58 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 59 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 60 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 61 - "enum"
Cohesion: 0.14
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 62 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 64 - "SEInvalidStandInRouteException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 66 - "error_code_entry.py"
Cohesion: 0.27
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 67 - "SEInvalidCursorPageException"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 68 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 69 - "platform_config.py"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 70 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 72 - "metering/exceptions/__init__.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 75 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 76 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 77 - "synthetic_user.py"
Cohesion: 0.22
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 79 - "github_app_client.py"
Cohesion: 0.24
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 80 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 81 - "SEInvalidUserFeatureException"
Cohesion: 0.28
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 82 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 83 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 84 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 86 - "error_catalog.py"
Cohesion: 0.32
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 87 - "intake_record_repository.py"
Cohesion: 0.26
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 89 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 90 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 91 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 92 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 97 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.32
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 105 - "service/intake/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 106 - "contracts/exceptions/__init__.py"
Cohesion: 0.40
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 117 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 118 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 119 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 122 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 124 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 125 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 126 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 140 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 141 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 144 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 145 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 148 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 149 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 150 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **215 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `pydantic` to `EventEnvelope`, `error_code_entry.py`, `rule_version.py`, `erp_platform/api/http/app_builder.py`, `opaque_id.py`, `company_context_middleware.py`, `UserContext`, `SEInvalidRefusalCodeException`, `Problem`, `CompanyId`, `event_envelope.py`, `re`, `ContractChange`, `SEInvalidProblemDetailsException`, `SyntheticUser`, `ErrorCodeEntry`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `IntakeService` (e.g. with `AppBuilder` and `IntakeRouter`) actually correct?**
  _`IntakeService` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `EventEnvelope` connect `EventEnvelope` to `pydantic`, `OutboxStore`, `OutboxRelay`, `SEOutboxStoreError`, `CompanyId`, `event_envelope.py`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `pydantic` be split into smaller, more focused modules?**
  _Cohesion score 0.04929971988795518 - nodes in this community are weakly interconnected._
- **Why does `IntakeSubmission` connect `IntakeService` to `.validate_company_sectors`, `requests/exceptions/__init__.py`, `intake_service.py`, `models/intake/exceptions/__init__.py`, `MaskedScreenshot`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `calls/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.052531645569620256 - nodes in this community are weakly interconnected._