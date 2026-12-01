# Graph Report - backend

## Corpus Check
- 487 files · ~85,691 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4084 nodes · 8388 edges · 317 communities (98 shown, 219 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 396 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- config/intake/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- event_envelope.py
- user_tickets.py
- typing
- RequestService
- requests/exceptions/__init__.py
- OutboxRelay
- UserContext
- erp_platform/api/app_factory.py
- vulnerability_case.py
- user_ticket_service.py
- paid_call.py
- IntakeRecord
- NoPayload
- refusal_code.py
- erp_models/exceptions/__init__.py
- Triage
- testing_plugin.py
- models/triage/exceptions/__init__.py
- UserTicketService
- HealthService
- UserBuilder
- Runnable
- VulnerabilityRepository
- ContractService
- UserFeatureService
- AppFactory
- tickets/exceptions/__init__.py
- github
- models/intake/exceptions/__init__.py
- IntakeSubmission
- reads/exceptions/__init__.py
- SEInvalidModelException
- MeteringServerRepository
- screenshots/exceptions/__init__.py
- contract_change.py
- EnvironmentOverrides
- Problem
- file
- ProblemHandler
- triage_targets/exceptions/__init__.py
- context/exceptions/__init__.py
- advisories/exceptions/__init__.py
- PageFilter
- RequestItem
- codes
- SEInvalidEventEnvelopeException
- codes
- LogCapture
- GithubIssueDraft
- filters/exceptions/__init__.py
- ProblemDetails
- service/exceptions/__init__.py
- Reach
- security_term_catalog.py
- Money
- error_code_entry.py
- usage_event.py
- CompanyContextMiddleware
- StandInHandler
- stand_in/exceptions/__init__.py
- postgres/exceptions/__init__.py
- StandInAnswer
- request_service.py
- codes
- SEInvalidListPageException
- SEInvalidUserFeatureItemException
- SEInvalidUserTicketItemException
- UserTicketRepository
- SEInvalidPostgresServerConfigException
- list_requests
- SEInvalidUserTicketException
- RequestContext
- errors/configuration/__init__.py
- money.py
- problems/exceptions/__init__.py
- GithubAppConfig
- github/exceptions/__init__.py
- sanitiser_catalog.py
- CursorPage
- LogContext
- BaseService
- BaseRepository
- StandInServer
- SEInvalidTriageSummaryException
- SEInvalidTriageCreationException
- stand_in_server.py
- country_rule_exceptions.py
- user_ticket_repository.py
- error_catalog.py
- PostgresConnection
- TriageTarget
- TriageTargetsConfig
- ProblemHandler
- LoggingSetup
- ReadIssue
- StandInRoute
- GithubSubIssueLink
- SEInvalidReadIssueException
- rule_version_exceptions.py
- BaseRepository
- GithubAdvisory
- countries/exceptions/__init__.py
- CountryPack
- erp_models/configuration/exceptions/__init__.py
- platform_config_exceptions.py
- request_context_exceptions.py
- user_context_exceptions.py
- ids/exceptions/__init__.py
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SEInvalidStandInRequestException
- SEDevopsConfigInvalidTriageTargets
- UserFeature
- SEServiceHealthInvalidStatus
- MaskedScreenshot
- SEGithubIssueQueryInvalidLabel
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- SEConfigFileUnreadableError
- GithubInstallationToken
- TriageTimeLeft
- ConfigSection
- SECountryRulesConfigInvalidPacksDir
- file
- file
- json
- SEProblemUnknownCodeError
- SEErrorCodeCatalogUnreadableError
- entries
- file
- file
- json
- catalogs/yaml_catalog.py
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEInvalidOpaqueIdException
- SEIdempotencyKeyInvalidValue
- log_colors
- log_colors
- SEConfigSectionInvalidKey
- SEOpenApiDocumentError
- console
- console
- console
- console
- synthetic.yaml
- YamlCatalog
- PlatformConfig
- JsonLinesFormatter
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 67 edges
2. `FrozenErpModel` - 59 edges
3. `SEInvalidModelException` - 59 edges
4. `UserTicketService` - 54 edges
5. `NoPayload` - 47 edges
6. `ListPage` - 42 edges
7. `UserFeatureService` - 42 edges
8. `UserTicketRepository` - 41 edges
9. `IntakeRecord` - 37 edges
10. `Triage` - 31 edges

## Surprising Connections (you probably didn't know these)
- `ContractService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/contract/contract_service.py → models/src/erp_models/base/no_payload.py
- `HealthService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/health/health_service.py → models/src/erp_models/base/no_payload.py
- `ProblemService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/problem/problem_service.py → models/src/erp_models/base/no_payload.py
- `CountryRules` --uses--> `CountryPack`  [INFERRED]
  shared/country-rules/src/erp_country_rules/service/rules/country_rules.py → models/src/erp_models/catalogs/countries/country_pack.py
- `CountryPackRepository` --uses--> `CountryPack`  [INFERRED]
  shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py → models/src/erp_models/catalogs/countries/country_pack.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (317 total, 219 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.04
Nodes (8): BaseService, NoPayload, ListPage, TicketDraft, ConfigurationService, LogService, TicketDraftService, ConfigurationRepository

### Community 1 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 2 - "synthetic/exceptions/__init__.py"
Cohesion: 0.05
Nodes (19): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+11 more)

### Community 3 - "event_envelope.py"
Cohesion: 0.05
Nodes (9): EventEnvelope, UsageEvent, RecordId, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp, MeteringClient, UsageEventWriter (+1 more)

### Community 4 - "user_tickets.py"
Cohesion: 0.05
Nodes (14): get_health_service(), get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), health(), list_user_features() (+6 more)

### Community 5 - "typing"
Cohesion: 0.08
Nodes (11): ErpModel, FrozenErpModel, OpaqueId, CountryRulesConfig, IdempotencyKey, CompanyId, BudgetCheck, Reservation (+3 more)

### Community 7 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 8 - "OutboxRelay"
Cohesion: 0.05
Nodes (6): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 9 - "UserContext"
Cohesion: 0.07
Nodes (10): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason, RecordRef, RightsDecision, UserContext, RightsGuard (+2 more)

### Community 10 - "erp_platform/api/app_factory.py"
Cohesion: 0.07
Nodes (9): ContextConfig, AppFactory, ProblemService, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService (+1 more)

### Community 11 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 12 - "user_ticket_service.py"
Cohesion: 0.10
Nodes (13): UserFeatureLabel, UserLabel, UserTicketLabel, GithubIssueQuery, FeatureState, ReadView, TicketState, TriageSeverity (+5 more)

### Community 13 - "paid_call.py"
Cohesion: 0.09
Nodes (12): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+4 more)

### Community 14 - "IntakeRecord"
Cohesion: 0.07
Nodes (7): IntakeRecord, IntakeRecordQuery, SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 15 - "NoPayload"
Cohesion: 0.08
Nodes (4): NoPayload, ErrorCatalog, ContractRepository, ProblemRepository

### Community 16 - "refusal_code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 17 - "erp_models/exceptions/__init__.py"
Cohesion: 0.11
Nodes (18): SEError, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError (+10 more)

### Community 18 - "Triage"
Cohesion: 0.09
Nodes (6): Severity, TriageStage, TriageState, TriageCreation, Triage, TriageService

### Community 19 - "testing_plugin.py"
Cohesion: 0.08
Nodes (5): PostgresServerConfig, PostgresTestServerFactory, TestingPlugin, PostgresBinaries, PostgresTestServer

### Community 20 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 22 - "HealthService"
Cohesion: 0.07
Nodes (8): HealthState, HealthStatus, get_contract_service(), get_health_service(), get_logger(), get_problem_service(), get_health(), HealthService

### Community 23 - "UserBuilder"
Cohesion: 0.07
Nodes (3): CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 24 - "Runnable"
Cohesion: 0.08
Nodes (5): RunnableFactory, AsyncRunnable, Runnable, HelperFactory, StandInServerFactory

### Community 26 - "ContractService"
Cohesion: 0.11
Nodes (3): ContractChange, ContractReport, ContractService

### Community 28 - "AppFactory"
Cohesion: 0.08
Nodes (5): AppFactory, AppLifespan, DevopsConfig, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 29 - "tickets/exceptions/__init__.py"
Cohesion: 0.10
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 30 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 31 - "models/intake/exceptions/__init__.py"
Cohesion: 0.11
Nodes (12): IntakeRoute, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute (+4 more)

### Community 32 - "IntakeSubmission"
Cohesion: 0.10
Nodes (6): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException, IntakeSubmission

### Community 33 - "reads/exceptions/__init__.py"
Cohesion: 0.15
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 34 - "SEInvalidModelException"
Cohesion: 0.08
Nodes (8): SEException, SEInvalidModelException, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 36 - "screenshots/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 37 - "contract_change.py"
Cohesion: 0.09
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 40 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 41 - "ProblemHandler"
Cohesion: 0.10
Nodes (5): OperationProblemHandler, ProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError

### Community 42 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 43 - "context/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 44 - "advisories/exceptions/__init__.py"
Cohesion: 0.12
Nodes (7): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisoryDraft

### Community 47 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 48 - "SEInvalidEventEnvelopeException"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 49 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 51 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 52 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 53 - "ProblemDetails"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 54 - "service/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, SEGithubError

### Community 55 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 56 - "security_term_catalog.py"
Cohesion: 0.12
Nodes (5): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, YamlCatalog

### Community 58 - "Money"
Cohesion: 0.11
Nodes (4): CountryRule, RuleVersion, Money, CountryRules

### Community 59 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 60 - "usage_event.py"
Cohesion: 0.15
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 63 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 64 - "postgres/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 65 - "StandInAnswer"
Cohesion: 0.12
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 66 - "request_service.py"
Cohesion: 0.15
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 67 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 68 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 69 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 70 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 72 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.13
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 73 - "list_requests"
Cohesion: 0.13
Nodes (4): get_request(), list_requests(), submit(), IntakeReceipt

### Community 74 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 76 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 77 - "money.py"
Cohesion: 0.16
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 78 - "problems/exceptions/__init__.py"
Cohesion: 0.21
Nodes (9): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+1 more)

### Community 80 - "github/exceptions/__init__.py"
Cohesion: 0.17
Nodes (7): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 81 - "sanitiser_catalog.py"
Cohesion: 0.17
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 82 - "CursorPage"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 87 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 88 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 90 - "country_rule_exceptions.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 92 - "user_ticket_repository.py"
Cohesion: 0.22
Nodes (4): SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 93 - "error_catalog.py"
Cohesion: 0.19
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 103 - "GithubSubIssueLink"
Cohesion: 0.16
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 104 - "SEInvalidReadIssueException"
Cohesion: 0.20
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 106 - "rule_version_exceptions.py"
Cohesion: 0.19
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 109 - "countries/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 111 - "erp_models/configuration/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 112 - "platform_config_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 113 - "request_context_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 114 - "user_context_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 115 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 117 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 118 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 121 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 138 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 139 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 140 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 143 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 145 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 146 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 147 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 153 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 154 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 158 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 159 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 160 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 161 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 162 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **219 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `NoPayload`, `user_tickets.py`, `requests/exceptions/__init__.py`, `user_ticket_service.py`, `IntakeRecord`, `VulnerabilityRepository`, `AppFactory`, `models/intake/exceptions/__init__.py`, `IntakeSubmission`, `advisories/exceptions/__init__.py`, `RequestItem`, `GithubIssueDraft`, `security_term_catalog.py`, `request_service.py`, `UserTicketRepository`, `list_requests`, `GithubAppConfig`, `sanitiser_catalog.py`, `GithubSubIssueLink`, `MaskedScreenshot`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.04344904815229563 - nodes in this community are weakly interconnected._
- **Why does `NoPayload` connect `NoPayload` to `request_service.py`, `user_tickets.py`, `RequestService`, `user_ticket_service.py`, `GithubAdvisory`, `Triage`, `UserTicketService`, `VulnerabilityRepository`, `UserFeatureService`, `user_ticket_repository.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053830227743271224 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `typing` to `event_envelope.py`, `UserContext`, `paid_call.py`, `NoPayload`, `refusal_code.py`, `catalogs/yaml_catalog.py`, `HealthService`, `ContractService`, `YamlCatalog`, `MeteringServerRepository`, `contract_change.py`, `Problem`, `ProblemDetails`, `Money`, `error_code_entry.py`, `usage_event.py`, `RequestContext`, `money.py`, `problems/exceptions/__init__.py`, `CursorPage`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._
- **Should `synthetic/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0546583850931677 - nodes in this community are weakly interconnected._