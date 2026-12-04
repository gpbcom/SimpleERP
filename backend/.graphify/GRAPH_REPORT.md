# Graph Report - backend

## Corpus Check
- 780 files · ~138,272 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6215 nodes · 12820 edges · 455 communities (163 shown, 292 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 734 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- DevOpsAgentRepository
- RequestService
- Triage
- BudgetStatus
- logging
- StandInServer
- read/exceptions/__init__.py
- NoPayload
- UserTicketService
- pydantic
- BudgetService
- TriageTarget
- EvaluationCase
- DevOpsAgentRun
- MaskedCopy
- PageFilter
- devops_agent_run.py
- request_item.py
- CopyService
- OutboxRelay
- RefusalReason
- RecordRef
- intake_submission.py
- DevOpsAgentService
- CopyRead
- UserTicketRepository
- vulnerability_case.py
- company_context_middleware.py
- CopyRefreshJob
- audit_entry.py
- CompanyContextService
- DevOpsAgentRight
- GithubAppConfig
- copy_mcp_server.py
- pathlib
- intake_record/exceptions/__init__.py
- UserFeatureService
- user_ticket_detail.py
- ContractService
- postgres/exceptions/__init__.py
- CostService
- IntakeRecord
- audit_query.py
- masking_catalog.py
- KpiFigure
- event_envelope.py
- Runnable
- right_change.py
- IntakeConfig
- McpServerEntry
- company_snapshot.py
- quality_report.py
- BaseService
- AsyncRunnable
- PaidCall
- VulnerabilityRepository
- Money
- audit_page.py
- service/configuration/configuration.py
- CopiesConfig
- RecordId
- contract_change.py
- stand_in/exceptions/__init__.py
- schema/problem/exceptions/__init__.py
- TriageState
- github_issue/exceptions/__init__.py
- HealthStatus
- file
- BudgetRepository
- rule_version.py
- request_costs.py
- StoreConfig
- ContextConfig
- FrozenErpModel
- run_cost.py
- synthetic/exceptions/__init__.py
- typing
- ErrorCatalog
- request_status.py
- copy_summary.py
- StandInHandler
- codes
- ListPage
- github_advisory/exceptions/__init__.py
- kind_quality.py
- request_costs_page.py
- user_ticket_item.py
- StandInRoute
- SyntheticCatalog
- codes
- ServiceHealth
- CountryPack
- devops_agent_read.py
- request_budget.py
- re
- user_tickets.py
- company_profile.py
- reach.py
- error_code_entry.py
- Masker
- CursorPage
- kind_cost.py
- ticket_draft.py
- service/contract/contract.py
- CopiesRouter
- devops_config.py
- LogService
- SECopyStorageUnreadableError
- country/country_pack.py
- BudgetsConfig
- error_catalog.py
- records/user_feature/user_feature.py
- records/user_ticket/user_ticket.py
- triage_creation.py
- triage_summary.py
- SEInvalidUserFeatureItemException
- MeteringServerRepository
- codes
- RightsDecision
- PostgresServerConfig
- OutboxStore
- service/request/exceptions/__init__.py
- LogContext
- YamlCatalog
- errors/configuration/__init__.py
- money.py
- JsonLinesRepository
- country_rule.py
- sanitiser_catalog.py
- budget_notice.py
- synthetic_company.py
- RequestBudget
- devops_agent_write.py
- github_installation_token/exceptions/__init__.py
- refresh/exceptions/__init__.py
- intake_receipt.py
- CompanyContextMiddleware
- BaseService
- BaseRepository
- settlement.py
- ProblemDetails
- ConfigSection
- platform_config.py
- UserContext
- PostgresConnection
- EnvironmentOverrides
- storage/devops_agent/devops_agent.py
- SEInvalidModelException
- ProblemHandler
- AppConfigLoader
- PostgresBinaries
- operation_problem_handler.py
- ProblemHandler
- GithubAdvisory
- usage_event.py
- SEError
- SEConfigurationInvalidError
- GithubSubIssueLink
- mask_region.py
- service/devops_agent/exceptions/__init__.py
- storage/budget/exceptions/__init__.py
- MaskRegion
- SEMaskedScreenshotInvalidPngBase64
- SEReservationInvalidReservationId
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- exceptions/errors/__init__.py
- SyntheticUser
- utc_timestamp.py
- SEAccessError
- erp_models/exceptions/__init__.py
- triage_targets
- log.py
- file
- file
- json
- SEProblemUnknownCodeError
- entries
- file
- file
- json
- github
- intake
- devops/conf/app.yaml
- copies
- default
- SEAuditRecordUnreadableError
- SEOutboxError
- log_colors
- log_colors
- SEOpenApiDocumentError
- console
- console
- console
- console
- synthetic.yaml
- budgets
- high
- low
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 87 edges
2. `NoPayload` - 81 edges
3. `UserTicketService` - 60 edges
4. `FrozenErpModel` - 59 edges
5. `SEInvalidModelException` - 59 edges
6. `DevOpsAgentRun` - 57 edges
7. `DevOpsAgentService` - 46 edges
8. `AuditEntry` - 44 edges
9. `BudgetService` - 42 edges
10. `UserFeatureService` - 42 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `DevOpsConfig`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → models/src/erp_models/configuration/devops_config/devops_config.py
- `CopyMcpServer` --uses--> `CopyTool`  [INFERRED]
  devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py → models/src/erp_models/records/copy_read/enums.py
- `ReadProblemHandler` --uses--> `SEInvalidPageFilterException`  [INFERRED]
  devops/src/erp_devops/api/exception_handlers/read_problem_handler.py → models/src/erp_models/paging/page_filter/exceptions/page_filter_exceptions.py
- `list_audit()` --uses--> `AuditQuery`  [INFERRED]
  devops/src/erp_devops/api/v1/audit/audit_router.py → models/src/erp_models/schema/requests/audit_query/audit_query.py
- `BudgetsRouter` --uses--> `ActorRole`  [INFERRED]
  devops/src/erp_devops/api/v1/budget/budgets_router.py → models/src/erp_models/records/audit_entry/enums.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (455 total, 292 thin omitted)

### Community 0 - "DevOpsAgentRepository"
Cohesion: 0.03
Nodes (7): EvaluationSetBuilder, KpiCalculator, QualityService, DevOpsAgentRepository, SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 1 - "RequestService"
Cohesion: 0.04
Nodes (8): RequestService, GithubIssueDraft, MaskedScreenshot, RequestKind, RequestState, IntakeRoute, IntakeSubmission, RequestItem

### Community 2 - "Triage"
Cohesion: 0.05
Nodes (18): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+10 more)

### Community 3 - "BudgetStatus"
Cohesion: 0.05
Nodes (17): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+9 more)

### Community 4 - "logging"
Cohesion: 0.05
Nodes (9): AppFactory, AppLifespan, CopyMcpServer, RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, ResourceRouter (+1 more)

### Community 5 - "StandInServer"
Cohesion: 0.04
Nodes (7): HelperFactory, PostgresTestServerFactory, StandInServerFactory, LogCapture, TestingPlugin, PostgresTestServer, StandInServer

### Community 6 - "read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+7 more)

### Community 7 - "NoPayload"
Cohesion: 0.06
Nodes (8): AuditService, AuditingService, AuditRepository, NoPayload, AuditEntry, ActorRole, AuditDecision, AuditKind

### Community 8 - "UserTicketService"
Cohesion: 0.05
Nodes (11): UserTicketService, UserFeatureLabel, UserLabel, UserTicketLabel, IntakeRecordQuery, FeatureState, ReadView, TicketState (+3 more)

### Community 9 - "pydantic"
Cohesion: 0.08
Nodes (11): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, SEGithubError, SEGithubNotAnsweringError (+3 more)

### Community 10 - "BudgetService"
Cohesion: 0.05
Nodes (13): get_audit_service(), get_budget_service(), get_devops_agent_service(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service(), record_run() (+5 more)

### Community 11 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 12 - "EvaluationCase"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 14 - "MaskedCopy"
Cohesion: 0.07
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 15 - "PageFilter"
Cohesion: 0.07
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 16 - "devops_agent_run.py"
Cohesion: 0.08
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 17 - "request_item.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 18 - "CopyService"
Cohesion: 0.07
Nodes (8): CopyService, CopyRefreshJobFactory, HealthDataGuard, CompanySourceRepository, SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, CopyRepository

### Community 19 - "OutboxRelay"
Cohesion: 0.05
Nodes (6): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 20 - "RefusalReason"
Cohesion: 0.08
Nodes (14): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+6 more)

### Community 21 - "RecordRef"
Cohesion: 0.07
Nodes (9): PolicyEffect, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef, RightsGuard, Policy (+1 more)

### Community 22 - "intake_submission.py"
Cohesion: 0.07
Nodes (11): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples (+3 more)

### Community 23 - "DevOpsAgentService"
Cohesion: 0.07
Nodes (9): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), DevOpsAgentService, ReadTarget, WorkKind (+1 more)

### Community 24 - "CopyRead"
Cohesion: 0.07
Nodes (9): CopyRead, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason (+1 more)

### Community 26 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 27 - "company_context_middleware.py"
Cohesion: 0.07
Nodes (5): Problem, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler

### Community 28 - "CopyRefreshJob"
Cohesion: 0.07
Nodes (9): OperationProblemHandler, RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, CopyRefreshJob (+1 more)

### Community 29 - "audit_entry.py"
Cohesion: 0.08
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 30 - "CompanyContextService"
Cohesion: 0.07
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 31 - "DevOpsAgentRight"
Cohesion: 0.08
Nodes (7): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 32 - "GithubAppConfig"
Cohesion: 0.09
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 34 - "pathlib"
Cohesion: 0.07
Nodes (8): AppFactory, get_contract_service(), get_health_service(), get_logger(), get_problem_service(), HealthService, ProblemService, LoggingSetup

### Community 35 - "intake_record/exceptions/__init__.py"
Cohesion: 0.07
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 37 - "UserFeatureService"
Cohesion: 0.07
Nodes (4): UserFeatureService, GithubIssueQuery, IssueFilter, UserFeatureItem

### Community 38 - "user_ticket_detail.py"
Cohesion: 0.09
Nodes (9): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+1 more)

### Community 39 - "ContractService"
Cohesion: 0.10
Nodes (3): ContractChange, ContractReport, ContractService

### Community 40 - "postgres/exceptions/__init__.py"
Cohesion: 0.09
Nodes (14): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+6 more)

### Community 41 - "CostService"
Cohesion: 0.08
Nodes (6): CostService, SECostError, SECostRequestUnknownError, SECostRunUnknownError, RunCost, RequestCosts

### Community 42 - "IntakeRecord"
Cohesion: 0.07
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, RequestRepository, IntakeRecord

### Community 43 - "audit_query.py"
Cohesion: 0.10
Nodes (9): AuditQuery, SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil (+1 more)

### Community 44 - "masking_catalog.py"
Cohesion: 0.08
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 45 - "KpiFigure"
Cohesion: 0.09
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 46 - "event_envelope.py"
Cohesion: 0.10
Nodes (10): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, CompanyId (+2 more)

### Community 47 - "Runnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 48 - "right_change.py"
Cohesion: 0.09
Nodes (8): AgentPermission, RightAction, SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository, RightChange

### Community 49 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 50 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 51 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 52 - "quality_report.py"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 53 - "BaseService"
Cohesion: 0.07
Nodes (3): BaseService, BaseRepository, EntityOperations

### Community 54 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 55 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 57 - "Money"
Cohesion: 0.08
Nodes (5): UsageEvent, Money, UtcTimestamp, MeteringClient, UsageEventWriter

### Community 58 - "audit_page.py"
Cohesion: 0.10
Nodes (7): list_audit(), AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 59 - "service/configuration/configuration.py"
Cohesion: 0.08
Nodes (4): ConfigurationService, ConfigurationRepository, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 60 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 61 - "RecordId"
Cohesion: 0.09
Nodes (9): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey, SEInvalidRecordIdException, SERecordIdInvalidValue (+1 more)

### Community 62 - "contract_change.py"
Cohesion: 0.09
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 63 - "stand_in/exceptions/__init__.py"
Cohesion: 0.11
Nodes (13): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod (+5 more)

### Community 64 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 65 - "TriageState"
Cohesion: 0.08
Nodes (3): Severity, TriageStage, TriageState

### Community 66 - "github_issue/exceptions/__init__.py"
Cohesion: 0.09
Nodes (6): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 67 - "HealthStatus"
Cohesion: 0.08
Nodes (5): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, get_health()

### Community 68 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 69 - "BudgetRepository"
Cohesion: 0.11
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 70 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 71 - "request_costs.py"
Cohesion: 0.12
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 73 - "StoreConfig"
Cohesion: 0.12
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 74 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 75 - "FrozenErpModel"
Cohesion: 0.11
Nodes (7): FrozenErpModel, CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 76 - "run_cost.py"
Cohesion: 0.13
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 77 - "synthetic/exceptions/__init__.py"
Cohesion: 0.15
Nodes (12): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticUserException (+4 more)

### Community 78 - "typing"
Cohesion: 0.11
Nodes (3): HttpMethod, JsonLinesFormatter, StandInHttpServer

### Community 80 - "request_status.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, RequestStatus

### Community 81 - "copy_summary.py"
Cohesion: 0.13
Nodes (6): CopySummary, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 83 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 84 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 85 - "github_advisory/exceptions/__init__.py"
Cohesion: 0.12
Nodes (7): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisoryDraft

### Community 86 - "kind_quality.py"
Cohesion: 0.14
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 87 - "request_costs_page.py"
Cohesion: 0.14
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 88 - "user_ticket_item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 89 - "StandInRoute"
Cohesion: 0.11
Nodes (6): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath, StandInRoute

### Community 91 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 92 - "ServiceHealth"
Cohesion: 0.10
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 93 - "CountryPack"
Cohesion: 0.12
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 94 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 95 - "request_budget.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 96 - "re"
Cohesion: 0.11
Nodes (3): CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 97 - "user_tickets.py"
Cohesion: 0.12
Nodes (6): get_user_ticket_service(), health(), get_draft(), get_user_ticket(), list_user_tickets(), SEReadNotFoundError

### Community 98 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 99 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 100 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 102 - "CursorPage"
Cohesion: 0.12
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 103 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 104 - "ticket_draft.py"
Cohesion: 0.15
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 107 - "devops_config.py"
Cohesion: 0.14
Nodes (4): DevOpsConfig, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEInvalidDevOpsConfigException

### Community 109 - "SECopyStorageUnreadableError"
Cohesion: 0.12
Nodes (4): SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 110 - "country/country_pack.py"
Cohesion: 0.14
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 111 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 112 - "error_catalog.py"
Cohesion: 0.15
Nodes (6): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEProblemCatalogError, SEProblemCatalogUnreadableError

### Community 113 - "records/user_feature/user_feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 114 - "records/user_ticket/user_ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 115 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 116 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 117 - "SEInvalidUserFeatureItemException"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 119 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 120 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 123 - "service/request/exceptions/__init__.py"
Cohesion: 0.15
Nodes (7): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError

### Community 125 - "YamlCatalog"
Cohesion: 0.15
Nodes (5): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, YamlCatalog

### Community 126 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 127 - "money.py"
Cohesion: 0.16
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 128 - "JsonLinesRepository"
Cohesion: 0.17
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 129 - "country_rule.py"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 130 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 131 - "budget_notice.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 132 - "synthetic_company.py"
Cohesion: 0.16
Nodes (5): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector, SyntheticCompany

### Community 134 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 135 - "github_installation_token/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 136 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 137 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 141 - "settlement.py"
Cohesion: 0.20
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 144 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 145 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 146 - "UserContext"
Cohesion: 0.21
Nodes (4): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 150 - "storage/devops_agent/devops_agent.py"
Cohesion: 0.22
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 151 - "SEInvalidModelException"
Cohesion: 0.19
Nodes (4): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidModelException

### Community 155 - "operation_problem_handler.py"
Cohesion: 0.21
Nodes (4): SEBudgetError, SEBudgetRequestUnknownError, SEQualityError, SEQualityInvalidPeriodError

### Community 158 - "usage_event.py"
Cohesion: 0.29
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 159 - "SEError"
Cohesion: 0.19
Nodes (5): SEError, SEException, SEOperationNotSupportedError, SESyntheticDataError, SESyntheticSectorUnknownError

### Community 161 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 162 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 164 - "service/devops_agent/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError

### Community 165 - "storage/budget/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 168 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 171 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 172 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 174 - "exceptions/errors/__init__.py"
Cohesion: 0.30
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 177 - "SEAccessError"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 180 - "erp_models/exceptions/__init__.py"
Cohesion: 0.36
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 182 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 184 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 185 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 186 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 188 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 190 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 191 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 192 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 193 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 194 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 196 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 197 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 198 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 200 - "SEOutboxError"
Cohesion: 0.38
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 201 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 202 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 204 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 205 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 206 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 207 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 208 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 209 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 210 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 211 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **292 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `DevOpsAgentRepository`, `RequestService`, `logging`, `RequestBudget`, `UserTicketService`, `BudgetService`, `MaskedCopy`, `ProblemDetails`, `CopyService`, `DevOpsAgentService`, `GithubAdvisory`, `copy_mcp_server.py`, `pathlib`, `._unsupported`, `UserFeatureService`, `user_ticket_detail.py`, `ContractService`, `CostService`, `VulnerabilityRepository`, `service/configuration/configuration.py`, `HealthStatus`, `BudgetRepository`, `FrozenErpModel`, `ErrorCatalog`, `ServiceHealth`, `CursorPage`, `service/contract/contract.py`, `devops_config.py`, `LogService`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Should `DevOpsAgentRepository` be split into smaller, more focused modules?**
  _Cohesion score 0.029283916723861818 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `country_rule.py`, `synthetic_company.py`, `NoPayload`, `settlement.py`, `ProblemDetails`, `UserContext`, `RefusalReason`, `RecordRef`, `company_context_middleware.py`, `usage_event.py`, `CompanyContextService`, `ContractService`, `SEReservationInvalidReservationId`, `event_envelope.py`, `SyntheticUser`, `utc_timestamp.py`, `PaidCall`, `Money`, `RecordId`, `contract_change.py`, `schema/problem/exceptions/__init__.py`, `HealthStatus`, `rule_version.py`, `ContextConfig`, `synthetic/exceptions/__init__.py`, `CountryPack`, `error_code_entry.py`, `CursorPage`, `country/country_pack.py`, `RightsDecision`, `YamlCatalog`, `money.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `NoPayload` (e.g. with `AuditService` and `BudgetService`) actually correct?**
  _`NoPayload` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.03970741901776385 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `sanitiser_catalog.py`, `Triage`, `logging`, `NoPayload`, `UserTicketService`, `pydantic`, `BudgetService`, `TriageTarget`, `PageFilter`, `UserTicketRepository`, `GithubAppConfig`, `GithubSubIssueLink`, `._unsupported`, `IntakeRecord`, `IntakeConfig`, `BaseService`, `VulnerabilityRepository`, `TriageState`, `ListPage`, `github_advisory/exceptions/__init__.py`, `reach.py`, `triage_creation.py`, `YamlCatalog`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._