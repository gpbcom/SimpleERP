# Graph Report - models

## Corpus Check
- 643 files · ~94,965 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4687 nodes · 9341 edges · 354 communities (133 shown, 221 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 235 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- devops_agent_right.py
- vulnerability_case.py
- github/read/exceptions/__init__.py
- re
- notice/notice.py
- problem/exceptions/__init__.py
- postgres/exceptions/__init__.py
- tool.py
- github_event.py
- PageFilter
- TriageTarget
- advisory/exceptions/__init__.py
- intake_record.py
- RequestStatusConfig
- DevOpsAgentRun
- devops_agent_run.py
- copy/read/read.py
- usage_event.py
- budget_notice.py
- typing
- error_catalog.py
- event_envelope.py
- ListPage
- requests/github/vulnerability_case/exceptions/__init__.py
- SEInvalidRequestVoteQueryException
- McpServerEntry
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- assistant_tool_outcome.py
- vulnerability_case/query.py
- paid_call.py
- SEInvalidRequestStatusQueryException
- vulnerability_case_config.py
- public_request.py
- CopiesConfig
- erp_models/exceptions/__init__.py
- ConfigSection
- records/github/vulnerability_case/exceptions/__init__.py
- request/item/item.py
- vote.py
- evaluation_case.py
- rule_version.py
- RefusalCode
- triage.py
- tool_call.py
- synthetic_user.py
- request_budget.py
- EvaluationCase
- Triage
- codes
- devops_config.py
- CompanyId
- contract/exceptions/__init__.py
- audit_entry.py
- status.py
- fix.py
- draft/draft.py
- ticket/item/item.py
- audit_page.py
- RequestItem
- StoreConfig
- devops_agent_read.py
- masked_copy.py
- AuditEntry
- RequestState
- synthetic/exceptions/__init__.py
- pydantic
- ContextConfig
- issue/exceptions/__init__.py
- VulnerabilityCase
- VulnerabilityCaseCreation
- opaque_id.py
- MaskedCopy
- kind_cost.py
- stand_in/exceptions/__init__.py
- YamlCatalog
- BudgetsConfig
- feature.py
- ticket.py
- SEInvalidReachException
- AuditQuery
- triage_creation.py
- notice_catalog.py
- rights_decision.py
- yaml_catalog.py
- record_ref.py
- errors/configuration/__init__.py
- quality_report.py
- sanitiser_catalog.py
- cursor_page.py
- OfferChoice
- webhook.py
- audit_query.py
- KpiFigure
- detail.py
- UserTicketDetail
- ServiceHealthState
- factory_offer.py
- status_item.py
- RequestStatusItem
- stand_in_request.py
- code.py
- devops_agent_write.py
- SEGithubInstallationTokenInvalidExpiresAt
- RequestWebhook
- SEInvalidRefreshRequestException
- VulnerabilityCaseQuery
- SEInvalidVoteCastingException
- country/exceptions/__init__.py
- time_left.py
- health_status.py
- QualityReport
- budget_status.py
- BudgetStatus
- request_context.py
- RequestStatus
- FactoryOffer
- RequestCosts
- security_term_catalog.py
- run_cost.py
- RunCost
- kpi_figure.py
- request_costs.py
- run_admission.py
- datetime
- SEQualityConfigInvalidMinRuns
- SEError
- SEInvalidModelException
- SEGithubSubIssueLinkInvalidSubIssueId
- SECommentPostingInvalidText
- IntakeSubmission
- SERatingGivingInvalidRating
- RunAdmission
- country_rules_config.py
- GithubIssueDraft
- bug_or_feature_request.py
- mask_region.py
- offer_choice.py
- rating.py
- intake_submission.py
- kind_quality.py
- summary.py
- CopySummary
- feature/item/item.py
- request_costs_page.py
- BugOrFeatureRequest
- RequestComment
- MaskRegion
- RequestOfferChoice
- RequestRating
- github/read/enums.py
- SEReservationInvalidReservationId
- KindQuality
- UserFeatureItem
- RequestCostsPage
- StandInRoute
- triage_summary.py
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- enum
- access_errors.py
- MaskedScreenshot
- TriageSummary
- StandInAnswer
- masked_screenshot.py
- refusal_catalog_exceptions.py
- UserTicketLabel
- SyntheticCompany
- devops_agent_run/enums.py
- ActorRole
- Severity
- WebhookEvent
- CopyState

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
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/rule_version/rule_version.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/rule_version/rule_version.py → src/erp_models/money/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops_config/devops_config.py → src/erp_models/configuration/agent/quality_config/quality_config.py
- `DevOpsConfig` --uses--> `CopiesConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops_config/devops_config.py → src/erp_models/configuration/copy/copies_config/copies_config.py
- `DevOpsConfig` --uses--> `GithubAppConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops_config/devops_config.py → src/erp_models/configuration/github/app_config/app_config.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (354 total, 221 thin omitted)

### Community 0 - "devops_agent_right.py"
Cohesion: 0.05
Nodes (15): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, AgentPermission (+7 more)

### Community 1 - "vulnerability_case.py"
Cohesion: 0.06
Nodes (32): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+24 more)

### Community 2 - "github/read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 3 - "re"
Cohesion: 0.05
Nodes (15): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+7 more)

### Community 4 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 5 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+8 more)

### Community 6 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 7 - "tool.py"
Cohesion: 0.06
Nodes (13): SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException, AssistantToolCatalog, ToolEffect, SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod (+5 more)

### Community 8 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 9 - "PageFilter"
Cohesion: 0.06
Nodes (13): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+5 more)

### Community 10 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 11 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 12 - "intake_record.py"
Cohesion: 0.06
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 13 - "RequestStatusConfig"
Cohesion: 0.08
Nodes (12): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidCommentsPath, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidOfferChoicesPath, SERequestStatusConfigInvalidRatingsPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel (+4 more)

### Community 15 - "devops_agent_run.py"
Cohesion: 0.09
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 16 - "copy/read/read.py"
Cohesion: 0.08
Nodes (11): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+3 more)

### Community 17 - "usage_event.py"
Cohesion: 0.08
Nodes (10): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent, SEInvalidUtcTimestampException (+2 more)

### Community 18 - "budget_notice.py"
Cohesion: 0.09
Nodes (10): BudgetNotice, BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur (+2 more)

### Community 19 - "typing"
Cohesion: 0.08
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 20 - "error_catalog.py"
Cohesion: 0.09
Nodes (11): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException, ErrorCodeEntry, SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference (+3 more)

### Community 21 - "event_envelope.py"
Cohesion: 0.10
Nodes (10): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException, SEInvalidRecordIdException (+2 more)

### Community 22 - "ListPage"
Cohesion: 0.09
Nodes (9): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage, SEInvalidRequestVotePageException, SERequestVotePageInvalidNewThisMonth (+1 more)

### Community 23 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.09
Nodes (13): VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor (+5 more)

### Community 24 - "SEInvalidRequestVoteQueryException"
Cohesion: 0.10
Nodes (9): SEInvalidRequestVoteQueryException, SERequestVoteQueryInvalidCompany, SERequestVoteQueryInvalidCursor, SERequestVoteQueryInvalidLimit, SERequestVoteQueryInvalidRequest, SERequestVoteQueryInvalidState, SERequestVoteQueryInvalidView, SERequestVoteQueryInvalidVoter (+1 more)

### Community 25 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 26 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 27 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 28 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 29 - "assistant_tool_outcome.py"
Cohesion: 0.10
Nodes (8): AssistantToolOutcome, ToolOutcomeStatus, SEAssistantToolOutcomeInvalidContent, SEAssistantToolOutcomeInvalidHttpStatus, SEAssistantToolOutcomeInvalidMessage, SEAssistantToolOutcomeInvalidStatus, SEAssistantToolOutcomeInvalidTool, SEInvalidAssistantToolOutcomeException

### Community 30 - "vulnerability_case/query.py"
Cohesion: 0.09
Nodes (7): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseItem

### Community 31 - "paid_call.py"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 32 - "SEInvalidRequestStatusQueryException"
Cohesion: 0.11
Nodes (8): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, SERequestStatusQueryInvalidState, SERequestStatusQueryInvalidStatus, SERequestStatusQueryInvalidView, RequestStatusQuery

### Community 33 - "vulnerability_case_config.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths, VulnerabilityCaseConfig

### Community 34 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 35 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 36 - "erp_models/exceptions/__init__.py"
Cohesion: 0.13
Nodes (14): SECountryPackNotFoundError, SECountryRuleNotFoundError, SECountryRuleNotInForceError, SECountryRulesError, SEMeteringBudgetExhaustedError, SEMeteringError, SEMeteringReservationRefusedError, SEMeteringServerUnavailableError (+6 more)

### Community 37 - "ConfigSection"
Cohesion: 0.10
Nodes (7): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 38 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 39 - "request/item/item.py"
Cohesion: 0.13
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 40 - "vote.py"
Cohesion: 0.11
Nodes (7): VoteState, SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt, RequestVote

### Community 41 - "evaluation_case.py"
Cohesion: 0.14
Nodes (12): SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId, SEEvaluationCaseInvalidRevisionRuns (+4 more)

### Community 42 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 43 - "RefusalCode"
Cohesion: 0.11
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 44 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 45 - "tool_call.py"
Cohesion: 0.13
Nodes (7): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, AssistantToolCall

### Community 46 - "synthetic_user.py"
Cohesion: 0.11
Nodes (7): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName, SyntheticCatalog, SyntheticUser

### Community 47 - "request_budget.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 50 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 51 - "devops_config.py"
Cohesion: 0.15
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 52 - "CompanyId"
Cohesion: 0.13
Nodes (7): SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException

### Community 53 - "contract/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 54 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 55 - "status.py"
Cohesion: 0.16
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 56 - "fix.py"
Cohesion: 0.13
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 57 - "draft/draft.py"
Cohesion: 0.14
Nodes (6): TicketDraft, SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 58 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 59 - "audit_page.py"
Cohesion: 0.14
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 61 - "StoreConfig"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 62 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 63 - "masked_copy.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 65 - "RequestState"
Cohesion: 0.12
Nodes (6): RequestKind, RequestState, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 66 - "synthetic/exceptions/__init__.py"
Cohesion: 0.16
Nodes (11): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable, SEInvalidSyntheticCompanyException (+3 more)

### Community 67 - "pydantic"
Cohesion: 0.14
Nodes (6): ErpModel, FrozenErpModel, NoPayload, ContractChange, ContractReport, ContractChangeKind

### Community 68 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 69 - "issue/exceptions/__init__.py"
Cohesion: 0.12
Nodes (7): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, GithubIssueQuery

### Community 71 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 72 - "opaque_id.py"
Cohesion: 0.12
Nodes (6): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 74 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 75 - "stand_in/exceptions/__init__.py"
Cohesion: 0.15
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 76 - "YamlCatalog"
Cohesion: 0.10
Nodes (3): CountryPack, CountryRule, YamlCatalog

### Community 77 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 78 - "feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 79 - "ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 80 - "SEInvalidReachException"
Cohesion: 0.15
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 82 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 83 - "notice_catalog.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 84 - "rights_decision.py"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 85 - "yaml_catalog.py"
Cohesion: 0.16
Nodes (7): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SEInvalidYamlCatalogException, SEYamlCatalogUnreadable

### Community 86 - "record_ref.py"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 87 - "errors/configuration/__init__.py"
Cohesion: 0.16
Nodes (8): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError

### Community 88 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 89 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 90 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 91 - "OfferChoice"
Cohesion: 0.14
Nodes (4): OfferChoice, SEInvalidOfferChoosingException, SEOfferChoosingInvalidChoice, OfferChoosing

### Community 92 - "webhook.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus

### Community 93 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 95 - "detail.py"
Cohesion: 0.22
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 97 - "ServiceHealthState"
Cohesion: 0.14
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 98 - "factory_offer.py"
Cohesion: 0.22
Nodes (8): SEFactoryOfferChoiceWithoutDate, SEFactoryOfferInvalidChoice, SEFactoryOfferInvalidChosenAt, SEFactoryOfferInvalidFactoryLink, SEFactoryOfferInvalidOfferedAt, SEFactoryOfferInvalidRequest, SEFactoryOfferInvalidText, SEInvalidFactoryOfferException

### Community 99 - "status_item.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus

### Community 102 - "code.py"
Cohesion: 0.23
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 103 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 104 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 106 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 108 - "SEInvalidVoteCastingException"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 109 - "country/exceptions/__init__.py"
Cohesion: 0.19
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 110 - "time_left.py"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 111 - "health_status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 113 - "budget_status.py"
Cohesion: 0.24
Nodes (7): SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached, SEInvalidBudgetStatusException

### Community 115 - "request_context.py"
Cohesion: 0.21
Nodes (4): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext

### Community 119 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 120 - "run_cost.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 122 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 123 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 124 - "run_admission.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunAdmissionException, SERunAdmissionInvalidDecision, SERunAdmissionInvalidRequest, SERunAdmissionInvalidStatus, SERunAdmissionInvalidTurnLimit, SERunAdmissionInvalidWorkKind

### Community 125 - "datetime"
Cohesion: 0.26
Nodes (5): SEInvalidRequestCommentException, SERequestCommentInvalidCompany, SERequestCommentInvalidCreatedAt, SERequestCommentInvalidRequest, SERequestCommentInvalidText

### Community 126 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 127 - "SEError"
Cohesion: 0.19
Nodes (5): SEError, SEException, SEOperationNotSupportedError, SESyntheticDataError, SESyntheticSectorUnknownError

### Community 128 - "SEInvalidModelException"
Cohesion: 0.20
Nodes (4): SEInvalidModelException, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 129 - "SEGithubSubIssueLinkInvalidSubIssueId"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 130 - "SECommentPostingInvalidText"
Cohesion: 0.18
Nodes (3): CommentPosting, SECommentPostingInvalidText, SEInvalidCommentPostingException

### Community 132 - "SERatingGivingInvalidRating"
Cohesion: 0.18
Nodes (3): SEInvalidRatingGivingException, SERatingGivingInvalidRating, RatingGiving

### Community 134 - "country_rules_config.py"
Cohesion: 0.21
Nodes (3): CountryRulesConfig, SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException

### Community 136 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 137 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 138 - "offer_choice.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestOfferChoiceException, SERequestOfferChoiceInvalidChoice, SERequestOfferChoiceInvalidChosenAt, SERequestOfferChoiceInvalidCompany, SERequestOfferChoiceInvalidRequest

### Community 139 - "rating.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestRatingException, SERequestRatingInvalidCompany, SERequestRatingInvalidRatedAt, SERequestRatingInvalidRating, SERequestRatingInvalidRequest

### Community 140 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 141 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 142 - "summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 144 - "feature/item/item.py"
Cohesion: 0.29
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 145 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 151 - "github/read/enums.py"
Cohesion: 0.26
Nodes (5): FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 152 - "SEReservationInvalidReservationId"
Cohesion: 0.23
Nodes (3): SEInvalidReservationException, SEReservationInvalidReservationId, Reservation

### Community 157 - "triage_summary.py"
Cohesion: 0.32
Nodes (4): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState

### Community 158 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 159 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 162 - "access_errors.py"
Cohesion: 0.24
Nodes (4): SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 167 - "refusal_catalog_exceptions.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 168 - "UserTicketLabel"
Cohesion: 0.31
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 170 - "devops_agent_run/enums.py"
Cohesion: 0.33
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 171 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 172 - "Severity"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

## Knowledge Gaps
- **221 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `AuditEntry` connect `AuditEntry` to `evaluation_case.py`, `ActorRole`, `EvaluationCase`, `AuditQuery`, `QualityReport`, `audit_entry.py`, `quality_report.py`, `audit_page.py`, `audit_query.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `devops_agent_right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `pydantic` to `SEInvalidModelException`, `problem/exceptions/__init__.py`, `country_rules_config.py`, `tool.py`, `usage_event.py`, `typing`, `error_catalog.py`, `event_envelope.py`, `SEReservationInvalidReservationId`, `assistant_tool_outcome.py`, `paid_call.py`, `SyntheticCompany`, `rule_version.py`, `RefusalCode`, `tool_call.py`, `synthetic_user.py`, `CompanyId`, `opaque_id.py`, `YamlCatalog`, `rights_decision.py`, `yaml_catalog.py`, `record_ref.py`, `cursor_page.py`, `code.py`, `country/exceptions/__init__.py`, `health_status.py`, `request_context.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `vulnerability_case.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0563165905631659 - nodes in this community are weakly interconnected._
- **Should `github/read/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05555555555555555 - nodes in this community are weakly interconnected._
- **Should `re` be split into smaller, more focused modules?**
  _Cohesion score 0.05267778753292362 - nodes in this community are weakly interconnected._
- **Should `notice/notice.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0662004662004662 - nodes in this community are weakly interconnected._