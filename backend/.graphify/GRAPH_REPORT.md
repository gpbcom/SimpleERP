# Graph Report - backend

## Corpus Check
- 890 files · ~167,920 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7388 nodes · 15574 edges · 549 communities (184 shown, 365 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 902 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- erp_devops/api/app.py
- RequestService
- logging
- DevOpsAgentService
- NoPayload
- BudgetService
- CopyService
- CompanyContextService
- ProblemService
- budget_status.py
- service/request/request.py
- VulnerabilityCaseService
- erp_models/exceptions/__init__.py
- EventEnvelope
- github/read/exceptions/__init__.py
- YamlCatalog
- CopyMcpServer
- DevOpsAgentRun
- schema/problem/exceptions/__init__.py
- github_event.py
- TriageTarget
- ContractService
- EvaluationCase
- RequestNotice
- QualityService
- MaskedCopy
- PageFilter
- devops_agent_run.py
- request/item/item.py
- typing
- UserTicketService
- UserTicketRepository
- intake_submission.py
- RequestStatusService
- github/vulnerability_case/vulnerability_case.py
- RequestContext
- DevOpsAgentRepository
- audit_entry.py
- AsyncRunnable
- re
- ContractRepository
- CopyRead
- pack.py
- event_envelope.py
- intake_record.py
- SyntheticCatalog
- code.py
- testing_plugin.py
- RequestStatusRepository
- RequestWebhook
- devops_agent/devops_agent.py
- GithubAppConfig
- MeteringServerRepository
- RequestStatusConfig
- RoleGuard
- VulnerabilityCaseRouter
- DevOpsAgentRight
- records/request/status.py
- audit_query.py
- detail.py
- McpServerEntry
- IntakeConfig
- company_snapshot.py
- company_source.py
- VulnerabilityRepository
- service/request/vote.py
- PaidCall
- status_item.py
- public_request.py
- postgres/exceptions/__init__.py
- CopiesConfig
- Runnable
- issue/draft.py
- ReadRequest
- synthetic/exceptions/__init__.py
- file
- erp_devops/api/dependencies.py
- rule_version.py
- triage.py
- UserFeatureItem
- StoreConfig
- run_cost.py
- paged.py
- Triage
- summary.py
- StandInHandler
- storage/request/exceptions/__init__.py
- codes
- devops_config.py
- Money
- contract/exceptions/__init__.py
- ListPage
- draft/draft.py
- ticket/item/item.py
- audit_page.py
- codes
- SEInvalidModelException
- devops_agent_read.py
- request_budget.py
- VulnerabilityCaseFix
- LogCapture
- TriageState
- reach.py
- ContextConfig
- error_code_entry.py
- VulnerabilityCaseCreation
- erp_testing/postgres/postgres_test_server.py
- record_run
- stand_in/exceptions/__init__.py
- github/vulnerability_case.py
- CopiesRouter
- BudgetsConfig
- company_profile.py
- feature/feature.py
- records/github/user/ticket/ticket.py
- records/github/vulnerability_case/exceptions/__init__.py
- triage_creation.py
- triage_summary.py
- StandInAnswer
- codes
- vulnerability.py
- GithubAdvisoryChange
- PostgresServerConfig
- LogContext
- money.py
- quality_report.py
- vulnerability_case/item.py
- ProblemHandler
- budget_notice.py
- status_query.py
- service/agent/exceptions/__init__.py
- JsonLinesRepository
- SEProblemCatalogUnreadableError
- record_ref.py
- advisory/exceptions/__init__.py
- refresh/exceptions/__init__.py
- VulnerabilityCaseQuery
- VoteCasting
- intake_receipt.py
- synthetic_user_exceptions.py
- StandInServer
- OutboxStore
- QualityConfig
- storage/platform/exceptions/__init__.py
- country_rule_exceptions.py
- vulnerability_case_config.py
- VulnerabilityCaseConfig
- TriageTimeLeft
- SEInvalidVulnerabilityCaseQueryException
- BaseService
- ProblemHandler
- PagedService
- service/request/exceptions/__init__.py
- ConfigSection
- platform_config.py
- error_catalog.py
- PostgresConnection
- EnvironmentOverrides
- LoggingSetup
- usage_event.py
- country_rules_config.py
- kpi_figure.py
- request_costs.py
- AppConfigLoader
- VulnerabilityDeadlineAlertJob
- user_context.py
- SECursorPageInvalidItems
- GithubSubIssueLink
- KpiFigure
- StandInRoute
- UsageEvent
- mask_region.py
- vote/vote.py
- kind_quality.py
- request_costs_page.py
- OutboxRelay
- get_user_ticket
- BudgetNotice
- GithubAdvisory
- storage/spend/exceptions/__init__.py
- vulnerability_case/query.py
- MaskRegion
- SEMaskedScreenshotInvalidPngBase64
- KindQuality
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SqliteOutboxStore
- list_requests
- platform/health.py
- erp_testing/stand_in/stand_in_server.py
- requests/github/vulnerability_case/exceptions/__init__.py
- kind_cost.py
- SEInvalidStandInRouteException
- Publisher
- texts
- erp_devops/api/exception_handlers/problem.py
- BudgetNoticeKind
- SEServiceHealthInvalidStatus
- SERequestStatusError
- SEBudgetCheckInvalidWithinBudget
- TicketState
- triage_targets
- GithubAdvisoryDraft
- file
- file
- json
- entries
- file
- file
- json
- github
- intake
- request_status
- SERequestIntakeRefusedError
- devops/conf/app.yaml
- copies
- default
- health
- list_user_features
- KpiName
- RequestStatusQuery
- SEInvalidOpaqueIdException
- SEYamlCatalogUnreadable
- SEIdempotencyKeyInvalidValue
- log_colors
- SEProblemUnknownCodeError
- log_colors
- vulnerability_cases
- SEOpenApiDocumentError
- console
- console
- console
- console
- json_lines_formatter.py
- synthetic.yaml
- critical
- normal
- store
- sanitiser-patterns.yaml
- platform/conf/app.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 93 edges
2. `RequestService` - 81 edges
3. `VulnerabilityCaseService` - 61 edges
4. `RequestStatusService` - 60 edges
5. `FrozenErpModel` - 59 edges
6. `SEInvalidModelException` - 59 edges
7. `DevOpsAgentRun` - 57 edges
8. `DevOpsAgentService` - 46 edges
9. `ListPage` - 46 edges
10. `RequestStatus` - 45 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `DevOpsConfig`  [INFERRED]
  devops/src/erp_devops/api/app.py → models/src/erp_models/configuration/platform/devops_config/devops_config.py
- `ReadProblemHandler` --uses--> `SEInvalidPageFilterException`  [INFERRED]
  devops/src/erp_devops/api/exception_handlers/read_problem.py → models/src/erp_models/paging/page_filter/exceptions/page_filter_exceptions.py
- `list_audit()` --uses--> `AuditQuery`  [INFERRED]
  devops/src/erp_devops/api/v1/audit/audit.py → models/src/erp_models/schema/requests/platform/audit_query/audit_query.py
- `list_audit()` --uses--> `AuditPage`  [INFERRED]
  devops/src/erp_devops/api/v1/audit/audit.py → models/src/erp_models/schema/responses/platform/audit_page/audit_page.py
- `BudgetsRouter` --uses--> `ActorRole`  [INFERRED]
  devops/src/erp_devops/api/v1/budget/budget.py → models/src/erp_models/records/platform/audit_entry/enums.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (549 total, 365 thin omitted)

### Community 0 - "erp_devops/api/app.py"
Cohesion: 0.03
Nodes (15): AppFactory, AppLifespan, BudgetsRouter, CostsRouter, QualityRouter, RequestVoteRouter, VulnerabilityDeadlineAlertJobFactory, ConfigurationService (+7 more)

### Community 1 - "RequestService"
Cohesion: 0.03
Nodes (10): RequestService, GithubIssueDraft, RequestKind, RequestState, IntakeRecord, MaskedScreenshot, IntakeRoute, IntakeSubmission (+2 more)

### Community 2 - "logging"
Cohesion: 0.04
Nodes (10): BaseService, BaseRepository, SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError, VulnerabilityCaseRepository, ConfigurationRepository, EntityOperations (+2 more)

### Community 3 - "DevOpsAgentService"
Cohesion: 0.04
Nodes (9): DevOpsAgentService, AuditingService, AuditService, AuditRepository, AuditEntry, ActorRole, AuditDecision, AuditKind (+1 more)

### Community 4 - "NoPayload"
Cohesion: 0.04
Nodes (6): CostService, NoPayload, RunCost, KindCost, RequestCostsPage, RequestCosts

### Community 5 - "BudgetService"
Cohesion: 0.04
Nodes (12): OperationProblemHandler, ReadProblemHandler, BudgetService, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError (+4 more)

### Community 6 - "CopyService"
Cohesion: 0.05
Nodes (14): RunProblemHandler, CopyService, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, Masker (+6 more)

### Community 7 - "CompanyContextService"
Cohesion: 0.05
Nodes (15): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason, RecordRef, SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed (+7 more)

### Community 8 - "ProblemService"
Cohesion: 0.04
Nodes (12): ErrorCatalog, HealthState, HealthStatus, ProblemDetails, AppFactory, get_contract_service(), get_health_service(), get_logger() (+4 more)

### Community 9 - "budget_status.py"
Cohesion: 0.05
Nodes (15): BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException (+7 more)

### Community 10 - "service/request/request.py"
Cohesion: 0.06
Nodes (11): UserIssueService, UserFeatureService, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError, RequestRepository (+3 more)

### Community 11 - "VulnerabilityCaseService"
Cohesion: 0.06
Nodes (5): VulnerabilityCaseService, VulnerabilityDeadline, VulnerabilityCase, VulnerabilityCaseChange, VulnerabilityCaseItem

### Community 12 - "erp_models/exceptions/__init__.py"
Cohesion: 0.07
Nodes (26): SEError, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError (+18 more)

### Community 13 - "EventEnvelope"
Cohesion: 0.05
Nodes (10): EventEnvelope, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, Problem, CompanyContextMiddleware, OperationNotSupportedHandler, ProblemBuilder (+2 more)

### Community 14 - "github/read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+6 more)

### Community 15 - "YamlCatalog"
Cohesion: 0.05
Nodes (15): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement (+7 more)

### Community 16 - "CopyMcpServer"
Cohesion: 0.04
Nodes (3): CopyMcpServer, CopyTool, ReadOutcome

### Community 18 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 19 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 20 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 21 - "ContractService"
Cohesion: 0.06
Nodes (5): ContractChange, ContractReport, ContractChangeKind, CursorPage, ContractService

### Community 22 - "EvaluationCase"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 23 - "RequestNotice"
Cohesion: 0.08
Nodes (14): SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason (+6 more)

### Community 24 - "QualityService"
Cohesion: 0.05
Nodes (4): EvaluationSetBuilder, KpiCalculator, QualityService, QualityReport

### Community 25 - "MaskedCopy"
Cohesion: 0.07
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 26 - "PageFilter"
Cohesion: 0.07
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 27 - "devops_agent_run.py"
Cohesion: 0.08
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 28 - "request/item/item.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 29 - "typing"
Cohesion: 0.08
Nodes (8): ErpModel, FrozenErpModel, OpaqueId, IdempotencyKey, BudgetCheck, Reservation, SyntheticCompany, UtcTimestamp

### Community 30 - "UserTicketService"
Cohesion: 0.05
Nodes (6): UserTicketService, UserFeatureLabel, UserLabel, UserTicketLabel, IntakeRecordQuery, IssueFilter

### Community 32 - "intake_submission.py"
Cohesion: 0.07
Nodes (11): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples (+3 more)

### Community 33 - "RequestStatusService"
Cohesion: 0.07
Nodes (5): SERequestStatusUnknownRequestError, RequestStatusService, NoticeChannel, NoticeKind, RequestStatus

### Community 34 - "github/vulnerability_case/vulnerability_case.py"
Cohesion: 0.07
Nodes (23): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+15 more)

### Community 35 - "RequestContext"
Cohesion: 0.06
Nodes (6): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, RequestContextStore, SyntheticCompanyContext

### Community 36 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 37 - "audit_entry.py"
Cohesion: 0.08
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 38 - "AsyncRunnable"
Cohesion: 0.06
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 39 - "re"
Cohesion: 0.07
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 41 - "CopyRead"
Cohesion: 0.08
Nodes (9): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+1 more)

### Community 42 - "pack.py"
Cohesion: 0.08
Nodes (9): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, CountryPack, CountryRule, CountryRules (+1 more)

### Community 43 - "event_envelope.py"
Cohesion: 0.07
Nodes (10): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidRecordIdException, SERecordIdInvalidValue (+2 more)

### Community 44 - "intake_record.py"
Cohesion: 0.08
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 45 - "SyntheticCatalog"
Cohesion: 0.07
Nodes (6): RecordId, SyntheticCatalog, SyntheticUser, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 46 - "code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 47 - "testing_plugin.py"
Cohesion: 0.07
Nodes (5): HelperFactory, PostgresTestServerFactory, StandInServerFactory, TestingPlugin, PostgresTestServer

### Community 49 - "RequestWebhook"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 50 - "devops_agent/devops_agent.py"
Cohesion: 0.08
Nodes (8): AgentPermission, RightAction, SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository, RightChange

### Community 51 - "GithubAppConfig"
Cohesion: 0.10
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 52 - "MeteringServerRepository"
Cohesion: 0.07
Nodes (3): MeteringClient, MeteringServerRepository, UsageEventWriter

### Community 53 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 54 - "RoleGuard"
Cohesion: 0.08
Nodes (3): RoleGuard, RequestStatusRouter, ResourceRouter

### Community 56 - "DevOpsAgentRight"
Cohesion: 0.09
Nodes (7): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 57 - "records/request/status.py"
Cohesion: 0.10
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 58 - "audit_query.py"
Cohesion: 0.10
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 59 - "detail.py"
Cohesion: 0.10
Nodes (9): UserTicketDetail, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState (+1 more)

### Community 60 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 61 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 62 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 63 - "company_source.py"
Cohesion: 0.08
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 65 - "service/request/vote.py"
Cohesion: 0.08
Nodes (3): RequestVoteRepository, VoteState, RequestVote

### Community 66 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 67 - "status_item.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus

### Community 68 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 69 - "postgres/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+6 more)

### Community 70 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 71 - "Runnable"
Cohesion: 0.09
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 72 - "issue/draft.py"
Cohesion: 0.09
Nodes (6): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 73 - "ReadRequest"
Cohesion: 0.10
Nodes (8): ReadTarget, WorkKind, WriteKind, DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException, ReadRequest

### Community 74 - "synthetic/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+5 more)

### Community 75 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 76 - "erp_devops/api/dependencies.py"
Cohesion: 0.12
Nodes (9): get_audit_service(), get_budget_service(), get_company(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service(), get_user_ticket_service() (+1 more)

### Community 77 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 78 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 80 - "UserFeatureItem"
Cohesion: 0.13
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 81 - "StoreConfig"
Cohesion: 0.12
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 82 - "run_cost.py"
Cohesion: 0.13
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 83 - "paged.py"
Cohesion: 0.15
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 85 - "summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 87 - "storage/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError (+2 more)

### Community 88 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 89 - "devops_config.py"
Cohesion: 0.15
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 90 - "Money"
Cohesion: 0.13
Nodes (5): Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 91 - "contract/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 92 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 93 - "draft/draft.py"
Cohesion: 0.14
Nodes (6): TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 94 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 95 - "audit_page.py"
Cohesion: 0.14
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 96 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 97 - "SEInvalidModelException"
Cohesion: 0.10
Nodes (6): SEException, SEInvalidModelException, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 98 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 99 - "request_budget.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 100 - "VulnerabilityCaseFix"
Cohesion: 0.12
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 102 - "TriageState"
Cohesion: 0.11
Nodes (3): Severity, TriageStage, TriageState

### Community 103 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 104 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 105 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 106 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 108 - "record_run"
Cohesion: 0.19
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 109 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 110 - "github/vulnerability_case.py"
Cohesion: 0.21
Nodes (8): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError

### Community 112 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 113 - "company_profile.py"
Cohesion: 0.15
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 114 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 115 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 116 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 117 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 118 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 119 - "StandInAnswer"
Cohesion: 0.12
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 120 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 121 - "vulnerability.py"
Cohesion: 0.14
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 122 - "GithubAdvisoryChange"
Cohesion: 0.11
Nodes (4): GithubAdvisoryChange, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException

### Community 126 - "money.py"
Cohesion: 0.16
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 127 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 128 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 132 - "budget_notice.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 133 - "status_query.py"
Cohesion: 0.17
Nodes (4): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit

### Community 134 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 135 - "JsonLinesRepository"
Cohesion: 0.16
Nodes (4): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository

### Community 137 - "record_ref.py"
Cohesion: 0.19
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 138 - "advisory/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 139 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 141 - "VoteCasting"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 142 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 143 - "synthetic_user_exceptions.py"
Cohesion: 0.15
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 146 - "QualityConfig"
Cohesion: 0.15
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 147 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.15
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 148 - "country_rule_exceptions.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 149 - "vulnerability_case_config.py"
Cohesion: 0.24
Nodes (7): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths

### Community 151 - "TriageTimeLeft"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 153 - "SEInvalidVulnerabilityCaseQueryException"
Cohesion: 0.16
Nodes (8): SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity, SEVulnerabilityCaseQueryInvalidState, SEVulnerabilityCaseQueryInvalidView

### Community 158 - "service/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError, SERequestVoteNotPublicError

### Community 159 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 160 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 161 - "error_catalog.py"
Cohesion: 0.19
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 165 - "usage_event.py"
Cohesion: 0.26
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 167 - "country_rules_config.py"
Cohesion: 0.17
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 168 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 169 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 173 - "user_context.py"
Cohesion: 0.22
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 174 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 175 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 182 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 183 - "vote/vote.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 184 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 186 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 187 - "OutboxRelay"
Cohesion: 0.21
Nodes (3): RelayFactory, SqliteRelayFactory, OutboxRelay

### Community 188 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 191 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 192 - "vulnerability_case/query.py"
Cohesion: 0.27
Nodes (4): VulnerabilityCaseState, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity

### Community 197 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 198 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 200 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 204 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity

### Community 205 - "kind_cost.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind

### Community 206 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 208 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 213 - "SERequestStatusError"
Cohesion: 0.27
Nodes (4): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError

### Community 216 - "TicketState"
Cohesion: 0.27
Nodes (4): FeatureState, TicketState, TriageSeverity, TriageState

### Community 219 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, high (+1 more)

### Community 222 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 223 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 224 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 225 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 226 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 227 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 228 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 229 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 230 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 231 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 232 - "SERequestIntakeRefusedError"
Cohesion: 0.32
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 235 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs

### Community 236 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 237 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 245 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 247 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 248 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 251 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 252 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 253 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 254 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 256 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 258 - "critical"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, critical

### Community 259 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 260 - "store"
Cohesion: 0.50
Nodes (4): store, audit_path, rights_path, runs_path

## Knowledge Gaps
- **365 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `erp_devops/api/app.py`, `RequestService`, `logging`, `DevOpsAgentService`, `BudgetService`, `CopyService`, `ProblemService`, `service/request/request.py`, `VulnerabilityCaseService`, `CopyMcpServer`, `DevOpsAgentRun`, `ContractService`, `QualityService`, `MaskedCopy`, `typing`, `UserTicketService`, `RequestStatusService`, `DevOpsAgentRepository`, `ContractRepository`, `RequestStatusRepository`, `GithubAdvisory`, `VulnerabilityRepository`, `service/request/vote.py`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_devops/api/app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0297029702970297 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `erp_devops/api/app.py`, `NoPayload`, `service/request/request.py`, `YamlCatalog`, `TriageTarget`, `TriageTimeLeft`, `PageFilter`, `PagedService`, `UserTicketService`, `UserTicketRepository`, `GithubSubIssueLink`, `GithubAppConfig`, `IntakeConfig`, `VulnerabilityRepository`, `list_requests`, `erp_devops/api/dependencies.py`, `Triage`, `ListPage`, `GithubAdvisoryDraft`, `TriageState`, `reach.py`, `triage_creation.py`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 38 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.03494949494949495 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `typing` to `logging`, `NoPayload`, `CompanyContextService`, `ProblemService`, `record_ref.py`, `EventEnvelope`, `YamlCatalog`, `schema/problem/exceptions/__init__.py`, `ContractService`, `RequestContext`, `usage_event.py`, `country_rules_config.py`, `pack.py`, `event_envelope.py`, `user_context.py`, `code.py`, `SyntheticCatalog`, `UsageEvent`, `PaidCall`, `rule_version.py`, `Money`, `error_code_entry.py`, `money.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._