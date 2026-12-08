# Graph Report - backend

## Corpus Check
- 856 files · ~154,601 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6904 nodes · 14386 edges · 553 communities (175 shown, 378 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 826 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- erp_devops/api/app.py
- NoPayload
- DevOpsAgentService
- DevOpsAgentRun
- RequestStatusService
- run_problem.py
- UserTicketService
- re
- erp_devops/api/dependencies.py
- RequestService
- erp_models/exceptions/__init__.py
- RequestNotice
- UsageEvent
- github_event.py
- typing
- CopyService
- MaskedCopy
- schema/problem/exceptions/__init__.py
- pydantic
- vulnerability_case.py
- CompanyContextService
- SEInvalidModelException
- testing_plugin.py
- RequestVoteRouter
- CopyRead
- RequestState
- devops_agent_run.py
- Money
- intake_record/exceptions/__init__.py
- UserTicketRepository
- RequestStatusRepository
- RequestWebhook
- storage/copy/exceptions/__init__.py
- RequestStatusConfig
- records/request/status.py
- triage/exceptions/__init__.py
- detail.py
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- AsyncRunnable
- CopyMcpServer
- PaidCall
- public_request.py
- CopiesConfig
- GithubIssueDraft
- OutboxStore
- devops_agent_right.py
- erp_platform/api/app.py
- OutboxRelay
- Runnable
- UserFeatureItem
- StandInServer
- request/item/item.py
- v1/copy/copy.py
- BudgetRepository
- FrozenErpModel
- RequestContext
- CompanyId
- evaluation_case.py
- file
- rule_version.py
- UserBuilder
- health
- ContextConfig
- PageFilter
- run_cost.py
- synthetic/exceptions/__init__.py
- ContractService
- Triage
- ._unsupported
- PostgresServerConfig
- StandInHandler
- copy_mcp_server.py
- storage/request/exceptions/__init__.py
- codes
- code.py
- TriageTargetsConfig
- ProblemService
- usage_event.py
- ListPage
- audit_entry.py
- bug_or_feature_request.py
- mask_region.py
- draft/draft.py
- RequestItem
- codes
- LogCapture
- devops_agent_read.py
- intake_submission.py
- ContractRepository
- paged.py
- company_profile.py
- reach.py
- RequestStatusQuery
- error_code_entry.py
- vote/vote.py
- ticket/item/item.py
- audit_page.py
- kind_cost.py
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- SyntheticCompanyContext
- CopiesRouter
- pack.py
- CountryPack
- devops_config.py
- BudgetsConfig
- feature/feature.py
- records/github/user/ticket/ticket.py
- audit_query.py
- triage_summary.py
- codes
- SEInvalidStoreConfigException
- RightsDecision
- github/read/exceptions/__init__.py
- LogContext
- YamlCatalog
- RecordRef
- quality_report.py
- erp_testing/postgres/postgres_test_server.py
- StandInAnswer
- operation_problem.py
- ProblemHandler
- country/exceptions/__init__.py
- notice_catalog.py
- sanitiser_catalog.py
- CursorPage
- budget_notice.py
- RunAdmission
- DevOpsAgentRight
- service/agent/exceptions/__init__.py
- devops_agent_write.py
- refresh/exceptions/__init__.py
- intake_receipt.py
- RefusalCode
- McpServerEntry
- ContractReport
- advisory/exceptions/__init__.py
- budget_status.py
- BudgetStatus
- RightsService
- BaseService
- BaseRepository
- PagedService
- SEJsonLinesFileUnreadableError
- ConfigSection
- platform_config.py
- error_catalog.py
- RequestCosts
- PostgresConnection
- ProblemHandler
- VulnerabilityRepository
- RecordId
- triage_target.py
- TriageTarget
- RefusalReason
- event_envelope.py
- EventEnvelope
- kpi_figure.py
- request_costs.py
- run_admission.py
- SyntheticCatalog
- AppConfigLoader
- StoreConfig
- TriageCreation
- storage/agent/exceptions/__init__.py
- issue.py
- ReadIssue
- StandInRoute
- GithubSubIssueLink
- request_budget.py
- kind_quality.py
- summary.py
- CopySummary
- request_costs_page.py
- SyntheticUser
- EnvironmentOverrides
- storage/platform/exceptions/__init__.py
- storage/spend/exceptions/__init__.py
- RefusalCatalog
- mcp_server_entry.py
- SEDevOpsAgentRunInvalidEndedAt
- budget_check.py
- github/read/enums.py
- RequestCostsPage
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- LoggingSetup
- list_requests
- RequestFilter
- triage_creation.py
- SEInvalidStandInRouteException
- texts
- GithubAdvisory
- SEQualityConfigInvalidMinRuns
- MaskedScreenshot
- masked_screenshot.py
- idempotency_key.py
- installation_token/exceptions/__init__.py
- SEHealthStatusInvalidStatus
- triage_targets
- GithubAdvisoryDraft
- GithubInstallationToken
- TriageTimeLeft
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
- request_status
- opaque_id.py
- company_id.py
- devops/conf/app.yaml
- copies
- default
- list_user_features
- log_colors
- get_health
- SEProblemCatalogUnreadableError
- log_colors
- console
- console
- console
- console
- synthetic.yaml
- KpiName
- BudgetState
- JsonLinesFormatter
- budgets
- high
- normal
- sanitiser-patterns.yaml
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
- `BudgetsRouter` --uses--> `ActorRole`  [INFERRED]
  devops/src/erp_devops/api/v1/budget/budget.py → models/src/erp_models/records/platform/audit_entry/enums.py
- `BudgetsRouter` --uses--> `BudgetNotice`  [INFERRED]
  devops/src/erp_devops/api/v1/budget/budget.py → models/src/erp_models/records/spend/budget_notice/budget_notice.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (553 total, 378 thin omitted)

### Community 0 - "erp_devops/api/app.py"
Cohesion: 0.03
Nodes (13): AppFactory, AppLifespan, RoleGuard, BudgetsRouter, CostsRouter, QualityRouter, RequestStatusRouter, ResourceRouter (+5 more)

### Community 1 - "NoPayload"
Cohesion: 0.02
Nodes (7): ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError, ConfigurationRepository, NoPayload

### Community 2 - "DevOpsAgentService"
Cohesion: 0.03
Nodes (17): list_audit(), DevOpsAgentService, AuditingService, AuditService, ReadTarget, WorkKind, WriteKind, AuditEntry (+9 more)

### Community 3 - "DevOpsAgentRun"
Cohesion: 0.03
Nodes (10): EvaluationSetBuilder, KpiCalculator, QualityService, DevOpsAgentRepository, QualityConfig, DevOpsAgentRun, EvaluationCase, KindQuality (+2 more)

### Community 4 - "RequestStatusService"
Cohesion: 0.04
Nodes (10): SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, RequestStatusService, Clock, RequestNoticeCatalog (+2 more)

### Community 5 - "run_problem.py"
Cohesion: 0.04
Nodes (15): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError, SERequestVoteDuplicateError (+7 more)

### Community 6 - "UserTicketService"
Cohesion: 0.04
Nodes (10): UserIssueService, UserFeatureService, UserTicketService, UserFeatureLabel, UserLabel, UserTicketLabel, GithubIssueQuery, IntakeRecordQuery (+2 more)

### Community 7 - "re"
Cohesion: 0.05
Nodes (14): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+6 more)

### Community 8 - "erp_devops/api/dependencies.py"
Cohesion: 0.07
Nodes (19): get_audit_service(), get_budget_service(), get_company(), get_devops_agent_service(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service() (+11 more)

### Community 9 - "RequestService"
Cohesion: 0.05
Nodes (4): RequestService, IntakeRecord, IntakeRoute, IntakeSubmission

### Community 10 - "erp_models/exceptions/__init__.py"
Cohesion: 0.07
Nodes (26): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError (+18 more)

### Community 11 - "RequestNotice"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 12 - "UsageEvent"
Cohesion: 0.05
Nodes (5): UsageEvent, UtcTimestamp, MeteringClient, MeteringServerRepository, UsageEventWriter

### Community 13 - "github_event.py"
Cohesion: 0.07
Nodes (14): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+6 more)

### Community 14 - "typing"
Cohesion: 0.13
Nodes (5): BaseService, BaseRepository, JsonLinesRepository, AuditRepository, EntityOperations

### Community 15 - "CopyService"
Cohesion: 0.07
Nodes (9): CopyService, Masker, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository, MaskingCatalog (+1 more)

### Community 16 - "MaskedCopy"
Cohesion: 0.08
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 17 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.08
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 18 - "pydantic"
Cohesion: 0.09
Nodes (9): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError, RequestRepository, Severity, TriageStage (+1 more)

### Community 19 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 20 - "CompanyContextService"
Cohesion: 0.07
Nodes (7): AppFactory, CompanyContextMiddleware, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService

### Community 21 - "SEInvalidModelException"
Cohesion: 0.07
Nodes (17): SEError, SEException, SEInvalidModelException, SEOperationNotSupportedError, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException (+9 more)

### Community 22 - "testing_plugin.py"
Cohesion: 0.06
Nodes (5): HelperFactory, PostgresTestServerFactory, StandInServerFactory, TestingPlugin, PostgresTestServer

### Community 24 - "RequestVoteRouter"
Cohesion: 0.06
Nodes (5): RequestVoteRouter, SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 25 - "CopyRead"
Cohesion: 0.08
Nodes (9): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+1 more)

### Community 26 - "RequestState"
Cohesion: 0.09
Nodes (11): RequestKind, RequestState, SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease (+3 more)

### Community 27 - "devops_agent_run.py"
Cohesion: 0.10
Nodes (21): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads (+13 more)

### Community 28 - "Money"
Cohesion: 0.08
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 29 - "intake_record/exceptions/__init__.py"
Cohesion: 0.07
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 32 - "RequestWebhook"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 33 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.07
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 34 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 35 - "records/request/status.py"
Cohesion: 0.10
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 36 - "triage/exceptions/__init__.py"
Cohesion: 0.09
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 37 - "detail.py"
Cohesion: 0.10
Nodes (9): UserTicketDetail, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState (+1 more)

### Community 38 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 39 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 40 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 41 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 43 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 44 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 45 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 46 - "GithubIssueDraft"
Cohesion: 0.09
Nodes (7): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 48 - "devops_agent_right.py"
Cohesion: 0.11
Nodes (6): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 49 - "erp_platform/api/app.py"
Cohesion: 0.10
Nodes (7): HealthState, HealthStatus, get_contract_service(), get_health_service(), get_logger(), get_problem_service(), HealthService

### Community 50 - "OutboxRelay"
Cohesion: 0.09
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 51 - "Runnable"
Cohesion: 0.09
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 52 - "UserFeatureItem"
Cohesion: 0.10
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 53 - "StandInServer"
Cohesion: 0.09
Nodes (3): HttpMethod, StandInHttpServer, StandInServer

### Community 54 - "request/item/item.py"
Cohesion: 0.13
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 55 - "v1/copy/copy.py"
Cohesion: 0.10
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 56 - "BudgetRepository"
Cohesion: 0.10
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 57 - "FrozenErpModel"
Cohesion: 0.09
Nodes (7): FrozenErpModel, CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 58 - "RequestContext"
Cohesion: 0.10
Nodes (4): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext

### Community 59 - "CompanyId"
Cohesion: 0.11
Nodes (6): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext, CompanyId, SyntheticCompany

### Community 60 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 61 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 62 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 63 - "UserBuilder"
Cohesion: 0.09
Nodes (3): CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 65 - "health"
Cohesion: 0.09
Nodes (5): health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 66 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 67 - "PageFilter"
Cohesion: 0.16
Nodes (11): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+3 more)

### Community 68 - "run_cost.py"
Cohesion: 0.13
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 69 - "synthetic/exceptions/__init__.py"
Cohesion: 0.15
Nodes (12): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticUserException (+4 more)

### Community 73 - "PostgresServerConfig"
Cohesion: 0.11
Nodes (6): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, PostgresServerConfig

### Community 76 - "storage/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError (+2 more)

### Community 77 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 78 - "code.py"
Cohesion: 0.16
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 79 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 80 - "ProblemService"
Cohesion: 0.09
Nodes (3): ErrorCatalog, ProblemService, ProblemRepository

### Community 81 - "usage_event.py"
Cohesion: 0.14
Nodes (8): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant

### Community 82 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 83 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 84 - "bug_or_feature_request.py"
Cohesion: 0.14
Nodes (6): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 85 - "mask_region.py"
Cohesion: 0.14
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 86 - "draft/draft.py"
Cohesion: 0.14
Nodes (6): TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 88 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 90 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 91 - "intake_submission.py"
Cohesion: 0.14
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 93 - "paged.py"
Cohesion: 0.17
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 94 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 95 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 96 - "RequestStatusQuery"
Cohesion: 0.14
Nodes (5): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, RequestStatusQuery

### Community 97 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 99 - "vote/vote.py"
Cohesion: 0.15
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 100 - "ticket/item/item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 101 - "audit_page.py"
Cohesion: 0.15
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 102 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 103 - "postgres/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 104 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 108 - "pack.py"
Cohesion: 0.14
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 109 - "CountryPack"
Cohesion: 0.14
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 110 - "devops_config.py"
Cohesion: 0.17
Nodes (5): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEInvalidDevOpsConfigException

### Community 111 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 112 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 113 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 115 - "audit_query.py"
Cohesion: 0.17
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 116 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 117 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 119 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 120 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 121 - "github/read/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 123 - "YamlCatalog"
Cohesion: 0.15
Nodes (5): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, YamlCatalog

### Community 124 - "RecordRef"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 125 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 127 - "StandInAnswer"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 128 - "operation_problem.py"
Cohesion: 0.17
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 130 - "country/exceptions/__init__.py"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 131 - "notice_catalog.py"
Cohesion: 0.16
Nodes (4): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable

### Community 132 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 133 - "CursorPage"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 134 - "budget_notice.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 137 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 138 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 139 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 140 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 143 - "McpServerEntry"
Cohesion: 0.16
Nodes (4): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, McpServerEntry

### Community 145 - "advisory/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 147 - "budget_status.py"
Cohesion: 0.24
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 154 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 155 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 156 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 157 - "error_catalog.py"
Cohesion: 0.19
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 164 - "RecordId"
Cohesion: 0.17
Nodes (4): OpaqueId, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 165 - "triage_target.py"
Cohesion: 0.26
Nodes (6): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH

### Community 167 - "RefusalReason"
Cohesion: 0.18
Nodes (3): PolicyEffect, RefusalReason, Policy

### Community 168 - "event_envelope.py"
Cohesion: 0.26
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 171 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 172 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 173 - "run_admission.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind

### Community 178 - "storage/agent/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 179 - "issue.py"
Cohesion: 0.22
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 185 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 186 - "request_budget.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 187 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 188 - "summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 190 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 193 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 194 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 196 - "mcp_server_entry.py"
Cohesion: 0.28
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 197 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (3): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidUserTicketAt

### Community 198 - "budget_check.py"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 199 - "github/read/enums.py"
Cohesion: 0.26
Nodes (5): FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 202 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 204 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 206 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 210 - "triage_creation.py"
Cohesion: 0.32
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 212 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 213 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 219 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 220 - "installation_token/exceptions/__init__.py"
Cohesion: 0.36
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 224 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 228 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 229 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 230 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 232 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 234 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 235 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 236 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 237 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 238 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 239 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 245 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 246 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 247 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 249 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 252 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 254 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 255 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 256 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 257 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 258 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 262 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 263 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 264 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

## Knowledge Gaps
- **378 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `erp_devops/api/app.py`, `DevOpsAgentService`, `DevOpsAgentRun`, `RequestStatusService`, `run_problem.py`, `UserTicketService`, `erp_devops/api/dependencies.py`, `RequestService`, `typing`, `CopyService`, `MaskedCopy`, `ContractReport`, `RequestStatusRepository`, `VulnerabilityRepository`, `erp_platform/api/app.py`, `UserFeatureItem`, `BudgetRepository`, `FrozenErpModel`, `ContractService`, `._unsupported`, `copy_mcp_server.py`, `ProblemService`, `ContractRepository`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_devops/api/app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.027301587301587302 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `NoPayload`, `country/exceptions/__init__.py`, `CursorPage`, `UsageEvent`, `typing`, `RefusalCode`, `ContractReport`, `schema/problem/exceptions/__init__.py`, `SEInvalidModelException`, `Money`, `RecordId`, `event_envelope.py`, `EventEnvelope`, `PaidCall`, `erp_platform/api/app.py`, `RequestContext`, `CompanyId`, `rule_version.py`, `SyntheticUser`, `ContextConfig`, `synthetic/exceptions/__init__.py`, `ContractService`, `budget_check.py`, `._unsupported`, `code.py`, `usage_event.py`, `error_code_entry.py`, `pack.py`, `CountryPack`, `opaque_id.py`, `RightsDecision`, `YamlCatalog`, `RecordRef`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 38 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.022857142857142857 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `erp_devops/api/app.py`, `NoPayload`, `RequestStatusService`, `sanitiser_catalog.py`, `UserTicketService`, `erp_devops/api/dependencies.py`, `.__init__`, `pydantic`, `PagedService`, `RequestState`, `UserTicketRepository`, `VulnerabilityRepository`, `GithubAppConfig`, `IntakeConfig`, `TriageTarget`, `GithubIssueDraft`, `TriageCreation`, `GithubSubIssueLink`, `Triage`, `github/read/enums.py`, `list_requests`, `TriageTargetsConfig`, `RequestFilter`, `ListPage`, `RequestItem`, `MaskedScreenshot`, `reach.py`, `GithubAdvisoryDraft`, `TriageTimeLeft`, `YamlCatalog`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._