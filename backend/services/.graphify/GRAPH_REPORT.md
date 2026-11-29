# Graph Report - services

## Corpus Check
- 417 files · ~41,319 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2074 nodes · 4271 edges · 166 communities (58 shown, 108 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 138 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- SEInvalidRequestItemException
- SEInvalidVulnerabilityCaseException
- requests/exceptions/__init__.py
- sanitiser_catalog.py
- GithubAppClient
- IntakeService
- request_reader.py
- erp_devops/api/app_factory.py
- SEInvalidUserTicketItemException
- PageFilter
- SEInvalidProblemDetailsException
- typing
- file
- SEReadError
- intake_service.py
- user_ticket_detail.py
- ProblemHandler
- SEInvalidTicketDraftException
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- HealthService
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- IntakeRecordRepository
- SEInvalidGithubIssueException
- ContractReport
- ContractComparator
- codes
- IssueReader
- GithubAppConfig
- SecretFileReader
- codes
- SEInvalidGithubInstallationTokenException
- ReadIssue
- UserTicketDetail
- reads/enums/__init__.py
- ProblemHandler
- SEInvalidGithubAdvisoryDraftException
- github/enums/__init__.py
- RequestItem
- user_feature_item.py
- github
- SEInvalidMaskRegionException
- SEInvalidContractReportException
- SEInvalidIntakeReceiptException
- SEInvalidIntakeSubmissionException
- issue_reader.py
- ListPager
- SEInvalidUserTicketException
- models/reads/exceptions/__init__.py
- SEInvalidPageFilterException
- SEInvalidReadIssueException
- SEInvalidTriageSummaryException
- SummarySanitiser
- masked_screenshot.py
- get_user_ticket
- models/github/exceptions/__init__.py
- MaskRegion
- MaskedScreenshot
- UserFeatureItem
- SELoggingConfigInvalidError
- intake_record_repository.py
- SEInvalidPlatformConfigException
- platform/conf/logger.yaml
- erp_platform/api/v1/health.py
- ContractChange
- PlatformConfig
- list_requests
- SEInvalidServiceHealthException
- contracts/exceptions/__init__.py
- UserTicket
- TriageSummary
- service/intake/exceptions/__init__.py
- logging_service.py
- TicketLabelReader
- SEErrorCodeCatalogUnreadableError
- AppFactory
- erp_platform/service/health/health_service.py
- SEHealthStatusInvalidStatus
- file
- file
- json
- HealthStatus
- SEDevopsConfigError
- SEOpenApiDocumentError
- SEInvalidMaskedScreenshotException
- SEInvalidIssueFilterException
- log_colors
- get_health
- console
- console
- FeatureState
- sanitiser_patterns.yaml
- GithubAdvisory
- GithubIssue
- platform/conf/app.yaml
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
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/health/health_service.py
- `AppFactory` --uses--> `IntakeService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/intake/intake_service.py
- `AppFactory` --uses--> `IssueReader`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/reads/issue_reader.py
- `AppFactory` --uses--> `RequestReader`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/reads/request_reader.py
- `get_intake_service()` --uses--> `IntakeService`  [INFERRED]
  devops/src/erp_devops/api/dependencies.py → devops/src/erp_devops/service/intake/intake_service.py

## Import Cycles
- None detected.

## Communities (166 total, 108 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "SEInvalidRequestItemException"
Cohesion: 0.05
Nodes (15): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+7 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "requests/exceptions/__init__.py"
Cohesion: 0.06
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 4 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 6 - "IntakeService"
Cohesion: 0.10
Nodes (5): GithubAdvisoryDraft, GithubIssueDraft, IntakeReceipt, IntakeRecord, IntakeService

### Community 7 - "request_reader.py"
Cohesion: 0.13
Nodes (8): get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), IssueFilter, ListPage, TicketDraft, RequestReader

### Community 8 - "erp_devops/api/app_factory.py"
Cohesion: 0.11
Nodes (7): AppFactory, AppLifespan, ReadProblemHandler, DevopsConfig, ConfigService, LoggingService, ConfigFileRepository

### Community 9 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 11 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 13 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 14 - "SEReadError"
Cohesion: 0.17
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 15 - "intake_service.py"
Cohesion: 0.12
Nodes (5): IntakeConfig, IntakeRoute, IntakeSubmission, SecurityTermCatalog, RouteSelector

### Community 16 - "user_ticket_detail.py"
Cohesion: 0.17
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 17 - "ProblemHandler"
Cohesion: 0.11
Nodes (3): ProblemHandler, SEProblemError, SEProblemUnknownCodeError

### Community 18 - "SEInvalidTicketDraftException"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 19 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 20 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 21 - "HealthService"
Cohesion: 0.12
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 22 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 23 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 25 - "SEInvalidGithubIssueException"
Cohesion: 0.16
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 26 - "ContractReport"
Cohesion: 0.10
Nodes (3): ContractReport, ContractService, OpenApiDocumentRepository

### Community 28 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 30 - "GithubAppConfig"
Cohesion: 0.10
Nodes (3): GithubAppConfig, CallRetrier, ScreenshotMasker

### Community 31 - "SecretFileReader"
Cohesion: 0.13
Nodes (3): SESecretError, SESecretUnreadableError, SecretFileReader

### Community 32 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 33 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 36 - "reads/enums/__init__.py"
Cohesion: 0.16
Nodes (3): TicketState, TriageSeverity, TriageState

### Community 38 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 39 - "github/enums/__init__.py"
Cohesion: 0.13
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 41 - "user_feature_item.py"
Cohesion: 0.24
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 42 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 43 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 44 - "SEInvalidContractReportException"
Cohesion: 0.20
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 45 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 46 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.19
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 48 - "issue_reader.py"
Cohesion: 0.24
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 50 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 51 - "models/reads/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 52 - "SEInvalidPageFilterException"
Cohesion: 0.29
Nodes (4): SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 53 - "SEInvalidReadIssueException"
Cohesion: 0.28
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 54 - "SEInvalidTriageSummaryException"
Cohesion: 0.28
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 57 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 58 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 63 - "intake_record_repository.py"
Cohesion: 0.29
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 64 - "SEInvalidPlatformConfigException"
Cohesion: 0.29
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 65 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 66 - "erp_platform/api/v1/health.py"
Cohesion: 0.22
Nodes (3): get_health_service(), get_logger(), HealthService

### Community 69 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 73 - "contracts/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 76 - "service/intake/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 83 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 84 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 85 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 91 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 95 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 96 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

## Knowledge Gaps
- **108 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `SEInvalidGithubInstallationTokenException`, `ReadIssue`, `IntakeService`, `GithubAdvisory`, `GithubIssue`, `intake_service.py`, `issue_reader.py`, `IntakeRecordRepository`, `IssueReader`, `GithubAppConfig`, `SecretFileReader`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `ProblemHandler` connect `ProblemHandler` to `erp_devops/api/app_factory.py`, `typing`, `SEReadError`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `SEInvalidRequestItemException` be split into smaller, more focused modules?**
  _Cohesion score 0.05163511187607573 - nodes in this community are weakly interconnected._
- **Why does `RequestItem` connect `RequestItem` to `SEInvalidRequestItemException`, `list_requests`, `request_reader.py`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._