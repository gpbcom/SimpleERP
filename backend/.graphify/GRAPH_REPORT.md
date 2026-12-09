# Graph Report - backend

## Corpus Check
- 921 files · ~175,232 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7652 nodes · 16122 edges · 543 communities (186 shown, 357 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 930 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- CompanyContextService
- erp_devops/api/app.py
- typing
- Money
- requests/github/vulnerability_case/exceptions/__init__.py
- erp_devops/api/dependencies.py
- RequestService
- OutboxStore
- re
- YamlCatalog
- VulnerabilityCaseService
- StandInServer
- DevOpsAgentRun
- RequestStatusService
- AuditEntry
- DevOpsAgentRepository
- RequestNotice
- CopyService
- synthetic/exceptions/__init__.py
- pydantic
- github_event.py
- schema/problem/exceptions/__init__.py
- ListPage
- EvaluationCase
- MaskedCopy
- PageFilter
- devops_agent_run.py
- request/item/item.py
- UserTicketRepository
- logging
- DevOpsAgentRight
- github/vulnerability_case/vulnerability_case.py
- CopyRead
- stand_in/exceptions/__init__.py
- DevOpsAgentService
- RequestStatusRepository
- VulnerabilityRepository
- RequestVoteService
- masking/catalog.py
- RequestState
- postgres/exceptions/__init__.py
- ToolRunner
- v1/copy/copy.py
- quality_report.py
- BudgetRepository
- code.py
- ContractService
- RequestStatusQuery
- IntakeRecord
- VulnerabilityCase
- SEInvalidModelException
- advisory/exceptions/__init__.py
- RequestWebhook
- service/request/exceptions/__init__.py
- audit_query.py
- CopyMcpServer
- RequestStatusConfig
- VulnerabilityCaseRouter
- intake_record/exceptions/__init__.py
- BudgetStatus
- erp_platform/api/app.py
- KpiFigure
- detail.py
- Runnable
- UserTicketService
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- StoreConfig
- AsyncRunnable
- storage/copy/exceptions/__init__.py
- McpServerEntry
- error_catalog.py
- budget_notice.py
- AssistantToolOutcome
- PaidCall
- assistant_mcp_server.py
- VulnerabilityCaseConfig
- usage_event.py
- public_request.py
- run_admission.py
- github/vulnerability_case.py
- BudgetService
- CopiesConfig
- GithubIssueDraft
- triage.py
- TriageTarget
- StandInHandler
- tool_catalog.py
- file
- rule_version.py
- AssistantToolCall
- UserFeatureItem
- audit_page.py
- ContextConfig
- tool.py
- Triage
- summary.py
- storage/platform/exceptions/__init__.py
- storage/request/exceptions/__init__.py
- codes
- devops_config.py
- TriageTargetsConfig
- SEInvalidEventEnvelopeException
- erp_models/exceptions/__init__.py
- contract_change.py
- records/request/status.py
- mask_region.py
- right_change.py
- fix.py
- kind_quality.py
- ticket/item/item.py
- request_costs_page.py
- codes
- devops_agent_read.py
- request_budget.py
- A2aAgent
- company_profile.py
- reach.py
- triage_summary.py
- vote/vote.py
- draft/draft.py
- kind_cost.py
- CostService
- BudgetsConfig
- feature/feature.py
- records/github/user/ticket/ticket.py
- triage_creation.py
- codes
- service/exceptions/__init__.py
- record_run
- notice_catalog.py
- RightsDecision
- records/github/vulnerability_case/exceptions/__init__.py
- field_validator
- PostgresServerConfig
- ConfigurationService
- .get
- LogContext
- errors/configuration/__init__.py
- SEInvalidReadRequestException
- vulnerability_case/item.py
- ProblemHandler
- RunCost
- sanitiser_catalog.py
- LoggingSetup
- service/agent/exceptions/__init__.py
- devops_agent_write.py
- installation_token/exceptions/__init__.py
- refresh/exceptions/__init__.py
- ReadRequest
- VulnerabilityCaseQuery
- VoteCasting
- intake_receipt.py
- BaseService
- BaseRepository
- operation_problem.py
- exceptions/errors/__init__.py
- MaskedScreenshot
- TriageTimeLeft
- SEJsonLinesFileError
- ConfigSection
- platform_config.py
- RequestCosts
- PostgresConnection
- EnvironmentOverrides
- security_term_catalog.py
- cursor_page.py
- run_cost.py
- github/read/exceptions/__init__.py
- request_costs.py
- AppConfigLoader
- PostgresBinaries
- storage/agent/exceptions/__init__.py
- StandInRoute
- user_context_exceptions.py
- GithubSubIssueLink
- bug_or_feature_request.py
- intake_submission.py
- SEConfigurationInvalidError
- storage/spend/exceptions/__init__.py
- BugOrFeatureRequest
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- list_requests
- quality_config.py
- texts
- SEAccessError
- SEServiceHealthInvalidStatus
- github/read/read.py
- SEHealthStatusInvalidStatus
- SEStandInServerError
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
- request_status
- tools
- devops/conf/app.yaml
- copies
- default
- SEInvalidOpaqueIdException
- SEIdempotencyKeyInvalidValue
- log_colors
- get_health
- SEProblemCatalogUnreadableError
- log_colors
- vulnerability_cases
- Severity
- console
- console
- console
- console
- synthetic.yaml
- synthetic_data_errors.py
- JsonLinesFormatter
- critical
- normal
- store
- sanitiser-patterns.yaml
- platform/conf/app.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 93 edges
2. `RequestService` - 81 edges
3. `FrozenErpModel` - 65 edges
4. `VulnerabilityCaseService` - 61 edges
5. `RequestStatusService` - 60 edges
6. `SEInvalidModelException` - 59 edges
7. `DevOpsAgentRun` - 57 edges
8. `DevOpsAgentService` - 46 edges
9. `ListPage` - 46 edges
10. `RequestStatus` - 45 edges

## Surprising Connections (you probably didn't know these)
- `A2aAgent` --uses--> `ToolOutcomeStatus`  [INFERRED]
  devops/src/erp_devops/api/a2a_agent/a2a_agent.py → models/src/erp_models/outputs/assistant_tool_outcome/enums.py
- `A2aAgent` --uses--> `AssistantToolCall`  [INFERRED]
  devops/src/erp_devops/api/a2a_agent/a2a_agent.py → models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py
- `AppFactory` --uses--> `AssistantToolCatalog`  [INFERRED]
  devops/src/erp_devops/api/app.py → models/src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py
- `AppFactory` --uses--> `DevOpsConfig`  [INFERRED]
  devops/src/erp_devops/api/app.py → models/src/erp_models/configuration/platform/devops_config/devops_config.py
- `AssistantMcpServer` --uses--> `ToolEffect`  [INFERRED]
  devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py → models/src/erp_models/catalogs/assistant/tool/enums.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (543 total, 357 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.03
Nodes (16): NoPayload, ErrorCatalog, CursorPage, HealthState, HealthStatus, ProblemDetails, AppFactory, get_contract_service() (+8 more)

### Community 1 - "CompanyContextService"
Cohesion: 0.04
Nodes (12): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, Problem, CompanyContextMiddleware, ProblemBuilder, ProblemResponse (+4 more)

### Community 2 - "erp_devops/api/app.py"
Cohesion: 0.04
Nodes (13): AppFactory, AssistantMcpServer, get_company(), AppLifespan, RoleGuard, BudgetsRouter, CopiesRouter, CostsRouter (+5 more)

### Community 3 - "typing"
Cohesion: 0.04
Nodes (16): FrozenErpModel, OpaqueId, EventEnvelope, IdempotencyKey, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException (+8 more)

### Community 4 - "Money"
Cohesion: 0.04
Nodes (13): UsageEvent, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost (+5 more)

### Community 5 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.05
Nodes (25): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseChange, VulnerabilityCaseCreation (+17 more)

### Community 6 - "erp_devops/api/dependencies.py"
Cohesion: 0.04
Nodes (15): get_audit_service(), get_budget_service(), get_devops_agent_service(), get_health_service(), get_logger(), get_request_service(), get_user_feature_service(), get_user_ticket_service() (+7 more)

### Community 7 - "RequestService"
Cohesion: 0.04
Nodes (3): RequestService, IntakeSubmission, RequestItem

### Community 8 - "OutboxStore"
Cohesion: 0.04
Nodes (7): RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 9 - "re"
Cohesion: 0.05
Nodes (15): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+7 more)

### Community 10 - "YamlCatalog"
Cohesion: 0.05
Nodes (14): RefusalCatalog, RefusalCode, YamlCatalog, PolicyEffect, RefusalReason, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+6 more)

### Community 11 - "VulnerabilityCaseService"
Cohesion: 0.05
Nodes (5): VulnerabilityDeadlineAlertJobFactory, VulnerabilityCaseService, VulnerabilityDeadlineAlertJob, Clock, VulnerabilityCaseItem

### Community 12 - "StandInServer"
Cohesion: 0.04
Nodes (7): HelperFactory, PostgresTestServerFactory, StandInServerFactory, LogCapture, TestingPlugin, PostgresTestServer, StandInServer

### Community 15 - "AuditEntry"
Cohesion: 0.06
Nodes (11): AuditEntry, SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest (+3 more)

### Community 16 - "DevOpsAgentRepository"
Cohesion: 0.04
Nodes (5): EvaluationSetBuilder, KpiCalculator, QualityService, DevOpsAgentRepository, QualityConfig

### Community 17 - "RequestNotice"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 18 - "CopyService"
Cohesion: 0.06
Nodes (8): CopyService, Masker, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository, CopyState

### Community 19 - "synthetic/exceptions/__init__.py"
Cohesion: 0.06
Nodes (17): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+9 more)

### Community 20 - "pydantic"
Cohesion: 0.07
Nodes (14): UserIssueService, UserFeatureService, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError, UserFeatureLabel (+6 more)

### Community 21 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 22 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 23 - "ListPage"
Cohesion: 0.06
Nodes (8): PagedService, SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage, IssueFilter

### Community 24 - "EvaluationCase"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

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

### Community 29 - "UserTicketRepository"
Cohesion: 0.07
Nodes (3): UserTicketRepository, GithubIssueQuery, ReadIssue

### Community 30 - "logging"
Cohesion: 0.13
Nodes (7): AuditingService, BaseService, BaseRepository, JsonLinesRepository, AuditRepository, ConfigurationRepository, EntityOperations

### Community 31 - "DevOpsAgentRight"
Cohesion: 0.07
Nodes (7): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 32 - "github/vulnerability_case/vulnerability_case.py"
Cohesion: 0.07
Nodes (22): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+14 more)

### Community 33 - "CopyRead"
Cohesion: 0.07
Nodes (9): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+1 more)

### Community 34 - "stand_in/exceptions/__init__.py"
Cohesion: 0.08
Nodes (15): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod (+7 more)

### Community 35 - "DevOpsAgentService"
Cohesion: 0.07
Nodes (7): DevOpsAgentService, ActorRole, AuditDecision, AuditKind, AgentPermission, RightAction, RightChange

### Community 37 - "VulnerabilityRepository"
Cohesion: 0.08
Nodes (3): VulnerabilityRepository, GithubAdvisory, GithubAdvisoryDraft

### Community 38 - "RequestVoteService"
Cohesion: 0.06
Nodes (4): RequestVoteService, RequestVoteRepository, VoteState, RequestVote

### Community 39 - "masking/catalog.py"
Cohesion: 0.07
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 40 - "RequestState"
Cohesion: 0.09
Nodes (11): RequestKind, RequestState, SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease (+3 more)

### Community 41 - "postgres/exceptions/__init__.py"
Cohesion: 0.08
Nodes (14): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+6 more)

### Community 42 - "ToolRunner"
Cohesion: 0.09
Nodes (3): ToolRunner, ToolEffect, AssistantTool

### Community 43 - "v1/copy/copy.py"
Cohesion: 0.07
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 44 - "quality_report.py"
Cohesion: 0.08
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 45 - "BudgetRepository"
Cohesion: 0.06
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 46 - "code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 47 - "ContractService"
Cohesion: 0.09
Nodes (3): ContractChange, ContractReport, ContractService

### Community 48 - "RequestStatusQuery"
Cohesion: 0.08
Nodes (5): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, RequestStatusQuery

### Community 49 - "IntakeRecord"
Cohesion: 0.06
Nodes (3): RequestRepository, IntakeRecord, IntakeRecordQuery

### Community 50 - "VulnerabilityCase"
Cohesion: 0.07
Nodes (5): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError, VulnerabilityCaseRepository, VulnerabilityCase

### Community 51 - "SEInvalidModelException"
Cohesion: 0.07
Nodes (10): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidModelException, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException (+2 more)

### Community 52 - "advisory/exceptions/__init__.py"
Cohesion: 0.07
Nodes (8): SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 53 - "RequestWebhook"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 54 - "service/request/exceptions/__init__.py"
Cohesion: 0.08
Nodes (16): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestStatusError, SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError (+8 more)

### Community 55 - "audit_query.py"
Cohesion: 0.10
Nodes (9): AuditQuery, SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil (+1 more)

### Community 57 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 59 - "intake_record/exceptions/__init__.py"
Cohesion: 0.09
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 60 - "BudgetStatus"
Cohesion: 0.10
Nodes (9): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 61 - "erp_platform/api/app.py"
Cohesion: 0.08
Nodes (3): ProblemHandler, SEProblemError, SEProblemUnknownCodeError

### Community 62 - "KpiFigure"
Cohesion: 0.09
Nodes (8): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure, KpiName

### Community 63 - "detail.py"
Cohesion: 0.10
Nodes (9): UserTicketDetail, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState (+1 more)

### Community 64 - "Runnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 65 - "UserTicketService"
Cohesion: 0.08
Nodes (7): get_draft(), get_user_ticket(), list_user_tickets(), UserTicketService, UserLabel, UserTicketLabel, TicketDraft

### Community 66 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 67 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 68 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 69 - "StoreConfig"
Cohesion: 0.08
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 70 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 71 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.07
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 72 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 73 - "error_catalog.py"
Cohesion: 0.10
Nodes (10): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle (+2 more)

### Community 74 - "budget_notice.py"
Cohesion: 0.11
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 75 - "AssistantToolOutcome"
Cohesion: 0.10
Nodes (8): AssistantToolOutcome, ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException

### Community 76 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 78 - "VulnerabilityCaseConfig"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths, VulnerabilityCaseConfig

### Community 79 - "usage_event.py"
Cohesion: 0.10
Nodes (8): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant

### Community 80 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 81 - "run_admission.py"
Cohesion: 0.11
Nodes (8): AdmissionDecision, SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind, RunAdmission

### Community 82 - "github/vulnerability_case.py"
Cohesion: 0.11
Nodes (10): SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError, SEVulnerabilityCaseNotFoundError, SEVulnerabilityCaseReportNotDueError, SEVulnerabilityCaseTransitionError (+2 more)

### Community 84 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 85 - "GithubIssueDraft"
Cohesion: 0.09
Nodes (7): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 86 - "triage.py"
Cohesion: 0.13
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 87 - "TriageTarget"
Cohesion: 0.13
Nodes (7): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget

### Community 89 - "tool_catalog.py"
Cohesion: 0.10
Nodes (5): SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, AssistantToolCatalog

### Community 90 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 92 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 93 - "AssistantToolCall"
Cohesion: 0.13
Nodes (7): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, AssistantToolCall

### Community 95 - "UserFeatureItem"
Cohesion: 0.13
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 96 - "audit_page.py"
Cohesion: 0.13
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 97 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 98 - "tool.py"
Cohesion: 0.13
Nodes (6): SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod, SEAssistantToolInvalidName, SEAssistantToolInvalidPath, SEAssistantToolInvalidRoles, SEInvalidAssistantToolException

### Community 100 - "summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 101 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.09
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 102 - "storage/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (10): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError (+2 more)

### Community 103 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 104 - "devops_config.py"
Cohesion: 0.15
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 105 - "TriageTargetsConfig"
Cohesion: 0.15
Nodes (6): SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical, SETriageTargetsConfigInvalidHigh, SETriageTargetsConfigInvalidLow, SETriageTargetsConfigInvalidNormal, TriageTargetsConfig

### Community 106 - "SEInvalidEventEnvelopeException"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 107 - "erp_models/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEError, SEException, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEOperationNotSupportedError, SEOutboxError (+2 more)

### Community 108 - "contract_change.py"
Cohesion: 0.12
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 109 - "records/request/status.py"
Cohesion: 0.16
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 110 - "mask_region.py"
Cohesion: 0.14
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 111 - "right_change.py"
Cohesion: 0.13
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 112 - "fix.py"
Cohesion: 0.13
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 113 - "kind_quality.py"
Cohesion: 0.14
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 114 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 115 - "request_costs_page.py"
Cohesion: 0.14
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 116 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 117 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 118 - "request_budget.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 120 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 121 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 122 - "triage_summary.py"
Cohesion: 0.14
Nodes (6): TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 123 - "vote/vote.py"
Cohesion: 0.15
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 124 - "draft/draft.py"
Cohesion: 0.15
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 125 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 127 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 128 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 129 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 130 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 131 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 132 - "service/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 133 - "record_run"
Cohesion: 0.19
Nodes (6): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 134 - "notice_catalog.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 135 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 136 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 142 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 143 - "SEInvalidReadRequestException"
Cohesion: 0.13
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 144 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 148 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 150 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 151 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 152 - "installation_token/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 153 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 156 - "VoteCasting"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 157 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 160 - "operation_problem.py"
Cohesion: 0.19
Nodes (6): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError

### Community 161 - "exceptions/errors/__init__.py"
Cohesion: 0.19
Nodes (7): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 162 - "MaskedScreenshot"
Cohesion: 0.14
Nodes (3): SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskedScreenshot

### Community 163 - "TriageTimeLeft"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 165 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 166 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 167 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 172 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 173 - "cursor_page.py"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 174 - "run_cost.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 175 - "github/read/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 176 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 179 - "storage/agent/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 182 - "user_context_exceptions.py"
Cohesion: 0.22
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 183 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 185 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 186 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 189 - "SEConfigurationInvalidError"
Cohesion: 0.23
Nodes (4): SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError

### Community 190 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 194 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 195 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 196 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 200 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 201 - "SEAccessError"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 204 - "github/read/read.py"
Cohesion: 0.31
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 206 - "SEStandInServerError"
Cohesion: 0.27
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 208 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, high (+1 more)

### Community 209 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 210 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 211 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 212 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 214 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 215 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 216 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 217 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 218 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 219 - "request_status"
Cohesion: 0.25
Nodes (8): request_status, notice_catalog_path, notices_path, statuses_path, studied_label, vote_threshold, votes_path, webhooks_path

### Community 220 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 221 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs

### Community 222 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 223 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 226 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 229 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 230 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 234 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 235 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 236 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 237 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 238 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 241 - "critical"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, critical

### Community 242 - "normal"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, normal

### Community 243 - "store"
Cohesion: 0.50
Nodes (4): store, audit_path, rights_path, runs_path

## Knowledge Gaps
- **357 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `erp_devops/api/app.py`, `typing`, `erp_devops/api/dependencies.py`, `RequestService`, `VulnerabilityCaseService`, `.get`, `DevOpsAgentRun`, `ConfigurationService`, `RequestStatusService`, `DevOpsAgentRepository`, `CopyService`, `RunCost`, `pydantic`, `ListPage`, `MaskedCopy`, `logging`, `DevOpsAgentService`, `RequestStatusRepository`, `VulnerabilityRepository`, `RequestVoteService`, `quality_report.py`, `BudgetRepository`, `ContractService`, `VulnerabilityCase`, `UserTicketService`, `BudgetService`, `._unsupported`, `storage/platform/exceptions/__init__.py`, `CostService`?**
  _High betweenness centrality (0.090) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.029443173150266972 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `NoPayload`, `erp_devops/api/app.py`, `triage_creation.py`, `erp_devops/api/dependencies.py`, `VulnerabilityCaseService`, `pydantic`, `sanitiser_catalog.py`, `ListPage`, `PageFilter`, `UserTicketRepository`, `MaskedScreenshot`, `TriageTimeLeft`, `VulnerabilityRepository`, `RequestState`, `security_term_catalog.py`, `IntakeRecord`, `GithubSubIssueLink`, `UserTicketService`, `GithubAppConfig`, `IntakeConfig`, `list_requests`, `GithubIssueDraft`, `TriageTarget`, `._unsupported`, `Triage`, `TriageTargetsConfig`, `Severity`, `reach.py`, `triage_summary.py`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 38 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 38 INFERRED edges - model-reasoned connections that need verification._
- **Should `CompanyContextService` be split into smaller, more focused modules?**
  _Cohesion score 0.035527082119976704 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `typing` to `NoPayload`, `CompanyContextService`, `Money`, `RightsDecision`, `re`, `YamlCatalog`, `synthetic/exceptions/__init__.py`, `schema/problem/exceptions/__init__.py`, `logging`, `ToolRunner`, `cursor_page.py`, `code.py`, `ContractService`, `SEInvalidModelException`, `error_catalog.py`, `AssistantToolOutcome`, `PaidCall`, `usage_event.py`, `rule_version.py`, `AssistantToolCall`, `ContextConfig`, `tool.py`, `contract_change.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._