# Graph Report - backend

## Corpus Check
- 906 files · ~83,632 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4197 nodes · 8771 edges · 346 communities (120 shown, 226 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 308 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- app_config_loader.py
- requests/exceptions/__init__.py
- triage_targets/exceptions/__init__.py
- request_reader.py
- SEInvalidVulnerabilityCaseException
- GithubAppClient
- typing
- FrozenErpModel
- erp_platform/api/app_factory.py
- Problem
- SEInvalidRequestItemException
- testing_plugin.py
- erp_devops/api/exception_handlers/problem_handler.py
- user_ticket_detail.py
- RequestContext
- SEInvalidRefusalCodeException
- intake_service.py
- UserContext
- issue_reader.py
- SEInvalidTriageException
- refusals/exceptions/__init__.py
- re
- IntakeRecord
- pydantic
- github
- AppFactory
- erp_devops/api/dependencies.py
- IssueReader
- SEInvalidReachException
- PageFilter
- file
- stand_in_server.py
- SEReadError
- models/reads/exceptions/__init__.py
- LoggingSetup
- error_code_entry.py
- SEInvalidProblemDetailsException
- SyntheticUser
- user_feature_item.py
- SEInvalidUserTicketItemException
- calls/exceptions/__init__.py
- SEInvalidListPageException
- error_catalog.py
- OutboxStore
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- intake_record.py
- SEInvalidTriageSummaryException
- ContractChange
- SyntheticCompany
- StandInHandler
- Triage
- money.py
- SEInvalidGithubIssueException
- SEInvalidReadIssueException
- event_envelope.py
- company_context_middleware.py
- rights_decision.py
- SEInvalidStandInAnswerException
- synthetic/exceptions/__init__.py
- codes
- get_user_ticket
- SEInvalidPageFilterException
- codes
- cursor_page.py
- codes
- SEInvalidPlatformConfigException
- AsyncRunnable
- SEInvalidCountryRuleException
- PostgresTestServerFactory
- usage_event.py
- SEInvalidGithubInstallationTokenException
- sanitiser_catalog.py
- triage_service.py
- SEInvalidTriageTimeLeftException
- error_code_repository.py
- erp_country_rules/models/exceptions/__init__.py
- SEOutboxStoreError
- synthetic_company.py
- SyntheticCatalog
- PostgresTestServer
- github_app_client.py
- SEInvalidEventEnvelopeException
- SEInvalidRecordRefException
- Runnable
- LogContext
- Publisher
- CompanyContextMiddleware
- MaskedScreenshot
- models/github/exceptions/__init__.py
- Clock
- SEInvalidCountryPackException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- github/enums/__init__.py
- IntakeSubmission
- models/intake/exceptions/__init__.py
- ListPager
- TriageService
- ContractService
- metering_client.py
- SEInvalidPostgresServerConfigException
- SEInvalidStandInRequestException
- SEInvalidGithubAdvisoryDraftException
- intake_receipt.py
- intake_submission.py
- context/exceptions/__init__.py
- PostgresConnection
- security_term_catalog.py
- SEInvalidContractChangeException
- SEInvalidSettlementException
- SEStandInServerError
- PostgresBinaries
- SEInvalidUserContextException
- PostgresServerConfig
- StandInRoute
- SEPostgresTestServerError
- MaskRegion
- SEInvalidRequestFilterException
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- StandInRequest
- SEDevopsConfigInvalidTriageTargets
- SEInvalidServiceHealthException
- SEDevopsConfigError
- intake_record_repository.py
- times/exceptions/__init__.py
- contracts/exceptions/__init__.py
- erp_models/exceptions/__init__.py
- SEInvalidIdempotencyKeyException
- SEHealthStatusInvalidStatus
- problem_service.py
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- SEInvalidReservationException
- ContractReport
- YamlCatalog
- opaque_id.py
- catalogs/yaml_catalog.py
- file
- file
- json
- entries
- SEInvalidRequestContextException
- file
- file
- json
- SETriageTransitionError
- SESecretError
- contract_change.py
- SEOpenApiDocumentError
- SEInvalidMaskedScreenshotException
- log_colors
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- SESyntheticDataError
- JsonLinesFormatter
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

## Communities (346 total, 226 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 2 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 3 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 4 - "request_reader.py"
Cohesion: 0.06
Nodes (10): get_request_reader(), get_request(), list_requests(), submit(), IntakeConfig, RequestItem, ListPage, TicketDraft (+2 more)

### Community 5 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 6 - "GithubAppClient"
Cohesion: 0.07
Nodes (4): GithubAdvisory, GithubIssue, ReadIssue, GithubAppClient

### Community 7 - "typing"
Cohesion: 0.07
Nodes (7): AppLifespan, DevopsConfig, IssueFilter, ConfigService, ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 8 - "FrozenErpModel"
Cohesion: 0.06
Nodes (8): FrozenErpModel, EventEnvelope, Money, UtcTimestamp, PaidCall, UsageEvent, MeteringClient, UsageEventWriter

### Community 9 - "erp_platform/api/app_factory.py"
Cohesion: 0.06
Nodes (10): AppFactory, get_health_service(), get_logger(), ProblemHandler, get_health(), HealthState, HealthStatus, HealthService (+2 more)

### Community 10 - "Problem"
Cohesion: 0.06
Nodes (5): ProblemBuilder, ProblemResponse, RefusalHandler, Problem, RefusalCatalog

### Community 11 - "SEInvalidRequestItemException"
Cohesion: 0.11
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 12 - "testing_plugin.py"
Cohesion: 0.06
Nodes (4): CompanyId, LogCapture, TestingPlugin, CompanyBuilder

### Community 13 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.07
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 14 - "user_ticket_detail.py"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 15 - "RequestContext"
Cohesion: 0.08
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 16 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (9): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException (+1 more)

### Community 17 - "intake_service.py"
Cohesion: 0.08
Nodes (8): SecurityTermCatalog, SanitiserCatalog, IntakeService, CallRetrier, RouteSelector, SummarySanitiser, ScreenshotMasker, SecretFileReader

### Community 18 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 19 - "issue_reader.py"
Cohesion: 0.07
Nodes (6): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, TicketLabelReader

### Community 20 - "SEInvalidTriageException"
Cohesion: 0.15
Nodes (11): SETriageInvalidPriority, SETriageInvalidSeverity, SETriageInvalidStage, SETriageInvalidState, SETriageInvalidTicket, SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution (+3 more)

### Community 21 - "refusals/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType (+4 more)

### Community 22 - "re"
Cohesion: 0.11
Nodes (6): CountryRulesConfig, CountryPack, CountryRule, RuleVersion, CountryRules, CountryPackRepository

### Community 24 - "pydantic"
Cohesion: 0.10
Nodes (5): ErpModel, BudgetCheck, Reservation, Settlement, MeteringServerRepository

### Community 25 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 26 - "AppFactory"
Cohesion: 0.08
Nodes (5): AppFactory, ReadProblemHandler, SELoggingConfigInvalidError, SELoggingError, LoggingService

### Community 27 - "erp_devops/api/dependencies.py"
Cohesion: 0.09
Nodes (7): get_health_service(), get_intake_service(), get_logger(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 28 - "IssueReader"
Cohesion: 0.09
Nodes (5): GithubAppConfig, UserFeatureItem, UserTicketItem, UserTicketDetail, IssueReader

### Community 29 - "SEInvalidReachException"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 31 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 32 - "stand_in_server.py"
Cohesion: 0.10
Nodes (4): HttpMethod, StandInAnswer, StandInHttpServer, StandInServer

### Community 33 - "SEReadError"
Cohesion: 0.17
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 34 - "models/reads/exceptions/__init__.py"
Cohesion: 0.15
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 35 - "LoggingSetup"
Cohesion: 0.11
Nodes (4): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 36 - "error_code_entry.py"
Cohesion: 0.15
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 37 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 38 - "SyntheticUser"
Cohesion: 0.12
Nodes (6): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticUser

### Community 39 - "user_feature_item.py"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 40 - "SEInvalidUserTicketItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 41 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 42 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 43 - "error_catalog.py"
Cohesion: 0.13
Nodes (6): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 44 - "OutboxStore"
Cohesion: 0.13
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, SqliteOutboxStore

### Community 45 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 46 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 47 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 48 - "intake_record.py"
Cohesion: 0.14
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 49 - "SEInvalidTriageSummaryException"
Cohesion: 0.14
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 51 - "SyntheticCompany"
Cohesion: 0.11
Nodes (3): SyntheticCompany, SyntheticBuilder, UserBuilder

### Community 55 - "money.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 56 - "SEInvalidGithubIssueException"
Cohesion: 0.16
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 57 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 58 - "event_envelope.py"
Cohesion: 0.16
Nodes (6): OpaqueId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 59 - "company_context_middleware.py"
Cohesion: 0.14
Nodes (5): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 60 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 61 - "SEInvalidStandInAnswerException"
Cohesion: 0.16
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 62 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 63 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 64 - "get_user_ticket"
Cohesion: 0.12
Nodes (5): get_issue_reader(), list_user_features(), get_draft(), get_user_ticket(), list_user_tickets()

### Community 65 - "SEInvalidPageFilterException"
Cohesion: 0.19
Nodes (6): SEInvalidIssueFilterException, SEIssueFilterInvalidState, SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 66 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 67 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 68 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 69 - "SEInvalidPlatformConfigException"
Cohesion: 0.16
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 71 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 72 - "PostgresTestServerFactory"
Cohesion: 0.11
Nodes (3): HelperFactory, PostgresTestServerFactory, StandInServerFactory

### Community 73 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 74 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 75 - "sanitiser_catalog.py"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 76 - "triage_service.py"
Cohesion: 0.13
Nodes (3): Severity, TriageStage, TriageState

### Community 77 - "SEInvalidTriageTimeLeftException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 78 - "error_code_repository.py"
Cohesion: 0.13
Nodes (3): ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 79 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.22
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 80 - "SEOutboxStoreError"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 81 - "synthetic_company.py"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 84 - "github_app_client.py"
Cohesion: 0.16
Nodes (5): GithubAdvisoryDraft, GithubIssueDraft, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 85 - "SEInvalidEventEnvelopeException"
Cohesion: 0.21
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 86 - "SEInvalidRecordRefException"
Cohesion: 0.15
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 92 - "models/github/exceptions/__init__.py"
Cohesion: 0.20
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 94 - "SEInvalidCountryPackException"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 95 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 96 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 97 - "github/enums/__init__.py"
Cohesion: 0.13
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 99 - "models/intake/exceptions/__init__.py"
Cohesion: 0.25
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 103 - "metering_client.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 104 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 105 - "SEInvalidStandInRequestException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 106 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.20
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 107 - "intake_receipt.py"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 108 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 109 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 112 - "security_term_catalog.py"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 113 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 114 - "SEInvalidSettlementException"
Cohesion: 0.22
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 115 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 117 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 121 - "SEPostgresTestServerError"
Cohesion: 0.29
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 123 - "SEInvalidRequestFilterException"
Cohesion: 0.32
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 124 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 125 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 126 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 132 - "intake_record_repository.py"
Cohesion: 0.33
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 135 - "contracts/exceptions/__init__.py"
Cohesion: 0.38
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 138 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 139 - "SEInvalidIdempotencyKeyException"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 152 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 153 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 154 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 155 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 156 - "SEInvalidRequestContextException"
Cohesion: 0.33
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 157 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 158 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 159 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 166 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 167 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 168 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 169 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 171 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 172 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 173 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **226 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `SEInvalidGithubInstallationTokenException`, `intake_service.py`, `issue_reader.py`, `github_app_client.py`, `.__init__`, `IssueReader`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `erp_platform/api/app_factory.py`, `Problem`, `RequestContext`, `SEInvalidRefusalCodeException`, `ContractReport`, `UserContext`, `opaque_id.py`, `catalogs/yaml_catalog.py`, `re`, `pydantic`, `error_code_entry.py`, `SEInvalidProblemDetailsException`, `SyntheticUser`, `error_catalog.py`, `ContractChange`, `SyntheticCompany`, `money.py`, `event_envelope.py`, `cursor_page.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `app_config_loader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0517503805175038 - nodes in this community are weakly interconnected._
- **Why does `Money` connect `FrozenErpModel` to `.validate_value`, `SEInvalidSettlementException`, `re`, `money.py`, `pydantic`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05213089802130898 - nodes in this community are weakly interconnected._