# Graph Report - backend

## Corpus Check
- 856 files · ~154,323 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6898 nodes · 14375 edges · 536 communities (175 shown, 361 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 826 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- RequestStatusService
- NoPayload
- service/request/request.py
- RequestService
- erp_devops/api/app.py
- erp_devops/api/dependencies.py
- typing
- service/copy/copy.py
- OutboxStore
- testing_plugin.py
- ListPage
- PostgresTestServer
- YamlCatalog
- TriageTarget
- PageFilter
- github_event.py
- DevOpsAgentService
- detail.py
- request/item/item.py
- notice.py
- EventEnvelope
- DevOpsAgentRight
- MaskedCopy
- erp_models/exceptions/__init__.py
- vulnerability_case.py
- Money
- CopyRead
- GithubAppConfig
- AuditEntry
- devops_agent_run.py
- intake_record/exceptions/__init__.py
- UserTicketRepository
- audit_query.py
- postgres/exceptions/__init__.py
- RequestStatusConfig
- v1/copy/copy.py
- records/request/status.py
- CompanyContextService
- ContractService
- BudgetStatus
- RequestBudget
- IntakeConfig
- company_snapshot.py
- quality_report.py
- AsyncRunnable
- budget_notice.py
- CountryPack
- PaidCall
- status_item.py
- public_request.py
- masking/exceptions/__init__.py
- CopiesConfig
- run_admission.py
- CompanyId
- contract_change.py
- synthetic/exceptions/__init__.py
- issue/draft.py
- re
- VulnerabilityRepository
- BudgetRepository
- ContractRepository
- StoreConfig
- RequestContext
- evaluation_case.py
- KpiFigure
- file
- BudgetService
- DevOpsAgentRun
- rule_version.py
- triage.py
- ProblemService
- devops_agent/devops_agent.py
- health
- KpiCalculator
- Masker
- audit_page.py
- ContextConfig
- event_envelope.py
- EvaluationCase
- Triage
- vote/vote.py
- StandInHandler
- codes
- code.py
- error_code_entry.py
- audit_entry.py
- kind_quality.py
- draft/draft.py
- request_costs_page.py
- codes
- run_problem.py
- RefusalReason
- devops_agent_read.py
- company_profile.py
- reach.py
- SEInvalidModelException
- record_run
- FrozenErpModel
- ticket/item/item.py
- kind_cost.py
- RequestWebhook
- devops_config.py
- BudgetsConfig
- UserContext
- feature/feature.py
- records/github/user/ticket/ticket.py
- triage_creation.py
- SEInvalidUserFeatureItemException
- stand_in/exceptions/__init__.py
- StandInAnswer
- codes
- RunCost
- RightsDecision
- problem_details.py
- PostgresServerConfig
- StandInServer
- LogService
- LogContext
- RecordRef
- CursorPage
- schema/problem/exceptions/__init__.py
- SEInvalidReadRequestException
- operation_problem.py
- ProblemHandler
- EntityOperations
- webhook.py
- status_query.py
- service/agent/exceptions/__init__.py
- SEError
- devops_agent_write.py
- installation_token/exceptions/__init__.py
- refresh/exceptions/__init__.py
- ReadRequest
- VoteCasting
- intake_receipt.py
- ProblemHandler
- storage/platform/exceptions/__init__.py
- RefusalCode
- advisory/exceptions/__init__.py
- TriageTimeLeft
- synthetic_company.py
- BaseService
- BaseRepository
- storage/request/exceptions/__init__.py
- platform_config.py
- RequestCosts
- PostgresConnection
- EnvironmentOverrides
- LoggingSetup
- usage_event.py
- ConfigSection
- country_rules_config.py
- RecordId
- run_cost.py
- github/read/exceptions/__init__.py
- request_costs.py
- HealthService
- AppConfigLoader
- PostgresBinaries
- storage/agent/exceptions/__init__.py
- storage/exceptions/__init__.py
- context/request_context/request_context.py
- ReadIssue
- StandInRoute
- ProblemRepository
- McpConfig
- GithubSubIssueLink
- bug_or_feature_request.py
- mask_region.py
- intake_submission.py
- summary.py
- CopySummary
- service/company_context/company_context.py
- SEConfigurationInvalidError
- storage/spend/exceptions/__init__.py
- erp_testing/stand_in/stand_in_server.py
- RefusalCatalog
- mcp_server_entry.py
- SEDevOpsAgentRunInvalidEndedAt
- BugOrFeatureRequest
- MaskRegion
- budget_check.py
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SEInvalidStandInRouteException
- texts
- GithubAdvisory
- McpServerEntry
- SEQualityConfigInvalidMinRuns
- ErrorCatalog
- MaskedScreenshot
- SEUtcTimestampInvalidInstant
- erp_platform/api/dependencies.py
- masked_screenshot.py
- SERequestStatusStorageError
- SEHealthStatusInvalidStatus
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
- json
- SEYamlCatalogUnreadable
- Severity
- log_colors
- SEProblemUnknownCodeError
- log_colors
- SERequestScreenshotUnreadableError
- SERequestTriageTransitionError
- SEOpenApiDocumentError
- console
- console
- console
- console
- synthetic.yaml
- WebhookEvent
- budgets
- high
- normal
- sanitiser-patterns.yaml
- GithubIssueQuery
- platform/conf/app.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 89 edges
2. `RequestService` - 81 edges
3. `RequestStatusService` - 60 edges
4. `FrozenErpModel` - 59 edges
5. `SEInvalidModelException` - 59 edges
6. `DevOpsAgentRun` - 57 edges
7. `DevOpsAgentService` - 46 edges
8. `RequestStatus` - 45 edges
9. `ListPage` - 44 edges
10. `AuditEntry` - 44 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `DevOpsConfig`  [INFERRED]
  devops/src/erp_devops/api/app.py → models/src/erp_models/configuration/platform/devops_config/devops_config.py
- `CopyMcpServer` --uses--> `CopyTool`  [INFERRED]
  devops/src/erp_devops/api/copy_mcp_server/copy_mcp_server.py → models/src/erp_models/records/copy/read/enums.py
- `ReadProblemHandler` --uses--> `SEInvalidPageFilterException`  [INFERRED]
  devops/src/erp_devops/api/exception_handlers/read_problem.py → models/src/erp_models/paging/page_filter/exceptions/page_filter_exceptions.py
- `list_audit()` --uses--> `AuditQuery`  [INFERRED]
  devops/src/erp_devops/api/v1/audit/audit.py → models/src/erp_models/schema/requests/platform/audit_query/audit_query.py
- `list_audit()` --uses--> `AuditPage`  [INFERRED]
  devops/src/erp_devops/api/v1/audit/audit.py → models/src/erp_models/schema/responses/platform/audit_page/audit_page.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (536 total, 361 thin omitted)

### Community 0 - "RequestStatusService"
Cohesion: 0.02
Nodes (12): RequestStatusService, RequestVoteService, RequestStatusRepository, RequestVoteRepository, Clock, RequestNoticeCatalog, NoticeChannel, NoticeKind (+4 more)

### Community 1 - "NoPayload"
Cohesion: 0.02
Nodes (5): CopyService, ConfigurationService, NoPayload, CopyTool, ReadOutcome

### Community 2 - "service/request/request.py"
Cohesion: 0.03
Nodes (18): PagedService, UserIssueService, UserFeatureService, UserTicketService, RequestRepository, UserFeatureLabel, UserLabel, UserTicketLabel (+10 more)

### Community 3 - "RequestService"
Cohesion: 0.03
Nodes (9): RequestService, GithubIssueDraft, RequestKind, RequestState, IntakeRecord, TriageState, IntakeRoute, IntakeSubmission (+1 more)

### Community 4 - "erp_devops/api/app.py"
Cohesion: 0.04
Nodes (13): AppFactory, CopyMcpServer, AppLifespan, RoleGuard, BudgetsRouter, CopiesRouter, CostsRouter, QualityRouter (+5 more)

### Community 5 - "erp_devops/api/dependencies.py"
Cohesion: 0.04
Nodes (26): get_audit_service(), get_budget_service(), get_company(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service(), get_user_ticket_service() (+18 more)

### Community 6 - "typing"
Cohesion: 0.08
Nodes (9): BaseService, DevOpsAgentRepository, BaseRepository, SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError, JsonLinesRepository, AuditRepository (+1 more)

### Community 7 - "service/copy/copy.py"
Cohesion: 0.04
Nodes (12): CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository, SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError (+4 more)

### Community 8 - "OutboxStore"
Cohesion: 0.04
Nodes (7): RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 9 - "testing_plugin.py"
Cohesion: 0.04
Nodes (8): SyntheticCatalog, SyntheticCompany, SyntheticCompanyContext, LogCapture, TestingPlugin, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 10 - "ListPage"
Cohesion: 0.05
Nodes (8): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage, RequestStatusQuery, RequestStatusItem

### Community 11 - "PostgresTestServer"
Cohesion: 0.05
Nodes (8): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable, HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresTestServer

### Community 12 - "YamlCatalog"
Cohesion: 0.06
Nodes (14): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+6 more)

### Community 13 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 14 - "PageFilter"
Cohesion: 0.07
Nodes (13): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+5 more)

### Community 15 - "github_event.py"
Cohesion: 0.07
Nodes (14): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+6 more)

### Community 16 - "DevOpsAgentService"
Cohesion: 0.06
Nodes (11): DevOpsAgentService, AuditingService, ReadTarget, WorkKind, WriteKind, ActorRole, AuditDecision, AuditKind (+3 more)

### Community 17 - "detail.py"
Cohesion: 0.06
Nodes (12): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+4 more)

### Community 18 - "request/item/item.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 19 - "notice.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason (+5 more)

### Community 20 - "EventEnvelope"
Cohesion: 0.06
Nodes (6): EventEnvelope, UsageEvent, UtcTimestamp, MeteringClient, MeteringServerRepository, UsageEventWriter

### Community 21 - "DevOpsAgentRight"
Cohesion: 0.07
Nodes (7): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 22 - "MaskedCopy"
Cohesion: 0.08
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 23 - "erp_models/exceptions/__init__.py"
Cohesion: 0.09
Nodes (20): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError (+12 more)

### Community 24 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 25 - "Money"
Cohesion: 0.07
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 27 - "CopyRead"
Cohesion: 0.08
Nodes (9): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+1 more)

### Community 28 - "GithubAppConfig"
Cohesion: 0.09
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 30 - "devops_agent_run.py"
Cohesion: 0.10
Nodes (21): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads (+13 more)

### Community 31 - "intake_record/exceptions/__init__.py"
Cohesion: 0.07
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 33 - "audit_query.py"
Cohesion: 0.10
Nodes (9): AuditQuery, SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil (+1 more)

### Community 34 - "postgres/exceptions/__init__.py"
Cohesion: 0.09
Nodes (14): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+6 more)

### Community 35 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 36 - "v1/copy/copy.py"
Cohesion: 0.07
Nodes (7): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, CopyState

### Community 37 - "records/request/status.py"
Cohesion: 0.10
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 38 - "CompanyContextService"
Cohesion: 0.09
Nodes (7): Problem, AppFactory, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService

### Community 39 - "ContractService"
Cohesion: 0.11
Nodes (3): ContractChange, ContractReport, ContractService

### Community 40 - "BudgetStatus"
Cohesion: 0.10
Nodes (9): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 41 - "RequestBudget"
Cohesion: 0.09
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 42 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 43 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 44 - "quality_report.py"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 45 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 46 - "budget_notice.py"
Cohesion: 0.11
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 47 - "CountryPack"
Cohesion: 0.08
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 48 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 49 - "status_item.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus

### Community 50 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 51 - "masking/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 52 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 53 - "run_admission.py"
Cohesion: 0.11
Nodes (8): AdmissionDecision, SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind, RunAdmission

### Community 54 - "CompanyId"
Cohesion: 0.09
Nodes (9): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey, CompanyId, SECompanyIdInvalidValue (+1 more)

### Community 55 - "contract_change.py"
Cohesion: 0.09
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 56 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+6 more)

### Community 57 - "issue/draft.py"
Cohesion: 0.09
Nodes (6): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 58 - "re"
Cohesion: 0.10
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 60 - "BudgetRepository"
Cohesion: 0.10
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 62 - "StoreConfig"
Cohesion: 0.10
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 64 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 65 - "KpiFigure"
Cohesion: 0.13
Nodes (7): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure

### Community 66 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 69 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 70 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 73 - "devops_agent/devops_agent.py"
Cohesion: 0.12
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 74 - "health"
Cohesion: 0.09
Nodes (5): health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 75 - "KpiCalculator"
Cohesion: 0.09
Nodes (3): KpiCalculator, QualityConfig, KpiName

### Community 76 - "Masker"
Cohesion: 0.11
Nodes (3): Masker, MaskingCatalog, MaskingRules

### Community 77 - "audit_page.py"
Cohesion: 0.13
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 78 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 79 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 82 - "vote/vote.py"
Cohesion: 0.12
Nodes (6): VoteState, SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 84 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 85 - "code.py"
Cohesion: 0.16
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 86 - "error_code_entry.py"
Cohesion: 0.14
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 87 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 88 - "kind_quality.py"
Cohesion: 0.14
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 89 - "draft/draft.py"
Cohesion: 0.14
Nodes (6): TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 90 - "request_costs_page.py"
Cohesion: 0.14
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 91 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 92 - "run_problem.py"
Cohesion: 0.15
Nodes (9): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, SERequestVoteDuplicateError, SERequestVoteError, SERequestVoteNotFoundError (+1 more)

### Community 93 - "RefusalReason"
Cohesion: 0.11
Nodes (4): PolicyEffect, RefusalReason, RightsGuard, RightsService

### Community 94 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 95 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 96 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 97 - "SEInvalidModelException"
Cohesion: 0.17
Nodes (10): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+2 more)

### Community 98 - "record_run"
Cohesion: 0.19
Nodes (7): get_devops_agent_service(), authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 100 - "FrozenErpModel"
Cohesion: 0.13
Nodes (6): FrozenErpModel, HealthState, HealthStatus, SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 101 - "ticket/item/item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 102 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 104 - "devops_config.py"
Cohesion: 0.17
Nodes (5): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEInvalidDevOpsConfigException

### Community 105 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 106 - "UserContext"
Cohesion: 0.15
Nodes (5): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext, Policy

### Community 107 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 108 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 109 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 110 - "SEInvalidUserFeatureItemException"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 111 - "stand_in/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 112 - "StandInAnswer"
Cohesion: 0.12
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 113 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 115 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 116 - "problem_details.py"
Cohesion: 0.15
Nodes (5): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle

### Community 121 - "RecordRef"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 122 - "CursorPage"
Cohesion: 0.13
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 123 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.21
Nodes (9): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+1 more)

### Community 124 - "SEInvalidReadRequestException"
Cohesion: 0.13
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 125 - "operation_problem.py"
Cohesion: 0.17
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 129 - "webhook.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus

### Community 130 - "status_query.py"
Cohesion: 0.17
Nodes (4): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit

### Community 131 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 132 - "SEError"
Cohesion: 0.15
Nodes (7): SEError, SEException, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEOperationNotSupportedError

### Community 133 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 134 - "installation_token/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 135 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 137 - "VoteCasting"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 138 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 140 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.15
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 142 - "advisory/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 143 - "TriageTimeLeft"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 145 - "synthetic_company.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 149 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestVoteRecordUnreadableError, SERequestVoteStorageError

### Community 150 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 156 - "usage_event.py"
Cohesion: 0.26
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 157 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 158 - "country_rules_config.py"
Cohesion: 0.17
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 159 - "RecordId"
Cohesion: 0.17
Nodes (4): SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId, SyntheticUser

### Community 160 - "run_cost.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 161 - "github/read/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 162 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 163 - "HealthService"
Cohesion: 0.12
Nodes (3): get_health_service(), get_health(), HealthService

### Community 166 - "storage/agent/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 167 - "storage/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 168 - "context/request_context/request_context.py"
Cohesion: 0.22
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 171 - "ProblemRepository"
Cohesion: 0.16
Nodes (3): SEProblemCatalogError, SEProblemCatalogUnreadableError, ProblemRepository

### Community 172 - "McpConfig"
Cohesion: 0.19
Nodes (3): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig

### Community 173 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 174 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 175 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 176 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 177 - "summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 181 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 182 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 185 - "mcp_server_entry.py"
Cohesion: 0.28
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 186 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (3): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidUserTicketAt

### Community 189 - "budget_check.py"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 191 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 192 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 195 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 198 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 205 - "erp_platform/api/dependencies.py"
Cohesion: 0.25
Nodes (3): get_contract_service(), get_logger(), get_problem_service()

### Community 207 - "SERequestStatusStorageError"
Cohesion: 0.27
Nodes (4): SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 209 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 212 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 213 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 214 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 215 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 216 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 217 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 218 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 219 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 220 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 221 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 222 - "SERequestIntakeRefusedError"
Cohesion: 0.32
Nodes (3): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError

### Community 223 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 224 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 225 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 229 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 231 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 238 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 239 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 240 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 241 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 242 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 244 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 245 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 246 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

## Knowledge Gaps
- **361 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `RequestStatusService`, `service/request/request.py`, `RequestService`, `erp_devops/api/app.py`, `erp_devops/api/dependencies.py`, `typing`, `service/copy/copy.py`, `DevOpsAgentService`, `AuditEntry`, `HealthService`, `ContractService`, `ProblemRepository`, `VulnerabilityRepository`, `BudgetRepository`, `ContractRepository`, `BudgetService`, `DevOpsAgentRun`, `ProblemService`, `FrozenErpModel`, `LogService`, `CursorPage`?**
  _High betweenness centrality (0.099) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestStatusService` be split into smaller, more focused modules?**
  _Cohesion score 0.024269167126309985 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `NoPayload`, `typing`, `testing_plugin.py`, `YamlCatalog`, `RefusalCode`, `synthetic_company.py`, `EventEnvelope`, `Money`, `usage_event.py`, `country_rules_config.py`, `RecordId`, `CompanyContextService`, `ContractService`, `context/request_context/request_context.py`, `CountryPack`, `PaidCall`, `CompanyId`, `contract_change.py`, `synthetic/exceptions/__init__.py`, `re`, `budget_check.py`, `RequestContext`, `rule_version.py`, `ProblemService`, `ContextConfig`, `event_envelope.py`, `code.py`, `error_code_entry.py`, `SEInvalidModelException`, `UserContext`, `RightsDecision`, `problem_details.py`, `RecordRef`, `CursorPage`, `schema/problem/exceptions/__init__.py`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 38 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.021209740769835034 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `RequestStatusService`, `NoPayload`, `service/request/request.py`, `erp_devops/api/app.py`, `erp_devops/api/dependencies.py`, `ListPage`, `YamlCatalog`, `TriageTarget`, `PageFilter`, `TriageTimeLeft`, `GithubAppConfig`, `UserTicketRepository`, `IntakeConfig`, `GithubSubIssueLink`, `VulnerabilityRepository`, `MaskedScreenshot`, `Triage`, `GithubAdvisoryDraft`, `reach.py`, `Severity`, `triage_creation.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._