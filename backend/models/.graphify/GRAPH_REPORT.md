# Graph Report - models

## Corpus Check
- 549 files · ~99,878 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4836 nodes · 10000 edges · 289 communities (123 shown, 166 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 288 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- GithubAppConfig
- right.py
- records/spend/budget/exceptions/__init__.py
- company/exceptions/__init__.py
- read/exceptions/__init__.py
- notice/notice.py
- enum
- record_id.py
- postgres/exceptions/__init__.py
- usage.py
- code.py
- AssistantTool
- FrozenErpModel
- evaluation_case.py
- country/exceptions/__init__.py
- TriageTarget
- advisory/exceptions/__init__.py
- configuration/exceptions/__init__.py
- catalogs/request/exceptions/__init__.py
- pydantic
- context/exceptions/__init__.py
- issue/exceptions/__init__.py
- vulnerability_case/vulnerability_case.py
- erp_models/exceptions/__init__.py
- run/exceptions/__init__.py
- DevOpsAgentRun
- masking/catalog.py
- screenshot/exceptions/__init__.py
- webhook.py
- tool_call.py
- request/item.py
- problem/exceptions/__init__.py
- SEInvalidModelException
- status/item.py
- paid_call.py
- McpServerEntry
- UserTicketDetail
- status/query.py
- Money
- CopiesConfig
- errors/exceptions/__init__.py
- RecordId
- SEInvalidPublicRequestException
- UserTicketLabel
- synthetic/exceptions/__init__.py
- copy/masked.py
- vulnerability_case/enums.py
- responses/request/request/exceptions/__init__.py
- configuration/request/status.py
- Triage
- copy/summary.py
- codes
- entry.py
- SEInvalidGithubRequestEventException
- SEA2aAgentCardInvalidRoot
- audit/page.py
- RequestItem
- devops.py
- ListPage
- PageFilter
- AuditEntry
- records/request/exceptions/__init__.py
- SEInvalidTriageException
- quality/kind.py
- ticket/exceptions/__init__.py
- responses/spend/budget/exceptions/__init__.py
- cost/page.py
- StoreConfig
- configuration/request/exceptions/__init__.py
- RequestStatusConfig
- VulnerabilityCase
- SEInvalidRequestRatingException
- requests/github/vulnerability_case/exceptions/__init__.py
- run_admission.py
- MaskedCopy
- GithubRequestEvent
- feature/item.py
- BudgetsConfig
- AuditQuery
- errors/configuration/__init__.py
- SEDevOpsAgentReadInvalidCustomerRef
- CopyRead
- SEInvalidReachException
- problem_details_exceptions.py
- detail.py
- VulnerabilityCaseChangeBody
- RequestVoteQuery
- quality/exceptions/__init__.py
- vulnerability_case/item.py
- records/github/vulnerability_case/exceptions/__init__.py
- records/request/intake/exceptions/__init__.py
- body/exceptions/__init__.py
- audit/query.py
- kpi_figure.py
- QualitySummary
- FactoryOffer
- records/copy/exceptions/__init__.py
- SEGithubInstallationTokenInvalidExpiresAt
- record.py
- IntakeRecord
- refresh.py
- VulnerabilityCaseQuery
- country_rule_exceptions.py
- SEInvalidVulnerabilityCaseCreationBodyException
- SEInvalidRequestVoteQueryException
- QualityReport
- responses/request/vote/exceptions/__init__.py
- BudgetStatus
- platform/exceptions/__init__.py
- paging/exceptions/__init__.py
- RequestStatus
- requests/request/request/exceptions/__init__.py
- quality/summary.py
- IntakeReceipt
- BudgetVersion
- RequestCosts
- synthetic_company_exceptions.py
- cost/run.py
- RunCost
- SEBudgetSettingInvalidAmountEur
- VulnerabilityCaseItem
- SEQualityConfigInvalidMinRuns
- run/run.py
- SEDevOpsAgentRunInvalidEndedAt
- IntakeSubmission
- KpiFigure
- RunAdmission
- cost/request.py
- UsageEvent
- choice.py
- vote.py
- RequestVoteReceipt
- SEInvalidRunAdmissionException
- SELoggerConfigurationInvalidRoot
- comment.py
- RequestComment
- BugOrFeatureRequest
- RequestOfferChoice
- RequestVote
- requests/request/intake/exceptions/__init__.py
- SECommentPostingInvalidText
- SEVoteBallotInvalidRequestId
- TicketDraft
- UserTicketItem
- BudgetNoticePage
- StandInRequest
- StandInRoute
- VulnerabilityCaseFixBody
- SEVulnerabilityCaseFixInvalidChangedBy
- github_event.py
- RequestFilter
- responses/spend/cost/exceptions/__init__.py
- KindCost
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- UserFeature
- UserTicket
- triage.py
- TriageCreation
- StandInAnswer
- stand_in/exceptions/__init__.py
- records/request/triage/exceptions/__init__.py
- SEOfferChoosingInvalidChoice
- requests/request/vote/exceptions/__init__.py
- SEInvalidStandInAnswerException
- ConfigSection
- DevOpsAgentWrite
- ActorRole
- OfferChoice
- TriageTimeLeft
- SEBudgetCheckInvalidWithinBudget
- VoteCasting
- .validate_recently_changed_first
- settlement_exceptions.py
- .validate_rating
- stand_in/request.py
- receipt.py
- .validate_new_this_month
- SEDevOpsAgentRunInvalidCostUsd
- SETriageAmbiguousResolution
- SEDevOpsAgentRunInvalidFirstCandidatePassed

## God Nodes (most connected - your core abstractions)
1. `SEInvalidModelException` - 73 edges
2. `FrozenErpModel` - 65 edges
3. `CompanyId` - 60 edges
4. `RecordId` - 49 edges
5. `DevOpsAgentRun` - 32 edges
6. `SEInvalidVulnerabilityCaseException` - 30 edges
7. `SEInvalidDevOpsAgentRunException` - 27 edges
8. `AuditEntry` - 26 edges
9. `PaidCall` - 23 edges
10. `YamlCatalog` - 22 edges

## Surprising Connections (you probably didn't know these)
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/country/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/country/rule_version.py → src/erp_models/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/agent/quality.py
- `DevOpsConfig` --uses--> `CopiesConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/copy/copies.py
- `CountryRulesConfig` --uses--> `SECountryRulesConfigInvalidPacksDir`  [INFERRED]
  src/erp_models/configuration/country_rules.py → src/erp_models/configuration/exceptions/country_rules_config_exceptions.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (289 total, 166 thin omitted)

### Community 0 - "GithubAppConfig"
Cohesion: 0.06
Nodes (17): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+9 more)

### Community 1 - "right.py"
Cohesion: 0.05
Nodes (15): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, DevOpsAgentRight, AgentPermission (+7 more)

### Community 2 - "records/spend/budget/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct (+8 more)

### Community 3 - "company/exceptions/__init__.py"
Cohesion: 0.05
Nodes (17): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs (+9 more)

### Community 4 - "read/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 5 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 6 - "enum"
Cohesion: 0.05
Nodes (14): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome (+6 more)

### Community 7 - "record_id.py"
Cohesion: 0.05
Nodes (15): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey, SECompanyIdInvalidValue, SEInvalidCompanyIdException (+7 more)

### Community 8 - "postgres/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+8 more)

### Community 9 - "usage.py"
Cohesion: 0.06
Nodes (16): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException (+8 more)

### Community 10 - "code.py"
Cohesion: 0.07
Nodes (15): RefusalCatalog, RefusalCode, SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode (+7 more)

### Community 11 - "AssistantTool"
Cohesion: 0.05
Nodes (13): AssistantToolCatalog, ToolEffect, SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod (+5 more)

### Community 12 - "FrozenErpModel"
Cohesion: 0.06
Nodes (14): FrozenErpModel, NoPayload, CountryPack, CountryRule, YamlCatalog, CountryRulesConfig, ErrorCatalog, ErrorCodeEntry (+6 more)

### Community 13 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 14 - "country/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom (+5 more)

### Community 15 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 16 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 17 - "configuration/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): ErpModel, ContextConfig, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader (+6 more)

### Community 18 - "catalogs/request/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+6 more)

### Community 19 - "pydantic"
Cohesion: 0.08
Nodes (5): CompanyId, SyntheticCatalog, SyntheticCompany, SESyntheticUserInvalidId, SyntheticUser

### Community 20 - "context/exceptions/__init__.py"
Cohesion: 0.07
Nodes (13): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, SEInvalidUserContextException (+5 more)

### Community 21 - "issue/exceptions/__init__.py"
Cohesion: 0.06
Nodes (11): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId (+3 more)

### Community 22 - "vulnerability_case/vulnerability_case.py"
Cohesion: 0.07
Nodes (23): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+15 more)

### Community 23 - "erp_models/exceptions/__init__.py"
Cohesion: 0.09
Nodes (20): SEError, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError (+12 more)

### Community 24 - "run/exceptions/__init__.py"
Cohesion: 0.08
Nodes (21): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads, SEDevOpsAgentRunInvalidRepository, SEDevOpsAgentRunInvalidRequest (+13 more)

### Community 26 - "masking/catalog.py"
Cohesion: 0.08
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 27 - "screenshot/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion (+1 more)

### Community 28 - "webhook.py"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 29 - "tool_call.py"
Cohesion: 0.09
Nodes (10): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, SEInvalidMcpToolArgumentsException, SEMcpToolArgumentsInvalidRoot (+2 more)

### Community 30 - "request/item.py"
Cohesion: 0.09
Nodes (15): RequestKind, RequestState, SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind (+7 more)

### Community 31 - "problem/exceptions/__init__.py"
Cohesion: 0.11
Nodes (10): SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode, SEProblemInvalidDetail, SEProblemInvalidInstance, SEProblemInvalidReference, SEProblemInvalidStatus, SEProblemInvalidTitle (+2 more)

### Community 32 - "SEInvalidModelException"
Cohesion: 0.08
Nodes (11): SEException, SEInvalidModelException, OpenApiDocument, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale (+3 more)

### Community 33 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 34 - "paid_call.py"
Cohesion: 0.12
Nodes (10): UserId, SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule (+2 more)

### Community 35 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 36 - "UserTicketDetail"
Cohesion: 0.09
Nodes (9): UserTicketDetail, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState (+1 more)

### Community 37 - "status/query.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 38 - "Money"
Cohesion: 0.09
Nodes (6): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, Settlement

### Community 39 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 40 - "errors/exceptions/__init__.py"
Cohesion: 0.09
Nodes (9): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy (+1 more)

### Community 41 - "RecordId"
Cohesion: 0.10
Nodes (9): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef, RecordId, SEInvalidReservationException, SEReservationInvalidReservationId (+1 more)

### Community 42 - "SEInvalidPublicRequestException"
Cohesion: 0.10
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 43 - "UserTicketLabel"
Cohesion: 0.12
Nodes (11): UserFeatureLabel, UserLabel, UserTicketLabel, SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException (+3 more)

### Community 44 - "synthetic/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+5 more)

### Community 45 - "copy/masked.py"
Cohesion: 0.11
Nodes (12): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+4 more)

### Community 46 - "vulnerability_case/enums.py"
Cohesion: 0.10
Nodes (8): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseCreationBody, VulnerabilityCaseCreation

### Community 47 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException (+4 more)

### Community 48 - "configuration/request/status.py"
Cohesion: 0.13
Nodes (11): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+3 more)

### Community 50 - "copy/summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 51 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 52 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 53 - "SEInvalidGithubRequestEventException"
Cohesion: 0.11
Nodes (11): SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle (+3 more)

### Community 54 - "SEA2aAgentCardInvalidRoot"
Cohesion: 0.11
Nodes (6): A2aAgentCard, SEA2aAgentCardInvalidRoot, SEInvalidA2aAgentCardException, SEInvalidToolInputSchemaException, SEToolInputSchemaInvalidRoot, ToolInputSchema

### Community 55 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 57 - "devops.py"
Cohesion: 0.14
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 58 - "ListPage"
Cohesion: 0.14
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 59 - "PageFilter"
Cohesion: 0.14
Nodes (8): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, PageFilter, IssueFilter

### Community 61 - "records/request/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 62 - "SEInvalidTriageException"
Cohesion: 0.11
Nodes (12): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity, SETriageInvalidStage (+4 more)

### Community 63 - "quality/kind.py"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 64 - "ticket/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue (+2 more)

### Community 65 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException, SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt (+2 more)

### Community 66 - "cost/page.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 67 - "StoreConfig"
Cohesion: 0.13
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 68 - "configuration/request/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 71 - "SEInvalidRequestRatingException"
Cohesion: 0.12
Nodes (6): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest, RequestRating

### Community 72 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.16
Nodes (10): SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidChangedBy, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity (+2 more)

### Community 73 - "run_admission.py"
Cohesion: 0.13
Nodes (9): AdmissionDecision, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 76 - "feature/item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 77 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 79 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 80 - "SEDevOpsAgentReadInvalidCustomerRef"
Cohesion: 0.13
Nodes (4): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 82 - "SEInvalidReachException"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 83 - "problem_details_exceptions.py"
Cohesion: 0.14
Nodes (5): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle

### Community 84 - "detail.py"
Cohesion: 0.16
Nodes (7): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem, TriageSummary

### Community 85 - "VulnerabilityCaseChangeBody"
Cohesion: 0.12
Nodes (4): VulnerabilityCaseChangeBody, VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy

### Community 87 - "quality/exceptions/__init__.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 88 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 89 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 90 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.17
Nodes (7): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException

### Community 91 - "body/exceptions/__init__.py"
Cohesion: 0.17
Nodes (7): SEInvalidVulnerabilityCaseChangeBodyException, SEVulnerabilityCaseChangeBodyInvalidExploited, SEVulnerabilityCaseChangeBodyInvalidSeverity, SEInvalidVulnerabilityCaseFixBodyException, SEVulnerabilityCaseFixBodyInvalidFailingTest, SEVulnerabilityCaseFixBodyInvalidRelease, SEVulnerabilityCaseFixBodyInvalidReleasedAt

### Community 92 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 93 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 96 - "records/copy/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 97 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 98 - "record.py"
Cohesion: 0.18
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 100 - "refresh.py"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 102 - "country_rule_exceptions.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 103 - "SEInvalidVulnerabilityCaseCreationBodyException"
Cohesion: 0.16
Nodes (4): SEInvalidVulnerabilityCaseCreationBodyException, SEVulnerabilityCaseCreationBodyInvalidAdvisory, SEVulnerabilityCaseCreationBodyInvalidExploited, SEVulnerabilityCaseCreationBodyInvalidSeverity

### Community 104 - "SEInvalidRequestVoteQueryException"
Cohesion: 0.16
Nodes (8): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter

### Community 106 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.18
Nodes (6): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt

### Community 108 - "platform/exceptions/__init__.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 109 - "paging/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 111 - "requests/request/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEInvalidRatingGivingException, SERatingGivingInvalidRating, SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 112 - "quality/summary.py"
Cohesion: 0.20
Nodes (7): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo

### Community 113 - "IntakeReceipt"
Cohesion: 0.15
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 116 - "synthetic_company_exceptions.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 117 - "cost/run.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 119 - "SEBudgetSettingInvalidAmountEur"
Cohesion: 0.17
Nodes (3): SEBudgetSettingInvalidAmountEur, SEInvalidBudgetSettingException, BudgetSetting

### Community 121 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 122 - "run/run.py"
Cohesion: 0.24
Nodes (4): ReadTarget, WorkKind, WriteKind, DevOpsAgentRead

### Community 123 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.13
Nodes (4): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 127 - "cost/request.py"
Cohesion: 0.22
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 132 - "choice.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 133 - "vote.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 135 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 137 - "SELoggerConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidLoggerConfigurationException, SELoggerConfigurationInvalidRoot, LoggerConfiguration

### Community 138 - "comment.py"
Cohesion: 0.24
Nodes (5): SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 143 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 144 - "SECommentPostingInvalidText"
Cohesion: 0.17
Nodes (3): CommentPosting, SECommentPostingInvalidText, SEInvalidCommentPostingException

### Community 145 - "SEVoteBallotInvalidRequestId"
Cohesion: 0.17
Nodes (3): VoteBallot, SEInvalidVoteBallotException, SEVoteBallotInvalidRequestId

### Community 152 - "SEVulnerabilityCaseFixInvalidChangedBy"
Cohesion: 0.20
Nodes (3): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, VulnerabilityCaseFix

### Community 153 - "github_event.py"
Cohesion: 0.26
Nodes (4): GithubEventAction, GithubStateReason, IntakeRoute, SEGithubRequestEventInvalidRequest

### Community 155 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount

### Community 157 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 158 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 161 - "triage.py"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

### Community 164 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 165 - "records/request/triage/exceptions/__init__.py"
Cohesion: 0.36
Nodes (3): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS

### Community 167 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.36
Nodes (3): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest

### Community 168 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 172 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 179 - "settlement_exceptions.py"
Cohesion: 0.38
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

## Knowledge Gaps
- **166 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyId` connect `pydantic` to `company/exceptions/__init__.py`, `choice.py`, `notice/notice.py`, `vote.py`, `record_id.py`, `usage.py`, `comment.py`, `RequestComment`, `BugOrFeatureRequest`, `RequestOfferChoice`, `RequestVote`, `context/exceptions/__init__.py`, `RequestFilter`, `webhook.py`, `tool_call.py`, `request/item.py`, `paid_call.py`, `status/query.py`, `requests/request/vote/exceptions/__init__.py`, `RecordId`, `copy/masked.py`, `VoteCasting`, `copy/summary.py`, `RequestItem`, `PageFilter`, `SEInvalidRequestRatingException`, `MaskedCopy`, `CopyRead`, `RequestVoteQuery`, `refresh.py`, `synthetic_company_exceptions.py`?**
  _High betweenness centrality (0.041) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `CompanyId` (e.g. with `RecordRef` and `UserContext`) actually correct?**
  _`CompanyId` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `GithubAppConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.05701592002961866 - nodes in this community are weakly interconnected._
- **Why does `RecordId` connect `RecordId` to `UsageEvent`, `read/exceptions/__init__.py`, `record_id.py`, `usage.py`, `TicketDraft`, `pydantic`, `DevOpsAgentRun`, `request/item.py`, `status/item.py`, `Money`, `copy/masked.py`, `copy/summary.py`, `entry.py`, `RequestItem`, `AuditEntry`, `MaskedCopy`, `AuditQuery`, `CopyRead`, `audit/query.py`, `refresh.py`, `IntakeReceipt`, `cost/run.py`, `RunCost`, `run/run.py`, `IntakeSubmission`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `UsageEvent`, `paid_call.py`, `Money`, `record_id.py`, `enum`, `RecordId`, `code.py`, `AssistantTool`, `usage.py`, `country/exceptions/__init__.py`, `configuration/exceptions/__init__.py`, `pydantic`, `context/exceptions/__init__.py`, `tool_call.py`, `problem/exceptions/__init__.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `records/spend/budget/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05368382080710848 - nodes in this community are weakly interconnected._