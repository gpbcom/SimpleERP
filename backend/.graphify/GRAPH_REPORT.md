# Graph Report - backend

## Corpus Check
- 614 files · ~116,492 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 5346 nodes · 11229 edges · 390 communities (128 shown, 262 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 566 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- NoPayload
- logging
- EventEnvelope
- user_ticket_service.py
- ContractService
- problems/exceptions/__init__.py
- config/intake/exceptions/__init__.py
- UserTicketRepository
- AuditEntry
- SyntheticCatalog
- Money
- erp_devops/api/dependencies.py
- AgentRunService
- CopyRepository
- postgres/exceptions/__init__.py
- models/audit/exceptions/__init__.py
- triage_targets/exceptions/__init__.py
- typing
- user_ticket_repository.py
- vulnerability_case.py
- StandInServer
- requests/exceptions/__init__.py
- CopyMcpServer
- AgentRight
- CompanyContextService
- re
- tickets/exceptions/__init__.py
- github
- ContractRepository
- CopiesRouter
- user_feature_service.py
- models/copies/exceptions/__init__.py
- paid_call.py
- RequestService
- reads/exceptions/__init__.py
- CompanyId
- masking_catalog.py
- AsyncRunnable
- UserFeatureService
- AgentRun
- SEInvalidReadRequestException
- copy_read.py
- SEInvalidModelException
- StoreConfig
- FrozenErpModel
- IntakeRecord
- synthetic/exceptions/__init__.py
- agent_run_router.py
- screenshots/exceptions/__init__.py
- models/triage/exceptions/__init__.py
- RefusalReason
- copies_config.py
- runs/exceptions/__init__.py
- Severity
- masked_copy.py
- usage_event.py
- file
- MaskedCopy
- RequestItem
- TriageService
- refusal_code.py
- event_envelope.py
- Triage
- VulnerabilityRepository
- PageFilter
- codes
- HealthStatus
- codes
- models/intake/exceptions/__init__.py
- right_change.py
- AgentRunRepository
- IntakeSubmission
- Reach
- filters/exceptions/__init__.py
- PostgresServerConfig
- LogCapture
- StandInHandler
- copies_router.py
- Masker
- AgentRead
- opaque_id.py
- error_code_entry.py
- codes
- SEGithubIssueDraftInvalidLabels
- SEInvalidListPageException
- SEInvalidUserTicketItemException
- SEInvalidTicketDraftException
- company_context_middleware.py
- AuditPage
- CountryPack
- errors/configuration/__init__.py
- stand_in/exceptions/__init__.py
- agent_rights_router.py
- LogContext
- CompanySnapshot
- advisories/exceptions/__init__.py
- SEInvalidRefreshRequestException
- SEInvalidCompanyProfileException
- TriageTimeLeft
- stand_in_server.py
- country_pack_exceptions.py
- PlatformConfig
- IntakeReceipt
- AgentWrite
- SEInvalidSanitiserCatalogException
- RuleVersion
- PostgresConnection
- synthetic_company_exceptions.py
- EnvironmentOverrides
- exceptions/errors/__init__.py
- utc_timestamp.py
- AppConfigLoader
- SEDevopsConfigInvalidStore
- GithubAdvisory
- github/exceptions/__init__.py
- MaskedScreenshot
- service/request/exceptions/__init__.py
- SECursorPageInvalidItems
- StandInRoute
- api/exceptions/__init__.py
- SEInvalidReadIssueException
- ids/exceptions/__init__.py
- copy_summary.py
- SEInvalidSecurityTermCatalogException
- country_rule.py
- countries/exceptions/__init__.py
- erp_models/configuration/exceptions/__init__.py
- StandInAnswer
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- SEInvalidIntakeSubmissionException
- ContextConfig
- erp_models/exceptions/__init__.py
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- McpServerEntry
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- storage/request/exceptions/__init__.py
- SEAccessError
- SEMcpConfigInvalidMcpServers
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- SEConfigFileUnreadableError
- JsonLinesRepository
- SEError
- SEPostgresTestServerError
- GithubAdvisoryDraft
- GithubInstallationToken
- ConfigSection
- SECountryRulesConfigInvalidPacksDir
- file
- file
- json
- entries
- file
- file
- json
- default
- SEAgentRunDuplicateError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEAuditRecordUnreadableError
- SEOutboxError
- log_colors
- SEProblemUnknownCodeError
- SEErrorCodeCatalogUnreadableError
- log_colors
- SEConfigSectionInvalidKey
- console
- console
- console
- console
- synthetic.yaml
- JsonLinesFormatter
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 70 edges
2. `RequestService` - 67 edges
3. `FrozenErpModel` - 59 edges
4. `SEInvalidModelException` - 59 edges
5. `UserTicketService` - 54 edges
6. `AuditEntry` - 44 edges
7. `ListPage` - 42 edges
8. `UserFeatureService` - 42 edges
9. `UserTicketRepository` - 41 edges
10. `AgentRunService` - 38 edges

## Surprising Connections (you probably didn't know these)
- `ContractService` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/service/contract/contract_service.py → models/src/erp_models/base/no_payload.py
- `ContractRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/contract/contract_repository.py → models/src/erp_models/base/no_payload.py
- `ProblemRepository` --uses--> `NoPayload`  [INFERRED]
  platform/src/erp_platform/storage/problem/problem_repository.py → models/src/erp_models/base/no_payload.py
- `CountryRules` --uses--> `RuleVersion`  [INFERRED]
  shared/country-rules/src/erp_country_rules/service/rules/country_rules.py → models/src/erp_models/catalogs/countries/rule_version.py
- `AppFactory` --uses--> `RefusalCatalog`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (390 total, 262 thin omitted)

### Community 0 - "NoPayload"
Cohesion: 0.03
Nodes (15): AppFactory, OperationProblemHandler, health(), BaseService, NoPayload, DevopsConfig, ServiceHealthState, ServiceHealth (+7 more)

### Community 1 - "logging"
Cohesion: 0.04
Nodes (14): NoPayload, CursorPage, ProblemDetails, AppFactory, get_contract_service(), get_health_service(), get_logger(), get_problem_service() (+6 more)

### Community 2 - "EventEnvelope"
Cohesion: 0.04
Nodes (9): EventEnvelope, UsageEventWriter, RelayFactory, SqliteRelayFactory, OutboxRelay, OutboxStore, Publisher, RecordingPublisher (+1 more)

### Community 3 - "user_ticket_service.py"
Cohesion: 0.05
Nodes (13): UserFeatureLabel, UserLabel, UserTicketLabel, GithubIssueQuery, FeatureState, ReadView, TicketState, TriageSeverity (+5 more)

### Community 4 - "ContractService"
Cohesion: 0.05
Nodes (10): ContractChange, ContractReport, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale (+2 more)

### Community 5 - "problems/exceptions/__init__.py"
Cohesion: 0.05
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 6 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 8 - "AuditEntry"
Cohesion: 0.06
Nodes (10): AuditEntry, AuditQuery, ActorRole, AuditDecision, AuditKind, RightChange, AgentRightsService, AuditService (+2 more)

### Community 9 - "SyntheticCatalog"
Cohesion: 0.05
Nodes (9): RecordId, SyntheticCatalog, SyntheticCompany, SyntheticUser, SyntheticCompanyContext, TestingPlugin, CompanyBuilder, SyntheticBuilder (+1 more)

### Community 10 - "Money"
Cohesion: 0.05
Nodes (8): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, Settlement, MeteringClient, MeteringServerRepository

### Community 11 - "erp_devops/api/dependencies.py"
Cohesion: 0.05
Nodes (15): get_agent_rights_service(), get_health_service(), get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), list_user_features() (+7 more)

### Community 12 - "AgentRunService"
Cohesion: 0.05
Nodes (7): AgentPermission, RightAction, ReadTarget, WriteKind, ReadRequest, AgentRunService, AgentRightRepository

### Community 13 - "CopyRepository"
Cohesion: 0.06
Nodes (8): CompanyProfile, CopyRefreshJob, HealthDataGuard, CopyRefreshJobFactory, CopyRepository, SECompanySourceNotFoundError, SECopyStorageError, SECopyStorageUnreadableError

### Community 14 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+5 more)

### Community 15 - "models/audit/exceptions/__init__.py"
Cohesion: 0.07
Nodes (23): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+15 more)

### Community 16 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 17 - "typing"
Cohesion: 0.08
Nodes (7): GithubSubIssueLink, BugOrFeatureRequest, RequestKind, RequestState, SecurityTermCatalog, SanitiserCatalog, YamlCatalog

### Community 18 - "user_ticket_repository.py"
Cohesion: 0.07
Nodes (11): BaseRepository, EntityOperations, GithubAppConfig, IntakeConfig, SEGithubNotAnsweringError, SEGithubRefusedError, SEJsonLinesFileError, SEJsonLinesFileUnreadableError (+3 more)

### Community 19 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 20 - "StandInServer"
Cohesion: 0.06
Nodes (6): RunnableFactory, AsyncRunnable, Runnable, HelperFactory, StandInServerFactory, StandInServer

### Community 21 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest (+3 more)

### Community 23 - "AgentRight"
Cohesion: 0.08
Nodes (9): AgentRight, SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException, SEAgentRightRecordUnreadableError (+1 more)

### Community 24 - "CompanyContextService"
Cohesion: 0.06
Nodes (3): RequestContext, CompanyContextMiddleware, CompanyContextService

### Community 25 - "re"
Cohesion: 0.07
Nodes (8): YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, ProblemRepository

### Community 26 - "tickets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature (+4 more)

### Community 27 - "github"
Cohesion: 0.04
Nodes (44): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir, acknowledge_within_h (+36 more)

### Community 29 - "CopiesRouter"
Cohesion: 0.06
Nodes (6): CopiesRouter, CopiesConfig, CopySummary, McpConfig, MaskingCatalog, CopyServices

### Community 30 - "user_feature_service.py"
Cohesion: 0.09
Nodes (12): ProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError (+4 more)

### Community 31 - "models/copies/exceptions/__init__.py"
Cohesion: 0.09
Nodes (19): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException (+11 more)

### Community 32 - "paid_call.py"
Cohesion: 0.09
Nodes (12): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+4 more)

### Community 33 - "RequestService"
Cohesion: 0.07
Nodes (6): get_request(), list_requests(), submit(), GithubIssueDraft, RequestFilter, RequestService

### Community 34 - "reads/exceptions/__init__.py"
Cohesion: 0.11
Nodes (18): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+10 more)

### Community 35 - "CompanyId"
Cohesion: 0.10
Nodes (7): RecordRef, RightsDecision, UserContext, CompanyId, RightsGuard, Policy, RightsService

### Community 36 - "masking_catalog.py"
Cohesion: 0.09
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 37 - "AsyncRunnable"
Cohesion: 0.07
Nodes (3): RunnableFactory, AsyncRunnable, Runnable

### Community 40 - "SEInvalidReadRequestException"
Cohesion: 0.08
Nodes (8): SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef, SEReadRequestInvalidRunId, SEReadRequestInvalidTarget, SEReadRequestInvalidTargetCustomerRef

### Community 41 - "copy_read.py"
Cohesion: 0.09
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 42 - "SEInvalidModelException"
Cohesion: 0.11
Nodes (15): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+7 more)

### Community 43 - "StoreConfig"
Cohesion: 0.09
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 44 - "FrozenErpModel"
Cohesion: 0.09
Nodes (9): ErpModel, FrozenErpModel, CountryRulesConfig, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException, SEInvalidReservationException, SEReservationInvalidReservationId (+1 more)

### Community 46 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+6 more)

### Community 47 - "agent_run_router.py"
Cohesion: 0.12
Nodes (6): get_agent_run_service(), authorise_read(), get_run(), list_runs(), record_run(), RunProblemBuilder

### Community 48 - "screenshots/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 49 - "models/triage/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 50 - "RefusalReason"
Cohesion: 0.10
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 51 - "copies_config.py"
Cohesion: 0.12
Nodes (7): SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 52 - "runs/exceptions/__init__.py"
Cohesion: 0.14
Nodes (14): SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidEndedAt, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens, SEAgentRunInvalidReads, SEAgentRunInvalidRepository, SEAgentRunInvalidRequest (+6 more)

### Community 53 - "Severity"
Cohesion: 0.10
Nodes (8): Severity, TriageStage, TriageState, SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 55 - "masked_copy.py"
Cohesion: 0.13
Nodes (5): CopyRead, CopyState, CopyTool, ReadOutcome, CopyReadService

### Community 56 - "usage_event.py"
Cohesion: 0.13
Nodes (7): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent

### Community 57 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 61 - "refusal_code.py"
Cohesion: 0.14
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 62 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 66 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 67 - "HealthStatus"
Cohesion: 0.09
Nodes (5): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, get_health()

### Community 68 - "codes"
Cohesion: 0.07
Nodes (26): codes, OPERATION-NOT-SUPPORTED-01, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference (+18 more)

### Community 69 - "models/intake/exceptions/__init__.py"
Cohesion: 0.15
Nodes (10): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+2 more)

### Community 70 - "right_change.py"
Cohesion: 0.12
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 71 - "AgentRunRepository"
Cohesion: 0.12
Nodes (4): AgentRunRepository, SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 73 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 74 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 78 - "copies_router.py"
Cohesion: 0.14
Nodes (5): SECopyError, SECopyNotFoundError, SECopyReadRefusedError, SECopyRefreshFailedError, SECopyRunBoundToAnotherCompanyError

### Community 80 - "AgentRead"
Cohesion: 0.12
Nodes (5): AgentRead, SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException

### Community 81 - "opaque_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 83 - "error_code_entry.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 84 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 85 - "SEGithubIssueDraftInvalidLabels"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 86 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 87 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 88 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 89 - "company_context_middleware.py"
Cohesion: 0.18
Nodes (4): ProblemBuilder, ProblemResponse, RefusalHandler, RequestContextStore

### Community 90 - "AuditPage"
Cohesion: 0.12
Nodes (3): get_audit_service(), list_audit(), AuditPage

### Community 91 - "CountryPack"
Cohesion: 0.15
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 92 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 93 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 94 - "agent_rights_router.py"
Cohesion: 0.14
Nodes (4): change_right(), list_rights(), SEAgentRightForbiddenError, SEAgentRightsError

### Community 97 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 98 - "SEInvalidRefreshRequestException"
Cohesion: 0.16
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 99 - "SEInvalidCompanyProfileException"
Cohesion: 0.16
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 100 - "TriageTimeLeft"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 102 - "country_pack_exceptions.py"
Cohesion: 0.17
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 103 - "PlatformConfig"
Cohesion: 0.14
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 105 - "IntakeReceipt"
Cohesion: 0.15
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 106 - "AgentWrite"
Cohesion: 0.15
Nodes (4): AgentWrite, SEAgentWriteInvalidKind, SEAgentWriteInvalidReference, SEInvalidAgentWriteException

### Community 107 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 110 - "synthetic_company_exceptions.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 113 - "exceptions/errors/__init__.py"
Cohesion: 0.21
Nodes (6): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 114 - "utc_timestamp.py"
Cohesion: 0.17
Nodes (3): SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 116 - "SEDevopsConfigInvalidStore"
Cohesion: 0.20
Nodes (3): SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 118 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 120 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 121 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 124 - "api/exceptions/__init__.py"
Cohesion: 0.26
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 125 - "SEInvalidReadIssueException"
Cohesion: 0.20
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 126 - "ids/exceptions/__init__.py"
Cohesion: 0.22
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 128 - "copy_summary.py"
Cohesion: 0.24
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 129 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 130 - "country_rule.py"
Cohesion: 0.22
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 131 - "countries/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 132 - "erp_models/configuration/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 135 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 136 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 137 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.23
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 139 - "erp_models/exceptions/__init__.py"
Cohesion: 0.30
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 140 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 141 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 146 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 147 - "SEAccessError"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 154 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 155 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 159 - "SEError"
Cohesion: 0.29
Nodes (3): SEError, SEException, SEOperationNotSupportedError

### Community 160 - "SEPostgresTestServerError"
Cohesion: 0.27
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 166 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 167 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 168 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 169 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 171 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 172 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 173 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 176 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

### Community 181 - "SEOutboxError"
Cohesion: 0.38
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 182 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 185 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 194 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 195 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 196 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 197 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 198 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **262 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `UserTicketRepository` connect `UserTicketRepository` to `RequestService`, `user_ticket_service.py`, `GithubInstallationToken`, `UserFeatureService`, `typing`, `user_ticket_repository.py`, `user_feature_service.py`?**
  _High betweenness centrality (0.044) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.02984734563681932 - nodes in this community are weakly interconnected._
- **Why does `NoPayload` connect `NoPayload` to `VulnerabilityRepository`, `RequestService`, `user_ticket_service.py`, `UserFeatureService`, `AgentRunRepository`, `AuditEntry`, `erp_devops/api/dependencies.py`, `AgentRunService`, `CopyRepository`, `typing`, `user_ticket_repository.py`, `GithubAdvisory`, `AgentRight`, `MaskedCopy`, `TriageService`, `user_feature_service.py`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `logging` be split into smaller, more focused modules?**
  _Cohesion score 0.03659447348767737 - nodes in this community are weakly interconnected._
- **Why does `PostgresTestServer` connect `postgres/exceptions/__init__.py` to `SyntheticCatalog`, `PostgresServerConfig`, `PostgresConnection`, `StandInServer`, `.data_dir`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._