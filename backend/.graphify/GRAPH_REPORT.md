# Graph Report - backend

## Corpus Check
- 496 files · ~78,960 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3833 nodes · 7669 edges · 307 communities (104 shown, 203 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 378 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- CompanyContextService
- issue_reader.py
- config/intake/exceptions/__init__.py
- app_config_loader.py
- models/github/exceptions/__init__.py
- intake_service.py
- models/reads/exceptions/__init__.py
- UserContext
- refusals/exceptions/__init__.py
- request_reader.py
- GithubAppClient
- requests/exceptions/__init__.py
- vulnerability_case.py
- TestingPlugin
- typing
- tickets/exceptions/__init__.py
- BaseService
- testing_plugin.py
- SELoggingConfigInvalidError
- context/exceptions/__init__.py
- intake/screenshots/exceptions/__init__.py
- sanitiser_catalog.py
- ._file_issues
- HealthService
- GithubIssueDraft
- problem.py
- erp_devops/api/app_factory.py
- models/triage/exceptions/__init__.py
- postgres/exceptions/__init__.py
- PageFilter
- Triage
- github
- models/intake/exceptions/__init__.py
- StandInServer
- file
- advisories/exceptions/__init__.py
- Reach
- triage_targets/exceptions/__init__.py
- event_envelope.py
- RefusalReason
- SEPostgresTestServerStartFailedError
- erp_devops/api/dependencies.py
- erp_devops/api/exception_handlers/problem_handler.py
- codes
- Money
- usage_event.py
- SyntheticCatalog
- OutboxStore
- filters/exceptions/__init__.py
- EventEnvelope
- FrozenErpModel
- MeteringServerRepository
- SyntheticUser
- problem_details.py
- BaseRepository
- calls/exceptions/__init__.py
- LogCapture
- StandInHandler
- user_tickets.py
- country_rules.py
- IntakeSubmission
- ContractComparator
- codes
- SEInvalidListPageException
- SEInvalidTicketDraftException
- codes
- AsyncRunnable
- StandInAnswer
- SEInvalidStandInRouteException
- synthetic/exceptions/__init__.py
- country_rule.py
- ListPager
- rights_decision.py
- outbox_relay.py
- OutboxRelay
- Publisher
- list_pager.py
- IntakeRecord
- read_issue.py
- MaskedScreenshot
- ProblemHandler
- ContractService
- PaidCall
- synthetic_company.py
- settlement.py
- IntakeReceipt
- RuleVersion
- ContextConfig
- TriageTarget
- TriageTargetsConfig
- Clock
- ._call
- country_pack_repository.py
- MeteringClient
- PostgresBinaries
- github_app_client.py
- platform_config.py
- contracts/exceptions/__init__.py
- country_pack.py
- PostgresConnection
- stand_in/exceptions/__init__.py
- ErrorCatalog
- error_code_entry.py
- erp_models/exceptions/__init__.py
- ids/exceptions/__init__.py
- platform/conf/logger.yaml
- SEContractChangeInvalidKind
- erp_country_rules/models/exceptions/__init__.py
- logging/conf/logger.yaml
- ErrorCodeEntry
- BudgetCheck
- SEStandInServerError
- SEDevopsConfigInvalidTriageTargets
- GithubIssue
- SEServiceHealthInvalidStatus
- error_catalog.py
- Runnable
- idempotency_key.py
- ContractChange
- ContractReport
- TriageTimeLeft
- file
- file
- json
- SEErrorCodeCatalogUnreadableError
- entries
- SECountryRulesError
- file
- file
- json
- opaque_id.py
- catalogs/yaml_catalog.py
- list_user_features
- SEDevopsConfigInvalidError
- SELoggingConfigInvalidError
- SETriageTransitionError
- SESecretUnreadableError
- log_colors
- SEProblemUnknownCodeError
- log_colors
- console
- console
- console
- console
- LoggingSetup
- synthetic.yaml
- JsonLinesFormatter
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `IntakeService` - 40 edges
2. `GithubAppClient` - 40 edges
3. `IssueReader` - 39 edges
4. `FrozenErpModel` - 39 edges
5. `SEInvalidModelException` - 33 edges
6. `IntakeRecord` - 30 edges
7. `RequestReader` - 30 edges
8. `IntakeSubmission` - 26 edges
9. `CompanyContextService` - 26 edges
10. `Triage` - 25 edges

## Surprising Connections (you probably didn't know these)
- `ErrorCodeRepository` --uses--> `ErrorCatalog`  [INFERRED]
  platform/src/erp_platform/storage/catalogs/error_code_repository.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OperationNotSupportedHandler` --uses--> `ErrorCatalog`  [INFERRED]
  shared/context/src/erp_context/api/problems/operation_not_supported_handler.py → models/src/erp_models/errors/catalogs/error_catalog.py
- `OutboxStore` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/outbox_store.py → models/src/erp_models/events/event_envelope.py
- `Publisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/publisher.py → models/src/erp_models/events/event_envelope.py
- `RecordingPublisher` --uses--> `EventEnvelope`  [INFERRED]
  shared/outbox/src/erp_outbox/storage/publishers/recording_publisher.py → models/src/erp_models/events/event_envelope.py

## Import Cycles
- None detected.

## Communities (307 total, 203 thin omitted)

### Community 0 - "CompanyContextService"
Cohesion: 0.05
Nodes (12): AppFactory, PlatformConfig, ProblemService, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse, RefusalHandler, RequestContext (+4 more)

### Community 1 - "issue_reader.py"
Cohesion: 0.06
Nodes (14): UserFeatureLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem (+6 more)

### Community 2 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 3 - "app_config_loader.py"
Cohesion: 0.05
Nodes (10): AppConfigLoader, EnvironmentOverrides, ConfigSection, SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError (+2 more)

### Community 4 - "models/github/exceptions/__init__.py"
Cohesion: 0.05
Nodes (14): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException (+6 more)

### Community 5 - "intake_service.py"
Cohesion: 0.06
Nodes (11): GithubAppConfig, IntakeConfig, IntakeRoute, SecurityTermCatalog, SanitiserCatalog, IntakeService, CallRetrier, RouteSelector (+3 more)

### Community 6 - "models/reads/exceptions/__init__.py"
Cohesion: 0.08
Nodes (23): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+15 more)

### Community 7 - "UserContext"
Cohesion: 0.07
Nodes (8): CompanyId, RightsGuard, RecordRef, UserContext, PolicyEffect, RightsDecision, Policy, RightsService

### Community 8 - "refusals/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+5 more)

### Community 9 - "request_reader.py"
Cohesion: 0.07
Nodes (10): get_intake_service(), get_request(), list_requests(), submit(), RequestItem, ListPage, RequestKind, RequestState (+2 more)

### Community 10 - "GithubAppClient"
Cohesion: 0.08
Nodes (3): GithubAdvisory, ReadIssue, GithubAppClient

### Community 11 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): BugOrFeatureRequest, SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease (+4 more)

### Community 12 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 13 - "TestingPlugin"
Cohesion: 0.06
Nodes (6): SyntheticCompanyContext, SyntheticCompany, TestingPlugin, CompanyBuilder, SyntheticBuilder, UserBuilder

### Community 14 - "typing"
Cohesion: 0.09
Nodes (5): LoggingService, ConfigFileRepository, SEConfigFileUnreadableError, SEConfigStorageError, ErrorCodeRepository

### Community 15 - "tickets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature (+4 more)

### Community 16 - "BaseService"
Cohesion: 0.06
Nodes (5): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, BaseService

### Community 17 - "testing_plugin.py"
Cohesion: 0.07
Nodes (5): HelperFactory, PostgresTestServerFactory, StandInServerFactory, PostgresServerConfig, PostgresTestServer

### Community 18 - "SELoggingConfigInvalidError"
Cohesion: 0.07
Nodes (5): LogContext, ContextFilter, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 19 - "context/exceptions/__init__.py"
Cohesion: 0.08
Nodes (15): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException, SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId (+7 more)

### Community 20 - "intake/screenshots/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 21 - "sanitiser_catalog.py"
Cohesion: 0.07
Nodes (8): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, YamlCatalog

### Community 22 - "._file_issues"
Cohesion: 0.07
Nodes (3): SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 23 - "HealthService"
Cohesion: 0.08
Nodes (8): get_health_service(), get_logger(), get_health(), HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, HealthService

### Community 24 - "GithubIssueDraft"
Cohesion: 0.09
Nodes (10): UserLabel, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueInvalidHtmlUrl, SEGithubIssueInvalidId, SEGithubIssueInvalidNumber (+2 more)

### Community 25 - "problem.py"
Cohesion: 0.09
Nodes (9): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+1 more)

### Community 26 - "erp_devops/api/app_factory.py"
Cohesion: 0.08
Nodes (5): AppFactory, AppLifespan, ReadProblemHandler, DevopsConfig, ConfigService

### Community 27 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (14): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+6 more)

### Community 28 - "postgres/exceptions/__init__.py"
Cohesion: 0.10
Nodes (10): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+2 more)

### Community 29 - "PageFilter"
Cohesion: 0.08
Nodes (3): IssueFilter, PageFilter, RequestFilter

### Community 30 - "Triage"
Cohesion: 0.12
Nodes (5): Severity, TriageStage, TriageState, Triage, TriageService

### Community 31 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 32 - "models/intake/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 33 - "StandInServer"
Cohesion: 0.11
Nodes (5): HttpMethod, StandInRequest, StandInRoute, StandInHttpServer, StandInServer

### Community 34 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 35 - "advisories/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 36 - "Reach"
Cohesion: 0.11
Nodes (6): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach, TriagePrioritiser

### Community 37 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.14
Nodes (11): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+3 more)

### Community 38 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 39 - "RefusalReason"
Cohesion: 0.11
Nodes (5): CompanyContextMiddleware, RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoUserError

### Community 40 - "SEPostgresTestServerStartFailedError"
Cohesion: 0.09
Nodes (4): SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError, SEPostgresTestServerStartFailedError

### Community 41 - "erp_devops/api/dependencies.py"
Cohesion: 0.12
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 43 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 44 - "Money"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 45 - "usage_event.py"
Cohesion: 0.14
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 47 - "OutboxStore"
Cohesion: 0.11
Nodes (3): OpaqueId, RecordId, OutboxStore

### Community 48 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 49 - "EventEnvelope"
Cohesion: 0.15
Nodes (8): EventEnvelope, UsageEvent, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError, UsageEventWriter

### Community 50 - "FrozenErpModel"
Cohesion: 0.11
Nodes (6): ErpModel, FrozenErpModel, NoPayload, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 52 - "SyntheticUser"
Cohesion: 0.14
Nodes (6): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticUser

### Community 53 - "problem_details.py"
Cohesion: 0.16
Nodes (6): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, ProblemDetails

### Community 55 - "calls/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+2 more)

### Community 58 - "user_tickets.py"
Cohesion: 0.14
Nodes (7): get_issue_reader(), get_logger(), get_request_reader(), get_draft(), get_user_ticket(), list_user_tickets(), SEReadNotFoundError

### Community 60 - "country_rules.py"
Cohesion: 0.15
Nodes (4): CountryPack, CountryRule, CountryRules, CountryPackRepository

### Community 63 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 64 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 65 - "SEInvalidTicketDraftException"
Cohesion: 0.13
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 66 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 68 - "StandInAnswer"
Cohesion: 0.14
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 69 - "SEInvalidStandInRouteException"
Cohesion: 0.13
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 70 - "synthetic/exceptions/__init__.py"
Cohesion: 0.19
Nodes (9): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+1 more)

### Community 72 - "country_rule.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 74 - "rights_decision.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 75 - "outbox_relay.py"
Cohesion: 0.16
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 76 - "OutboxRelay"
Cohesion: 0.14
Nodes (4): RelayFactory, SqliteRelayFactory, OutboxRelay, SqliteOutboxStore

### Community 78 - "list_pager.py"
Cohesion: 0.23
Nodes (6): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 80 - "read_issue.py"
Cohesion: 0.16
Nodes (4): SEInvalidReadIssueException, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 81 - "MaskedScreenshot"
Cohesion: 0.15
Nodes (3): MaskedScreenshot, SEScreenshotError, SEScreenshotUnreadableError

### Community 85 - "synthetic_company.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 86 - "settlement.py"
Cohesion: 0.17
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 87 - "IntakeReceipt"
Cohesion: 0.15
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 93 - "._call"
Cohesion: 0.17
Nodes (3): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError

### Community 94 - "country_pack_repository.py"
Cohesion: 0.15
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 97 - "github_app_client.py"
Cohesion: 0.21
Nodes (4): GithubAdvisoryDraft, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError

### Community 98 - "platform_config.py"
Cohesion: 0.22
Nodes (3): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths

### Community 99 - "contracts/exceptions/__init__.py"
Cohesion: 0.23
Nodes (5): SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException, SEOpenApiDocumentError, SEOpenApiDocumentUnreadableError

### Community 100 - "country_pack.py"
Cohesion: 0.20
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 102 - "stand_in/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 104 - "error_code_entry.py"
Cohesion: 0.32
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 105 - "erp_models/exceptions/__init__.py"
Cohesion: 0.28
Nodes (4): SEError, SEException, SEInvalidModelException, SEOperationNotSupportedError

### Community 106 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 107 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 108 - "SEContractChangeInvalidKind"
Cohesion: 0.21
Nodes (3): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException

### Community 109 - "erp_country_rules/models/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 110 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 112 - "BudgetCheck"
Cohesion: 0.20
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 113 - "SEStandInServerError"
Cohesion: 0.21
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 117 - "error_catalog.py"
Cohesion: 0.36
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 121 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 127 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 128 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 129 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 131 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 132 - "SECountryRulesError"
Cohesion: 0.31
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 133 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 134 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 135 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 145 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 147 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 148 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 149 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 150 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 151 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 153 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **203 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `CompanyContextService`, `UserContext`, `refusals/exceptions/__init__.py`, `opaque_id.py`, `catalogs/yaml_catalog.py`, `TestingPlugin`, `BaseService`, `HealthService`, `event_envelope.py`, `Money`, `OutboxStore`, `EventEnvelope`, `MeteringServerRepository`, `SyntheticUser`, `problem_details.py`, `country_rules.py`, `PaidCall`, `settlement.py`, `RuleVersion`, `country_pack_repository.py`, `ErrorCatalog`, `error_code_entry.py`, `ErrorCodeEntry`, `BudgetCheck`, `ContractChange`, `ContractReport`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Are the 24 inferred relationships involving `IntakeService` (e.g. with `AppFactory` and `get_intake_service()`) actually correct?**
  _`IntakeService` has 24 INFERRED edges - model-reasoned connections that need verification._
- **Should `CompanyContextService` be split into smaller, more focused modules?**
  _Cohesion score 0.04697380307136405 - nodes in this community are weakly interconnected._
- **Why does `YamlCatalog` connect `sanitiser_catalog.py` to `intake_service.py`, `typing`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `GithubAppClient` (e.g. with `IntakeService` and `IssueReader`) actually correct?**
  _`GithubAppClient` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `issue_reader.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06338028169014084 - nodes in this community are weakly interconnected._
- **Are the 23 inferred relationships involving `IssueReader` (e.g. with `AppFactory` and `get_issue_reader()`) actually correct?**
  _`IssueReader` has 23 INFERRED edges - model-reasoned connections that need verification._