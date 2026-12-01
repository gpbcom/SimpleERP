# Graph Report - backend

## Corpus Check
- 488 files · ~84,566 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4040 nodes · 8238 edges · 316 communities (105 shown, 211 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 385 edges (avg confidence: 0.94)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- RequestService
- CompanyContextService
- config/intake/exceptions/__init__.py
- NoPayload
- typing
- responses/problems/exceptions/__init__.py
- OutboxRelay
- triage_targets/exceptions/__init__.py
- ticket_draft_service.py
- UserTicketRepository
- error_catalog.py
- vulnerability_case.py
- EventEnvelope
- VulnerabilityRepository
- requests/exceptions/__init__.py
- UserContext
- refusal_code.py
- OutboxStore
- UserTicketService
- BaseService
- items/exceptions/__init__.py
- user_ticket_service.py
- reads/exceptions/__init__.py
- erp_devops/api/app_factory.py
- RequestContext
- context/exceptions/__init__.py
- HealthService
- screenshots/exceptions/__init__.py
- Runnable
- testing_plugin.py
- FrozenErpModel
- models/triage/exceptions/__init__.py
- github
- IntakeRecord
- configuration_service.py
- CompanyId
- MeteringServerRepository
- HealthService
- file
- ProblemHandler
- advisories/exceptions/__init__.py
- erp_devops/api/exception_handlers/problem_handler.py
- UserFeatureService
- event_envelope.py
- paid_call.py
- models/intake/exceptions/__init__.py
- Triage
- user_feature_service.py
- read_issue.py
- PageFilter
- codes
- Money
- LogCapture
- GithubIssueDraft
- filters/exceptions/__init__.py
- Reach
- company_id.py
- ContractComparator
- BaseRepository
- StandInHandler
- SEInvalidIntakeSubmissionException
- postgres/exceptions/__init__.py
- stand_in/exceptions/__init__.py
- postgres_test_server.py
- GithubAppConfig
- StandInAnswer
- codes
- SEInvalidListPageException
- SEInvalidUserFeatureItemException
- contract_change.py
- SEInvalidPostgresServerConfigException
- codes
- country_rules.py
- user_ticket_repository.py
- TriageCreation
- errors/configuration/__init__.py
- country_rule.py
- LogContext
- platform_config.py
- synthetic/exceptions/__init__.py
- StandInServer
- country_pack_exceptions.py
- PaidCall
- SyntheticCatalog
- ContractService
- SEInvalidSanitiserCatalogException
- ._updated
- RuleVersion
- PostgresConnection
- EnvironmentOverrides
- country_pack.py
- AppConfigLoader
- github/exceptions/__init__.py
- service/request/exceptions/__init__.py
- usage_event.py
- StandInRoute
- get_user_ticket
- SEInvalidSecurityTermCatalogException
- stand_in_server.py
- countries/exceptions/__init__.py
- erp_models/configuration/exceptions/__init__.py
- ids/exceptions/__init__.py
- StandInRequest
- platform/conf/logger.yaml
- logging/conf/logger.yaml
- request_item.py
- erp_models/exceptions/__init__.py
- exceptions/errors/__init__.py
- SEInvalidStandInRouteException
- synthetic_user.py
- SEDevopsConfigInvalidTriageTargets
- UserFeature
- UserTicket
- SEServiceHealthInvalidStatus
- triage.py
- storage/request/exceptions/__init__.py
- SEAccessError
- SEGithubSubIssueLinkInvalidSubIssueId
- SEInvalidUserFeatureException
- SEInvalidUserTicketException
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- SEError
- ContractReport
- GithubInstallationToken
- IntakeReceipt
- TriageTimeLeft
- ConfigSection
- SECountryRulesConfigInvalidPacksDir
- synthetic_company_exceptions.py
- file
- file
- json
- entries
- file
- file
- json
- SELoggingConfigInvalidError
- SEOutboxError
- log_colors
- SEProblemUnknownCodeError
- log_colors
- SEConfigSectionInvalidKey
- SEOpenApiDocumentError
- console
- console
- console
- console
- synthetic.yaml
- synthetic_data_errors.py
- JsonLinesFormatter
- sanitiser_patterns.yaml
- platform/conf/app.yaml
- security_terms.yaml

## God Nodes (most connected - your core abstractions)
1. `RequestService` - 67 edges
2. `FrozenErpModel` - 59 edges
3. `SEInvalidModelException` - 59 edges
4. `UserTicketService` - 54 edges
5. `NoPayload` - 47 edges
6. `ListPage` - 42 edges
7. `UserFeatureService` - 42 edges
8. `UserTicketRepository` - 41 edges
9. `IntakeRecord` - 37 edges
10. `Triage` - 31 edges

## Surprising Connections (you probably didn't know these)
- `CountryRules` --uses--> `CountryPack`  [INFERRED]
  shared/country-rules/src/erp_country_rules/service/rules/country_rules.py → models/src/erp_models/catalogs/countries/country_pack.py
- `CountryPackRepository` --uses--> `CountryPack`  [INFERRED]
  shared/country-rules/src/erp_country_rules/storage/packs/country_pack_repository.py → models/src/erp_models/catalogs/countries/country_pack.py
- `CountryRules` --uses--> `CountryRule`  [INFERRED]
  shared/country-rules/src/erp_country_rules/service/rules/country_rules.py → models/src/erp_models/catalogs/countries/country_rule.py
- `CountryRules` --uses--> `RuleVersion`  [INFERRED]
  shared/country-rules/src/erp_country_rules/service/rules/country_rules.py → models/src/erp_models/catalogs/countries/rule_version.py
- `AppFactory` --uses--> `RefusalCatalog`  [INFERRED]
  platform/src/erp_platform/api/app_factory.py → models/src/erp_models/catalogs/refusals/refusal_catalog.py

## Import Cycles
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/country_rules_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/access_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/metering_errors.py -> models/src/erp_models/exceptions/__init__.py`
- 3-file cycle: `models/src/erp_models/exceptions/__init__.py -> models/src/erp_models/exceptions/errors/__init__.py -> models/src/erp_models/exceptions/errors/outbox_errors.py -> models/src/erp_models/exceptions/__init__.py`

## Communities (316 total, 211 thin omitted)

### Community 0 - "RequestService"
Cohesion: 0.05
Nodes (5): GithubSubIssueLink, IntakeSubmission, RequestFilter, RequestItem, RequestService

### Community 1 - "CompanyContextService"
Cohesion: 0.05
Nodes (11): ContextConfig, Problem, AppFactory, ProblemService, CompanyContextMiddleware, OperationNotSupportedHandler, ProblemBuilder, ProblemResponse (+3 more)

### Community 2 - "config/intake/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+8 more)

### Community 3 - "NoPayload"
Cohesion: 0.05
Nodes (6): BaseService, NoPayload, ListPage, ConfigurationService, LogService, TriageService

### Community 4 - "typing"
Cohesion: 0.08
Nodes (7): IntakeRoute, IntakeRecordQuery, MaskedScreenshot, SecurityTermCatalog, SanitiserCatalog, YamlCatalog, ErrorCodeRepository

### Community 5 - "responses/problems/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+6 more)

### Community 6 - "OutboxRelay"
Cohesion: 0.05
Nodes (6): RelayFactory, SqliteRelayFactory, OutboxRelay, Publisher, RecordingPublisher, SqliteOutboxStore

### Community 7 - "triage_targets/exceptions/__init__.py"
Cohesion: 0.07
Nodes (12): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+4 more)

### Community 8 - "ticket_draft_service.py"
Cohesion: 0.06
Nodes (11): get_logger(), get_request_service(), get_ticket_draft_service(), get_user_feature_service(), get_user_ticket_service(), get_request(), list_requests(), submit() (+3 more)

### Community 10 - "error_catalog.py"
Cohesion: 0.07
Nodes (13): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference (+5 more)

### Community 11 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 12 - "EventEnvelope"
Cohesion: 0.06
Nodes (7): EventEnvelope, UsageEvent, SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp, MeteringClient, UsageEventWriter

### Community 13 - "VulnerabilityRepository"
Cohesion: 0.07
Nodes (3): GithubAdvisoryDraft, GithubAdvisory, VulnerabilityRepository

### Community 14 - "requests/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest (+3 more)

### Community 15 - "UserContext"
Cohesion: 0.08
Nodes (9): RefusalCatalog, PolicyEffect, RefusalReason, RecordRef, RightsDecision, UserContext, RightsGuard, Policy (+1 more)

### Community 16 - "refusal_code.py"
Cohesion: 0.09
Nodes (12): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+4 more)

### Community 17 - "OutboxStore"
Cohesion: 0.06
Nodes (5): RecordId, SyntheticUser, OutboxStore, SyntheticBuilder, UserBuilder

### Community 19 - "BaseService"
Cohesion: 0.06
Nodes (5): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, BaseService

### Community 20 - "items/exceptions/__init__.py"
Cohesion: 0.08
Nodes (18): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+10 more)

### Community 21 - "user_ticket_service.py"
Cohesion: 0.11
Nodes (12): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState (+4 more)

### Community 22 - "reads/exceptions/__init__.py"
Cohesion: 0.10
Nodes (17): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity (+9 more)

### Community 23 - "erp_devops/api/app_factory.py"
Cohesion: 0.07
Nodes (6): AppFactory, AppLifespan, DevopsConfig, TriageTargetsConfig, SEDevopsConfigError, SEDevopsConfigInvalidError

### Community 24 - "RequestContext"
Cohesion: 0.07
Nodes (3): RequestContext, RequestContextStore, SyntheticCompanyContext

### Community 25 - "context/exceptions/__init__.py"
Cohesion: 0.08
Nodes (10): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, SEInvalidUserContextException (+2 more)

### Community 26 - "HealthService"
Cohesion: 0.07
Nodes (8): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus, get_health_service(), get_logger(), get_health(), HealthService

### Community 27 - "screenshots/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 28 - "Runnable"
Cohesion: 0.08
Nodes (5): RunnableFactory, AsyncRunnable, Runnable, HelperFactory, StandInServerFactory

### Community 29 - "testing_plugin.py"
Cohesion: 0.08
Nodes (5): PostgresServerConfig, PostgresTestServerFactory, TestingPlugin, PostgresTestServer, CompanyBuilder

### Community 30 - "FrozenErpModel"
Cohesion: 0.08
Nodes (10): ErpModel, FrozenErpModel, NoPayload, CountryRulesConfig, SEInvalidModelException, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException (+2 more)

### Community 31 - "models/triage/exceptions/__init__.py"
Cohesion: 0.10
Nodes (16): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+8 more)

### Community 32 - "github"
Cohesion: 0.06
Nodes (33): acknowledge_within_h, resolve_at_next_release, resolve_within_h, github, api_url, app_id, installation_id, owner (+25 more)

### Community 34 - "configuration_service.py"
Cohesion: 0.09
Nodes (5): BaseRepository, EntityOperations, ConfigurationRepository, SEConfigFileUnreadableError, SEConfigStorageError

### Community 35 - "CompanyId"
Cohesion: 0.09
Nodes (6): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, CompanyId, SyntheticCompany

### Community 36 - "MeteringServerRepository"
Cohesion: 0.09
Nodes (3): Settlement, Reservation, MeteringServerRepository

### Community 37 - "HealthService"
Cohesion: 0.10
Nodes (5): get_health_service(), health(), ServiceHealthState, ServiceHealth, HealthService

### Community 38 - "file"
Cohesion: 0.07
Nodes (29): level, class, class, datefmt, format, formatter, stream, disable_existing_loggers (+21 more)

### Community 39 - "ProblemHandler"
Cohesion: 0.10
Nodes (5): OperationProblemHandler, ProblemHandler, ReadProblemHandler, SEOperationError, SEOperationNotSupportedError

### Community 40 - "advisories/exceptions/__init__.py"
Cohesion: 0.10
Nodes (6): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 43 - "event_envelope.py"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 44 - "paid_call.py"
Cohesion: 0.15
Nodes (11): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+3 more)

### Community 45 - "models/intake/exceptions/__init__.py"
Cohesion: 0.13
Nodes (11): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked (+3 more)

### Community 47 - "user_feature_service.py"
Cohesion: 0.16
Nodes (7): SEReadError, SEReadInvalidCursorError, SEReadInvalidLimitError, SEReadInvalidViewError, SEReadNotFoundError, SEReadSourceNotAnsweringError, SEReadSourceRefusedError

### Community 48 - "read_issue.py"
Cohesion: 0.12
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 50 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 51 - "Money"
Cohesion: 0.12
Nodes (5): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money

### Community 53 - "GithubIssueDraft"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 54 - "filters/exceptions/__init__.py"
Cohesion: 0.17
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 55 - "Reach"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 56 - "company_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 60 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.12
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 62 - "postgres/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEPostgresBinariesNotFoundError, SEPostgresTestServerError, SEPostgresTestServerNotStartedError (+1 more)

### Community 63 - "stand_in/exceptions/__init__.py"
Cohesion: 0.16
Nodes (9): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError (+1 more)

### Community 66 - "StandInAnswer"
Cohesion: 0.12
Nodes (5): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, StandInAnswer

### Community 67 - "codes"
Cohesion: 0.09
Nodes (21): codes, DEVOPS-INTAKE-01, DEVOPS-INTAKE-02, DEVOPS-INTAKE-03, DEVOPS-REQUEST-01, action, reference, title (+13 more)

### Community 68 - "SEInvalidListPageException"
Cohesion: 0.13
Nodes (5): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal

### Community 69 - "SEInvalidUserFeatureItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 70 - "contract_change.py"
Cohesion: 0.16
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 71 - "SEInvalidPostgresServerConfigException"
Cohesion: 0.13
Nodes (5): SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs, SEPostgresServerConfigInvalidStartTimeoutS, SEPostgresServerConfigInvalidUser

### Community 72 - "codes"
Cohesion: 0.09
Nodes (21): codes, PLATFORM-INTERNAL-01, PLATFORM-METHOD-01, PLATFORM-REQUEST-01, PLATFORM-ROUTE-01, action, reference, title (+13 more)

### Community 74 - "user_ticket_repository.py"
Cohesion: 0.15
Nodes (6): GithubIssueQuery, SEGithubError, SEGithubNotAnsweringError, SEGithubRefusedError, SESecretError, SESecretUnreadableError

### Community 75 - "TriageCreation"
Cohesion: 0.14
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 76 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 77 - "country_rule.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 79 - "platform_config.py"
Cohesion: 0.15
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 80 - "synthetic/exceptions/__init__.py"
Cohesion: 0.22
Nodes (7): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 82 - "country_pack_exceptions.py"
Cohesion: 0.17
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 86 - "SEInvalidSanitiserCatalogException"
Cohesion: 0.18
Nodes (4): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable

### Community 92 - "country_pack.py"
Cohesion: 0.16
Nodes (3): CountryPack, CountryRule, YamlCatalog

### Community 94 - "github/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 95 - "service/request/exceptions/__init__.py"
Cohesion: 0.21
Nodes (5): SEIntakeError, SEIntakeRefusedError, SEIntakeSendFailedError, SEScreenshotError, SEScreenshotUnreadableError

### Community 96 - "usage_event.py"
Cohesion: 0.29
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 101 - "get_user_ticket"
Cohesion: 0.23
Nodes (3): get_draft(), get_user_ticket(), list_user_tickets()

### Community 102 - "SEInvalidSecurityTermCatalogException"
Cohesion: 0.22
Nodes (3): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable

### Community 104 - "countries/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 105 - "erp_models/configuration/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 106 - "ids/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue

### Community 108 - "platform/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 110 - "logging/conf/logger.yaml"
Cohesion: 0.15
Nodes (12): level, service, disable_existing_loggers, filters, context, handlers, loggers, asyncio (+4 more)

### Community 111 - "request_item.py"
Cohesion: 0.26
Nodes (3): BugOrFeatureRequest, RequestKind, RequestState

### Community 112 - "erp_models/exceptions/__init__.py"
Cohesion: 0.27
Nodes (4): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError

### Community 113 - "exceptions/errors/__init__.py"
Cohesion: 0.30
Nodes (5): SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError, SEMeteringUsageEventNotWrittenError

### Community 114 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 115 - "synthetic_user.py"
Cohesion: 0.27
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 120 - "triage.py"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

### Community 121 - "storage/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeRecordError, SEIntakeRecordStorageError, SEIntakeRecordUnreadableError, SEIntakeRecordUnwritableError

### Community 122 - "SEAccessError"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 125 - "SEInvalidUserFeatureException"
Cohesion: 0.27
Nodes (4): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket

### Community 126 - "SEInvalidUserTicketException"
Cohesion: 0.27
Nodes (4): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 131 - "SEError"
Cohesion: 0.29
Nodes (3): SEError, SEException, SEOperationNotSupportedError

### Community 138 - "synthetic_company_exceptions.py"
Cohesion: 0.31
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 139 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 140 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 141 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 142 - "entries"
Cohesion: 0.22
Nodes (8): entries, action_key, code, reason, reference, status, title_key, why_key

### Community 145 - "file"
Cohesion: 0.22
Nodes (9): backupCount, class, encoding, filename, filters, formatter, level, maxBytes (+1 more)

### Community 146 - "file"
Cohesion: 0.22
Nodes (9): datefmt, force_color, format, secondary_log_colors, file, CRITICAL, ERROR, WARNING (+1 more)

### Community 147 - "json"
Cohesion: 0.22
Nodes (9): json, backupCount, class, encoding, filename, filters, formatter, level (+1 more)

### Community 153 - "SEOutboxError"
Cohesion: 0.38
Nodes (3): SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 154 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 156 - "log_colors"
Cohesion: 0.48
Nodes (7): log_colors, log_colors, CRITICAL, DEBUG, ERROR, INFO, WARNING

### Community 162 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 163 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 164 - "console"
Cohesion: 0.33
Nodes (6): class, filters, formatter, level, stream, console

### Community 165 - "console"
Cohesion: 0.33
Nodes (6): datefmt, format, secondary_log_colors, formatters, console, json

### Community 166 - "synthetic.yaml"
Cohesion: 0.33
Nodes (5): company_words, email_domain, first_names, last_names, sectors

## Knowledge Gaps
- **211 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `RequestService` connect `RequestService` to `GithubAppConfig`, `IntakeRecord`, `NoPayload`, `typing`, `ticket_draft_service.py`, `UserTicketRepository`, `VulnerabilityRepository`, `request_item.py`, `user_feature_service.py`, `user_ticket_service.py`, `GithubIssueDraft`, `erp_devops/api/app_factory.py`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `RequestService` (e.g. with `AppFactory` and `get_request_service()`) actually correct?**
  _`RequestService` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `RequestService` be split into smaller, more focused modules?**
  _Cohesion score 0.045112781954887216 - nodes in this community are weakly interconnected._
- **Why does `NoPayload` connect `NoPayload` to `RequestService`, `configuration_service.py`, `typing`, `HealthService`, `ticket_draft_service.py`, `UserFeatureService`, `VulnerabilityRepository`, `user_feature_service.py`, `UserTicketService`, `user_ticket_service.py`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **Should `CompanyContextService` be split into smaller, more focused modules?**
  _Cohesion score 0.04927536231884058 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `CompanyContextService`, `ContractReport`, `responses/problems/exceptions/__init__.py`, `error_catalog.py`, `EventEnvelope`, `UserContext`, `refusal_code.py`, `OutboxStore`, `BaseService`, `RequestContext`, `context/exceptions/__init__.py`, `HealthService`, `CompanyId`, `MeteringServerRepository`, `erp_devops/api/exception_handlers/problem_handler.py`, `event_envelope.py`, `paid_call.py`, `Money`, `company_id.py`, `ContractComparator`, `contract_change.py`, `country_rule.py`, `PaidCall`, `RuleVersion`, `country_pack.py`, `usage_event.py`, `countries/exceptions/__init__.py`, `synthetic_user.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `config/intake/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053830227743271224 - nodes in this community are weakly interconnected._