# Graph Report - devops

## Corpus Check
- 230 files · ~20,886 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1110 nodes · 2183 edges · 88 communities (29 shown, 59 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 70 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- SEInvalidUserFeatureException
- GithubAppClient
- intake_service.py
- HealthService
- IntakeSubmission
- problem_handler.py
- app_builder.py
- file
- models/intake/exceptions/__init__.py
- security_term_catalog.py
- SEInvalidGithubIssueException
- codes
- sanitiser_catalog.py
- ConfigService
- SEInvalidGithubInstallationTokenException
- SEInvalidGithubIssueDraftException
- github
- intake_receipt.py
- intake_submission.py
- SEInvalidMaskRegionException
- github_app_client.py
- SEInvalidUserTicketException
- intake_record_repository.py
- models/github/exceptions/__init__.py
- MaskRegion
- typing
- SEInvalidGithubAdvisoryDraftException
- IntakeRoute
- UserTicket
- MaskedScreenshot
- storage/github/exceptions/__init__.py
- masked_screenshot.py
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SEConfigStorageError
- SESecretError
- sanitiser_patterns.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `IntakeService` - 35 edges
2. `GithubAppClient` - 29 edges
3. `IntakeSubmission` - 27 edges
4. `SEInvalidVulnerabilityCaseException` - 25 edges
5. `IntakeRecord` - 21 edges
6. `SEInvalidGithubAppConfigException` - 18 edges
7. `SEInvalidIntakeConfigException` - 18 edges
8. `GithubAppConfig` - 18 edges
9. `IntakeConfig` - 18 edges
10. `SEInvalidIntakeRecordException` - 18 edges

## Surprising Connections (you probably didn't know these)
- `AppFactory` --uses--> `AppBuilder`  [INFERRED]
  src/erp_devops/api/app_factory.py → src/erp_devops/api/http/app_builder.py
- `AppBuilder` --uses--> `HealthRouter`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/api/http/health_router.py
- `AppBuilder` --uses--> `HealthService`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/service/health/health_service.py
- `AppBuilder` --uses--> `IntakeService`  [INFERRED]
  src/erp_devops/api/http/app_builder.py → src/erp_devops/service/intake/intake_service.py
- `IntakeRouter` --uses--> `IntakeReceipt`  [INFERRED]
  src/erp_devops/api/http/intake_router.py → src/erp_devops/models/intake/intake_receipt.py

## Import Cycles
- None detected.

## Communities (88 total, 59 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "SEInvalidUserFeatureException"
Cohesion: 0.08
Nodes (8): UserFeatureLabel, UserLabel, UserTicketLabel, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 4 - "GithubAppClient"
Cohesion: 0.09
Nodes (3): GithubAdvisory, GithubIssue, GithubAppClient

### Community 5 - "intake_service.py"
Cohesion: 0.10
Nodes (10): IntakeConfig, SecurityTermCatalog, SanitiserCatalog, IntakeService, CallRetrier, RouteSelector, SummarySanitiser, ScreenshotMasker (+2 more)

### Community 6 - "HealthService"
Cohesion: 0.08
Nodes (6): HealthRouter, ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 7 - "IntakeSubmission"
Cohesion: 0.08
Nodes (3): IntakeReceipt, IntakeRecord, IntakeSubmission

### Community 8 - "problem_handler.py"
Cohesion: 0.09
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 9 - "app_builder.py"
Cohesion: 0.09
Nodes (5): AppBuilder, AppLifespan, IntakeRouter, ProblemHandler, DevopsConfig

### Community 10 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 11 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 12 - "security_term_catalog.py"
Cohesion: 0.12
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, YamlCatalog

### Community 13 - "SEInvalidGithubIssueException"
Cohesion: 0.16
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 14 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 15 - "sanitiser_catalog.py"
Cohesion: 0.17
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 16 - "ConfigService"
Cohesion: 0.10
Nodes (3): AppFactory, ConfigService, LoggingService

### Community 17 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 18 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.21
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 19 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 20 - "intake_receipt.py"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 21 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 22 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 23 - "github_app_client.py"
Cohesion: 0.12
Nodes (3): GithubAppConfig, GithubAdvisoryDraft, GithubIssueDraft

### Community 25 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 26 - "intake_record_repository.py"
Cohesion: 0.26
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 27 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 30 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.32
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 35 - "storage/github/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

## Knowledge Gaps
- **59 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `IntakeService` connect `intake_service.py` to `GithubAppClient`, `IntakeSubmission`, `problem_handler.py`, `app_builder.py`, `github_app_client.py`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `IntakeService` (e.g. with `AppBuilder` and `IntakeRouter`) actually correct?**
  _`IntakeService` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `GithubAppClient` connect `GithubAppClient` to `SEInvalidGithubInstallationTokenException`, `intake_service.py`, `github_app_client.py`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `GithubAppConfig`) actually correct?**
  _`GithubAppClient` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0528169014084507 - nodes in this community are weakly interconnected._
- **Why does `GithubAppConfig` connect `github_app_client.py` to `config/intake/exceptions/__init__.py`, `app_builder.py`, `GithubAppClient`, `intake_service.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._