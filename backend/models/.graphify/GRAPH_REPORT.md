# Graph Report - models

## Corpus Check
- 561 files · ~101,992 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4889 nodes · 10363 edges · 313 communities (133 shown, 180 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 290 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- FrozenErpModel
- quality_totals.py
- triage.py
- synthetic/exceptions/__init__.py
- right.py
- budget/notice.py
- read/exceptions/__init__.py
- tool.py
- problem/exceptions/__init__.py
- code.py
- usage.py
- GithubAppConfig
- requests/request/vote/exceptions/__init__.py
- TriageTarget
- IntakeConfig
- postgres/exceptions/__init__.py
- erp_models/exceptions/__init__.py
- DevOpsAgentRun
- run/exceptions/__init__.py
- record_id.py
- issue/exceptions/__init__.py
- tool_call.py
- webhook.py
- Money
- masking/catalog.py
- advisory/exceptions/__init__.py
- paid_call.py
- SEInvalidModelException
- status/item.py
- tool_outcome.py
- SEInvalidVulnerabilityCaseException
- McpServerEntry
- screenshot/exceptions/__init__.py
- status/query.py
- RequestNotice
- public.py
- platform/exceptions/__init__.py
- context/exceptions/__init__.py
- responses/request/request/exceptions/__init__.py
- ticket/exceptions/__init__.py
- notice/notice.py
- version.py
- DatabaseConfig
- ListPage
- copy/read.py
- records/request/status.py
- MaskedCopy
- SEInvalidRunCostException
- copy/summary.py
- codes
- entry.py
- SEA2aAgentCardInvalidRoot
- audit/page.py
- RequestItem
- devops.py
- RecordId
- copy/masked.py
- quality/kind.py
- ticket/item.py
- configuration/exceptions/__init__.py
- PageFilter
- AuditEntry
- SEInvalidRequestStatusException
- requests/github/vulnerability_case/exceptions/__init__.py
- run_admission.py
- body/exceptions/__init__.py
- feature/item.py
- CopiesConfig
- BudgetsConfig
- errors/exceptions/__init__.py
- paging/exceptions/__init__.py
- DevOpsAgentRead
- user/exceptions/__init__.py
- GithubRequestEvent
- VulnerabilityCase
- SEInvalidBugOrFeatureRequestException
- AuditQuery
- SEInvalidGithubRequestEventException
- rights_decision.py
- request/filter.py
- quality/exceptions/__init__.py
- vulnerability_case/item.py
- TriageSummary
- factory_offer.py
- YamlCatalog
- records/github/vulnerability_case/exceptions/__init__.py
- records/request/intake/exceptions/__init__.py
- audit/query.py
- kpi_figure.py
- QualitySummary
- UserTicketDetail
- FactoryOffer
- pack.py
- sanitiser.py
- errors/configuration/__init__.py
- run/run.py
- SEInvalidVulnerabilityCaseFixBodyException
- SEInvalidCompanyProfileException
- SEInvalidCompanySnapshotException
- installation_token.py
- SEInvalidReachException
- SEInvalidIntakeFilingException
- IntakeRecord
- OfferChoice
- detail.py
- QualityReport
- BudgetStatus
- rule_version.py
- requests/request/request/exceptions/__init__.py
- quality/summary.py
- responses/request/vote/exceptions/__init__.py
- RequestCosts
- country_pack_exceptions.py
- platform.py
- SEQualityConfigInvalidMinRuns
- ConfigSection
- .validate_rules
- SEInvalidRefreshRequestException
- VulnerabilityCaseChangeBody
- KpiFigure
- RunAdmission
- ErpModel
- LogTags
- EventEnvelope
- SEInvalidListingCountsException
- choice.py
- RequestVoteReceipt
- responses/spend/budget/exceptions/__init__.py
- SEInvalidRunAdmissionException
- SEInvalidRequestCostsException
- base/exceptions/__init__.py
- SERawConfigurationInvalidRoot
- user_context_exceptions.py
- tags.py
- contract/change.py
- SEDevOpsAgentRunInvalidEndedAt
- comment.py
- records/request/exceptions/__init__.py
- VulnerabilityCaseCreationBody
- requests/request/intake/exceptions/__init__.py
- TicketDraft
- BudgetNoticePage
- RequestCostsPage
- StandInRequest
- StandInRoute
- ErrorCodeEntry
- RequestComment
- RequestOfferChoice
- SEInvalidRequestVoteException
- SEBudgetCheckInvalidWithinBudget
- SEBudgetSettingInvalidAmountEur
- responses/spend/cost/exceptions/__init__.py
- SEInvalidRequestCostsPageException
- KindCost
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- country/exceptions/__init__.py
- catalogs/request/exceptions/__init__.py
- records/request/vote/exceptions/__init__.py
- StandInAnswer
- stand_in/exceptions/__init__.py
- enum
- RequestNoticeCatalog
- CompanySource
- UserFeature
- UserTicket
- github_event.py
- SERatingGivingInvalidRating
- SEHealthStatusInvalidStatus
- SEInvalidStandInAnswerException
- SECountryRulesConfigInvalidPacksDir
- ActorRole
- Severity
- vote.py
- SEVulnerabilityCaseCreationInvalidChangedBy
- ErrorCatalog
- advisory/change.py
- health/status.py
- LoggerConfiguration
- SEIdempotencyKeyInvalidValue
- company/exceptions/__init__.py
- SEGithubRequestEventMissingRelease
- stand_in/request.py
- VulnerabilityCaseFixBody
- CursorPage
- ProblemDetails

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 185 edges
2. `SEInvalidModelException` - 75 edges
3. `CompanyId` - 65 edges
4. `RecordId` - 49 edges
5. `DevOpsAgentRun` - 32 edges
6. `SEInvalidVulnerabilityCaseException` - 30 edges
7. `SEInvalidDevOpsAgentRunException` - 27 edges
8. `AuditEntry` - 24 edges
9. `SEInvalidQualityTotalsException` - 23 edges
10. `PaidCall` - 23 edges

## Surprising Connections (you probably didn't know these)
- `CompanySource` --uses--> `TextGuard`  [INFERRED]
  src/erp_models/records/copy/company/source.py → src/erp_models/base/text_guard.py
- `McpToolArguments` --uses--> `TextGuard`  [INFERRED]
  src/erp_models/schema/requests/assistant/tool_arguments.py → src/erp_models/base/text_guard.py
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/country/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/country/rule_version.py → src/erp_models/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops.py → src/erp_models/configuration/agent/quality.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (313 total, 180 thin omitted)

### Community 0 - "FrozenErpModel"
Cohesion: 0.05
Nodes (29): FrozenErpModel, NoPayload, CountryRulesConfig, RequestContext, UserContext, CompanyId, ListingCounts, ListingQuery (+21 more)

### Community 1 - "quality_totals.py"
Cohesion: 0.06
Nodes (19): SEInvalidQualityTotalsException, SEQualityTotalsInvalidApprovalKnown, SEQualityTotalsInvalidApprovalYes, SEQualityTotalsInvalidCaseCount, SEQualityTotalsInvalidChecksCases, SEQualityTotalsInvalidChecksPassed, SEQualityTotalsInvalidChecksRun, SEQualityTotalsInvalidFirstKnown (+11 more)

### Community 2 - "triage.py"
Cohesion: 0.06
Nodes (17): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+9 more)

### Community 3 - "synthetic/exceptions/__init__.py"
Cohesion: 0.05
Nodes (19): SyntheticCatalog, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable (+11 more)

### Community 4 - "right.py"
Cohesion: 0.05
Nodes (15): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, DevOpsAgentRight, AgentPermission (+7 more)

### Community 5 - "budget/notice.py"
Cohesion: 0.06
Nodes (16): BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct (+8 more)

### Community 6 - "read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+7 more)

### Community 7 - "tool.py"
Cohesion: 0.06
Nodes (13): AssistantToolCatalog, ToolEffect, SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod (+5 more)

### Community 8 - "problem/exceptions/__init__.py"
Cohesion: 0.07
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 9 - "code.py"
Cohesion: 0.07
Nodes (15): RefusalCatalog, RefusalCode, SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode (+7 more)

### Community 10 - "usage.py"
Cohesion: 0.07
Nodes (16): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException, SEUsageEventInvalidActualCost (+8 more)

### Community 11 - "GithubAppConfig"
Cohesion: 0.07
Nodes (14): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+6 more)

### Community 12 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter (+5 more)

### Community 13 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 14 - "IntakeConfig"
Cohesion: 0.07
Nodes (13): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException, SEInvalidRequestStatusConfigException (+5 more)

### Community 15 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+6 more)

### Community 16 - "erp_models/exceptions/__init__.py"
Cohesion: 0.09
Nodes (21): SEError, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigInvalidError, SECountryPackNotFoundError, SECountryRuleNotFoundError (+13 more)

### Community 18 - "run/exceptions/__init__.py"
Cohesion: 0.07
Nodes (23): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads (+15 more)

### Community 19 - "record_id.py"
Cohesion: 0.06
Nodes (11): OpaqueId, IdempotencyKey, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, SEInvalidRequestIdException, SERequestIdInvalidValue (+3 more)

### Community 20 - "issue/exceptions/__init__.py"
Cohesion: 0.06
Nodes (10): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId (+2 more)

### Community 21 - "tool_call.py"
Cohesion: 0.08
Nodes (10): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, SEInvalidMcpToolArgumentsException, SEMcpToolArgumentsInvalidRoot (+2 more)

### Community 22 - "webhook.py"
Cohesion: 0.09
Nodes (11): RequestStatus, WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease (+3 more)

### Community 23 - "Money"
Cohesion: 0.08
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 24 - "masking/catalog.py"
Cohesion: 0.08
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 25 - "advisory/exceptions/__init__.py"
Cohesion: 0.07
Nodes (8): SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException

### Community 26 - "paid_call.py"
Cohesion: 0.11
Nodes (10): UserId, SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule (+2 more)

### Community 27 - "SEInvalidModelException"
Cohesion: 0.08
Nodes (11): SEException, SEInvalidModelException, OpenApiDocument, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale (+3 more)

### Community 28 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 29 - "tool_outcome.py"
Cohesion: 0.10
Nodes (8): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome

### Community 30 - "SEInvalidVulnerabilityCaseException"
Cohesion: 0.08
Nodes (18): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy, SEVulnerabilityCaseInvalidClosedAt, SEVulnerabilityCaseInvalidConfirmedAt, SEVulnerabilityCaseInvalidDisclosedAt, SEVulnerabilityCaseInvalidEarlyWarningSentAt (+10 more)

### Community 31 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 32 - "screenshot/exceptions/__init__.py"
Cohesion: 0.09
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 33 - "status/query.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 34 - "RequestNotice"
Cohesion: 0.10
Nodes (3): NoticeChannel, NoticeKind, RequestNotice

### Community 35 - "public.py"
Cohesion: 0.10
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 36 - "platform/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SEDatabaseConfigInvalidConnectTimeoutS, SEDatabaseConfigInvalidHost, SEDatabaseConfigInvalidLoaderUser, SEDatabaseConfigInvalidName, SEDatabaseConfigInvalidOwnerPasswordKey, SEDatabaseConfigInvalidOwnerUser, SEDatabaseConfigInvalidPoolSize, SEDatabaseConfigInvalidPoolTimeoutS (+6 more)

### Community 37 - "context/exceptions/__init__.py"
Cohesion: 0.10
Nodes (8): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RecordRef

### Community 38 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.13
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 39 - "ticket/exceptions/__init__.py"
Cohesion: 0.12
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 40 - "notice/notice.py"
Cohesion: 0.15
Nodes (13): SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason (+5 more)

### Community 41 - "version.py"
Cohesion: 0.11
Nodes (6): SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt, SEBudgetVersionInvalidSetBy, SEInvalidBudgetVersionException, BudgetVersion

### Community 43 - "ListPage"
Cohesion: 0.13
Nodes (7): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage, RequestVotePage

### Community 44 - "copy/read.py"
Cohesion: 0.11
Nodes (10): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+2 more)

### Community 45 - "records/request/status.py"
Cohesion: 0.10
Nodes (7): RequestKind, RequestState, BugOrFeatureRequest, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 47 - "SEInvalidRunCostException"
Cohesion: 0.12
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 48 - "copy/summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 49 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 50 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 51 - "SEA2aAgentCardInvalidRoot"
Cohesion: 0.11
Nodes (6): A2aAgentCard, SEA2aAgentCardInvalidRoot, SEInvalidA2aAgentCardException, SEInvalidToolInputSchemaException, SEToolInputSchemaInvalidRoot, ToolInputSchema

### Community 52 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 54 - "devops.py"
Cohesion: 0.14
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidDatabase, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 55 - "RecordId"
Cohesion: 0.10
Nodes (9): RecordId, CopyRead, MaskRegion, MaskedScreenshot, SEInvalidReservationException, SEReservationInvalidReservationId, Reservation, ReadRequest (+1 more)

### Community 56 - "copy/masked.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 57 - "quality/kind.py"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 58 - "ticket/item.py"
Cohesion: 0.13
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 59 - "configuration/exceptions/__init__.py"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 60 - "PageFilter"
Cohesion: 0.14
Nodes (8): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, PageFilter, IssueFilter

### Community 62 - "SEInvalidRequestStatusException"
Cohesion: 0.12
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 63 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.16
Nodes (10): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity (+2 more)

### Community 64 - "run_admission.py"
Cohesion: 0.13
Nodes (9): AdmissionDecision, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 65 - "body/exceptions/__init__.py"
Cohesion: 0.14
Nodes (9): SEInvalidVulnerabilityCaseChangeBodyException, SEVulnerabilityCaseChangeBodyInvalidExploited, SEVulnerabilityCaseChangeBodyInvalidSeverity, SEInvalidVulnerabilityCaseCreationBodyException, SEVulnerabilityCaseCreationBodyInvalidAdvisory, SEVulnerabilityCaseCreationBodyInvalidExploited, SEVulnerabilityCaseCreationBodyInvalidSeverity, SEInvalidVulnerabilityCaseChangeException (+1 more)

### Community 66 - "feature/item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 67 - "CopiesConfig"
Cohesion: 0.17
Nodes (5): CopiesConfig, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SEInvalidCopiesConfigException

### Community 68 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 69 - "errors/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy (+1 more)

### Community 70 - "paging/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, SEInvalidListingQueryException, SEListingQueryInvalidCompany, SEListingQueryInvalidFilters, SEListingQueryInvalidLimit, SEListingQueryInvalidOffset (+1 more)

### Community 71 - "DevOpsAgentRead"
Cohesion: 0.13
Nodes (5): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException, DevOpsAgentRead

### Community 72 - "user/exceptions/__init__.py"
Cohesion: 0.17
Nodes (8): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 74 - "VulnerabilityCase"
Cohesion: 0.16
Nodes (9): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCase, VulnerabilityCaseQuery (+1 more)

### Community 75 - "SEInvalidBugOrFeatureRequestException"
Cohesion: 0.13
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 77 - "SEInvalidGithubRequestEventException"
Cohesion: 0.13
Nodes (10): SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason (+2 more)

### Community 78 - "rights_decision.py"
Cohesion: 0.16
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 79 - "request/filter.py"
Cohesion: 0.14
Nodes (5): SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState, RequestFilter

### Community 80 - "quality/exceptions/__init__.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 81 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 82 - "TriageSummary"
Cohesion: 0.14
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 83 - "factory_offer.py"
Cohesion: 0.17
Nodes (8): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException

### Community 84 - "YamlCatalog"
Cohesion: 0.14
Nodes (5): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog, YamlCatalog

### Community 85 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 87 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 88 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 89 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 93 - "pack.py"
Cohesion: 0.14
Nodes (3): SECountryPackInvalidCountry, CountryPack, CountryRule

### Community 94 - "sanitiser.py"
Cohesion: 0.18
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 95 - "errors/configuration/__init__.py"
Cohesion: 0.18
Nodes (7): SEAppConfigError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 96 - "run/run.py"
Cohesion: 0.17
Nodes (4): ReadTarget, WorkKind, WriteKind, DevOpsAgentWrite

### Community 97 - "SEInvalidVulnerabilityCaseFixBodyException"
Cohesion: 0.15
Nodes (4): SEInvalidVulnerabilityCaseFixBodyException, SEVulnerabilityCaseFixBodyInvalidFailingTest, SEVulnerabilityCaseFixBodyInvalidRelease, SEVulnerabilityCaseFixBodyInvalidReleasedAt

### Community 98 - "SEInvalidCompanyProfileException"
Cohesion: 0.16
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 99 - "SEInvalidCompanySnapshotException"
Cohesion: 0.16
Nodes (8): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException

### Community 100 - "installation_token.py"
Cohesion: 0.18
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 101 - "SEInvalidReachException"
Cohesion: 0.16
Nodes (4): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes

### Community 102 - "SEInvalidIntakeFilingException"
Cohesion: 0.16
Nodes (4): SEIntakeFilingInvalidFeature, SEIntakeFilingInvalidReporters, SEIntakeFilingInvalidTicket, SEInvalidIntakeFilingException

### Community 104 - "OfferChoice"
Cohesion: 0.14
Nodes (4): OfferChoice, SEInvalidOfferChoosingException, SEOfferChoosingInvalidChoice, OfferChoosing

### Community 105 - "detail.py"
Cohesion: 0.19
Nodes (6): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem

### Community 108 - "rule_version.py"
Cohesion: 0.21
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 109 - "requests/request/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SECommentPostingInvalidText, SEInvalidCommentPostingException, SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 110 - "quality/summary.py"
Cohesion: 0.20
Nodes (7): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo

### Community 111 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt

### Community 113 - "country_pack_exceptions.py"
Cohesion: 0.19
Nodes (6): SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 114 - "platform.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 117 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 118 - "ConfigSection"
Cohesion: 0.15
Nodes (3): SEConfigSectionInvalidKey, SEInvalidConfigSectionException, ConfigSection

### Community 120 - ".validate_rules"
Cohesion: 0.13
Nodes (5): SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseStateMismatch

### Community 121 - "SEInvalidRefreshRequestException"
Cohesion: 0.20
Nodes (3): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId

### Community 128 - "SEInvalidListingCountsException"
Cohesion: 0.19
Nodes (3): SEInvalidListingCountsException, SEListingCountsInvalidFacets, SEListingCountsInvalidTotal

### Community 130 - "choice.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 134 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException

### Community 135 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 136 - "SEInvalidRequestCostsException"
Cohesion: 0.20
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 137 - "base/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, SEInvalidTextGuardException, SETextGuardNulCharacter

### Community 138 - "SERawConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidRawConfigurationException, SERawConfigurationInvalidRoot, RawConfiguration

### Community 139 - "user_context_exceptions.py"
Cohesion: 0.21
Nodes (3): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId

### Community 140 - "tags.py"
Cohesion: 0.33
Nodes (5): SEInvalidLogTagsException, SELogTagsInvalidCompany, SELogTagsInvalidEndpoint, SELogTagsInvalidFeature, SELogTagsInvalidRequest

### Community 141 - "contract/change.py"
Cohesion: 0.21
Nodes (3): ContractChange, ContractChangeKind, ContractReport

### Community 142 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 143 - "comment.py"
Cohesion: 0.24
Nodes (5): SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 144 - "records/request/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 146 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.27
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 157 - "SEInvalidRequestVoteException"
Cohesion: 0.23
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 158 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 161 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount

### Community 162 - "SEInvalidRequestCostsPageException"
Cohesion: 0.23
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 164 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 165 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 166 - "country/exceptions/__init__.py"
Cohesion: 0.36
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 167 - "catalogs/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable

### Community 168 - "records/request/vote/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEInvalidRequestVoteTallyException, SERequestVoteTallyInvalidRequest, SERequestVoteTallyInvalidVoted, SERequestVoteTallyInvalidVotes

### Community 170 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 171 - "enum"
Cohesion: 0.29
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 179 - "github_event.py"
Cohesion: 0.33
Nodes (3): GithubEventAction, GithubStateReason, IntakeRoute

### Community 182 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 185 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 186 - "Severity"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

## Knowledge Gaps
- **180 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `quality_totals.py`, `choice.py`, `triage.py`, `right.py`, `budget/notice.py`, `read/exceptions/__init__.py`, `tool.py`, `problem/exceptions/__init__.py`, `code.py`, `usage.py`, `tags.py`, `contract/change.py`, `comment.py`, `DevOpsAgentRun`, `VulnerabilityCaseCreationBody`, `record_id.py`, `issue/exceptions/__init__.py`, `tool_call.py`, `webhook.py`, `Money`, `ErrorCodeEntry`, `paid_call.py`, `RequestComment`, `RequestOfferChoice`, `tool_outcome.py`, `SEBudgetCheckInvalidWithinBudget`, `screenshot/exceptions/__init__.py`, `status/query.py`, `RequestNotice`, `context/exceptions/__init__.py`, `country/exceptions/__init__.py`, `notice/notice.py`, `copy/read.py`, `records/request/status.py`, `MaskedCopy`, `entry.py`, `github_event.py`, `RecordId`, `copy/masked.py`, `vote.py`, `AuditEntry`, `advisory/change.py`, `requests/github/vulnerability_case/exceptions/__init__.py`, `health/status.py`, `errors/exceptions/__init__.py`, `DevOpsAgentRead`, `GithubRequestEvent`, `VulnerabilityCase`, `CursorPage`, `VulnerabilityCaseFixBody`, `AuditQuery`, `rights_decision.py`, `YamlCatalog`, `records/github/vulnerability_case/exceptions/__init__.py`, `ProblemDetails`, `records/request/intake/exceptions/__init__.py`, `audit/query.py`, `pack.py`, `run/run.py`, `installation_token.py`, `IntakeRecord`, `OfferChoice`, `rule_version.py`, `VulnerabilityCaseChangeBody`, `ErpModel`, `LogTags`, `EventEnvelope`?**
  _High betweenness centrality (0.321) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `CompanyId` (e.g. with `LogTags` and `RecordRef`) actually correct?**
  _`CompanyId` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `FrozenErpModel` be split into smaller, more focused modules?**
  _Cohesion score 0.04622425629290618 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `synthetic/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `code.py`, `SERawConfigurationInvalidRoot`, `user_context_exceptions.py`, `tags.py`, `usage.py`, `erp_models/exceptions/__init__.py`, `tool_call.py`, `Money`, `paid_call.py`, `SEBudgetCheckInvalidWithinBudget`, `platform/exceptions/__init__.py`, `context/exceptions/__init__.py`, `country/exceptions/__init__.py`, `SEA2aAgentCardInvalidRoot`, `SEHealthStatusInvalidStatus`, `RecordId`, `SECountryRulesConfigInvalidPacksDir`, `configuration/exceptions/__init__.py`, `company/exceptions/__init__.py`, `errors/exceptions/__init__.py`, `rights_decision.py`, `rule_version.py`, `country_pack_exceptions.py`, `platform.py`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **Should `quality_totals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.057911392405063294 - nodes in this community are weakly interconnected._
- **Why does `CompanyId` connect `FrozenErpModel` to `choice.py`, `synthetic/exceptions/__init__.py`, `usage.py`, `user_context_exceptions.py`, `tags.py`, `comment.py`, `record_id.py`, `tool_call.py`, `webhook.py`, `paid_call.py`, `RequestComment`, `RequestOfferChoice`, `status/query.py`, `RequestNotice`, `context/exceptions/__init__.py`, `responses/request/request/exceptions/__init__.py`, `notice/notice.py`, `copy/read.py`, `records/request/status.py`, `MaskedCopy`, `copy/summary.py`, `RequestItem`, `RecordId`, `copy/masked.py`, `vote.py`, `request/filter.py`, `LogTags`, `EventEnvelope`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `triage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05664568678267309 - nodes in this community are weakly interconnected._