# Graph Report - devops

## Corpus Check
- 330 files · ~33,443 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1597 nodes · 3438 edges · 118 communities (38 shown, 80 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 126 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- models/reads/exceptions/__init__.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- SEInvalidUserTicketDetailException
- IssueReader
- problem_handler.py
- list_pager.py
- file
- SEInvalidTicketDraftException
- SEInvalidUserTicketItemException
- list_page.py
- models/intake/exceptions/__init__.py
- SEInvalidUserFeatureItemException
- HealthService
- SEInvalidUserFeatureException
- security_term_catalog.py
- MaskedScreenshot
- SEInvalidGithubIssueException
- IntakeRecord
- SEInvalidReadIssueException
- codes
- GithubIssueDraft
- intake_service.py
- sanitiser_catalog.py
- GithubAppClient
- request_reader.py
- issue_reader.py
- ReadIssue
- github_app_client.py
- IntakeService
- SEInvalidGithubAdvisoryException
- SEInvalidGithubIssueDraftException
- SEInvalidGithubInstallationTokenException
- ListPager
- github
- SEInvalidMaskRegionException
- .from_config
- SEInvalidIntakeReceiptException
- SEInvalidIntakeSubmissionException
- RequestItem
- SEInvalidUserTicketException
- SEInvalidTriageSummaryException
- models/github/exceptions/__init__.py
- IntakeSubmission
- MaskRegion
- reads/enums/__init__.py
- TicketLabelReader
- SEInvalidServiceHealthException
- ConfigFileRepository
- SecretFileReader
- logging_service.py
- GithubAppConfig
- IntakeConfig
- GithubIssue
- UserTicket
- SEIntakeRecordStorageError
- app_factory.py
- config_service.py
- GithubAdvisoryDraft
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SESecretError
- SEInvalidMaskedScreenshotException
- FeatureState
- ReadView
- user_ticket_item.py
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `GithubAppClient` - 40 edges
2. `IntakeService` - 35 edges
3. `IssueReader` - 33 edges
4. `IntakeRecord` - 29 edges
5. `SEInvalidRequestItemException` - 29 edges
6. `IntakeSubmission` - 27 edges
7. `ListPage` - 26 edges
8. `SEInvalidVulnerabilityCaseException` - 25 edges
9. `IntakeConfig` - 24 edges
10. `RequestReader` - 24 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppBuilder`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/http/app_builder.py
- `AppBuilder` --uses--> `HealthRouter`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/api/http/health_router.py
- `AppBuilder` --uses--> `IntakeRouter`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/api/http/intake_router.py
- `AppBuilder` --uses--> `DevopsConfig`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/models/config/devops_config.py
- `AppBuilder` --uses--> `HealthService`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/service/health/health_service.py

## Import Cycles
- None detected.

## Communities (118 total, 80 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "models/reads/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 2 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 3 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 4 - "SEInvalidUserTicketDetailException"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 5 - "IssueReader"
Cohesion: 0.10
Nodes (9): AppBuilder, AppLifespan, ReadProblemHandler, RequestRouter, UserFeatureRouter, UserTicketRouter, ListPage, IssueReader (+1 more)

### Community 6 - "problem_handler.py"
Cohesion: 0.08
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 7 - "list_pager.py"
Cohesion: 0.16
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 8 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 9 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (6): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, TicketDraft

### Community 10 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 11 - "list_page.py"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 12 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 13 - "SEInvalidUserFeatureItemException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 14 - "HealthService"
Cohesion: 0.12
Nodes (4): HealthRouter, ServiceHealthState, ServiceHealth, HealthService

### Community 15 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 16 - "security_term_catalog.py"
Cohesion: 0.12
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, YamlCatalog

### Community 18 - "SEInvalidGithubIssueException"
Cohesion: 0.16
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 20 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 21 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 23 - "intake_service.py"
Cohesion: 0.15
Nodes (4): IntakeRoute, SecurityTermCatalog, SanitiserCatalog, SummarySanitiser

### Community 24 - "sanitiser_catalog.py"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 26 - "request_reader.py"
Cohesion: 0.15
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 27 - "issue_reader.py"
Cohesion: 0.18
Nodes (3): UserFeatureItem, TriageSummary, UserTicketDetail

### Community 29 - "github_app_client.py"
Cohesion: 0.18
Nodes (4): GithubInstallationToken, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 30 - "IntakeService"
Cohesion: 0.18
Nodes (3): IntakeRouter, IntakeReceipt, IntakeService

### Community 31 - "SEInvalidGithubAdvisoryException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 32 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.21
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 33 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.19
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 35 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 37 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 39 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 40 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.19
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 43 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 44 - "SEInvalidTriageSummaryException"
Cohesion: 0.29
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 45 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 59 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 60 - "app_factory.py"
Cohesion: 0.31
Nodes (3): AppFactory, ConfigService, LoggingService

## Knowledge Gaps
- **80 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `IssueReader`, `.from_config`, `GithubAppConfig`, `GithubIssueDraft`, `intake_service.py`, `GithubAdvisoryDraft`, `GithubIssue`, `SecretFileReader`, `issue_reader.py`, `ReadIssue`, `github_app_client.py`, `IntakeService`?**
  _High betweenness centrality (0.063) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `IntakeRecord` connect `IntakeRecord` to `IssueReader`, `field_validator`, `RequestItem`, `models/intake/exceptions/__init__.py`, `IntakeSubmission`, `GithubIssueDraft`, `intake_service.py`, `request_reader.py`, `issue_reader.py`, `IntakeService`?**
  _High betweenness centrality (0.049) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `IntakeService` (e.g. with `AppBuilder` and `IntakeRouter`) actually correct?**
  _`IntakeService` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `models/reads/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06773211567732115 - nodes in this community are weakly interconnected._
- **Why does `IssueReader` connect `IssueReader` to `ListPager`, `.get_ticket`, `list_pager.py`, `SEInvalidUserTicketItemException`, `.__init__`, `TicketLabelReader`, `IntakeRecord`, `SecretFileReader`, `GithubAppConfig`, `IntakeConfig`, `GithubAppClient`, `issue_reader.py`, `ReadIssue`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._