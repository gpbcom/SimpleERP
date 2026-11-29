# Graph Report - devops

## Corpus Check
- 347 files · ~35,245 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1673 nodes · 3608 edges · 129 communities (43 shown, 86 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 118 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- IntakeService
- user_ticket_detail.py
- intake_service.py
- request_reader.py
- issue_reader.py
- user_tickets.py
- SEReadError
- SEInvalidRequestItemException
- SEInvalidTicketDraftException
- user_feature_item.py
- PageFilter
- file
- GithubIssueDraft
- ServiceHealth
- SEInvalidUserTicketItemException
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- codes
- SEInvalidReadIssueException
- IntakeRecordRepository
- SEInvalidGithubInstallationTokenException
- SEInvalidSanitiserCatalogException
- reads/enums/__init__.py
- github
- SEInvalidGithubAdvisoryDraftException
- github/enums/__init__.py
- SEInvalidMaskRegionException
- SEInvalidIntakeReceiptException
- SEInvalidIntakeSubmissionException
- list_requests
- SEInvalidGithubIssueException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- models/reads/exceptions/__init__.py
- SEInvalidPageFilterException
- SEInvalidTriageSummaryException
- SEInvalidSecurityTermCatalogException
- ProblemHandler
- models/github/exceptions/__init__.py
- MaskRegion
- MaskedScreenshot
- details/__init__.py
- GithubAppClient
- ListPager
- ConfigFileRepository
- SESecretError
- GithubIssue
- UserFeature
- UserTicket
- TriageSummary
- service/intake/exceptions/__init__.py
- LoggingService
- TicketLabelReader
- SEGithubError
- SEIntakeRecordStorageError
- GithubAdvisory
- ConfigService
- DevopsConfig
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SEScreenshotUnreadableError
- SEConfigStorageError
- SEInvalidMaskedScreenshotException
- TicketState
- SEInvalidIssueFilterException
- IntakeConfig
- IntakeRoute
- TriageState
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `GithubAppClient` - 40 edges
2. `IntakeService` - 36 edges
3. `IssueReader` - 34 edges
4. `IntakeRecord` - 29 edges
5. `SEInvalidRequestItemException` - 29 edges
6. `IntakeSubmission` - 26 edges
7. `SEInvalidVulnerabilityCaseException` - 25 edges
8. `RequestReader` - 25 edges
9. `IntakeConfig` - 24 edges
10. `ListPage` - 23 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `ReadProblemHandler`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/exception_handlers/read_problem_handler.py
- `AppFactory` --uses--> `DevopsConfig`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/models/config/devops_config.py
- `AppFactory` --uses--> `ConfigService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/config/config_service.py
- `AppFactory` --uses--> `IntakeService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/intake/intake_service.py
- `AppFactory` --uses--> `LoggingService`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/service/logs/logging_service.py

## Import Cycles
- None detected.

## Communities (129 total, 86 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "IntakeService"
Cohesion: 0.07
Nodes (6): GithubAdvisoryDraft, IntakeRecord, IntakeSubmission, IntakeService, RouteSelector, ScreenshotMasker

### Community 4 - "user_ticket_detail.py"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 5 - "intake_service.py"
Cohesion: 0.10
Nodes (5): SecurityTermCatalog, SanitiserCatalog, YamlCatalog, CallRetrier, SummarySanitiser

### Community 6 - "request_reader.py"
Cohesion: 0.09
Nodes (8): AppFactory, AppLifespan, get_health_service(), get_intake_service(), get_request_reader(), RequestItem, HealthService, RequestReader

### Community 7 - "issue_reader.py"
Cohesion: 0.08
Nodes (6): GithubAppConfig, UserTicketItem, ReadIssue, UserTicketDetail, IssueReader, SecretFileReader

### Community 8 - "user_tickets.py"
Cohesion: 0.10
Nodes (8): get_issue_reader(), get_logger(), list_user_features(), get_draft(), get_user_ticket(), list_user_tickets(), IssueFilter, ListPage

### Community 9 - "SEReadError"
Cohesion: 0.13
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 10 - "SEInvalidRequestItemException"
Cohesion: 0.16
Nodes (9): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidCompany, SERequestItemInvalidKind, SERequestItemInvalidReference, SERequestItemInvalidReporter, SEInvalidRequestItemException (+1 more)

### Community 11 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (6): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, TicketDraft

### Community 12 - "user_feature_item.py"
Cohesion: 0.13
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 14 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 15 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 16 - "ServiceHealth"
Cohesion: 0.10
Nodes (5): health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 17 - "SEInvalidUserTicketItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 18 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 19 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 21 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 22 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 24 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 26 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 27 - "reads/enums/__init__.py"
Cohesion: 0.15
Nodes (3): FeatureState, ReadView, TriageSeverity

### Community 28 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 29 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.20
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 30 - "github/enums/__init__.py"
Cohesion: 0.15
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 31 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 32 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 33 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.19
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 35 - "list_requests"
Cohesion: 0.16
Nodes (4): get_request(), list_requests(), submit(), IntakeReceipt

### Community 36 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 37 - "SEInvalidUserFeatureException"
Cohesion: 0.28
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 38 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 39 - "models/reads/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 40 - "SEInvalidPageFilterException"
Cohesion: 0.29
Nodes (4): SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 41 - "SEInvalidTriageSummaryException"
Cohesion: 0.28
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 42 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 44 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 47 - "details/__init__.py"
Cohesion: 0.21
Nodes (4): SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText

### Community 57 - "service/intake/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 60 - "SEGithubError"
Cohesion: 0.35
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 62 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

## Knowledge Gaps
- **86 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `IntakeService`, `intake_service.py`, `issue_reader.py`, `.list_issues`, `GithubIssueDraft`, `GithubIssue`, `SEInvalidGithubInstallationTokenException`, `Response`, `._refuse`, `GithubAdvisory`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `IssueReader` connect `issue_reader.py` to `IntakeService`, `request_reader.py`, `user_tickets.py`, `SEReadError`, `IntakeConfig`, `user_feature_item.py`, `GithubAppClient`, `ListPager`, `IntakeRecordRepository`, `TicketLabelReader`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05213089802130898 - nodes in this community are weakly interconnected._
- **Why does `IntakeService` connect `IntakeService` to `list_requests`, `intake_service.py`, `request_reader.py`, `issue_reader.py`, `._call`, `IntakeConfig`, `GithubIssueDraft`, `GithubAppClient`, `GithubIssue`, `IntakeRecordRepository`?**
  _High betweenness centrality (0.037) - this node is a cross-community bridge._