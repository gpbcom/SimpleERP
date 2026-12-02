# Graph Report - backend

## Corpus Check
- 680 files · ~136,490 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 6136 nodes · 13059 edges · 455 communities (149 shown, 306 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 671 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AuditEntry
- budget_service.py
- ._unsupported
- typing
- ContractService
- logging
- RequestService
- erp_platform/api/app_factory.py
- AgentRun
- PaidCall
- problems/exceptions/__init__.py
- reads/exceptions/__init__.py
- rights/exceptions/__init__.py
- testing_plugin.py
- UserTicketService
- FrozenErpModel
- CopyReadService
- tickets/exceptions/__init__.py
- filters/exceptions/__init__.py
- vulnerability_case.py
- CopyRepository
- erp_models/exceptions/__init__.py
- MaskedCopy
- UserTicketRepository
- SEInvalidMaskedCopyException
- refusal_code.py
- CompanyContextService
- UserContext
- models/triage/exceptions/__init__.py
- paid_call.py
- UserFeatureService
- masking/exceptions/__init__.py
- TriageService
- models/copies/exceptions/__init__.py
- quality_report.py
- SEInvalidAgentRunException
- CompanyId
- HealthService
- OutboxStore
- copies_config.py
- SEInvalidBudgetNoticeException
- IntakeRecord
- synthetic/exceptions/__init__.py
- OutboxRelay
- GithubAppConfig
- EnvironmentOverrides
- Triage
- VulnerabilityRepository
- budget_status.py
- erp_models/configuration/exceptions/__init__.py
- SEInvalidModelException
- file
- evaluation_case.py
- SECopyStorageUnreadableError
- config/budgets/exceptions/__init__.py
- triage_targets/exceptions/__init__.py
- models/quality/exceptions/__init__.py
- user_ticket_service.py
- models/intake/exceptions/__init__.py
- EvaluationCase
- context/exceptions/__init__.py
- UserFeatureItem
- codes
- problem_service.py
- usage_event.py
- contracts/exceptions/__init__.py
- codes
- operation_problem_handler.py
- models/audit/exceptions/__init__.py
- GithubIssueDraft
- KpiCalculator
- requests/exceptions/__init__.py
- PostgresServerConfig
- CopiesRouter
- CopySummary
- Reach
- StandInHandler
- PostgresTestServer
- SEInvalidIntakeSubmissionException
- UserTicketDetail
- AgentRead
- postgres/exceptions/__init__.py
- postgres_test_server.py
- CompanyProfile
- error_code_entry.py
- codes
- SEInvalidAuditPageException
- SEInvalidRequestBudgetException
- SEInvalidListPageException
- SEInvalidTicketDraftException
- ReadRequest
- SEInvalidStoreConfigException
- erp_devops/api/exception_handlers/problem_handler.py
- errors/configuration/__init__.py
- stand_in/exceptions/__init__.py
- ProblemHandler
- record_run
- AuditQuery
- api/exceptions/__init__.py
- CopyRead
- runs/exceptions/__init__.py
- country_pack.py
- LogContext
- audit_query.py
- RunAdmission
- github_app_config.py
- config/intake/exceptions/__init__.py
- CompanySnapshot
- country_rule.py
- BaseService
- StandInServer
- SEInvalidRefreshRequestException
- SEInvalidKindCostException
- advisories/exceptions/__init__.py
- SEInvalidTriageCreationException
- stand_in_server.py
- SyntheticCatalog
- ProblemRepository
- BaseRepository
- Runnable
- DevopsConfig
- SEInvalidRequestCostsException
- SEInvalidSanitiserCatalogException
- RuleVersion
- event_envelope.py
- models/budgets/exceptions/__init__.py
- TriageTarget
- TriageTargetsConfig
- EventEnvelope
- cursor_page.py
- LoggingSetup
- SEDevopsConfigInvalidStore
- models/costs/exceptions/__init__.py
- github/exceptions/__init__.py
- KindQuality
- KpiFigure
- ReadIssue
- service/request/exceptions/__init__.py
- storage/exceptions/__init__.py
- ConfigSection
- user_context.py
- PostgresConnection
- StandInRoute
- AsyncRunnable
- Runnable
- RequestStatus
- SEInvalidAgentWriteException
- get_user_ticket
- request_costs_page.py
- GithubAdvisory
- MaskRegion
- UserTicketItem
- BugOrFeatureRequest
- SEInvalidSecurityTermCatalogException
- SEAgentRunInvalidEndedAt
- countries/exceptions/__init__.py
- ids/exceptions/__init__.py
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- change_right
- SEJsonLinesFileError
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- McpServerEntry
- user_feature.py
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- storage/request/exceptions/__init__.py
- PlatformConfig
- RightsDecision
- country_rules.py
- RunProblemBuilder
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserTicketException
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- SEConfigFileUnreadableError
- idempotency_key.py
- triage_targets
- GithubInstallationToken
- IntakeReceipt
- TriageTimeLeft
- SECostRequestUnknownError
- SEAgentRunAlreadyStoredError
- SECountryRulesConfigInvalidPacksDir
- file
- file
- json
- entries
- file
- file
- json
- github
- intake
- opaque_id.py
- devops/conf/app.yaml
- copies
- default
- McpConfig
- SEAgentRunDuplicateError
- SELoggingConfigInvalidError
- SEQualityInvalidPeriodError
- SETriageTransitionError
- SEAgentRightRecordUnreadableError
- SEAuditRecordUnreadableError
- SEBudgetRecordUnreadableError
- log_colors
- SEErrorCodeCatalogUnreadableError
- log_colors
- list_audit
- SEOpenApiDocumentError
- console
- console
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- budgets
- high
- low
- SEAgentRunInvalidRepository
- SEAgentRunInvalidStartedAt
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 76 edges
2. `RequestService` - 67 edges
3. `AgentRun` - 64 edges
4. `FrozenErpModel` - 59 edges
5. `SEInvalidModelException` - 59 edges
6. `UserTicketService` - 54 edges
7. `AuditEntry` - 48 edges
8. `ListPage` - 42 edges
9. `UserFeatureService` - 42 edges
10. `UserTicketRepository` - 41 edges

## Surprising Connections (you probably didn't know these)
- `HealthService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/health/health_service.py → models/src/erp_models/base/no_payload.py
- `ProblemService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/problem/problem_service.py → models/src/erp_models/base/no_payload.py
- `ProblemRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/problem/problem_repository.py → models/src/erp_models/base/no_payload.py
- `CountryPackRepository` --uses--> `CountryPack`  [INFERRED]
  shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py → models/src/erp_models/catalogs/countries/country_pack.py
- `RightsService` --uses--> `RefusalCatalog`  [INFERRED]
  shared/context/src/erp_context/service/rights/rights_service.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (455 total, 306 thin omitted)

### Community 0 - "AuditEntry"
Cohesion: 0.03
Nodes (22): get_audit_service(), AuditEntry, AuditPage, ActorRole, AuditDecision, AuditKind, AgentRight, AgentPermission (+14 more)

### Community 1 - "budget_service.py"
Cohesion: 0.03
Nodes (15): BudgetNotice, BudgetStatus, AdmissionDecision, BudgetNoticeKind, BudgetState, RequestBudget, BudgetsConfig, QualityConfig (+7 more)

### Community 2 - "._unsupported"
Cohesion: 0.03
Nodes (10): get_ticket_draft_service(), BaseService, EntityOperations, IntakeConfig, IntakeRecordQuery, RequestFilter, ListPage, TicketDraft (+2 more)

### Community 3 - "typing"
Cohesion: 0.05
Nodes (10): BaseRepository, NoPayload, MaskingCatalog, SecurityTermCatalog, SanitiserCatalog, YamlCatalog, ConfigurationService, CopyServices (+2 more)

### Community 4 - "ContractService"
Cohesion: 0.04
Nodes (8): NoPayload, ContractChange, ContractReport, ContractChangeKind, CursorPage, ProblemDetails, ContractService, ContractRepository

### Community 5 - "logging"
Cohesion: 0.04
Nodes (19): AppFactory, AppLifespan, get_agent_rights_service(), get_budget_service(), get_health_service(), get_logger(), get_request_service(), get_user_ticket_service() (+11 more)

### Community 6 - "RequestService"
Cohesion: 0.04
Nodes (9): GithubAdvisoryDraft, GithubSubIssueLink, IntakeRoute, IntakeSubmission, MaskedScreenshot, RequestItem, RequestKind, RequestState (+1 more)

### Community 7 - "erp_platform/api/app_factory.py"
Cohesion: 0.04
Nodes (13): RefusalCatalog, RefusalCode, YamlCatalog, ContextConfig, ErrorCatalog, Problem, AppFactory, ProblemService (+5 more)

### Community 8 - "AgentRun"
Cohesion: 0.05
Nodes (8): KindCost, RequestCostsPage, RequestCosts, RunCost, AgentRun, AgentWrite, CostService, AgentRunRepository

### Community 9 - "PaidCall"
Cohesion: 0.05
Nodes (6): UsageEvent, PaidCall, UtcTimestamp, MeteringClient, UsageEventWriter, MeteringServerRepository

### Community 10 - "problems/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 11 - "reads/exceptions/__init__.py"
Cohesion: 0.07
Nodes (24): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidRequestItemException, SERequestItemInvalidCaseState (+16 more)

### Community 12 - "rights/exceptions/__init__.py"
Cohesion: 0.06
Nodes (11): SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException, SEInvalidRightChangeException, SERightChangeInvalidAction (+3 more)

### Community 13 - "testing_plugin.py"
Cohesion: 0.05
Nodes (6): PostgresTestServerFactory, LogCapture, TestingPlugin, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 14 - "UserTicketService"
Cohesion: 0.06
Nodes (7): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, IssueFilter, UserTicketService

### Community 15 - "FrozenErpModel"
Cohesion: 0.06
Nodes (11): ErpModel, FrozenErpModel, CountryRulesConfig, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money (+3 more)

### Community 16 - "CopyReadService"
Cohesion: 0.06
Nodes (4): CopyMcpServer, CopyTool, ReadOutcome, CopyReadService

### Community 17 - "tickets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (16): UserFeatureLabel, UserLabel, UserTicketLabel, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, SEInvalidUserTicketDetailException (+8 more)

### Community 18 - "filters/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+3 more)

### Community 19 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 20 - "CopyRepository"
Cohesion: 0.05
Nodes (5): RunnableFactory, AsyncRunnable, HealthDataGuard, CopyRefreshJobFactory, CopyRepository

### Community 21 - "erp_models/exceptions/__init__.py"
Cohesion: 0.09
Nodes (19): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SECountryPackNotFoundError, SECountryRuleNotFoundError (+11 more)

### Community 22 - "MaskedCopy"
Cohesion: 0.09
Nodes (9): CopyState, MaskedCopy, CopyRefreshJob, SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError (+1 more)

### Community 24 - "SEInvalidMaskedCopyException"
Cohesion: 0.07
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 25 - "refusal_code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 27 - "CompanyContextService"
Cohesion: 0.08
Nodes (7): PolicyEffect, RefusalReason, RecordRef, RightsGuard, CompanyContextService, Policy, RightsService

### Community 28 - "UserContext"
Cohesion: 0.08
Nodes (4): RequestContext, UserContext, RequestContextStore, SyntheticCompanyContext

### Community 29 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 30 - "paid_call.py"
Cohesion: 0.09
Nodes (11): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+3 more)

### Community 31 - "UserFeatureService"
Cohesion: 0.07
Nodes (4): get_user_feature_service(), list_user_features(), GithubIssueQuery, UserFeatureService

### Community 32 - "masking/exceptions/__init__.py"
Cohesion: 0.09
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 33 - "TriageService"
Cohesion: 0.10
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 34 - "models/copies/exceptions/__init__.py"
Cohesion: 0.11
Nodes (16): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException (+8 more)

### Community 35 - "quality_report.py"
Cohesion: 0.10
Nodes (8): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind, QualityReport

### Community 36 - "SEInvalidAgentRunException"
Cohesion: 0.08
Nodes (18): SEAgentRunInvalidApprovedFirstTime, SEAgentRunInvalidCandidatesRejected, SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidFirstCandidatePassed, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens, SEAgentRunInvalidReads (+10 more)

### Community 37 - "CompanyId"
Cohesion: 0.09
Nodes (7): CompanyId, SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector, SyntheticCompany, SyntheticUser

### Community 38 - "HealthService"
Cohesion: 0.08
Nodes (8): HealthState, HealthStatus, get_contract_service(), get_health_service(), get_logger(), get_problem_service(), get_health(), HealthService

### Community 39 - "OutboxStore"
Cohesion: 0.09
Nodes (4): OpaqueId, RecordId, OutboxStore, SqliteOutboxStore

### Community 40 - "copies_config.py"
Cohesion: 0.12
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 41 - "SEInvalidBudgetNoticeException"
Cohesion: 0.09
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 43 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+6 more)

### Community 44 - "OutboxRelay"
Cohesion: 0.09
Nodes (5): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher

### Community 49 - "budget_status.py"
Cohesion: 0.11
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 50 - "erp_models/configuration/exceptions/__init__.py"
Cohesion: 0.12
Nodes (8): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 51 - "SEInvalidModelException"
Cohesion: 0.09
Nodes (7): SEInvalidModelException, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException, SEReservationInvalidReservationId

### Community 52 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 53 - "evaluation_case.py"
Cohesion: 0.12
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 54 - "SECopyStorageUnreadableError"
Cohesion: 0.09
Nodes (3): SECompanySourceNotFoundError, SECopyStorageError, SECopyStorageUnreadableError

### Community 56 - "config/budgets/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException, SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns

### Community 57 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 58 - "models/quality/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName (+3 more)

### Community 59 - "user_ticket_service.py"
Cohesion: 0.15
Nodes (8): health(), SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 60 - "models/intake/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked (+3 more)

### Community 62 - "context/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+3 more)

### Community 63 - "UserFeatureItem"
Cohesion: 0.11
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 64 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 65 - "problem_service.py"
Cohesion: 0.12
Nodes (7): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEProblemError, SEProblemUnknownCodeError

### Community 66 - "usage_event.py"
Cohesion: 0.14
Nodes (8): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant

### Community 67 - "contracts/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 68 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 69 - "operation_problem_handler.py"
Cohesion: 0.10
Nodes (6): ProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError, SEBudgetError, SEBudgetRequestUnknownError

### Community 70 - "models/audit/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 71 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 73 - "requests/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest (+2 more)

### Community 74 - "PostgresServerConfig"
Cohesion: 0.13
Nodes (6): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser, PostgresServerConfig

### Community 76 - "CopySummary"
Cohesion: 0.12
Nodes (6): CopySummary, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 77 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 80 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.12
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 83 - "AgentRead"
Cohesion: 0.12
Nodes (5): AgentRead, SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException

### Community 84 - "postgres/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 87 - "CompanyProfile"
Cohesion: 0.12
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 88 - "error_code_entry.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 89 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 90 - "SEInvalidAuditPageException"
Cohesion: 0.13
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 91 - "SEInvalidRequestBudgetException"
Cohesion: 0.13
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 92 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 93 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 95 - "SEInvalidStoreConfigException"
Cohesion: 0.14
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 96 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.16
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 97 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 98 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 100 - "record_run"
Cohesion: 0.19
Nodes (5): get_agent_run_service(), authorise_read(), get_run(), list_runs(), record_run()

### Community 102 - "api/exceptions/__init__.py"
Cohesion: 0.18
Nodes (6): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 104 - "runs/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 105 - "country_pack.py"
Cohesion: 0.17
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 107 - "audit_query.py"
Cohesion: 0.18
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 109 - "github_app_config.py"
Cohesion: 0.18
Nodes (8): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException

### Community 110 - "config/intake/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException

### Community 112 - "country_rule.py"
Cohesion: 0.15
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 114 - "StandInServer"
Cohesion: 0.14
Nodes (3): HelperFactory, StandInServerFactory, StandInServer

### Community 115 - "SEInvalidRefreshRequestException"
Cohesion: 0.16
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 116 - "SEInvalidKindCostException"
Cohesion: 0.16
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind

### Community 117 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 118 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 124 - "DevopsConfig"
Cohesion: 0.16
Nodes (3): DevopsConfig, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 125 - "SEInvalidRequestCostsException"
Cohesion: 0.15
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 126 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 127 - "RuleVersion"
Cohesion: 0.19
Nodes (4): CountryPack, CountryRule, RuleVersion, CountryRules

### Community 128 - "event_envelope.py"
Cohesion: 0.24
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 130 - "models/budgets/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind

### Community 137 - "cursor_page.py"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 139 - "SEDevopsConfigInvalidStore"
Cohesion: 0.20
Nodes (3): SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 140 - "models/costs/exceptions/__init__.py"
Cohesion: 0.24
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 141 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 145 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 146 - "storage/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 147 - "ConfigSection"
Cohesion: 0.14
Nodes (3): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException

### Community 148 - "user_context.py"
Cohesion: 0.18
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 154 - "SEInvalidAgentWriteException"
Cohesion: 0.19
Nodes (3): SEAgentWriteInvalidKind, SEAgentWriteInvalidReference, SEInvalidAgentWriteException

### Community 155 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 156 - "request_costs_page.py"
Cohesion: 0.24
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 161 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 162 - "SEAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEAgentRunInvalidEndedAt, SEAgentRunInvalidReleasedAt, SEAgentRunInvalidSpecChecksPassed, SEAgentRunInvalidUserTicketAt

### Community 163 - "countries/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 164 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 167 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 169 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 172 - "SEJsonLinesFileError"
Cohesion: 0.20
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 174 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 175 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 177 - "user_feature.py"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 181 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 190 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 193 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 195 - "triage_targets"
Cohesion: 0.22
Nodes (9): acknowledge_within_h, resolve_at_next_release, resolve_within_h, acknowledge_within_h, resolve_at_next_release, resolve_within_h, triage_targets, critical (+1 more)

### Community 200 - "SECostRequestUnknownError"
Cohesion: 0.36
Nodes (3): SECostError, SECostRequestUnknownError, SECostRunUnknownError

### Community 201 - "SEAgentRunAlreadyStoredError"
Cohesion: 0.36
Nodes (3): SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 203 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 204 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 205 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 206 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 209 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 210 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 211 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 213 - "github"
Cohesion: 0.25
Nodes (8): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s

### Community 214 - "intake"
Cohesion: 0.25
Nodes (8): intake, hds_certified_model_path, health_sectors, records_dir, retry_base_wait_ms, sanitiser_catalog_path, secrets_dir, security_terms_path

### Community 218 - "devops/conf/app.yaml"
Cohesion: 0.29
Nodes (6): quality, min_runs, store, audit_path, rights_path, runs_path

### Community 219 - "copies"
Cohesion: 0.29
Nodes (7): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir

### Community 220 - "default"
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

### Community 246 - "low"
Cohesion: 0.50
Nodes (4): acknowledge_within_h, resolve_at_next_release, resolve_within_h, low

## Knowledge Gaps
- **306 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `typing` to `AuditEntry`, `TriageService`, `._unsupported`, `budget_service.py`, `logging`, `RequestService`, `AgentRun`, `UserTicketService`, `Triage`, `VulnerabilityRepository`, `UserTicketDetail`, `CopyRepository`, `user_ticket_service.py`, `GithubAdvisory`, `UserFeatureService`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `AuditEntry` be split into smaller, more focused modules?**
  _Cohesion score 0.030073369346125936 - nodes in this community are weakly interconnected._
- **Why does `TicketDraft` connect `._unsupported` to `tickets/exceptions/__init__.py`, `get_user_ticket`, `SEInvalidTicketDraftException`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `budget_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.03184257602862254 - nodes in this community are weakly interconnected._
- **Why does `CopyMcpServer` connect `CopyReadService` to `.__call__`, `logging`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._