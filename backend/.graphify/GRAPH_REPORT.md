# Graph Report - backend

## Corpus Check
- 699 files · ~81,483 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4036 nodes · 8257 edges · 342 communities (109 shown, 233 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 361 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- intake_service.py
- typing
- config/intake/exceptions/__init__.py
- IntakeSubmission
- models/github/exceptions/__init__.py
- error_catalog.py
- erp_devops/api/app_factory.py
- requests/exceptions/__init__.py
- vulnerability_case.py
- PaidCall
- LoggingSetup
- company_context_middleware.py
- BaseService
- items/exceptions/__init__.py
- Problem
- erp_platform/api/app_factory.py
- erp_platform/api/v1/health.py
- IntakeRecord
- UserContext
- testing_plugin.py
- SEInvalidRefusalCodeException
- user_ticket_detail.py
- issues/exceptions/__init__.py
- intake/screenshots/exceptions/__init__.py
- models/reads/exceptions/__init__.py
- refusals/exceptions/__init__.py
- tickets/exceptions/__init__.py
- models/triage/exceptions/__init__.py
- Triage
- SyntheticCatalog
- github
- OutboxRelay
- country_rules.py
- PageFilter
- file
- advisories/exceptions/__init__.py
- Reach
- Runnable
- SEInvalidStandInRequestException
- triage_targets/exceptions/__init__.py
- SEInvalidProblemDetailsException
- RequestState
- calls/exceptions/__init__.py
- SEInvalidStandInAnswerException
- codes
- FrozenErpModel
- SEInvalidCountryPackException
- SEInvalidPostgresServerConfigException
- opaque_id.py
- LogCapture
- HealthService
- UserFeatureItem
- ContractChange
- BaseRepository
- StandInHandler
- read_problem_handler.py
- money.py
- app_config_loader.py
- rights_decision.py
- SqliteOutboxStore
- synthetic/exceptions/__init__.py
- codes
- SEInvalidTicketDraftException
- event_envelope.py
- codes
- SEInvalidCountryRuleException
- usage_event.py
- synthetic_company.py
- UserTicketDetail
- SEInvalidEventEnvelopeException
- read_issue.py
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- OutboxStore
- settlement.py
- ProblemHandler
- SEInvalidIntakeRecordException
- ProblemHandler
- ContractService
- SEAccessError
- erp_country_rules/models/exceptions/__init__.py
- metering_client.py
- StandInServer
- SEInvalidSanitiserCatalogException
- EnvironmentOverrides
- context/exceptions/__init__.py
- RuleVersion
- SEPostgresTestServerError
- PostgresConnection
- erp_devops/api/exception_handlers/problem_handler.py
- TriageTarget
- TriageTargetsConfig
- Clock
- ._call
- EventEnvelope
- SEInvalidContractChangeException
- AppConfigLoader
- synthetic_user.py
- MaskedScreenshot
- stand_in_server.py
- erp_models/exceptions/__init__.py
- CompanyContextMiddleware
- SEInvalidRequestContextException
- SEInvalidUserContextException
- AsyncRunnable
- StandInRoute
- SyntheticUser
- SEIntakeReceiptInvalidReference
- catalogs/yaml_catalog.py
- SEInvalidReservationException
- SEStandInServerError
- get_user_ticket
- models/intake/exceptions/__init__.py
- UserTicketItem
- SEInvalidSecurityTermCatalogException
- platform/conf/logger.yaml
- SECountryRulesError
- logging/conf/logger.yaml
- contracts/exceptions/__init__.py
- SEInvalidRecordRefException
- SEDevopsConfigInvalidTriageTargets
- SEServiceHealthInvalidStatus
- PlatformConfig
- SEInvalidPlatformConfigException
- SECountryRulesConfigInvalidPacksDir
- SEBudgetCheckInvalidWithinBudget
- ContractReport
- UsageEventWriter
- TriageTimeLeft
- SEIntakeRecordStorageError
- file
- file
- json
- contract_service.py
- ConfigSection
- entries
- file
- file
- json
- SEOpenApiDocumentError
- SEProblemError
- SEInvalidConfigSectionException
- SEDevopsConfigInvalidError
- SELoggingConfigInvalidError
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
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `IntakeService` - 40 edges
2. `GithubAppClient` - 40 edges
3. `IssueReader` - 39 edges
4. `FrozenErpModel` - 39 edges
5. `SEInvalidModelException` - 33 edges
6. `IntakeRecord` - 30 edges
7. `RequestReader` - 30 edges
8. `IntakeSubmission` - 26 edges
9. `Triage` - 25 edges
10. `CompanyContextService` - 25 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OperationNotSupportedHandler` --uses--> `ErrorCatalog`  [INFERRED]
  shared/context/src/erp_context/api/problems/operation_not_supported_handler.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `UsageEventWriter` --uses--> `EventEnvelope`  [INFERRED]
  shared/metering/src/erp_metering/storage/events/usage_event_writer.py → models/src/erp_models/events/event_envelope.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (342 total, 233 thin omitted)

### Community 0 - "intake_service.py"
Cohesion: 0.04
Nodes (13): GithubAppConfig, GithubAdvisoryDraft, GithubAdvisory, UserLabel, GithubIssueDraft, GithubIssue, ReadIssue, IntakeService (+5 more)

### Community 1 - "typing"
Cohesion: 0.07
Nodes (13): get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), list_user_features(), ReadView, IssueFilter, ListPage (+5 more)

### Community 2 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 3 - "IntakeSubmission"
Cohesion: 0.05
Nodes (9): IntakeConfig, IntakeRoute, IntakeSubmission, SecurityTermCatalog, SanitiserCatalog, YamlCatalog, CallRetrier, RouteSelector (+1 more)

### Community 4 - "models/github/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException (+6 more)

### Community 5 - "error_catalog.py"
Cohesion: 0.06
Nodes (13): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference (+5 more)

### Community 6 - "erp_devops/api/app_factory.py"
Cohesion: 0.06
Nodes (9): AppFactory, AppLifespan, ReadProblemHandler, DevopsConfig, ConfigService, LoggingService, ConfigFileRepository, SEConfigFileUnreadableError (+1 more)

### Community 7 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 8 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 9 - "PaidCall"
Cohesion: 0.07
Nodes (7): Money, BudgetCheck, PaidCall, Settlement, UsageEvent, MeteringClient, MeteringServerRepository

### Community 10 - "LoggingSetup"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 11 - "company_context_middleware.py"
Cohesion: 0.07
Nodes (5): RequestContext, SEAccessNoCompanyError, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 12 - "BaseService"
Cohesion: 0.06
Nodes (5): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, BaseService

### Community 13 - "items/exceptions/__init__.py"
Cohesion: 0.08
Nodes (18): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+10 more)

### Community 14 - "Problem"
Cohesion: 0.07
Nodes (4): OperationNotSupportedHandler, ProblemResponse, RefusalHandler, Problem

### Community 15 - "erp_platform/api/app_factory.py"
Cohesion: 0.07
Nodes (6): AppFactory, ProblemService, ProblemBuilder, ContextConfig, RefusalCatalog, RefusalCode

### Community 16 - "erp_platform/api/v1/health.py"
Cohesion: 0.07
Nodes (8): get_health_service(), get_logger(), get_health(), HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 17 - "IntakeRecord"
Cohesion: 0.07
Nodes (3): IntakeRecord, RequestItem, IntakeRecordRepository

### Community 18 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 19 - "testing_plugin.py"
Cohesion: 0.09
Nodes (5): PostgresTestServerFactory, PostgresServerConfig, TestingPlugin, PostgresBinaries, PostgresTestServer

### Community 20 - "SEInvalidRefusalCodeException"
Cohesion: 0.09
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 21 - "user_ticket_detail.py"
Cohesion: 0.10
Nodes (8): UserFeatureLabel, UserTicketLabel, FeatureState, TicketState, TriageSeverity, TriageState, TriageSummary, TicketLabelReader

### Community 22 - "issues/exceptions/__init__.py"
Cohesion: 0.08
Nodes (8): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 23 - "intake/screenshots/exceptions/__init__.py"
Cohesion: 0.08
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 24 - "models/reads/exceptions/__init__.py"
Cohesion: 0.12
Nodes (15): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException (+7 more)

### Community 25 - "refusals/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType (+4 more)

### Community 26 - "tickets/exceptions/__init__.py"
Cohesion: 0.09
Nodes (12): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature (+4 more)

### Community 27 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+6 more)

### Community 28 - "Triage"
Cohesion: 0.12
Nodes (5): Severity, TriageStage, TriageState, Triage, TriageService

### Community 29 - "SyntheticCatalog"
Cohesion: 0.10
Nodes (6): CompanyId, SyntheticCatalog, SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 30 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 31 - "OutboxRelay"
Cohesion: 0.09
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 32 - "country_rules.py"
Cohesion: 0.11
Nodes (5): CountryRulesConfig, CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 34 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 35 - "advisories/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 36 - "Reach"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 37 - "Runnable"
Cohesion: 0.10
Nodes (4): RunnableFactory, Runnable, HelperFactory, StandInServerFactory

### Community 38 - "SEInvalidStandInRequestException"
Cohesion: 0.13
Nodes (6): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, StandInRequest

### Community 39 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 40 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 41 - "RequestState"
Cohesion: 0.10
Nodes (6): get_request(), list_requests(), submit(), IntakeReceipt, RequestKind, RequestState

### Community 42 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 43 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 44 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 45 - "FrozenErpModel"
Cohesion: 0.11
Nodes (6): ErpModel, FrozenErpModel, NoPayload, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 46 - "SEInvalidCountryPackException"
Cohesion: 0.13
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 47 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.14
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 48 - "opaque_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 50 - "HealthService"
Cohesion: 0.13
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 51 - "UserFeatureItem"
Cohesion: 0.12
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 55 - "read_problem_handler.py"
Cohesion: 0.16
Nodes (7): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 57 - "money.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 58 - "app_config_loader.py"
Cohesion: 0.20
Nodes (5): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError

### Community 59 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 60 - "SqliteOutboxStore"
Cohesion: 0.15
Nodes (4): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError, SqliteOutboxStore

### Community 61 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 62 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 63 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 64 - "event_envelope.py"
Cohesion: 0.17
Nodes (5): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 65 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 66 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 67 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 69 - "synthetic_company.py"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 71 - "SEInvalidEventEnvelopeException"
Cohesion: 0.21
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 72 - "read_issue.py"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 73 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 74 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 76 - "settlement.py"
Cohesion: 0.19
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 78 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 81 - "SEAccessError"
Cohesion: 0.16
Nodes (4): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoUserError

### Community 82 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 83 - "metering_client.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 85 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 87 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 89 - "SEPostgresTestServerError"
Cohesion: 0.21
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 96 - "._call"
Cohesion: 0.17
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 98 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 101 - "synthetic_user.py"
Cohesion: 0.22
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 105 - "erp_models/exceptions/__init__.py"
Cohesion: 0.27
Nodes (4): SEOperationNotSupportedError, SEError, SEException, SEInvalidModelException

### Community 107 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 108 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 112 - "SEIntakeReceiptInvalidReference"
Cohesion: 0.19
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 113 - "catalogs/yaml_catalog.py"
Cohesion: 0.21
Nodes (3): SEInvalidYamlCatalogException, SEYamlCatalogUnreadable, YamlCatalog

### Community 114 - "SEInvalidReservationException"
Cohesion: 0.21
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 115 - "SEStandInServerError"
Cohesion: 0.29
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 118 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 119 - "models/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 121 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 122 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 123 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 124 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 126 - "contracts/exceptions/__init__.py"
Cohesion: 0.38
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 127 - "SEInvalidRecordRefException"
Cohesion: 0.26
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 131 - "SEInvalidPlatformConfigException"
Cohesion: 0.38
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 141 - "SEIntakeRecordStorageError"
Cohesion: 0.36
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 142 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 143 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 144 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 147 - "entries"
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

### Community 161 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 162 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 164 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 165 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 166 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 167 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 168 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **233 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `error_catalog.py`, `ContractReport`, `PaidCall`, `company_context_middleware.py`, `BaseService`, `Problem`, `erp_platform/api/app_factory.py`, `erp_platform/api/v1/health.py`, `UserContext`, `SyntheticCatalog`, `country_rules.py`, `SEInvalidProblemDetailsException`, `opaque_id.py`, `ContractChange`, `money.py`, `event_envelope.py`, `RuleVersion`, `EventEnvelope`, `SyntheticUser`, `catalogs/yaml_catalog.py`, `SEInvalidReservationException`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `intake_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.042222222222222223 - nodes in this community are weakly interconnected._
- **Why does `LogCapture` connect `LogCapture` to `testing_plugin.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.07198748043818466 - nodes in this community are weakly interconnected._
- **Why does `YamlCatalog` connect `IntakeSubmission` to `.read_mapping`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._