# Graph Report - models

## Corpus Check
- 563 files · ~102,363 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4907 nodes · 10398 edges · 296 communities (132 shown, 164 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 291 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- FrozenErpModel
- quality_totals.py
- usage.py
- budget/notice.py
- synthetic/exceptions/__init__.py
- right.py
- records/github/vulnerability_case/exceptions/__init__.py
- read/exceptions/__init__.py
- problem/exceptions/__init__.py
- notice/notice.py
- requests/request/vote/exceptions/__init__.py
- TriageTarget
- postgres/exceptions/__init__.py
- GithubAppConfig
- platform/exceptions/__init__.py
- IntakeConfig
- erp_models/exceptions/__init__.py
- requests/request/request/exceptions/__init__.py
- Money
- catalogs/request/exceptions/__init__.py
- code.py
- DevOpsAgentRun
- run/exceptions/__init__.py
- OpaqueId
- quality/exceptions/__init__.py
- advisory/exceptions/__init__.py
- body/exceptions/__init__.py
- masking/catalog.py
- issue/exceptions/__init__.py
- records/request/vote/exceptions/__init__.py
- contract/exceptions/__init__.py
- requests/github/vulnerability_case/exceptions/__init__.py
- status/item.py
- tool_outcome.py
- McpServerEntry
- responses/request/vote/exceptions/__init__.py
- paid_call.py
- YamlCatalog
- errors/exceptions/__init__.py
- screenshot/exceptions/__init__.py
- SEInvalidRequestWebhookException
- KpiFigure
- quality/summary.py
- vulnerability_case/item.py
- public.py
- context/exceptions/__init__.py
- copy/summary.py
- status/query.py
- request/item.py
- records/request/status.py
- configuration/exceptions/__init__.py
- devops.py
- triage.py
- body/change.py
- vulnerability_case/vulnerability_case.py
- version.py
- codes
- entry.py
- Triage
- requests/assistant/exceptions/__init__.py
- SEA2aAgentCardInvalidRoot
- audit/page.py
- RequestItem
- ListPage
- notice_page.py
- platform.py
- ids/exceptions/__init__.py
- records/copy/exceptions/__init__.py
- AuditEntry
- SEInvalidRequestStatusException
- requests/request/intake/exceptions/__init__.py
- ticket/exceptions/__init__.py
- CopiesConfig
- copy/read.py
- detail.py
- BudgetsConfig
- paging/exceptions/__init__.py
- DevOpsAgentRead
- SEInvalidRequestOfferChoiceException
- cost/kind.py
- page_filter_exceptions.py
- user/exceptions/__init__.py
- SEInvalidRequestCommentException
- SEInvalidRequestRatingException
- SEInvalidBugOrFeatureRequestException
- AuditQuery
- rights_decision.py
- errors/configuration/__init__.py
- TriageSummary
- RunAdmission
- audit/query.py
- QualityReport
- UserTicketDetail
- responses/request/request/exceptions/__init__.py
- FactoryOffer
- run/run.py
- ErpModel
- DatabaseChoice
- SEInvalidCompanyProfileException
- SEInvalidCompanySnapshotException
- installation_token.py
- SEInvalidIntakeRecordException
- VulnerabilityCaseFixBody
- SEInvalidUserTicketDetailException
- BudgetStatus
- PageFilter
- responses/spend/budget/exceptions/__init__.py
- RequestCosts
- cost/run.py
- SEMcpToolArgumentsInvalidRoot
- tool.py
- SEQualityConfigInvalidMinRuns
- SEInvalidModelException
- RunCost
- SEInvalidRefreshRequestException
- cost/request.py
- country_pack_exceptions.py
- LogTags
- SEInvalidListingCountsException
- SEInvalidTriageTimeLeftException
- feature/item.py
- SEIntakeReceiptInvalidReference
- SEInvalidRunAdmissionException
- responses/spend/cost/exceptions/__init__.py
- base/exceptions/__init__.py
- SERawConfigurationInvalidRoot
- SEOpenApiDocumentInvalidRoot
- issue/filter.py
- SEDevOpsAgentRunInvalidEndedAt
- UserFeatureItem
- TicketDraft
- UserTicketItem
- health/status.py
- RequestCostsPage
- StandInRequest
- StandInRoute
- country_rule_exceptions.py
- country/exceptions/__init__.py
- SEInvalidLogTagsException
- record.py
- SEBudgetCheckInvalidWithinBudget
- SEInvalidIntakeSubmissionException
- SEBudgetSettingInvalidAmountEur
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- enum
- tool/exceptions/__init__.py
- records/request/exceptions/__init__.py
- records/request/intake/exceptions/__init__.py
- SEReservationInvalidReservationId
- StandInAnswer
- stand_in/exceptions/__init__.py
- CompanySource
- UserFeature
- triage_summary.py
- SEInvalidStandInAnswerException
- SECountryRulesConfigInvalidPacksDir
- ActorRole
- vote.py
- advisory/change.py
- SEYamlCatalogUnreadable
- SEIdempotencyKeyInvalidValue
- company/exceptions/__init__.py
- stand_in/request.py
- SEOpenApiDocumentError
- SECopyReadRefusalWithoutReason
- SEGithubRequestEventMissingRelease
- CursorPage
- RequestStatusQuery
- RequestVoteQuery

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
- `AssistantTool` --uses--> `ToolEffect`  [INFERRED]
  src/erp_models/catalogs/assistant/tool/tool.py → src/erp_models/catalogs/assistant/tool/enums.py
- `MaskingCatalog` --uses--> `MaskingRules`  [INFERRED]
  src/erp_models/catalogs/copy/masking/catalog.py → src/erp_models/catalogs/copy/masking/rules.py
- `RuleVersion` --uses--> `SERuleVersionEndsBeforeStart`  [INFERRED]
  src/erp_models/catalogs/country/rule_version.py → src/erp_models/catalogs/country/exceptions/rule_version_exceptions.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (296 total, 164 thin omitted)

### Community 0 - "FrozenErpModel"
Cohesion: 0.05
Nodes (35): FrozenErpModel, NoPayload, CountryRulesConfig, CompanyId, RecordId, ListingCounts, ListingQuery, CompanyProfile (+27 more)

### Community 1 - "quality_totals.py"
Cohesion: 0.06
Nodes (19): SEInvalidQualityTotalsException, SEQualityTotalsInvalidApprovalKnown, SEQualityTotalsInvalidApprovalYes, SEQualityTotalsInvalidCaseCount, SEQualityTotalsInvalidChecksCases, SEQualityTotalsInvalidChecksPassed, SEQualityTotalsInvalidChecksRun, SEQualityTotalsInvalidFirstKnown (+11 more)

### Community 2 - "usage.py"
Cohesion: 0.05
Nodes (17): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException (+9 more)

### Community 3 - "budget/notice.py"
Cohesion: 0.05
Nodes (16): BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct (+8 more)

### Community 4 - "synthetic/exceptions/__init__.py"
Cohesion: 0.05
Nodes (19): SyntheticCatalog, SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable (+11 more)

### Community 5 - "right.py"
Cohesion: 0.05
Nodes (15): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, DevOpsAgentRight, AgentPermission (+7 more)

### Community 6 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.06
Nodes (31): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+23 more)

### Community 7 - "read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+7 more)

### Community 8 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): ProblemDetails, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction (+8 more)

### Community 9 - "notice/notice.py"
Cohesion: 0.06
Nodes (15): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+7 more)

### Community 10 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter (+5 more)

### Community 11 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 12 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+6 more)

### Community 13 - "GithubAppConfig"
Cohesion: 0.07
Nodes (13): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+5 more)

### Community 14 - "platform/exceptions/__init__.py"
Cohesion: 0.08
Nodes (13): DatabaseConfig, SEDatabaseConfigInvalidConnectTimeoutS, SEDatabaseConfigInvalidHost, SEDatabaseConfigInvalidLoaderUser, SEDatabaseConfigInvalidName, SEDatabaseConfigInvalidOwnerPasswordKey, SEDatabaseConfigInvalidOwnerUser, SEDatabaseConfigInvalidPoolSize (+5 more)

### Community 15 - "IntakeConfig"
Cohesion: 0.07
Nodes (13): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException, SEInvalidRequestStatusConfigException (+5 more)

### Community 16 - "erp_models/exceptions/__init__.py"
Cohesion: 0.08
Nodes (21): PolicyEffect, RefusalReason, SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError (+13 more)

### Community 17 - "requests/request/request/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): OfferChoice, SECommentPostingInvalidText, SEInvalidCommentPostingException, SEInvalidOfferChoosingException, SEOfferChoosingInvalidChoice, SEInvalidRatingGivingException, SERatingGivingInvalidRating, SEInvalidTriageCreationException (+4 more)

### Community 18 - "Money"
Cohesion: 0.06
Nodes (12): CountryPack, CountryRule, RuleVersion, SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money (+4 more)

### Community 19 - "catalogs/request/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+5 more)

### Community 20 - "code.py"
Cohesion: 0.08
Nodes (13): RefusalCatalog, RefusalCode, SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode (+5 more)

### Community 22 - "run/exceptions/__init__.py"
Cohesion: 0.07
Nodes (23): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads (+15 more)

### Community 23 - "OpaqueId"
Cohesion: 0.06
Nodes (7): OpaqueId, RequestContext, UserContext, IdempotencyKey, RequestId, UserId, SyntheticUser

### Community 24 - "quality/exceptions/__init__.py"
Cohesion: 0.08
Nodes (13): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage (+5 more)

### Community 25 - "advisory/exceptions/__init__.py"
Cohesion: 0.07
Nodes (9): GithubAdvisory, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl (+1 more)

### Community 26 - "body/exceptions/__init__.py"
Cohesion: 0.08
Nodes (12): VulnerabilityCaseCreationBody, SEInvalidVulnerabilityCaseCreationBodyException, SEVulnerabilityCaseCreationBodyInvalidAdvisory, SEVulnerabilityCaseCreationBodyInvalidExploited, SEVulnerabilityCaseCreationBodyInvalidSeverity, SEInvalidVulnerabilityCaseFixBodyException, SEVulnerabilityCaseFixBodyInvalidFailingTest, SEVulnerabilityCaseFixBodyInvalidRelease (+4 more)

### Community 27 - "masking/catalog.py"
Cohesion: 0.08
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 28 - "issue/exceptions/__init__.py"
Cohesion: 0.07
Nodes (8): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException

### Community 29 - "records/request/vote/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt, SEInvalidRequestVoteTallyException, SERequestVoteTallyInvalidRequest, SERequestVoteTallyInvalidVoted (+1 more)

### Community 30 - "contract/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): ContractChange, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException (+1 more)

### Community 31 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.09
Nodes (10): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor, SEVulnerabilityCaseQueryInvalidExploited, SEVulnerabilityCaseQueryInvalidLimit, SEVulnerabilityCaseQueryInvalidSeverity (+2 more)

### Community 32 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 33 - "tool_outcome.py"
Cohesion: 0.10
Nodes (8): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome

### Community 34 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 35 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.08
Nodes (8): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt, RequestVotePage, RequestVoteReceipt

### Community 36 - "paid_call.py"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 37 - "YamlCatalog"
Cohesion: 0.08
Nodes (7): AssistantToolCatalog, AssistantTool, MaskingCatalog, RequestNoticeCatalog, YamlCatalog, ErrorCatalog, ErrorCodeEntry

### Community 38 - "errors/exceptions/__init__.py"
Cohesion: 0.10
Nodes (9): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy (+1 more)

### Community 39 - "screenshot/exceptions/__init__.py"
Cohesion: 0.09
Nodes (7): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64

### Community 40 - "SEInvalidRequestWebhookException"
Cohesion: 0.10
Nodes (8): SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus

### Community 41 - "KpiFigure"
Cohesion: 0.10
Nodes (8): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue, KpiFigure

### Community 42 - "quality/summary.py"
Cohesion: 0.11
Nodes (8): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo, QualitySummary

### Community 43 - "vulnerability_case/item.py"
Cohesion: 0.11
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 44 - "public.py"
Cohesion: 0.10
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 45 - "context/exceptions/__init__.py"
Cohesion: 0.11
Nodes (11): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidUserContextException (+3 more)

### Community 46 - "copy/summary.py"
Cohesion: 0.11
Nodes (7): CopyState, SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 47 - "status/query.py"
Cohesion: 0.12
Nodes (7): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView

### Community 48 - "request/item.py"
Cohesion: 0.11
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 49 - "records/request/status.py"
Cohesion: 0.11
Nodes (9): RequestKind, RequestState, BugOrFeatureRequest, RequestNotice, RequestStatus, WebhookEvent, RequestWebhook, GithubRequestEvent (+1 more)

### Community 50 - "configuration/exceptions/__init__.py"
Cohesion: 0.13
Nodes (8): ContextConfig, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 51 - "devops.py"
Cohesion: 0.12
Nodes (7): VulnerabilityCaseConfig, DevOpsConfig, SEDevOpsConfigInvalidDatabase, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 52 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 53 - "body/change.py"
Cohesion: 0.10
Nodes (7): VulnerabilityCaseChangeBody, SEInvalidVulnerabilityCaseChangeBodyException, SEVulnerabilityCaseChangeBodyInvalidExploited, SEVulnerabilityCaseChangeBodyInvalidSeverity, VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy

### Community 54 - "vulnerability_case/vulnerability_case.py"
Cohesion: 0.12
Nodes (9): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCase, VulnerabilityCaseQuery (+1 more)

### Community 55 - "version.py"
Cohesion: 0.12
Nodes (6): SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt, SEBudgetVersionInvalidSetBy, SEInvalidBudgetVersionException, BudgetVersion

### Community 56 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 57 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 59 - "requests/assistant/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException

### Community 60 - "SEA2aAgentCardInvalidRoot"
Cohesion: 0.11
Nodes (6): A2aAgentCard, SEA2aAgentCardInvalidRoot, SEInvalidA2aAgentCardException, SEInvalidToolInputSchemaException, SEToolInputSchemaInvalidRoot, ToolInputSchema

### Community 61 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 63 - "ListPage"
Cohesion: 0.14
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 64 - "notice_page.py"
Cohesion: 0.13
Nodes (6): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException, BudgetNoticePage

### Community 65 - "platform.py"
Cohesion: 0.12
Nodes (5): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig, ConfigSection

### Community 66 - "ids/exceptions/__init__.py"
Cohesion: 0.12
Nodes (8): SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, SEInvalidRequestIdException, SERequestIdInvalidValue, SEInvalidUserIdException, SEUserIdInvalidValue

### Community 67 - "records/copy/exceptions/__init__.py"
Cohesion: 0.15
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 69 - "SEInvalidRequestStatusException"
Cohesion: 0.12
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 70 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.15
Nodes (11): SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason (+3 more)

### Community 71 - "ticket/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue (+2 more)

### Community 72 - "CopiesConfig"
Cohesion: 0.16
Nodes (5): CopiesConfig, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SEInvalidCopiesConfigException

### Community 73 - "copy/read.py"
Cohesion: 0.13
Nodes (9): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+1 more)

### Community 74 - "detail.py"
Cohesion: 0.14
Nodes (8): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 75 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 76 - "paging/exceptions/__init__.py"
Cohesion: 0.15
Nodes (9): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, SEInvalidListingQueryException, SEListingQueryInvalidCompany, SEListingQueryInvalidFilters, SEListingQueryInvalidLimit, SEListingQueryInvalidOffset (+1 more)

### Community 77 - "DevOpsAgentRead"
Cohesion: 0.13
Nodes (5): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException, DevOpsAgentRead

### Community 78 - "SEInvalidRequestOfferChoiceException"
Cohesion: 0.15
Nodes (5): SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 79 - "cost/kind.py"
Cohesion: 0.14
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount, KindCost

### Community 80 - "page_filter_exceptions.py"
Cohesion: 0.16
Nodes (8): SEInvalidPageFilterException, SEInvalidRequestFilterException, SEPageFilterInvalidCursor, SEPageFilterInvalidView, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState, RequestFilter

### Community 81 - "user/exceptions/__init__.py"
Cohesion: 0.16
Nodes (8): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters

### Community 82 - "SEInvalidRequestCommentException"
Cohesion: 0.13
Nodes (5): SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 83 - "SEInvalidRequestRatingException"
Cohesion: 0.13
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 84 - "SEInvalidBugOrFeatureRequestException"
Cohesion: 0.13
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 86 - "rights_decision.py"
Cohesion: 0.16
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 87 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 90 - "TriageSummary"
Cohesion: 0.14
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 91 - "RunAdmission"
Cohesion: 0.14
Nodes (3): AdmissionDecision, BudgetState, RunAdmission

### Community 93 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 96 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.22
Nodes (8): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException

### Community 98 - "run/run.py"
Cohesion: 0.17
Nodes (4): ReadTarget, WorkKind, WriteKind, DevOpsAgentWrite

### Community 99 - "ErpModel"
Cohesion: 0.16
Nodes (3): ErpModel, TextGuard, UserTicket

### Community 100 - "DatabaseChoice"
Cohesion: 0.16
Nodes (4): DatabaseChoice, SEDatabaseChoiceInvalidHost, SEDatabaseChoiceInvalidName, SEInvalidDatabaseChoiceException

### Community 101 - "SEInvalidCompanyProfileException"
Cohesion: 0.16
Nodes (4): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 102 - "SEInvalidCompanySnapshotException"
Cohesion: 0.16
Nodes (8): SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors, SEInvalidCompanySnapshotException

### Community 103 - "installation_token.py"
Cohesion: 0.18
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 104 - "SEInvalidIntakeRecordException"
Cohesion: 0.16
Nodes (8): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException

### Community 106 - "SEInvalidUserTicketDetailException"
Cohesion: 0.16
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 109 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.21
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 113 - "cost/run.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 114 - "SEMcpToolArgumentsInvalidRoot"
Cohesion: 0.17
Nodes (3): SEInvalidMcpToolArgumentsException, SEMcpToolArgumentsInvalidRoot, McpToolArguments

### Community 115 - "tool.py"
Cohesion: 0.22
Nodes (6): SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod, SEAssistantToolInvalidName, SEAssistantToolInvalidPath, SEAssistantToolInvalidRoles, SEInvalidAssistantToolException

### Community 116 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 117 - "SEInvalidModelException"
Cohesion: 0.18
Nodes (4): SEInvalidLoggerConfigurationException, SELoggerConfigurationInvalidRoot, LoggerConfiguration, SEInvalidModelException

### Community 120 - "SEInvalidRefreshRequestException"
Cohesion: 0.20
Nodes (3): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId

### Community 121 - "cost/request.py"
Cohesion: 0.22
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 122 - "country_pack_exceptions.py"
Cohesion: 0.19
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 124 - "SEInvalidListingCountsException"
Cohesion: 0.19
Nodes (3): SEInvalidListingCountsException, SEListingCountsInvalidFacets, SEListingCountsInvalidTotal

### Community 127 - "SEInvalidTriageTimeLeftException"
Cohesion: 0.19
Nodes (3): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS

### Community 128 - "feature/item.py"
Cohesion: 0.29
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 129 - "SEIntakeReceiptInvalidReference"
Cohesion: 0.19
Nodes (3): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException

### Community 130 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 131 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 132 - "base/exceptions/__init__.py"
Cohesion: 0.23
Nodes (4): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, SEInvalidTextGuardException, SETextGuardNulCharacter

### Community 133 - "SERawConfigurationInvalidRoot"
Cohesion: 0.21
Nodes (3): SEInvalidRawConfigurationException, SERawConfigurationInvalidRoot, RawConfiguration

### Community 134 - "SEOpenApiDocumentInvalidRoot"
Cohesion: 0.21
Nodes (3): OpenApiDocument, SEInvalidOpenApiDocumentException, SEOpenApiDocumentInvalidRoot

### Community 135 - "issue/filter.py"
Cohesion: 0.17
Nodes (3): SEInvalidIssueFilterException, SEIssueFilterInvalidState, IssueFilter

### Community 136 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 140 - "health/status.py"
Cohesion: 0.22
Nodes (3): SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 146 - "country_rule_exceptions.py"
Cohesion: 0.21
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 147 - "country/exceptions/__init__.py"
Cohesion: 0.30
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 148 - "SEInvalidLogTagsException"
Cohesion: 0.30
Nodes (5): SEInvalidLogTagsException, SELogTagsInvalidCompany, SELogTagsInvalidEndpoint, SELogTagsInvalidFeature, SELogTagsInvalidRequest

### Community 150 - "record.py"
Cohesion: 0.26
Nodes (4): IntakeRecord, GithubEventAction, GithubStateReason, IntakeRoute

### Community 151 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 152 - "SEInvalidIntakeSubmissionException"
Cohesion: 0.23
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 155 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 156 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 158 - "tool/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException

### Community 159 - "records/request/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes

### Community 160 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEIntakeFilingInvalidFeature, SEIntakeFilingInvalidReporters, SEIntakeFilingInvalidTicket, SEInvalidIntakeFilingException

### Community 161 - "SEReservationInvalidReservationId"
Cohesion: 0.22
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 163 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 166 - "triage_summary.py"
Cohesion: 0.31
Nodes (3): Severity, TriageStage, TriageState

### Community 167 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 170 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

## Knowledge Gaps
- **164 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `FrozenErpModel` to `quality_totals.py`, `usage.py`, `budget/notice.py`, `right.py`, `records/github/vulnerability_case/exceptions/__init__.py`, `read/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `notice/notice.py`, `requests/request/vote/exceptions/__init__.py`, `health/status.py`, `requests/request/request/exceptions/__init__.py`, `Money`, `code.py`, `DevOpsAgentRun`, `record.py`, `OpaqueId`, `SEBudgetCheckInvalidWithinBudget`, `advisory/exceptions/__init__.py`, `body/exceptions/__init__.py`, `contract/exceptions/__init__.py`, `tool_outcome.py`, `SEReservationInvalidReservationId`, `paid_call.py`, `YamlCatalog`, `errors/exceptions/__init__.py`, `vote.py`, `context/exceptions/__init__.py`, `advisory/change.py`, `status/query.py`, `records/request/status.py`, `triage.py`, `body/change.py`, `vulnerability_case/vulnerability_case.py`, `entry.py`, `Triage`, `CursorPage`, `RequestStatusQuery`, `RequestVoteQuery`, `AuditEntry`, `copy/read.py`, `DevOpsAgentRead`, `AuditQuery`, `rights_decision.py`, `audit/query.py`, `run/run.py`, `ErpModel`, `installation_token.py`, `VulnerabilityCaseFixBody`, `cost/run.py`, `tool.py`, `RunCost`, `LogTags`?**
  _High betweenness centrality (0.304) - this node is a cross-community bridge._
- **Are the 28 inferred relationships involving `CompanyId` (e.g. with `LogTags` and `RecordRef`) actually correct?**
  _`CompanyId` has 28 INFERRED edges - model-reasoned connections that need verification._
- **Should `FrozenErpModel` be split into smaller, more focused modules?**
  _Cohesion score 0.045315207250433163 - nodes in this community are weakly interconnected._
- **Why does `VulnerabilityNotice` connect `vulnerability_case/vulnerability_case.py` to `FrozenErpModel`, `.validate_times`, `records/github/vulnerability_case/exceptions/__init__.py`?**
  _High betweenness centrality (0.028) - this node is a cross-community bridge._
- **Should `quality_totals.py` be split into smaller, more focused modules?**
  _Cohesion score 0.057911392405063294 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `usage.py`, `synthetic/exceptions/__init__.py`, `SERawConfigurationInvalidRoot`, `SEOpenApiDocumentInvalidRoot`, `problem/exceptions/__init__.py`, `health/status.py`, `erp_models/exceptions/__init__.py`, `Money`, `country/exceptions/__init__.py`, `code.py`, `country_rule_exceptions.py`, `SEInvalidLogTagsException`, `SEBudgetCheckInvalidWithinBudget`, `contract/exceptions/__init__.py`, `SEReservationInvalidReservationId`, `paid_call.py`, `errors/exceptions/__init__.py`, `SECountryRulesConfigInvalidPacksDir`, `context/exceptions/__init__.py`, `configuration/exceptions/__init__.py`, `company/exceptions/__init__.py`, `SEA2aAgentCardInvalidRoot`, `platform.py`, `rights_decision.py`, `SEMcpToolArgumentsInvalidRoot`, `country_pack_exceptions.py`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `usage.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05297297297297297 - nodes in this community are weakly interconnected._