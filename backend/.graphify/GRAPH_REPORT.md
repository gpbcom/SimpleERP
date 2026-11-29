# Graph Report - backend

## Corpus Check
- 690 files · ~80,195 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3962 nodes · 8138 edges · 340 communities (107 shown, 233 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 355 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- intake_service.py
- request_reader.py
- GithubAppClient
- app_config_loader.py
- typing
- pydantic
- config/intake/exceptions/__init__.py
- models/github/exceptions/__init__.py
- models/reads/exceptions/__init__.py
- testing_plugin.py
- FrozenErpModel
- requests/exceptions/__init__.py
- vulnerability_case.py
- tickets/exceptions/__init__.py
- AppFactory
- erp_platform/api/app_factory.py
- list_pager.py
- SELoggingConfigInvalidError
- erp_platform/api/v1/health.py
- SEInvalidRefusalCodeException
- UserContext
- event_envelope.py
- issues/exceptions/__init__.py
- SyntheticCompany
- synthetic/exceptions/__init__.py
- refusals/exceptions/__init__.py
- models/triage/exceptions/__init__.py
- HealthService
- PageFilter
- Triage
- github
- advisories/exceptions/__init__.py
- Runnable
- SEInvalidEventEnvelopeException
- file
- Reach
- triage_targets/exceptions/__init__.py
- Problem
- country_rules.py
- calls/exceptions/__init__.py
- error_code_entry.py
- filters/exceptions/__init__.py
- LogCapture
- SEInvalidStandInAnswerException
- ContractChange
- SEAccessError
- StandInHandler
- money.py
- rights_decision.py
- codes
- SEInvalidListPageException
- codes
- codes
- SEInvalidCountryRuleException
- usage_event.py
- MeteringServerRepository
- synthetic_company.py
- stand_in_server.py
- intake/screenshots/exceptions/__init__.py
- metering_client.py
- SEInvalidCountryPackException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- OutboxStore
- settlement.py
- SEInvalidIntakeRecordException
- SEInvalidReadIssueException
- SEInvalidTriageSummaryException
- cursor_page.py
- ContractService
- erp_country_rules/models/exceptions/__init__.py
- SEInvalidPostgresServerConfigException
- SEStandInServerError
- SyntheticCatalog
- GithubAppConfig
- SEInvalidSanitiserCatalogException
- SEInvalidPlatformConfigException
- SEInvalidProblemDetailsException
- context/exceptions/__init__.py
- country_rules_config.py
- SqliteOutboxStore
- SEPostgresTestServerError
- PostgresConnection
- SEInvalidStandInRequestException
- TriageTarget
- TriageTargetsConfig
- Clock
- ProblemHandler
- SEInvalidContractChangeException
- ErrorCodeRepository
- PostgresBinaries
- ProblemHandler
- CompanyContextMiddleware
- SEInvalidRequestContextException
- SEInvalidUserContextException
- StandInRoute
- MaskedScreenshot
- utc_timestamp.py
- SEIntakeReceiptInvalidReference
- error_catalog.py
- BudgetCheck
- SEInvalidReservationException
- OutboxRelay
- models/intake/exceptions/__init__.py
- MaskRegion
- SEInvalidSecurityTermCatalogException
- YamlCatalog
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- StandInRequest
- ._call
- contracts/exceptions/__init__.py
- ProblemDetails
- SEInvalidRecordRefException
- Publisher
- SEDevopsConfigInvalidTriageTargets
- erp_models/exceptions/__init__.py
- SEInvalidIdempotencyKeyException
- problem_service.py
- outbox_relay.py
- ContractReport
- TriageTimeLeft
- SEIntakeRecordStorageError
- catalogs/yaml_catalog.py
- file
- file
- json
- contract_service.py
- entries
- file
- file
- json
- SEInvalidOpaqueIdException
- SEOpenApiDocumentError
- SEDevopsConfigInvalidError
- SELoggingConfigInvalidError
- SEScreenshotUnreadableError
- SETriageTransitionError
- SESecretUnreadableError
- log_colors
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- SESyntheticDataError
- JsonLinesFormatter
- CursorPage
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `IntakeService` - 40 edges
2. `GithubAppClient` - 40 edges
3. `IssueReader` - 39 edges
4. `FrozenErpModel` - 37 edges
5. `SEInvalidModelException` - 33 edges
6. `IntakeRecord` - 30 edges
7. `RequestReader` - 30 edges
8. `IntakeSubmission` - 26 edges
9. `Triage` - 25 edges
10. `IntakeConfig` - 24 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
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

## Communities (340 total, 233 thin omitted)

### Community 0 - "intake_service.py"
Cohesion: 0.04
Nodes (14): IntakeConfig, IntakeRoute, IntakeReceipt, IntakeRecord, IntakeSubmission, SecurityTermCatalog, SanitiserCatalog, YamlCatalog (+6 more)

### Community 1 - "request_reader.py"
Cohesion: 0.05
Nodes (17): get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), get_request(), list_requests(), submit(), list_user_features() (+9 more)

### Community 2 - "GithubAppClient"
Cohesion: 0.05
Nodes (8): GithubAdvisoryDraft, GithubIssueDraft, GithubIssue, ReadIssue, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, GithubAppClient

### Community 3 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 4 - "typing"
Cohesion: 0.05
Nodes (9): AppFactory, AppLifespan, ReadProblemHandler, DevopsConfig, ConfigService, LoggingService, ConfigFileRepository, SEConfigFileUnreadableError (+1 more)

### Community 5 - "pydantic"
Cohesion: 0.07
Nodes (14): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState (+6 more)

### Community 6 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 7 - "models/github/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException (+6 more)

### Community 8 - "models/reads/exceptions/__init__.py"
Cohesion: 0.08
Nodes (23): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+15 more)

### Community 9 - "testing_plugin.py"
Cohesion: 0.06
Nodes (7): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer, StandInServer

### Community 10 - "FrozenErpModel"
Cohesion: 0.06
Nodes (9): ErpModel, FrozenErpModel, ErrorCodeEntry, Money, UtcTimestamp, PaidCall, Settlement, UsageEvent (+1 more)

### Community 11 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 12 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 13 - "tickets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 14 - "AppFactory"
Cohesion: 0.06
Nodes (8): AppFactory, PlatformConfig, ProblemService, ProblemBuilder, RefusalHandler, ContextConfig, RefusalCatalog, LoggingSetup

### Community 15 - "erp_platform/api/app_factory.py"
Cohesion: 0.08
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 16 - "list_pager.py"
Cohesion: 0.08
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, ListPager

### Community 17 - "SELoggingConfigInvalidError"
Cohesion: 0.07
Nodes (5): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 18 - "erp_platform/api/v1/health.py"
Cohesion: 0.07
Nodes (8): get_health_service(), get_logger(), get_health(), HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 19 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (9): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException (+1 more)

### Community 20 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 21 - "event_envelope.py"
Cohesion: 0.09
Nodes (9): OpaqueId, EventEnvelope, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId (+1 more)

### Community 22 - "issues/exceptions/__init__.py"
Cohesion: 0.08
Nodes (8): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 23 - "SyntheticCompany"
Cohesion: 0.08
Nodes (5): SyntheticCompany, SyntheticUser, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 24 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticUserException (+4 more)

### Community 25 - "refusals/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType (+4 more)

### Community 26 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+6 more)

### Community 27 - "HealthService"
Cohesion: 0.09
Nodes (7): get_health_service(), health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 28 - "PageFilter"
Cohesion: 0.08
Nodes (3): IssueFilter, PageFilter, RequestFilter

### Community 29 - "Triage"
Cohesion: 0.12
Nodes (5): Severity, TriageStage, TriageState, Triage, TriageService

### Community 30 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 31 - "advisories/exceptions/__init__.py"
Cohesion: 0.09
Nodes (7): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisory

### Community 32 - "Runnable"
Cohesion: 0.09
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 33 - "SEInvalidEventEnvelopeException"
Cohesion: 0.12
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 34 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 35 - "Reach"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 36 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 38 - "country_rules.py"
Cohesion: 0.14
Nodes (5): CountryPack, CountryRule, RuleVersion, CountryRules, CountryPackRepository

### Community 39 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 40 - "error_code_entry.py"
Cohesion: 0.15
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 41 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 43 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 45 - "SEAccessError"
Cohesion: 0.12
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 48 - "money.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 49 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 50 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 51 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 52 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 53 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 54 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 55 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 58 - "synthetic_company.py"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 60 - "intake/screenshots/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 61 - "metering_client.py"
Cohesion: 0.24
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 62 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 63 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 64 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 66 - "settlement.py"
Cohesion: 0.19
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 67 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 68 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 69 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 70 - "cursor_page.py"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 72 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 73 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 74 - "SEStandInServerError"
Cohesion: 0.20
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 77 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 78 - "SEInvalidPlatformConfigException"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 79 - "SEInvalidProblemDetailsException"
Cohesion: 0.27
Nodes (5): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle

### Community 80 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 81 - "country_rules_config.py"
Cohesion: 0.16
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 83 - "SEPostgresTestServerError"
Cohesion: 0.21
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 85 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 91 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 92 - "ErrorCodeRepository"
Cohesion: 0.17
Nodes (3): ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 96 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 97 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 101 - "SEIntakeReceiptInvalidReference"
Cohesion: 0.19
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 102 - "error_catalog.py"
Cohesion: 0.32
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 103 - "BudgetCheck"
Cohesion: 0.21
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 104 - "SEInvalidReservationException"
Cohesion: 0.21
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 106 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 107 - "models/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 109 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 111 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 112 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 113 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 117 - "._call"
Cohesion: 0.26
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 118 - "contracts/exceptions/__init__.py"
Cohesion: 0.38
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 120 - "SEInvalidRecordRefException"
Cohesion: 0.26
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 124 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 125 - "SEInvalidIdempotencyKeyException"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 127 - "outbox_relay.py"
Cohesion: 0.38
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 136 - "SEIntakeRecordStorageError"
Cohesion: 0.36
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 139 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 140 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 141 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 143 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 146 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 147 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 148 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 158 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 159 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 162 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 163 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 164 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 165 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 166 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **233 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `ContractReport`, `catalogs/yaml_catalog.py`, `erp_platform/api/app_factory.py`, `erp_platform/api/v1/health.py`, `SEInvalidRefusalCodeException`, `UserContext`, `event_envelope.py`, `SyntheticCompany`, `Problem`, `country_rules.py`, `error_code_entry.py`, `ContractChange`, `CursorPage`, `money.py`, `cursor_page.py`, `country_rules_config.py`, `utc_timestamp.py`, `BudgetCheck`, `SEInvalidReservationException`, `YamlCatalog`, `ProblemDetails`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `intake_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03881401617250674 - nodes in this community are weakly interconnected._
- **Why does `YamlCatalog` connect `intake_service.py` to `.read_mapping`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `request_reader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05154320987654321 - nodes in this community are weakly interconnected._
- **Why does `MeteringServerRepository` connect `MeteringServerRepository` to `SEInvalidReservationException`, `FrozenErpModel`, `metering_client.py`, `BudgetCheck`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._