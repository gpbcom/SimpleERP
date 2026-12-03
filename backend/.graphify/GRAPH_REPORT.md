# Graph Report - backend

## Corpus Check
- 806 files · ~139,905 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6367 nodes · 13836 edges · 495 communities (161 shown, 334 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 1004 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- service/request/request.py
- typing
- BudgetService
- service/user_ticket/user_ticket.py
- RequestService
- FrozenErpModel
- QualityService
- service/devops_agent_run/devops_agent_run.py
- IntakeRecord
- problems/exceptions/__init__.py
- CopyReadService
- DevopsAgentRun
- RequestItem
- erp_devops/api/app_factory.py
- CompanyContextService
- OutboxRelay
- BugOrFeatureRequest
- copy_refresh_job.py
- UserTicketRepository
- StandInServer
- vulnerability_case.py
- erp_models/exceptions/__init__.py
- synthetic_user.py
- RequestContext
- erp_devops/api/dependencies.py
- IntakeConfig
- copy_router.py
- TriageService
- AppFactory
- copies/exceptions/__init__.py
- sanitiser_catalog.py
- refusal_code.py
- erp_devops/api/exception_handlers/problem_handler.py
- GithubAppConfig
- ReadRequest
- models/triage/exceptions/__init__.py
- SyntheticCatalog
- postgres/exceptions/__init__.py
- AuditRepository
- masking_catalog.py
- UserTicketDetail
- ContractService
- CompanySnapshot
- synthetic/exceptions/__init__.py
- AsyncRunnable
- KpiFigure
- RefusalReason
- event_envelope.py
- PaidCall
- models/quality/exceptions/__init__.py
- AppFactory
- CopiesConfig
- MaskedCopy
- CompanyId
- NoPayload
- EvaluationCase
- UserFeatureService
- TriageSummary
- re
- contract_change.py
- Runnable
- RequestCosts
- CostService
- RunCost
- TriageTarget
- country_rule.py
- DevopsAgentRunService
- reads/exceptions/__init__.py
- TicketDraft
- file
- Triage
- rule_version.py
- DevopsAgentRight
- UserFeatureItem
- ContextConfig
- RecordRef
- DevopsAgentRightsService
- api/exceptions/__init__.py
- SEInvalidBudgetStatusException
- KindQuality
- MaskRegion
- RequestCostsPage
- TriageTargetsConfig
- UserTicketItem
- codes
- HealthStatus
- codes
- DevopsAgentRead
- GithubIssueDraft
- SEInvalidReadIssueException
- request_budgets/request_budget.py
- PostgresServerConfig
- LogCapture
- AuditService
- SEInvalidAuditEntryException
- RequestKind
- Reach
- error_code_entry.py
- postgres_test_server.py
- ContractRepository
- StandInHandler
- KindCost
- McpServerEntry
- .run
- usage_event_exceptions.py
- AuditEntry
- AuditQuery
- SEInvalidListPageException
- UserFeature
- UserTicket
- codes
- operation_problem_handler.py
- SEInvalidAuditPageException
- SEInvalidStoreConfigException
- SEInvalidModelException
- RightsDecision
- RunAdmission
- KpiCalculator
- LogContext
- errors/configuration/__init__.py
- stand_in/exceptions/__init__.py
- record_run
- models/audit/exceptions/__init__.py
- budgets/exceptions/__init__.py
- company_profile.py
- SELoggingConfigInvalidError
- SEInvalidMoneyException
- SEBudgetsConfigInvalidDefaultTurnLimit
- devops_agent_write.py
- advisories/exceptions/__init__.py
- SEInvalidRefreshRequestException
- GithubInstallationToken
- SEInvalidTriageCreationException
- error_catalog.py
- BaseService
- BaseRepository
- SECopyStorageUnreadableError
- stand_in_server.py
- platform_config.py
- UserContext
- HealthService
- EnvironmentOverrides
- LoggingSetup
- devops_agent_rights/devops_agent_right.py
- RightChange
- VulnerabilityRepository
- ConfigSection
- ProblemHandler
- AppConfigLoader
- SEDevopsConfigInvalidStore
- McpConfig
- SEInvalidRunAdmissionException
- SECursorPageInvalidItems
- StandInRoute
- right_change.py
- settlement_exceptions.py
- models/github/exceptions/__init__.py
- SEInvalidMaskedScreenshotException
- SEJsonLinesFileUnreadableError
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- GithubAdvisory
- SEQualityConfigInvalidMinRuns
- SEServiceHealthInvalidStatus
- SEUtcTimestampInvalidInstant
- SEBudgetCheckInvalidWithinBudget
- SEReservationInvalidReservationId
- triage_targets
- file
- file
- json
- entries
- file
- file
- json
- github
- intake
- devops/conf/app.yaml
- copies
- default
- SEDevopsAgentRunDuplicateError
- SETriageTransitionError
- SEBudgetNoticeRecordUnreadableError
- SECopyReadUnreadableError
- SERequestBudgetRecordUnreadableError
- SESecretUnreadableError
- log_colors
- SEProblemUnknownCodeError
- SEErrorCodeCatalogUnreadableError
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- health
- JsonLinesFormatter
- budgets
- high
- low
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 106 edges
2. `DevopsAgentRun` - 86 edges
3. `RequestService` - 75 edges
4. `UserTicketService` - 63 edges
5. `FrozenErpModel` - 59 edges
6. `SEInvalidModelException` - 59 edges
7. `ListPage` - 55 edges
8. `UserFeatureService` - 50 edges
9. `AuditEntry` - 48 edges
10. `UserTicketRepository` - 44 edges

## Surprising Connections (you probably didn't know these)
- `ContractService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/contract/contract.py → models/src/erp_models/base/no_payload.py
- `HealthService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/health/health.py → models/src/erp_models/base/no_payload.py
- `ContractRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/contract/contract.py → models/src/erp_models/base/no_payload.py
- `ProblemRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/problem/problem.py → models/src/erp_models/base/no_payload.py
- `AppFactory` --uses--> `RefusalCatalog`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (495 total, 334 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.03
Nodes (5): NoPayload, ConfigurationService, SEConfigFileUnreadableError, SEConfigStorageError, ConfigurationRepository

### Community 1 - "service/request/request.py"
Cohesion: 0.04
Nodes (19): GithubSubIssueLink, IntakeRoute, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId (+11 more)

### Community 2 - "typing"
Cohesion: 0.08
Nodes (11): get_health_service(), EntityOperations, BaseRepository, BaseService, ListPage, ServiceHealthState, ServiceHealth, EvaluationSetBuilder (+3 more)

### Community 3 - "BudgetService"
Cohesion: 0.05
Nodes (10): BudgetNotice, BudgetStatus, AdmissionDecision, BudgetNoticeKind, BudgetState, SEBudgetStatusInvalidState, RequestBudget, BudgetService (+2 more)

### Community 4 - "service/user_ticket/user_ticket.py"
Cohesion: 0.05
Nodes (15): ReadProblemHandler, UserFeatureLabel, UserTicketLabel, GithubIssueQuery, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError (+7 more)

### Community 5 - "RequestService"
Cohesion: 0.05
Nodes (7): get_request_service(), get_request(), list_requests(), submit(), GithubAdvisoryDraft, RequestFilter, RequestService

### Community 6 - "FrozenErpModel"
Cohesion: 0.06
Nodes (10): FrozenErpModel, UsageEvent, Money, BudgetCheck, Reservation, Settlement, UtcTimestamp, MeteringClient (+2 more)

### Community 7 - "QualityService"
Cohesion: 0.04
Nodes (10): BudgetsConfig, DevopsConfig, QualityConfig, QualityReport, StoreConfig, BudgetServices, SEDevopsConfigError, SEDevopsConfigInvalidError (+2 more)

### Community 8 - "service/devops_agent_run/devops_agent_run.py"
Cohesion: 0.05
Nodes (9): AgentPermission, RightAction, DevopsAgentRightRepository, SEDevopsAgentRightRecordUnreadableError, SEDevopsAgentRightStorageError, DevopsAgentRunRepository, SEDevopsAgentRunAlreadyStoredError, SEDevopsAgentRunRecordUnreadableError (+1 more)

### Community 9 - "IntakeRecord"
Cohesion: 0.05
Nodes (7): IntakeRecord, IntakeRecordQuery, SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 10 - "problems/exceptions/__init__.py"
Cohesion: 0.07
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 11 - "CopyReadService"
Cohesion: 0.05
Nodes (6): CopyRead, CopyState, CopyTool, ReadOutcome, CopyReadService, CopyReadRepository

### Community 12 - "DevopsAgentRun"
Cohesion: 0.09
Nodes (25): DevopsAgentRun, SEDevopsAgentRunInvalidApprovedFirstTime, SEDevopsAgentRunInvalidCandidatesRejected, SEDevopsAgentRunInvalidCostUsd, SEDevopsAgentRunInvalidCustomerRef, SEDevopsAgentRunInvalidEndedAt, SEDevopsAgentRunInvalidFirstCandidatePassed, SEDevopsAgentRunInvalidInputTokens (+17 more)

### Community 13 - "RequestItem"
Cohesion: 0.08
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 14 - "erp_devops/api/app_factory.py"
Cohesion: 0.06
Nodes (5): RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, ResourceRouter

### Community 15 - "CompanyContextService"
Cohesion: 0.06
Nodes (5): CompanyContextMiddleware, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService

### Community 16 - "OutboxRelay"
Cohesion: 0.05
Nodes (6): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 17 - "BugOrFeatureRequest"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 18 - "copy_refresh_job.py"
Cohesion: 0.08
Nodes (9): CompanyProfile, MaskingCatalog, CopyServices, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, Masker, CompanySourceRepository (+1 more)

### Community 20 - "StandInServer"
Cohesion: 0.06
Nodes (6): HelperFactory, PostgresTestServerFactory, StandInServerFactory, TestingPlugin, PostgresTestServer, StandInServer

### Community 21 - "vulnerability_case.py"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 22 - "erp_models/exceptions/__init__.py"
Cohesion: 0.09
Nodes (20): SEError, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError (+12 more)

### Community 23 - "synthetic_user.py"
Cohesion: 0.06
Nodes (8): RecordId, SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticUser, OutboxStore

### Community 25 - "RequestContext"
Cohesion: 0.07
Nodes (6): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, RequestContextStore, SyntheticCompanyContext

### Community 26 - "erp_devops/api/dependencies.py"
Cohesion: 0.07
Nodes (12): get_budget_service(), get_logger(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), list_user_features(), get_draft(), get_user_ticket() (+4 more)

### Community 27 - "IntakeConfig"
Cohesion: 0.08
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 28 - "copy_router.py"
Cohesion: 0.08
Nodes (8): OperationProblemHandler, RunProblemHandler, CopiesRouter, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 29 - "TriageService"
Cohesion: 0.08
Nodes (6): Severity, TriageStage, TriageState, TriageCreation, TriageTimeLeft, TriageService

### Community 30 - "AppFactory"
Cohesion: 0.05
Nodes (3): AppFactory, AppLifespan, CopyMcpServer

### Community 31 - "copies/exceptions/__init__.py"
Cohesion: 0.10
Nodes (19): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+11 more)

### Community 32 - "sanitiser_catalog.py"
Cohesion: 0.08
Nodes (10): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable (+2 more)

### Community 33 - "refusal_code.py"
Cohesion: 0.09
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+4 more)

### Community 34 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.07
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 35 - "GithubAppConfig"
Cohesion: 0.10
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 36 - "ReadRequest"
Cohesion: 0.10
Nodes (9): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef (+1 more)

### Community 37 - "models/triage/exceptions/__init__.py"
Cohesion: 0.09
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 38 - "SyntheticCatalog"
Cohesion: 0.07
Nodes (5): SyntheticCatalog, SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 39 - "postgres/exceptions/__init__.py"
Cohesion: 0.09
Nodes (10): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+2 more)

### Community 40 - "AuditRepository"
Cohesion: 0.06
Nodes (3): AuditRepository, SEAuditRecordUnreadableError, SEAuditStorageError

### Community 41 - "masking_catalog.py"
Cohesion: 0.09
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 42 - "UserTicketDetail"
Cohesion: 0.11
Nodes (9): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+1 more)

### Community 43 - "ContractService"
Cohesion: 0.11
Nodes (3): ContractChange, ContractReport, ContractService

### Community 44 - "CompanySnapshot"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 45 - "synthetic/exceptions/__init__.py"
Cohesion: 0.10
Nodes (13): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+5 more)

### Community 46 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 47 - "KpiFigure"
Cohesion: 0.11
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 48 - "RefusalReason"
Cohesion: 0.08
Nodes (6): RefusalCatalog, PolicyEffect, RefusalReason, RightsGuard, Policy, RightsService

### Community 49 - "event_envelope.py"
Cohesion: 0.11
Nodes (9): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidRecordIdException (+1 more)

### Community 50 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 51 - "models/quality/exceptions/__init__.py"
Cohesion: 0.11
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 52 - "AppFactory"
Cohesion: 0.07
Nodes (4): ErrorCatalog, AppFactory, ProblemRepository, OperationNotSupportedHandler

### Community 53 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 55 - "CompanyId"
Cohesion: 0.09
Nodes (9): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey, CompanyId, SECompanyIdInvalidValue (+1 more)

### Community 56 - "NoPayload"
Cohesion: 0.09
Nodes (4): NoPayload, CursorPage, ProblemDetails, ProblemService

### Community 57 - "EvaluationCase"
Cohesion: 0.14
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 59 - "TriageSummary"
Cohesion: 0.11
Nodes (9): FeatureState, TicketState, TriageSeverity, TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState (+1 more)

### Community 60 - "re"
Cohesion: 0.09
Nodes (5): CountryPack, CountryRule, YamlCatalog, CountryRules, CountryPackRepository

### Community 61 - "contract_change.py"
Cohesion: 0.09
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 62 - "Runnable"
Cohesion: 0.09
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 63 - "RequestCosts"
Cohesion: 0.12
Nodes (7): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch, RequestCosts

### Community 64 - "CostService"
Cohesion: 0.10
Nodes (4): CostService, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 65 - "RunCost"
Cohesion: 0.13
Nodes (7): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind, RunCost

### Community 66 - "TriageTarget"
Cohesion: 0.13
Nodes (7): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget

### Community 67 - "country_rule.py"
Cohesion: 0.11
Nodes (11): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+3 more)

### Community 68 - "DevopsAgentRunService"
Cohesion: 0.10
Nodes (4): ReadTarget, WorkKind, WriteKind, DevopsAgentRunService

### Community 69 - "reads/exceptions/__init__.py"
Cohesion: 0.15
Nodes (11): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+3 more)

### Community 70 - "TicketDraft"
Cohesion: 0.12
Nodes (6): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, TicketDraft

### Community 71 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 73 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 76 - "UserFeatureItem"
Cohesion: 0.14
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 77 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 78 - "RecordRef"
Cohesion: 0.13
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 79 - "DevopsAgentRightsService"
Cohesion: 0.11
Nodes (6): get_agent_rights_service(), change_right(), list_rights(), DevopsAgentRightsService, SEDevopsAgentRightForbiddenError, SEDevopsAgentRightsError

### Community 80 - "api/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): CopySummary, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 81 - "SEInvalidBudgetStatusException"
Cohesion: 0.12
Nodes (6): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 82 - "KindQuality"
Cohesion: 0.15
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 83 - "MaskRegion"
Cohesion: 0.15
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 84 - "RequestCostsPage"
Cohesion: 0.15
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 85 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 86 - "UserTicketItem"
Cohesion: 0.15
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 87 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 88 - "HealthStatus"
Cohesion: 0.09
Nodes (5): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, get_health()

### Community 89 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 90 - "DevopsAgentRead"
Cohesion: 0.14
Nodes (5): DevopsAgentRead, SEDevopsAgentReadInvalidCustomerRef, SEDevopsAgentReadInvalidReference, SEDevopsAgentReadInvalidTarget, SEInvalidDevopsAgentReadException

### Community 91 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 92 - "SEInvalidReadIssueException"
Cohesion: 0.12
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 93 - "request_budgets/request_budget.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 94 - "PostgresServerConfig"
Cohesion: 0.13
Nodes (6): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, PostgresServerConfig

### Community 96 - "AuditService"
Cohesion: 0.10
Nodes (4): get_audit_service(), list_audit(), AuditPage, AuditService

### Community 97 - "SEInvalidAuditEntryException"
Cohesion: 0.12
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 99 - "RequestKind"
Cohesion: 0.12
Nodes (6): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt, RequestKind, RequestState

### Community 100 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 101 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 105 - "KindCost"
Cohesion: 0.16
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 106 - "McpServerEntry"
Cohesion: 0.16
Nodes (5): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 107 - ".run"
Cohesion: 0.12
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 108 - "usage_event_exceptions.py"
Cohesion: 0.14
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 109 - "AuditEntry"
Cohesion: 0.22
Nodes (5): AuditingService, AuditEntry, ActorRole, AuditDecision, AuditKind

### Community 112 - "SEInvalidListPageException"
Cohesion: 0.15
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 113 - "UserFeature"
Cohesion: 0.17
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 114 - "UserTicket"
Cohesion: 0.17
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 115 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 116 - "operation_problem_handler.py"
Cohesion: 0.14
Nodes (6): SEOperationError, SEOperationNotSupportedError, SEBudgetError, SEBudgetRequestUnknownError, SEQualityError, SEQualityInvalidPeriodError

### Community 117 - "SEInvalidAuditPageException"
Cohesion: 0.13
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 119 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 121 - "SEInvalidModelException"
Cohesion: 0.13
Nodes (5): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEException, SEInvalidModelException

### Community 122 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 126 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 127 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 128 - "record_run"
Cohesion: 0.19
Nodes (5): get_agent_run_service(), authorise_read(), get_run(), list_runs(), record_run()

### Community 129 - "models/audit/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 130 - "budgets/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 131 - "company_profile.py"
Cohesion: 0.17
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 133 - "SEInvalidMoneyException"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 134 - "SEBudgetsConfigInvalidDefaultTurnLimit"
Cohesion: 0.17
Nodes (4): SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 135 - "devops_agent_write.py"
Cohesion: 0.18
Nodes (4): DevopsAgentWrite, SEDevopsAgentWriteInvalidKind, SEDevopsAgentWriteInvalidReference, SEInvalidDevopsAgentWriteException

### Community 136 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 138 - "SEInvalidRefreshRequestException"
Cohesion: 0.18
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 139 - "GithubInstallationToken"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 140 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 141 - "error_catalog.py"
Cohesion: 0.18
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 146 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 147 - "UserContext"
Cohesion: 0.21
Nodes (4): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 148 - "HealthService"
Cohesion: 0.17
Nodes (5): get_contract_service(), get_health_service(), get_logger(), get_problem_service(), HealthService

### Community 153 - "devops_agent_rights/devops_agent_right.py"
Cohesion: 0.27
Nodes (6): SEDevopsAgentRightInvalidChangedAt, SEDevopsAgentRightInvalidChangedBy, SEDevopsAgentRightInvalidGranted, SEDevopsAgentRightInvalidPermission, SEDevopsAgentRightInvalidRepository, SEInvalidDevopsAgentRightException

### Community 156 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 161 - "SEDevopsConfigInvalidStore"
Cohesion: 0.20
Nodes (3): SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 162 - "McpConfig"
Cohesion: 0.19
Nodes (3): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig

### Community 163 - "SEInvalidRunAdmissionException"
Cohesion: 0.24
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind

### Community 164 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 167 - "right_change.py"
Cohesion: 0.30
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 168 - "settlement_exceptions.py"
Cohesion: 0.22
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 169 - "models/github/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException

### Community 171 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.22
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 174 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 175 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 176 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 177 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 185 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 186 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 187 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 188 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 189 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 191 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 192 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 193 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 194 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 195 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 198 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 199 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 200 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 207 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 210 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 214 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 215 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 216 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 217 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 218 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 221 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 222 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 223 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **334 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `service/request/request.py`, `typing`, `BudgetService`, `SELoggingConfigInvalidError`, `RequestService`, `service/user_ticket/user_ticket.py`, `QualityService`, `service/devops_agent_run/devops_agent_run.py`, `CopyReadService`, `copy_refresh_job.py`, `erp_devops/api/dependencies.py`, `VulnerabilityRepository`, `TriageService`, `AuditRepository`, `MaskedCopy`, `UserFeatureService`, `CostService`, `DevopsAgentRunService`, `TicketDraft`, `DevopsAgentRightsService`, `AuditService`, `AuditEntry`, `RunAdmission`?**
  _High betweenness centrality (0.056) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `NoPayload` (e.g. with `AuditService` and `BudgetService`) actually correct?**
  _`NoPayload` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.027655677655677655 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `NoPayload`, `service/request/request.py`, `typing`, `GithubAppConfig`, `UserFeatureService`, `RequestKind`, `sanitiser_catalog.py`, `erp_devops/api/exception_handlers/problem_handler.py`, `IntakeConfig`, `IntakeRecord`, `service/user_ticket/user_ticket.py`, `VulnerabilityRepository`, `RequestItem`, `erp_devops/api/app_factory.py`, `UserTicketRepository`, `erp_devops/api/dependencies.py`, `GithubIssueDraft`, `AppFactory`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `DevopsAgentRun` (e.g. with `record_run()` and `DevopsAgentRead`) actually correct?**
  _`DevopsAgentRun` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `service/request/request.py` be split into smaller, more focused modules?**
  _Cohesion score 0.040199750312109865 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `typing`, `problems/exceptions/__init__.py`, `UserContext`, `synthetic_user.py`, `RequestContext`, `refusal_code.py`, `SyntheticCatalog`, `ContractService`, `event_envelope.py`, `PaidCall`, `CompanyId`, `NoPayload`, `re`, `contract_change.py`, `country_rule.py`, `rule_version.py`, `ContextConfig`, `RecordRef`, `HealthStatus`, `error_code_entry.py`, `SEInvalidModelException`, `RightsDecision`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._