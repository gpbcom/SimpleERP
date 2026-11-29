# Graph Report - backend

## Corpus Check
- 824 files · ~76,161 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3820 nodes · 8000 edges · 328 communities (109 shown, 219 thin omitted)
- Extraction: 96% EXTRACTED · 4% INFERRED · 0% AMBIGUOUS · INFERRED: 307 edges (avg confidence: 0.93)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- config/intake/exceptions/__init__.py
- intake_service.py
- error_catalog.py
- app_config_loader.py
- requests/exceptions/__init__.py
- UserContext
- event_envelope.py
- SEInvalidVulnerabilityCaseException
- config_service.py
- pathlib
- FrozenErpModel
- LoggingSetup
- SEInvalidRequestItemException
- typing
- sanitiser_catalog.py
- issue_reader.py
- models/intake/exceptions/__init__.py
- IssueReader
- re
- MaskedScreenshot
- user_ticket_detail.py
- GithubAppClient
- intake_record_repository.py
- file
- SEReadError
- metering_server_repository.py
- intake_submission.py
- refusals/exceptions/__init__.py
- HealthService
- country_rules.py
- stand_in_server.py
- GithubIssueDraft
- user_feature_item.py
- calls/exceptions/__init__.py
- testing_plugin.py
- SEInvalidListPageException
- SEInvalidProblemDetailsException
- SEInvalidCountryPackException
- HealthService
- SEInvalidGithubIssueDraftException
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- SEInvalidStandInAnswerException
- synthetic_user.py
- enum
- ContractChange
- SEInvalidRefusalCodeException
- LogCapture
- StandInHandler
- money.py
- contract_service.py
- SEInvalidReadIssueException
- rights_decision.py
- synthetic/exceptions/__init__.py
- codes
- cursor_page.py
- codes
- codes
- SEInvalidCountryRuleException
- usage_event.py
- RequestItem
- SEOutboxStoreError
- SEInvalidSyntheticCompanyException
- CompanyContextMiddleware
- .build
- IntakeRecord
- models/reads/exceptions/__init__.py
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- OutboxStore
- Runnable
- ProblemHandler
- SEInvalidGithubAdvisoryDraftException
- SEInvalidUserTicketItemException
- service/intake/exceptions/__init__.py
- erp_country_rules/models/exceptions/__init__.py
- metering_client.py
- SEInvalidPostgresServerConfigException
- SEInvalidStandInRouteException
- SyntheticCatalog
- github
- context/exceptions/__init__.py
- country_rules_config.py
- SEPostgresTestServerError
- PostgresConnection
- pydantic
- CompanyId
- SEInvalidIntakeReceiptException
- SEInvalidPlatformConfigException
- SEInvalidContractChangeException
- SEInvalidSettlementException
- OutboxRelay
- Publisher
- SEStandInServerError
- PostgresBinaries
- github_app_client.py
- SEInvalidGithubIssueException
- SEInvalidTriageSummaryException
- SEInvalidRequestContextException
- SEInvalidUserContextException
- AsyncRunnable
- StandInRoute
- TestingPlugin
- SEAccessError
- models/github/exceptions/__init__.py
- MaskRegion
- secret_file_reader.py
- platform/conf/logger.yaml
- ProblemResponse
- SECountryRulesError
- logging/conf/logger.yaml
- StandInRequest
- SEInvalidServiceHealthException
- contracts/exceptions/__init__.py
- ProblemDetails
- SEInvalidRecordRefException
- SEInvalidRefusalCatalogException
- erp_models/exceptions/__init__.py
- LoggingService
- github/enums/__init__.py
- SEInvalidGithubInstallationTokenException
- GithubIssue
- TriageSummary
- TicketLabelReader
- SEHealthStatusInvalidStatus
- SEBudgetCheckInvalidWithinBudget
- SEInvalidReservationException
- GithubInstallationToken
- HelperFactory
- GithubAdvisory
- file
- file
- json
- entries
- file
- file
- json
- datetime
- SEInvalidOpaqueIdException
- SEInvalidIdempotencyKeyException
- SEOpenApiDocumentError
- SESyntheticDataError
- log_colors
- log_colors
- UserTicketLabel
- console
- console
- console
- console
- synthetic.yaml
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `GithubAppClient` - 40 edges
2. `FrozenErpModel` - 37 edges
3. `IntakeService` - 35 edges
4. `SEInvalidModelException` - 33 edges
5. `IssueReader` - 33 edges
6. `IntakeRecord` - 29 edges
7. `SEInvalidRequestItemException` - 29 edges
8. `IntakeSubmission` - 27 edges
9. `ListPage` - 26 edges
10. `SEInvalidVulnerabilityCaseException` - 25 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  services/platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py
- `RecordingPublisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/recording_publisher.py → models/src/erp_models/events/event_envelope.py
- `SqliteOutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/sqlite/sqlite_outbox_store.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (328 total, 219 thin omitted)

### Community 0 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidTimeoutS, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidRepository, SEInvalidGithubAppConfigException (+8 more)

### Community 1 - "intake_service.py"
Cohesion: 0.05
Nodes (13): IntakeRouter, GithubAppConfig, IntakeConfig, IntakeRoute, IntakeReceipt, IntakeSubmission, SecurityTermCatalog, IntakeService (+5 more)

### Community 2 - "error_catalog.py"
Cohesion: 0.05
Nodes (16): SEInvalidYamlCatalogException, SEYamlCatalogUnreadable, YamlCatalog, ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException (+8 more)

### Community 3 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 4 - "requests/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): BugOrFeatureRequest, RequestKind, RequestState, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException (+6 more)

### Community 5 - "UserContext"
Cohesion: 0.06
Nodes (12): ProblemBuilder, RightsGuard, RecordRef, UserContext, RefusalReason, Problem, RefusalCatalog, RefusalCode (+4 more)

### Community 6 - "event_envelope.py"
Cohesion: 0.06
Nodes (12): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SECompanyIdInvalidValue, SEInvalidCompanyIdException (+4 more)

### Community 7 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.07
Nodes (13): VulnerabilitySeverity, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidFinalReport, SEVulnerabilityCaseInvalidNotification, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidExploited, SEVulnerabilityCaseInvalidFix (+5 more)

### Community 8 - "config_service.py"
Cohesion: 0.05
Nodes (9): DevopsConfig, ConfigService, SEDevopsConfigError, SEDevopsConfigInvalidError, SELoggingConfigInvalidError, SELoggingError, ConfigFileRepository, SEConfigFileUnreadableError (+1 more)

### Community 9 - "pathlib"
Cohesion: 0.06
Nodes (7): AppFactory, AppBuilder, ProblemHandler, PlatformConfig, ProblemService, ErrorCodeRepository, ContextConfig

### Community 10 - "FrozenErpModel"
Cohesion: 0.07
Nodes (8): FrozenErpModel, EventEnvelope, Money, UtcTimestamp, PaidCall, UsageEvent, MeteringClient, UsageEventWriter

### Community 11 - "LoggingSetup"
Cohesion: 0.06
Nodes (6): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError, LoggingSetup

### Community 12 - "SEInvalidRequestItemException"
Cohesion: 0.11
Nodes (13): SERequestItemInvalidCaseState, SERequestItemInvalidExamples, SERequestItemInvalidState, SERequestItemInvalidIssue, SERequestItemInvalidPrivate, SERequestItemInvalidStatus, SERequestItemInvalidText, SERequestItemInvalidCompany (+5 more)

### Community 13 - "typing"
Cohesion: 0.09
Nodes (4): RequestContext, CompanyContextService, RequestContextStore, SyntheticCompanyContext

### Community 14 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 15 - "issue_reader.py"
Cohesion: 0.12
Nodes (8): AppBuilder, RequestRouter, UserFeatureRouter, UserTicketRouter, ListPage, TicketDraft, ListPager, RequestReader

### Community 16 - "models/intake/exceptions/__init__.py"
Cohesion: 0.11
Nodes (13): SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEInvalidIntakeRecordException (+5 more)

### Community 17 - "IssueReader"
Cohesion: 0.07
Nodes (5): UserFeatureItem, UserTicketItem, ReadIssue, UserTicketDetail, IssueReader

### Community 18 - "re"
Cohesion: 0.09
Nodes (5): SyntheticCompany, SyntheticUser, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 19 - "MaskedScreenshot"
Cohesion: 0.09
Nodes (5): SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskedScreenshot, SEScreenshotError, SEScreenshotUnreadableError

### Community 20 - "user_ticket_detail.py"
Cohesion: 0.15
Nodes (8): SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidTriage, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch

### Community 22 - "intake_record_repository.py"
Cohesion: 0.10
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 23 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 24 - "SEReadError"
Cohesion: 0.15
Nodes (7): SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 25 - "metering_server_repository.py"
Cohesion: 0.11
Nodes (4): BudgetCheck, Reservation, Settlement, MeteringServerRepository

### Community 26 - "intake_submission.py"
Cohesion: 0.11
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 27 - "refusals/exceptions/__init__.py"
Cohesion: 0.17
Nodes (9): SEProblemInvalidCode, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidType, SEProblemInvalidAction, SEProblemInvalidDetail, SEProblemInvalidTitle (+1 more)

### Community 28 - "HealthService"
Cohesion: 0.11
Nodes (4): HealthRouter, HealthState, HealthStatus, HealthService

### Community 29 - "country_rules.py"
Cohesion: 0.14
Nodes (5): CountryPack, CountryRule, RuleVersion, CountryRules, CountryPackRepository

### Community 30 - "stand_in_server.py"
Cohesion: 0.11
Nodes (3): HttpMethod, StandInHttpServer, StandInServer

### Community 31 - "GithubIssueDraft"
Cohesion: 0.09
Nodes (4): GithubAdvisoryDraft, GithubIssueDraft, SanitiserCatalog, SummarySanitiser

### Community 32 - "user_feature_item.py"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 33 - "calls/exceptions/__init__.py"
Cohesion: 0.20
Nodes (8): SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidFeature, SEPaidCallInvalidModule, SEPaidCallInvalidUserId, SEInvalidPaidCallException, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidLegalDuty

### Community 34 - "testing_plugin.py"
Cohesion: 0.12
Nodes (3): PostgresTestServerFactory, PostgresServerConfig, PostgresTestServer

### Community 35 - "SEInvalidListPageException"
Cohesion: 0.14
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 36 - "SEInvalidProblemDetailsException"
Cohesion: 0.15
Nodes (5): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle

### Community 37 - "SEInvalidCountryPackException"
Cohesion: 0.13
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 38 - "HealthService"
Cohesion: 0.12
Nodes (4): HealthRouter, ServiceHealthState, ServiceHealth, HealthService

### Community 39 - "SEInvalidGithubIssueDraftException"
Cohesion: 0.14
Nodes (4): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 40 - "SEInvalidUserFeatureException"
Cohesion: 0.14
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 41 - "SEInvalidUserTicketException"
Cohesion: 0.14
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 42 - "SEInvalidStandInAnswerException"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 43 - "synthetic_user.py"
Cohesion: 0.13
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 44 - "enum"
Cohesion: 0.12
Nodes (4): FeatureState, TicketState, TriageSeverity, TriageState

### Community 46 - "SEInvalidRefusalCodeException"
Cohesion: 0.15
Nodes (8): SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey, SEInvalidRefusalCodeException

### Community 49 - "money.py"
Cohesion: 0.15
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 51 - "contract_service.py"
Cohesion: 0.11
Nodes (3): ContractReport, ContractService, OpenApiDocumentRepository

### Community 52 - "SEInvalidReadIssueException"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 53 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 54 - "synthetic/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 55 - "codes"
Cohesion: 0.09
Nodes (21): codes, INVALID-INPUT-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference, title (+13 more)

### Community 56 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 57 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 58 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 59 - "SEInvalidCountryRuleException"
Cohesion: 0.16
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 60 - "usage_event.py"
Cohesion: 0.25
Nodes (6): SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, SEInvalidUsageEventException

### Community 62 - "SEOutboxStoreError"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 63 - "SEInvalidSyntheticCompanyException"
Cohesion: 0.15
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 67 - "models/reads/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 68 - "postgres/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser

### Community 69 - "stand_in/exceptions/__init__.py"
Cohesion: 0.26
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 73 - "SEInvalidGithubAdvisoryDraftException"
Cohesion: 0.19
Nodes (3): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException

### Community 74 - "SEInvalidUserTicketItemException"
Cohesion: 0.24
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 75 - "service/intake/exceptions/__init__.py"
Cohesion: 0.18
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 77 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 78 - "metering_client.py"
Cohesion: 0.25
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 79 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.24
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 80 - "SEInvalidStandInRouteException"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 82 - "github"
Cohesion: 0.12
Nodes (16): github, api_url, app_id, installation_id, owner, private_key_key, repository, timeout_s (+8 more)

### Community 83 - "context/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 84 - "country_rules_config.py"
Cohesion: 0.16
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 85 - "SEPostgresTestServerError"
Cohesion: 0.21
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 88 - "CompanyId"
Cohesion: 0.17
Nodes (4): OpaqueId, IdempotencyKey, CompanyId, RecordId

### Community 89 - "SEInvalidIntakeReceiptException"
Cohesion: 0.17
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 91 - "SEInvalidPlatformConfigException"
Cohesion: 0.22
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 92 - "SEInvalidContractChangeException"
Cohesion: 0.22
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 94 - "SEInvalidSettlementException"
Cohesion: 0.22
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 96 - "OutboxRelay"
Cohesion: 0.19
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 98 - "SEStandInServerError"
Cohesion: 0.23
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 100 - "github_app_client.py"
Cohesion: 0.24
Nodes (3): SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 101 - "SEInvalidGithubIssueException"
Cohesion: 0.28
Nodes (4): SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber, SEInvalidGithubIssueException

### Community 102 - "SEInvalidTriageSummaryException"
Cohesion: 0.28
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 103 - "SEInvalidRequestContextException"
Cohesion: 0.19
Nodes (3): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser

### Community 104 - "SEInvalidUserContextException"
Cohesion: 0.19
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 109 - "SEAccessError"
Cohesion: 0.21
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 111 - "models/github/exceptions/__init__.py"
Cohesion: 0.33
Nodes (3): SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 114 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 116 - "SECountryRulesError"
Cohesion: 0.32
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 117 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 120 - "contracts/exceptions/__init__.py"
Cohesion: 0.38
Nodes (3): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 121 - "ProblemDetails"
Cohesion: 0.24
Nodes (3): ProblemDetails, SEProblemError, SEProblemUnknownCodeError

### Community 122 - "SEInvalidRecordRefException"
Cohesion: 0.26
Nodes (4): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType

### Community 123 - "SEInvalidRefusalCatalogException"
Cohesion: 0.23
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 125 - "erp_models/exceptions/__init__.py"
Cohesion: 0.35
Nodes (3): SEError, SEException, SEInvalidModelException

### Community 128 - "SEInvalidGithubInstallationTokenException"
Cohesion: 0.35
Nodes (3): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException

### Community 145 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 146 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 147 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 148 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 149 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 150 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 151 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 159 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 160 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 162 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 163 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 165 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 166 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 167 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **219 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `error_catalog.py`, `UserContext`, `event_envelope.py`, `ContractChange`, `typing`, `money.py`, `re`, `contract_service.py`, `country_rules_config.py`, `pydantic`, `CompanyId`, `ProblemDetails`, `cursor_page.py`, `HealthService`, `country_rules.py`, `metering_server_repository.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05056179775280899 - nodes in this community are weakly interconnected._
- **Why does `PaidCall` connect `FrozenErpModel` to `calls/exceptions/__init__.py`, `metering_client.py`, `CompanyId`, `metering_server_repository.py`, `usage_event.py`, `field_validator`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `intake_service.py` be split into smaller, more focused modules?**
  _Cohesion score 0.04921394395078606 - nodes in this community are weakly interconnected._
- **Why does `RequestItem` connect `RequestItem` to `field_validator`, `SEInvalidRequestItemException`, `issue_reader.py`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `error_catalog.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05009009009009009 - nodes in this community are weakly interconnected._