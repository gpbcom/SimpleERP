# Graph Report - services

## Corpus Check
- 399 files · ~39,495 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1992 nodes · 4105 edges · 153 communities (56 shown, 97 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 147 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- requests/exceptions/__init__.py
- pathlib
- SEInvalidVulnerabilityCaseException
- reads/enums/__init__.py
- sanitiser_catalog.py
- user_ticket_detail.py
- GithubAppClient
- HealthService
- SEReadError
- SEInvalidRequestItemException
- SEInvalidUserTicketItemException
- SEInvalidProblemDetailsException
- file
- IssueReader
- user_feature_item.py
- typing
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- IntakeRecord
- ContractChange
- ContractReport
- AppBuilder
- codes
- IntakeService
- codes
- SEInvalidGithubInstallationTokenException
- RequestReader
- RouteSelector
- models/reads/exceptions/__init__.py
- .from_config
- SecretFileReader
- SEInvalidGithubAdvisoryDraftException
- GithubAdvisoryDraft
- erp_platform/api/app_factory.py
- github
- intake_service.py
- intake_submission.py
- SEInvalidMaskRegionException
- IntakeSubmission
- SEInvalidContractReportException
- IntakeConfig
- models/github/exceptions/__init__.py
- SEInvalidIntakeReceiptException
- HealthService
- SEInvalidReadIssueException
- masked_screenshot.py
- UserTicketRouter
- github_app_client.py
- TicketLabelReader
- MaskRegion
- request_item/identity/__init__.py
- platform_config.py
- SEHealthStatusInvalidStatus
- platform/conf/logger.yaml
- ProblemHandler
- PlatformConfig
- pydantic
- problem_service.py
- contracts/exceptions/__init__.py
- github/enums/__init__.py
- SEInvalidGithubAdvisoryException
- GithubIssue
- MaskedScreenshot
- ReadIssue
- service/intake/exceptions/__init__.py
- SEGithubError
- SEIntakeRecordStorageError
- SEErrorCodeCatalogUnreadableError
- HealthRouter
- SEProblemError
- file
- file
- json
- SEOpenApiDocumentError
- SEInvalidMaskedScreenshotException
- log_colors
- ReadView
- console
- console
- sanitiser_patterns.yaml
- platform/conf/app.yaml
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
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/api/http/app_builder.py
- `AppBuilder` --uses--> `HealthRouter`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/health_router.py
- `AppBuilder` --uses--> `IntakeRouter`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/intake_router.py
- `AppBuilder` --uses--> `RequestRouter`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/reads/request_router.py
- `AppBuilder` --uses--> `UserFeatureRouter`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/reads/user_feature_router.py

## Import Cycles
- None detected.

## Communities (153 total, 97 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 2 - "pathlib"
Cohesion: 0.05
Nodes (10): AppFactory, ConfigService, SEDevopsConfigError, SEDevopsConfigInvalidError, SELoggingConfigInvalidError, SELoggingError, LoggingService, ConfigFileRepository (+2 more)

### Community 3 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 4 - "reads/enums/__init__.py"
Cohesion: 0.06
Nodes (10): UserTicketLabel, FeatureState, TicketState, TriageSeverity, TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity (+2 more)

### Community 5 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 6 - "user_ticket_detail.py"
Cohesion: 0.09
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 8 - "HealthService"
Cohesion: 0.08
Nodes (6): HealthRouter, ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 9 - "SEReadError"
Cohesion: 0.14
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 10 - "SEInvalidRequestItemException"
Cohesion: 0.16
Nodes (9): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SEInvalidRequestItemException (+1 more)

### Community 11 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 12 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 13 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 14 - "IssueReader"
Cohesion: 0.11
Nodes (3): UserFeatureItem, UserTicketDetail, IssueReader

### Community 15 - "user_feature_item.py"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 16 - "typing"
Cohesion: 0.22
Nodes (3): UserFeatureRouter, ListPage, ListPager

### Community 17 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 18 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 19 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 20 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 21 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 24 - "ContractReport"
Cohesion: 0.09
Nodes (3): ContractReport, ContractService, OpenApiDocumentRepository

### Community 25 - "AppBuilder"
Cohesion: 0.09
Nodes (4): AppBuilder, AppLifespan, ProblemHandler, ReadProblemHandler

### Community 27 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 28 - "IntakeService"
Cohesion: 0.14
Nodes (3): IntakeRouter, IntakeReceipt, IntakeService

### Community 29 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 30 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 31 - "RequestReader"
Cohesion: 0.15
Nodes (3): RequestRouter, RequestItem, RequestReader

### Community 32 - "RouteSelector"
Cohesion: 0.14
Nodes (3): IntakeRoute, SecurityTermCatalog, RouteSelector

### Community 33 - "models/reads/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 35 - "SecretFileReader"
Cohesion: 0.15
Nodes (3): SESecretError, SESecretUnreadableError, SecretFileReader

### Community 36 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 39 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 40 - "intake_service.py"
Cohesion: 0.15
Nodes (3): GithubIssueDraft, SanitiserCatalog, SummarySanitiser

### Community 41 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 42 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 44 - "SEInvalidContractReportException"
Cohesion: 0.20
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 45 - "IntakeConfig"
Cohesion: 0.14
Nodes (3): DevopsConfig, GithubAppConfig, IntakeConfig

### Community 46 - "models/github/exceptions/__init__.py"
Cohesion: 0.29
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 47 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 49 - "HealthService"
Cohesion: 0.21
Nodes (3): HealthState, HealthStatus, HealthService

### Community 50 - "SEInvalidReadIssueException"
Cohesion: 0.28
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 56 - "request_item/identity/__init__.py"
Cohesion: 0.21
Nodes (4): SERequestItemInvalidCompany, SERequestItemInvalidKind, SERequestItemInvalidReference, SERequestItemInvalidReporter

### Community 57 - "platform_config.py"
Cohesion: 0.29
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 59 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 65 - "contracts/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 67 - "SEInvalidGithubAdvisoryException"
Cohesion: 0.35
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 71 - "service/intake/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 72 - "SEGithubError"
Cohesion: 0.35
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 73 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 79 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 80 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 81 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 87 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 89 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 90 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

## Knowledge Gaps
- **97 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `.from_config`, `SecretFileReader`, `GithubIssue`, `GithubAdvisoryDraft`, `ReadIssue`, `intake_service.py`, `IntakeConfig`, `IssueReader`, `typing`, `github_app_client.py`, `TicketLabelReader`, `.list_issues`, `IntakeService`, `SEInvalidGithubInstallationTokenException`?**
  _High betweenness centrality (0.047) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `IntakeRecord` connect `IntakeRecord` to `GithubAdvisoryDraft`, `intake_service.py`, `IntakeSubmission`, `IssueReader`, `field_validator`, `models/intake/exceptions/__init__.py`, `typing`, `IntakeService`, `RequestReader`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `IntakeService` (e.g. with `AppBuilder` and `IntakeRouter`) actually correct?**
  _`IntakeService` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05213089802130898 - nodes in this community are weakly interconnected._
- **Why does `IssueReader` connect `IssueReader` to `SecretFileReader`, `ReadIssue`, `GithubAppClient`, `SEReadError`, `SEInvalidUserTicketItemException`, `IntakeConfig`, `typing`, `UserTicketRouter`, `IntakeRecord`, `TicketLabelReader`, `AppBuilder`?**
  _High betweenness centrality (0.031) - this node is a cross-community bridge._