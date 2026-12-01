# Graph Report - devops

## Corpus Check
- 260 files · ~59,683 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2615 nodes · 5750 edges · 181 communities (59 shown, 122 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 271 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- requests/exceptions/__init__.py
- NoPayload
- typing
- vulnerability_case.py
- UserTicketRepository
- request_service.py
- dependencies.py
- StoreConfig
- models/triage/exceptions/__init__.py
- agent_run_router.py
- TriageService
- github
- user_ticket_service.py
- AppFactory
- UserTicketService
- IntakeRecord
- UserFeatureService
- AgentRun
- request_item.py
- Triage
- file
- get_logger
- user_ticket_repository.py
- AuditService
- ReadIssue
- AgentRunService
- user_feature_service.py
- triage_targets/exceptions/__init__.py
- RequestItem
- sanitiser_catalog.py
- runs/exceptions/__init__.py
- AgentRunRepository
- VulnerabilityRepository
- reads/exceptions/__init__.py
- PageFilter
- RequestService
- SEInvalidAuditEntryException
- Reach
- tickets/exceptions/__init__.py
- AgentRead
- screenshots/exceptions/__init__.py
- github_issue_draft.py
- items/exceptions/__init__.py
- codes
- IntakeConfig
- SEInvalidListPageException
- SEInvalidUserTicketItemException
- AgentPermission
- ReadRequest
- SEInvalidAuditQueryException
- SEInvalidUserTicketDetailException
- UserTicketDetail
- AgentRight
- AgentRightRepository
- problem_handler.py
- github_app_config.py
- config/intake/exceptions/__init__.py
- advisories/exceptions/__init__.py
- intake_record.py
- LogService
- IntakeSubmission
- SEInvalidTriageCreationException
- TriageTarget
- TriageTargetsConfig
- RightChange
- GithubAdvisory
- models/intake/exceptions/__init__.py
- ProblemHandler
- SEInvalidGithubInstallationTokenException
- rights/exceptions/__init__.py
- models/audit/exceptions/__init__.py
- GithubAppConfig
- intake_submission.py
- MaskRegion
- MaskedScreenshot
- SEInvalidSecurityTermCatalogException
- get_user_ticket
- operation_problem_handler.py
- SEJsonLinesFileError
- list_requests
- change_right
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- TriageSummary
- .create
- storage/request/exceptions/__init__.py
- SEGithubIssueQueryInvalidLabel
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- AgentRightsService
- GithubAdvisoryDraft
- IntakeReceipt
- AgentWrite
- TriageTimeLeft
- SEAgentRightRecordUnreadableError
- BaseRepository
- github/exceptions/__init__.py
- SEAgentRunDuplicateError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEAuditRecordUnreadableError
- list_user_features
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 67 edges
2. `NoPayload` - 66 edges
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
- `AppFactory` --uses--> `AgentRightsService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/agent_rights/agent_rights_service.py
- `AppFactory` --uses--> `AgentRunService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/agent_run/agent_run_service.py
- `AppFactory` --uses--> `AuditService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/audit/audit_service.py
- `AppFactory` --uses--> `ConfigurationService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/configuration/configuration_service.py

## Import Cycles
- None detected.

## Communities (181 total, 122 thin omitted)

### Community 0 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 1 - "NoPayload"
Cohesion: 0.05
Nodes (4): NoPayload, ConfigurationRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 2 - "typing"
Cohesion: 0.11
Nodes (7): AuditEntry, ActorRole, AuditDecision, AuditKind, AuditingService, AuditRepository, JsonLinesRepository

### Community 3 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 5 - "request_service.py"
Cohesion: 0.09
Nodes (6): BaseService, ListPage, TicketDraft, SecurityTermCatalog, ConfigurationService, TicketDraftService

### Community 6 - "dependencies.py"
Cohesion: 0.08
Nodes (10): get_agent_rights_service(), get_health_service(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), health(), ServiceHealthState (+2 more)

### Community 7 - "StoreConfig"
Cohesion: 0.08
Nodes (8): SEDevopsConfigInvalidStore, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException, SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 8 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 9 - "agent_run_router.py"
Cohesion: 0.09
Nodes (15): RunProblemBuilder, SEAgentRunInvalidCostUsd, SEAgentRunInvalidCustomerRef, SEAgentRunInvalidEndedAt, SEAgentRunInvalidInputTokens, SEAgentRunInvalidOutputTokens, SEAgentRunInvalidReads, SEAgentRunInvalidRepository (+7 more)

### Community 10 - "TriageService"
Cohesion: 0.10
Nodes (5): Severity, TriageStage, TriageState, TriageCreation, TriageService

### Community 11 - "github"
Cohesion: 0.05
Nodes (37): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+29 more)

### Community 12 - "user_ticket_service.py"
Cohesion: 0.12
Nodes (10): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState (+2 more)

### Community 13 - "AppFactory"
Cohesion: 0.07
Nodes (5): AppFactory, AppLifespan, DevopsConfig, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 16 - "UserFeatureService"
Cohesion: 0.09
Nodes (3): IntakeRecordQuery, IssueFilter, UserFeatureService

### Community 18 - "request_item.py"
Cohesion: 0.11
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 20 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 21 - "get_logger"
Cohesion: 0.11
Nodes (6): get_agent_run_service(), get_logger(), authorise_read(), get_run(), list_runs(), record_run()

### Community 22 - "user_ticket_repository.py"
Cohesion: 0.11
Nodes (8): GithubInstallationToken, GithubIssueDraft, GithubSubIssueLink, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 23 - "AuditService"
Cohesion: 0.09
Nodes (5): get_audit_service(), list_audit(), AuditPage, AuditQuery, AuditService

### Community 24 - "ReadIssue"
Cohesion: 0.12
Nodes (7): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, ReadIssue

### Community 25 - "AgentRunService"
Cohesion: 0.09
Nodes (3): ReadTarget, WriteKind, AgentRunService

### Community 26 - "user_feature_service.py"
Cohesion: 0.15
Nodes (8): GithubIssueQuery, SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 27 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 29 - "sanitiser_catalog.py"
Cohesion: 0.11
Nodes (6): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, YamlCatalog

### Community 31 - "runs/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEAgentWriteInvalidKind, SEAgentWriteInvalidReference, SEInvalidAgentWriteException, SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef (+3 more)

### Community 32 - "AgentRunRepository"
Cohesion: 0.10
Nodes (4): AgentRunRepository, SEAgentRunAlreadyStoredError, SEAgentRunRecordUnreadableError, SEAgentRunStorageError

### Community 34 - "reads/exceptions/__init__.py"
Cohesion: 0.19
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 37 - "SEInvalidAuditEntryException"
Cohesion: 0.12
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 38 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 39 - "tickets/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity (+1 more)

### Community 40 - "AgentRead"
Cohesion: 0.12
Nodes (5): AgentRead, SEAgentReadInvalidCustomerRef, SEAgentReadInvalidReference, SEAgentReadInvalidTarget, SEInvalidAgentReadException

### Community 41 - "screenshots/exceptions/__init__.py"
Cohesion: 0.16
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 43 - "github_issue_draft.py"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 44 - "items/exceptions/__init__.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 45 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 47 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 48 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 49 - "AgentPermission"
Cohesion: 0.15
Nodes (8): AgentPermission, RightAction, SEAgentRightInvalidChangedAt, SEAgentRightInvalidChangedBy, SEAgentRightInvalidGranted, SEAgentRightInvalidPermission, SEAgentRightInvalidRepository, SEInvalidAgentRightException

### Community 51 - "SEInvalidAuditQueryException"
Cohesion: 0.13
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 52 - "SEInvalidUserTicketDetailException"
Cohesion: 0.13
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 56 - "problem_handler.py"
Cohesion: 0.17
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 57 - "github_app_config.py"
Cohesion: 0.18
Nodes (8): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException

### Community 58 - "config/intake/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException

### Community 59 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 60 - "intake_record.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 63 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 71 - "models/intake/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException

### Community 73 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.19
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 74 - "rights/exceptions/__init__.py"
Cohesion: 0.30
Nodes (5): SEInvalidRightChangeException, SERightChangeInvalidAction, SERightChangeInvalidActor, SERightChangeInvalidPermission, SERightChangeInvalidRepository

### Community 75 - "models/audit/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 77 - "intake_submission.py"
Cohesion: 0.24
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 80 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 81 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 82 - "operation_problem_handler.py"
Cohesion: 0.24
Nodes (4): OperationProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError

### Community 84 - "SEJsonLinesFileError"
Cohesion: 0.20
Nodes (3): SEJsonLinesFileError, SEJsonLinesFileUnreadableError, SEJsonLinesFileUnwritableError

### Community 85 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 92 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 96 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 97 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

## Knowledge Gaps
- **122 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `NoPayload` connect `NoPayload` to `typing`, `request_service.py`, `dependencies.py`, `TriageService`, `user_ticket_service.py`, `AppFactory`, `UserTicketService`, `UserFeatureService`, `Triage`, `user_ticket_repository.py`, `AuditService`, `AgentRunService`, `user_feature_service.py`, `RequestItem`, `AgentRunRepository`, `VulnerabilityRepository`, `RequestService`, `UserTicketDetail`, `AgentRightRepository`, `LogService`, `GithubAdvisory`, `AgentRightsService`?**
  _High betweenness centrality (0.089) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0597567424643046 - nodes in this community are weakly interconnected._
- **Why does `RequestService` connect `RequestService` to `requests/exceptions/__init__.py`, `NoPayload`, `UserTicketRepository`, `request_service.py`, `dependencies.py`, `user_ticket_service.py`, `AppFactory`, `IntakeRecord`, `UserFeatureService`, `user_ticket_repository.py`, `RequestItem`, `sanitiser_catalog.py`, `._file_issues`, `VulnerabilityRepository`, `IntakeConfig`, `IntakeSubmission`, `GithubAppConfig`, `MaskedScreenshot`, `list_requests`, `GithubAdvisoryDraft`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._
- **Are the 16 inferred relationships involving `NoPayload` (e.g. with `AgentRightsService` and `AgentRunService`) actually correct?**
  _`NoPayload` has 16 INFERRED edges - model-reasoned connections that need verification._
- **Should `NoPayload` be split into smaller, more focused modules?**
  _Cohesion score 0.04576271186440678 - nodes in this community are weakly interconnected._
- **Why does `UserTicketService` connect `UserTicketService` to `NoPayload`, `UserTicketRepository`, `request_service.py`, `dependencies.py`, `TriageSummary`, `user_ticket_service.py`, `AppFactory`, `GithubAppConfig`, `IntakeConfig`, `IntakeRecord`, `get_user_ticket`, `UserFeatureService`, `UserTicketDetail`, `ReadIssue`, `user_feature_service.py`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._