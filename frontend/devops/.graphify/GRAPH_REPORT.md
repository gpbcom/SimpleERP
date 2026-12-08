# Graph Report - devops

## Corpus Check
- 280 files · ~71,431 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1904 nodes · 3759 edges · 89 communities (86 shown, 3 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 73 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- CandidateVerificationView.vue
- AgentRightsView.vue
- AgentWorkersView.vue
- routes.ts
- AgentTeamList.vue
- WorkerHandoffsListView.vue
- RepairCyclesView.vue
- AggregatedList.vue
- WorkListView.vue
- WorkScreenFrame.vue
- VerificationsListView.vue
- RunResumeView.vue
- intakeClient.ts
- WorkContractsListView.vue
- AgentCostsView.vue
- AgentRolesListView.vue
- RunCheckpointsListView.vue
- ReportBugView.vue
- DraftPullRequestView.vue
- ContractBody.vue
- VulnerabilityCasesListView.vue
- agentTeamClient.ts
- ApprovalsView.vue
- workTypes.ts
- TriagesListView.vue
- AgentQualityView.vue
- ApprovalTable.vue
- UserTicketView.vue
- ScreenshotMasker.vue
- triagesTypes.ts
- RequestFeatureView.vue
- useScreenState.ts
- TriageBoardView.vue
- createDevopsI18n.ts
- VulnerabilityCaseView.vue
- agentTeamActions.ts
- useIntegrationText.ts
- useContractApproval.ts
- vulnerabilityCasesTypes.ts
- VulnerabilityCase
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- useWorkContract.ts
- HandoffContent.vue
- WorkerHandoffView.vue
- TriageBadges.vue
- IntegrationView.vue
- SpecsFeatureView.vue
- compilerOptions
- FacetPanel.vue
- t
- TriageFacets.vue
- TriageListTable.vue
- VulnerabilityCaseFacets.vue
- vue
- revisionClient.ts
- duplicates.ts
- triageList.ts
- RevisionsView.vue
- AppShell.vue
- VulnerabilityCaseActions.vue
- HandoffActions.vue
- VulnerabilityCaseListTable.vue
- vulnerabilityCaseList.ts
- IntakeClient
- SpecChecksView.vue
- OfflineNotice.vue
- useAgentTeamList.ts
- FixPullRequestView.vue
- currentRoles.ts
- pinia
- useLoadProgress
- IntegrationPicks.vue
- SpecPullRequestView.vue
- SeveritySelect.vue
- createDevopsApp.ts
- createVulnerabilityCasesClient
- DuplicateRow.vue
- FormField.vue
- CommitId.vue
- intakeError.ts
- createRevisionClient
- createDuplicatesClient
- LoadProgress.vue
- VulnerabilityCaseHeader.vue
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 120 edges
2. `i18nKey` - 64 edges
3. `vue-router` - 47 edges
4. `useCurrentRolesStore` - 21 edges
5. `@simpleerp/api-client` - 19 edges
6. `post()` - 17 edges
7. `useScreenState()` - 16 edges
8. `compilerOptions` - 16 edges
9. `compilerOptions` - 16 edges
10. `VulnerabilityCase` - 15 edges

## Surprising Connections (you probably didn't know these)
- `useVulnerabilityCaseStore` --indirect_call--> `confirm()`  [INFERRED]
  src/stores/vulnerabilityCase/vulnerabilityCase.ts → src/views/triageBoard/TriageBoardView.vue
- `stop()` --calls--> `stopRun()`  [EXTRACTED]
  src/views/agentTeam/integration/IntegrationView.vue → src/api/agentTeam/agentTeamActions.ts
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → src/components/shared/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (89 total, 3 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.05
Nodes (51): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, @eslint/js@*, eslint-plugin-vue@*, globals@*, jsdom@* (+43 more)

### Community 1 - "CandidateVerificationView.vue"
Cohesion: 0.06
Nodes (41): fetchVerification(), DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet (+33 more)

### Community 2 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 3 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, act(), acting, canAct, locked, offline, onStopRun() (+29 more)

### Community 4 - "routes.ts"
Cohesion: 0.08
Nodes (28): vue-router, columns, facets, kpis, columns, facets, kpis, intakeRoutes (+20 more)

### Community 5 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (39): activeView, AgentTeamAction, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView() (+31 more)

### Community 6 - "WorkerHandoffsListView.vue"
Cohesion: 0.07
Nodes (37): fetchHandoffs(), HandoffState, WorkerHandoff, actions, columns, savedViews, actions, columns (+29 more)

### Community 7 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 8 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (35): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount, busy (+27 more)

### Community 9 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 10 - "WorkScreenFrame.vue"
Cohesion: 0.06
Nodes (27): workClient, props, resolvedTone, STATE_TONES, i18n, route, i18n, id (+19 more)

### Community 11 - "VerificationsListView.vue"
Cohesion: 0.10
Nodes (33): fetchVerifications(), Verification, VerificationState, CountChartItem, KpiItem, AgentRolesListModel, RunCheckpointsListModel, AgentTeamFacet (+25 more)

### Community 12 - "RunResumeView.vue"
Cohesion: 0.07
Nodes (32): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+24 more)

### Community 13 - "intakeClient.ts"
Cohesion: 0.10
Nodes (30): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), RETRIED_STATUSES, toBase64() (+22 more)

### Community 14 - "WorkContractsListView.vue"
Cohesion: 0.09
Nodes (28): fetchContracts(), ContractState, AgentTeamView, FacetField, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 15 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 16 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (26): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+18 more)

### Community 17 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (25): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+17 more)

### Community 18 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 19 - "DraftPullRequestView.vue"
Cohesion: 0.10
Nodes (23): t, t, props, t, tone, DraftCommand, DraftContext, DraftProblem (+15 more)

### Community 20 - "ContractBody.vue"
Cohesion: 0.09
Nodes (25): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+17 more)

### Community 21 - "VulnerabilityCasesListView.vue"
Cohesion: 0.07
Nodes (28): busy, canCreate, chooseView(), clearFilters(), creating, creationFailed, empty, FACETS (+20 more)

### Community 22 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (29): fetchHandoff(), fetchIntegration(), list(), ofRun(), one(), ProblemValues, resolveBaseUrl(), scalarValues() (+21 more)

### Community 23 - "ApprovalsView.vue"
Cohesion: 0.09
Nodes (17): ApprovalClient, approvalClient, ApprovalClientOptions, createApprovalClient(), attempt(), send(), ApprovalQueue, SpecChecksState (+9 more)

### Community 24 - "workTypes.ts"
Cohesion: 0.12
Nodes (22): WorkClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction, RootCause (+14 more)

### Community 25 - "TriagesListView.vue"
Cohesion: 0.08
Nodes (25): allowed, busy, chooseView(), clearFilters(), editFailed, empty, FACETS, i18n (+17 more)

### Community 26 - "AgentQualityView.vue"
Cohesion: 0.09
Nodes (22): @simpleerp/api-client, AgentQualityClient, agentQualityClient, AgentQualityClientOptions, createAgentQualityClient(), attempt(), call(), KindQuality (+14 more)

### Community 27 - "ApprovalTable.vue"
Cohesion: 0.09
Nodes (18): order, props, t, comment, emit, props, t, columns (+10 more)

### Community 28 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 29 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 30 - "triagesTypes.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire (+6 more)

### Community 31 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 32 - "useScreenState.ts"
Cohesion: 0.15
Nodes (17): fetchCheckpoint(), fetchRuns(), RunFailure, failureOf(), LIVE, RunResume, useRunResume(), apply() (+9 more)

### Community 33 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (18): i18n, { online }, Connection, useConnection(), actionsDisabled, COLUMNS, confirm(), errorCode (+10 more)

### Community 34 - "createDevopsI18n.ts"
Cohesion: 0.11
Nodes (17): i18n, emit, i18n, Catalogue, DevopsI18n, flatten(), i18nKey, LANGUAGES (+9 more)

### Community 35 - "VulnerabilityCaseView.vue"
Cohesion: 0.10
Nodes (16): advisory, canPublish, { current, versions, status, refusal, pending }, disabled, disclosureFlag, flagOf(), i18n, loading (+8 more)

### Community 36 - "agentTeamActions.ts"
Cohesion: 0.18
Nodes (19): abandonRun(), askDraftChanges(), clearBlocker(), followDraft(), moveRun(), post(), refuseContract(), rerunRun() (+11 more)

### Community 37 - "useIntegrationText.ts"
Cohesion: 0.15
Nodes (13): IntegrationResource, Conflict, locale, props, t, time, t, stateLabel() (+5 more)

### Community 38 - "useContractApproval.ts"
Cohesion: 0.18
Nodes (15): approveContract(), fetchApprovals(), ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES (+7 more)

### Community 39 - "vulnerabilityCasesTypes.ts"
Cohesion: 0.18
Nodes (11): VulnerabilityCaseCreation, VulnerabilityCaseFacets, VulnerabilityCasePage, VulnerabilityCasePageWire, VulnerabilityCaseQuery, VulnerabilityCasesClientOptions, VulnerabilityCaseVersion, VulnerabilityCaseVersionWire (+3 more)

### Community 40 - "VulnerabilityCase"
Cohesion: 0.22
Nodes (9): VulnerabilityCasesClient, VulnerabilityCase, VulnerabilityCaseChange, VulnerabilityCaseFix, VulnerabilityDeadline, refusalOf(), useVulnerabilityCaseStore, VulnerabilityCaseStatus (+1 more)

### Community 41 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 42 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 43 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 44 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 45 - "useWorkContract.ts"
Cohesion: 0.18
Nodes (14): fetchContract(), ScreenStateName, ContractContext, ContractRecord, ContractState, Criterion, FINAL_STATES, Flag (+6 more)

### Community 46 - "HandoffContent.vue"
Cohesion: 0.15
Nodes (15): checkColumns, checkRows, commitColumns, commitRows, i18n, props, t(), BADGE_TONES (+7 more)

### Community 47 - "WorkerHandoffView.vue"
Cohesion: 0.16
Nodes (12): stopRun(), act(), failed, handoffId, i18n, loadedState, maintainer, onClear() (+4 more)

### Community 48 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 49 - "IntegrationView.vue"
Cohesion: 0.13
Nodes (14): busy, canAct, code, finished, IntegrationContext, item, refusals, rolesWaiting (+6 more)

### Community 50 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 51 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 52 - "FacetPanel.vue"
Cohesion: 0.16
Nodes (11): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+3 more)

### Community 53 - "t"
Cohesion: 0.20
Nodes (14): t(), chips, groups, orderOf(), resultCount, valueLabel(), viewLabel(), byState (+6 more)

### Community 54 - "TriageFacets.vue"
Cohesion: 0.16
Nodes (10): button, close(), closeButton, emit, i18n, onKey(), open, phone (+2 more)

### Community 55 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (11): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+3 more)

### Community 56 - "VulnerabilityCaseFacets.vue"
Cohesion: 0.16
Nodes (10): button, close(), closeButton, emit, i18n, onKey(), open, phone (+2 more)

### Community 57 - "vue"
Cohesion: 0.17
Nodes (9): vue, height, max, props, summary, i18n, items, props (+1 more)

### Community 58 - "revisionClient.ts"
Cohesion: 0.21
Nodes (9): RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision, RevisionComment, RevisionPage, RevisionRound (+1 more)

### Community 59 - "duplicates.ts"
Cohesion: 0.28
Nodes (7): DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer, FiledRequest, DuplicatesStatus

### Community 60 - "triageList.ts"
Cohesion: 0.17
Nodes (11): TriageView, i18n, items, props, FACETS, TRANSITIONS, TriageChip, TriageFacet (+3 more)

### Community 61 - "RevisionsView.vue"
Cohesion: 0.15
Nodes (6): failed, i18n, replaced, roles, sending, typed

### Community 62 - "AppShell.vue"
Cohesion: 0.18
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 63 - "VulnerabilityCaseActions.vue"
Cohesion: 0.18
Nodes (10): canClose, canConfirm, canFix, emit, form, i18n, open, props (+2 more)

### Community 64 - "HandoffActions.vue"
Cohesion: 0.20
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 65 - "VulnerabilityCaseListTable.vue"
Cohesion: 0.18
Nodes (7): VulnerabilityCaseState, COLUMNS, emit, i18n, props, showPlaceholders, TONES

### Community 66 - "vulnerabilityCaseList.ts"
Cohesion: 0.20
Nodes (9): VulnerabilityCaseView, cell(), EXPORT_COLUMNS, FACETS, useVulnerabilityCaseListStore, VulnerabilityCaseChip, VulnerabilityCaseFacet, VulnerabilityCaseKpi (+1 more)

### Community 67 - "IntakeClient"
Cohesion: 0.27
Nodes (5): IntakeClient, IntakeInput, IntakeReceipt, RequestItem, TicketDraft

### Community 68 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 69 - "OfflineNotice.vue"
Cohesion: 0.20
Nodes (6): narrow, t, online, props, t, useSharedText()

### Community 70 - "useAgentTeamList.ts"
Cohesion: 0.20
Nodes (4): AGENT_TEAM_PAGE_SIZE, AgentTeamListModel, AgentTeamListState, useAgentTeamList()

### Community 71 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 72 - "currentRoles.ts"
Cohesion: 0.36
Nodes (5): fetchCurrentRoles(), MeAnswer, requireRole(), routes, useCurrentRolesStore

### Community 73 - "pinia"
Cohesion: 0.25
Nodes (8): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia

### Community 74 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 75 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 76 - "SpecPullRequestView.vue"
Cohesion: 0.25
Nodes (3): i18n, id, route

### Community 77 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 78 - "createDevopsApp.ts"
Cohesion: 0.43
Nodes (4): createDevopsApp(), createDevopsI18n(), pickLanguage(), createDevopsRouter()

### Community 79 - "createVulnerabilityCasesClient"
Cohesion: 0.40
Nodes (6): createVulnerabilityCasesClient(), attempt(), call(), callCase(), toCase(), toVersion()

### Community 80 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 81 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 82 - "CommitId.vue"
Cohesion: 0.33
Nodes (4): copied, props, short, t

### Community 83 - "intakeError.ts"
Cohesion: 0.50
Nodes (3): RFC-9457, IntakeErrorKind, IntakeProblem

### Community 84 - "createRevisionClient"
Cohesion: 1.00
Nodes (3): createRevisionClient(), attempt(), send()

### Community 85 - "createDuplicatesClient"
Cohesion: 1.00
Nodes (3): createDuplicatesClient(), attempt(), call()

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 956 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `package.json`, `CandidateVerificationView.vue`, `AgentRightsView.vue`, `AgentWorkersView.vue`, `AgentTeamList.vue`, `WorkerHandoffsListView.vue`, `RepairCyclesView.vue`, `AggregatedList.vue`, `WorkListView.vue`, `WorkScreenFrame.vue`, `VerificationsListView.vue`, `RunResumeView.vue`, `WorkContractsListView.vue`, `AgentCostsView.vue`, `AgentRolesListView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `DraftPullRequestView.vue`, `ContractBody.vue`, `VulnerabilityCasesListView.vue`, `ApprovalsView.vue`, `TriagesListView.vue`, `AgentQualityView.vue`, `ApprovalTable.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `RequestFeatureView.vue`, `useScreenState.ts`, `TriageBoardView.vue`, `createDevopsI18n.ts`, `VulnerabilityCaseView.vue`, `useIntegrationText.ts`, `useContractApproval.ts`, `vulnerabilityCasesTypes.ts`, `VulnerabilityCase`, `TriageRow.vue`, `DuplicatesView.vue`, `useWorkContract.ts`, `HandoffContent.vue`, `WorkerHandoffView.vue`, `TriageBadges.vue`, `IntegrationView.vue`, `SpecsFeatureView.vue`, `FacetPanel.vue`, `TriageFacets.vue`, `TriageListTable.vue`, `VulnerabilityCaseFacets.vue`, `duplicates.ts`, `triageList.ts`, `RevisionsView.vue`, `AppShell.vue`, `VulnerabilityCaseActions.vue`, `HandoffActions.vue`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `OfflineNotice.vue`, `useAgentTeamList.ts`, `FixPullRequestView.vue`, `currentRoles.ts`, `pinia`, `useLoadProgress`, `IntegrationPicks.vue`, `SpecPullRequestView.vue`, `SeveritySelect.vue`, `createDevopsApp.ts`, `DuplicateRow.vue`, `FormField.vue`, `CommitId.vue`, `LoadProgress.vue`, `VulnerabilityCaseHeader.vue`?**
  _High betweenness centrality (0.413) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.05185185185185185 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `createDevopsI18n.ts` to `CandidateVerificationView.vue`, `AgentRightsView.vue`, `AgentWorkersView.vue`, `AgentTeamList.vue`, `WorkerHandoffsListView.vue`, `RepairCyclesView.vue`, `AggregatedList.vue`, `WorkListView.vue`, `WorkScreenFrame.vue`, `VerificationsListView.vue`, `RunResumeView.vue`, `WorkContractsListView.vue`, `AgentCostsView.vue`, `AgentRolesListView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `DraftPullRequestView.vue`, `ContractBody.vue`, `VulnerabilityCasesListView.vue`, `ApprovalsView.vue`, `TriagesListView.vue`, `AgentQualityView.vue`, `ApprovalTable.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `RequestFeatureView.vue`, `useScreenState.ts`, `TriageBoardView.vue`, `VulnerabilityCaseView.vue`, `useIntegrationText.ts`, `vulnerabilityCasesTypes.ts`, `TriageRow.vue`, `DuplicatesView.vue`, `HandoffContent.vue`, `WorkerHandoffView.vue`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `TriageFacets.vue`, `TriageListTable.vue`, `VulnerabilityCaseFacets.vue`, `vue`, `triageList.ts`, `RevisionsView.vue`, `AppShell.vue`, `VulnerabilityCaseActions.vue`, `HandoffActions.vue`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SpecPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`, `VulnerabilityCaseHeader.vue`?**
  _High betweenness centrality (0.084) - this node is a cross-community bridge._
- **Should `CandidateVerificationView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.059932659932659935 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `routes.ts` to `package.json`, `CandidateVerificationView.vue`, `AgentRightsView.vue`, `AgentWorkersView.vue`, `WorkerHandoffsListView.vue`, `RepairCyclesView.vue`, `WorkListView.vue`, `WorkScreenFrame.vue`, `VerificationsListView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `RunCheckpointsListView.vue`, `DraftPullRequestView.vue`, `ContractBody.vue`, `VulnerabilityCasesListView.vue`, `ApprovalsView.vue`, `workTypes.ts`, `UserTicketView.vue`, `VulnerabilityCaseView.vue`, `DuplicatesView.vue`, `WorkerHandoffView.vue`, `IntegrationView.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `AppShell.vue`, `HandoffActions.vue`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `currentRoles.ts`, `pinia`, `SpecPullRequestView.vue`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Should `AgentRightsView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._