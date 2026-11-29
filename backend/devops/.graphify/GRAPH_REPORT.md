# Graph Report - devops

## Corpus Check
- 195 files · ~37,455 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1733 nodes · 3580 edges · 116 communities (42 shown, 74 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 175 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- models/github/exceptions/__init__.py
- IntakeConfig
- requests.py
- requests/exceptions/__init__.py
- vulnerability_case.py
- GithubAppClient
- problem_handler.py
- IntakeRecord
- intake/screenshots/exceptions/__init__.py
- sanitiser_catalog.py
- typing
- ListPager
- models/triage/exceptions/__init__.py
- github
- request_reader.py
- triage.py
- triage_targets/exceptions/__init__.py
- advisories/exceptions/__init__.py
- PageFilter
- SEInvalidRequestItemException
- file
- Reach
- issue_reader.py
- filters/exceptions/__init__.py
- app_factory.py
- Triage
- SecretFileReader
- pydantic
- issues/exceptions/__init__.py
- items/exceptions/__init__.py
- codes
- HealthService
- SEInvalidListPageException
- SEInvalidUserFeatureItemException
- SEInvalidTicketDraftException
- models/reads/exceptions/__init__.py
- UserTicketDetail
- github_app_client.py
- github_app_config.py
- GithubAppConfig
- intake_record.py
- SEInvalidUserTicketDetailException
- IntakeRecordRepository
- Clock
- TriageTargetsConfig
- TriageTarget
- GithubIssueDraft
- SEIntakeReceiptInvalidReference
- models/intake/exceptions/__init__.py
- tickets/exceptions/__init__.py
- TicketLabelReader
- intake_record_repository.py
- SELoggingConfigInvalidError
- GithubIssue
- SEServiceHealthInvalidStatus
- TriageSummary
- TriageTimeLeft
- SEDevopsConfigInvalidError
- ReadView
- MaskedScreenshot
- SETriageTransitionError
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `IntakeService` - 40 edges
2. `GithubAppClient` - 40 edges
3. `IssueReader` - 39 edges
4. `IntakeRecord` - 30 edges
5. `RequestReader` - 30 edges
6. `IntakeSubmission` - 26 edges
7. `Triage` - 25 edges
8. `IntakeConfig` - 24 edges
9. `RequestItem` - 23 edges
10. `ListPage` - 23 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `DevopsConfig`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/models/config/devops_config.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/health/health_service.py
- `AppFactory` --uses--> `IntakeService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/intake/intake_service.py
- `AppFactory` --uses--> `IssueReader`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/reads/issue_reader.py
- `AppFactory` --uses--> `RequestReader`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/reads/request_reader.py

## Import Cycles
- None detected.

## Communities (116 total, 74 thin omitted)

### Community 0 - "models/github/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException (+6 more)

### Community 1 - "IntakeConfig"
Cohesion: 0.06
Nodes (17): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+9 more)

### Community 2 - "requests.py"
Cohesion: 0.07
Nodes (14): get_health_service(), get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), get_request(), list_requests(), submit() (+6 more)

### Community 3 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 4 - "vulnerability_case.py"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 6 - "problem_handler.py"
Cohesion: 0.06
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 7 - "IntakeRecord"
Cohesion: 0.07
Nodes (3): IntakeReceipt, IntakeRecord, IntakeSubmission

### Community 8 - "intake/screenshots/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 9 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 10 - "typing"
Cohesion: 0.10
Nodes (8): IntakeRoute, SecurityTermCatalog, SanitiserCatalog, IntakeService, CallRetrier, RouteSelector, SummarySanitiser, ScreenshotMasker

### Community 11 - "ListPager"
Cohesion: 0.09
Nodes (8): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, ListPager

### Community 12 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+6 more)

### Community 13 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 14 - "request_reader.py"
Cohesion: 0.11
Nodes (6): UserLabel, RequestItem, TicketDraft, RequestKind, RequestState, RequestReader

### Community 15 - "triage.py"
Cohesion: 0.12
Nodes (4): Severity, TriageStage, TriageState, TriageService

### Community 16 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 17 - "advisories/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 19 - "SEInvalidRequestItemException"
Cohesion: 0.09
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 20 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 21 - "Reach"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 22 - "issue_reader.py"
Cohesion: 0.18
Nodes (7): UserFeatureLabel, UserTicketLabel, FeatureState, TicketState, UserFeatureItem, UserTicketItem, IssueReader

### Community 23 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 24 - "app_factory.py"
Cohesion: 0.13
Nodes (5): AppFactory, AppLifespan, ReadProblemHandler, ConfigService, LoggingService

### Community 27 - "SecretFileReader"
Cohesion: 0.11
Nodes (3): SESecretError, SESecretUnreadableError, SecretFileReader

### Community 28 - "pydantic"
Cohesion: 0.16
Nodes (3): ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 29 - "issues/exceptions/__init__.py"
Cohesion: 0.17
Nodes (8): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 30 - "items/exceptions/__init__.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 31 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 32 - "HealthService"
Cohesion: 0.15
Nodes (4): health(), ServiceHealthState, ServiceHealth, HealthService

### Community 33 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 34 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 35 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 36 - "models/reads/exceptions/__init__.py"
Cohesion: 0.17
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 38 - "github_app_client.py"
Cohesion: 0.15
Nodes (5): GithubAdvisoryDraft, GithubAdvisory, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 39 - "github_app_config.py"
Cohesion: 0.13
Nodes (3): DevopsConfig, SEDevopsConfigInvalidTriageTargets, SEInvalidDevopsConfigException

### Community 41 - "intake_record.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 42 - "SEInvalidUserTicketDetailException"
Cohesion: 0.16
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 50 - "SEIntakeReceiptInvalidReference"
Cohesion: 0.19
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 51 - "models/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 52 - "tickets/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 54 - "intake_record_repository.py"
Cohesion: 0.27
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 62 - "ReadView"
Cohesion: 0.32
Nodes (3): ReadView, TriageSeverity, TriageState

## Knowledge Gaps
- **74 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `models/github/exceptions/__init__.py`, `.from_config`, `github_app_client.py`, `GithubAppConfig`, `typing`, `GithubIssueDraft`, `issue_reader.py`, `GithubIssue`, `SecretFileReader`?**
  _High betweenness centrality (0.054) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `models/github/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053939714436805924 - nodes in this community are weakly interconnected._
- **Why does `IssueReader` connect `issue_reader.py` to `IntakeConfig`, `requests.py`, `.from_config`, `GithubAppClient`, `UserTicketDetail`, `IntakeRecord`, `GithubAppConfig`, `ListPager`, `IntakeRecordRepository`, `.get_ticket`, `TicketLabelReader`, `app_factory.py`, `SecretFileReader`, `ReadView`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `IntakeConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.06497175141242938 - nodes in this community are weakly interconnected._
- **Why does `IntakeService` connect `typing` to `IntakeConfig`, `requests.py`, `GithubAppClient`, `github_app_client.py`, `IntakeRecord`, `GithubAppConfig`, `problem_handler.py`, `IntakeRecordRepository`, `request_reader.py`, `GithubIssueDraft`, `app_factory.py`, `GithubIssue`, `SecretFileReader`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._