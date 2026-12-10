# Graph Report - models

## Corpus Check
- 549 files · ~99,724 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4830 nodes · 9986 edges · 297 communities (132 shown, 165 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 288 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- GithubAppConfig
- right.py
- records/spend/budget/exceptions/__init__.py
- company/exceptions/__init__.py
- read/exceptions/__init__.py
- pydantic
- FrozenErpModel
- notice/notice.py
- problem/exceptions/__init__.py
- synthetic/exceptions/__init__.py
- OpaqueId
- configuration/exceptions/__init__.py
- AssistantTool
- context/exceptions/__init__.py
- evaluation_case.py
- TriageTarget
- advisory/exceptions/__init__.py
- postgres/exceptions/__init__.py
- issue/exceptions/__init__.py
- vulnerability_case/vulnerability_case.py
- DevOpsAgentRun
- webhook.py
- errors/exceptions/__init__.py
- usage.py
- run/run.py
- tool_call.py
- status/item.py
- screenshot/exceptions/__init__.py
- RecordId
- tool_outcome.py
- McpServerEntry
- paid_call.py
- status/query.py
- UserTicketLabel
- enum
- CopiesConfig
- erp_models/exceptions/__init__.py
- SEInvalidPublicRequestException
- paging/exceptions/__init__.py
- vulnerability_case/enums.py
- SEInvalidRequestItemException
- rule_version.py
- RefusalCode
- triage.py
- version.py
- ListPage
- configuration/request/status.py
- Triage
- codes
- entry.py
- choice.py
- SEA2aAgentCardInvalidRoot
- audit/page.py
- devops.py
- platform/exceptions/__init__.py
- copy/read.py
- records/copy/exceptions/__init__.py
- AuditEntry
- UserFeatureItem
- requests/github/vulnerability_case/exceptions/__init__.py
- quality/kind.py
- ticket/item.py
- cost/page.py
- configuration/request/exceptions/__init__.py
- RequestStatusConfig
- VulnerabilityCase
- RequestComment
- SEInvalidRequestRatingException
- SEInvalidRequestStatusException
- run_admission.py
- GithubRequestEvent
- masking/catalog.py
- BudgetsConfig
- body/exceptions/__init__.py
- SEInvalidRequestVoteException
- AuditQuery
- SEInvalidModelException
- user/exceptions/__init__.py
- triage_summary.py
- yaml_catalog.py
- request/notice.py
- platform.py
- errors/configuration/__init__.py
- money.py
- CopyRead
- VulnerabilityCaseChangeBody
- RequestVoteQuery
- quality/exceptions/__init__.py
- vulnerability_case/item.py
- responses/request/vote/exceptions/__init__.py
- YamlCatalog
- catalogs/request/exceptions/__init__.py
- run/exceptions/__init__.py
- records/github/vulnerability_case/exceptions/__init__.py
- audit/query.py
- SEInvalidGithubRequestEventException
- kpi_figure.py
- QualitySummary
- ticket/exceptions/__init__.py
- UserTicketDetail
- FactoryOffer
- code.py
- SEGithubInstallationTokenInvalidExpiresAt
- records/request/intake/exceptions/__init__.py
- IntakeRecord
- VulnerabilityCaseFixBody
- VulnerabilityCaseQuery
- responses/request/request/exceptions/__init__.py
- CountryRule
- time_left.py
- SEInvalidRequestVoteQueryException
- QualityReport
- health/status.py
- BudgetStatus
- settlement.py
- country/exceptions/__init__.py
- RequestStatus
- VulnerabilityCaseCreationBody
- quality/summary.py
- RequestCosts
- cost/run.py
- RunCost
- requests/request/vote/exceptions/__init__.py
- SEBudgetSettingInvalidAmountEur
- VulnerabilityCaseItem
- SEQualityConfigInvalidMinRuns
- SEError
- SEInvalidRefreshRequestException
- SEInvalidVulnerabilityCaseFixBodyException
- KpiFigure
- RunAdmission
- cost/request.py
- SECursorPageInvalidItems
- DevOpsAgentRead
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- feature/item.py
- SEIntakeReceiptInvalidReference
- RequestVoteReceipt
- SEInvalidRunAdmissionException
- SELoggerConfigurationInvalidRoot
- SEOpenApiDocumentInvalidRoot
- SEDevOpsAgentRunInvalidEndedAt
- requests/request/intake/exceptions/__init__.py
- responses/spend/budget/exceptions/__init__.py
- BudgetNoticePage
- StandInRequest
- StandInRoute
- records/request/exceptions/__init__.py
- SEInvalidBugOrFeatureRequestException
- SEBudgetCheckInvalidWithinBudget
- requests/request/request/exceptions/__init__.py
- responses/spend/cost/exceptions/__init__.py
- KindCost
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- MaskingRules
- access_errors.py
- UserFeature
- UserTicket
- Reach
- TriageCreation
- StandInAnswer
- stand_in/exceptions/__init__.py
- MaskingCatalog
- refusal_catalog_exceptions.py
- SEOfferChoosingInvalidChoice
- SEInvalidStandInAnswerException
- run/enums.py
- DevOpsAgentWrite
- ActorRole
- OfferChoice
- Severity
- github_event.py
- VoteCasting
- SEInvalidOpaqueIdException
- SEIdempotencyKeyInvalidValue
- SEGithubRequestEventMissingRelease
- .validate_text
- .validate_rating
- .validate_request_id
- stand_in/request.py
- SECommentPostingInvalidText
- SERatingGivingInvalidRating
- SEDevOpsAgentRunInvalidCostUsd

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
- `MaskingCatalog` --uses--> `MaskingRules`  [INFERRED]
  src/erp_models/catalogs/copy/masking/catalog.py → src/erp_models/catalogs/copy/masking/rules.py
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/country/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/country/rule_version.py → src/erp_models/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/agent/quality.py
- `DevOpsConfig` --uses--> `CopiesConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/copy/copies.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (297 total, 165 thin omitted)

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

### Community 5 - "pydantic"
Cohesion: 0.06
Nodes (8): CompanyId, MaskedScreenshot, VoteState, RequestVote, RefreshRequest, IntakeRoute, IntakeSubmission, SyntheticCompany

### Community 6 - "FrozenErpModel"
Cohesion: 0.05
Nodes (14): FrozenErpModel, NoPayload, CountryRulesConfig, EventEnvelope, UsageEvent, Money, ContractChange, ContractChangeKind (+6 more)

### Community 7 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 8 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): ProblemDetails, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction (+8 more)

### Community 9 - "synthetic/exceptions/__init__.py"
Cohesion: 0.06
Nodes (17): SyntheticCatalog, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable (+9 more)

### Community 10 - "OpaqueId"
Cohesion: 0.05
Nodes (13): OpaqueId, RequestContext, UserContext, IdempotencyKey, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRequestIdException, SERequestIdInvalidValue (+5 more)

### Community 11 - "configuration/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): ErpModel, ContextConfig, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader (+6 more)

### Community 12 - "AssistantTool"
Cohesion: 0.06
Nodes (13): AssistantToolCatalog, ToolEffect, SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod (+5 more)

### Community 13 - "context/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+8 more)

### Community 14 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 15 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 16 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 17 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+6 more)

### Community 18 - "issue/exceptions/__init__.py"
Cohesion: 0.06
Nodes (11): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId (+3 more)

### Community 19 - "vulnerability_case/vulnerability_case.py"
Cohesion: 0.07
Nodes (23): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+15 more)

### Community 21 - "webhook.py"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 22 - "errors/exceptions/__init__.py"
Cohesion: 0.09
Nodes (11): ErrorCatalog, ErrorCodeEntry, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference (+3 more)

### Community 23 - "usage.py"
Cohesion: 0.09
Nodes (12): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException, SEUsageEventInvalidActualCost (+4 more)

### Community 24 - "run/run.py"
Cohesion: 0.09
Nodes (19): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads, SEDevOpsAgentRunInvalidRepository (+11 more)

### Community 25 - "tool_call.py"
Cohesion: 0.09
Nodes (9): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, SEInvalidMcpToolArgumentsException, SEMcpToolArgumentsInvalidRoot (+1 more)

### Community 26 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 27 - "screenshot/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion

### Community 28 - "RecordId"
Cohesion: 0.08
Nodes (10): SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId, MaskedCopy, RequestKind, RequestState, BugOrFeatureRequest, Reservation (+2 more)

### Community 29 - "tool_outcome.py"
Cohesion: 0.10
Nodes (8): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome

### Community 30 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 31 - "paid_call.py"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 32 - "status/query.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 33 - "UserTicketLabel"
Cohesion: 0.09
Nodes (9): UserFeatureLabel, UserLabel, UserTicketLabel, TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference (+1 more)

### Community 34 - "enum"
Cohesion: 0.10
Nodes (7): CopyState, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 35 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 36 - "erp_models/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError (+6 more)

### Community 37 - "SEInvalidPublicRequestException"
Cohesion: 0.10
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 38 - "paging/exceptions/__init__.py"
Cohesion: 0.14
Nodes (13): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+5 more)

### Community 39 - "vulnerability_case/enums.py"
Cohesion: 0.10
Nodes (5): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilityNotice

### Community 40 - "SEInvalidRequestItemException"
Cohesion: 0.09
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 41 - "rule_version.py"
Cohesion: 0.12
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 42 - "RefusalCode"
Cohesion: 0.11
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 43 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 44 - "version.py"
Cohesion: 0.11
Nodes (6): SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt, SEBudgetVersionInvalidSetBy, SEInvalidBudgetVersionException, BudgetVersion

### Community 45 - "ListPage"
Cohesion: 0.13
Nodes (7): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage, RequestVotePage

### Community 46 - "configuration/request/status.py"
Cohesion: 0.13
Nodes (11): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+3 more)

### Community 48 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 49 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 50 - "choice.py"
Cohesion: 0.14
Nodes (6): RequestOfferChoice, SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 51 - "SEA2aAgentCardInvalidRoot"
Cohesion: 0.11
Nodes (6): A2aAgentCard, SEA2aAgentCardInvalidRoot, SEInvalidA2aAgentCardException, SEInvalidToolInputSchemaException, SEToolInputSchemaInvalidRoot, ToolInputSchema

### Community 52 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 53 - "devops.py"
Cohesion: 0.14
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 54 - "platform/exceptions/__init__.py"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 55 - "copy/read.py"
Cohesion: 0.13
Nodes (10): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+2 more)

### Community 56 - "records/copy/exceptions/__init__.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 58 - "UserFeatureItem"
Cohesion: 0.12
Nodes (6): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem

### Community 59 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.16
Nodes (10): SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidChangedBy, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity (+2 more)

### Community 60 - "quality/kind.py"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 61 - "ticket/item.py"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 62 - "cost/page.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 63 - "configuration/request/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 66 - "RequestComment"
Cohesion: 0.12
Nodes (6): RequestComment, SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 67 - "SEInvalidRequestRatingException"
Cohesion: 0.12
Nodes (6): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest, RequestRating

### Community 68 - "SEInvalidRequestStatusException"
Cohesion: 0.12
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 69 - "run_admission.py"
Cohesion: 0.13
Nodes (9): AdmissionDecision, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 72 - "masking/catalog.py"
Cohesion: 0.17
Nodes (8): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns

### Community 73 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 74 - "body/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): VulnerabilitySeverity, SEInvalidVulnerabilityCaseChangeBodyException, SEVulnerabilityCaseChangeBodyInvalidExploited, SEVulnerabilityCaseChangeBodyInvalidSeverity, SEInvalidVulnerabilityCaseCreationBodyException, SEVulnerabilityCaseCreationBodyInvalidAdvisory, SEVulnerabilityCaseCreationBodyInvalidExploited, SEVulnerabilityCaseCreationBodyInvalidSeverity

### Community 75 - "SEInvalidRequestVoteException"
Cohesion: 0.15
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 77 - "SEInvalidModelException"
Cohesion: 0.16
Nodes (9): SEInvalidModelException, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException, SEInvalidReservationException (+1 more)

### Community 79 - "user/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 80 - "triage_summary.py"
Cohesion: 0.14
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 81 - "yaml_catalog.py"
Cohesion: 0.16
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 82 - "request/notice.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 83 - "platform.py"
Cohesion: 0.15
Nodes (5): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig, ConfigSection

### Community 84 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 85 - "money.py"
Cohesion: 0.16
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 88 - "VulnerabilityCaseChangeBody"
Cohesion: 0.12
Nodes (4): VulnerabilityCaseChangeBody, VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy

### Community 90 - "quality/exceptions/__init__.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 91 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 92 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.14
Nodes (6): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt

### Community 93 - "YamlCatalog"
Cohesion: 0.14
Nodes (5): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, YamlCatalog

### Community 94 - "catalogs/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 95 - "run/exceptions/__init__.py"
Cohesion: 0.17
Nodes (7): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 96 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 97 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 98 - "SEInvalidGithubRequestEventException"
Cohesion: 0.14
Nodes (9): SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle (+1 more)

### Community 99 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 101 - "ticket/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 104 - "code.py"
Cohesion: 0.23
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 105 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 106 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 110 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (8): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException

### Community 112 - "time_left.py"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 113 - "SEInvalidRequestVoteQueryException"
Cohesion: 0.16
Nodes (8): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter

### Community 115 - "health/status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 117 - "settlement.py"
Cohesion: 0.19
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 118 - "country/exceptions/__init__.py"
Cohesion: 0.21
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 121 - "quality/summary.py"
Cohesion: 0.20
Nodes (7): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo

### Community 123 - "cost/run.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 125 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.20
Nodes (5): SEInvalidVoteBallotException, SEVoteBallotInvalidRequestId, SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest

### Community 126 - "SEBudgetSettingInvalidAmountEur"
Cohesion: 0.17
Nodes (3): SEBudgetSettingInvalidAmountEur, SEInvalidBudgetSettingException, BudgetSetting

### Community 128 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 129 - "SEError"
Cohesion: 0.19
Nodes (5): SEError, SEException, SEOperationNotSupportedError, SESyntheticDataError, SESyntheticSectorUnknownError

### Community 130 - "SEInvalidRefreshRequestException"
Cohesion: 0.20
Nodes (3): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId

### Community 131 - "SEInvalidVulnerabilityCaseFixBodyException"
Cohesion: 0.18
Nodes (6): SEInvalidVulnerabilityCaseFixBodyException, SEVulnerabilityCaseFixBodyInvalidFailingTest, SEVulnerabilityCaseFixBodyInvalidRelease, SEVulnerabilityCaseFixBodyInvalidReleasedAt, SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy

### Community 134 - "cost/request.py"
Cohesion: 0.22
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 136 - "SECursorPageInvalidItems"
Cohesion: 0.19
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 138 - "SEIntakeRecordQueryInvalidRecentlyChangedFirst"
Cohesion: 0.16
Nodes (3): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, IntakeRecordQuery

### Community 139 - "feature/item.py"
Cohesion: 0.29
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 140 - "SEIntakeReceiptInvalidReference"
Cohesion: 0.19
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 142 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 143 - "SELoggerConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidLoggerConfigurationException, SELoggerConfigurationInvalidRoot, LoggerConfiguration

### Community 144 - "SEOpenApiDocumentInvalidRoot"
Cohesion: 0.21
Nodes (3): OpenApiDocument, SEInvalidOpenApiDocumentException, SEOpenApiDocumentInvalidRoot

### Community 145 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 146 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 147 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException

### Community 151 - "records/request/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes

### Community 152 - "SEInvalidBugOrFeatureRequestException"
Cohesion: 0.23
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 153 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 155 - "requests/request/request/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 156 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount

### Community 158 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 159 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 161 - "access_errors.py"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 167 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 169 - "refusal_catalog_exceptions.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 172 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 174 - "run/enums.py"
Cohesion: 0.33
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 176 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 178 - "Severity"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

### Community 179 - "github_event.py"
Cohesion: 0.28
Nodes (3): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidMilestone

## Knowledge Gaps
- **165 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `CompanyId` connect `pydantic` to `company/exceptions/__init__.py`, `FrozenErpModel`, `notice/notice.py`, `synthetic/exceptions/__init__.py`, `OpaqueId`, `context/exceptions/__init__.py`, `webhook.py`, `usage.py`, `tool_call.py`, `RecordId`, `paid_call.py`, `status/query.py`, `enum`, `paging/exceptions/__init__.py`, `choice.py`, `VoteCasting`, `copy/read.py`, `records/copy/exceptions/__init__.py`, `RequestComment`, `SEInvalidRequestRatingException`, `CopyRead`, `RequestVoteQuery`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 26 inferred relationships involving `CompanyId` (e.g. with `RecordRef` and `UserContext`) actually correct?**
  _`CompanyId` has 26 INFERRED edges - model-reasoned connections that need verification._
- **Should `GithubAppConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.05701592002961866 - nodes in this community are weakly interconnected._
- **Why does `RecordId` connect `RecordId` to `read/exceptions/__init__.py`, `pydantic`, `FrozenErpModel`, `DevOpsAgentRead`, `OpaqueId`, `context/exceptions/__init__.py`, `DevOpsAgentRun`, `usage.py`, `run/run.py`, `status/item.py`, `UserTicketLabel`, `enum`, `entry.py`, `copy/read.py`, `records/copy/exceptions/__init__.py`, `AuditEntry`, `AuditQuery`, `CopyRead`, `audit/query.py`, `settlement.py`, `cost/run.py`, `RunCost`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `pydantic`, `problem/exceptions/__init__.py`, `OpaqueId`, `configuration/exceptions/__init__.py`, `AssistantTool`, `context/exceptions/__init__.py`, `errors/exceptions/__init__.py`, `usage.py`, `SEBudgetCheckInvalidWithinBudget`, `tool_call.py`, `RecordId`, `tool_outcome.py`, `paid_call.py`, `rule_version.py`, `RefusalCode`, `yaml_catalog.py`, `money.py`, `YamlCatalog`, `code.py`, `CountryRule`, `health/status.py`, `settlement.py`, `country/exceptions/__init__.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Should `records/spend/budget/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05368382080710848 - nodes in this community are weakly interconnected._