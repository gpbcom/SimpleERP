# Graph Report - devops

## Corpus Check
- 482 files · ~98,168 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4198 nodes · 9578 edges · 291 communities (100 shown, 191 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 749 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- copy_refresh_job.py
- models/audit/exceptions/__init__.py
- RequestService
- typing
- app_factory.py
- BugOrFeatureRequest
- RequestItem
- DevopsAgentRun
- DevopsAgentRight
- page_filter_exceptions.py
- AuditEntry
- DevopsAgentRead
- MaskedCopy
- service/request/request.py
- vulnerability_case.py
- devops_agent_runs/devops_agent_run.py
- UserTicketRepository
- IntakeRecord
- RequestBudget
- BudgetService
- devops_agent_rights_router.py
- copies/exceptions/__init__.py
- VulnerabilityRepository
- EvaluationCase
- CopyRead
- ticket_draft/ticket_draft.py
- sanitiser_catalog.py
- run_problem_handler.py
- QualityReport
- UserTicketDetail
- TriageService
- models/triage/exceptions/__init__.py
- ReadRequest
- KpiFigure
- CompanySnapshot
- GithubAppConfig
- ListPage
- costs_router.py
- AsyncRunnable
- UserTicketService
- budgets/exceptions/__init__.py
- masking/exceptions/__init__.py
- dependencies.py
- RightChange
- advisories/exceptions/__init__.py
- TriageSummary
- UserFeatureService
- RequestCosts
- UserFeatureItem
- AuditPage
- models/quality/exceptions/__init__.py
- RunCost
- TriageTarget
- Triage
- DevopsAgentRunRepository
- DevopsAgentRunService
- BudgetNotice
- BudgetStatus
- RunAdmission
- file
- KindQuality
- MaskRegion
- reads/exceptions/__init__.py
- RequestCostsPage
- TriageTargetsConfig
- UserTicketItem
- ConfigurationRepository
- BudgetsConfig
- GithubIssueDraft
- storage/user_ticket/user_ticket.py
- Reach
- SECompanySourceUnreadableError
- KindCost
- DevopsConfig
- IntakeConfig
- UserFeature
- codes
- SEInvalidStoreConfigException
- devops_agent_run_router.py
- user_tickets.py
- CopiesConfig
- EntityOperations
- get_logger
- company_profile.py
- SELoggingConfigInvalidError
- SEInvalidRefreshRequestException
- SEInvalidIntakeRecordException
- QualityConfig
- SEInvalidTriageCreationException
- requests.py
- ProblemHandler
- SECopyStorageUnreadableError
- operation_problem_handler.py
- models/intake/exceptions/__init__.py
- McpConfig
- problem_handler.py
- api/exceptions/__init__.py
- SEInvalidGithubInstallationTokenException
- models/github/exceptions/__init__.py
- SEJsonLinesFileUnreadableError
- SEInvalidCopySummaryException
- SEInvalidIntakeSubmissionException
- SEInvalidUserTicketException
- cost.py
- McpServerEntry
- SEServiceHealthInvalidStatus
- UserTicket
- SECopyReadUnreadableError
- triage_targets
- TriageTimeLeft
- SEIntakeRefusedError
- github
- intake
- app.yaml
- copies
- default
- SEDevopsAgentRunInvalidEndedAt
- GithubSubIssueLink
- SEBudgetRequestUnknownError
- SEScreenshotUnreadableError
- SETriageTransitionError
- SEBudgetNoticeRecordUnreadableError
- SERequestBudgetRecordUnreadableError
- budgets
- high
- low
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 106 edges
2. `DevopsAgentRun` - 86 edges
3. `RequestService` - 75 edges
4. `UserTicketService` - 63 edges
5. `ListPage` - 55 edges
6. `UserFeatureService` - 50 edges
7. `AuditEntry` - 48 edges
8. `UserTicketRepository` - 44 edges
9. `BudgetService` - 41 edges
10. `DevopsAgentRunService` - 40 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `RunProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/run_problem_handler.py
- `AppFactory` --uses--> `BudgetsRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/budgets/budgets_router.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/copies/copy_router.py
- `AppFactory` --uses--> `CostsRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/costs/costs_router.py
- `AppFactory` --uses--> `QualityRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/quality/quality_router.py

## Import Cycles
- None detected.

## Communities (291 total, 191 thin omitted)

### Community 0 - "copy_refresh_job.py"
Cohesion: 0.05
Nodes (12): CompanyProfile, MaskingCatalog, MaskingRules, CopyServices, CopyReadService, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob (+4 more)

### Community 1 - "models/audit/exceptions/__init__.py"
Cohesion: 0.06
Nodes (19): AuditQuery, SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest (+11 more)

### Community 3 - "typing"
Cohesion: 0.13
Nodes (10): BaseRepository, AuditingService, ActorRole, AuditDecision, AuditKind, NoPayload, StoreConfig, AuditService (+2 more)

### Community 4 - "app_factory.py"
Cohesion: 0.05
Nodes (9): AppFactory, AppLifespan, CopyMcpServer, BaseService, ConfigurationService, SEDevopsConfigError, SEDevopsConfigInvalidError, LogService (+1 more)

### Community 5 - "BugOrFeatureRequest"
Cohesion: 0.06
Nodes (14): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, RequestKind, RequestState (+6 more)

### Community 6 - "RequestItem"
Cohesion: 0.08
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 8 - "DevopsAgentRight"
Cohesion: 0.06
Nodes (7): DevopsAgentRight, AgentPermission, RightAction, DevopsAgentRightsService, DevopsAgentRightRepository, SEDevopsAgentRightRecordUnreadableError, SEDevopsAgentRightStorageError

### Community 9 - "page_filter_exceptions.py"
Cohesion: 0.07
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 10 - "AuditEntry"
Cohesion: 0.05
Nodes (3): AuditEntry, SEAuditRecordUnreadableError, SEAuditStorageError

### Community 11 - "DevopsAgentRead"
Cohesion: 0.07
Nodes (12): DevopsAgentRead, SEDevopsAgentReadInvalidCustomerRef, SEDevopsAgentReadInvalidReference, SEDevopsAgentReadInvalidTarget, SEInvalidDevopsAgentReadException, ReadTarget, WorkKind, WriteKind (+4 more)

### Community 12 - "MaskedCopy"
Cohesion: 0.06
Nodes (6): CopiesRouter, CopySummary, CopyState, CopyTool, ReadOutcome, MaskedCopy

### Community 13 - "service/request/request.py"
Cohesion: 0.09
Nodes (11): ReadProblemHandler, IntakeRoute, MaskedScreenshot, ReadIssue, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError (+3 more)

### Community 14 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 15 - "devops_agent_runs/devops_agent_run.py"
Cohesion: 0.09
Nodes (23): SEDevopsAgentRunInvalidApprovedFirstTime, SEDevopsAgentRunInvalidCandidatesRejected, SEDevopsAgentRunInvalidCostUsd, SEDevopsAgentRunInvalidCustomerRef, SEDevopsAgentRunInvalidFirstCandidatePassed, SEDevopsAgentRunInvalidInputTokens, SEDevopsAgentRunInvalidOutputTokens, SEDevopsAgentRunInvalidReads (+15 more)

### Community 17 - "IntakeRecord"
Cohesion: 0.07
Nodes (7): IntakeRecord, IntakeRecordQuery, SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 18 - "RequestBudget"
Cohesion: 0.08
Nodes (7): BudgetsRouter, SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 19 - "BudgetService"
Cohesion: 0.09
Nodes (9): AdmissionDecision, BudgetNoticeKind, BudgetState, BudgetServices, BudgetService, CostService, RunAdmissionService, BudgetNoticeRepository (+1 more)

### Community 20 - "devops_agent_rights_router.py"
Cohesion: 0.08
Nodes (11): SEDevopsAgentRightInvalidChangedAt, SEDevopsAgentRightInvalidChangedBy, SEDevopsAgentRightInvalidGranted, SEDevopsAgentRightInvalidPermission, SEDevopsAgentRightInvalidRepository, SEInvalidDevopsAgentRightException, SEInvalidRightChangeException, SERightChangeInvalidAction (+3 more)

### Community 21 - "copies/exceptions/__init__.py"
Cohesion: 0.09
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 23 - "EvaluationCase"
Cohesion: 0.07
Nodes (4): EvaluationCase, EvaluationSetBuilder, KpiCalculator, QualityService

### Community 24 - "CopyRead"
Cohesion: 0.07
Nodes (9): CopyRead, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason (+1 more)

### Community 25 - "ticket_draft/ticket_draft.py"
Cohesion: 0.08
Nodes (9): UserFeatureLabel, UserLabel, UserTicketLabel, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter (+1 more)

### Community 26 - "sanitiser_catalog.py"
Cohesion: 0.08
Nodes (10): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable (+2 more)

### Community 27 - "run_problem_handler.py"
Cohesion: 0.07
Nodes (9): OperationProblemHandler, RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, SEDevopsAgentRunDuplicateError (+1 more)

### Community 28 - "QualityReport"
Cohesion: 0.08
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 29 - "UserTicketDetail"
Cohesion: 0.09
Nodes (9): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+1 more)

### Community 30 - "TriageService"
Cohesion: 0.09
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 31 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 32 - "ReadRequest"
Cohesion: 0.10
Nodes (9): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef (+1 more)

### Community 34 - "KpiFigure"
Cohesion: 0.10
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 35 - "CompanySnapshot"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 36 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 37 - "ListPage"
Cohesion: 0.09
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 38 - "costs_router.py"
Cohesion: 0.07
Nodes (4): RoleGuard, CostsRouter, QualityRouter, ResourceRouter

### Community 39 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 41 - "budgets/exceptions/__init__.py"
Cohesion: 0.11
Nodes (15): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException (+7 more)

### Community 42 - "masking/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 43 - "dependencies.py"
Cohesion: 0.09
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 44 - "RightChange"
Cohesion: 0.08
Nodes (5): change_right(), list_rights(), RightChange, SEDevopsAgentRightForbiddenError, SEDevopsAgentRightsError

### Community 45 - "advisories/exceptions/__init__.py"
Cohesion: 0.09
Nodes (7): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisoryDraft

### Community 46 - "TriageSummary"
Cohesion: 0.11
Nodes (9): FeatureState, TicketState, TriageSeverity, TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState (+1 more)

### Community 47 - "UserFeatureService"
Cohesion: 0.09
Nodes (3): GithubIssueQuery, ReadView, UserFeatureService

### Community 48 - "RequestCosts"
Cohesion: 0.12
Nodes (7): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch, RequestCosts

### Community 49 - "UserFeatureItem"
Cohesion: 0.11
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 51 - "AuditPage"
Cohesion: 0.09
Nodes (7): list_audit(), AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 52 - "models/quality/exceptions/__init__.py"
Cohesion: 0.16
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 53 - "RunCost"
Cohesion: 0.13
Nodes (7): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind, RunCost

### Community 54 - "TriageTarget"
Cohesion: 0.13
Nodes (7): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget

### Community 56 - "DevopsAgentRunRepository"
Cohesion: 0.09
Nodes (4): DevopsAgentRunRepository, SEDevopsAgentRunAlreadyStoredError, SEDevopsAgentRunRecordUnreadableError, SEDevopsAgentRunStorageError

### Community 60 - "RunAdmission"
Cohesion: 0.14
Nodes (7): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind, RunAdmission

### Community 61 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 63 - "KindQuality"
Cohesion: 0.15
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 64 - "MaskRegion"
Cohesion: 0.15
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 65 - "reads/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 66 - "RequestCostsPage"
Cohesion: 0.15
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 67 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 68 - "UserTicketItem"
Cohesion: 0.15
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 69 - "ConfigurationRepository"
Cohesion: 0.10
Nodes (3): SEConfigFileUnreadableError, SEConfigStorageError, ConfigurationRepository

### Community 70 - "BudgetsConfig"
Cohesion: 0.14
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 71 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 72 - "storage/user_ticket/user_ticket.py"
Cohesion: 0.15
Nodes (6): GithubInstallationToken, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 74 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 75 - "SECompanySourceUnreadableError"
Cohesion: 0.10
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 76 - "KindCost"
Cohesion: 0.16
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 77 - "DevopsConfig"
Cohesion: 0.14
Nodes (4): DevopsConfig, SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 78 - "IntakeConfig"
Cohesion: 0.20
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 79 - "UserFeature"
Cohesion: 0.17
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 80 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 81 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 82 - "devops_agent_run_router.py"
Cohesion: 0.19
Nodes (5): get_agent_run_service(), authorise_read(), get_run(), list_runs(), record_run()

### Community 83 - "user_tickets.py"
Cohesion: 0.14
Nodes (5): get_ticket_draft_service(), get_draft(), get_user_ticket(), list_user_tickets(), IssueFilter

### Community 84 - "CopiesConfig"
Cohesion: 0.21
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 86 - "get_logger"
Cohesion: 0.13
Nodes (7): get_agent_rights_service(), get_audit_service(), get_budget_service(), get_logger(), get_user_feature_service(), get_user_ticket_service(), list_user_features()

### Community 87 - "company_profile.py"
Cohesion: 0.17
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 89 - "SEInvalidRefreshRequestException"
Cohesion: 0.18
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 90 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 91 - "QualityConfig"
Cohesion: 0.15
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 92 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 93 - "requests.py"
Cohesion: 0.18
Nodes (5): get_request_service(), get_request(), list_requests(), submit(), IntakeReceipt

### Community 100 - "operation_problem_handler.py"
Cohesion: 0.21
Nodes (4): SEOperationError, SEOperationNotSupportedError, SEQualityError, SEQualityInvalidPeriodError

### Community 101 - "models/intake/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException

### Community 102 - "McpConfig"
Cohesion: 0.19
Nodes (3): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig

### Community 104 - "api/exceptions/__init__.py"
Cohesion: 0.30
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 106 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.19
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 108 - "models/github/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException

### Community 109 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.22
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 110 - "SEInvalidCopySummaryException"
Cohesion: 0.23
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 111 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.23
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 113 - "SEInvalidUserTicketException"
Cohesion: 0.32
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 114 - "cost.py"
Cohesion: 0.31
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 121 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 123 - "SEIntakeRefusedError"
Cohesion: 0.36
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 124 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 125 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 127 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 128 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 129 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 139 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 140 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 141 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **191 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `typing` to `copy_refresh_job.py`, `RequestService`, `app_factory.py`, `DevopsAgentRight`, `AuditEntry`, `MaskedCopy`, `service/request/request.py`, `RequestBudget`, `BudgetService`, `VulnerabilityRepository`, `EvaluationCase`, `CopyRead`, `ticket_draft/ticket_draft.py`, `QualityReport`, `UserTicketDetail`, `TriageService`, `._unsupported`, `ListPage`, `UserTicketService`, `dependencies.py`, `UserFeatureService`, `UserFeatureItem`, `.get`, `Triage`, `.update`, `DevopsAgentRunService`, `DevopsAgentRunRepository`, `ConfigurationRepository`, `storage/user_ticket/user_ticket.py`, `SECompanySourceUnreadableError`, `DevopsConfig`, `SELoggingConfigInvalidError`, `cost.py`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `NoPayload` (e.g. with `AuditService` and `BudgetService`) actually correct?**
  _`NoPayload` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `copy_refresh_job.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05052631578947368 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `GithubSubIssueLink`, `app_factory.py`, `typing`, `RequestItem`, `BugOrFeatureRequest`, `SEScreenshotUnreadableError`, `page_filter_exceptions.py`, `service/request/request.py`, `UserTicketRepository`, `IntakeRecord`, `VulnerabilityRepository`, `.__init__`, `ticket_draft/ticket_draft.py`, `sanitiser_catalog.py`, `GithubAppConfig`, `ListPage`, `dependencies.py`, `advisories/exceptions/__init__.py`, `UserFeatureService`, `.update`, `GithubIssueDraft`, `storage/user_ticket/user_ticket.py`, `IntakeConfig`, `requests.py`, `SEIntakeRefusedError`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `DevopsAgentRun` (e.g. with `record_run()` and `DevopsAgentRead`) actually correct?**
  _`DevopsAgentRun` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `models/audit/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.058384547848990345 - nodes in this community are weakly interconnected._
- **Why does `DevopsAgentRun` connect `DevopsAgentRun` to `SEDevopsAgentRunInvalidEndedAt`, `typing`, `DevopsAgentRead`, `._build`, `devops_agent_runs/devops_agent_run.py`, `devops_agent_run_router.py`, `cost.py`, `BudgetService`, `EvaluationCase`, `DevopsAgentRunRepository`, `DevopsAgentRunService`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._