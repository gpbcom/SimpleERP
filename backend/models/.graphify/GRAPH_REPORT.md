# Graph Report - models

## Corpus Check
- 515 files · ~96,835 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4649 nodes · 9564 edges · 280 communities (122 shown, 158 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 241 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- GithubAppConfig
- context/exceptions/__init__.py
- right.py
- records/spend/budget/exceptions/__init__.py
- vulnerability_case/vulnerability_case.py
- read/exceptions/__init__.py
- notice/notice.py
- postgres/exceptions/__init__.py
- problem/exceptions/__init__.py
- company/exceptions/__init__.py
- tool.py
- TriageTarget
- advisory/exceptions/__init__.py
- requests/request/vote/exceptions/__init__.py
- DevOpsAgentRun
- envelope.py
- configuration/exceptions/__init__.py
- user/exceptions/__init__.py
- Money
- masking/catalog.py
- webhook.py
- screenshot/exceptions/__init__.py
- usage.py
- run/run.py
- requests/github/vulnerability_case/exceptions/__init__.py
- github_event.py
- status/item.py
- tool_outcome.py
- McpServerEntry
- vulnerability_case/query.py
- paid_call.py
- SEInvalidRequestStatusQueryException
- YamlCatalog
- CopiesConfig
- records/github/vulnerability_case/exceptions/__init__.py
- SEInvalidPublicRequestException
- pydantic
- issue/exceptions/__init__.py
- FrozenErpModel
- RefusalCode
- ticket/exceptions/__init__.py
- request/item.py
- erp_models/exceptions/__init__.py
- evaluation_case.py
- records/request/intake/exceptions/__init__.py
- tool_call.py
- responses/request/request/exceptions/__init__.py
- country/exceptions/__init__.py
- country_pack_exceptions.py
- configuration/request/status.py
- EvaluationCase
- detail.py
- Triage
- copy/summary.py
- codes
- contract/exceptions/__init__.py
- MaskedCopy
- entry.py
- fix.py
- audit/page.py
- RequestItem
- devops.py
- platform/exceptions/__init__.py
- ListPage
- PageFilter
- records/copy/exceptions/__init__.py
- AuditEntry
- comment.py
- RequestState
- SEInvalidTriageException
- quality/kind.py
- responses/spend/budget/exceptions/__init__.py
- cost/page.py
- configuration/request/exceptions/__init__.py
- RequestStatusConfig
- VulnerabilityCase
- SEInvalidRequestStatusException
- VulnerabilityCaseCreation
- UserTicketItem
- run_admission.py
- GithubRequestEvent
- synthetic/exceptions/__init__.py
- BudgetsConfig
- errors/exceptions/__init__.py
- AuditQuery
- SEInvalidUserFeatureItemException
- errors/configuration/__init__.py
- CopyRead
- SEInvalidReachException
- quality/exceptions/__init__.py
- ErrorCodeEntry
- SEInvalidModelException
- run/exceptions/__init__.py
- audit/query.py
- kpi_figure.py
- QualitySummary
- UserTicketDetail
- FactoryOffer
- code.py
- copy/read.py
- SEGithubInstallationTokenInvalidExpiresAt
- IntakeRecord
- SEInvalidRefreshRequestException
- VulnerabilityCaseQuery
- enum
- opaque_id.py
- country_rule_exceptions.py
- QualityReport
- responses/request/vote/exceptions/__init__.py
- BudgetStatus
- SyntheticCatalog
- SEError
- paging/exceptions/__init__.py
- RequestStatus
- requests/request/request/exceptions/__init__.py
- quality/summary.py
- BudgetVersion
- RequestCosts
- synthetic_company_exceptions.py
- platform.py
- cost/run.py
- RunCost
- security_term.py
- SEQualityConfigInvalidMinRuns
- IntakeSubmission
- KpiFigure
- RunAdmission
- cost/request.py
- UsageEvent
- DevOpsAgentRead
- SEGithubSubIssueLinkInvalidSubIssueId
- records/request/exceptions/__init__.py
- SEIntakeRecordQueryInvalidRecentlyChangedFirst
- choice.py
- vote.py
- requests/request/intake/exceptions/__init__.py
- SECommentPostingInvalidText
- RequestVoteReceipt
- SEInvalidRunAdmissionException
- SEDevOpsAgentRunInvalidEndedAt
- BugOrFeatureRequest
- RequestOfferChoice
- RequestRating
- RequestVote
- TicketDraft
- BudgetNoticePage
- StandInRequest
- StandInRoute
- SEBudgetCheckInvalidWithinBudget
- SEReservationInvalidReservationId
- RequestFilter
- responses/spend/cost/exceptions/__init__.py
- KindCost
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- triage.py
- TriageCreation
- TriageSummary
- StandInAnswer
- stand_in/exceptions/__init__.py
- synthetic_user_exceptions.py
- SEUtcTimestampInvalidInstant
- refusal_catalog_exceptions.py
- RequestNoticeCatalog
- records/request/triage/exceptions/__init__.py
- SEOfferChoosingInvalidChoice
- SEInvalidStandInAnswerException
- run/enums.py
- DevOpsAgentWrite
- ActorRole
- OfferChoice
- TriageTimeLeft
- .validate_label
- .validate_rating
- stand_in/request.py
- SEOpenApiDocumentError
- receipt.py
- .validate_new_this_month
- SEDevOpsAgentRunInvalidCostUsd
- SETriageAmbiguousResolution

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 65 edges
2. `SEInvalidModelException` - 59 edges
3. `DevOpsAgentRun` - 31 edges
4. `SEInvalidVulnerabilityCaseException` - 30 edges
5. `SEInvalidDevOpsAgentRunException` - 27 edges
6. `AuditEntry` - 25 edges
7. `PaidCall` - 23 edges
8. `YamlCatalog` - 22 edges
9. `CompanyId` - 21 edges
10. `DevOpsConfig` - 20 edges

## Surprising Connections (you probably didn't know these)
- `AssistantTool` --uses--> `ToolEffect`  [INFERRED]
  src/erp_models/catalogs/assistant/tool/tool.py → src/erp_models/catalogs/assistant/tool/enums.py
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

## Communities (280 total, 158 thin omitted)

### Community 0 - "GithubAppConfig"
Cohesion: 0.06
Nodes (17): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+9 more)

### Community 1 - "context/exceptions/__init__.py"
Cohesion: 0.05
Nodes (18): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, SEInvalidRightsDecisionException (+10 more)

### Community 2 - "right.py"
Cohesion: 0.05
Nodes (15): SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, DevOpsAgentRight, AgentPermission (+7 more)

### Community 3 - "records/spend/budget/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur, SEBudgetNoticeInvalidThresholdPct (+8 more)

### Community 4 - "vulnerability_case/vulnerability_case.py"
Cohesion: 0.06
Nodes (32): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+24 more)

### Community 5 - "read/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 6 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 7 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): PostgresConnection, SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase (+8 more)

### Community 8 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): ProblemDetails, SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction (+7 more)

### Community 9 - "company/exceptions/__init__.py"
Cohesion: 0.06
Nodes (14): SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs (+6 more)

### Community 10 - "tool.py"
Cohesion: 0.06
Nodes (12): AssistantToolCatalog, SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod, SEAssistantToolInvalidName (+4 more)

### Community 11 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, SEInvalidTriageTargetsConfigException, SETriageTargetsConfigInvalidCritical (+5 more)

### Community 12 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 13 - "requests/request/vote/exceptions/__init__.py"
Cohesion: 0.06
Nodes (13): VoteCasting, SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView (+5 more)

### Community 15 - "envelope.py"
Cohesion: 0.07
Nodes (11): OpaqueId, EventEnvelope, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId (+3 more)

### Community 16 - "configuration/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): ContextConfig, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException (+3 more)

### Community 17 - "user/exceptions/__init__.py"
Cohesion: 0.08
Nodes (10): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters (+2 more)

### Community 18 - "Money"
Cohesion: 0.08
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 19 - "masking/catalog.py"
Cohesion: 0.08
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 20 - "webhook.py"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 21 - "screenshot/exceptions/__init__.py"
Cohesion: 0.07
Nodes (9): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx, SEInvalidMaskedScreenshotException, SEMaskedScreenshotInvalidPngBase64, MaskRegion (+1 more)

### Community 22 - "usage.py"
Cohesion: 0.09
Nodes (12): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidUsageEventException, SEUsageEventInvalidActualCost (+4 more)

### Community 23 - "run/run.py"
Cohesion: 0.09
Nodes (19): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads, SEDevOpsAgentRunInvalidRepository (+11 more)

### Community 24 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.09
Nodes (13): VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor (+5 more)

### Community 25 - "github_event.py"
Cohesion: 0.09
Nodes (15): GithubEventAction, GithubStateReason, IntakeRoute, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason (+7 more)

### Community 26 - "status/item.py"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus (+1 more)

### Community 27 - "tool_outcome.py"
Cohesion: 0.10
Nodes (8): ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException, AssistantToolOutcome

### Community 28 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): McpConfig, SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 29 - "vulnerability_case/query.py"
Cohesion: 0.09
Nodes (7): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseItem

### Community 30 - "paid_call.py"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 31 - "SEInvalidRequestStatusQueryException"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 32 - "YamlCatalog"
Cohesion: 0.11
Nodes (10): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable (+2 more)

### Community 33 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 34 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 35 - "SEInvalidPublicRequestException"
Cohesion: 0.10
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 37 - "issue/exceptions/__init__.py"
Cohesion: 0.10
Nodes (7): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException

### Community 38 - "FrozenErpModel"
Cohesion: 0.09
Nodes (9): ErpModel, FrozenErpModel, NoPayload, CountryRulesConfig, ContractChange, ContractChangeKind, ContractReport, CursorPage (+1 more)

### Community 39 - "RefusalCode"
Cohesion: 0.10
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 40 - "ticket/exceptions/__init__.py"
Cohesion: 0.12
Nodes (13): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter, SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel (+5 more)

### Community 41 - "request/item.py"
Cohesion: 0.11
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 42 - "erp_models/exceptions/__init__.py"
Cohesion: 0.15
Nodes (13): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError (+5 more)

### Community 43 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 44 - "records/request/intake/exceptions/__init__.py"
Cohesion: 0.12
Nodes (13): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException, SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled (+5 more)

### Community 45 - "tool_call.py"
Cohesion: 0.13
Nodes (7): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, AssistantToolCall

### Community 46 - "responses/request/request/exceptions/__init__.py"
Cohesion: 0.12
Nodes (12): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException (+4 more)

### Community 47 - "country/exceptions/__init__.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 48 - "country_pack_exceptions.py"
Cohesion: 0.10
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 49 - "configuration/request/status.py"
Cohesion: 0.13
Nodes (11): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+3 more)

### Community 51 - "detail.py"
Cohesion: 0.13
Nodes (9): UserFeatureLabel, UserLabel, UserTicketLabel, FeatureState, ReadView, TicketState, TriageSeverity, TriageState (+1 more)

### Community 53 - "copy/summary.py"
Cohesion: 0.13
Nodes (6): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException, CopySummary

### Community 54 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 55 - "contract/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 57 - "entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 58 - "fix.py"
Cohesion: 0.13
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 59 - "audit/page.py"
Cohesion: 0.14
Nodes (6): SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException, AuditPage

### Community 61 - "devops.py"
Cohesion: 0.14
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 62 - "platform/exceptions/__init__.py"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 63 - "ListPage"
Cohesion: 0.14
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 64 - "PageFilter"
Cohesion: 0.14
Nodes (8): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, PageFilter, IssueFilter

### Community 65 - "records/copy/exceptions/__init__.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 67 - "comment.py"
Cohesion: 0.13
Nodes (6): RequestComment, SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 68 - "RequestState"
Cohesion: 0.11
Nodes (6): RequestKind, RequestState, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 69 - "SEInvalidTriageException"
Cohesion: 0.11
Nodes (12): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity, SETriageInvalidStage (+4 more)

### Community 70 - "quality/kind.py"
Cohesion: 0.13
Nodes (6): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount, KindQuality

### Community 71 - "responses/spend/budget/exceptions/__init__.py"
Cohesion: 0.14
Nodes (10): SEBudgetNoticePageInvalidItems, SEBudgetNoticePageInvalidPage, SEBudgetNoticePageInvalidSize, SEBudgetNoticePageInvalidTotal, SEInvalidBudgetNoticePageException, SEBudgetVersionInvalidAmountEur, SEBudgetVersionInvalidRequestId, SEBudgetVersionInvalidSetAt (+2 more)

### Community 72 - "cost/page.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal, RequestCostsPage

### Community 73 - "configuration/request/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 76 - "SEInvalidRequestStatusException"
Cohesion: 0.12
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 77 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 78 - "UserTicketItem"
Cohesion: 0.12
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 79 - "run_admission.py"
Cohesion: 0.13
Nodes (9): AdmissionDecision, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequestId, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+1 more)

### Community 81 - "synthetic/exceptions/__init__.py"
Cohesion: 0.17
Nodes (9): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SESyntheticDataError (+1 more)

### Community 82 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 83 - "errors/exceptions/__init__.py"
Cohesion: 0.18
Nodes (9): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy (+1 more)

### Community 85 - "SEInvalidUserFeatureItemException"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 86 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 88 - "SEInvalidReachException"
Cohesion: 0.14
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 89 - "quality/exceptions/__init__.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 91 - "SEInvalidModelException"
Cohesion: 0.14
Nodes (5): SEInvalidModelException, HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 92 - "run/exceptions/__init__.py"
Cohesion: 0.17
Nodes (7): SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 93 - "audit/query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 94 - "kpi_figure.py"
Cohesion: 0.15
Nodes (7): KpiName, SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 98 - "code.py"
Cohesion: 0.23
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 99 - "copy/read.py"
Cohesion: 0.18
Nodes (8): SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool, SECopyReadRefusalWithoutReason, SEInvalidCopyReadException

### Community 100 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 102 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 104 - "enum"
Cohesion: 0.12
Nodes (4): ToolEffect, CopyTool, ReadOutcome, CopyState

### Community 105 - "opaque_id.py"
Cohesion: 0.16
Nodes (5): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 106 - "country_rule_exceptions.py"
Cohesion: 0.14
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 108 - "responses/request/vote/exceptions/__init__.py"
Cohesion: 0.18
Nodes (6): SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth, SEInvalidRequestVoteReceiptException, SERequestVoteReceiptInvalidRequestId, SERequestVoteReceiptInvalidState, SERequestVoteReceiptInvalidVotedAt

### Community 111 - "SEError"
Cohesion: 0.17
Nodes (6): SEError, SEException, SEOperationNotSupportedError, SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 112 - "paging/exceptions/__init__.py"
Cohesion: 0.18
Nodes (7): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException, SEInvalidRequestFilterException, SERequestFilterInvalidCompany, SERequestFilterInvalidKind, SERequestFilterInvalidState

### Community 114 - "requests/request/request/exceptions/__init__.py"
Cohesion: 0.19
Nodes (6): SEInvalidRatingGivingException, SERatingGivingInvalidRating, SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket

### Community 115 - "quality/summary.py"
Cohesion: 0.20
Nodes (7): SEInvalidQualitySummaryException, SEQualitySummaryInvalidEnough, SEQualitySummaryInvalidFigures, SEQualitySummaryInvalidKinds, SEQualitySummaryInvalidMessage, SEQualitySummaryInvalidPeriodFrom, SEQualitySummaryInvalidPeriodTo

### Community 118 - "synthetic_company_exceptions.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 119 - "platform.py"
Cohesion: 0.21
Nodes (4): SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 120 - "cost/run.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidKind, SERunCostInvalidRequestId, SERunCostInvalidRunId, SERunCostInvalidTurns

### Community 122 - "security_term.py"
Cohesion: 0.20
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 123 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 127 - "cost/request.py"
Cohesion: 0.22
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequestId, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 132 - "SEGithubSubIssueLinkInvalidSubIssueId"
Cohesion: 0.16
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 133 - "records/request/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 134 - "SEIntakeRecordQueryInvalidRecentlyChangedFirst"
Cohesion: 0.16
Nodes (3): SEIntakeRecordQueryInvalidRecentlyChangedFirst, SEInvalidIntakeRecordQueryException, IntakeRecordQuery

### Community 135 - "choice.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 136 - "vote.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt

### Community 137 - "requests/request/intake/exceptions/__init__.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 138 - "SECommentPostingInvalidText"
Cohesion: 0.16
Nodes (3): CommentPosting, SECommentPostingInvalidText, SEInvalidCommentPostingException

### Community 140 - "SEInvalidRunAdmissionException"
Cohesion: 0.20
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidKind, SERunAdmissionInvalidRequestId, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit

### Community 141 - "SEDevOpsAgentRunInvalidEndedAt"
Cohesion: 0.15
Nodes (4): SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 150 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 151 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 153 - "responses/spend/cost/exceptions/__init__.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidKind, SEKindCostInvalidRunCount

### Community 155 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 156 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 157 - "triage.py"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

### Community 161 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 162 - "synthetic_user_exceptions.py"
Cohesion: 0.25
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 164 - "refusal_catalog_exceptions.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 166 - "records/request/triage/exceptions/__init__.py"
Cohesion: 0.36
Nodes (3): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS

### Community 168 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 169 - "run/enums.py"
Cohesion: 0.33
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 171 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

## Knowledge Gaps
- **158 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `context/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `configuration/exceptions/__init__.py`, `Money`, `usage.py`, `SEBudgetCheckInvalidWithinBudget`, `SEReservationInvalidReservationId`, `paid_call.py`, `synthetic_user_exceptions.py`, `refusal_catalog_exceptions.py`, `pydantic`, `erp_models/exceptions/__init__.py`, `country/exceptions/__init__.py`, `country_pack_exceptions.py`, `contract/exceptions/__init__.py`, `synthetic/exceptions/__init__.py`, `errors/exceptions/__init__.py`, `code.py`, `country_rule_exceptions.py`, `SEError`, `synthetic_company_exceptions.py`, `platform.py`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Should `GithubAppConfig` be split into smaller, more focused modules?**
  _Cohesion score 0.05701592002961866 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `context/exceptions/__init__.py`, `UsageEvent`, `problem/exceptions/__init__.py`, `tool.py`, `envelope.py`, `Money`, `usage.py`, `SEBudgetCheckInvalidWithinBudget`, `SEReservationInvalidReservationId`, `tool_outcome.py`, `paid_call.py`, `YamlCatalog`, `pydantic`, `RefusalCode`, `tool_call.py`, `country/exceptions/__init__.py`, `errors/exceptions/__init__.py`, `ErrorCodeEntry`, `SEInvalidModelException`, `code.py`, `opaque_id.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `context/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Why does `VulnerabilityCase` connect `VulnerabilityCase` to `vulnerability_case/vulnerability_case.py`, `vulnerability_case/query.py`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Should `records/spend/budget/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05368382080710848 - nodes in this community are weakly interconnected._