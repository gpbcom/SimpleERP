# Graph Report - backend

## Corpus Check
- 806 files · ~141,396 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6373 nodes · 13858 edges · 487 communities (156 shown, 331 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 1004 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AuditEntry
- erp_devops/api/app_factory.py
- ._unsupported
- service/request/request.py
- BudgetService
- typing
- quality.py
- CopyReadService
- DevopsConfig
- erp_models/exceptions/__init__.py
- EventEnvelope
- copy_refresh_job.py
- budgets_router.py
- RequestService
- devops_agent_rights.py
- SyntheticCatalog
- erp_platform/api/app_factory.py
- budgets/exceptions/__init__.py
- RequestItem
- RefusalReason
- UserTicketRepository
- copy_router.py
- UsageEvent
- synthetic/exceptions/__init__.py
- UserFeatureService
- DevopsAgentRun
- vulnerability_case.py
- FrozenErpModel
- models/audit/exceptions/__init__.py
- RequestBudget
- testing_plugin.py
- IntakeRecord
- PaidCall
- ContractService
- copies/exceptions/__init__.py
- HealthService
- DevopsAgentRight
- StandInHandler
- GithubAppConfig
- problems/exceptions/__init__.py
- StandInServer
- devops_agent_runs/devops_agent_run.py
- UserTicketService
- TriageService
- models/triage/exceptions/__init__.py
- UserContext
- AppFactory
- ReadRequest
- CostService
- UserTicketDetail
- CompanySnapshot
- MaskedCopy
- McpServerEntry
- CompanyContextService
- usage_event.py
- AsyncRunnable
- SEInvalidAuditQueryException
- KpiFigure
- VulnerabilityRepository
- intake_config.py
- models/quality/exceptions/__init__.py
- countries/country_pack.py
- event_envelope.py
- SEInvalidModelException
- StoreConfig
- reads/exceptions/__init__.py
- EvaluationCase
- RequestCosts
- SEInvalidBudgetNoticeException
- RunCost
- TriageTarget
- Triage
- vulnerability.py
- file
- rule_version.py
- UserFeatureItem
- ContextConfig
- country_rule.py
- api/exceptions/__init__.py
- BugOrFeatureRequest
- KindQuality
- MaskRegion
- read_issue.py
- RequestCostsPage
- TicketDraft
- TriageTargetsConfig
- UserTicketItem
- codes
- RequestContext
- codes
- ContractRepository
- DevopsAgentRead
- PostgresServerConfig
- ProblemBuilder
- Reach
- SEInvalidRightChangeException
- error_code_entry.py
- postgres_test_server.py
- models/github/exceptions/__init__.py
- KindCost
- re
- opaque_id.py
- postgres/exceptions/__init__.py
- github_issue_draft.py
- SEInvalidListPageException
- TriageSummary
- UserTicket
- codes
- operation_problem_handler.py
- SEInvalidAuditPageException
- RightsDecision
- KpiCalculator
- LogContext
- RecordRef
- stand_in/exceptions/__init__.py
- record_run
- ProblemHandler
- RequestState
- EntityOperations
- company_profile.py
- sanitiser_catalog.py
- Problem
- devops_agent_write.py
- intake_record.py
- SEInvalidRefreshRequestException
- JsonLinesRepository
- CompanyContextMiddleware
- erp_devops/api/exception_handlers/problem_handler.py
- GithubInstallationToken
- SEInvalidTriageCreationException
- error_catalog.py
- BaseService
- BaseRepository
- SECopyStorageUnreadableError
- platform_config.py
- PostgresConnection
- LoggingSetup
- security_term_catalog.py
- SECompanySourceUnreadableError
- country_rules_config.py
- cursor_page.py
- AppConfigLoader
- SEDevopsAgentRunInvalidEndedAt
- GithubAdvisory
- models/intake/exceptions/__init__.py
- StandInRoute
- requests/exceptions/__init__.py
- RequestStatus
- EnvironmentOverrides
- budget_check.py
- SEReservationInvalidReservationId
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SEInvalidIntakeSubmissionException
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- AsyncRunnable
- ReadTarget
- MaskingRules
- SEQualityConfigInvalidMinRuns
- SEServiceHealthInvalidStatus
- SEGithubIssueQueryInvalidLabel
- SEGithubSubIssueLinkInvalidSubIssueId
- SEHealthStatusInvalidStatus
- triage_targets
- TriageTimeLeft
- YamlCatalog
- ConfigSection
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
- SEScreenshotUnreadableError
- SETriageTransitionError
- SEAuditRecordUnreadableError
- SEBudgetNoticeRecordUnreadableError
- SECopyReadUnreadableError
- SEDevopsAgentRightRecordUnreadableError
- SESecretUnreadableError
- SEConfigSectionInvalidKey
- log_colors
- SEProblemUnknownCodeError
- SEErrorCodeCatalogUnreadableError
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- budgets
- high
- low
- SEDevopsAgentRunInvalidOutputTokens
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
- `AppFactory` --uses--> `RefusalCatalog`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py
- `ProblemBuilder` --uses--> `RefusalCatalog`  [INFERRED]
  shared/context/src/erp_context/api/problems/problem_builder.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (487 total, 331 thin omitted)

### Community 0 - "AuditEntry"
Cohesion: 0.05
Nodes (11): list_audit(), AuditingService, AuditEntry, AuditPage, AuditQuery, ActorRole, AuditDecision, AuditKind (+3 more)

### Community 1 - "erp_devops/api/app_factory.py"
Cohesion: 0.04
Nodes (19): get_agent_rights_service(), get_audit_service(), get_budget_service(), get_health_service(), get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service() (+11 more)

### Community 2 - "._unsupported"
Cohesion: 0.03
Nodes (3): SELoggingConfigInvalidError, SELoggingError, LogService

### Community 3 - "service/request/request.py"
Cohesion: 0.05
Nodes (19): UserFeatureLabel, UserLabel, UserTicketLabel, GithubIssueDraft, GithubIssueQuery, GithubSubIssueLink, IntakeConfig, IntakeRecordQuery (+11 more)

### Community 4 - "BudgetService"
Cohesion: 0.05
Nodes (10): BaseService, BudgetNotice, BudgetStatus, AdmissionDecision, BudgetNoticeKind, BudgetState, SEBudgetNoticeInvalidNoticeKind, BudgetService (+2 more)

### Community 5 - "typing"
Cohesion: 0.08
Nodes (6): BaseRepository, NoPayload, ConfigurationService, SEConfigFileUnreadableError, SEConfigStorageError, ConfigurationRepository

### Community 6 - "quality.py"
Cohesion: 0.04
Nodes (10): QualityConfig, QualityReport, BudgetServices, EvaluationSetBuilder, QualityService, DevopsAgentRunRepository, SEDevopsAgentRunAlreadyStoredError, SEDevopsAgentRunRecordUnreadableError (+2 more)

### Community 7 - "CopyReadService"
Cohesion: 0.04
Nodes (6): CopyRead, CopyState, CopyTool, ReadOutcome, CopyReadService, CopyReadRepository

### Community 8 - "DevopsConfig"
Cohesion: 0.05
Nodes (17): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException, CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir (+9 more)

### Community 9 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+21 more)

### Community 10 - "EventEnvelope"
Cohesion: 0.04
Nodes (8): EventEnvelope, RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 11 - "copy_refresh_job.py"
Cohesion: 0.05
Nodes (9): CompanyProfile, MaskingCatalog, CopyServices, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, Masker, CompanySourceRepository (+1 more)

### Community 12 - "budgets_router.py"
Cohesion: 0.04
Nodes (5): RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, ResourceRouter

### Community 13 - "RequestService"
Cohesion: 0.05
Nodes (3): IntakeRoute, IntakeSubmission, RequestService

### Community 14 - "devops_agent_rights.py"
Cohesion: 0.05
Nodes (9): change_right(), list_rights(), AgentPermission, RightAction, RightChange, DevopsAgentRightsService, SEDevopsAgentRightForbiddenError, SEDevopsAgentRightsError (+1 more)

### Community 15 - "SyntheticCatalog"
Cohesion: 0.05
Nodes (7): RecordId, SyntheticCatalog, SyntheticCompany, SyntheticUser, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 16 - "erp_platform/api/app_factory.py"
Cohesion: 0.05
Nodes (9): NoPayload, ErrorCatalog, ProblemDetails, AppFactory, get_problem_service(), ProblemHandler, ProblemService, ProblemRepository (+1 more)

### Community 17 - "budgets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (14): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException, SEInvalidRunAdmissionException (+6 more)

### Community 18 - "RequestItem"
Cohesion: 0.08
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 19 - "RefusalReason"
Cohesion: 0.08
Nodes (14): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+6 more)

### Community 21 - "copy_router.py"
Cohesion: 0.06
Nodes (8): OperationProblemHandler, RunProblemHandler, CopiesRouter, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 22 - "UsageEvent"
Cohesion: 0.06
Nodes (5): UsageEvent, UtcTimestamp, MeteringClient, MeteringServerRepository, UsageEventWriter

### Community 23 - "synthetic/exceptions/__init__.py"
Cohesion: 0.08
Nodes (18): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+10 more)

### Community 24 - "UserFeatureService"
Cohesion: 0.08
Nodes (9): ReadProblemHandler, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError (+1 more)

### Community 26 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 27 - "FrozenErpModel"
Cohesion: 0.07
Nodes (10): FrozenErpModel, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost (+2 more)

### Community 28 - "models/audit/exceptions/__init__.py"
Cohesion: 0.08
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 29 - "RequestBudget"
Cohesion: 0.07
Nodes (8): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget, SERequestBudgetRecordUnreadableError, SERequestBudgetStorageError

### Community 30 - "testing_plugin.py"
Cohesion: 0.06
Nodes (4): PostgresTestServerFactory, LogCapture, TestingPlugin, PostgresTestServer

### Community 31 - "IntakeRecord"
Cohesion: 0.06
Nodes (6): IntakeRecord, SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 32 - "PaidCall"
Cohesion: 0.10
Nodes (12): CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature (+4 more)

### Community 33 - "ContractService"
Cohesion: 0.09
Nodes (3): ContractChange, ContractReport, ContractService

### Community 34 - "copies/exceptions/__init__.py"
Cohesion: 0.10
Nodes (19): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+11 more)

### Community 35 - "HealthService"
Cohesion: 0.07
Nodes (8): CursorPage, HealthState, HealthStatus, get_contract_service(), get_health_service(), get_logger(), get_health(), HealthService

### Community 36 - "DevopsAgentRight"
Cohesion: 0.10
Nodes (7): DevopsAgentRight, SEDevopsAgentRightInvalidChangedAt, SEDevopsAgentRightInvalidChangedBy, SEDevopsAgentRightInvalidGranted, SEDevopsAgentRightInvalidPermission, SEDevopsAgentRightInvalidRepository, SEInvalidDevopsAgentRightException

### Community 37 - "StandInHandler"
Cohesion: 0.08
Nodes (3): HttpMethod, StandInHandler, StandInHttpServer

### Community 38 - "GithubAppConfig"
Cohesion: 0.10
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 39 - "problems/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 40 - "StandInServer"
Cohesion: 0.07
Nodes (6): RunnableFactory, BaseRunnable, Runnable, HelperFactory, StandInServerFactory, StandInServer

### Community 41 - "devops_agent_runs/devops_agent_run.py"
Cohesion: 0.11
Nodes (19): SEDevopsAgentRunInvalidApprovedFirstTime, SEDevopsAgentRunInvalidCandidatesRejected, SEDevopsAgentRunInvalidCostUsd, SEDevopsAgentRunInvalidCustomerRef, SEDevopsAgentRunInvalidFirstCandidatePassed, SEDevopsAgentRunInvalidInputTokens, SEDevopsAgentRunInvalidReads, SEDevopsAgentRunInvalidRepository (+11 more)

### Community 43 - "TriageService"
Cohesion: 0.09
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 44 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 45 - "UserContext"
Cohesion: 0.08
Nodes (7): PolicyEffect, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext, Policy, RightsService

### Community 46 - "AppFactory"
Cohesion: 0.07
Nodes (5): AppFactory, AppLifespan, CopyMcpServer, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 47 - "ReadRequest"
Cohesion: 0.10
Nodes (9): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef (+1 more)

### Community 48 - "CostService"
Cohesion: 0.07
Nodes (4): CostService, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 49 - "UserTicketDetail"
Cohesion: 0.11
Nodes (9): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+1 more)

### Community 50 - "CompanySnapshot"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 52 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 53 - "CompanyContextService"
Cohesion: 0.08
Nodes (4): RightsGuard, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 54 - "usage_event.py"
Cohesion: 0.09
Nodes (8): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant

### Community 55 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 56 - "SEInvalidAuditQueryException"
Cohesion: 0.08
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 57 - "KpiFigure"
Cohesion: 0.11
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 59 - "intake_config.py"
Cohesion: 0.11
Nodes (8): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException

### Community 60 - "models/quality/exceptions/__init__.py"
Cohesion: 0.11
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 61 - "countries/country_pack.py"
Cohesion: 0.09
Nodes (5): CountryPack, CountryRule, YamlCatalog, CountryRules, CountryPackRepository

### Community 62 - "event_envelope.py"
Cohesion: 0.10
Nodes (8): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 63 - "SEInvalidModelException"
Cohesion: 0.09
Nodes (8): SEInvalidModelException, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 64 - "StoreConfig"
Cohesion: 0.09
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 65 - "reads/exceptions/__init__.py"
Cohesion: 0.13
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 66 - "EvaluationCase"
Cohesion: 0.14
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 67 - "RequestCosts"
Cohesion: 0.12
Nodes (7): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch, RequestCosts

### Community 68 - "SEInvalidBudgetNoticeException"
Cohesion: 0.10
Nodes (7): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 69 - "RunCost"
Cohesion: 0.13
Nodes (7): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind, RunCost

### Community 70 - "TriageTarget"
Cohesion: 0.13
Nodes (7): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget

### Community 72 - "vulnerability.py"
Cohesion: 0.11
Nodes (7): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisoryDraft

### Community 73 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 74 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 75 - "UserFeatureItem"
Cohesion: 0.14
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 76 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 77 - "country_rule.py"
Cohesion: 0.13
Nodes (11): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+3 more)

### Community 78 - "api/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): CopySummary, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 79 - "BugOrFeatureRequest"
Cohesion: 0.15
Nodes (6): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 80 - "KindQuality"
Cohesion: 0.15
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 81 - "MaskRegion"
Cohesion: 0.15
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 82 - "read_issue.py"
Cohesion: 0.12
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 83 - "RequestCostsPage"
Cohesion: 0.15
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 84 - "TicketDraft"
Cohesion: 0.15
Nodes (6): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, TicketDraft

### Community 85 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 86 - "UserTicketItem"
Cohesion: 0.15
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 87 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 88 - "RequestContext"
Cohesion: 0.12
Nodes (4): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext

### Community 89 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 91 - "DevopsAgentRead"
Cohesion: 0.14
Nodes (5): DevopsAgentRead, SEDevopsAgentReadInvalidCustomerRef, SEDevopsAgentReadInvalidReference, SEDevopsAgentReadInvalidTarget, SEInvalidDevopsAgentReadException

### Community 92 - "PostgresServerConfig"
Cohesion: 0.13
Nodes (6): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, PostgresServerConfig

### Community 93 - "ProblemBuilder"
Cohesion: 0.10
Nodes (3): ProblemBuilder, ProblemResponse, RefusalHandler

### Community 95 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 96 - "SEInvalidRightChangeException"
Cohesion: 0.11
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 97 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 99 - "models/github/exceptions/__init__.py"
Cohesion: 0.17
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 100 - "KindCost"
Cohesion: 0.16
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 101 - "re"
Cohesion: 0.16
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 102 - "opaque_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 103 - "postgres/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 104 - "github_issue_draft.py"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 105 - "SEInvalidListPageException"
Cohesion: 0.15
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 106 - "TriageSummary"
Cohesion: 0.17
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 107 - "UserTicket"
Cohesion: 0.17
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 108 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 109 - "operation_problem_handler.py"
Cohesion: 0.14
Nodes (6): SEOperationError, SEOperationNotSupportedError, SEBudgetError, SEBudgetRequestUnknownError, SEQualityError, SEQualityInvalidPeriodError

### Community 110 - "SEInvalidAuditPageException"
Cohesion: 0.13
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 112 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 115 - "RecordRef"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 116 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 117 - "record_run"
Cohesion: 0.19
Nodes (5): get_agent_run_service(), authorise_read(), get_run(), list_runs(), record_run()

### Community 119 - "RequestState"
Cohesion: 0.13
Nodes (5): get_request(), list_requests(), submit(), IntakeReceipt, RequestState

### Community 121 - "company_profile.py"
Cohesion: 0.17
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 122 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 124 - "devops_agent_write.py"
Cohesion: 0.18
Nodes (4): DevopsAgentWrite, SEDevopsAgentWriteInvalidKind, SEDevopsAgentWriteInvalidReference, SEInvalidDevopsAgentWriteException

### Community 125 - "intake_record.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 126 - "SEInvalidRefreshRequestException"
Cohesion: 0.18
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 127 - "JsonLinesRepository"
Cohesion: 0.15
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 130 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.18
Nodes (5): SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 131 - "GithubInstallationToken"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 132 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 133 - "error_catalog.py"
Cohesion: 0.18
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 137 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 142 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 143 - "SECompanySourceUnreadableError"
Cohesion: 0.18
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 144 - "country_rules_config.py"
Cohesion: 0.17
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 145 - "cursor_page.py"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 147 - "SEDevopsAgentRunInvalidEndedAt"
Cohesion: 0.13
Nodes (4): SEDevopsAgentRunInvalidEndedAt, SEDevopsAgentRunInvalidReleasedAt, SEDevopsAgentRunInvalidSpecChecksPassed, SEDevopsAgentRunInvalidUserTicketAt

### Community 149 - "models/intake/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException

### Community 151 - "requests/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease

### Community 155 - "budget_check.py"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 156 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 159 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 160 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 161 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.23
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 163 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 164 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 167 - "ReadTarget"
Cohesion: 0.25
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 175 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 179 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 180 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 181 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 182 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 184 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 185 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 186 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 187 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 188 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 190 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 191 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 192 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 202 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 205 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 210 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 211 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 212 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 213 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 214 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 216 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 217 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 218 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **331 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `typing` to `AuditEntry`, `erp_devops/api/app_factory.py`, `._unsupported`, `service/request/request.py`, `BudgetService`, `quality.py`, `CopyReadService`, `copy_refresh_job.py`, `RequestService`, `devops_agent_rights.py`, `GithubAdvisory`, `UserFeatureService`, `RequestBudget`, `UserTicketService`, `TriageService`, `CostService`, `MaskedCopy`, `VulnerabilityRepository`, `Triage`, `vulnerability.py`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `NoPayload` (e.g. with `AuditService` and `BudgetService`) actually correct?**
  _`NoPayload` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `AuditEntry` be split into smaller, more focused modules?**
  _Cohesion score 0.04581580177653109 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `erp_devops/api/app_factory.py`, `erp_devops/api/exception_handlers/problem_handler.py`, `service/request/request.py`, `BudgetService`, `typing`, `._unsupported`, `security_term_catalog.py`, `RequestItem`, `UserTicketRepository`, `UserFeatureService`, `IntakeRecord`, `GithubAppConfig`, `AppFactory`, `VulnerabilityRepository`, `reads/exceptions/__init__.py`, `SEScreenshotUnreadableError`, `vulnerability.py`, `RequestState`, `sanitiser_catalog.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `DevopsAgentRun` (e.g. with `record_run()` and `DevopsAgentRead`) actually correct?**
  _`DevopsAgentRun` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_devops/api/app_factory.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04290091930541369 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `typing`, `EventEnvelope`, `SyntheticCatalog`, `erp_platform/api/app_factory.py`, `country_rules_config.py`, `cursor_page.py`, `RefusalReason`, `UsageEvent`, `synthetic/exceptions/__init__.py`, `budget_check.py`, `SEReservationInvalidReservationId`, `PaidCall`, `ContractService`, `HealthService`, `problems/exceptions/__init__.py`, `UserContext`, `usage_event.py`, `countries/country_pack.py`, `event_envelope.py`, `SEInvalidModelException`, `rule_version.py`, `ContextConfig`, `country_rule.py`, `RequestContext`, `error_code_entry.py`, `opaque_id.py`, `RightsDecision`, `RecordRef`, `Problem`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._