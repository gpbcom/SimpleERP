# Graph Report - backend

## Corpus Check
- 842 files · ~77,985 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3902 nodes · 8166 edges · 319 communities (109 shown, 210 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 298 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- issue_reader.py
- request_reader.py
- typing
- app_config_loader.py
- context/exceptions/__init__.py
- IntakeService
- SEInvalidVulnerabilityCaseException
- requests/exceptions/__init__.py
- testing_plugin.py
- UserContext
- Problem
- IntakeSubmission
- erp_platform/api/app_factory.py
- SEInvalidRequestItemException
- SEReadError
- erp_devops/api/exception_handlers/problem_handler.py
- error_catalog.py
- SEInvalidUserTicketDetailException
- synthetic/exceptions/__init__.py
- RequestContext
- PaidCall
- FrozenErpModel
- SELoggingConfigInvalidError
- erp_platform/api/v1/health.py
- SEInvalidRefusalCodeException
- Runnable
- HealthService
- refusals/exceptions/__init__.py
- OutboxRelay
- postgres/exceptions/__init__.py
- country_rules.py
- SEPostgresTestServerError
- PageFilter
- PostgresTestServer
- file
- SEInvalidStandInRequestException
- SEInvalidProblemDetailsException
- SEInvalidGithubAppConfigException
- config/intake/exceptions/__init__.py
- calls/exceptions/__init__.py
- SEInvalidPostgresServerConfigException
- SEInvalidStandInAnswerException
- SyntheticCompany
- SEInvalidListPageException
- SEInvalidTicketDraftException
- SEInvalidUserFeatureItemException
- SEInvalidUserTicketItemException
- SEInvalidCountryPackException
- SyntheticCatalog
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- intake_record.py
- SEInvalidGithubIssueDraftException
- ContractChange
- metering_client.py
- StandInHandler
- money.py
- OutboxStore
- rights_decision.py
- codes
- event_envelope.py
- codes
- SEInvalidPageFilterException
- SEInvalidTriageSummaryException
- codes
- company_context_middleware.py
- SEInvalidCountryRuleException
- usage_event.py
- CompanyContextMiddleware
- SEInvalidGithubInstallationTokenException
- SEInvalidSanitiserCatalogException
- SEInvalidSyntheticCompanyException
- GithubAppClient
- SEOutboxStoreError
- stand_in/exceptions/__init__.py
- settlement.py
- opaque_id.py
- cursor_page.py
- models/intake/exceptions/__init__.py
- ContractService
- erp_country_rules/models/exceptions/__init__.py
- StandInServer
- github
- SEInvalidGithubAdvisoryDraftException
- IntakeReceipt
- SEInvalidPlatformConfigException
- RuleVersion
- EventEnvelope
- SEInvalidIntakeReceiptException
- SEInvalidIntakeSubmissionException
- models/reads/exceptions/__init__.py
- SEInvalidContractChangeException
- PostgresBinaries
- stand_in_server.py
- ids/exceptions/__init__.py
- SEInvalidGithubIssueException
- SEInvalidSecurityTermCatalogException
- StandInRoute
- SEInvalidRequestFilterException
- SEConfigStorageError
- SEStandInServerError
- MaskedScreenshot
- models/github/exceptions/__init__.py
- SEInvalidMaskedScreenshotException
- MaskRegion
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- times/exceptions/__init__.py
- contracts/exceptions/__init__.py
- erp_models/exceptions/__init__.py
- GithubIssue
- ReadIssue
- SEGithubError
- SEIntakeRecordStorageError
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- SEInvalidReservationException
- ContractReport
- SEErrorCodeCatalogUnreadableError
- GithubAdvisory
- file
- file
- json
- contract_service.py
- entries
- file
- file
- json
- erp_models/catalogs/exceptions/__init__.py
- SEInvalidIdempotencyKeyException
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SESecretError
- SEOpenApiDocumentError
- SEProblemError
- datetime
- log_colors
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- CursorPage
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `GithubAppClient` - 40 edges
2. `FrozenErpModel` - 37 edges
3. `IntakeService` - 36 edges
4. `IssueReader` - 34 edges
5. `SEInvalidModelException` - 33 edges
6. `IntakeRecord` - 29 edges
7. `SEInvalidRequestItemException` - 29 edges
8. `IntakeSubmission` - 26 edges
9. `SEInvalidVulnerabilityCaseException` - 25 edges
10. `RequestReader` - 25 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  services/platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `UsageEventWriter` --uses--> `EventEnvelope`  [INFERRED]
  shared/metering/src/erp_metering/storage/events/usage_event_writer.py → models/src/erp_models/events/event_envelope.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py
- `RecordingPublisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/recording_publisher.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (319 total, 210 thin omitted)

### Community 0 - "issue_reader.py"
Cohesion: 0.04
Nodes (13): UserFeatureLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem (+5 more)

### Community 1 - "request_reader.py"
Cohesion: 0.05
Nodes (18): get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), get_request(), list_requests(), submit(), list_user_features() (+10 more)

### Community 2 - "typing"
Cohesion: 0.06
Nodes (11): AppFactory, AppLifespan, DevopsConfig, GithubAdvisoryDraft, GithubIssueDraft, SecurityTermCatalog, YamlCatalog, ConfigService (+3 more)

### Community 3 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 4 - "context/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+7 more)

### Community 5 - "IntakeService"
Cohesion: 0.04
Nodes (10): GithubAppConfig, IntakeConfig, SanitiserCatalog, IntakeService, CallRetrier, RouteSelector, SummarySanitiser, ScreenshotMasker (+2 more)

### Community 6 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 7 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 8 - "testing_plugin.py"
Cohesion: 0.05
Nodes (5): StandInServerFactory, LogCapture, TestingPlugin, CompanyBuilder, UserBuilder

### Community 9 - "UserContext"
Cohesion: 0.07
Nodes (8): CompanyId, RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 10 - "Problem"
Cohesion: 0.06
Nodes (6): ProblemBuilder, ProblemResponse, RefusalHandler, Problem, RefusalCatalog, RefusalCode

### Community 11 - "IntakeSubmission"
Cohesion: 0.06
Nodes (3): UserLabel, IntakeRoute, IntakeSubmission

### Community 12 - "erp_platform/api/app_factory.py"
Cohesion: 0.06
Nodes (5): AppFactory, ProblemHandler, PlatformConfig, ProblemService, LoggingSetup

### Community 13 - "SEInvalidRequestItemException"
Cohesion: 0.11
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 14 - "SEReadError"
Cohesion: 0.08
Nodes (8): ReadProblemHandler, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, ListPager

### Community 15 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.07
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 16 - "error_catalog.py"
Cohesion: 0.09
Nodes (9): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy (+1 more)

### Community 17 - "SEInvalidUserTicketDetailException"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 18 - "synthetic/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SESyntheticDataError, SESyntheticSectorUnknownError, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors (+6 more)

### Community 19 - "RequestContext"
Cohesion: 0.08
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 20 - "PaidCall"
Cohesion: 0.08
Nodes (6): BudgetCheck, PaidCall, Reservation, Settlement, MeteringClient, MeteringServerRepository

### Community 21 - "FrozenErpModel"
Cohesion: 0.07
Nodes (8): ErpModel, FrozenErpModel, YamlCatalog, ErrorCatalog, ErrorCodeEntry, Money, UtcTimestamp, UsageEvent

### Community 22 - "SELoggingConfigInvalidError"
Cohesion: 0.07
Nodes (5): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 23 - "erp_platform/api/v1/health.py"
Cohesion: 0.07
Nodes (8): get_health_service(), get_logger(), get_health(), HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 24 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 25 - "Runnable"
Cohesion: 0.07
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 26 - "HealthService"
Cohesion: 0.08
Nodes (7): get_health_service(), health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 27 - "refusals/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType (+4 more)

### Community 28 - "OutboxRelay"
Cohesion: 0.08
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 29 - "postgres/exceptions/__init__.py"
Cohesion: 0.12
Nodes (6): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, PostgresConnection

### Community 30 - "country_rules.py"
Cohesion: 0.11
Nodes (5): CountryRulesConfig, CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 31 - "SEPostgresTestServerError"
Cohesion: 0.09
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 33 - "PostgresTestServer"
Cohesion: 0.10
Nodes (4): HelperFactory, PostgresTestServerFactory, PostgresServerConfig, PostgresTestServer

### Community 34 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 35 - "SEInvalidStandInRequestException"
Cohesion: 0.13
Nodes (6): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, StandInRequest

### Community 36 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 37 - "SEInvalidGithubAppConfigException"
Cohesion: 0.16
Nodes (8): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException

### Community 38 - "config/intake/exceptions/__init__.py"
Cohesion: 0.17
Nodes (8): SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException, SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRetryBaseWaitMs

### Community 39 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 40 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.14
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 41 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 42 - "SyntheticCompany"
Cohesion: 0.12
Nodes (3): SyntheticCompany, SyntheticUser, SyntheticBuilder

### Community 43 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 44 - "SEInvalidTicketDraftException"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 45 - "SEInvalidUserFeatureItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 46 - "SEInvalidUserTicketItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 47 - "SEInvalidCountryPackException"
Cohesion: 0.13
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 49 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 50 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 51 - "intake_record.py"
Cohesion: 0.14
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 52 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 54 - "metering_client.py"
Cohesion: 0.16
Nodes (6): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, UsageEventWriter

### Community 56 - "money.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 58 - "OutboxStore"
Cohesion: 0.13
Nodes (3): RecordId, OutboxStore, SqliteOutboxStore

### Community 59 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 60 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 61 - "event_envelope.py"
Cohesion: 0.20
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 62 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 63 - "SEInvalidPageFilterException"
Cohesion: 0.19
Nodes (6): SEInvalidIssueFilterException, SEIssueFilterInvalidState, SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 64 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 65 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 66 - "company_context_middleware.py"
Cohesion: 0.15
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 67 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 68 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 70 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 71 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 72 - "SEInvalidSyntheticCompanyException"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 74 - "SEOutboxStoreError"
Cohesion: 0.18
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 75 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 76 - "settlement.py"
Cohesion: 0.19
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 77 - "opaque_id.py"
Cohesion: 0.16
Nodes (4): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, IdempotencyKey

### Community 78 - "cursor_page.py"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 79 - "models/intake/exceptions/__init__.py"
Cohesion: 0.25
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 81 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 83 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 84 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.20
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 85 - "IntakeReceipt"
Cohesion: 0.14
Nodes (3): IntakeReceipt, RequestKind, RequestState

### Community 86 - "SEInvalidPlatformConfigException"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 91 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 92 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.19
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 94 - "models/reads/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 95 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 99 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 100 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 101 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 104 - "SEInvalidRequestFilterException"
Cohesion: 0.31
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 106 - "SEStandInServerError"
Cohesion: 0.29
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 108 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 111 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 112 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 113 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 117 - "contracts/exceptions/__init__.py"
Cohesion: 0.38
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 118 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 121 - "SEGithubError"
Cohesion: 0.35
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 122 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 129 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 130 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 131 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 133 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 134 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 135 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 136 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 146 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 147 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 150 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 151 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 153 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 154 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 155 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **210 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `SEInvalidProblemDetailsException`, `UserContext`, `Problem`, `SyntheticCompany`, `opaque_id.py`, `cursor_page.py`, `error_catalog.py`, `RequestContext`, `country_rules.py`, `ContractChange`, `RuleVersion`, `erp_platform/api/v1/health.py`, `EventEnvelope`, `PaidCall`, `money.py`, `CursorPage`, `event_envelope.py`, `ContractReport`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `issue_reader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04179728317659352 - nodes in this community are weakly interconnected._
- **Why does `GithubAppClient` connect `GithubAppClient` to `issue_reader.py`, `GithubAdvisory`, `typing`, `IntakeService`, `SEInvalidGithubInstallationTokenException`, `.get_issue`, `._refuse`, `._app_jwt`, `GithubIssue`, `ReadIssue`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `request_reader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04789915966386555 - nodes in this community are weakly interconnected._
- **Why does `EventEnvelope` connect `EventEnvelope` to `UserContext`, `SEOutboxStoreError`, `FrozenErpModel`, `metering_client.py`, `OutboxStore`, `OutboxRelay`, `event_envelope.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._