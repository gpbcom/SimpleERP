# Graph Report - models

## Corpus Check
- 545 files · ~98,928 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4799 nodes · 9817 edges · 302 communities (134 shown, 168 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 248 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- triage.py
- country/exceptions/__init__.py
- GithubAppConfig
- context/exceptions/__init__.py
- right.py
- read/exceptions/__init__.py
- run/exceptions/__init__.py
- notice/notice.py
- problem/exceptions/__init__.py
- postgres/exceptions/__init__.py
- tool.py
- evaluation_case.py
- TriageTarget
- advisory/exceptions/__init__.py
- DevOpsAgentRun
- issue/exceptions/__init__.py
- paid_call.py
- pydantic
- user/exceptions/__init__.py
- masking/catalog.py
- webhook.py
- envelope.py
- detail.py
- vulnerability_case/vulnerability_case.py
- requests/assistant/exceptions/__init__.py
- usage.py
- status/item.py
- screenshot/exceptions/__init__.py
- tool_outcome.py
- McpServerEntry
- FrozenErpModel
- SEInvalidRequestStatusQueryException
- CopiesConfig
- erp_models/exceptions/__init__.py
- body/fix.py
- responses/request/request/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- copy/summary.py
- request/item.py
- RefusalCode
- configuration/exceptions/__init__.py
- configuration/request/status.py
- vulnerability_case/notice.py
- version.py
- codes
- entry.py
- choice.py
- SEA2aAgentCardInvalidRoot
- feature/item.py
- audit/page.py
- RequestItem
- devops.py
- ListPage
- PageFilter
- AuditEntry
- quality/kind.py
- cost/page.py
- Money
- StoreConfig
- configuration/request/exceptions/__init__.py
- RequestStatusConfig
- records/copy/exceptions/__init__.py
- SEInvalidRequestCommentException
- RequestState
- SEInvalidRequestStatusException
- requests/github/vulnerability_case/exceptions/__init__.py
- github_event.py
- run_admission.py
- YamlCatalog
- copy/read.py
- MaskedCopy
- GithubRequestEvent
- BudgetsConfig
- VulnerabilityCase
- AuditQuery
- catalogs/request/exceptions/__init__.py
- contract/exceptions/__init__.py
- records/github/vulnerability_case/exceptions/__init__.py
- SEInvalidUserTicketItemException
- errors/configuration/__init__.py
- SEDevOpsAgentReadInvalidCustomerRef
- SEInvalidReachException
- BudgetNotice
- RequestVoteQuery
- quality/exceptions/__init__.py
- SEInvalidUserTicketDetailException
- vulnerability_case/item.py
- audit/query.py
- requests/request/vote/exceptions/__init__.py
- kpi_figure.py
- QualitySummary
- FactoryOffer
- code.py
- CompanySnapshot
- SEGithubInstallationTokenInvalidExpiresAt
- IntakeRecord
- SEInvalidRefreshRequestException
- body/exceptions/__init__.py
- VulnerabilityCaseQuery
- errors/catalog.py
- ContractChange
- SEInvalidCompanySnapshotException
- CopyRead
- SEInvalidIntakeRecordException
- SEInvalidBudgetNoticeException
- QualityReport
- health/status.py
- SEInvalidTriageSummaryException
- PublicRequest
- responses/request/vote/exceptions/__init__.py
- BudgetStatus
- stand_in/request.py
- SyntheticCatalog
- company.py
- platform/exceptions/__init__.py
- paging/exceptions/__init__.py
- RequestStatus
- RequestBudget
- quality/summary.py
- RequestCosts
- cost/run.py
- RunCost
- SEBudgetSettingInvalidAmountEur
- security_term.py
- SEQualityConfigInvalidMinRuns
- DevOpsAgentWrite
- VulnerabilityCaseChangeBody
- IntakeSubmission
- KpiFigure
- RunAdmission
- cost/request.py
- SEInvalidModelException
- company/exceptions/__init__.py
- records/request/exceptions/__init__.py
- records/request/intake/exceptions/__init__.py
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- vote.py
- records/spend/budget/exceptions/__init__.py
- SECommentPostingInvalidText
- ticket/exceptions/__init__.py
- RequestVoteReceipt
- SEInvalidRunAdmissionException
- stand_in/exceptions/__init__.py
- SERawConfigurationInvalidRoot
- SELoggerConfigurationInvalidRoot
- errors/exceptions/__init__.py
- SEOpenApiDocumentInvalidRoot
- BugOrFeatureRequest
- RequestRating
- RequestVote
- requests/request/intake/exceptions/__init__.py
- SEVoteBallotInvalidRequestId
- TicketDraft
- responses/spend/budget/exceptions/__init__.py
- BudgetNoticePage
- route.py
- StandInRequest
- StandInRoute
- ErrorCodeEntry
- SEBudgetCheckInvalidWithinBudget
- SEReservationInvalidReservationId
- RequestFilter
- responses/spend/cost/exceptions/__init__.py
- KindCost
- access_errors.py
- profile.py
- CompanyProfile
- .validate_rules
- TriageCreation
- StandInAnswer
- SEUtcTimestampInvalidInstant
- refusal_catalog_exceptions.py
- SEError
- key.py
- SEOfferChoosingInvalidChoice
- SEInvalidTriageCreationException
- SEStandInServerError
- ConfigSection
- ActorRole
- SEVulnerabilityCaseCreationInvalidChangedBy
- VoteCasting
- SEInvalidVoteCastingException
- SEInvalidOpaqueIdException
- SEYamlCatalogUnreadable
- SEGithubRequestEventMissingRelease
- requests/request/request/exceptions/__init__.py
- .validate_rating
- SEConfigSectionInvalidKey
- receipt.py
- GithubEventAction
- .validate_new_this_month
- SECopyReadRefusalWithoutReason
- BudgetNoticeKind

## God Nodes (most connected - your core abstractions)
1. `SEInvalidModelException` - 73 edges
2. `FrozenErpModel` - 65 edges
3. `DevOpsAgentRun` - 31 edges
4. `SEInvalidVulnerabilityCaseException` - 30 edges
5. `SEInvalidDevOpsAgentRunException` - 27 edges
6. `AuditEntry` - 25 edges
7. `PaidCall` - 23 edges
8. `YamlCatalog` - 22 edges
9. `CompanyId` - 21 edges
10. `DevOpsConfig` - 20 edges

## Surprising Connections (you probably didn't know these)
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/country/rule_version.py → src/erp_models/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/agent/quality.py
- `DevOpsConfig` --uses--> `CopiesConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/copy/copies.py
- `ConfigSection` --uses--> `SEConfigSectionInvalidKey`  [INFERRED]
  src/erp_models/configuration/section.py → src/erp_models/configuration/exceptions/config_section_exceptions.py
- `DevOpsConfig` --uses--> `GithubAppConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/github/app.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (302 total, 168 thin omitted)

### Community 0 - "triage.py"
Cohesion: 0.05
Nodes (18): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+10 more)

### Community 1 - "country/exceptions/__init__.py"
Cohesion: 0.05
Nodes (17): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+9 more)

### Community 2 - "GithubAppConfig"
Cohesion: 0.06
Nodes (17): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+9 more)

### Community 3 - "context/exceptions/__init__.py"
Cohesion: 0.05
Nodes (18): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+10 more)

### Community 4 - "right.py"
Cohesion: 0.05
Nodes (15): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, DevOpsAgentRight, AgentPermission (+7 more)

### Community 5 - "read/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 6 - "run/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): ReadTarget, SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens (+21 more)

### Community 7 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 8 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): ProblemDetails, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction (+8 more)

### Community 9 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+8 more)

### Community 10 - "tool.py"
Cohesion: 0.06
Nodes (13): AssistantToolCatalog, ToolEffect, SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod (+5 more)

### Community 11 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 12 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 13 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 15 - "issue/exceptions/__init__.py"
Cohesion: 0.06
Nodes (11): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId (+3 more)

### Community 16 - "paid_call.py"
Cohesion: 0.08
Nodes (10): UsageEvent, SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule (+2 more)

### Community 17 - "pydantic"
Cohesion: 0.08
Nodes (3): OfferChoice, MaskedScreenshot, OfferChoosing

### Community 18 - "user/exceptions/__init__.py"
Cohesion: 0.08
Nodes (10): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters (+2 more)

### Community 19 - "masking/catalog.py"
Cohesion: 0.08
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 20 - "webhook.py"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 21 - "envelope.py"
Cohesion: 0.09
Nodes (9): OpaqueId, EventEnvelope, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId (+1 more)

### Community 22 - "detail.py"
Cohesion: 0.08
Nodes (14): UserFeatureLabel, UserLabel, UserTicketLabel, Severity, TriageStage, TriageState, FeatureState, ReadView (+6 more)

### Community 23 - "vulnerability_case/vulnerability_case.py"
Cohesion: 0.09
Nodes (20): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy, SEVulnerabilityCaseInvalidClosedAt, SEVulnerabilityCaseInvalidConfirmedAt (+12 more)

### Community 24 - "requests/assistant/exceptions/__init__.py"
Cohesion: 0.09
Nodes (10): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, SEInvalidMcpToolArgumentsException, SEMcpToolArgumentsInvalidRoot (+2 more)

### Community 25 - "usage.py"
Cohesion: 0.09
Nodes (12): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException, SEUsageEventInvalidActualCost (+4 more)

### Community 26 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 27 - "screenshot/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 28 - "tool_outcome.py"
Cohesion: 0.10
Nodes (8): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome

### Community 29 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 30 - "FrozenErpModel"
Cohesion: 0.08
Nodes (9): FrozenErpModel, NoPayload, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, CursorPage, SyntheticCompany (+1 more)

### Community 31 - "SEInvalidRequestStatusQueryException"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 32 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 33 - "erp_models/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError (+6 more)

### Community 34 - "body/fix.py"
Cohesion: 0.09
Nodes (8): SEInvalidVulnerabilityCaseFixBodyException, SEVulnerabilityCaseFixBodyInvalidFailingTest, SEVulnerabilityCaseFixBodyInvalidRelease, SEVulnerabilityCaseFixBodyInvalidReleasedAt, VulnerabilityCaseFixBody, SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, VulnerabilityCaseFix

### Community 35 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.10
Nodes (15): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException (+7 more)

### Community 36 - "synthetic/exceptions/__init__.py"
Cohesion: 0.12
Nodes (14): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+6 more)

### Community 37 - "copy/summary.py"
Cohesion: 0.11
Nodes (7): CopyState, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 38 - "request/item.py"
Cohesion: 0.11
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 39 - "RefusalCode"
Cohesion: 0.11
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 40 - "configuration/exceptions/__init__.py"
Cohesion: 0.14
Nodes (7): ErpModel, ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 41 - "configuration/request/status.py"
Cohesion: 0.13
Nodes (11): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+3 more)

### Community 42 - "vulnerability_case/notice.py"
Cohesion: 0.13
Nodes (9): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseCreationBody, VulnerabilityCaseCreation (+1 more)

### Community 43 - "version.py"
Cohesion: 0.12
Nodes (6): SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt, SEBudgetVersionInvalidSetBy, SEInvalidBudgetVersionException, BudgetVersion

### Community 44 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 45 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 46 - "choice.py"
Cohesion: 0.14
Nodes (6): RequestOfferChoice, SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 47 - "SEA2aAgentCardInvalidRoot"
Cohesion: 0.11
Nodes (6): A2aAgentCard, SEA2aAgentCardInvalidRoot, SEInvalidA2aAgentCardException, SEInvalidToolInputSchemaException, SEToolInputSchemaInvalidRoot, ToolInputSchema

### Community 48 - "feature/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 49 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 51 - "devops.py"
Cohesion: 0.14
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 52 - "ListPage"
Cohesion: 0.14
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 53 - "PageFilter"
Cohesion: 0.14
Nodes (8): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, PageFilter, IssueFilter

### Community 55 - "quality/kind.py"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 56 - "cost/page.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 57 - "Money"
Cohesion: 0.12
Nodes (5): Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 58 - "StoreConfig"
Cohesion: 0.13
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 59 - "configuration/request/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 61 - "records/copy/exceptions/__init__.py"
Cohesion: 0.15
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 62 - "SEInvalidRequestCommentException"
Cohesion: 0.12
Nodes (6): RequestComment, SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 63 - "RequestState"
Cohesion: 0.12
Nodes (6): RequestKind, RequestState, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 64 - "SEInvalidRequestStatusException"
Cohesion: 0.12
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 65 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity (+2 more)

### Community 66 - "github_event.py"
Cohesion: 0.14
Nodes (11): GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest (+3 more)

### Community 67 - "run_admission.py"
Cohesion: 0.13
Nodes (9): AdmissionDecision, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 68 - "YamlCatalog"
Cohesion: 0.14
Nodes (6): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog, YamlCatalog

### Community 69 - "copy/read.py"
Cohesion: 0.13
Nodes (9): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+1 more)

### Community 72 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 75 - "catalogs/request/exceptions/__init__.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 76 - "contract/exceptions/__init__.py"
Cohesion: 0.16
Nodes (7): ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 77 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 78 - "SEInvalidUserTicketItemException"
Cohesion: 0.13
Nodes (5): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState

### Community 79 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 80 - "SEDevOpsAgentReadInvalidCustomerRef"
Cohesion: 0.13
Nodes (4): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 81 - "SEInvalidReachException"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 84 - "quality/exceptions/__init__.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 85 - "SEInvalidUserTicketDetailException"
Cohesion: 0.13
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 86 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 87 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 88 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter

### Community 89 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 92 - "code.py"
Cohesion: 0.23
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 94 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 96 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 97 - "body/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SEInvalidVulnerabilityCaseChangeBodyException, SEVulnerabilityCaseChangeBodyInvalidExploited, SEVulnerabilityCaseChangeBodyInvalidSeverity, SEInvalidVulnerabilityCaseCreationBodyException, SEVulnerabilityCaseCreationBodyInvalidAdvisory, SEVulnerabilityCaseCreationBodyInvalidExploited, SEVulnerabilityCaseCreationBodyInvalidSeverity

### Community 99 - "errors/catalog.py"
Cohesion: 0.16
Nodes (5): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 101 - "SEInvalidCompanySnapshotException"
Cohesion: 0.16
Nodes (8): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException

### Community 103 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 104 - "SEInvalidBudgetNoticeException"
Cohesion: 0.16
Nodes (8): SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct, SEInvalidBudgetNoticeException

### Community 106 - "health/status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 107 - "SEInvalidTriageSummaryException"
Cohesion: 0.16
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 109 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.18
Nodes (6): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt

### Community 111 - "stand_in/request.py"
Cohesion: 0.16
Nodes (6): HttpMethod, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 113 - "company.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 114 - "platform/exceptions/__init__.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 115 - "paging/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 118 - "quality/summary.py"
Cohesion: 0.20
Nodes (7): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo

### Community 120 - "cost/run.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 122 - "SEBudgetSettingInvalidAmountEur"
Cohesion: 0.17
Nodes (3): SEBudgetSettingInvalidAmountEur, SEInvalidBudgetSettingException, BudgetSetting

### Community 123 - "security_term.py"
Cohesion: 0.20
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 124 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 125 - "DevOpsAgentWrite"
Cohesion: 0.16
Nodes (3): WorkKind, WriteKind, DevOpsAgentWrite

### Community 130 - "cost/request.py"
Cohesion: 0.22
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 131 - "SEInvalidModelException"
Cohesion: 0.20
Nodes (4): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidModelException

### Community 134 - "company/exceptions/__init__.py"
Cohesion: 0.21
Nodes (3): SECompanySourceInvalidRoot, SEInvalidCompanySourceException, CompanySource

### Community 136 - "records/request/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 137 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 138 - "SEIntakeRecordQueryInvalidRecentlyChangedFirst"
Cohesion: 0.16
Nodes (3): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, IntakeRecordQuery

### Community 139 - "vote.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 140 - "records/spend/budget/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy

### Community 141 - "SECommentPostingInvalidText"
Cohesion: 0.16
Nodes (3): CommentPosting, SECommentPostingInvalidText, SEInvalidCommentPostingException

### Community 143 - "ticket/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 146 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 147 - "stand_in/exceptions/__init__.py"
Cohesion: 0.28
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 148 - "SERawConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidRawConfigurationException, SERawConfigurationInvalidRoot, RawConfiguration

### Community 149 - "SELoggerConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidLoggerConfigurationException, SELoggerConfigurationInvalidRoot, LoggerConfiguration

### Community 150 - "errors/exceptions/__init__.py"
Cohesion: 0.32
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 151 - "SEOpenApiDocumentInvalidRoot"
Cohesion: 0.21
Nodes (3): OpenApiDocument, SEInvalidOpenApiDocumentException, SEOpenApiDocumentInvalidRoot

### Community 155 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 156 - "SEVoteBallotInvalidRequestId"
Cohesion: 0.17
Nodes (3): VoteBallot, SEInvalidVoteBallotException, SEVoteBallotInvalidRequestId

### Community 158 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException

### Community 160 - "route.py"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 164 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 165 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 167 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount

### Community 169 - "access_errors.py"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 170 - "profile.py"
Cohesion: 0.27
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 172 - ".validate_rules"
Cohesion: 0.18
Nodes (3): SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseStateMismatch

### Community 176 - "refusal_catalog_exceptions.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 177 - "SEError"
Cohesion: 0.29
Nodes (3): SEError, SEException, SEOperationNotSupportedError

### Community 178 - "key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 180 - "SEInvalidTriageCreationException"
Cohesion: 0.27
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 181 - "SEStandInServerError"
Cohesion: 0.27
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 183 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 187 - "SEInvalidVoteCastingException"
Cohesion: 0.32
Nodes (3): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest

## Knowledge Gaps
- **168 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `ReadRequest` connect `read/exceptions/__init__.py` to `pydantic`, `run/exceptions/__init__.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `triage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.053554040895813046 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `country/exceptions/__init__.py`, `SEInvalidModelException`, `context/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `tool.py`, `paid_call.py`, `envelope.py`, `errors/exceptions/__init__.py`, `requests/assistant/exceptions/__init__.py`, `usage.py`, `tool_outcome.py`, `ErrorCodeEntry`, `SEBudgetCheckInvalidWithinBudget`, `SEReservationInvalidReservationId`, `RefusalCode`, `configuration/exceptions/__init__.py`, `Money`, `YamlCatalog`, `contract/exceptions/__init__.py`, `code.py`, `ContractChange`, `health/status.py`, `company.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `country/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05092276144907724 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `country/exceptions/__init__.py`, `context/exceptions/__init__.py`, `company/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `paid_call.py`, `SERawConfigurationInvalidRoot`, `SELoggerConfigurationInvalidRoot`, `errors/exceptions/__init__.py`, `SEOpenApiDocumentInvalidRoot`, `requests/assistant/exceptions/__init__.py`, `usage.py`, `erp_models/exceptions/__init__.py`, `SEBudgetCheckInvalidWithinBudget`, `SEReservationInvalidReservationId`, `synthetic/exceptions/__init__.py`, `configuration/exceptions/__init__.py`, `SEA2aAgentCardInvalidRoot`, `refusal_catalog_exceptions.py`, `SEError`, `Money`, `contract/exceptions/__init__.py`, `code.py`, `errors/catalog.py`, `health/status.py`, `company.py`, `platform/exceptions/__init__.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `GithubAppConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.05701592002961866 - nodes in this community are weakly interconnected._
- **Should `context/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._