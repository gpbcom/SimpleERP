# Graph Report - models

## Corpus Check
- 606 files · ~89,767 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4426 nodes · 8857 edges · 338 communities (123 shown, 215 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 232 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- budget_status.py
- devops_agent_right.py
- vulnerability_case.py
- github/read/exceptions/__init__.py
- re
- problem/exceptions/__init__.py
- postgres/exceptions/__init__.py
- github_event.py
- request/item/item.py
- TriageTarget
- evaluation_case.py
- advisory/exceptions/__init__.py
- intake_record.py
- DevOpsAgentRun
- devops_agent_run.py
- CopiesConfig
- copy/read/read.py
- budget_notice.py
- Money
- webhook.py
- erp_models/exceptions/__init__.py
- RequestStatusConfig
- requests/github/vulnerability_case/exceptions/__init__.py
- contract_change.py
- pydantic
- McpServerEntry
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- assistant_tool_outcome.py
- vulnerability_case/query.py
- paid_call.py
- vulnerability_case_config.py
- public_request.py
- event_envelope.py
- code.py
- ConfigSection
- user_context.py
- records/github/vulnerability_case/exceptions/__init__.py
- vote.py
- notice/notice.py
- triage.py
- tool_call.py
- usage_event.py
- RequestNotice
- request_budget.py
- Triage
- codes
- devops_config.py
- SEInvalidEventEnvelopeException
- ListPage
- typing
- audit_entry.py
- status.py
- fix.py
- feature/item/item.py
- ticket/item/item.py
- audit_page.py
- StoreConfig
- devops_agent_read.py
- masked_copy.py
- issue/exceptions/__init__.py
- AuditEntry
- RequestState
- RefusalCode
- ContextConfig
- VulnerabilityCase
- VulnerabilityCaseCreation
- MaskedCopy
- kind_cost.py
- stand_in/exceptions/__init__.py
- BudgetsConfig
- feature.py
- ticket.py
- SEInvalidReachException
- AuditQuery
- SEInvalidRequestStatusQueryException
- triage_creation.py
- triage_summary.py
- notice_catalog.py
- rights_decision.py
- record_ref.py
- quality_report.py
- sanitiser_catalog.py
- cursor_page.py
- audit_query.py
- KpiFigure
- detail.py
- UserTicketDetail
- status_item.py
- RequestStatusItem
- stand_in_request.py
- synthetic_company.py
- error_catalog.py
- devops_agent_write.py
- SEGithubInstallationTokenInvalidExpiresAt
- SEInvalidRefreshRequestException
- VulnerabilityCaseQuery
- SEInvalidVoteCastingException
- ServiceHealthState
- time_left.py
- health_status.py
- QualityReport
- SyntheticCatalog
- RuleVersion
- SEError
- RequestStatus
- RequestCosts
- synthetic/exceptions/__init__.py
- tool.py
- AssistantTool
- security_term_catalog.py
- run_cost.py
- RunCost
- kpi_figure.py
- request_costs.py
- AssistantToolCatalog
- SEQualityConfigInvalidMinRuns
- SEInvalidModelException
- PageFilter
- SEGithubSubIssueLinkInvalidSubIssueId
- IntakeSubmission
- rule.py
- SEGithubIssueQueryInvalidLabel
- bug_or_feature_request.py
- mask_region.py
- intake_submission.py
- kind_quality.py
- summary.py
- CopySummary
- draft/draft.py
- request_costs_page.py
- pack.py
- CountryPack
- rule_version.py
- error_code_entry.py
- BugOrFeatureRequest
- MaskRegion
- github/read/enums.py
- KindQuality
- TicketDraft
- RequestCostsPage
- StandInRoute
- tool_catalog.py
- ErrorCodeEntry
- RequestFilter
- SEInvalidStandInRequestException
- SEInvalidStandInRouteException
- synthetic_user.py
- SyntheticUser
- MaskedScreenshot
- StandInAnswer
- masked_screenshot.py
- refusal_catalog_exceptions.py
- idempotency_key.py
- yaml_catalog.py
- devops_agent_run/enums.py
- UserTicketLabel
- ActorRole
- Severity
- IssueFilter
- enum
- SEInvalidOpaqueIdException
- NoticeChannel
- SEOpenApiDocumentError
- YamlCatalog
- CopyState
- synthetic_data_errors.py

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
- `AssistantToolCatalog` --uses--> `AssistantTool`  [INFERRED]
  src/erp_models/catalogs/assistant/tool_catalog/tool_catalog.py → src/erp_models/catalogs/assistant/tool/tool.py
- `CountryPack` --uses--> `CountryRule`  [INFERRED]
  src/erp_models/catalogs/country/pack.py → src/erp_models/catalogs/country/rule.py
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/rule_version/rule_version.py
- `RuleVersion` --uses--> `SERuleVersionEndsBeforeStart`  [INFERRED]
  src/erp_models/catalogs/rule_version/rule_version.py → src/erp_models/catalogs/rule_version/exceptions/rule_version_exceptions.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (338 total, 215 thin omitted)

### Community 0 - "budget_status.py"
Cohesion: 0.05
Nodes (17): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+9 more)

### Community 1 - "devops_agent_right.py"
Cohesion: 0.05
Nodes (15): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, AgentPermission (+7 more)

### Community 2 - "vulnerability_case.py"
Cohesion: 0.06
Nodes (32): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+24 more)

### Community 3 - "github/read/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 4 - "re"
Cohesion: 0.05
Nodes (15): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+7 more)

### Community 5 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+8 more)

### Community 6 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 7 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 8 - "request/item/item.py"
Cohesion: 0.07
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 9 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 10 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 11 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 12 - "intake_record.py"
Cohesion: 0.06
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 14 - "devops_agent_run.py"
Cohesion: 0.09
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 15 - "CopiesConfig"
Cohesion: 0.08
Nodes (11): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException (+3 more)

### Community 16 - "copy/read/read.py"
Cohesion: 0.08
Nodes (11): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+3 more)

### Community 17 - "budget_notice.py"
Cohesion: 0.09
Nodes (10): BudgetNotice, BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur (+2 more)

### Community 18 - "Money"
Cohesion: 0.08
Nodes (9): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId (+1 more)

### Community 19 - "webhook.py"
Cohesion: 0.09
Nodes (10): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+2 more)

### Community 20 - "erp_models/exceptions/__init__.py"
Cohesion: 0.11
Nodes (17): SEAppConfigError, SEAppConfigInvalidError, SEAppConfigMissingDefaultError, SEAppConfigUnknownOverrideError, SEAppConfigUnreadableError, SELoggingConfigInvalidError, SELoggingConfigUnreadableError, SELoggingSetupError (+9 more)

### Community 21 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 22 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.09
Nodes (13): VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor (+5 more)

### Community 23 - "contract_change.py"
Cohesion: 0.08
Nodes (9): ContractChange, ContractReport, ContractChangeKind, SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale (+1 more)

### Community 24 - "pydantic"
Cohesion: 0.08
Nodes (9): ErpModel, FrozenErpModel, NoPayload, CountryRule, SEInvalidReservationException, SEReservationInvalidReservationId, Reservation, SEInvalidUtcTimestampException (+1 more)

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

### Community 32 - "vulnerability_case_config.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths, VulnerabilityCaseConfig

### Community 33 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 34 - "event_envelope.py"
Cohesion: 0.10
Nodes (9): OpaqueId, EventEnvelope, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId (+1 more)

### Community 35 - "code.py"
Cohesion: 0.11
Nodes (8): SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference, SERefusalCodeInvalidStatus, SERefusalCodeInvalidTitleKey, SERefusalCodeInvalidWhyKey

### Community 36 - "ConfigSection"
Cohesion: 0.10
Nodes (7): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 37 - "user_context.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 38 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 39 - "vote.py"
Cohesion: 0.11
Nodes (7): VoteState, SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt, RequestVote

### Community 40 - "notice/notice.py"
Cohesion: 0.15
Nodes (13): SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason (+5 more)

### Community 41 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 42 - "tool_call.py"
Cohesion: 0.13
Nodes (7): SEAssistantToolCallInvalidArguments, SEAssistantToolCallInvalidCompany, SEAssistantToolCallInvalidConfirmed, SEAssistantToolCallInvalidRole, SEAssistantToolCallInvalidTool, SEInvalidAssistantToolCallException, AssistantToolCall

### Community 43 - "usage_event.py"
Cohesion: 0.14
Nodes (7): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent

### Community 45 - "request_budget.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 47 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 48 - "devops_config.py"
Cohesion: 0.15
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 49 - "SEInvalidEventEnvelopeException"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 50 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 51 - "typing"
Cohesion: 0.16
Nodes (10): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+2 more)

### Community 52 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 53 - "status.py"
Cohesion: 0.16
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 54 - "fix.py"
Cohesion: 0.13
Nodes (6): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, VulnerabilityCaseFix

### Community 55 - "feature/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 56 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 57 - "audit_page.py"
Cohesion: 0.14
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 58 - "StoreConfig"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 59 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 60 - "masked_copy.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 61 - "issue/exceptions/__init__.py"
Cohesion: 0.13
Nodes (5): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 63 - "RequestState"
Cohesion: 0.12
Nodes (6): RequestKind, RequestState, SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 64 - "RefusalCode"
Cohesion: 0.13
Nodes (8): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError

### Community 65 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 67 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 69 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 70 - "stand_in/exceptions/__init__.py"
Cohesion: 0.15
Nodes (8): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus, SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 71 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 72 - "feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 73 - "ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 74 - "SEInvalidReachException"
Cohesion: 0.15
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 76 - "SEInvalidRequestStatusQueryException"
Cohesion: 0.15
Nodes (5): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, RequestStatusQuery

### Community 77 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 78 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 79 - "notice_catalog.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 80 - "rights_decision.py"
Cohesion: 0.17
Nodes (5): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 81 - "record_ref.py"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 82 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 83 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 84 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 85 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 87 - "detail.py"
Cohesion: 0.22
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 89 - "status_item.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus

### Community 92 - "synthetic_company.py"
Cohesion: 0.16
Nodes (5): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector, SyntheticCompany

### Community 93 - "error_catalog.py"
Cohesion: 0.18
Nodes (5): ErrorCatalog, SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 94 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 95 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 96 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 98 - "SEInvalidVoteCastingException"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 99 - "ServiceHealthState"
Cohesion: 0.14
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 100 - "time_left.py"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 101 - "health_status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 105 - "SEError"
Cohesion: 0.17
Nodes (6): SEError, SEException, SEOperationNotSupportedError, SEOutboxError, SEOutboxPublishError, SEOutboxStoreError

### Community 108 - "synthetic/exceptions/__init__.py"
Cohesion: 0.26
Nodes (7): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 109 - "tool.py"
Cohesion: 0.26
Nodes (6): SEAssistantToolInvalidEffect, SEAssistantToolInvalidMethod, SEAssistantToolInvalidName, SEAssistantToolInvalidPath, SEAssistantToolInvalidRoles, SEInvalidAssistantToolException

### Community 111 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 112 - "run_cost.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 114 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 115 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 117 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 118 - "SEInvalidModelException"
Cohesion: 0.20
Nodes (4): SEInvalidModelException, BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 120 - "SEGithubSubIssueLinkInvalidSubIssueId"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 122 - "rule.py"
Cohesion: 0.20
Nodes (4): SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions, SEInvalidCountryRuleException

### Community 123 - "SEGithubIssueQueryInvalidLabel"
Cohesion: 0.16
Nodes (3): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, GithubIssueQuery

### Community 124 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 125 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 126 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 127 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 128 - "summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 130 - "draft/draft.py"
Cohesion: 0.29
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 131 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 132 - "pack.py"
Cohesion: 0.32
Nodes (5): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException

### Community 134 - "rule_version.py"
Cohesion: 0.32
Nodes (5): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue

### Community 135 - "error_code_entry.py"
Cohesion: 0.32
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 138 - "github/read/enums.py"
Cohesion: 0.26
Nodes (5): FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 143 - "tool_catalog.py"
Cohesion: 0.32
Nodes (4): SEAssistantToolCatalogInvalidExcluded, SEAssistantToolCatalogInvalidTools, SEAssistantToolCatalogUnreadable, SEInvalidAssistantToolCatalogException

### Community 146 - "SEInvalidStandInRequestException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 147 - "SEInvalidStandInRouteException"
Cohesion: 0.23
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 148 - "synthetic_user.py"
Cohesion: 0.27
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 153 - "refusal_catalog_exceptions.py"
Cohesion: 0.24
Nodes (3): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable

### Community 154 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 156 - "devops_agent_run/enums.py"
Cohesion: 0.33
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 157 - "UserTicketLabel"
Cohesion: 0.33
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 158 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 159 - "Severity"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

## Knowledge Gaps
- **215 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `pydantic` to `problem/exceptions/__init__.py`, `rule_version.py`, `error_code_entry.py`, `CopiesConfig`, `ErrorCodeEntry`, `Money`, `synthetic_user.py`, `SyntheticUser`, `contract_change.py`, `yaml_catalog.py`, `assistant_tool_outcome.py`, `paid_call.py`, `event_envelope.py`, `code.py`, `user_context.py`, `YamlCatalog`, `tool_call.py`, `usage_event.py`, `RefusalCode`, `rights_decision.py`, `record_ref.py`, `cursor_page.py`, `synthetic_company.py`, `health_status.py`, `RuleVersion`, `tool.py`, `AssistantTool`, `SEInvalidModelException`, `rule.py`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `budget_status.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05194805194805195 - nodes in this community are weakly interconnected._
- **Why does `IntakeRecord` connect `intake_record.py` to `IntakeSubmission`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `devops_agent_right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Why does `SEInvalidVulnerabilityCaseCreationException` connect `VulnerabilityCaseCreation` to `requests/github/vulnerability_case/exceptions/__init__.py`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `vulnerability_case.py` be split into smaller, more focused modules?**
  _Cohesion score 0.0563165905631659 - nodes in this community are weakly interconnected._
- **Should `github/read/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05555555555555555 - nodes in this community are weakly interconnected._