# Graph Report - models

## Corpus Check
- 491 files · ~71,482 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 3549 nodes · 7101 edges · 267 communities (102 shown, 165 thin omitted)
- Extraction: 97% EXTRACTED · 3% INFERRED · 0% AMBIGUOUS · INFERRED: 200 edges (avg confidence: 0.95)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- enum
- erp_models/exceptions/__init__.py
- budget_status.py
- pydantic
- postgres/exceptions/__init__.py
- PageFilter
- TriageTarget
- evaluation_case.py
- intake_record.py
- vulnerability_case.py
- country/exceptions/__init__.py
- copy_read.py
- event_envelope.py
- budget_notice.py
- refusal_code.py
- problem/exceptions/__init__.py
- devops_agent_run.py
- CompanyId
- DevOpsAgentRun
- masking/exceptions/__init__.py
- GithubAppConfig
- McpServerEntry
- company_snapshot.py
- github_advisory/exceptions/__init__.py
- paid_call.py
- CopiesConfig
- user_context.py
- ConfigSection
- run_cost.py
- rule_version.py
- Money
- triage.py
- request_item.py
- request_budget.py
- read.py
- Triage
- codes
- SEInvalidEventEnvelopeException
- ListPage
- audit_entry.py
- audit_page.py
- RequestItem
- user_ticket_item.py
- StoreConfig
- AuditEntry
- devops_agent_read.py
- github_issue/exceptions/__init__.py
- masked_copy.py
- ContextConfig
- triage_summary.py
- MaskedCopy
- user_feature_item.py
- BudgetsConfig
- IntakeConfig
- company_profile.py
- SEInvalidReachException
- user_feature.py
- user_ticket.py
- triage_creation.py
- error_code_entry_exceptions.py
- ReadRequest
- record_ref.py
- quality_report.py
- sanitiser_catalog.py
- Problem
- audit_query.py
- AuditQuery
- KpiFigure
- ServiceHealthState
- user_ticket_detail.py
- UserTicketDetail
- devops_config.py
- rights_decision_exceptions.py
- devops_agent_write.py
- SEGithubInstallationTokenInvalidExpiresAt
- SEInvalidRefreshRequestException
- intake_receipt.py
- triage_time_left.py
- health_status.py
- QualityReport
- stand_in_request.py
- RequestCosts
- synthetic/exceptions/__init__.py
- security_term_catalog.py
- UserFeatureItem
- read/exceptions/__init__.py
- kpi_figure.py
- request_costs.py
- SEQualityConfigInvalidMinRuns
- contract/exceptions/__init__.py
- SECursorPageInvalidItems
- SEGithubSubIssueLinkInvalidSubIssueId
- IntakeSubmission
- ReadIssue
- synthetic_company_exceptions.py
- RefusalCode
- error_catalog_exceptions.py
- bug_or_feature_request.py
- SEGithubIssueQueryInvalidLabel
- mask_region.py
- request_status.py
- RequestStatus
- intake_submission.py
- copy_summary.py
- CopySummary
- kind_quality.py
- request_costs_page.py
- ticket_draft.py
- settlement_exceptions.py
- BugOrFeatureRequest
- SEDevOpsAgentRunInvalidReleasedAt
- MaskRegion
- SEBudgetCheckInvalidWithinBudget
- KindQuality
- RequestCostsPage
- TicketDraft
- stand_in_route.py
- StandInRequest
- StandInRoute
- SEInvalidModelException
- kind_cost.py
- KindCost
- SEDevOpsAgentRunInvalidEndedAt
- MaskedScreenshot
- stand_in/exceptions/__init__.py
- StandInAnswer
- synthetic_user_exceptions.py
- masked_screenshot.py
- SEReservationInvalidReservationId
- SEInvalidStandInAnswerException
- UserTicketLabel
- SEInvalidOpaqueIdException
- SEIdempotencyKeyInvalidValue
- RequestState
- Severity
- AuditKind
- CopyState
- synthetic_data_errors.py

## God Nodes (most connected - your core abstractions)
1. `FrozenErpModel` - 59 edges
2. `SEInvalidModelException` - 59 edges
3. `DevOpsAgentRun` - 31 edges
4. `SEInvalidDevOpsAgentRunException` - 27 edges
5. `AuditEntry` - 25 edges
6. `PaidCall` - 23 edges
7. `CompanyId` - 21 edges
8. `Money` - 20 edges
9. `Triage` - 20 edges
10. `GithubAppConfig` - 19 edges

## Surprising Connections (you probably didn't know these)
- `CountryRule` --uses--> `RuleVersion`  [INFERRED]
  src/erp_models/catalogs/country/country_rule.py → src/erp_models/catalogs/rule_version/rule_version.py
- `MaskingCatalog` --uses--> `MaskingRules`  [INFERRED]
  src/erp_models/catalogs/masking/masking_catalog.py → src/erp_models/catalogs/masking/masking_rules.py
- `RuleVersion` --uses--> `Money`  [INFERRED]
  src/erp_models/catalogs/rule_version/rule_version.py → src/erp_models/money/money/money.py
- `DevOpsConfig` --uses--> `BudgetsConfig`  [INFERRED]
  src/erp_models/configuration/devops_config/devops_config.py → src/erp_models/configuration/budgets_config/budgets_config.py
- `DevOpsConfig` --uses--> `CopiesConfig`  [INFERRED]
  src/erp_models/configuration/devops_config/devops_config.py → src/erp_models/configuration/copies_config/copies_config.py

## Import Cycles
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/access_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/country_rules_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/metering_errors.py -> src/erp_models/exceptions/__init__.py`
- 3-file cycle: `src/erp_models/exceptions/__init__.py -> src/erp_models/exceptions/errors/__init__.py -> src/erp_models/exceptions/errors/outbox_errors.py -> src/erp_models/exceptions/__init__.py`

## Communities (267 total, 165 thin omitted)

### Community 0 - "enum"
Cohesion: 0.05
Nodes (16): ActorRole, DevOpsAgentRight, SEDevOpsAgentRightInvalidChangedAt, SEDevOpsAgentRightInvalidChangedBy, SEDevOpsAgentRightInvalidGranted, SEDevOpsAgentRightInvalidPermission, SEDevOpsAgentRightInvalidRepository, SEInvalidDevOpsAgentRightException (+8 more)

### Community 1 - "erp_models/exceptions/__init__.py"
Cohesion: 0.06
Nodes (29): SEError, SEException, SEAccessDeniedError, SEAccessError, SEAccessNoCompanyError, SEAccessNoUserError, SEAppConfigError, SEAppConfigInvalidError (+21 more)

### Community 2 - "budget_status.py"
Cohesion: 0.05
Nodes (17): BudgetStatus, BudgetState, SEBudgetStatusInvalidAmountEur, SEBudgetStatusInvalidRequest, SEBudgetStatusInvalidSharePct, SEBudgetStatusInvalidSpentEur, SEBudgetStatusInvalidState, SEBudgetStatusInvalidThresholdsReached (+9 more)

### Community 3 - "pydantic"
Cohesion: 0.06
Nodes (16): ErpModel, FrozenErpModel, NoPayload, CountryPack, CountryRule, MaskingCatalog, YamlCatalog, CountryRulesConfig (+8 more)

### Community 4 - "postgres/exceptions/__init__.py"
Cohesion: 0.05
Nodes (16): SEInvalidPostgresConnectionException, SEPostgresConnectionInvalidDatabase, SEPostgresConnectionInvalidHost, SEPostgresConnectionInvalidPort, SEPostgresConnectionInvalidUser, SEInvalidPostgresServerConfigException, SEPostgresServerConfigInvalidDatabase, SEPostgresServerConfigInvalidSearchDirs (+8 more)

### Community 5 - "PageFilter"
Cohesion: 0.06
Nodes (13): SEInvalidIssueFilterException, SEInvalidPageFilterException, SEInvalidRequestFilterException, SEIssueFilterInvalidState, SEPageFilterInvalidCursor, SEPageFilterInvalidLimit, SEPageFilterInvalidView, SERequestFilterInvalidCompany (+5 more)

### Community 6 - "TriageTarget"
Cohesion: 0.07
Nodes (13): SEInvalidTriageTargetException, SETriageTargetAcknowledgeAfterResolve, SETriageTargetAmbiguousResolution, SETriageTargetInvalidAcknowledgeWithinH, SETriageTargetInvalidResolveAtNextRelease, SETriageTargetInvalidResolveWithinH, TriageTarget, SEInvalidTriageTargetsConfigException (+5 more)

### Community 7 - "evaluation_case.py"
Cohesion: 0.08
Nodes (13): EvaluationCase, SEEvaluationCaseInvalidApprovedFirstTime, SEEvaluationCaseInvalidCandidateCommitsRejected, SEEvaluationCaseInvalidFirstCandidatePassed, SEEvaluationCaseInvalidKind, SEEvaluationCaseInvalidReleasedAt, SEEvaluationCaseInvalidRequestedAt, SEEvaluationCaseInvalidRequestId (+5 more)

### Community 8 - "intake_record.py"
Cohesion: 0.06
Nodes (13): SEIntakeRecordInvalidAdvisoryId, SEIntakeRecordInvalidFeatureNumber, SEIntakeRecordInvalidFiled, SEIntakeRecordInvalidRoute, SEIntakeRecordInvalidSubIssueLinked, SEIntakeRecordInvalidTicketId, SEIntakeRecordInvalidTicketNumber, SEInvalidIntakeRecordException (+5 more)

### Community 9 - "vulnerability_case.py"
Cohesion: 0.08
Nodes (13): VulnerabilitySeverity, SEInvalidVulnerabilityCaseException, SEVulnerabilityCaseDeadlinesWithoutExploitation, SEVulnerabilityCaseDisclosedWithoutFix, SEVulnerabilityCaseInvalidAdvisory, SEVulnerabilityCaseInvalidDisclosed, SEVulnerabilityCaseInvalidEarlyWarning, SEVulnerabilityCaseInvalidExploited (+5 more)

### Community 10 - "country/exceptions/__init__.py"
Cohesion: 0.07
Nodes (11): SECountryPackInvalidCountry, SECountryPackInvalidRules, SECountryPackInvalidVersion, SECountryPackUnreadable, SEInvalidCountryPackException, SECountryRuleInvalidRule, SECountryRuleInvalidVersions, SECountryRuleOverlappingVersions (+3 more)

### Community 11 - "copy_read.py"
Cohesion: 0.08
Nodes (11): CopyRead, CopyTool, ReadOutcome, SECopyReadInvalidCompanyId, SECopyReadInvalidOutcome, SECopyReadInvalidReadAt, SECopyReadInvalidReason, SECopyReadInvalidRunId (+3 more)

### Community 12 - "event_envelope.py"
Cohesion: 0.08
Nodes (10): SEInvalidUsageEventException, SEUsageEventInvalidActualCost, SEUsageEventInvalidCall, SEUsageEventInvalidOverBudget, SEUsageEventInvalidReservationId, SEUsageEventInvalidSettledAt, UsageEvent, SEInvalidUtcTimestampException (+2 more)

### Community 13 - "budget_notice.py"
Cohesion: 0.09
Nodes (10): BudgetNotice, BudgetNoticeKind, SEBudgetNoticeInvalidAmountEur, SEBudgetNoticeInvalidNoticeKind, SEBudgetNoticeInvalidRaisedAt, SEBudgetNoticeInvalidRecipients, SEBudgetNoticeInvalidRequest, SEBudgetNoticeInvalidSpentEur (+2 more)

### Community 14 - "refusal_code.py"
Cohesion: 0.08
Nodes (11): SEInvalidRefusalCatalogException, SERefusalCatalogInvalidEntries, SERefusalCatalogUnreadable, SEInvalidRefusalCodeException, SERefusalCodeInvalidActionKey, SERefusalCodeInvalidCode, SERefusalCodeInvalidReason, SERefusalCodeInvalidReference (+3 more)

### Community 15 - "problem/exceptions/__init__.py"
Cohesion: 0.09
Nodes (15): SEInvalidProblemDetailsException, SEProblemDetailsInvalidCode, SEProblemDetailsInvalidDetail, SEProblemDetailsInvalidStatus, SEProblemDetailsInvalidTitle, SEInvalidProblemException, SEProblemInvalidAction, SEProblemInvalidCode (+7 more)

### Community 16 - "devops_agent_run.py"
Cohesion: 0.11
Nodes (20): SEDevOpsAgentRunInvalidApprovedFirstTime, SEDevOpsAgentRunInvalidCandidatesRejected, SEDevOpsAgentRunInvalidCostUsd, SEDevOpsAgentRunInvalidCustomerRef, SEDevOpsAgentRunInvalidFirstCandidatePassed, SEDevOpsAgentRunInvalidInputTokens, SEDevOpsAgentRunInvalidOutputTokens, SEDevOpsAgentRunInvalidReads (+12 more)

### Community 17 - "CompanyId"
Cohesion: 0.08
Nodes (12): OpaqueId, EventEnvelope, IdempotencyKey, CompanyId, SECompanyIdInvalidValue, SEInvalidCompanyIdException, SEInvalidRecordIdException, SERecordIdInvalidValue (+4 more)

### Community 19 - "masking/exceptions/__init__.py"
Cohesion: 0.08
Nodes (9): SEInvalidMaskingCatalogException, SEMaskingCatalogInvalidCountries, SEMaskingCatalogInvalidMask, SEMaskingCatalogUnreadable, SEInvalidMaskingRulesException, SEMaskingRulesInvalidPersonalDataFields, SEMaskingRulesInvalidSecretFields, SEMaskingRulesInvalidTextPatterns (+1 more)

### Community 20 - "GithubAppConfig"
Cohesion: 0.12
Nodes (9): SEGithubAppConfigInvalidApiUrl, SEGithubAppConfigInvalidAppId, SEGithubAppConfigInvalidInstallationId, SEGithubAppConfigInvalidOwner, SEGithubAppConfigInvalidPrivateKeyKey, SEGithubAppConfigInvalidRepository, SEGithubAppConfigInvalidTimeoutS, SEInvalidGithubAppConfigException (+1 more)

### Community 21 - "McpServerEntry"
Cohesion: 0.09
Nodes (8): SEInvalidMcpConfigException, SEMcpConfigInvalidMcpServers, McpConfig, SEInvalidMcpServerEntryException, SEMcpServerEntryInvalidHeaders, SEMcpServerEntryInvalidType, SEMcpServerEntryInvalidUrl, McpServerEntry

### Community 22 - "company_snapshot.py"
Cohesion: 0.11
Nodes (9): CompanySnapshot, SECompanySnapshotInvalidCompanyId, SECompanySnapshotInvalidCountry, SECompanySnapshotInvalidEvents, SECompanySnapshotInvalidLogs, SECompanySnapshotInvalidMetrics, SECompanySnapshotInvalidRecords, SECompanySnapshotInvalidSectors (+1 more)

### Community 23 - "github_advisory/exceptions/__init__.py"
Cohesion: 0.09
Nodes (8): SEGithubAdvisoryDraftInvalidDescription, SEGithubAdvisoryDraftInvalidSummary, SEInvalidGithubAdvisoryDraftException, SEGithubAdvisoryInvalidGhsaId, SEGithubAdvisoryInvalidHtmlUrl, SEInvalidGithubAdvisoryException, GithubAdvisoryDraft, GithubAdvisory

### Community 24 - "paid_call.py"
Cohesion: 0.13
Nodes (9): SEInvalidPaidCallException, SEPaidCallInvalidCompanyId, SEPaidCallInvalidConnector, SEPaidCallInvalidEstimatedCost, SEPaidCallInvalidFeature, SEPaidCallInvalidLegalDuty, SEPaidCallInvalidModule, SEPaidCallInvalidUserId (+1 more)

### Community 25 - "CopiesConfig"
Cohesion: 0.13
Nodes (8): CopiesConfig, SECopiesConfigInvalidAuditPath, SECopiesConfigInvalidCopiesDir, SECopiesConfigInvalidHdsCertifiedPath, SECopiesConfigInvalidHealthDataSectors, SECopiesConfigInvalidMaskingCatalogPath, SECopiesConfigInvalidSourceDir, SEInvalidCopiesConfigException

### Community 26 - "user_context.py"
Cohesion: 0.11
Nodes (8): SEInvalidRequestContextException, SERequestContextInvalidRequestId, SERequestContextInvalidUser, RequestContext, SEInvalidUserContextException, SEUserContextInvalidCompanyId, SEUserContextInvalidUserId, UserContext

### Community 27 - "ConfigSection"
Cohesion: 0.09
Nodes (7): ConfigSection, SEConfigSectionInvalidKey, SEInvalidConfigSectionException, SEInvalidPlatformConfigException, SEPlatformConfigInvalidErrorCodesPath, SEPlatformConfigInvalidPublicPaths, PlatformConfig

### Community 28 - "run_cost.py"
Cohesion: 0.12
Nodes (7): SEInvalidRunCostException, SERunCostInvalidCostEur, SERunCostInvalidRequest, SERunCostInvalidRunId, SERunCostInvalidTurns, SERunCostInvalidWorkKind, RunCost

### Community 29 - "rule_version.py"
Cohesion: 0.13
Nodes (6): SEInvalidRuleVersionException, SERuleVersionEndsBeforeStart, SERuleVersionInvalidValidFrom, SERuleVersionInvalidValidTo, SERuleVersionInvalidValue, RuleVersion

### Community 30 - "Money"
Cohesion: 0.11
Nodes (6): SEInvalidMoneyException, SEMoneyCurrencyMismatch, SEMoneyInvalidAmount, SEMoneyInvalidCurrency, Money, Settlement

### Community 31 - "triage.py"
Cohesion: 0.15
Nodes (13): SEInvalidTriageException, SETriageAcknowledgeAfterResolve, SETriageAmbiguousResolution, SETriageInvalidAcknowledgeBy, SETriageInvalidPriority, SETriageInvalidResolveAtNextRelease, SETriageInvalidResolveBy, SETriageInvalidSeverity (+5 more)

### Community 32 - "request_item.py"
Cohesion: 0.15
Nodes (13): SEInvalidRequestItemException, SERequestItemInvalidCaseState, SERequestItemInvalidCompany, SERequestItemInvalidExamples, SERequestItemInvalidIssue, SERequestItemInvalidKind, SERequestItemInvalidPrivate, SERequestItemInvalidReference (+5 more)

### Community 33 - "request_budget.py"
Cohesion: 0.13
Nodes (6): SEInvalidRequestBudgetException, SERequestBudgetInvalidAmountEur, SERequestBudgetInvalidRequest, SERequestBudgetInvalidSetAt, SERequestBudgetInvalidSetBy, RequestBudget

### Community 34 - "read.py"
Cohesion: 0.12
Nodes (11): ReadTarget, WorkKind, WriteKind, SEInvalidReadRequestException, SEReadRequestInvalidReference, SEReadRequestInvalidRepository, SEReadRequestInvalidRequest, SEReadRequestInvalidRunCustomerRef (+3 more)

### Community 36 - "codes"
Cohesion: 0.07
Nodes (26): codes, INVALID-INPUT-01, OPERATION-NOT-SUPPORTED-01, SERVICE-FAILURE-01, SITE-CLOSE-01, UNEXPECTED-ERROR-01, action, reference (+18 more)

### Community 37 - "SEInvalidEventEnvelopeException"
Cohesion: 0.13
Nodes (6): SEEventEnvelopeInvalidCompanyId, SEEventEnvelopeInvalidEventId, SEEventEnvelopeInvalidEventType, SEEventEnvelopeInvalidOccurredAt, SEEventEnvelopeInvalidPayload, SEInvalidEventEnvelopeException

### Community 38 - "ListPage"
Cohesion: 0.15
Nodes (6): SEInvalidListPageException, SEListPageInvalidFacets, SEListPageInvalidItems, SEListPageInvalidNextCursor, SEListPageInvalidTotal, ListPage

### Community 39 - "audit_entry.py"
Cohesion: 0.16
Nodes (10): SEAuditEntryInvalidActor, SEAuditEntryInvalidAt, SEAuditEntryInvalidDecision, SEAuditEntryInvalidEntryId, SEAuditEntryInvalidKind, SEAuditEntryInvalidRepository, SEAuditEntryInvalidRequest, SEAuditEntryInvalidRunId (+2 more)

### Community 40 - "audit_page.py"
Cohesion: 0.14
Nodes (6): AuditPage, SEAuditPageInvalidEntries, SEAuditPageInvalidLimit, SEAuditPageInvalidOffset, SEAuditPageInvalidTotal, SEInvalidAuditPageException

### Community 42 - "user_ticket_item.py"
Cohesion: 0.14
Nodes (6): SEInvalidUserTicketItemException, SEUserTicketItemInvalidComponentLabel, SEUserTicketItemInvalidIssue, SEUserTicketItemInvalidReporters, SEUserTicketItemInvalidState, UserTicketItem

### Community 43 - "StoreConfig"
Cohesion: 0.14
Nodes (5): SEInvalidStoreConfigException, SEStoreConfigInvalidAuditPath, SEStoreConfigInvalidRightsPath, SEStoreConfigInvalidRunsPath, StoreConfig

### Community 45 - "devops_agent_read.py"
Cohesion: 0.13
Nodes (5): DevOpsAgentRead, SEDevOpsAgentReadInvalidCustomerRef, SEDevOpsAgentReadInvalidReference, SEDevOpsAgentReadInvalidTarget, SEInvalidDevOpsAgentReadException

### Community 46 - "github_issue/exceptions/__init__.py"
Cohesion: 0.13
Nodes (5): SEGithubIssueDraftInvalidBody, SEGithubIssueDraftInvalidLabels, SEGithubIssueDraftInvalidTitle, SEInvalidGithubIssueDraftException, GithubIssueDraft

### Community 47 - "masked_copy.py"
Cohesion: 0.17
Nodes (11): SEInvalidMaskedCopyException, SEMaskedCopyContentNotReady, SEMaskedCopyInvalidCompanyId, SEMaskedCopyInvalidCountry, SEMaskedCopyInvalidEvents, SEMaskedCopyInvalidLogs, SEMaskedCopyInvalidMetrics, SEMaskedCopyInvalidRecords (+3 more)

### Community 48 - "ContextConfig"
Cohesion: 0.17
Nodes (6): ContextConfig, SEContextConfigInvalidCompanyHeader, SEContextConfigInvalidPublicPaths, SEContextConfigInvalidRequestHeader, SEContextConfigInvalidUserHeader, SEInvalidContextConfigException

### Community 49 - "triage_summary.py"
Cohesion: 0.14
Nodes (6): TriageState, SEInvalidTriageSummaryException, SETriageSummaryInvalidPriority, SETriageSummaryInvalidSeverity, SETriageSummaryInvalidState, TriageSummary

### Community 51 - "user_feature_item.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureItemException, SEUserFeatureItemInvalidIssue, SEUserFeatureItemInvalidLabel, SEUserFeatureItemInvalidState, SEUserFeatureItemInvalidTicket

### Community 52 - "BudgetsConfig"
Cohesion: 0.17
Nodes (5): BudgetsConfig, SEBudgetsConfigInvalidDefaultTurnLimit, SEBudgetsConfigInvalidTurnLimits, SEBudgetsConfigInvalidWarningThresholdsPct, SEInvalidBudgetsConfigException

### Community 53 - "IntakeConfig"
Cohesion: 0.20
Nodes (9): SEIntakeConfigInvalidHdsCertifiedModelPath, SEIntakeConfigInvalidHealthSectors, SEIntakeConfigInvalidRecordsDir, SEIntakeConfigInvalidRetryBaseWaitMs, SEIntakeConfigInvalidSanitiserCatalogPath, SEIntakeConfigInvalidSecretsDir, SEIntakeConfigInvalidSecurityTermsPath, SEInvalidIntakeConfigException (+1 more)

### Community 54 - "company_profile.py"
Cohesion: 0.15
Nodes (5): CompanyProfile, SECompanyProfileInvalidCompanyId, SECompanyProfileInvalidCountry, SECompanyProfileInvalidSectors, SEInvalidCompanyProfileException

### Community 55 - "SEInvalidReachException"
Cohesion: 0.15
Nodes (5): SEInvalidReachException, SEReachInvalidCompanies, SEReachInvalidUsers, SEReachInvalidVotes, Reach

### Community 56 - "user_feature.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserFeatureException, SEUserFeatureInvalidIssue, SEUserFeatureInvalidLabel, SEUserFeatureInvalidTicket, UserFeature

### Community 57 - "user_ticket.py"
Cohesion: 0.15
Nodes (5): SEInvalidUserTicketException, SEUserTicketInvalidComponentLabel, SEUserTicketInvalidIssue, SEUserTicketInvalidReporters, UserTicket

### Community 58 - "triage_creation.py"
Cohesion: 0.15
Nodes (5): SEInvalidTriageCreationException, SETriageCreationInvalidPriority, SETriageCreationInvalidSeverity, SETriageCreationInvalidTicket, TriageCreation

### Community 59 - "error_code_entry_exceptions.py"
Cohesion: 0.16
Nodes (5): SEErrorCodeEntryInvalidAction, SEErrorCodeEntryInvalidReference, SEErrorCodeEntryInvalidTitle, SEErrorCodeEntryInvalidWhy, SEInvalidErrorCodeEntryException

### Community 61 - "record_ref.py"
Cohesion: 0.19
Nodes (5): SEInvalidRecordRefException, SERecordRefInvalidCompanyId, SERecordRefInvalidRecordId, SERecordRefInvalidRecordType, RecordRef

### Community 62 - "quality_report.py"
Cohesion: 0.19
Nodes (7): SEInvalidQualityReportException, SEQualityReportInvalidEnough, SEQualityReportInvalidMessage, SEQualityReportInvalidOverall, SEQualityReportInvalidPeriodFrom, SEQualityReportInvalidPeriodTo, SEQualityReportInvalidPerKind

### Community 63 - "sanitiser_catalog.py"
Cohesion: 0.19
Nodes (5): SEInvalidSanitiserCatalogException, SESanitiserCatalogInvalidPatterns, SESanitiserCatalogInvalidReplacement, SESanitiserCatalogUnreadable, SanitiserCatalog

### Community 65 - "audit_query.py"
Cohesion: 0.22
Nodes (8): SEAuditQueryInvalidKind, SEAuditQueryInvalidLimit, SEAuditQueryInvalidOffset, SEAuditQueryInvalidRequest, SEAuditQueryInvalidRunId, SEAuditQueryInvalidSince, SEAuditQueryInvalidUntil, SEInvalidAuditQueryException

### Community 68 - "ServiceHealthState"
Cohesion: 0.14
Nodes (4): ServiceHealthState, SEInvalidServiceHealthException, SEServiceHealthInvalidStatus, ServiceHealth

### Community 69 - "user_ticket_detail.py"
Cohesion: 0.22
Nodes (8): SEInvalidUserTicketDetailException, SEUserTicketDetailFeatureMismatch, SEUserTicketDetailInvalidComponentLabel, SEUserTicketDetailInvalidFeature, SEUserTicketDetailInvalidIssue, SEUserTicketDetailInvalidReporters, SEUserTicketDetailInvalidState, SEUserTicketDetailInvalidTriage

### Community 71 - "devops_config.py"
Cohesion: 0.18
Nodes (4): DevOpsConfig, SEDevOpsConfigInvalidStore, SEDevOpsConfigInvalidTriageTargets, SEInvalidDevOpsConfigException

### Community 72 - "rights_decision_exceptions.py"
Cohesion: 0.16
Nodes (4): SEInvalidRightsDecisionException, SERightsDecisionInconsistent, SERightsDecisionInvalidAllowed, SERightsDecisionInvalidReason

### Community 73 - "devops_agent_write.py"
Cohesion: 0.17
Nodes (4): DevOpsAgentWrite, SEDevOpsAgentWriteInvalidKind, SEDevOpsAgentWriteInvalidReference, SEInvalidDevOpsAgentWriteException

### Community 74 - "SEGithubInstallationTokenInvalidExpiresAt"
Cohesion: 0.17
Nodes (4): SEGithubInstallationTokenInvalidExpiresAt, SEGithubInstallationTokenInvalidToken, SEInvalidGithubInstallationTokenException, GithubInstallationToken

### Community 75 - "SEInvalidRefreshRequestException"
Cohesion: 0.17
Nodes (4): SEInvalidRefreshRequestException, SERefreshRequestInvalidCompanyId, SERefreshRequestInvalidRunId, RefreshRequest

### Community 76 - "intake_receipt.py"
Cohesion: 0.17
Nodes (4): SEIntakeReceiptInvalidReference, SEIntakeReceiptInvalidStatus, SEInvalidIntakeReceiptException, IntakeReceipt

### Community 77 - "triage_time_left.py"
Cohesion: 0.16
Nodes (4): SEInvalidTriageTimeLeftException, SETriageTimeLeftInvalidAcknowledgeLeftS, SETriageTimeLeftInvalidResolveLeftS, TriageTimeLeft

### Community 78 - "health_status.py"
Cohesion: 0.16
Nodes (4): HealthState, SEHealthStatusInvalidStatus, SEInvalidHealthStatusException, HealthStatus

### Community 80 - "stand_in_request.py"
Cohesion: 0.16
Nodes (6): HttpMethod, SEInvalidStandInRequestException, SEStandInRequestInvalidBody, SEStandInRequestInvalidHeaders, SEStandInRequestInvalidMethod, SEStandInRequestInvalidPath

### Community 82 - "synthetic/exceptions/__init__.py"
Cohesion: 0.26
Nodes (7): SEInvalidSyntheticCatalogException, SESyntheticCatalogInvalidCompanyWords, SESyntheticCatalogInvalidEmailDomain, SESyntheticCatalogInvalidFirstNames, SESyntheticCatalogInvalidLastNames, SESyntheticCatalogInvalidSectors, SESyntheticCatalogUnreadable

### Community 83 - "security_term_catalog.py"
Cohesion: 0.21
Nodes (4): SEInvalidSecurityTermCatalogException, SESecurityTermCatalogInvalidTerms, SESecurityTermCatalogUnreadable, SecurityTermCatalog

### Community 85 - "UserFeatureItem"
Cohesion: 0.19
Nodes (6): FeatureState, ReadView, TicketState, TriageSeverity, TriageState, UserFeatureItem

### Community 86 - "read/exceptions/__init__.py"
Cohesion: 0.26
Nodes (6): SEInvalidReadIssueException, SEReadIssueInvalidHtmlUrl, SEReadIssueInvalidId, SEReadIssueInvalidLabels, SEReadIssueInvalidNumber, SEReadIssueInvalidUpdatedAt

### Community 87 - "kpi_figure.py"
Cohesion: 0.26
Nodes (6): SEInvalidKpiFigureException, SEKpiFigureInvalidEnough, SEKpiFigureInvalidName, SEKpiFigureInvalidSampleSize, SEKpiFigureInvalidUnit, SEKpiFigureInvalidValue

### Community 88 - "request_costs.py"
Cohesion: 0.26
Nodes (6): SEInvalidRequestCostsException, SERequestCostsInvalidKinds, SERequestCostsInvalidRequest, SERequestCostsInvalidRuns, SERequestCostsInvalidTotalEur, SERequestCostsTotalMismatch

### Community 89 - "SEQualityConfigInvalidMinRuns"
Cohesion: 0.19
Nodes (3): SEInvalidQualityConfigException, SEQualityConfigInvalidMinRuns, QualityConfig

### Community 90 - "contract/exceptions/__init__.py"
Cohesion: 0.23
Nodes (6): SEContractChangeInvalidKind, SEContractChangeInvalidLocation, SEInvalidContractChangeException, SEContractReportInvalidBreakingChanges, SEContractReportInvalidStale, SEInvalidContractReportException

### Community 91 - "SECursorPageInvalidItems"
Cohesion: 0.20
Nodes (3): SECursorPageInvalidItems, SECursorPageInvalidNextCursor, SEInvalidCursorPageException

### Community 92 - "SEGithubSubIssueLinkInvalidSubIssueId"
Cohesion: 0.18
Nodes (3): SEGithubSubIssueLinkInvalidSubIssueId, SEInvalidGithubSubIssueLinkException, GithubSubIssueLink

### Community 95 - "synthetic_company_exceptions.py"
Cohesion: 0.18
Nodes (4): SEInvalidSyntheticCompanyException, SESyntheticCompanyInvalidId, SESyntheticCompanyInvalidName, SESyntheticCompanyInvalidSector

### Community 96 - "RefusalCode"
Cohesion: 0.23
Nodes (4): RefusalCatalog, RefusalCode, PolicyEffect, RefusalReason

### Community 97 - "error_catalog_exceptions.py"
Cohesion: 0.22
Nodes (4): SEErrorCatalogInvalidCodes, SEErrorCatalogUnknownCode, SEErrorCatalogUnreadable, SEInvalidErrorCatalogException

### Community 98 - "bug_or_feature_request.py"
Cohesion: 0.29
Nodes (5): SEBugOrFeatureRequestInvalidCompany, SEBugOrFeatureRequestInvalidKind, SEBugOrFeatureRequestInvalidReporter, SEBugOrFeatureRequestInvalidText, SEInvalidBugOrFeatureRequestException

### Community 99 - "SEGithubIssueQueryInvalidLabel"
Cohesion: 0.16
Nodes (3): SEGithubIssueQueryInvalidLabel, SEInvalidGithubIssueQueryException, GithubIssueQuery

### Community 100 - "mask_region.py"
Cohesion: 0.29
Nodes (5): SEInvalidMaskRegionException, SEMaskRegionInvalidHeightPx, SEMaskRegionInvalidWidthPx, SEMaskRegionInvalidXPx, SEMaskRegionInvalidYPx

### Community 101 - "request_status.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestStatusException, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease

### Community 103 - "intake_submission.py"
Cohesion: 0.29
Nodes (5): SEIntakeSubmissionInvalidCompanySectors, SEIntakeSubmissionInvalidExamples, SEIntakeSubmissionInvalidSecurity, SEIntakeSubmissionInvalidSubmissionId, SEInvalidIntakeSubmissionException

### Community 104 - "copy_summary.py"
Cohesion: 0.29
Nodes (5): SECopySummaryInvalidCompanyId, SECopySummaryInvalidRefreshedAt, SECopySummaryInvalidRunId, SECopySummaryInvalidState, SEInvalidCopySummaryException

### Community 106 - "kind_quality.py"
Cohesion: 0.29
Nodes (5): SEInvalidKindQualityException, SEKindQualityInvalidFigures, SEKindQualityInvalidKind, SEKindQualityInvalidMessage, SEKindQualityInvalidRunCount

### Community 107 - "request_costs_page.py"
Cohesion: 0.29
Nodes (5): SEInvalidRequestCostsPageException, SERequestCostsPageInvalidItems, SERequestCostsPageInvalidPage, SERequestCostsPageInvalidSize, SERequestCostsPageInvalidTotal

### Community 108 - "ticket_draft.py"
Cohesion: 0.29
Nodes (5): SEInvalidTicketDraftException, SETicketDraftInvalidComponentLabel, SETicketDraftInvalidLabels, SETicketDraftInvalidReference, SETicketDraftInvalidReporter

### Community 109 - "settlement_exceptions.py"
Cohesion: 0.22
Nodes (3): SEInvalidSettlementException, SESettlementInvalidActualCost, SESettlementInvalidReservationId

### Community 112 - "SEDevOpsAgentRunInvalidReleasedAt"
Cohesion: 0.15
Nodes (3): SEDevOpsAgentRunInvalidReleasedAt, SEDevOpsAgentRunInvalidSpecChecksPassed, SEDevOpsAgentRunInvalidUserTicketAt

### Community 114 - "SEBudgetCheckInvalidWithinBudget"
Cohesion: 0.23
Nodes (3): BudgetCheck, SEBudgetCheckInvalidWithinBudget, SEInvalidBudgetCheckException

### Community 118 - "stand_in_route.py"
Cohesion: 0.24
Nodes (5): SEInvalidStandInRouteException, SEStandInRouteInvalidMany, SEStandInRouteInvalidMethod, SEStandInRouteInvalidModel, SEStandInRouteInvalidPath

### Community 121 - "SEInvalidModelException"
Cohesion: 0.23
Nodes (3): SECountryRulesConfigInvalidPacksDir, SEInvalidCountryRulesConfigException, SEInvalidModelException

### Community 122 - "kind_cost.py"
Cohesion: 0.32
Nodes (4): SEInvalidKindCostException, SEKindCostInvalidCostEur, SEKindCostInvalidRuns, SEKindCostInvalidWorkKind

### Community 126 - "stand_in/exceptions/__init__.py"
Cohesion: 0.31
Nodes (4): SEStandInServerError, SEStandInServerNoEmptyValueError, SEStandInServerNotStartedError, SEStandInServerUnknownRouteError

### Community 128 - "synthetic_user_exceptions.py"
Cohesion: 0.25
Nodes (5): SEInvalidSyntheticUserException, SESyntheticUserInvalidCompanyId, SESyntheticUserInvalidEmail, SESyntheticUserInvalidId, SESyntheticUserInvalidName

### Community 131 - "SEInvalidStandInAnswerException"
Cohesion: 0.27
Nodes (4): SEInvalidStandInAnswerException, SEStandInAnswerInvalidBody, SEStandInAnswerInvalidHeaders, SEStandInAnswerInvalidStatus

### Community 133 - "UserTicketLabel"
Cohesion: 0.33
Nodes (3): UserFeatureLabel, UserLabel, UserTicketLabel

## Knowledge Gaps
- **165 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `FrozenErpModel` connect `pydantic` to `RefusalCode`, `Problem`, `event_envelope.py`, `refusal_code.py`, `health_status.py`, `problem/exceptions/__init__.py`, `CompanyId`, `rule_version.py`, `SEBudgetCheckInvalidWithinBudget`, `paid_call.py`, `user_context.py`, `record_ref.py`, `Money`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 3 inferred relationships involving `DevOpsAgentRun` (e.g. with `DevOpsAgentRead` and `WorkKind`) actually correct?**
  _`DevOpsAgentRun` has 3 INFERRED edges - model-reasoned connections that need verification._
- **Should `enum` be split into smaller, more focused modules?**
  _Cohesion score 0.05028305028305028 - nodes in this community are weakly interconnected._
- **Why does `DevOpsAgentRun` connect `DevOpsAgentRun` to `read.py`, `devops_agent_write.py`, `devops_agent_read.py`, `devops_agent_run.py`, `SEDevOpsAgentRunInvalidReleasedAt`, `SEDevOpsAgentRunInvalidEndedAt`?**
  _High betweenness centrality (0.021) - this node is a cross-community bridge._
- **Should `erp_models/exceptions/__init__.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06015037593984962 - nodes in this community are weakly interconnected._
- **Why does `KpiFigure` connect `KpiFigure` to `kind_quality.py`, `QualityReport`, `KindQuality`, `kpi_figure.py`, `quality_report.py`?**
  _High betweenness centrality (0.018) - this node is a cross-community bridge._
- **Should `budget_status.py` be split into smaller, more focused modules?**
  _Cohesion score 0.05194805194805195 - nodes in this community are weakly interconnected._