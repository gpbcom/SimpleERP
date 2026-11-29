# Graph Report - services

## Corpus Check
- 481 files · ~46,966 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2369 nodes · 4876 edges · 170 communities (59 shown, 111 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 148 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- intake_service.py
- triage_targets/exceptions/__init__.py
- requests/exceptions/__init__.py
- IssueReader
- SEInvalidVulnerabilityCaseException
- pydantic
- GithubAppConfig
- erp_devops/api/exception_handlers/problem_handler.py
- GithubAppClient
- issue_reader.py
- contracts/exceptions/__init__.py
- typing
- SEReadError
- SEInvalidRequestItemException
- SEInvalidTriageException
- github
- SEInvalidReachException
- PageFilter
- file
- SEInvalidUserTicketItemException
- ServiceHealth
- user_ticket_detail.py
- SEInvalidIntakeSubmissionException
- SEInvalidTicketDraftException
- models/intake/exceptions/__init__.py
- SEInvalidListPageException
- RequestItem
- SEInvalidTriageSummaryException
- Triage
- codes
- erp_platform/api/app_factory.py
- codes
- SEInvalidGithubInstallationTokenException
- TriageService
- UserTicketDetail
- SEInvalidSanitiserCatalogException
- Severity
- intake_submission.py
- SEInvalidTriageTimeLeftException
- erp_platform/api/v1/health.py
- SEInvalidProblemDetailsException
- triage_service.py
- SEInvalidMaskRegionException
- SEInvalidUserFeatureItemException
- SEInvalidIntakeReceiptException
- ProblemHandler
- SEInvalidGithubIssueDraftException
- SEInvalidGithubIssueException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- models/reads/exceptions/__init__.py
- SEInvalidPageFilterException
- SEInvalidReadIssueException
- SEInvalidSecurityTermCatalogException
- github_app_client.py
- problem_service.py
- GithubIssueDraft
- get_user_ticket
- models/github/exceptions/__init__.py
- SEInvalidMaskedScreenshotException
- MaskRegion
- UserFeatureItem
- TicketLabelReader
- SEInvalidPlatformConfigException
- SEHealthStatusInvalidStatus
- platform/conf/logger.yaml
- ProblemDetails
- PlatformConfig
- list_requests
- SEDevopsConfigInvalidTriageTargets
- SEInvalidGithubAdvisoryException
- SESecretError
- GithubIssue
- UserFeature
- UserTicket
- ReadIssue
- SEIntakeRecordStorageError
- SEErrorCodeCatalogUnreadableError
- SEProblemError
- GithubAdvisoryDraft
- GithubAdvisory
- file
- file
- json
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SETriageTransitionError
- erp_platform/service/health/health_service.py
- list_user_features
- SEInvalidIssueFilterException
- log_colors
- get_health
- IntakeRoute
- console
- console
- sanitiser_patterns.yaml
- platform/conf/app.yaml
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
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/api/app_lifespan.py
- `AppFactory` --uses--> `HealthService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/health/health_service.py
- `AppFactory` --uses--> `IntakeService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/intake/intake_service.py
- `AppFactory` --uses--> `IssueReader`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/reads/issue_reader.py
- `AppFactory` --uses--> `RequestReader`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/reads/request_reader.py

## Import Cycles
- None detected.

## Communities (170 total, 111 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "intake_service.py"
Cohesion: 0.05
Nodes (11): IntakeConfig, IntakeReceipt, IntakeSubmission, SecurityTermCatalog, SanitiserCatalog, YamlCatalog, IntakeService, CallRetrier (+3 more)

### Community 2 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 3 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 4 - "IssueReader"
Cohesion: 0.05
Nodes (6): IntakeRecord, ListPage, TicketDraft, IssueReader, RequestReader, IntakeRecordRepository

### Community 5 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 6 - "pydantic"
Cohesion: 0.06
Nodes (6): ContractChange, ContractReport, ContractChangeKind, ContractComparator, ContractService, OpenApiDocumentRepository

### Community 7 - "GithubAppConfig"
Cohesion: 0.06
Nodes (9): AppFactory, ReadProblemHandler, DevopsConfig, GithubAppConfig, ConfigService, LoggingService, ConfigFileRepository, SEConfigFileUnreadableError (+1 more)

### Community 8 - "erp_devops/api/exception_handlers/problem_handler.py"
Cohesion: 0.06
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 10 - "issue_reader.py"
Cohesion: 0.07
Nodes (8): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 11 - "contracts/exceptions/__init__.py"
Cohesion: 0.07
Nodes (8): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 12 - "typing"
Cohesion: 0.10
Nodes (8): AppLifespan, get_health_service(), get_intake_service(), get_issue_reader(), get_logger(), get_request_reader(), IssueFilter, HealthService

### Community 13 - "SEReadError"
Cohesion: 0.09
Nodes (8): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError, ListPager

### Community 14 - "SEInvalidRequestItemException"
Cohesion: 0.12
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 15 - "SEInvalidTriageException"
Cohesion: 0.15
Nodes (11): SETriageInvalidPriority, SETriageInvalidSeverity, SETriageInvalidStage, SETriageInvalidState, SETriageInvalidTicket, SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution (+3 more)

### Community 16 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 17 - "SEInvalidReachException"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 19 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 20 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 21 - "ServiceHealth"
Cohesion: 0.09
Nodes (5): health(), ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 22 - "user_ticket_detail.py"
Cohesion: 0.17
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 23 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.11
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 24 - "SEInvalidTicketDraftException"
Cohesion: 0.14
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 25 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 26 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 28 - "SEInvalidTriageSummaryException"
Cohesion: 0.14
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 30 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 32 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 33 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 36 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 37 - "Severity"
Cohesion: 0.12
Nodes (3): Severity, TriageStage, TriageState

### Community 39 - "SEInvalidTriageTimeLeftException"
Cohesion: 0.19
Nodes (3): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS

### Community 40 - "erp_platform/api/v1/health.py"
Cohesion: 0.16
Nodes (4): get_health_service(), get_logger(), HealthStatus, HealthService

### Community 41 - "SEInvalidProblemDetailsException"
Cohesion: 0.25
Nodes (5): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle

### Community 43 - "SEInvalidMaskRegionException"
Cohesion: 0.20
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 44 - "SEInvalidUserFeatureItemException"
Cohesion: 0.24
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 45 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 48 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.28
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 49 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 50 - "SEInvalidUserFeatureException"
Cohesion: 0.28
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 51 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 52 - "models/reads/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 53 - "SEInvalidPageFilterException"
Cohesion: 0.29
Nodes (4): SEInvalidPageFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView

### Community 54 - "SEInvalidReadIssueException"
Cohesion: 0.28
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 55 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 56 - "github_app_client.py"
Cohesion: 0.24
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 59 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 60 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 65 - "SEInvalidPlatformConfigException"
Cohesion: 0.29
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 67 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 70 - "list_requests"
Cohesion: 0.24
Nodes (3): get_request(), list_requests(), submit()

### Community 72 - "SEInvalidGithubAdvisoryException"
Cohesion: 0.32
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 78 - "SEIntakeRecordStorageError"
Cohesion: 0.35
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 83 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 84 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 85 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 92 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 96 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 97 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

## Knowledge Gaps
- **111 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `GithubAppClient` connect `GithubAppClient` to `intake_service.py`, `SEInvalidGithubInstallationTokenException`, `IssueReader`, `GithubAppConfig`, `issue_reader.py`, `GithubIssue`, `.__init__`, `ReadIssue`, `GithubAdvisoryDraft`, `GithubAdvisory`, `github_app_client.py`, `GithubIssueDraft`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `RequestItem` connect `RequestItem` to `IssueReader`, `list_requests`, `.validate_private_holds_no_details`, `typing`, `SEInvalidRequestItemException`?**
  _High betweenness centrality (0.029) - this node is a cross-community bridge._
- **Are the 20 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 20 INFERRED edges - model-reasoned connections that need verification._
- **Should `intake_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.047784810126582276 - nodes in this community are weakly interconnected._
- **Why does `GithubAppConfig` connect `GithubAppConfig` to `config/intake/exceptions/__init__.py`, `intake_service.py`, `IssueReader`, `GithubAppClient`, `issue_reader.py`, `.__init__`, `github_app_client.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._