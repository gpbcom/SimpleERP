# Graph Report - backend

## Corpus Check
- 551 files · ~102,340 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4750 nodes · 9960 edges · 358 communities (102 shown, 256 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 485 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- request_service.py
- erp_devops/api/app_factory.py
- FrozenErpModel
- user_ticket_service.py
- typing
- erp_models/exceptions/__init__.py
- ._unsupported
- config/intake/exceptions/__init__.py
- RuleVersion
- SyntheticCatalog
- SEInvalidModelException
- refusal_code.py
- postgres/exceptions/__init__.py
- CompanyContextService
- testing_plugin.py
- requests/exceptions/__init__.py
- CompanyId
- vulnerability_case.py
- NoPayload
- paid_call.py
- IntakeRecord
- countries/exceptions/__init__.py
- models/triage/exceptions/__init__.py
- runs/exceptions/__init__.py
- TriageService
- Runnable
- github
- RequestService
- SEInvalidReadRequestException
- context/exceptions/__init__.py
- ContractService
- RequestContext
- tickets/exceptions/__init__.py
- AgentRun
- contract_change.py
- synthetic/exceptions/__init__.py
- items/exceptions/__init__.py
- problems/exceptions/__init__.py
- Triage
- models/intake/exceptions/__init__.py
- file
- triage_targets/exceptions/__init__.py
- sanitiser_catalog.py
- authorise_read
- ErrorCatalog
- PageFilter
- RequestItem
- codes
- error_code_entry.py
- codes
- GithubIssueDraft
- reads/exceptions/__init__.py
- LogCapture
- SEInvalidAuditEntryException
- Reach
- UserTicketRepository
- StandInRoute
- ContractRepository
- StandInHandler
- OutboxStore
- agent_run_router.py
- AgentRead
- VulnerabilityRepository
- opaque_id.py
- usage_event_exceptions.py
- stand_in/exceptions/__init__.py
- IntakeSubmission
- AppFactory
- StandInServer
- codes
- SEInvalidListPageException
- SEInvalidUserFeatureItemException
- SEInvalidUserTicketItemException
- SEInvalidStoreConfigException
- SEInvalidAuditQueryException
- StandInAnswer
- Problem
- Publisher
- advisories/exceptions/__init__.py
- SEAgentRunAlreadyStoredError
- responses/metering/exceptions/__init__.py
- SEInvalidTriageSummaryException
- SEInvalidTriageCreationException
- synthetic_company.py
- BaseService
- BaseRepository
- LogContext
- IntakeReceipt
- event_envelope.py
- PostgresConnection
- TriageTarget
- TriageTargetsConfig
- RightChange
- LoggingSetup
- SEDevopsConfigInvalidStore
- GithubAdvisory
- github/exceptions/__init__.py
- ReadIssue
- rights/exceptions/__init__.py
- service/request/exceptions/__init__.py
- SECursorPageInvalidItems
- OutboxRelay
- models/audit/exceptions/__init__.py
- screenshots/exceptions/__init__.py
- SEInvalidReadIssueException
- EventEnvelope
- ids/exceptions/__init__.py
- EnvironmentOverrides
- GithubSubIssueLink
- MaskRegion
- MaskedScreenshot
- right_change.py
- SEInvalidSecurityTermCatalogException
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- list_requests
- change_right
- stand_in_server.py
- AppConfigLoader
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- storage/request/exceptions/__init__.py
- PlatformConfig
- error_catalog.py
- SEUtcTimestampInvalidInstant
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- SEConfigFileUnreadableError
- SEHealthStatusInvalidStatus
- GithubAdvisoryDraft
- GithubInstallationToken
- AgentWrite
- TriageTimeLeft
- ConfigSection
- RefusalReason
- file
- file
- json
- SEProblemUnknownCodeError
- entries
- file
- file
- json
- SESecretUnreadableError
- get_logger
- SEOperationNotSupportedError
- SEAgentRightForbiddenError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEAgentRightRecordUnreadableError
- SEAuditRecordUnreadableError
- log_colors
- get_health
- SEErrorCodeCatalogUnreadableError
- log_colors
- SEInvalidMaskedScreenshotException
- console
- console
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 67 edges
2. `NoPayload` - 66 edges
3. `FrozenErpModel` - 59 edges
4. `SEInvalidModelException` - 59 edges
5. `UserTicketService` - 54 edges
6. `AuditEntry` - 44 edges
7. `ListPage` - 42 edges
8. `UserFeatureService` - 42 edges
9. `UserTicketRepository` - 41 edges
10. `AgentRunService` - 38 edges

## Surprising Connections (you probably didn't know these)
- `ContractService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/contract/contract_service.py → models/src/erp_models/base/no_payload.py
- `ContractRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/contract/contract_repository.py → models/src/erp_models/base/no_payload.py
- `ProblemRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/problem/problem_repository.py → models/src/erp_models/base/no_payload.py
- `AppFactory` --uses--> `RefusalCatalog`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py
- `ProblemBuilder` --uses--> `RefusalCatalog`  [INFERRED]
  shared/context/src/erp_context/api/problems/problem_builder.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (358 total, 256 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.03
Nodes (21): get_audit_service(), list_audit(), AuditEntry, AuditPage, AuditQuery, ActorRole, AuditDecision, AuditKind (+13 more)

### Community 1 - "request_service.py"
Cohesion: 0.03
Nodes (26): get_agent_rights_service(), get_agent_run_service(), get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), list_user_features() (+18 more)

### Community 2 - "erp_devops/api/app_factory.py"
Cohesion: 0.04
Nodes (19): AppFactory, AppLifespan, get_health_service(), OperationProblemHandler, ProblemHandler, ReadProblemHandler, health(), BaseService (+11 more)

### Community 3 - "FrozenErpModel"
Cohesion: 0.04
Nodes (15): FrozenErpModel, UsageEvent, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, PaidCall (+7 more)

### Community 4 - "user_ticket_service.py"
Cohesion: 0.05
Nodes (12): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, TicketState, TriageSeverity, TriageState, UserFeatureItem (+4 more)

### Community 5 - "typing"
Cohesion: 0.07
Nodes (9): BaseRepository, EntityOperations, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError (+1 more)

### Community 6 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+21 more)

### Community 8 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 9 - "RuleVersion"
Cohesion: 0.04
Nodes (6): CountryPack, CountryRule, RuleVersion, CountryRulesConfig, CountryRules, CountryPackRepository

### Community 10 - "SyntheticCatalog"
Cohesion: 0.05
Nodes (8): RecordId, SyntheticCatalog, SyntheticCompany, SyntheticUser, SyntheticCompanyContext, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 11 - "SEInvalidModelException"
Cohesion: 0.06
Nodes (18): ErpModel, ContextConfig, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader (+10 more)

### Community 12 - "refusal_code.py"
Cohesion: 0.07
Nodes (14): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+6 more)

### Community 13 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+7 more)

### Community 14 - "CompanyContextService"
Cohesion: 0.06
Nodes (6): CompanyContextMiddleware, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService

### Community 15 - "testing_plugin.py"
Cohesion: 0.06
Nodes (6): PostgresServerConfig, HelperFactory, PostgresTestServerFactory, StandInServerFactory, TestingPlugin, PostgresTestServer

### Community 16 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 17 - "CompanyId"
Cohesion: 0.07
Nodes (7): RecordRef, RightsDecision, UserContext, CompanyId, RightsGuard, Policy, RightsService

### Community 18 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 19 - "NoPayload"
Cohesion: 0.07
Nodes (7): NoPayload, CursorPage, HealthState, HealthStatus, ProblemDetails, HealthService, ProblemService

### Community 20 - "paid_call.py"
Cohesion: 0.08
Nodes (11): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+3 more)

### Community 22 - "countries/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+8 more)

### Community 23 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 24 - "runs/exceptions/__init__.py"
Cohesion: 0.09
Nodes (17): SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidEndedAt, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens, SEAgentRunInvalidReads, SEAgentRunInvalidRepository, SEAgentRunInvalidRequest (+9 more)

### Community 25 - "TriageService"
Cohesion: 0.10
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 26 - "Runnable"
Cohesion: 0.07
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 27 - "github"
Cohesion: 0.05
Nodes (37): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+29 more)

### Community 28 - "RequestService"
Cohesion: 0.07
Nodes (5): RequestFilter, RequestKind, RequestState, SecurityTermCatalog, RequestService

### Community 29 - "SEInvalidReadRequestException"
Cohesion: 0.08
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 30 - "context/exceptions/__init__.py"
Cohesion: 0.09
Nodes (11): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+3 more)

### Community 31 - "ContractService"
Cohesion: 0.12
Nodes (3): ContractChange, ContractReport, ContractService

### Community 33 - "tickets/exceptions/__init__.py"
Cohesion: 0.10
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 35 - "contract_change.py"
Cohesion: 0.09
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 36 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+6 more)

### Community 37 - "items/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 39 - "problems/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 41 - "models/intake/exceptions/__init__.py"
Cohesion: 0.12
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 42 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 43 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 44 - "sanitiser_catalog.py"
Cohesion: 0.11
Nodes (6): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, YamlCatalog

### Community 45 - "authorise_read"
Cohesion: 0.13
Nodes (5): authorise_read(), get_run(), list_runs(), record_run(), RunProblemBuilder

### Community 49 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 50 - "error_code_entry.py"
Cohesion: 0.14
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 51 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 52 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 53 - "reads/exceptions/__init__.py"
Cohesion: 0.19
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 55 - "SEInvalidAuditEntryException"
Cohesion: 0.12
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 56 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 58 - "StandInRoute"
Cohesion: 0.12
Nodes (6): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath, StandInRoute

### Community 62 - "agent_run_router.py"
Cohesion: 0.14
Nodes (5): ReadTarget, WriteKind, ReadRequest, SEAgentRunDuplicateError, SEAgentRunError

### Community 63 - "AgentRead"
Cohesion: 0.12
Nodes (5): AgentRead, SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException

### Community 65 - "opaque_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 66 - "usage_event_exceptions.py"
Cohesion: 0.14
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 67 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 72 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 73 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 74 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 75 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 76 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 77 - "SEInvalidAuditQueryException"
Cohesion: 0.13
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 78 - "StandInAnswer"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 81 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 82 - "SEAgentRunAlreadyStoredError"
Cohesion: 0.14
Nodes (3): SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 83 - "responses/metering/exceptions/__init__.py"
Cohesion: 0.14
Nodes (4): SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 84 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 86 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 87 - "synthetic_company.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 92 - "IntakeReceipt"
Cohesion: 0.15
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 93 - "event_envelope.py"
Cohesion: 0.24
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 100 - "SEDevopsConfigInvalidStore"
Cohesion: 0.20
Nodes (3): SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 102 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 104 - "rights/exceptions/__init__.py"
Cohesion: 0.24
Nodes (6): SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException

### Community 105 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 106 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 107 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 108 - "models/audit/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 109 - "screenshots/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 110 - "SEInvalidReadIssueException"
Cohesion: 0.20
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 113 - "ids/exceptions/__init__.py"
Cohesion: 0.22
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 119 - "right_change.py"
Cohesion: 0.26
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 120 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 122 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 123 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 125 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 132 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 134 - "error_catalog.py"
Cohesion: 0.36
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 140 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 141 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 156 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 157 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 158 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 160 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 161 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 162 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 163 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 165 - "get_logger"
Cohesion: 0.25
Nodes (3): get_contract_service(), get_logger(), get_problem_service()

### Community 173 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 176 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 179 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 180 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 182 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 183 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 184 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **256 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `VulnerabilityRepository`, `request_service.py`, `erp_devops/api/app_factory.py`, `user_ticket_service.py`, `typing`, `GithubAdvisory`, `._unsupported`, `Triage`, `TriageService`, `RequestService`?**
  _High betweenness centrality (0.070) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.030442450732305806 - nodes in this community are weakly interconnected._
- **Why does `UserTicketService` connect `user_ticket_service.py` to `NoPayload`, `request_service.py`, `erp_devops/api/app_factory.py`, `ReadIssue`, `._unsupported`, `IntakeRecord`, `UserTicketRepository`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `request_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03448728035667453 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `typing`, `RuleVersion`, `SyntheticCatalog`, `SEInvalidModelException`, `refusal_code.py`, `CompanyId`, `NoPayload`, `paid_call.py`, `countries/exceptions/__init__.py`, `context/exceptions/__init__.py`, `ContractService`, `RequestContext`, `contract_change.py`, `synthetic/exceptions/__init__.py`, `problems/exceptions/__init__.py`, `error_code_entry.py`, `opaque_id.py`, `Problem`, `synthetic_company.py`, `event_envelope.py`, `EventEnvelope`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._