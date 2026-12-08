# Graph Report - models

## Corpus Check
- 586 files · ~86,955 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 4288 nodes · 8592 edges · 321 communities (121 shown, 200 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 229 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- erp_models/exceptions/__init__.py
- budget_status.py
- devops_agent_right.py
- github/read/exceptions/__init__.py
- notice/notice.py
- postgres/exceptions/__init__.py
- problem/exceptions/__init__.py
- github_event.py
- PageFilter
- request/item/item.py
- TriageTarget
- evaluation_case.py
- advisory/exceptions/__init__.py
- intake_record.py
- DevOpsAgentRun
- records/github/vulnerability_case/exceptions/__init__.py
- devops_agent_run.py
- copy/read/read.py
- budget_notice.py
- masking/catalog.py
- FrozenErpModel
- code.py
- RequestStatusConfig
- McpServerEntry
- GithubAppConfig
- IntakeConfig
- company_snapshot.py
- vulnerability_case_config.py
- vulnerability_case/notice.py
- public_request.py
- synthetic_user.py
- CopiesConfig
- pydantic
- user_context.py
- vote.py
- ConfigSection
- vulnerability_case/enums.py
- requests/github/vulnerability_case/exceptions/__init__.py
- pack.py
- event_envelope.py
- rule_version.py
- triage.py
- RefusalReason
- request_budget.py
- Triage
- codes
- devops_config.py
- contract/exceptions/__init__.py
- ListPage
- audit_entry.py
- status.py
- feature/item/item.py
- ticket/item/item.py
- audit_page.py
- StoreConfig
- devops_agent_read.py
- masked_copy.py
- issue/exceptions/__init__.py
- AuditEntry
- ContextConfig
- VulnerabilityCase
- webhook.py
- VulnerabilityCaseCreation
- CountryRule
- MaskedCopy
- kind_cost.py
- BudgetsConfig
- CompanyId
- error_code_entry.py
- company_profile.py
- feature.py
- ticket.py
- SEInvalidReachException
- AuditQuery
- SEInvalidRequestStatusQueryException
- triage_creation.py
- triage_summary.py
- notice_catalog.py
- SEInvalidModelException
- vulnerability_case/change.py
- paid_call.py
- quality_report.py
- vulnerability_case/item.py
- synthetic_user_exceptions.py
- sanitiser_catalog.py
- cursor_page.py
- audit_query.py
- KpiFigure
- detail.py
- UserTicketDetail
- ServiceHealthState
- status_item.py
- RequestStatusItem
- money.py
- devops_agent_write.py
- SEGithubInstallationTokenInvalidExpiresAt
- RequestWebhook
- SEInvalidRefreshRequestException
- VulnerabilityCaseQuery
- SEInvalidVoteCastingException
- intake_receipt.py
- settlement.py
- time_left.py
- QualityReport
- stand_in_request.py
- SyntheticCatalog
- RequestStatus
- RequestCosts
- synthetic/exceptions/__init__.py
- synthetic_company_exceptions.py
- security_term_catalog.py
- run_cost.py
- RunCost
- kpi_figure.py
- request_costs.py
- utc_timestamp.py
- SEQualityConfigInvalidMinRuns
- usage_event.py
- SEGithubSubIssueLinkInvalidSubIssueId
- IntakeSubmission
- error_catalog_exceptions.py
- UsageEvent
- SEGithubIssueQueryInvalidLabel
- bug_or_feature_request.py
- mask_region.py
- VulnerabilityCaseFix
- intake_submission.py
- kind_quality.py
- summary.py
- CopySummary
- draft/draft.py
- request_costs_page.py
- BugOrFeatureRequest
- MaskRegion
- SEBudgetCheckInvalidWithinBudget
- github/read/enums.py
- KindQuality
- TicketDraft
- RequestCostsPage
- stand_in_route.py
- StandInRequest
- StandInRoute
- MaskedScreenshot
- stand_in/exceptions/__init__.py
- StandInAnswer
- masked_screenshot.py
- idempotency_key.py
- SEReservationInvalidReservationId
- SEInvalidStandInAnswerException
- devops_agent_run/enums.py
- UserTicketLabel
- ActorRole
- Severity
- Money
- RequestState
- CopyState
- synthetic_data_errors.py

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 59 edges
2. `SEInvalidModelException` - 59 edges
3. `DevOpsAgentRun` - 31 edges
4. `SEInvalidVulnerabilityCaseException` - 30 edges
5. `SEInvalidDevOpsAgentRunException` - 27 edges
6. `AuditEntry` - 25 edges
7. `PaidCall` - 23 edges
8. `CompanyId` - 21 edges
9. `YamlCatalog` - 20 edges
10. `DevOpsConfig` - 20 edges

## Surprising Connections (you probably didn't know these)
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/rule.py → src/erp_models/catalogs/rule_version/rule_version.py
- `RefusalCatalog` --uses--> `RefusalReason`  [INFERRED]
  src/erp_models/catalogs/refusal/catalog.py → src/erp_models/context/enums.py
- `RefusalCode` --uses--> `RefusalReason`  [INFERRED]
  src/erp_models/catalogs/refusal/code.py → src/erp_models/context/enums.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/rule_version/rule_version.py → src/erp_models/money/money/money.py
- `DevOpsConfig` --uses--> `QualityConfig`  [INFERRED]
  src/erp_models/configuration/platform/devops_config/devops_config.py → src/erp_models/configuration/agent/quality_config/quality_config.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (321 total, 200 thin omitted)

### Community 0 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+21 more)

### Community 1 - "budget_status.py"
Cohesion: 0.05
Nodes (17): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+9 more)

### Community 2 - "devops_agent_right.py"
Cohesion: 0.05
Nodes (15): DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException, AgentPermission (+7 more)

### Community 3 - "github/read/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt, SEInvalidReadRequestException, SEReadRequestInvalidReference (+8 more)

### Community 4 - "notice/notice.py"
Cohesion: 0.07
Nodes (16): NoticeChannel, NoticeKind, SEInvalidRequestNoticeException, SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink (+8 more)

### Community 5 - "postgres/exceptions/__init__.py"
Cohesion: 0.06
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 6 - "problem/exceptions/__init__.py"
Cohesion: 0.06
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 7 - "github_event.py"
Cohesion: 0.07
Nodes (15): GithubEventAction, GithubStateReason, SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease (+7 more)

### Community 8 - "PageFilter"
Cohesion: 0.06
Nodes (13): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+5 more)

### Community 9 - "request/item/item.py"
Cohesion: 0.07
Nodes (14): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+6 more)

### Community 10 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 11 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 12 - "advisory/exceptions/__init__.py"
Cohesion: 0.05
Nodes (12): GithubAdvisory, GithubAdvisoryChange, GithubAdvisoryDraft, GithubAdvisoryState, SEGithubAdvisoryChangeInvalidState, SEInvalidGithubAdvisoryChangeException, SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary (+4 more)

### Community 13 - "intake_record.py"
Cohesion: 0.06
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 15 - "records/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.09
Nodes (23): SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseFinalReportBeforeFix, SEVulnerabilityCaseFixWithoutFailingTest, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidChangedAt, SEVulnerabilityCaseInvalidChangedBy (+15 more)

### Community 16 - "devops_agent_run.py"
Cohesion: 0.09
Nodes (24): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidEndedAt, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens (+16 more)

### Community 17 - "copy/read/read.py"
Cohesion: 0.08
Nodes (11): CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId, SECopyReadInvalidTool (+3 more)

### Community 18 - "budget_notice.py"
Cohesion: 0.09
Nodes (10): BudgetNotice, BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur (+2 more)

### Community 19 - "masking/catalog.py"
Cohesion: 0.08
Nodes (10): MaskingCatalog, SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields (+2 more)

### Community 20 - "FrozenErpModel"
Cohesion: 0.07
Nodes (12): ErpModel, FrozenErpModel, NoPayload, CountryRulesConfig, ContractChange, ContractReport, ContractChangeKind, HealthState (+4 more)

### Community 21 - "code.py"
Cohesion: 0.09
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 22 - "RequestStatusConfig"
Cohesion: 0.10
Nodes (9): SEInvalidRequestStatusConfigException, SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidWebhooksPath (+1 more)

### Community 23 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 24 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): GithubAppConfig, SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS (+1 more)

### Community 25 - "IntakeConfig"
Cohesion: 0.12
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 26 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 27 - "vulnerability_case_config.py"
Cohesion: 0.11
Nodes (8): SEInvalidVulnerabilityCaseConfigException, SEVulnerabilityCaseConfigInvalidAlertBeforeH, SEVulnerabilityCaseConfigInvalidAlertIntervalS, SEVulnerabilityCaseConfigInvalidCasesPath, SEVulnerabilityCaseConfigInvalidDisclosureDelayDays, SEVulnerabilityCaseConfigInvalidNoticesPath, SEVulnerabilityCaseConfigSamePaths, VulnerabilityCaseConfig

### Community 28 - "vulnerability_case/notice.py"
Cohesion: 0.09
Nodes (8): SEInvalidVulnerabilityNoticeException, SEVulnerabilityNoticeDeadlineMismatch, SEVulnerabilityNoticeInvalidAdvisory, SEVulnerabilityNoticeInvalidAudience, SEVulnerabilityNoticeInvalidCreatedAt, SEVulnerabilityNoticeInvalidDeadline, SEVulnerabilityNoticeInvalidDueAt, SEVulnerabilityNoticeInvalidKind

### Community 29 - "public_request.py"
Cohesion: 0.11
Nodes (8): SEInvalidPublicRequestException, SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes, PublicRequest

### Community 30 - "synthetic_user.py"
Cohesion: 0.09
Nodes (9): SEInvalidOpaqueIdException, SEOpaqueIdInvalidValue, OpaqueId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue, RecordId (+1 more)

### Community 31 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 32 - "pydantic"
Cohesion: 0.09
Nodes (5): RefusalCatalog, RefusalCode, YamlCatalog, ErrorCatalog, ErrorCodeEntry

### Community 33 - "user_context.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 34 - "vote.py"
Cohesion: 0.11
Nodes (7): VoteState, SEInvalidRequestVoteException, SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt, RequestVote

### Community 35 - "ConfigSection"
Cohesion: 0.09
Nodes (7): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 36 - "vulnerability_case/enums.py"
Cohesion: 0.10
Nodes (7): VulnerabilityCaseState, VulnerabilityDeadline, VulnerabilityNoticeAudience, VulnerabilityNoticeKind, VulnerabilitySeverity, VulnerabilityNotice, VulnerabilityCaseItem

### Community 37 - "requests/github/vulnerability_case/exceptions/__init__.py"
Cohesion: 0.12
Nodes (13): SEInvalidVulnerabilityCaseFixException, SEVulnerabilityCaseFixInvalidChangedBy, SEVulnerabilityCaseFixInvalidFailingTest, SEVulnerabilityCaseFixInvalidRelease, SEVulnerabilityCaseFixInvalidReleasedAt, SEInvalidVulnerabilityCaseQueryException, SEVulnerabilityCaseQueryInvalidAdvisory, SEVulnerabilityCaseQueryInvalidCursor (+5 more)

### Community 38 - "pack.py"
Cohesion: 0.13
Nodes (11): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+3 more)

### Community 39 - "event_envelope.py"
Cohesion: 0.13
Nodes (7): EventEnvelope, SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 40 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 41 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 42 - "RefusalReason"
Cohesion: 0.12
Nodes (7): PolicyEffect, RefusalReason, SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason, RightsDecision

### Community 43 - "request_budget.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 45 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 46 - "devops_config.py"
Cohesion: 0.15
Nodes (6): DevOpsConfig, SEDevOpsConfigInvalidRequestStatus, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEDevOpsConfigInvalidVulnerabilityCases, SEInvalidDevOpsConfigException

### Community 47 - "contract/exceptions/__init__.py"
Cohesion: 0.11
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 48 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 49 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 50 - "status.py"
Cohesion: 0.16
Nodes (10): SEInvalidRequestStatusException, SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle (+2 more)

### Community 51 - "feature/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket, UserFeatureItem

### Community 52 - "ticket/item/item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 53 - "audit_page.py"
Cohesion: 0.14
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 54 - "StoreConfig"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 55 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 56 - "masked_copy.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 57 - "issue/exceptions/__init__.py"
Cohesion: 0.13
Nodes (5): GithubIssueDraft, SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException

### Community 59 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 61 - "webhook.py"
Cohesion: 0.16
Nodes (9): WebhookEvent, SEInvalidRequestWebhookException, SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest (+1 more)

### Community 62 - "VulnerabilityCaseCreation"
Cohesion: 0.12
Nodes (6): VulnerabilityCaseCreation, SEInvalidVulnerabilityCaseCreationException, SEVulnerabilityCaseCreationInvalidAdvisory, SEVulnerabilityCaseCreationInvalidChangedBy, SEVulnerabilityCaseCreationInvalidExploited, SEVulnerabilityCaseCreationInvalidSeverity

### Community 65 - "kind_cost.py"
Cohesion: 0.15
Nodes (5): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind, KindCost

### Community 66 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 67 - "CompanyId"
Cohesion: 0.17
Nodes (6): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef, CompanyId

### Community 68 - "error_code_entry.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 69 - "company_profile.py"
Cohesion: 0.15
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 70 - "feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 71 - "ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 72 - "SEInvalidReachException"
Cohesion: 0.15
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 74 - "SEInvalidRequestStatusQueryException"
Cohesion: 0.15
Nodes (5): SEInvalidRequestStatusQueryException, SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit, RequestStatusQuery

### Community 75 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 76 - "triage_summary.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 77 - "notice_catalog.py"
Cohesion: 0.16
Nodes (5): SEInvalidRequestNoticeCatalogException, SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, RequestNoticeCatalog

### Community 78 - "SEInvalidModelException"
Cohesion: 0.13
Nodes (5): SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidModelException, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException

### Community 79 - "vulnerability_case/change.py"
Cohesion: 0.14
Nodes (5): VulnerabilityCaseChange, SEInvalidVulnerabilityCaseChangeException, SEVulnerabilityCaseChangeInvalidChangedBy, SEVulnerabilityCaseChangeInvalidExploited, SEVulnerabilityCaseChangeInvalidSeverity

### Community 80 - "paid_call.py"
Cohesion: 0.23
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 81 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 82 - "vulnerability_case/item.py"
Cohesion: 0.21
Nodes (9): SEInvalidVulnerabilityCaseItemException, SEVulnerabilityCaseItemInvalidDisclosedMonth, SEVulnerabilityCaseItemInvalidDisclosureDueAt, SEVulnerabilityCaseItemInvalidEarlyWarningDueAt, SEVulnerabilityCaseItemInvalidFinalReportDueAt, SEVulnerabilityCaseItemInvalidNear, SEVulnerabilityCaseItemInvalidNextStates, SEVulnerabilityCaseItemInvalidNotificationDueAt (+1 more)

### Community 83 - "synthetic_user_exceptions.py"
Cohesion: 0.14
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 84 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 85 - "cursor_page.py"
Cohesion: 0.16
Nodes (4): CursorPage, SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 86 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 88 - "detail.py"
Cohesion: 0.22
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 90 - "ServiceHealthState"
Cohesion: 0.14
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 91 - "status_item.py"
Cohesion: 0.22
Nodes (8): SEInvalidRequestStatusItemException, SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus

### Community 93 - "money.py"
Cohesion: 0.18
Nodes (4): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency

### Community 94 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 95 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 97 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 99 - "SEInvalidVoteCastingException"
Cohesion: 0.17
Nodes (4): SEInvalidVoteCastingException, SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest, VoteCasting

### Community 100 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 101 - "settlement.py"
Cohesion: 0.20
Nodes (4): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId, Settlement

### Community 102 - "time_left.py"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 104 - "stand_in_request.py"
Cohesion: 0.16
Nodes (6): HttpMethod, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 108 - "synthetic/exceptions/__init__.py"
Cohesion: 0.26
Nodes (7): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 109 - "synthetic_company_exceptions.py"
Cohesion: 0.17
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 110 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 111 - "run_cost.py"
Cohesion: 0.26
Nodes (6): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind

### Community 114 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 115 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 116 - "utc_timestamp.py"
Cohesion: 0.17
Nodes (3): SEInvalidUtcTimestampException, SEUtcTimestampInvalidInstant, UtcTimestamp

### Community 117 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 118 - "usage_event.py"
Cohesion: 0.29
Nodes (6): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt

### Community 119 - "SEGithubSubIssueLinkInvalidSubIssueId"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 121 - "error_catalog_exceptions.py"
Cohesion: 0.22
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 123 - "SEGithubIssueQueryInvalidLabel"
Cohesion: 0.16
Nodes (3): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, GithubIssueQuery

### Community 124 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 125 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 127 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 128 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 129 - "summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 131 - "draft/draft.py"
Cohesion: 0.29
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 132 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 135 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 136 - "github/read/enums.py"
Cohesion: 0.26
Nodes (5): FeatureState, ReadView, TicketState, TriageSeverity, TriageState

### Community 140 - "stand_in_route.py"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 144 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 147 - "idempotency_key.py"
Cohesion: 0.29
Nodes (3): SEIdempotencyKeyInvalidValue, SEInvalidIdempotencyKeyException, IdempotencyKey

### Community 149 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 150 - "devops_agent_run/enums.py"
Cohesion: 0.33
Nodes (3): ReadTarget, WorkKind, WriteKind

### Community 151 - "UserTicketLabel"
Cohesion: 0.33
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

### Community 152 - "ActorRole"
Cohesion: 0.33
Nodes (3): ActorRole, AuditDecision, AuditKind

### Community 153 - "Severity"
Cohesion: 0.33
Nodes (3): Severity, TriageStage, TriageState

## Knowledge Gaps
- **200 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SEInvalidModelException` connect `SEInvalidModelException` to `erp_models/exceptions/__init__.py`, `problem/exceptions/__init__.py`, `SEBudgetCheckInvalidWithinBudget`, `SEReservationInvalidReservationId`, `code.py`, `user_context.py`, `ConfigSection`, `pack.py`, `rule_version.py`, `RefusalReason`, `contract/exceptions/__init__.py`, `ContextConfig`, `CompanyId`, `error_code_entry.py`, `paid_call.py`, `synthetic_user_exceptions.py`, `settlement.py`, `synthetic/exceptions/__init__.py`, `synthetic_company_exceptions.py`, `usage_event.py`, `error_catalog_exceptions.py`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `erp_models/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06015037593984962 - nodes in this community are weakly interconnected._
- **Why does `FrozenErpModel` connect `FrozenErpModel` to `problem/exceptions/__init__.py`, `SEBudgetCheckInvalidWithinBudget`, `code.py`, `Money`, `synthetic_user.py`, `pydantic`, `user_context.py`, `pack.py`, `event_envelope.py`, `rule_version.py`, `RefusalReason`, `CountryRule`, `CompanyId`, `error_code_entry.py`, `paid_call.py`, `cursor_page.py`, `money.py`, `settlement.py`, `utc_timestamp.py`, `usage_event.py`, `UsageEvent`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `budget_status.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05194805194805195 - nodes in this community are weakly interconnected._
- **Why does `SecurityTermCatalog` connect `security_term_catalog.py` to `pydantic`?**
  _High betweenness centrality (0.016) - this node is a cross-community bridge._
- **Should `devops_agent_right.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05220288781932617 - nodes in this community are weakly interconnected._
- **Should `github/read/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05432595573440644 - nodes in this community are weakly interconnected._