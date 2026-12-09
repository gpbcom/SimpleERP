# Graph Report - backend

## Corpus Check
- 958 files · ~183,880 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 7990 nodes · 16900 edges · 598 communities (195 shown, 403 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 967 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- erp_devops/api/app.py
- typing
- RequestService
- run_problem.py
- ListPage
- VulnerabilityCaseService
- RequestStatusService
- erp_platform/api/app.py
- BudgetStatus
- statuses
- CompanyId
- UserContext
- service/request/request.py
- AuditEntry
- company_votes
- StandInServer
- erp_devops/api/dependencies.py
- DevOpsAgentService
- RequestStatusRepository
- github_event.py
- detail.py
- TriageTarget
- RequestNotice
- devops_agent_run.py
- request/item/item.py
- ContractService
- ErrorCatalog
- RequestStatusConfig
- DevOpsAgentRun
- intake_submission.py
- FactoryOffer
- ConfigurationService
- RequestWebhook
- OutboxStore
- DevOpsAgentRepository
- code.py
- MeteringServerRepository
- Runnable
- AsyncRunnable
- CountryPack
- RequestContext
- RequestState
- CompanyContextService
- intake_record/exceptions/__init__.py
- UserTicketRepository
- FrozenErpModel
- synthetic/exceptions/__init__.py
- records/request/status.py
- postgres/exceptions/__init__.py
- AssistantTool
- masking/exceptions/__init__.py
- country/exceptions/__init__.py
- exceptions/errors/__init__.py
- OutboxRelay
- CopyRefreshJob
- DevOpsAgentRight
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- schema/problem/exceptions/__init__.py
- quality_report.py
- SEInvalidVulnerabilityCaseException
- AssistantToolOutcome
- factory_offer.py
- VulnerabilityCaseConfig
- issue/exceptions/__init__.py
- PaidCall
- public_request.py
- frozen_erp_model.py
- VulnerabilityCaseRouter
- CopiesConfig
- SEInvalidModelException
- assistant_mcp_server.py
- stand_in/exceptions/__init__.py
- RequestRepository
- VulnerabilityRepository
- CopyState
- evaluation_case.py
- file
- devops_config.py
- rule_version.py
- triage.py
- ProblemDetails
- AssistantToolCall
- health
- MaskedCopy
- ContextConfig
- run_cost.py
- CopyMcpServer
- BudgetRepository
- tool.py
- UsageEvent
- EvaluationCase
- Triage
- kpi_figure.py
- CopyRead
- codes
- mask_region.py
- right_change.py
- kind_quality.py
- draft/draft.py
- ticket/item/item.py
- StandInRoute
- codes
- KpiCalculator
- devops_agent_read.py
- masked_copy.py
- request_budget.py
- VulnerabilityCaseFix
- LogCapture
- company_profile.py
- reach.py
- error_code_entry.py
- advisory/exceptions/__init__.py
- VulnerabilityCaseCreation
- McpServerEntry
- comment.py
- rating.py
- kind_cost.py
- SyntheticCatalog
- erp_testing/postgres/postgres_test_server.py
- CopiesRouter
- BudgetsConfig
- feature/feature.py
- records/github/user/ticket/ticket.py
- triage_creation.py
- SEInvalidUserFeatureItemException
- codes
- record_run
- Masker
- notice_catalog.py
- SEInvalidStoreConfigException
- RightsDecision
- erp_models/exceptions/__init__.py
- SEInvalidPostgresServerConfigException
- synthetic_user.py
- RequestBudget
- storage/copy/exceptions/__init__.py
- GithubAdvisory
- LogContext
- SEInvalidReadRequestException
- vulnerability_case/item.py
- SEAssistantToolCatalogInvalidExcluded
- sanitiser_catalog.py
- copy/read/read.py
- records/github/vulnerability_case/exceptions/__init__.py
- budget_notice.py
- requests/github/vulnerability_case/exceptions/__init__.py
- audit_query.py
- AuditQuery
- ._respond
- service/agent/exceptions/__init__.py
- devops_agent_write.py
- installation_token/exceptions/__init__.py
- refresh/exceptions/__init__.py
- VulnerabilityCaseQuery
- intake_receipt.py
- EvaluationSetBuilder
- QualityConfig
- RequestVote
- opaque_id.py
- TriageTimeLeft
- SEInvalidVulnerabilityCaseChangeException
- SEInvalidStandInAnswerException
- BaseService
- BaseRepository
- SEJsonLinesFileError
- storage/request/exceptions/__init__.py
- platform_config.py
- RequestCosts
- SECopyStorageUnreadableError
- storage/platform/exceptions/__init__.py
- SERequestStatusStorageError
- security_term_catalog.py
- error_catalog/exceptions/__init__.py
- page_filter_exceptions.py
- github/read/exceptions/__init__.py
- request_costs.py
- Settlement
- AppConfigLoader
- .get
- AuditPage
- SEVulnerabilityCaseStorageError
- mcp_config.py
- SECursorPageInvalidItems
- PageFilter
- .validate_rules
- ReadIssue
- vote_casting/exceptions/__init__.py
- user_context_exceptions.py
- GithubSubIssueLink
- vote/vote.py
- audit_page.py
- request_costs_page.py
- EnvironmentOverrides
- triage_targets
- storage/spend/exceptions/__init__.py
- RequestFilter
- SEMaskedScreenshotInvalidPngBase64
- budget_check.py
- SEReservationInvalidReservationId
- RequestCostsPage
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- list_requests
- erp_platform/api/dependencies.py
- devops/conf/app.yaml
- request_status
- texts
- SECommentPostingInvalidText
- SEOfferChoosingInvalidChoice
- SERatingGivingInvalidRating
- SERequestVotePageInvalidNewThisMonth
- SEUtcTimestampInvalidInstant
- Runnable
- GithubAdvisoryChange
- SEHealthStatusInvalidStatus
- ConfigSection
- GithubAdvisoryDraft
- TriageState
- file
- file
- json
- entries
- file
- file
- json
- github
- intake
- tools
- copies
- default
- SEConfigSectionInvalidKey
- log_colors
- log_colors
- vulnerability_cases
- list_audit
- console
- console
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- low
- ToolEffect
- VoteState
- sanitiser-patterns.yaml
- platform/conf/app.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 93 edges
2. `RequestStatusService` - 88 edges
3. `RequestService` - 81 edges
4. `FrozenErpModel` - 65 edges
5. `VulnerabilityCaseService` - 61 edges
6. `SEInvalidModelException` - 59 edges
7. `DevOpsAgentRun` - 57 edges
8. `RequestStatusRepository` - 47 edges
9. `DevOpsAgentService` - 46 edges
10. `ListPage` - 46 edges

## Surprising Connections (you probably didn't know these)
- `A2aAgent` --uses--> `ToolOutcomeStatus`  [INFERRED]
  devops/src/erp_devops/api/a2a_agent/a2a_agent.py → models/src/erp_models/outputs/assistant_tool_outcome/enums.py
- `A2aAgent` --uses--> `AssistantToolCall`  [INFERRED]
  devops/src/erp_devops/api/a2a_agent/a2a_agent.py → models/src/erp_models/schema/requests/assistant/tool_call/tool_call.py
- `AppFactory` --uses--> `DevOpsConfig`  [INFERRED]
  devops/src/erp_devops/api/app.py → models/src/erp_models/configuration/platform/devops_config/devops_config.py
- `AssistantMcpServer` --uses--> `ToolEffect`  [INFERRED]
  devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py → models/src/erp_models/catalogs/assistant/tool/enums.py
- `AssistantMcpServer` --uses--> `ToolOutcomeStatus`  [INFERRED]
  devops/src/erp_devops/api/assistant_mcp_server/assistant_mcp_server.py → models/src/erp_models/outputs/assistant_tool_outcome/enums.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (598 total, 403 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.02
Nodes (15): UserIssueService, UserFeatureService, UserTicketService, VulnerabilityCaseRepository, NoPayload, UserFeatureLabel, UserTicketLabel, IssueFilter (+7 more)

### Community 1 - "erp_devops/api/app.py"
Cohesion: 0.03
Nodes (22): A2aAgent, AppFactory, AssistantMcpServer, AppLifespan, RoleGuard, ToolRunner, BudgetsRouter, CostsRouter (+14 more)

### Community 2 - "typing"
Cohesion: 0.07
Nodes (13): AuditingService, BaseService, CopyService, CopyRefreshJobFactory, HealthDataGuard, BaseRepository, JsonLinesRepository, CompanySourceRepository (+5 more)

### Community 3 - "RequestService"
Cohesion: 0.04
Nodes (8): RequestService, GithubIssueDraft, UserLabel, IntakeRecord, MaskedScreenshot, IntakeRoute, IntakeSubmission, RequestItem

### Community 4 - "run_problem.py"
Cohesion: 0.04
Nodes (30): OperationProblemHandler, ProblemHandler, ReadProblemHandler, SEVulnerabilityCaseAdvisoryError, SEVulnerabilityCaseDisclosureBeforeFixError, SEVulnerabilityCaseDuplicateError, SEVulnerabilityCaseError, SEVulnerabilityCaseLockedError (+22 more)

### Community 5 - "ListPage"
Cohesion: 0.04
Nodes (12): PagedService, RequestVoteService, RequestVoteRepository, Clock, SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor (+4 more)

### Community 6 - "VulnerabilityCaseService"
Cohesion: 0.06
Nodes (10): VulnerabilityCaseService, VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCase (+2 more)

### Community 7 - "RequestStatusService"
Cohesion: 0.04
Nodes (7): RequestStatusService, IntakeRecordQuery, NoticeChannel, NoticeKind, RequestStatus, CommentPosting, RatingGiving

### Community 8 - "erp_platform/api/app.py"
Cohesion: 0.04
Nodes (9): HealthState, HealthStatus, AppFactory, ProblemHandler, get_health(), HealthService, ProblemService, RequestContextStore (+1 more)

### Community 9 - "BudgetStatus"
Cohesion: 0.05
Nodes (17): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+9 more)

### Community 10 - "statuses"
Cohesion: 0.06
Nodes (18): add_comment(), choose_factory_offer(), factory_offer(), get_status(), list_comments(), notices(), offer_factory(), rate() (+10 more)

### Community 11 - "CompanyId"
Cohesion: 0.05
Nodes (12): CompanyId, PostgresServerConfig, SyntheticCompany, SyntheticUser, SyntheticCompanyContext, HelperFactory, PostgresTestServerFactory, StandInServerFactory (+4 more)

### Community 12 - "UserContext"
Cohesion: 0.05
Nodes (16): RefusalCatalog, PolicyEffect, RefusalReason, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef (+8 more)

### Community 13 - "service/request/request.py"
Cohesion: 0.07
Nodes (13): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadNoViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError (+5 more)

### Community 14 - "AuditEntry"
Cohesion: 0.06
Nodes (11): AuditEntry, SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest (+3 more)

### Community 15 - "company_votes"
Cohesion: 0.06
Nodes (13): cast(), company_votes(), public(), withdraw(), SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit (+5 more)

### Community 16 - "StandInServer"
Cohesion: 0.05
Nodes (6): HttpMethod, StandInAnswer, StandInRequest, StandInHttpServer, StandInServer, StandInHandler

### Community 17 - "erp_devops/api/dependencies.py"
Cohesion: 0.06
Nodes (17): get_audit_service(), get_budget_service(), get_company(), get_devops_agent_service(), get_health_service(), get_logger(), get_request_service(), get_request_status_service() (+9 more)

### Community 18 - "DevOpsAgentService"
Cohesion: 0.05
Nodes (11): DevOpsAgentService, ReadTarget, WorkKind, WriteKind, ActorRole, AuditDecision, AuditKind, AgentPermission (+3 more)

### Community 19 - "RequestStatusRepository"
Cohesion: 0.04
Nodes (3): RequestStatusRepository, RequestComment, RequestRating

### Community 20 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 21 - "detail.py"
Cohesion: 0.06
Nodes (13): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage (+5 more)

### Community 22 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 23 - "RequestNotice"
Cohesion: 0.08
Nodes (14): SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason (+6 more)

### Community 24 - "devops_agent_run.py"
Cohesion: 0.08
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 25 - "request/item/item.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 26 - "ContractService"
Cohesion: 0.07
Nodes (5): ContractChange, ContractReport, ContractChangeKind, CursorPage, ContractService

### Community 27 - "ErrorCatalog"
Cohesion: 0.05
Nodes (5): ErrorCatalog, ContractRepository, SEProblemCatalogError, SEProblemCatalogUnreadableError, ProblemRepository

### Community 28 - "RequestStatusConfig"
Cohesion: 0.08
Nodes (12): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+4 more)

### Community 30 - "intake_submission.py"
Cohesion: 0.07
Nodes (11): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples (+3 more)

### Community 31 - "FactoryOffer"
Cohesion: 0.06
Nodes (9): OfferChoice, SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest, RequestOfferChoice, OfferChoosing (+1 more)

### Community 32 - "ConfigurationService"
Cohesion: 0.05
Nodes (6): ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError, ConfigurationRepository

### Community 33 - "RequestWebhook"
Cohesion: 0.08
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 34 - "OutboxStore"
Cohesion: 0.06
Nodes (6): OpaqueId, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId, OutboxStore, SqliteOutboxStore

### Community 35 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (6): DevOpsAgentRepository, SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 36 - "code.py"
Cohesion: 0.09
Nodes (12): RefusalCode, SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason (+4 more)

### Community 37 - "MeteringServerRepository"
Cohesion: 0.06
Nodes (3): MeteringClient, MeteringServerRepository, UsageEventWriter

### Community 38 - "Runnable"
Cohesion: 0.06
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 39 - "AsyncRunnable"
Cohesion: 0.06
Nodes (5): RunnableFactory, VulnerabilityDeadlineAlertJobFactory, VulnerabilityDeadlineAlertJob, AsyncRunnable, BaseRunnable

### Community 40 - "CountryPack"
Cohesion: 0.06
Nodes (6): CountryPack, CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, CountryRules, CountryPackRepository

### Community 41 - "RequestContext"
Cohesion: 0.07
Nodes (5): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, CompanyContextMiddleware

### Community 42 - "RequestState"
Cohesion: 0.09
Nodes (11): RequestKind, RequestState, SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease (+3 more)

### Community 43 - "CompanyContextService"
Cohesion: 0.07
Nodes (6): Problem, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, CompanyContextService

### Community 44 - "intake_record/exceptions/__init__.py"
Cohesion: 0.07
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 46 - "FrozenErpModel"
Cohesion: 0.09
Nodes (11): FrozenErpModel, EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException (+3 more)

### Community 47 - "synthetic/exceptions/__init__.py"
Cohesion: 0.09
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+6 more)

### Community 48 - "records/request/status.py"
Cohesion: 0.10
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 49 - "postgres/exceptions/__init__.py"
Cohesion: 0.09
Nodes (10): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+2 more)

### Community 51 - "masking/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 52 - "country/exceptions/__init__.py"
Cohesion: 0.09
Nodes (12): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+4 more)

### Community 53 - "exceptions/errors/__init__.py"
Cohesion: 0.09
Nodes (16): SEError, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError (+8 more)

### Community 54 - "OutboxRelay"
Cohesion: 0.07
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 55 - "CopyRefreshJob"
Cohesion: 0.08
Nodes (7): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError, CopyRefreshJob

### Community 56 - "DevOpsAgentRight"
Cohesion: 0.10
Nodes (7): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 57 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 58 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 59 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 60 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.10
Nodes (9): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+1 more)

### Community 61 - "quality_report.py"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 62 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.08
Nodes (18): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy, SEVulnerabilityCaseInvalidClosedAt, SEVulnerabilityCaseInvalidConfirmedAt, SEVulnerabilityCaseInvalidDisclosedAt, SEVulnerabilityCaseInvalidEarlyWarningSentAt (+10 more)

### Community 63 - "AssistantToolOutcome"
Cohesion: 0.10
Nodes (8): AssistantToolOutcome, ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException

### Community 64 - "factory_offer.py"
Cohesion: 0.10
Nodes (8): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException

### Community 65 - "VulnerabilityCaseConfig"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths, VulnerabilityCaseConfig

### Community 66 - "issue/exceptions/__init__.py"
Cohesion: 0.08
Nodes (7): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, GithubIssueQuery

### Community 67 - "PaidCall"
Cohesion: 0.12
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 68 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 69 - "frozen_erp_model.py"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 71 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 72 - "SEInvalidModelException"
Cohesion: 0.10
Nodes (8): SEException, SEInvalidModelException, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 74 - "stand_in/exceptions/__init__.py"
Cohesion: 0.10
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 77 - "CopyState"
Cohesion: 0.11
Nodes (7): CopyState, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 78 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 79 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 80 - "devops_config.py"
Cohesion: 0.13
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 81 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 82 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 83 - "ProblemDetails"
Cohesion: 0.11
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 84 - "AssistantToolCall"
Cohesion: 0.13
Nodes (7): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, AssistantToolCall

### Community 86 - "health"
Cohesion: 0.09
Nodes (5): health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 88 - "ContextConfig"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 89 - "run_cost.py"
Cohesion: 0.13
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 91 - "BudgetRepository"
Cohesion: 0.12
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 92 - "tool.py"
Cohesion: 0.13
Nodes (6): SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod, SEAssistantToolInvalidName, SEAssistantToolInvalidPath, SEAssistantToolInvalidRoles, SEInvalidAssistantToolException

### Community 93 - "UsageEvent"
Cohesion: 0.13
Nodes (7): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent

### Community 96 - "kpi_figure.py"
Cohesion: 0.13
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 98 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 99 - "mask_region.py"
Cohesion: 0.14
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 100 - "right_change.py"
Cohesion: 0.13
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 101 - "kind_quality.py"
Cohesion: 0.14
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 102 - "draft/draft.py"
Cohesion: 0.14
Nodes (6): TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 103 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 104 - "StandInRoute"
Cohesion: 0.11
Nodes (6): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath, StandInRoute

### Community 105 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 106 - "KpiCalculator"
Cohesion: 0.11
Nodes (3): KpiCalculator, KpiFigure, KpiName

### Community 107 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 108 - "masked_copy.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 109 - "request_budget.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 110 - "VulnerabilityCaseFix"
Cohesion: 0.12
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 112 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 113 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 114 - "error_code_entry.py"
Cohesion: 0.16
Nodes (6): ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 115 - "advisory/exceptions/__init__.py"
Cohesion: 0.14
Nodes (8): SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 116 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 117 - "McpServerEntry"
Cohesion: 0.16
Nodes (5): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 118 - "comment.py"
Cohesion: 0.15
Nodes (5): SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 119 - "rating.py"
Cohesion: 0.15
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 120 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 124 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 125 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 126 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 127 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 128 - "SEInvalidUserFeatureItemException"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 129 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 130 - "record_run"
Cohesion: 0.19
Nodes (6): authorise_read(), change_right(), get_run(), list_rights(), list_runs(), record_run()

### Community 132 - "notice_catalog.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 133 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 134 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 135 - "erp_models/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 136 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.13
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 137 - "synthetic_user.py"
Cohesion: 0.15
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 139 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.14
Nodes (5): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError

### Community 142 - "SEInvalidReadRequestException"
Cohesion: 0.13
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 143 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 145 - "SEAssistantToolCatalogInvalidExcluded"
Cohesion: 0.15
Nodes (4): SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException

### Community 146 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 147 - "copy/read/read.py"
Cohesion: 0.22
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 148 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 150 - "budget_notice.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 151 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity, SEVulnerabilityCaseQueryInvalidState, SEVulnerabilityCaseQueryInvalidView

### Community 152 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 155 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 156 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 157 - "installation_token/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 158 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 160 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 162 - "QualityConfig"
Cohesion: 0.15
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 164 - "opaque_id.py"
Cohesion: 0.16
Nodes (5): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 165 - "TriageTimeLeft"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 167 - "SEInvalidVulnerabilityCaseChangeException"
Cohesion: 0.16
Nodes (4): SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity

### Community 168 - "SEInvalidStandInAnswerException"
Cohesion: 0.16
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 172 - "SEJsonLinesFileError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 173 - "storage/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError, SERequestVoteRecordUnreadableError, SERequestVoteStorageError

### Community 174 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 178 - "storage/platform/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEAuditRecordUnreadableError, SEAuditStorageError, SEConfigurationFileUnreadableError, SEConfigurationStorageError

### Community 179 - "SERequestStatusStorageError"
Cohesion: 0.17
Nodes (7): SERequestCommentRecordUnreadableError, SERequestNoticeRecordUnreadableError, SERequestOfferChoiceRecordUnreadableError, SERequestRatingRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestStatusStorageError, SERequestWebhookRecordUnreadableError

### Community 180 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 181 - "error_catalog/exceptions/__init__.py"
Cohesion: 0.18
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 182 - "page_filter_exceptions.py"
Cohesion: 0.25
Nodes (6): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 183 - "github/read/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 185 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 186 - "Settlement"
Cohesion: 0.21
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 191 - "SEVulnerabilityCaseStorageError"
Cohesion: 0.18
Nodes (3): SEVulnerabilityCaseRecordUnreadableError, SEVulnerabilityCaseStorageError, SEVulnerabilityNoticeRecordUnreadableError

### Community 192 - "mcp_config.py"
Cohesion: 0.19
Nodes (3): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig

### Community 193 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 195 - ".validate_rules"
Cohesion: 0.13
Nodes (5): SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseStateMismatch

### Community 197 - "vote_casting/exceptions/__init__.py"
Cohesion: 0.20
Nodes (3): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest

### Community 199 - "user_context_exceptions.py"
Cohesion: 0.22
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 200 - "GithubSubIssueLink"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 202 - "vote/vote.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 204 - "audit_page.py"
Cohesion: 0.29
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 205 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 208 - "triage_targets"
Cohesion: 0.15
Nodes (13): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release (+5 more)

### Community 209 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 210 - "RequestFilter"
Cohesion: 0.22
Nodes (5): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState, RequestFilter

### Community 212 - "budget_check.py"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 213 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 215 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 216 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 217 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 218 - "erp_platform/api/dependencies.py"
Cohesion: 0.24
Nodes (4): get_contract_service(), get_health_service(), get_logger(), get_problem_service()

### Community 219 - "devops/conf/app.yaml"
Cohesion: 0.18
Nodes (10): budgets, default_turn_limit, turn_limits, warning_thresholds_pct, quality, min_runs, store, audit_path (+2 more)

### Community 220 - "request_status"
Cohesion: 0.18
Nodes (11): request_status, comments_path, notice_catalog_path, notices_path, offer_choices_path, ratings_path, statuses_path, studied_label (+3 more)

### Community 221 - "texts"
Cohesion: 0.18
Nodes (10): ai_disclosure, texts, declined, factory-offer, factory-offer-reason, planned, received, shipped (+2 more)

### Community 236 - "TriageState"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

### Community 237 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 238 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 239 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 240 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 242 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 243 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 244 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 245 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 246 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 247 - "tools"
Cohesion: 0.25
Nodes (7): excluded, tools, effect, method, name, path, roles

### Community 250 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 251 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 253 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 254 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 255 - "vulnerability_cases"
Cohesion: 0.33
Nodes (6): vulnerability_cases, alert_before_h, alert_interval_s, cases_path, disclosure_delay_days, notices_path

### Community 258 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 259 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 260 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 261 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 262 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

### Community 265 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **403 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `erp_devops/api/app.py`, `typing`, `RequestService`, `ListPage`, `VulnerabilityCaseService`, `RequestStatusService`, `erp_platform/api/app.py`, `RequestBudget`, `GithubAdvisory`, `erp_devops/api/dependencies.py`, `DevOpsAgentService`, `RequestStatusRepository`, `ContractService`, `ErrorCatalog`, `ConfigurationService`, `DevOpsAgentRepository`, `FrozenErpModel`, `VulnerabilityRepository`, `ProblemDetails`, `BudgetRepository`?**
  _High betweenness centrality (0.087) - this node is a cross-community bridge._
- **Are the 30 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 30 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.01795185638514892 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `NoPayload`, `erp_devops/api/app.py`, `ListPage`, `RequestStatusService`, `service/request/request.py`, `erp_devops/api/dependencies.py`, `sanitiser_catalog.py`, `TriageTarget`, `TriageTimeLeft`, `RequestState`, `UserTicketRepository`, `security_term_catalog.py`, `GithubAppConfig`, `IntakeConfig`, `GithubSubIssueLink`, `RequestRepository`, `VulnerabilityRepository`, `RequestFilter`, `list_requests`, `Triage`, `GithubAdvisoryDraft`, `TriageState`, `reach.py`, `triage_creation.py`?**
  _High betweenness centrality (0.050) - this node is a cross-community bridge._
- **Are the 44 inferred relationships involving `RequestStatusService` (e.g. with `AppFactory` and `get_request_status_service()`) actually correct?**
  _`RequestStatusService` has 44 INFERRED edges - model-reasoned connections that need verification._
- **Should `erp_devops/api/app.py` be split into smaller, more focused modules?**
  _Cohesion score 0.02697622996130459 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `NoPayload`, `typing`, `RightsDecision`, `erp_platform/api/app.py`, `synthetic_user.py`, `CompanyId`, `UserContext`, `ContractService`, `OutboxStore`, `opaque_id.py`, `code.py`, `CountryPack`, `RequestContext`, `CompanyContextService`, `synthetic/exceptions/__init__.py`, `AssistantTool`, `country/exceptions/__init__.py`, `Settlement`, `schema/problem/exceptions/__init__.py`, `AssistantToolOutcome`, `PaidCall`, `frozen_erp_model.py`, `SEInvalidModelException`, `rule_version.py`, `ProblemDetails`, `budget_check.py`, `AssistantToolCall`, `SEReservationInvalidReservationId`, `ContextConfig`, `tool.py`, `UsageEvent`, `error_code_entry.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._