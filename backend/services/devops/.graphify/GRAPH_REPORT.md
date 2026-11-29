# Graph Report - devops

## Corpus Check
- 411 files · ~40,892 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1968 nodes · 4213 edges · 129 communities (45 shown, 84 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 128 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- triage_targets/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- github/enums/__init__.py
- requests/exceptions/__init__.py
- requests.py
- GithubAppClient
- user_ticket_detail.py
- sanitiser_catalog.py
- problem_handler.py
- IntakeService
- SEInvalidTriageException
- HealthService
- github
- SEInvalidReachException
- IssueReader
- SEInvalidRequestItemException
- PageFilter
- file
- SEInvalidTriageSummaryException
- SEReadError
- SEInvalidTicketDraftException
- SEInvalidUserTicketItemException
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- IntakeSubmission
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- Triage
- SEInvalidGithubIssueException
- ListPager
- codes
- typing
- SEInvalidReadIssueException
- .from_config
- GithubAdvisory
- SEInvalidGithubInstallationTokenException
- reads/enums/__init__.py
- triage_service.py
- TriageService
- RequestItem
- Clock
- GithubAppConfig
- SEInvalidTriageTimeLeftException
- intake_receipt.py
- intake_submission.py
- SEInvalidMaskRegionException
- MaskedScreenshot
- app_factory.py
- SEInvalidUserTicketException
- models/reads/exceptions/__init__.py
- SEInvalidPageFilterException
- intake_service.py
- models/github/exceptions/__init__.py
- MaskRegion
- details/__init__.py
- SELoggingConfigInvalidError
- AppFactory
- UserTicket
- SEGithubError
- SEIntakeRecordStorageError
- masked_screenshot.py
- AppLifespan
- DevopsConfig
- devops_config.py
- TicketLabelReader
- SEDevopsConfigError
- SETriageTransitionError
- SEConfigStorageError
- SESecretError
- SEInvalidIssueFilterException
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `GithubAppClient` - 40 edges
2. `IntakeService` - 36 edges
3. `IssueReader` - 34 edges
4. `IntakeRecord` - 29 edges
5. `SEInvalidRequestItemException` - 29 edges
6. `IntakeSubmission` - 26 edges
7. `SEInvalidTriageException` - 25 edges
8. `SEInvalidVulnerabilityCaseException` - 25 edges
9. `RequestReader` - 25 edges
10. `IntakeConfig` - 24 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppLifespan`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/app_lifespan.py
- `AppFactory` --uses--> `DevopsConfig`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/models/config/devops_config.py
- `AppFactory` --uses--> `ConfigService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/config/config_service.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/health/health_service.py
- `AppFactory` --uses--> `IntakeService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/intake/intake_service.py

## Import Cycles
- None detected.

## Communities (129 total, 84 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "github/enums/__init__.py"
Cohesion: 0.05
Nodes (11): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState (+3 more)

### Community 4 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 5 - "requests.py"
Cohesion: 0.08
Nodes (14): get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), get_request(), list_requests(), submit(), list_user_features() (+6 more)

### Community 7 - "user_ticket_detail.py"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 8 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 9 - "problem_handler.py"
Cohesion: 0.08
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 10 - "IntakeService"
Cohesion: 0.08
Nodes (5): GithubAdvisoryDraft, GithubIssueDraft, IntakeReceipt, IntakeRecord, IntakeService

### Community 11 - "SEInvalidTriageException"
Cohesion: 0.15
Nodes (11): SETriageInvalidPriority, SETriageInvalidSeverity, SETriageInvalidStage, SETriageInvalidState, SETriageInvalidTicket, SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution (+3 more)

### Community 12 - "HealthService"
Cohesion: 0.09
Nodes (7): get_health_service(), health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 13 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 14 - "SEInvalidReachException"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 15 - "IssueReader"
Cohesion: 0.09
Nodes (5): UserFeatureItem, UserTicketItem, ReadIssue, UserTicketDetail, IssueReader

### Community 16 - "SEInvalidRequestItemException"
Cohesion: 0.16
Nodes (9): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidCompany, SERequestItemInvalidKind, SERequestItemInvalidReference, SERequestItemInvalidReporter, SEInvalidRequestItemException (+1 more)

### Community 18 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 19 - "SEInvalidTriageSummaryException"
Cohesion: 0.12
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 20 - "SEReadError"
Cohesion: 0.17
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 21 - "SEInvalidTicketDraftException"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 22 - "SEInvalidUserTicketItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 23 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 24 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 25 - "IntakeSubmission"
Cohesion: 0.12
Nodes (5): IntakeConfig, IntakeRoute, IntakeSubmission, SecurityTermCatalog, RouteSelector

### Community 26 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 27 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 30 - "SEInvalidGithubIssueException"
Cohesion: 0.16
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 32 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 34 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 36 - "GithubAdvisory"
Cohesion: 0.16
Nodes (4): GithubAdvisory, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 37 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 38 - "reads/enums/__init__.py"
Cohesion: 0.11
Nodes (4): ReadView, TicketState, TriageSeverity, TriageState

### Community 39 - "triage_service.py"
Cohesion: 0.13
Nodes (3): Severity, TriageStage, TriageState

### Community 44 - "SEInvalidTriageTimeLeftException"
Cohesion: 0.19
Nodes (3): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS

### Community 45 - "intake_receipt.py"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 46 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 47 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 49 - "app_factory.py"
Cohesion: 0.23
Nodes (3): ConfigService, LoggingService, ConfigFileRepository

### Community 51 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 52 - "models/reads/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 53 - "SEInvalidPageFilterException"
Cohesion: 0.29
Nodes (4): SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 55 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 57 - "details/__init__.py"
Cohesion: 0.21
Nodes (4): SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText

### Community 62 - "SEGithubError"
Cohesion: 0.35
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 63 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

## Knowledge Gaps
- **84 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `typing`, `.from_config`, `TicketLabelReader`, `GithubAdvisory`, `SEInvalidGithubInstallationTokenException`, `IntakeService`, `GithubAppConfig`, `IssueReader`, `intake_service.py`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `IntakeRecord` connect `IntakeService` to `typing`, `requests.py`, `RequestItem`, `IssueReader`, `field_validator`, `intake_service.py`, `models/intake/exceptions/__init__.py`, `IntakeSubmission`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `triage_targets/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06376811594202898 - nodes in this community are weakly interconnected._
- **Why does `IssueReader` connect `IssueReader` to `typing`, `TicketLabelReader`, `requests.py`, `GithubAppClient`, `IntakeService`, `GithubAppConfig`, `app_factory.py`, `SEReadError`, `IntakeSubmission`, `AppFactory`, `ListPager`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._