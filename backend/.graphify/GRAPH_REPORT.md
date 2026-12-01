# Graph Report - backend

## Corpus Check
- 497 files · ~84,539 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4052 nodes · 8268 edges · 331 communities (111 shown, 220 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 385 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketService
- RequestService
- config/intake/exceptions/__init__.py
- RequestRepository
- pydantic
- UserTicketRepository
- vulnerability_case.py
- requests/exceptions/__init__.py
- typing
- user_ticket_service.py
- sanitiser_catalog.py
- testing_plugin.py
- BaseService
- Triage
- models/triage/exceptions/__init__.py
- HealthService
- Problem
- UserContext
- refusals/exceptions/__init__.py
- CompanyId
- postgres/exceptions/__init__.py
- NoPayload
- tickets/exceptions/__init__.py
- refusal_code.py
- github
- UserFeatureService
- items/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- file
- erp_platform/api/app_factory.py
- triage_targets/exceptions/__init__.py
- event_envelope.py
- country_rules.py
- SEPostgresTestServerStartFailedError
- user_ticket_detail.py
- VulnerabilityRepository
- reads/exceptions/__init__.py
- PageFilter
- RequestItem
- LoggingSetup
- codes
- Money
- usage_event.py
- SyntheticCatalog
- OutboxStore
- HealthService
- FrozenErpModel
- MeteringServerRepository
- Reach
- filters/exceptions/__init__.py
- error_code_entry.py
- EventEnvelope
- problem_details.py
- AppConfigLoader
- BaseRepository
- calls/exceptions/__init__.py
- LogCapture
- SyntheticUser
- StandInHandler
- app_config_loader.py
- AppFactory
- ticket_draft.py
- ContractComparator
- country_pack.py
- codes
- SEGithubIssueDraftInvalidLabels
- SEInvalidUserFeatureItemException
- SEInvalidUserTicketItemException
- ConfigurationRepository
- codes
- AsyncRunnable
- SEInvalidStandInRequestException
- postgres_test_server.py
- LogService
- stand_in/exceptions/__init__.py
- error_code_repository.py
- context/exceptions/__init__.py
- rights_decision.py
- outbox_relay.py
- OutboxRelay
- Publisher
- CompanyContextMiddleware
- advisories/exceptions/__init__.py
- intake_record.py
- models/intake/exceptions/__init__.py
- error_catalog.py
- country_rule.py
- LogContext
- StandInServer
- intake_receipt.py
- SEInvalidIntakeRecordException
- SEInvalidTriageSummaryException
- SEInvalidTriageCreationException
- record_ref.py
- PaidCall
- settlement.py
- stand_in_server.py
- platform_config.py
- EnvironmentOverrides
- RuleVersion
- TriageTarget
- TriageTargetsConfig
- github/exceptions/__init__.py
- ProblemHandler
- contracts/exceptions/__init__.py
- MeteringClient
- ProblemHandler
- service/request/exceptions/__init__.py
- PostgresConnection
- StandInRoute
- screenshots/exceptions/__init__.py
- ConfigurationService
- .check
- RefusalReason
- GithubAdvisory
- MaskRegion
- catalogs/yaml_catalog.py
- erp_models/exceptions/__init__.py
- ids/exceptions/__init__.py
- platform/conf/logger.yaml
- SEInvalidUserContextException
- erp_country_rules/models/exceptions/__init__.py
- logging/conf/logger.yaml
- StandInAnswer
- operation_problem_handler.py
- list_requests
- SEInvalidMaskedScreenshotException
- BudgetCheck
- SEInvalidStandInRouteException
- SEDevopsConfigInvalidTriageTargets
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- storage/request/exceptions/__init__.py
- open_api_document_repository.py
- refusal_catalog.py
- Runnable
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- idempotency_key.py
- ContractChange
- ContractReport
- GithubAdvisoryDraft
- GithubInstallationToken
- TriageTimeLeft
- file
- file
- json
- entries
- SECountryRulesConfigInvalidPacksDir
- SECountryRulesError
- file
- file
- json
- opaque_id.py
- datetime
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEConfigFileUnreadableError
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
1. `RequestService` - 67 edges
2. `UserTicketService` - 54 edges
3. `NoPayload` - 47 edges
4. `ListPage` - 42 edges
5. `UserFeatureService` - 42 edges
6. `UserTicketRepository` - 41 edges
7. `FrozenErpModel` - 39 edges
8. `IntakeRecord` - 37 edges
9. `SEInvalidModelException` - 33 edges
10. `Triage` - 31 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OperationNotSupportedHandler` --uses--> `ErrorCatalog`  [INFERRED]
  shared/context/src/erp_context/api/problems/operation_not_supported_handler.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py
- `RecordingPublisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/recording_publisher.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (331 total, 220 thin omitted)

### Community 0 - "UserTicketService"
Cohesion: 0.04
Nodes (13): get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), list_user_features(), get_draft(), get_user_ticket() (+5 more)

### Community 1 - "RequestService"
Cohesion: 0.05
Nodes (5): GithubIssueDraft, IntakeRecord, IntakeSubmission, MaskedScreenshot, RequestService

### Community 2 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 3 - "RequestRepository"
Cohesion: 0.05
Nodes (8): BaseRepository, IntakeConfig, UserLabel, UserTicketLabel, IntakeRecordQuery, TicketDraft, TicketDraftService, RequestRepository

### Community 4 - "pydantic"
Cohesion: 0.08
Nodes (8): AppLifespan, BaseService, EntityOperations, DevopsConfig, GithubAppConfig, GithubSubIssueLink, RequestFilter, SEGithubRefusedError

### Community 6 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 7 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest (+3 more)

### Community 8 - "typing"
Cohesion: 0.08
Nodes (5): RequestContext, SEAccessNoCompanyError, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 9 - "user_ticket_service.py"
Cohesion: 0.10
Nodes (12): GithubIssueQuery, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError (+4 more)

### Community 10 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (10): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+2 more)

### Community 11 - "testing_plugin.py"
Cohesion: 0.07
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, TestingPlugin, PostgresTestServer

### Community 12 - "BaseService"
Cohesion: 0.06
Nodes (5): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, BaseService

### Community 13 - "Triage"
Cohesion: 0.09
Nodes (6): Severity, TriageStage, TriageState, TriageCreation, Triage, TriageService

### Community 14 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 15 - "HealthService"
Cohesion: 0.08
Nodes (8): get_health_service(), get_logger(), get_health(), HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 16 - "Problem"
Cohesion: 0.08
Nodes (6): OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, Problem, RefusalCatalog

### Community 17 - "UserContext"
Cohesion: 0.10
Nodes (7): RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 18 - "refusals/exceptions/__init__.py"
Cohesion: 0.10
Nodes (9): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+1 more)

### Community 19 - "CompanyId"
Cohesion: 0.09
Nodes (5): CompanyId, SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 20 - "postgres/exceptions/__init__.py"
Cohesion: 0.10
Nodes (10): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+2 more)

### Community 22 - "tickets/exceptions/__init__.py"
Cohesion: 0.10
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 23 - "refusal_code.py"
Cohesion: 0.11
Nodes (9): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey (+1 more)

### Community 24 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 26 - "items/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 27 - "synthetic/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+5 more)

### Community 28 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 29 - "erp_platform/api/app_factory.py"
Cohesion: 0.09
Nodes (5): AppFactory, SEProblemError, SEProblemUnknownCodeError, ProblemService, ContextConfig

### Community 30 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 31 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 32 - "country_rules.py"
Cohesion: 0.12
Nodes (5): CountryRulesConfig, CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 33 - "SEPostgresTestServerStartFailedError"
Cohesion: 0.09
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 34 - "user_ticket_detail.py"
Cohesion: 0.13
Nodes (8): UserFeatureLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserTicketItem, TriageSummary

### Community 36 - "reads/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId (+3 more)

### Community 39 - "LoggingSetup"
Cohesion: 0.11
Nodes (4): SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 40 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 41 - "Money"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 42 - "usage_event.py"
Cohesion: 0.14
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 44 - "OutboxStore"
Cohesion: 0.11
Nodes (3): OpaqueId, RecordId, OutboxStore

### Community 45 - "HealthService"
Cohesion: 0.13
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 46 - "FrozenErpModel"
Cohesion: 0.11
Nodes (6): ErpModel, FrozenErpModel, NoPayload, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 48 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 49 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 51 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 52 - "EventEnvelope"
Cohesion: 0.16
Nodes (8): EventEnvelope, UsageEvent, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, UsageEventWriter

### Community 53 - "problem_details.py"
Cohesion: 0.16
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 56 - "calls/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+2 more)

### Community 58 - "SyntheticUser"
Cohesion: 0.14
Nodes (6): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticUser

### Community 60 - "app_config_loader.py"
Cohesion: 0.16
Nodes (7): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 61 - "AppFactory"
Cohesion: 0.11
Nodes (3): AppFactory, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 62 - "ticket_draft.py"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 64 - "country_pack.py"
Cohesion: 0.13
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 65 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 66 - "SEGithubIssueDraftInvalidLabels"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 67 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 68 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 70 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 72 - "SEInvalidStandInRequestException"
Cohesion: 0.13
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 75 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 76 - "error_code_repository.py"
Cohesion: 0.13
Nodes (3): ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 77 - "context/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 78 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 79 - "outbox_relay.py"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 80 - "OutboxRelay"
Cohesion: 0.14
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 83 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 84 - "intake_record.py"
Cohesion: 0.15
Nodes (4): IntakeRoute, BugOrFeatureRequest, RequestKind, RequestState

### Community 85 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 86 - "error_catalog.py"
Cohesion: 0.18
Nodes (5): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 87 - "country_rule.py"
Cohesion: 0.15
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 90 - "intake_receipt.py"
Cohesion: 0.16
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 91 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 92 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 93 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 94 - "record_ref.py"
Cohesion: 0.17
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 96 - "settlement.py"
Cohesion: 0.17
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 98 - "platform_config.py"
Cohesion: 0.20
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 103 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 106 - "contracts/exceptions/__init__.py"
Cohesion: 0.23
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 109 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 112 - "screenshots/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 115 - "RefusalReason"
Cohesion: 0.20
Nodes (4): RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoUserError

### Community 118 - "catalogs/yaml_catalog.py"
Cohesion: 0.21
Nodes (3): SEInvalidYamlCatalogException, SEYamlCatalogUnreadable, YamlCatalog

### Community 119 - "erp_models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (4): SEError, SEException, SEInvalidModelException, SEOperationNotSupportedError

### Community 120 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 121 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 122 - "SEInvalidUserContextException"
Cohesion: 0.21
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 123 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 124 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 126 - "operation_problem_handler.py"
Cohesion: 0.24
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError

### Community 128 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 132 - "BudgetCheck"
Cohesion: 0.20
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 133 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 138 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 140 - "refusal_catalog.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 144 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 145 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 147 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 155 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 156 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 157 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 158 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 160 - "SECountryRulesError"
Cohesion: 0.31
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 161 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 162 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 163 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 169 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 170 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 171 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 172 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 175 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 176 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 177 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **220 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `UserTicketService`, `list_requests`, `user_ticket_detail.py`, `RequestRepository`, `pydantic`, `UserTicketRepository`, `RequestItem`, `VulnerabilityRepository`, `sanitiser_catalog.py`, `intake_record.py`, `NoPayload`, `GithubAdvisoryDraft`, `AppFactory`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketService` be split into smaller, more focused modules?**
  _Cohesion score 0.04103967168262654 - nodes in this community are weakly interconnected._
- **Why does `NoPayload` connect `NoPayload` to `UserTicketService`, `RequestService`, `RequestRepository`, `pydantic`, `ConfigurationRepository`, `VulnerabilityRepository`, `user_ticket_service.py`, `LogService`, `HealthService`, `Triage`, `ConfigurationService`, `GithubAdvisory`, `UserFeatureService`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `UserTicketService` (e.g. with `AppFactory` and `get_user_ticket_service()`) actually correct?**
  _`UserTicketService` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.04728604728604729 - nodes in this community are weakly interconnected._
- **Why does `UserTicketRepository` connect `UserTicketRepository` to `UserTicketService`, `RequestService`, `GithubInstallationToken`, `RequestRepository`, `pydantic`, `user_ticket_service.py`, `NoPayload`, `UserFeatureService`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._