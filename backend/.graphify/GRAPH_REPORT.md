# Graph Report - backend

## Corpus Check
- 797 files · ~138,276 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6234 nodes · 12821 edges · 490 communities (157 shown, 333 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 734 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UserTicketService
- RequestService
- NoPayload
- testing_plugin.py
- erp_devops/api/app.py
- Triage
- erp_models/exceptions/__init__.py
- schema/problem/exceptions/__init__.py
- EventEnvelope
- typing
- pack.py
- postgres/exceptions/__init__.py
- CopyService
- service/request/request.py
- UserTicketRepository
- TriageTarget
- SyntheticCatalog
- MaskedCopy
- devops_agent_run.py
- request/item/item.py
- PageFilter
- DevOpsAgentRun
- UserContext
- service/platform/configuration.py
- Runnable
- CopyRead
- YamlCatalog
- vulnerability_case.py
- BaseService
- github/read/read.py
- HealthService
- RequestContext
- logging
- devops_agent/devops_agent.py
- pydantic
- code.py
- intake_record/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- ContractService
- detail.py
- run_problem.py
- McpServerEntry
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- DevOpsAgentRepository
- AsyncRunnable
- storage/copy/exceptions/__init__.py
- VulnerabilityRepository
- ._serve
- devops_config.py
- PaidCall
- MeteringServerRepository
- AuditEntry
- request_costs.py
- RequestRepository
- TriageState
- SEInvalidModelException
- issue/exceptions/__init__.py
- evaluation_case.py
- usage_event.py
- file
- BudgetRepository
- rule_version.py
- Money
- UserFeatureItem
- StoreConfig
- RequestBudget
- event_envelope.py
- run_cost.py
- CostService
- EvaluationCase
- status.py
- summary.py
- ProblemHandler
- StandInHandler
- codes
- contract/exceptions/__init__.py
- ListPage
- audit_entry.py
- mask_region.py
- github/read/exceptions/__init__.py
- kind_quality.py
- request_costs_page.py
- codes
- KpiCalculator
- devops_agent_read.py
- company_profile.py
- reach.py
- ContextConfig
- erp_testing/postgres/postgres_test_server.py
- DevOpsAgentService
- CompanyId
- draft/draft.py
- ticket/item/item.py
- kind_cost.py
- erp_devops/api/exception_handlers/problem.py
- BudgetsConfig
- error_code_entry.py
- feature/feature.py
- records/github/user/ticket/ticket.py
- triage_creation.py
- triage_summary.py
- stand_in/exceptions/__init__.py
- StandInAnswer
- codes
- DevOpsAgentRight
- vulnerability.py
- RightsDecision
- CursorPage
- RecordId
- LogContext
- CopiesConfig
- quality_report.py
- operation_problem.py
- sanitiser_catalog.py
- budget_notice.py
- audit_query.py
- AuditQuery
- RunAdmission
- service/agent/exceptions/__init__.py
- devops_agent_write.py
- installation_token/exceptions/__init__.py
- refresh/exceptions/__init__.py
- intake_receipt.py
- ContractRepository
- BaseService
- StandInServer
- budget_status.py
- BudgetStatus
- BaseRepository
- ProblemHandler
- SEJsonLinesFileUnreadableError
- ConfigSection
- platform_config.py
- EnvironmentOverrides
- SEInvalidMaskingCatalogException
- security_term_catalog.py
- devops_agent_right.py
- RightChange
- kpi_figure.py
- run_admission.py
- Settlement
- SyntheticUser
- AppConfigLoader
- AuditPage
- storage/agent/exceptions/__init__.py
- re
- KpiFigure
- StandInRoute
- UtcTimestamp
- request_context_exceptions.py
- bug_or_feature_request.py
- request_budget.py
- right_change.py
- intake_submission.py
- audit_page.py
- get_user_ticket
- AgentPermission
- storage/spend/exceptions/__init__.py
- BugOrFeatureRequest
- SEMaskedScreenshotInvalidPngBase64
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- erp_testing/stand_in/stand_in_server.py
- masking/exceptions/__init__.py
- SEInvalidStandInRouteException
- GithubAdvisory
- storage/request/exceptions/__init__.py
- SEGithubSubIssueLinkInvalidSubIssueId
- SEServiceHealthInvalidStatus
- idempotency_key.py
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
- devops/conf/app.yaml
- copies
- default
- SEInvalidOpaqueIdException
- SEYamlCatalogUnreadable
- SECompanyIdInvalidValue
- log_colors
- SEProblemCatalogUnreadableError
- log_colors
- list_audit
- RequestKind
- console
- console
- console
- console
- synthetic.yaml
- BudgetState
- JsonLinesFormatter
- budgets
- high
- low
- sanitiser-patterns.yaml
- platform/conf/app.yaml
- security-terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 87 edges
2. `NoPayload` - 81 edges
3. `UserTicketService` - 60 edges
4. `FrozenErpModel` - 59 edges
5. `SEInvalidModelException` - 59 edges
6. `DevOpsAgentRun` - 57 edges
7. `DevOpsAgentService` - 46 edges
8. `AuditEntry` - 44 edges
9. `UserFeatureService` - 42 edges
10. `BudgetService` - 42 edges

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

## Communities (490 total, 333 thin omitted)

### Community 0 - "UserTicketService"
Cohesion: 0.03
Nodes (15): get_user_feature_service(), list_user_features(), UserFeatureService, UserTicketService, UserFeatureLabel, UserTicketLabel, IntakeRecordQuery, IssueFilter (+7 more)

### Community 1 - "RequestService"
Cohesion: 0.04
Nodes (12): get_request_service(), get_request(), list_requests(), submit(), RequestService, GithubIssueDraft, UserLabel, IntakeRecord (+4 more)

### Community 2 - "NoPayload"
Cohesion: 0.03
Nodes (4): HealthService, NoPayload, ServiceHealthState, ServiceHealth

### Community 3 - "testing_plugin.py"
Cohesion: 0.03
Nodes (7): PostgresServerConfig, HelperFactory, PostgresTestServerFactory, StandInServerFactory, LogCapture, TestingPlugin, PostgresTestServer

### Community 4 - "erp_devops/api/app.py"
Cohesion: 0.04
Nodes (11): AppFactory, CopyMcpServer, AppLifespan, RoleGuard, BudgetsRouter, CopiesRouter, CostsRouter, QualityRouter (+3 more)

### Community 5 - "Triage"
Cohesion: 0.05
Nodes (18): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+10 more)

### Community 6 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+21 more)

### Community 7 - "schema/problem/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+8 more)

### Community 8 - "EventEnvelope"
Cohesion: 0.04
Nodes (9): EventEnvelope, UsageEventWriter, RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher (+1 more)

### Community 9 - "typing"
Cohesion: 0.06
Nodes (11): AppFactory, ProblemService, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, RightsGuard, CompanyContextService (+3 more)

### Community 10 - "pack.py"
Cohesion: 0.06
Nodes (13): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+5 more)

### Community 11 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+7 more)

### Community 12 - "CopyService"
Cohesion: 0.06
Nodes (9): CopyService, Masker, CopyRefreshJobFactory, HealthDataGuard, CopyRefreshJob, CompanySourceRepository, CopyRepository, MaskingCatalog (+1 more)

### Community 13 - "service/request/request.py"
Cohesion: 0.08
Nodes (12): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, SEGithubError (+4 more)

### Community 14 - "UserTicketRepository"
Cohesion: 0.07
Nodes (4): UserTicketRepository, GithubIssueQuery, GithubSubIssueLink, ReadIssue

### Community 15 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 16 - "SyntheticCatalog"
Cohesion: 0.06
Nodes (5): SyntheticCatalog, SyntheticCompany, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 17 - "MaskedCopy"
Cohesion: 0.07
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 18 - "devops_agent_run.py"
Cohesion: 0.08
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 19 - "request/item/item.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 20 - "PageFilter"
Cohesion: 0.07
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 22 - "UserContext"
Cohesion: 0.07
Nodes (10): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext (+2 more)

### Community 23 - "service/platform/configuration.py"
Cohesion: 0.06
Nodes (10): ConfigurationService, SEConfigurationError, SEConfigurationInvalidError, SELoggingConfigInvalidError, SELoggingError, ConfigurationRepository, SEAuditRecordUnreadableError, SEAuditStorageError (+2 more)

### Community 24 - "Runnable"
Cohesion: 0.05
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 25 - "CopyRead"
Cohesion: 0.07
Nodes (9): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException (+1 more)

### Community 26 - "YamlCatalog"
Cohesion: 0.06
Nodes (8): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, ProblemRepository

### Community 27 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 28 - "BaseService"
Cohesion: 0.05
Nodes (3): BaseService, LogService, EntityOperations

### Community 29 - "github/read/read.py"
Cohesion: 0.07
Nodes (12): ReadTarget, WorkKind, WriteKind, SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef (+4 more)

### Community 30 - "HealthService"
Cohesion: 0.06
Nodes (8): HealthState, HealthStatus, get_contract_service(), get_health_service(), get_logger(), get_problem_service(), get_health(), HealthService

### Community 32 - "logging"
Cohesion: 0.13
Nodes (5): AuditingService, AuditService, BaseRepository, JsonLinesRepository, AuditRepository

### Community 33 - "devops_agent/devops_agent.py"
Cohesion: 0.09
Nodes (13): get_audit_service(), get_budget_service(), get_devops_agent_service(), get_health_service(), get_logger(), get_user_ticket_service(), authorise_read(), change_right() (+5 more)

### Community 34 - "pydantic"
Cohesion: 0.07
Nodes (9): ErpModel, FrozenErpModel, OpaqueId, CountryRulesConfig, ContractChangeKind, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException (+1 more)

### Community 35 - "code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 36 - "intake_record/exceptions/__init__.py"
Cohesion: 0.07
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 37 - "synthetic/exceptions/__init__.py"
Cohesion: 0.09
Nodes (18): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+10 more)

### Community 38 - "ContractService"
Cohesion: 0.09
Nodes (3): ContractChange, ContractReport, ContractService

### Community 39 - "detail.py"
Cohesion: 0.10
Nodes (9): UserTicketDetail, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState (+1 more)

### Community 40 - "run_problem.py"
Cohesion: 0.08
Nodes (6): RunProblemHandler, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 41 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 42 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 43 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 44 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 45 - "DevOpsAgentRepository"
Cohesion: 0.06
Nodes (4): EvaluationSetBuilder, QualityService, DevOpsAgentRepository, QualityReport

### Community 46 - "AsyncRunnable"
Cohesion: 0.08
Nodes (4): RunnableFactory, AsyncRunnable, BaseRunnable, Runnable

### Community 47 - "storage/copy/exceptions/__init__.py"
Cohesion: 0.07
Nodes (7): SECompanySourceNotFoundError, SECompanySourceStorageError, SECompanySourceUnreadableError, SECopyReadStorageError, SECopyReadUnreadableError, SECopyStorageError, SECopyStorageUnreadableError

### Community 50 - "devops_config.py"
Cohesion: 0.09
Nodes (7): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig, DevOpsConfig, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEInvalidDevOpsConfigException

### Community 51 - "PaidCall"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 53 - "AuditEntry"
Cohesion: 0.08
Nodes (3): AuditEntry, AuditDecision, AuditKind

### Community 54 - "request_costs.py"
Cohesion: 0.11
Nodes (7): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch, RequestCosts

### Community 56 - "TriageState"
Cohesion: 0.08
Nodes (3): Severity, TriageStage, TriageState

### Community 57 - "SEInvalidModelException"
Cohesion: 0.09
Nodes (7): SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidModelException, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 58 - "issue/exceptions/__init__.py"
Cohesion: 0.09
Nodes (6): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 59 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 60 - "usage_event.py"
Cohesion: 0.13
Nodes (7): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent

### Community 61 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 62 - "BudgetRepository"
Cohesion: 0.11
Nodes (3): BudgetRepository, BudgetNotice, BudgetNoticeKind

### Community 63 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 64 - "Money"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 66 - "UserFeatureItem"
Cohesion: 0.13
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 67 - "StoreConfig"
Cohesion: 0.12
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 69 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 70 - "run_cost.py"
Cohesion: 0.13
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 73 - "status.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, RequestStatus

### Community 74 - "summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 75 - "ProblemHandler"
Cohesion: 0.11
Nodes (3): ProblemHandler, SEProblemError, SEProblemUnknownCodeError

### Community 77 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 78 - "contract/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 79 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 80 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 81 - "mask_region.py"
Cohesion: 0.14
Nodes (6): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, MaskRegion

### Community 82 - "github/read/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 83 - "kind_quality.py"
Cohesion: 0.14
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 84 - "request_costs_page.py"
Cohesion: 0.14
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 85 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 87 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 88 - "company_profile.py"
Cohesion: 0.14
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 89 - "reach.py"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 90 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 93 - "CompanyId"
Cohesion: 0.17
Nodes (6): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef, CompanyId

### Community 94 - "draft/draft.py"
Cohesion: 0.15
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 95 - "ticket/item/item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 96 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 97 - "erp_devops/api/exception_handlers/problem.py"
Cohesion: 0.14
Nodes (7): SERequestIntakeError, SERequestIntakeRefusedError, SERequestIntakeSendFailedError, SERequestScreenshotError, SERequestScreenshotUnreadableError, SERequestTriageError, SERequestTriageTransitionError

### Community 98 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 99 - "error_code_entry.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 100 - "feature/feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 101 - "records/github/user/ticket/ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 103 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 104 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 105 - "stand_in/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 106 - "StandInAnswer"
Cohesion: 0.12
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 107 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 109 - "vulnerability.py"
Cohesion: 0.16
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 110 - "RightsDecision"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 111 - "CursorPage"
Cohesion: 0.14
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 112 - "RecordId"
Cohesion: 0.12
Nodes (3): SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId

### Community 114 - "CopiesConfig"
Cohesion: 0.21
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 115 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 116 - "operation_problem.py"
Cohesion: 0.17
Nodes (7): OperationProblemHandler, ReadProblemHandler, SEBudgetError, SEBudgetRequestUnknownError, SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 117 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 118 - "budget_notice.py"
Cohesion: 0.22
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 119 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 122 - "service/agent/exceptions/__init__.py"
Cohesion: 0.16
Nodes (6): SEDevOpsAgentRightForbiddenError, SEDevOpsAgentRightsError, SEDevOpsAgentRunDuplicateError, SEDevOpsAgentRunError, SEQualityError, SEQualityInvalidPeriodError

### Community 123 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 124 - "installation_token/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 125 - "refresh/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 126 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 131 - "budget_status.py"
Cohesion: 0.24
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 136 - "SEJsonLinesFileUnreadableError"
Cohesion: 0.16
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 137 - "ConfigSection"
Cohesion: 0.16
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 138 - "platform_config.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 141 - "SEInvalidMaskingCatalogException"
Cohesion: 0.17
Nodes (4): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable

### Community 142 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 143 - "devops_agent_right.py"
Cohesion: 0.27
Nodes (6): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException

### Community 145 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 146 - "run_admission.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind

### Community 147 - "Settlement"
Cohesion: 0.21
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 153 - "storage/agent/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEDevOpsAgentRightRecordUnreadableError, SEDevOpsAgentRightStorageError, SEDevOpsAgentRunAlreadyStoredError, SEDevOpsAgentRunRecordUnreadableError, SEDevOpsAgentRunStorageError

### Community 159 - "UtcTimestamp"
Cohesion: 0.16
Nodes (3): SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 161 - "request_context_exceptions.py"
Cohesion: 0.22
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 162 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 163 - "request_budget.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 164 - "right_change.py"
Cohesion: 0.30
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 165 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 166 - "audit_page.py"
Cohesion: 0.29
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 167 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 169 - "storage/spend/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEBudgetNoticeRecordUnreadableError, SEBudgetNoticeStorageError, SEBudgetRequestRecordUnreadableError, SEBudgetRequestStorageError

### Community 173 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 174 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 176 - "masking/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 178 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 180 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SERequestIntakeRecordError, SERequestIntakeRecordStorageError, SERequestIntakeRecordUnreadableError, SERequestIntakeRecordUnwritableError

### Community 186 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 188 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 190 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 191 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 192 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 193 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 194 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 195 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 196 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 197 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 198 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 199 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 200 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 201 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 205 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 207 - "log_colors"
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

### Community 217 - "budgets"
Cohesion: 0.50
Nodes (4): budgets, default_turn_limit, turn_limits, warning_thresholds_pct

### Community 218 - "high"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, high

### Community 219 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **333 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `UserTicketService`, `RequestService`, `erp_devops/api/app.py`, `schema/problem/exceptions/__init__.py`, `typing`, `CopyService`, `MaskedCopy`, `service/platform/configuration.py`, `YamlCatalog`, `BaseService`, `HealthService`, `logging`, `pydantic`, `ContractService`, `DevOpsAgentRepository`, `VulnerabilityRepository`, `._serve`, `AuditEntry`, `BudgetRepository`, `RequestBudget`, `CostService`, `DevOpsAgentService`, `CursorPage`, `ContractRepository`?**
  _High betweenness centrality (0.077) - this node is a cross-community bridge._
- **Are the 37 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 37 INFERRED edges - model-reasoned connections that need verification._
- **Should `UserTicketService` be split into smaller, more focused modules?**
  _Cohesion score 0.03248693054518297 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `pydantic` to `NoPayload`, `schema/problem/exceptions/__init__.py`, `EventEnvelope`, `typing`, `pack.py`, `SyntheticCatalog`, `Settlement`, `SyntheticUser`, `UserContext`, `YamlCatalog`, `HealthService`, `RequestContext`, `logging`, `UtcTimestamp`, `code.py`, `synthetic/exceptions/__init__.py`, `ContractService`, `PaidCall`, `usage_event.py`, `rule_version.py`, `Money`, `event_envelope.py`, `CompanyId`, `error_code_entry.py`, `RightsDecision`, `CursorPage`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `NoPayload` (e.g. with `DevOpsAgentService` and `QualityService`) actually correct?**
  _`NoPayload` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.03777777777777778 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `UserTicketService`, `NoPayload`, `erp_devops/api/app.py`, `Triage`, `service/request/request.py`, `UserTicketRepository`, `security_term_catalog.py`, `TriageTarget`, `PageFilter`, `BaseService`, `devops_agent/devops_agent.py`, `GithubAppConfig`, `IntakeConfig`, `VulnerabilityRepository`, `RequestRepository`, `TriageState`, `GithubAdvisoryDraft`, `ListPage`, `RequestKind`, `reach.py`, `triage_creation.py`, `sanitiser_catalog.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._