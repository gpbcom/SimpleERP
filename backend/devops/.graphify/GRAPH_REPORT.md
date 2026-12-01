# Graph Report - devops

## Corpus Check
- 196 files · ~43,034 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1950 nodes · 4178 edges · 145 communities (43 shown, 102 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 182 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- filters/exceptions/__init__.py
- requests/exceptions/__init__.py
- vulnerability_case.py
- triage_targets/exceptions/__init__.py
- UserTicketService
- items/exceptions/__init__.py
- sanitiser_catalog.py
- UserFeatureService
- models/triage/exceptions/__init__.py
- NoPayload
- TriageService
- user_ticket_detail.py
- github
- AppFactory
- reads/exceptions/__init__.py
- file
- HealthService
- Triage
- VulnerabilityRepository
- RequestItem
- ticket_draft_service.py
- GithubIssueDraft
- request_service.py
- Reach
- UserTicketItem
- RequestService
- UserTicketRepository
- ConfigurationRepository
- codes
- SEInvalidListPageException
- user_ticket_service.py
- RequestRepository
- vulnerability_repository.py
- problem_handler.py
- IntakeRecord
- advisories/exceptions/__init__.py
- SEInvalidIntakeRecordException
- SEInvalidTriageCreationException
- user_feature_service.py
- github/exceptions/__init__.py
- GithubAdvisory
- IntakeSubmission
- ReadIssue
- triage_service.py
- LogService
- ProblemHandler
- screenshots/exceptions/__init__.py
- SEInvalidReadIssueException
- GithubSubIssueLink
- models/intake/exceptions/__init__.py
- MaskRegion
- MaskedScreenshot
- UserFeatureItem
- get_user_ticket
- BaseService
- SEDevopsConfigInvalidTriageTargets
- user_ticket.py
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- TicketDraft
- storage/request/exceptions/__init__.py
- AppLifespan
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- GithubAdvisoryDraft
- GithubInstallationToken
- intake_receipt.py
- IntakeReceipt
- TriageTimeLeft
- github/enums.py
- SEOperationNotSupportedError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SEInvalidMaskedScreenshotException
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 67 edges
2. `UserTicketService` - 54 edges
3. `NoPayload` - 47 edges
4. `ListPage` - 42 edges
5. `UserFeatureService` - 42 edges
6. `UserTicketRepository` - 41 edges
7. `IntakeRecord` - 37 edges
8. `Triage` - 31 edges
9. `VulnerabilityRepository` - 31 edges
10. `TriageService` - 30 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/app_lifespan.py
- `AppFactory` --uses--> `OperationProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/operation_problem_handler.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/health/health_service.py
- `AppFactory` --uses--> `LogService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/log/log_service.py
- `AppFactory` --uses--> `RequestService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/request/request_service.py

## Import Cycles
- None detected.

## Communities (145 total, 102 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "filters/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+4 more)

### Community 2 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 3 - "vulnerability_case.py"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 4 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 5 - "UserTicketService"
Cohesion: 0.07
Nodes (4): UserTicketLabel, ReadView, UserTicketDetail, UserTicketService

### Community 6 - "items/exceptions/__init__.py"
Cohesion: 0.08
Nodes (18): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+10 more)

### Community 7 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (10): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+2 more)

### Community 8 - "UserFeatureService"
Cohesion: 0.09
Nodes (12): get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), get_request(), list_requests(), submit() (+4 more)

### Community 9 - "models/triage/exceptions/__init__.py"
Cohesion: 0.09
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 11 - "TriageService"
Cohesion: 0.08
Nodes (3): TriageTarget, TriageTargetsConfig, TriageService

### Community 12 - "user_ticket_detail.py"
Cohesion: 0.10
Nodes (9): FeatureState, TicketState, TriageSeverity, TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState (+1 more)

### Community 13 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 14 - "AppFactory"
Cohesion: 0.09
Nodes (5): AppFactory, DevopsConfig, ConfigurationService, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 15 - "reads/exceptions/__init__.py"
Cohesion: 0.14
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 16 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 17 - "HealthService"
Cohesion: 0.11
Nodes (6): get_health_service(), health(), ServiceHealthState, ServiceHealth, SEReadNotFoundError, HealthService

### Community 22 - "ticket_draft_service.py"
Cohesion: 0.15
Nodes (3): IntakeRecordQuery, SEConfigFileUnreadableError, SEConfigStorageError

### Community 23 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 24 - "request_service.py"
Cohesion: 0.15
Nodes (3): IntakeRoute, RequestKind, RequestState

### Community 25 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 27 - "UserTicketItem"
Cohesion: 0.12
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 31 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 32 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 33 - "user_ticket_service.py"
Cohesion: 0.22
Nodes (6): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 35 - "vulnerability_repository.py"
Cohesion: 0.16
Nodes (5): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 36 - "problem_handler.py"
Cohesion: 0.17
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 38 - "advisories/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 39 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 40 - "SEInvalidTriageCreationException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 41 - "user_feature_service.py"
Cohesion: 0.22
Nodes (3): GithubAppConfig, IntakeConfig, GithubIssueQuery

### Community 42 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 46 - "triage_service.py"
Cohesion: 0.28
Nodes (4): Severity, TriageStage, TriageState, TriageCreation

### Community 48 - "ProblemHandler"
Cohesion: 0.18
Nodes (3): OperationProblemHandler, ProblemHandler, ReadProblemHandler

### Community 49 - "screenshots/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 50 - "SEInvalidReadIssueException"
Cohesion: 0.20
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 53 - "models/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 57 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 59 - "BaseService"
Cohesion: 0.35
Nodes (3): BaseRepository, BaseService, EntityOperations

### Community 61 - "user_ticket.py"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 66 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 70 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 76 - "intake_receipt.py"
Cohesion: 0.31
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

## Knowledge Gaps
- **102 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `filters/exceptions/__init__.py`, `UserTicketService`, `sanitiser_catalog.py`, `UserFeatureService`, `NoPayload`, `AppFactory`, `VulnerabilityRepository`, `RequestItem`, `._file_issues`, `ticket_draft_service.py`, `GithubIssueDraft`, `request_service.py`, `UserTicketRepository`, `RequestRepository`, `IntakeRecord`, `user_feature_service.py`, `IntakeSubmission`, `GithubSubIssueLink`, `MaskedScreenshot`, `BaseService`, `GithubAdvisoryDraft`, `github/enums.py`, `.__init__`?**
  _High betweenness centrality (0.102) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053830227743271224 - nodes in this community are weakly interconnected._
- **Why does `NoPayload` connect `NoPayload` to `TicketDraft`, `user_ticket_service.py`, `vulnerability_repository.py`, `UserTicketService`, `UserFeatureService`, `user_feature_service.py`, `TriageService`, `GithubAdvisory`, `AppFactory`, `LogService`, `triage_service.py`, `HealthService`, `VulnerabilityRepository`, `ticket_draft_service.py`, `request_service.py`, `RequestService`, `ConfigurationRepository`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `UserTicketService` (e.g. with `AppFactory` and `get_user_ticket_service()`) actually correct?**
  _`UserTicketService` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `filters/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06516290726817042 - nodes in this community are weakly interconnected._
- **Why does `ListPage` connect `NoPayload` to `SEInvalidListPageException`, `user_ticket_service.py`, `UserTicketService`, `UserFeatureService`, `user_feature_service.py`, `TriageService`, `AppFactory`, `LogService`, `triage_service.py`, `HealthService`, `ticket_draft_service.py`, `request_service.py`, `get_user_ticket`, `.list`, `BaseService`, `RequestService`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._