# Graph Report - devops

## Corpus Check
- 482 files · ~97,043 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4197 nodes · 9564 edges · 324 communities (98 shown, 226 thin omitted)
- Extraction: 92% EXTRACTED · 8% INFERRED · 0% AMBIGUOUS · INFERRED: 749 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- MaskedCopy
- AuditEntry
- typing
- AppFactory
- RequestService
- DevopsAgentRun
- RequestItem
- UserTicketRepository
- IntakeRecord
- devops_agent_runs/devops_agent_run.py
- user_feature/user_feature.py
- vulnerability_case.py
- service/request/request.py
- UserTicketService
- TriageService
- sanitiser_catalog.py
- IntakeConfig
- ReadRequest
- models/triage/exceptions/__init__.py
- UserTicketDetail
- GithubAppConfig
- AsyncRunnable
- QualityReport
- budget.py
- budgets/exceptions/__init__.py
- IssueFilter
- KpiFigure
- SEInvalidCopyReadException
- CopiesConfig
- EvaluationCase
- masking/exceptions/__init__.py
- RequestBudget
- RequestCosts
- RunCost
- TriageTarget
- service/user_ticket/user_ticket.py
- RunAdmission
- file
- BudgetStatus
- Triage
- ReadTarget
- reads/exceptions/__init__.py
- VulnerabilityRepository
- BugOrFeatureRequest
- copies/exceptions/__init__.py
- KindQuality
- MaskRegion
- RequestCostsPage
- TicketDraft
- TriageTargetsConfig
- UserTicketItem
- models/audit/exceptions/__init__.py
- BudgetsConfig
- DevopsAgentRead
- Reach
- KindCost
- run_problem_handler.py
- github_issue_draft.py
- TriageSummary
- SEInvalidUserFeatureItemException
- UserTicket
- codes
- DevopsConfig
- SEInvalidStoreConfigException
- problem_handler.py
- ProblemHandler
- company_profile.py
- company_snapshot.py
- DevopsAgentRight
- advisories/exceptions/__init__.py
- intake_record.py
- SEInvalidRefreshRequestException
- SERequestBudgetRecordUnreadableError
- McpServerEntry
- SEInvalidTriageCreationException
- enum
- record_run
- budget_status.py
- SEDevopsAgentRunAlreadyStoredError
- SEInvalidAuditQueryException
- devops_agent_rights/devops_agent_right.py
- RightChange
- operation_problem_handler.py
- GithubAdvisory
- models/github/exceptions/__init__.py
- models/intake/exceptions/__init__.py
- CopySummary
- api/exceptions/__init__.py
- requests/exceptions/__init__.py
- RequestStatus
- right_change.py
- audit_page.py
- SEInvalidMaskedScreenshotException
- SEJsonLinesFileUnreadableError
- get_user_ticket
- SEInvalidCopySummaryException
- SEInvalidIntakeSubmissionException
- RequestKind
- SEInvalidUserFeatureException
- SEDevopsConfigInvalidError
- change_right
- list_requests
- SEMcpConfigInvalidMcpServers
- SEQualityConfigInvalidMinRuns
- SEServiceHealthInvalidStatus
- UserFeature
- SECompanySourceUnreadableError
- SEGithubSubIssueLinkInvalidSubIssueId
- SEConfigFileUnreadableError
- triage_targets
- IntakeReceipt
- SECostRequestUnknownError
- SEDevopsAgentRunDuplicateError
- github
- intake
- app.yaml
- copies
- default
- SEOperationNotSupportedError
- SEDevopsAgentRightForbiddenError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEAuditRecordUnreadableError
- SEBudgetNoticeRecordUnreadableError
- SECopyReadUnreadableError
- SEDevopsAgentRightRecordUnreadableError
- list_user_features
- SEAuditQueryInvalidUntil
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
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/copies/copy_router.py
- `AppFactory` --uses--> `DevopsConfig`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/models/devops_configs/devops_config.py
- `AppFactory` --uses--> `BudgetServices`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/assemblies/budget_services.py
- `AppFactory` --uses--> `CopyServices`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/assemblies/copy_services.py

## Import Cycles
- None detected.

## Communities (324 total, 226 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.02
Nodes (13): NoPayload, QualityConfig, BudgetServices, BudgetService, ConfigurationService, CostService, EvaluationSetBuilder, KpiCalculator (+5 more)

### Community 1 - "MaskedCopy"
Cohesion: 0.03
Nodes (21): CopiesRouter, CompanyProfile, CompanySnapshot, CopyRead, CopyState, CopyTool, ReadOutcome, MaskedCopy (+13 more)

### Community 2 - "AuditEntry"
Cohesion: 0.03
Nodes (16): get_audit_service(), list_audit(), AuditingService, AuditEntry, AuditPage, AuditQuery, ActorRole, AuditDecision (+8 more)

### Community 3 - "typing"
Cohesion: 0.07
Nodes (18): get_agent_rights_service(), get_agent_run_service(), get_budget_service(), get_health_service(), get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service() (+10 more)

### Community 4 - "AppFactory"
Cohesion: 0.04
Nodes (8): AppFactory, AppLifespan, CopyMcpServer, RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, ResourceRouter

### Community 5 - "RequestService"
Cohesion: 0.05
Nodes (4): GithubAdvisoryDraft, GithubIssueDraft, IntakeSubmission, RequestService

### Community 7 - "RequestItem"
Cohesion: 0.08
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 8 - "UserTicketRepository"
Cohesion: 0.07
Nodes (3): GithubIssueQuery, ReadIssue, UserTicketRepository

### Community 9 - "IntakeRecord"
Cohesion: 0.06
Nodes (7): IntakeRecord, IntakeRecordQuery, SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 10 - "devops_agent_runs/devops_agent_run.py"
Cohesion: 0.09
Nodes (24): SEDevopsAgentRunInvalidApprovedFirstTime, SEDevopsAgentRunInvalidCandidatesRejected, SEDevopsAgentRunInvalidCostUsd, SEDevopsAgentRunInvalidCustomerRef, SEDevopsAgentRunInvalidEndedAt, SEDevopsAgentRunInvalidFirstCandidatePassed, SEDevopsAgentRunInvalidInputTokens, SEDevopsAgentRunInvalidOutputTokens (+16 more)

### Community 11 - "user_feature/user_feature.py"
Cohesion: 0.08
Nodes (9): ReadProblemHandler, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError (+1 more)

### Community 12 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 13 - "service/request/request.py"
Cohesion: 0.07
Nodes (9): GithubInstallationToken, GithubSubIssueLink, IntakeRoute, MaskedScreenshot, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError (+1 more)

### Community 15 - "TriageService"
Cohesion: 0.08
Nodes (6): Severity, TriageStage, TriageState, TriageCreation, TriageTimeLeft, TriageService

### Community 16 - "sanitiser_catalog.py"
Cohesion: 0.08
Nodes (10): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable (+2 more)

### Community 17 - "IntakeConfig"
Cohesion: 0.10
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 18 - "ReadRequest"
Cohesion: 0.10
Nodes (9): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef (+1 more)

### Community 19 - "models/triage/exceptions/__init__.py"
Cohesion: 0.09
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 20 - "UserTicketDetail"
Cohesion: 0.11
Nodes (9): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+1 more)

### Community 21 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 22 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 23 - "QualityReport"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 24 - "budget.py"
Cohesion: 0.11
Nodes (3): BudgetNotice, BudgetNoticeKind, BudgetNoticeRepository

### Community 25 - "budgets/exceptions/__init__.py"
Cohesion: 0.10
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 26 - "IssueFilter"
Cohesion: 0.12
Nodes (13): IssueFilter, SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView (+5 more)

### Community 27 - "KpiFigure"
Cohesion: 0.11
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 28 - "SEInvalidCopyReadException"
Cohesion: 0.08
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 29 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 30 - "EvaluationCase"
Cohesion: 0.16
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 31 - "masking/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 32 - "RequestBudget"
Cohesion: 0.12
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 33 - "RequestCosts"
Cohesion: 0.12
Nodes (7): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch, RequestCosts

### Community 34 - "RunCost"
Cohesion: 0.13
Nodes (7): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind, RunCost

### Community 35 - "TriageTarget"
Cohesion: 0.13
Nodes (7): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget

### Community 36 - "service/user_ticket/user_ticket.py"
Cohesion: 0.12
Nodes (9): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState (+1 more)

### Community 37 - "RunAdmission"
Cohesion: 0.14
Nodes (7): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind, RunAdmission

### Community 38 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 39 - "BudgetStatus"
Cohesion: 0.10
Nodes (3): BudgetStatus, AdmissionDecision, BudgetState

### Community 42 - "ReadTarget"
Cohesion: 0.12
Nodes (7): ReadTarget, WorkKind, WriteKind, DevopsAgentWrite, SEDevopsAgentWriteInvalidKind, SEDevopsAgentWriteInvalidReference, SEInvalidDevopsAgentWriteException

### Community 43 - "reads/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId (+3 more)

### Community 45 - "BugOrFeatureRequest"
Cohesion: 0.15
Nodes (6): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 46 - "copies/exceptions/__init__.py"
Cohesion: 0.19
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 47 - "KindQuality"
Cohesion: 0.15
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 48 - "MaskRegion"
Cohesion: 0.15
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 49 - "RequestCostsPage"
Cohesion: 0.15
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 50 - "TicketDraft"
Cohesion: 0.15
Nodes (6): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, TicketDraft

### Community 51 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 52 - "UserTicketItem"
Cohesion: 0.15
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 53 - "models/audit/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 54 - "BudgetsConfig"
Cohesion: 0.14
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 55 - "DevopsAgentRead"
Cohesion: 0.14
Nodes (5): DevopsAgentRead, SEDevopsAgentReadInvalidCustomerRef, SEDevopsAgentReadInvalidReference, SEDevopsAgentReadInvalidTarget, SEInvalidDevopsAgentReadException

### Community 57 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 59 - "KindCost"
Cohesion: 0.16
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 60 - "run_problem_handler.py"
Cohesion: 0.16
Nodes (7): OperationProblemHandler, RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 62 - "github_issue_draft.py"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 63 - "TriageSummary"
Cohesion: 0.17
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 64 - "SEInvalidUserFeatureItemException"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 65 - "UserTicket"
Cohesion: 0.17
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 67 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 68 - "DevopsConfig"
Cohesion: 0.15
Nodes (4): DevopsConfig, SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 70 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 72 - "problem_handler.py"
Cohesion: 0.16
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 74 - "company_profile.py"
Cohesion: 0.17
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 75 - "company_snapshot.py"
Cohesion: 0.21
Nodes (8): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException

### Community 77 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 78 - "intake_record.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 79 - "SEInvalidRefreshRequestException"
Cohesion: 0.18
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 83 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 84 - "enum"
Cohesion: 0.13
Nodes (3): health(), ServiceHealthState, ServiceHealth

### Community 85 - "record_run"
Cohesion: 0.21
Nodes (4): authorise_read(), get_run(), list_runs(), record_run()

### Community 87 - "budget_status.py"
Cohesion: 0.20
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 88 - "SEDevopsAgentRunAlreadyStoredError"
Cohesion: 0.16
Nodes (3): SEDevopsAgentRunAlreadyStoredError, SEDevopsAgentRunRecordUnreadableError, SEDevopsAgentRunStorageError

### Community 89 - "SEInvalidAuditQueryException"
Cohesion: 0.17
Nodes (7): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEInvalidAuditQueryException

### Community 91 - "devops_agent_rights/devops_agent_right.py"
Cohesion: 0.27
Nodes (6): SEDevopsAgentRightInvalidChangedAt, SEDevopsAgentRightInvalidChangedBy, SEDevopsAgentRightInvalidGranted, SEDevopsAgentRightInvalidPermission, SEDevopsAgentRightInvalidRepository, SEInvalidDevopsAgentRightException

### Community 94 - "operation_problem_handler.py"
Cohesion: 0.21
Nodes (4): SEBudgetError, SEBudgetRequestUnknownError, SEQualityError, SEQualityInvalidPeriodError

### Community 96 - "models/github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 97 - "models/intake/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException

### Community 99 - "api/exceptions/__init__.py"
Cohesion: 0.30
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 100 - "requests/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease

### Community 102 - "right_change.py"
Cohesion: 0.30
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 104 - "audit_page.py"
Cohesion: 0.24
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 106 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.22
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 107 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 108 - "SEInvalidCopySummaryException"
Cohesion: 0.23
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 109 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.23
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 113 - "SEInvalidUserFeatureException"
Cohesion: 0.32
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 116 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 121 - "SECompanySourceUnreadableError"
Cohesion: 0.29
Nodes (3): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError

### Community 129 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 131 - "SECostRequestUnknownError"
Cohesion: 0.36
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 133 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 134 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 136 - "app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 137 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 138 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 155 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 156 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 157 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **226 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `MaskedCopy`, `AuditEntry`, `typing`, `service/user_ticket/user_ticket.py`, `RequestService`, `RequestItem`, `user_feature/user_feature.py`, `VulnerabilityRepository`, `service/request/request.py`, `UserTicketService`, `TriageService`, `budget.py`, `GithubAdvisory`?**
  _High betweenness centrality (0.112) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `NoPayload` (e.g. with `AuditService` and `BudgetService`) actually correct?**
  _`NoPayload` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.021350931677018632 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `NoPayload`, `typing`, `AppFactory`, `service/user_ticket/user_ticket.py`, `RequestItem`, `problem_handler.py`, `IntakeRecord`, `UserTicketRepository`, `user_feature/user_feature.py`, `VulnerabilityRepository`, `service/request/request.py`, `RequestKind`, `sanitiser_catalog.py`, `IntakeConfig`, `list_requests`, `GithubAppConfig`, `IssueFilter`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 32 inferred relationships involving `DevopsAgentRun` (e.g. with `record_run()` and `DevopsAgentRead`) actually correct?**
  _`DevopsAgentRun` has 32 INFERRED edges - model-reasoned connections that need verification._
- **Should `MaskedCopy` be split into smaller, more focused modules?**
  _Cohesion score 0.025157232704402517 - nodes in this community are weakly interconnected._
- **Why does `RequestItem` connect `RequestItem` to `typing`, `RequestService`, `service/request/request.py`, `RequestKind`, `list_requests`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._