# Graph Report - backend

## Corpus Check
- 906 files · ~83,632 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4197 nodes · 8771 edges · 344 communities (112 shown, 232 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 308 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- IssueReader
- config/intake/exceptions/__init__.py
- intake_service.py
- triage_targets/exceptions/__init__.py
- app_config_loader.py
- context/exceptions/__init__.py
- typing
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- config_service.py
- EventEnvelope
- testing_plugin.py
- issue_reader.py
- Problem
- SEInvalidRequestItemException
- sanitiser_catalog.py
- company_context_middleware.py
- contracts/exceptions/__init__.py
- UserContext
- SEInvalidRefusalCodeException
- SEReadError
- SEInvalidTriageException
- MeteringServerRepository
- refusals/exceptions/__init__.py
- models/reads/exceptions/__init__.py
- erp_devops/api/dependencies.py
- github_app_client.py
- github
- SEInvalidReachException
- erp_platform/api/app_factory.py
- SEInvalidEventEnvelopeException
- PageFilter
- ContractChange
- country_rules.py
- stand_in_server.py
- file
- metering_client.py
- Money
- user_ticket_detail.py
- SEInvalidProblemDetailsException
- SEInvalidTicketDraftException
- SEInvalidUserTicketItemException
- LoggingSetup
- calls/exceptions/__init__.py
- enum
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- SEInvalidErrorCodeEntryException
- CompanyId
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- problem_service.py
- SEInvalidSyntheticUserException
- StandInHandler
- Triage
- usage_event.py
- SEInvalidReadIssueException
- rights_decision.py
- SEInvalidStandInAnswerException
- synthetic/exceptions/__init__.py
- codes
- cursor_page.py
- AsyncRunnable
- codes
- TriageService
- codes
- SEInvalidCountryRuleException
- PostgresTestServerFactory
- SEInvalidGithubInstallationTokenException
- SEInvalidTriageTimeLeftException
- SEOutboxStoreError
- PostgresTestServer
- erp_devops/api/exception_handlers/problem_handler.py
- Runnable
- LogContext
- SEInvalidSyntheticCompanyException
- CompanyContextMiddleware
- MaskedScreenshot
- TicketLabelReader
- SEInvalidPlatformConfigException
- SEInvalidCountryPackException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- user_feature_item.py
- SEAccessError
- erp_country_rules/models/exceptions/__init__.py
- Settlement
- PaidCall
- SEInvalidPostgresServerConfigException
- SEInvalidStandInRequestException
- errors/catalogs/exceptions/__init__.py
- erp_models/exceptions/__init__.py
- SEInvalidGithubAdvisoryDraftException
- github/enums/__init__.py
- intake_submission.py
- SEInvalidMaskRegionException
- triage_service.py
- PostgresConnection
- event_envelope.py
- SEInvalidIntakeReceiptException
- Severity
- ProblemHandler
- SEStandInServerError
- PostgresBinaries
- ids/exceptions/__init__.py
- SEInvalidGithubIssueException
- SEInvalidTriageSummaryException
- AppFactory
- PostgresServerConfig
- StandInRoute
- list_requests
- SEPostgresTestServerError
- models/github/exceptions/__init__.py
- SEInvalidMaskedScreenshotException
- MaskRegion
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- StandInRequest
- SEDevopsConfigInvalidTriageTargets
- SEInvalidServiceHealthException
- GithubAppClient
- GithubIssue
- TriageSummary
- requests/enums/__init__.py
- SEIntakeRecordStorageError
- SEHealthStatusInvalidStatus
- error_code_repository.py
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- SEInvalidReservationException
- GithubAdvisory
- file
- file
- json
- entries
- file
- file
- json
- datetime
- SEInvalidOpaqueIdException
- erp_models/catalogs/exceptions/__init__.py
- SEInvalidIdempotencyKeyException
- SELoggingConfigInvalidError
- SETriageTransitionError
- SESecretError
- contract_change.py
- log_colors
- log_colors
- console
- console
- console
- console
- synthetic.yaml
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
9. `SEInvalidTriageException` - 25 edges
10. `SEInvalidVulnerabilityCaseException` - 25 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  services/platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `UsageEventWriter` --uses--> `EventEnvelope`  [INFERRED]
  shared/metering/src/erp_metering/storage/events/usage_event_writer.py → models/src/erp_models/events/event_envelope.py
- `CompanyContextMiddleware` --uses--> `CompanyId`  [INFERRED]
  shared/context/src/erp_context/api/middleware/company_context_middleware.py → models/src/erp_models/ids/company_id.py
- `RecordRef` --uses--> `CompanyId`  [INFERRED]
  shared/context/src/erp_context/models/context/record_ref.py → models/src/erp_models/ids/company_id.py
- `UserContext` --uses--> `CompanyId`  [INFERRED]
  shared/context/src/erp_context/models/context/user_context.py → models/src/erp_models/ids/company_id.py

## Import Cycles
- None detected.

## Communities (344 total, 232 thin omitted)

### Community 0 - "IssueReader"
Cohesion: 0.04
Nodes (16): AppFactory, AppLifespan, get_issue_reader(), list_user_features(), get_draft(), get_user_ticket(), list_user_tickets(), IssueFilter (+8 more)

### Community 1 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 2 - "intake_service.py"
Cohesion: 0.04
Nodes (12): IntakeConfig, GithubIssueDraft, IntakeRoute, IntakeReceipt, IntakeSubmission, SecurityTermCatalog, SanitiserCatalog, IntakeService (+4 more)

### Community 3 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 4 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 5 - "context/exceptions/__init__.py"
Cohesion: 0.05
Nodes (15): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+7 more)

### Community 6 - "typing"
Cohesion: 0.07
Nodes (15): ErpModel, FrozenErpModel, OpaqueId, YamlCatalog, ErrorCatalog, ErrorCodeEntry, IdempotencyKey, RecordId (+7 more)

### Community 7 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 8 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 9 - "config_service.py"
Cohesion: 0.05
Nodes (8): DevopsConfig, ConfigService, SEDevopsConfigError, SEDevopsConfigInvalidError, LoggingService, ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 10 - "EventEnvelope"
Cohesion: 0.06
Nodes (8): EventEnvelope, RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 11 - "testing_plugin.py"
Cohesion: 0.06
Nodes (6): LogCapture, SyntheticCatalog, SyntheticUser, TestingPlugin, CompanyBuilder, UserBuilder

### Community 12 - "issue_reader.py"
Cohesion: 0.07
Nodes (4): IntakeRecord, ReadView, ListPager, IntakeRecordRepository

### Community 13 - "Problem"
Cohesion: 0.06
Nodes (5): ProblemBuilder, ProblemResponse, RefusalHandler, Problem, RefusalCatalog

### Community 14 - "SEInvalidRequestItemException"
Cohesion: 0.11
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 15 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 16 - "company_context_middleware.py"
Cohesion: 0.08
Nodes (5): RequestContext, SEAccessNoCompanyError, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 17 - "contracts/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 18 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 19 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 20 - "SEReadError"
Cohesion: 0.10
Nodes (9): ProblemHandler, ReadProblemHandler, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError (+1 more)

### Community 21 - "SEInvalidTriageException"
Cohesion: 0.15
Nodes (11): SETriageInvalidPriority, SETriageInvalidSeverity, SETriageInvalidStage, SETriageInvalidState, SETriageInvalidTicket, SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution (+3 more)

### Community 23 - "refusals/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType (+4 more)

### Community 24 - "models/reads/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidIssueFilterException, SEIssueFilterInvalidState, SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SEInvalidRequestFilterException, SERequestFilterInvalidCompany (+2 more)

### Community 25 - "erp_devops/api/dependencies.py"
Cohesion: 0.09
Nodes (7): get_health_service(), get_intake_service(), get_logger(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 26 - "github_app_client.py"
Cohesion: 0.08
Nodes (7): GithubAppConfig, GithubAdvisoryDraft, ReadIssue, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SecretFileReader

### Community 27 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 28 - "SEInvalidReachException"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 29 - "erp_platform/api/app_factory.py"
Cohesion: 0.09
Nodes (6): get_health_service(), get_logger(), get_health(), HealthState, HealthStatus, HealthService

### Community 30 - "SEInvalidEventEnvelopeException"
Cohesion: 0.12
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 33 - "country_rules.py"
Cohesion: 0.12
Nodes (5): CountryPack, CountryRule, RuleVersion, CountryRules, CountryPackRepository

### Community 34 - "stand_in_server.py"
Cohesion: 0.10
Nodes (4): HttpMethod, StandInAnswer, StandInHttpServer, StandInServer

### Community 35 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 36 - "metering_client.py"
Cohesion: 0.13
Nodes (7): UsageEvent, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, UsageEventWriter

### Community 37 - "Money"
Cohesion: 0.11
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 38 - "user_ticket_detail.py"
Cohesion: 0.17
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 39 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 40 - "SEInvalidTicketDraftException"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 41 - "SEInvalidUserTicketItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 42 - "LoggingSetup"
Cohesion: 0.12
Nodes (4): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 43 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 44 - "enum"
Cohesion: 0.11
Nodes (4): FeatureState, TicketState, TriageSeverity, TriageState

### Community 45 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 46 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 47 - "SEInvalidErrorCodeEntryException"
Cohesion: 0.15
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 48 - "CompanyId"
Cohesion: 0.10
Nodes (3): CompanyId, SyntheticCompany, SyntheticBuilder

### Community 49 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 50 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 51 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 52 - "problem_service.py"
Cohesion: 0.10
Nodes (4): SEProblemError, SEProblemUnknownCodeError, ProblemService, ErrorCodeRepository

### Community 53 - "SEInvalidSyntheticUserException"
Cohesion: 0.13
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 57 - "usage_event.py"
Cohesion: 0.23
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 58 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 59 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 60 - "SEInvalidStandInAnswerException"
Cohesion: 0.16
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 61 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 62 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 63 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 65 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 67 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 68 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 69 - "PostgresTestServerFactory"
Cohesion: 0.11
Nodes (3): HelperFactory, PostgresTestServerFactory, StandInServerFactory

### Community 70 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 71 - "SEInvalidTriageTimeLeftException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 72 - "SEOutboxStoreError"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 74 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.17
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 77 - "SEInvalidSyntheticCompanyException"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 79 - "MaskedScreenshot"
Cohesion: 0.15
Nodes (3): MaskedScreenshot, SEScreenshotError, SEScreenshotUnreadableError

### Community 81 - "SEInvalidPlatformConfigException"
Cohesion: 0.19
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 82 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 83 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 84 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 85 - "user_feature_item.py"
Cohesion: 0.24
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 87 - "SEAccessError"
Cohesion: 0.16
Nodes (4): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoUserError

### Community 88 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 89 - "Settlement"
Cohesion: 0.19
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 91 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 92 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 93 - "errors/catalogs/exceptions/__init__.py"
Cohesion: 0.21
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 94 - "erp_models/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEError, SEException, SEInvalidModelException, SESyntheticDataError, SESyntheticSectorUnknownError

### Community 95 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.20
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 96 - "github/enums/__init__.py"
Cohesion: 0.13
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 97 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 98 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 101 - "event_envelope.py"
Cohesion: 0.21
Nodes (3): SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 102 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 104 - "Severity"
Cohesion: 0.15
Nodes (3): Severity, TriageStage, TriageState

### Community 106 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 109 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 110 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 111 - "SEInvalidTriageSummaryException"
Cohesion: 0.28
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 115 - "list_requests"
Cohesion: 0.21
Nodes (4): get_request_reader(), get_request(), list_requests(), submit()

### Community 117 - "SEPostgresTestServerError"
Cohesion: 0.29
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 118 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 121 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 122 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 123 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 134 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 145 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 146 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 147 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 148 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 149 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 150 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 151 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 163 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 164 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 166 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 167 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 169 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 170 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 171 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **232 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `IntakeConfig` connect `intake_service.py` to `IssueReader`, `config/intake/exceptions/__init__.py`, `config_service.py`, `issue_reader.py`, `TicketLabelReader`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `IssueReader` be split into smaller, more focused modules?**
  _Cohesion score 0.03804902962206333 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `typing` to `ContractChange`, `country_rules.py`, `metering_client.py`, `Money`, `event_envelope.py`, `SEInvalidProblemDetailsException`, `EventEnvelope`, `testing_plugin.py`, `Problem`, `company_context_middleware.py`, `CompanyId`, `UserContext`, `Settlement`, `PaidCall`, `erp_platform/api/app_factory.py`, `cursor_page.py`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `RequestItem` connect `IssueReader` to `intake_service.py`, `issue_reader.py`, `SEInvalidRequestItemException`, `list_requests`, `field_validator`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `intake_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.042842215256008356 - nodes in this community are weakly interconnected._