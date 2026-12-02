# Graph Report - devops

## Corpus Check
- 389 files · ~93,833 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4004 nodes · 8849 edges · 253 communities (95 shown, 158 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 457 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- RequestService
- typing
- config/intake/exceptions/__init__.py
- NoPayload
- AuditEntry
- CopyRepository
- dependencies.py
- user_ticket_repository.py
- budget_service.py
- logging
- UserTicketRepository
- AgentRun
- requests/exceptions/__init__.py
- vulnerability_case.py
- models/budgets/exceptions/__init__.py
- agent_run.py
- SEInvalidAuditEntryException
- tickets/exceptions/__init__.py
- models/copies/exceptions/__init__.py
- IntakeRecord
- items/exceptions/__init__.py
- UserFeatureService
- agent_run_router.py
- RequestBudget
- models/triage/exceptions/__init__.py
- AdmissionService
- UserTicketService
- TriageService
- CompanySnapshot
- quality_report.py
- masking_catalog.py
- SEInvalidReadRequestException
- models/audit/exceptions/__init__.py
- CopyMcpServer
- copies_config.py
- Triage
- models/quality/exceptions/__init__.py
- budget_services.py
- file
- SEInvalidBudgetStatusException
- BudgetsConfig
- advisories/exceptions/__init__.py
- triage_targets/exceptions/__init__.py
- HealthService
- AgentRight
- app_factory.py
- AuditQuery
- PageFilter
- copy_repository.py
- KindQuality
- reads/exceptions/__init__.py
- SEInvalidReadIssueException
- StoreConfig
- ConfigurationRepository
- service/exceptions/__init__.py
- Reach
- CopiesRouter
- CompanyProfile
- codes
- CopyRead
- kind_cost.py
- SEGithubIssueDraftInvalidLabels
- MaskingRules
- SEInvalidListPageException
- SEInvalidUserFeatureItemException
- agent_rights_service.py
- LogService
- AuditPage
- kpi_figure.py
- runs/exceptions/__init__.py
- problem_handler.py
- agent_rights_router.py
- devops_config.py
- models/intake/exceptions/__init__.py
- screenshots/exceptions/__init__.py
- EntityOperations
- SEInvalidRefreshRequestException
- intake_receipt.py
- SEInvalidIntakeRecordException
- SEInvalidTriageSummaryException
- SEInvalidTriageCreationException
- agent_run_repository.py
- operation_problem_handler.py
- SEInvalidSanitiserCatalogException
- run_cost.py
- TriageTarget
- TriageTargetsConfig
- models/costs/exceptions/__init__.py
- RequestCosts
- RightChange
- RunCost
- KpiFigure
- ._all
- ._load
- AsyncRunnable
- Runnable
- SEInvalidGithubInstallationTokenException
- SEInvalidAgentRightException
- rights/exceptions/__init__.py
- AgentRead
- AppFactory
- request_costs_page.py
- RequestCostsPage
- github/exceptions/__init__.py
- MaskRegion
- SEInvalidSecurityTermCatalogException
- SEAgentRunInvalidEndedAt
- SEInvalidCopySummaryException
- mcp_server_entry.py
- McpServerEntry
- user_feature.py
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- storage/request/exceptions/__init__.py
- QualityConfig
- SEInvalidUserTicketException
- cost_service.py
- JsonLinesRepository
- triage_targets
- AgentWrite
- TriageTimeLeft
- github
- intake
- api/exceptions/__init__.py
- app.yaml
- copies
- default
- SEOperationNotSupportedError
- SELoggingConfigInvalidError
- SEQualityInvalidPeriodError
- SETriageTransitionError
- SEAgentRightRecordUnreadableError
- SEBudgetRecordUnreadableError
- SEConfigFileUnreadableError
- budgets
- high
- low
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 76 edges
2. `RequestService` - 67 edges
3. `AgentRun` - 64 edges
4. `UserTicketService` - 54 edges
5. `AuditEntry` - 48 edges
6. `ListPage` - 42 edges
7. `UserFeatureService` - 42 edges
8. `UserTicketRepository` - 41 edges
9. `AgentRunService` - 38 edges
10. `IntakeRecord` - 37 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/app_lifespan.py
- `AppFactory` --uses--> `OperationProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/operation_problem_handler.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/mcp/copy_mcp_server.py
- `AppFactory` --uses--> `BudgetsRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/budgets/budgets_router.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/copies/copies_router.py

## Import Cycles
- None detected.

## Communities (253 total, 158 thin omitted)

### Community 0 - "RequestService"
Cohesion: 0.04
Nodes (10): get_request_service(), get_request(), list_requests(), submit(), IntakeSubmission, MaskedScreenshot, RequestFilter, RequestItem (+2 more)

### Community 1 - "typing"
Cohesion: 0.08
Nodes (12): BaseService, IntakeRoute, FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem (+4 more)

### Community 2 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 3 - "NoPayload"
Cohesion: 0.04
Nodes (3): NoPayload, GithubAdvisory, ConfigurationService

### Community 4 - "AuditEntry"
Cohesion: 0.07
Nodes (11): AuditEntry, ActorRole, AuditDecision, AuditKind, ReadTarget, WriteKind, ReadRequest, AgentRunService (+3 more)

### Community 5 - "CopyRepository"
Cohesion: 0.05
Nodes (10): RunnableFactory, CopiesConfig, MaskingCatalog, CopyReadService, CopyRefreshJob, CopyServices, HealthDataGuard, CopyRefreshJobFactory (+2 more)

### Community 6 - "dependencies.py"
Cohesion: 0.06
Nodes (17): get_agent_rights_service(), get_audit_service(), get_budget_service(), get_health_service(), get_ticket_draft_service(), get_user_ticket_service(), get_draft(), get_user_ticket() (+9 more)

### Community 7 - "user_ticket_repository.py"
Cohesion: 0.05
Nodes (12): BaseRepository, GithubAppConfig, GithubAdvisoryDraft, GithubInstallationToken, SEGithubNotAnsweringError, SEGithubRefusedError, SEJsonLinesFileError, SEJsonLinesFileUnreadableError (+4 more)

### Community 8 - "budget_service.py"
Cohesion: 0.08
Nodes (8): BudgetsRouter, BudgetNotice, BudgetStatus, AdmissionDecision, BudgetNoticeKind, BudgetState, BudgetService, BudgetNoticeRepository

### Community 9 - "logging"
Cohesion: 0.08
Nodes (10): CopySummary, CopyState, CopyTool, ReadOutcome, MaskedCopy, SECopyError, SECopyNotFoundError, SECopyReadRefusedError (+2 more)

### Community 10 - "UserTicketRepository"
Cohesion: 0.08
Nodes (3): GithubSubIssueLink, ReadIssue, UserTicketRepository

### Community 11 - "AgentRun"
Cohesion: 0.07
Nodes (5): EvaluationCase, AgentRun, EvaluationSetBuilder, KpiCalculator, QualityService

### Community 12 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 13 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 14 - "models/budgets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException (+5 more)

### Community 15 - "agent_run.py"
Cohesion: 0.08
Nodes (21): WorkKind, SEAgentRunInvalidApprovedFirstTime, SEAgentRunInvalidCandidatesRejected, SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidFirstCandidatePassed, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens (+13 more)

### Community 16 - "SEInvalidAuditEntryException"
Cohesion: 0.07
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 17 - "tickets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 19 - "models/copies/exceptions/__init__.py"
Cohesion: 0.08
Nodes (19): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+11 more)

### Community 20 - "IntakeRecord"
Cohesion: 0.06
Nodes (4): IntakeConfig, IntakeRecord, IntakeRecordQuery, RequestRepository

### Community 21 - "items/exceptions/__init__.py"
Cohesion: 0.08
Nodes (18): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+10 more)

### Community 22 - "UserFeatureService"
Cohesion: 0.07
Nodes (5): get_user_feature_service(), list_user_features(), GithubIssueQuery, IssueFilter, UserFeatureService

### Community 23 - "agent_run_router.py"
Cohesion: 0.09
Nodes (9): get_agent_run_service(), get_logger(), authorise_read(), get_run(), list_runs(), record_run(), RunProblemBuilder, SEAgentRunDuplicateError (+1 more)

### Community 25 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 26 - "AdmissionService"
Cohesion: 0.07
Nodes (8): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind, RunAdmission, AdmissionService

### Community 27 - "UserTicketService"
Cohesion: 0.07
Nodes (3): UserTicketItem, UserTicketDetail, UserTicketService

### Community 28 - "TriageService"
Cohesion: 0.10
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 29 - "CompanySnapshot"
Cohesion: 0.10
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 30 - "quality_report.py"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 31 - "masking_catalog.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 32 - "SEInvalidReadRequestException"
Cohesion: 0.08
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 33 - "models/audit/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset (+5 more)

### Community 35 - "copies_config.py"
Cohesion: 0.12
Nodes (7): SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 37 - "models/quality/exceptions/__init__.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 38 - "budget_services.py"
Cohesion: 0.09
Nodes (3): BudgetServices, CostService, AgentRunRepository

### Community 39 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 40 - "SEInvalidBudgetStatusException"
Cohesion: 0.10
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 41 - "BudgetsConfig"
Cohesion: 0.11
Nodes (7): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException, SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns

### Community 42 - "advisories/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 44 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 45 - "HealthService"
Cohesion: 0.11
Nodes (4): health(), ServiceHealthState, ServiceHealth, HealthService

### Community 47 - "app_factory.py"
Cohesion: 0.11
Nodes (3): RoleGuard, CostsRouter, QualityRouter

### Community 50 - "copy_repository.py"
Cohesion: 0.11
Nodes (3): SECompanySourceNotFoundError, SECopyStorageError, SECopyStorageUnreadableError

### Community 51 - "KindQuality"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 52 - "reads/exceptions/__init__.py"
Cohesion: 0.19
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 53 - "SEInvalidReadIssueException"
Cohesion: 0.12
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 54 - "StoreConfig"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 57 - "service/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, SEGithubError

### Community 59 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 61 - "CompanyProfile"
Cohesion: 0.13
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 63 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 65 - "kind_cost.py"
Cohesion: 0.14
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 66 - "SEGithubIssueDraftInvalidLabels"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 68 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 69 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 70 - "agent_rights_service.py"
Cohesion: 0.16
Nodes (3): AgentPermission, RightAction, AgentRightsService

### Community 74 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 75 - "runs/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException, SEAgentWriteInvalidKind, SEAgentWriteInvalidReference, SEInvalidAgentWriteException

### Community 76 - "problem_handler.py"
Cohesion: 0.17
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 77 - "agent_rights_router.py"
Cohesion: 0.14
Nodes (4): change_right(), list_rights(), SEAgentRightForbiddenError, SEAgentRightsError

### Community 78 - "devops_config.py"
Cohesion: 0.17
Nodes (4): DevopsConfig, SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 79 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 80 - "screenshots/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 82 - "SEInvalidRefreshRequestException"
Cohesion: 0.16
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 83 - "intake_receipt.py"
Cohesion: 0.16
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 84 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 85 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 87 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 88 - "agent_run_repository.py"
Cohesion: 0.16
Nodes (3): SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 89 - "operation_problem_handler.py"
Cohesion: 0.17
Nodes (5): OperationProblemHandler, ProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError

### Community 90 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 91 - "run_cost.py"
Cohesion: 0.20
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 95 - "models/costs/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 106 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.19
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 107 - "SEInvalidAgentRightException"
Cohesion: 0.20
Nodes (6): SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException

### Community 108 - "rights/exceptions/__init__.py"
Cohesion: 0.30
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 111 - "request_costs_page.py"
Cohesion: 0.24
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 113 - "github/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException

### Community 115 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 116 - "SEAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEAgentRunInvalidEndedAt, SEAgentRunInvalidReleasedAt, SEAgentRunInvalidSpecChecksPassed, SEAgentRunInvalidUserTicketAt

### Community 117 - "SEInvalidCopySummaryException"
Cohesion: 0.23
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 118 - "mcp_server_entry.py"
Cohesion: 0.24
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 121 - "user_feature.py"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 125 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 128 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 131 - "cost_service.py"
Cohesion: 0.36
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 134 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 139 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 140 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 142 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 143 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 144 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 154 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 155 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 156 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **158 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `RequestService`, `typing`, `AuditEntry`, `CopyRepository`, `dependencies.py`, `user_ticket_repository.py`, `budget_service.py`, `models/budgets/exceptions/__init__.py`, `UserFeatureService`, `RequestBudget`, `UserTicketService`, `TriageService`, `Triage`, `budget_services.py`, `HealthService`, `AgentRight`, `copy_repository.py`, `ConfigurationRepository`, `agent_rights_service.py`, `LogService`, `agent_run_repository.py`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.03881578947368421 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `typing`, `NoPayload`, `dependencies.py`, `user_ticket_repository.py`, `UserTicketRepository`, `AppFactory`, `app_factory.py`, `IntakeRecord`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.08034061458718993 - nodes in this community are weakly interconnected._
- **Why does `AgentRun` connect `AgentRun` to `NoPayload`, `AuditEntry`, `cost_service.py`, `budget_services.py`, `AgentWrite`, `AgentRead`, `agent_run.py`, `field_validator`, `SEAgentRunInvalidEndedAt`, `agent_run_router.py`, `agent_run_repository.py`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._