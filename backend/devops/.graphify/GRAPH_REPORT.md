# Graph Report - devops

## Corpus Check
- 323 files · ~73,835 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3214 nodes · 7019 edges · 209 communities (71 shown, 138 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 352 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- typing
- RequestService
- UserTicketRepository
- config/intake/exceptions/__init__.py
- logging
- AuditEntry
- NoPayload
- AgentRight
- requests/exceptions/__init__.py
- MaskedCopy
- triage_targets/exceptions/__init__.py
- app_factory.py
- vulnerability_case.py
- devops_config.py
- RequestRepository
- UserTicketService
- github
- CopyMcpServer
- user_ticket_repository.py
- TriageService
- agent_run_router.py
- models/triage/exceptions/__init__.py
- AppFactory
- BaseService
- service/exceptions/__init__.py
- masking/exceptions/__init__.py
- AgentRun
- SEInvalidCompanySnapshotException
- agent_run.py
- request_item.py
- PageFilter
- runs/exceptions/__init__.py
- file
- AgentRunService
- Triage
- reads/exceptions/__init__.py
- agent_right.py
- VulnerabilityRepository
- models/audit/exceptions/__init__.py
- SEInvalidMaskedCopyException
- filters/exceptions/__init__.py
- AgentRunRepository
- SECopyStorageUnreadableError
- CopyReadService
- GithubIssueDraft
- Reach
- items/exceptions/__init__.py
- AgentRead
- audit_page.py
- store_config.py
- ConfigurationRepository
- codes
- Masker
- copy_read.py
- SEInvalidAuditQueryException
- problem_handler.py
- models/copies/exceptions/__init__.py
- models/intake/exceptions/__init__.py
- screenshots/exceptions/__init__.py
- tickets/exceptions/__init__.py
- CopiesRouter
- ProblemHandler
- SEInvalidMcpServerEntryException
- advisories/exceptions/__init__.py
- intake_receipt.py
- SEInvalidIntakeRecordException
- SEInvalidTriageSummaryException
- SEInvalidTriageCreationException
- SEInvalidSanitiserCatalogException
- api/exceptions/__init__.py
- GithubAdvisory
- github/exceptions/__init__.py
- Runnable
- CopySummary
- MaskRegion
- UserTicketItem
- ticket_draft.py
- SEInvalidSecurityTermCatalogException
- operation_problem_handler.py
- McpServerEntry
- SEInvalidCopySummaryException
- list_requests
- user_ticket.py
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- JsonLinesRepository
- RefreshRequest
- GithubAdvisoryDraft
- GithubInstallationToken
- AgentWrite
- TriageTimeLeft
- default
- UserFeatureItem
- SEAgentRightForbiddenError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEAgentRightRecordUnreadableError
- SEAuditRecordUnreadableError
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `NoPayload` - 70 edges
2. `RequestService` - 67 edges
3. `UserTicketService` - 54 edges
4. `AuditEntry` - 44 edges
5. `ListPage` - 42 edges
6. `UserFeatureService` - 42 edges
7. `UserTicketRepository` - 41 edges
8. `AgentRunService` - 38 edges
9. `IntakeRecord` - 37 edges
10. `AgentRun` - 36 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `OperationProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/operation_problem_handler.py
- `AppFactory` --uses--> `CopyMcpServer`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/mcp/copy_mcp_server.py
- `AppFactory` --uses--> `CopiesRouter`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/v1/copies/copies_router.py
- `AppFactory` --uses--> `AgentRightsService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/agent_rights/agent_rights_service.py
- `AppFactory` --uses--> `AgentRunService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/agent_run/agent_run_service.py

## Import Cycles
- None detected.

## Communities (209 total, 138 thin omitted)

### Community 0 - "typing"
Cohesion: 0.07
Nodes (15): IntakeConfig, UserFeatureLabel, UserLabel, UserTicketLabel, IntakeRoute, IntakeRecordQuery, MaskedScreenshot, FeatureState (+7 more)

### Community 1 - "RequestService"
Cohesion: 0.05
Nodes (4): IntakeRecord, IntakeSubmission, RequestItem, RequestService

### Community 2 - "UserTicketRepository"
Cohesion: 0.05
Nodes (3): GithubSubIssueLink, ReadIssue, UserTicketRepository

### Community 3 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 4 - "logging"
Cohesion: 0.05
Nodes (8): RunnableFactory, AsyncRunnable, CompanyProfile, CopyRefreshJob, CopyServices, HealthDataGuard, CopyRefreshJobFactory, CopyRepository

### Community 5 - "AuditEntry"
Cohesion: 0.07
Nodes (11): list_audit(), AuditEntry, AuditPage, AuditQuery, ActorRole, AuditDecision, AuditKind, StoreConfig (+3 more)

### Community 6 - "NoPayload"
Cohesion: 0.04
Nodes (3): NoPayload, ListPage, LogService

### Community 7 - "AgentRight"
Cohesion: 0.06
Nodes (8): change_right(), list_rights(), AgentRight, AgentPermission, RightAction, RightChange, AgentRightsService, AgentRightRepository

### Community 8 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 9 - "MaskedCopy"
Cohesion: 0.07
Nodes (10): CompanySnapshot, CopyState, MaskedCopy, MaskingCatalog, MaskingRules, SECopyError, SECopyNotFoundError, SECopyReadRefusedError (+2 more)

### Community 10 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 11 - "app_factory.py"
Cohesion: 0.07
Nodes (14): get_agent_rights_service(), get_audit_service(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), list_user_features(), get_draft() (+6 more)

### Community 12 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 13 - "devops_config.py"
Cohesion: 0.07
Nodes (11): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException (+3 more)

### Community 14 - "RequestRepository"
Cohesion: 0.05
Nodes (5): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError, RequestRepository

### Community 15 - "UserTicketService"
Cohesion: 0.06
Nodes (4): GithubIssueQuery, ReadView, UserTicketDetail, UserTicketService

### Community 16 - "github"
Cohesion: 0.04
Nodes (44): copies, audit_path, copies_dir, hds_certified_path, health_data_sectors, masking_catalog_path, source_dir, acknowledge_within_h (+36 more)

### Community 18 - "user_ticket_repository.py"
Cohesion: 0.09
Nodes (11): BaseRepository, EntityOperations, GithubAppConfig, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SEJsonLinesFileError, SEJsonLinesFileUnreadableError (+3 more)

### Community 19 - "TriageService"
Cohesion: 0.09
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 20 - "agent_run_router.py"
Cohesion: 0.09
Nodes (9): get_agent_run_service(), get_logger(), authorise_read(), get_run(), list_runs(), record_run(), RunProblemBuilder, SEAgentRunDuplicateError (+1 more)

### Community 21 - "models/triage/exceptions/__init__.py"
Cohesion: 0.11
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 22 - "AppFactory"
Cohesion: 0.08
Nodes (6): AppFactory, AppLifespan, DevopsConfig, ConfigurationService, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 23 - "BaseService"
Cohesion: 0.08
Nodes (6): get_health_service(), health(), BaseService, ServiceHealthState, ServiceHealth, HealthService

### Community 24 - "service/exceptions/__init__.py"
Cohesion: 0.10
Nodes (7): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 25 - "masking/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 27 - "SEInvalidCompanySnapshotException"
Cohesion: 0.09
Nodes (8): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException

### Community 28 - "agent_run.py"
Cohesion: 0.11
Nodes (14): SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidEndedAt, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens, SEAgentRunInvalidReads, SEAgentRunInvalidRepository, SEAgentRunInvalidRequest (+6 more)

### Community 29 - "request_item.py"
Cohesion: 0.11
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 31 - "runs/exceptions/__init__.py"
Cohesion: 0.11
Nodes (11): SEAgentWriteInvalidKind, SEAgentWriteInvalidReference, SEInvalidAgentWriteException, SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef (+3 more)

### Community 32 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 33 - "AgentRunService"
Cohesion: 0.11
Nodes (4): ReadTarget, WriteKind, ReadRequest, AgentRunService

### Community 35 - "reads/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId (+3 more)

### Community 36 - "agent_right.py"
Cohesion: 0.14
Nodes (11): SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException, SEInvalidRightChangeException, SERightChangeInvalidAction (+3 more)

### Community 38 - "models/audit/exceptions/__init__.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 39 - "SEInvalidMaskedCopyException"
Cohesion: 0.10
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 40 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 41 - "AgentRunRepository"
Cohesion: 0.12
Nodes (4): AgentRunRepository, SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 42 - "SECopyStorageUnreadableError"
Cohesion: 0.10
Nodes (3): SECompanySourceNotFoundError, SECopyStorageError, SECopyStorageUnreadableError

### Community 43 - "CopyReadService"
Cohesion: 0.12
Nodes (4): CopyRead, CopyTool, ReadOutcome, CopyReadService

### Community 44 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 45 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 46 - "items/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue (+2 more)

### Community 48 - "AgentRead"
Cohesion: 0.12
Nodes (5): AgentRead, SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException

### Community 50 - "audit_page.py"
Cohesion: 0.14
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 51 - "store_config.py"
Cohesion: 0.15
Nodes (4): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath

### Community 52 - "ConfigurationRepository"
Cohesion: 0.12
Nodes (3): ConfigurationRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 53 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 55 - "copy_read.py"
Cohesion: 0.15
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 56 - "SEInvalidAuditQueryException"
Cohesion: 0.13
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 58 - "problem_handler.py"
Cohesion: 0.17
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 59 - "models/copies/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 60 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 61 - "screenshots/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 62 - "tickets/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 65 - "SEInvalidMcpServerEntryException"
Cohesion: 0.16
Nodes (4): SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl

### Community 66 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 67 - "intake_receipt.py"
Cohesion: 0.16
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 68 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 69 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 71 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 73 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 76 - "api/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId

### Community 78 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 85 - "ticket_draft.py"
Cohesion: 0.24
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 87 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 88 - "operation_problem_handler.py"
Cohesion: 0.24
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError

### Community 90 - "SEInvalidCopySummaryException"
Cohesion: 0.23
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 93 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 94 - "user_ticket.py"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 100 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 111 - "default"
Cohesion: 0.29
Nodes (6): countries, default, personal_data_fields, secret_fields, text_patterns, mask

## Knowledge Gaps
- **138 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `typing`, `AgentRunService`, `RequestService`, `logging`, `AuditEntry`, `VulnerabilityRepository`, `AgentRight`, `AgentRunRepository`, `MaskedCopy`, `app_factory.py`, `GithubAdvisory`, `UserTicketService`, `user_ticket_repository.py`, `TriageService`, `ConfigurationRepository`, `AppFactory`, `BaseService`?**
  _High betweenness centrality (0.111) - this node is a cross-community bridge._
- **Are the 17 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 17 INFERRED edges - model-reasoned connections that need verification._
- **Should `typing` be split into smaller, more focused modules?**
  _Cohesion score 0.06843090082865544 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `typing`, `UserTicketRepository`, `VulnerabilityRepository`, `NoPayload`, `requests/exceptions/__init__.py`, `GithubAdvisoryDraft`, `app_factory.py`, `GithubIssueDraft`, `RequestRepository`, `UserTicketService`, `user_ticket_repository.py`, `AppFactory`, `BaseService`, `list_requests`, `PageFilter`?**
  _High betweenness centrality (0.064) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.04972972972972973 - nodes in this community are weakly interconnected._
- **Why does `GithubAppConfig` connect `user_ticket_repository.py` to `typing`, `RequestService`, `UserTicketRepository`, `config/intake/exceptions/__init__.py`, `VulnerabilityRepository`, `app_factory.py`, `devops_config.py`, `RequestRepository`, `UserTicketService`, `AppFactory`, `.__init__`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._