# Graph Report - services

## Corpus Check
- 299 files · ~26,938 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1505 nodes · 2850 edges · 126 communities (40 shown, 86 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 91 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- requests/exceptions/__init__.py
- SEInvalidVulnerabilityCaseException
- erp_devops/api/http/app_builder.py
- problem_service.py
- intake_service.py
- SEInvalidUserFeatureException
- erp_devops/api/http/problem_handler.py
- GithubAppClient
- SEInvalidProblemDetailsException
- file
- models/intake/exceptions/__init__.py
- SEInvalidGithubIssueDraftException
- ContractChange
- security_term_catalog.py
- MaskedScreenshot
- HealthService
- GithubIssueDraft
- codes
- sanitiser_catalog.py
- codes
- SEInvalidGithubInstallationTokenException
- SEInvalidGithubAdvisoryException
- erp_platform/api/app_factory.py
- github
- intake_submission.py
- IntakeRecord
- LoggingService
- SEInvalidIntakeReceiptException
- SEInvalidMaskRegionException
- SEInvalidGithubIssueException
- SEInvalidUserTicketException
- github_app_client.py
- GithubAppConfig
- SummarySanitiser
- models/github/exceptions/__init__.py
- intake_record_repository.py
- platform_config.py
- SEHealthStatusInvalidStatus
- contract_service.py
- platform/conf/logger.yaml
- contracts/exceptions/__init__.py
- PlatformConfig
- .from_config
- ConfigFileRepository
- UserTicket
- ContractReport
- SEInvalidContractChangeException
- SecretFileReader
- contract_change.py
- file
- file
- json
- SEDevopsConfigError
- SELoggingConfigInvalidError
- SEConfigStorageError
- SESecretError
- SEOpenApiDocumentError
- SEInvalidMaskedScreenshotException
- log_colors
- IntakeRoute
- console
- console
- sanitiser_patterns.yaml
- platform/conf/app.yaml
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
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/api/http/app_builder.py
- `AppFactory` --uses--> `ConfigService`  [INFERRED]
  devops/src/erp_devops/api/app_factory.py → devops/src/erp_devops/service/config/config_service.py
- `AppBuilder` --uses--> `IntakeRouter`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/intake_router.py
- `AppBuilder` --uses--> `ProblemHandler`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/api/http/problem_handler.py
- `AppBuilder` --uses--> `DevopsConfig`  [INFERRED]
  devops/src/erp_devops/api/http/app_builder.py → devops/src/erp_devops/models/config/devops_config.py

## Import Cycles
- None detected.

## Communities (126 total, 86 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 2 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 3 - "erp_devops/api/http/app_builder.py"
Cohesion: 0.05
Nodes (8): AppBuilder, AppLifespan, HealthRouter, ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth, HealthService

### Community 4 - "problem_service.py"
Cohesion: 0.06
Nodes (7): ProblemHandler, SEProblemError, SEProblemUnknownCodeError, ProblemService, ErrorCodeRepository, SEErrorCodeCatalogUnreadableError, SEErrorCodeStorageError

### Community 5 - "intake_service.py"
Cohesion: 0.08
Nodes (8): IntakeRouter, IntakeConfig, IntakeReceipt, IntakeSubmission, SecurityTermCatalog, IntakeService, CallRetrier, RouteSelector

### Community 6 - "SEInvalidUserFeatureException"
Cohesion: 0.08
Nodes (8): UserFeatureLabel, UserLabel, UserTicketLabel, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 7 - "erp_devops/api/http/problem_handler.py"
Cohesion: 0.08
Nodes (6): ProblemHandler, SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 8 - "GithubAppClient"
Cohesion: 0.09
Nodes (3): GithubAdvisory, GithubIssue, GithubAppClient

### Community 9 - "SEInvalidProblemDetailsException"
Cohesion: 0.13
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 10 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 11 - "models/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException

### Community 12 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 14 - "security_term_catalog.py"
Cohesion: 0.12
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, YamlCatalog

### Community 16 - "HealthService"
Cohesion: 0.13
Nodes (4): HealthRouter, HealthState, HealthStatus, HealthService

### Community 18 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 19 - "sanitiser_catalog.py"
Cohesion: 0.17
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 20 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 21 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.16
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 23 - "SEInvalidGithubAdvisoryException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 25 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 26 - "intake_submission.py"
Cohesion: 0.20
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 29 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 30 - "SEInvalidMaskRegionException"
Cohesion: 0.19
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 32 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 33 - "SEInvalidUserTicketException"
Cohesion: 0.28
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 34 - "github_app_client.py"
Cohesion: 0.24
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 35 - "GithubAppConfig"
Cohesion: 0.15
Nodes (3): DevopsConfig, GithubAppConfig, ConfigService

### Community 37 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 38 - "intake_record_repository.py"
Cohesion: 0.29
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 39 - "platform_config.py"
Cohesion: 0.29
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 42 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 43 - "contracts/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 50 - "SEInvalidContractChangeException"
Cohesion: 0.35
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 53 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 54 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 55 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 65 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 68 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 69 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

## Knowledge Gaps
- **86 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `IntakeService` connect `intake_service.py` to `GithubAppConfig`, `erp_devops/api/http/app_builder.py`, `SummarySanitiser`, `GithubAppClient`, `.from_config`, `GithubIssueDraft`, `SecretFileReader`, `IntakeRecord`?**
  _High betweenness centrality (0.035) - this node is a cross-community bridge._
- **Are the 19 inferred relationships involving `IntakeService` (e.g. with `AppBuilder` and `IntakeRouter`) actually correct?**
  _`IntakeService` has 19 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `GithubAppClient` connect `GithubAppClient` to `github_app_client.py`, `GithubAppConfig`, `intake_service.py`, `.from_config`, `GithubIssueDraft`, `SecretFileReader`, `SEInvalidGithubInstallationTokenException`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `GithubAppConfig`) actually correct?**
  _`GithubAppClient` has 8 INFERRED edges - model-reasoned connections that need verification._
- **Should `requests/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0528169014084507 - nodes in this community are weakly interconnected._
- **Should `SEInvalidVulnerabilityCaseException` be split into smaller, more focused modules?**
  _Cohesion score 0.06656426011264721 - nodes in this community are weakly interconnected._