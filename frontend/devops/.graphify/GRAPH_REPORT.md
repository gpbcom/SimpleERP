# Graph Report - devops

## Corpus Check
- 311 files · ~83,815 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2209 nodes · 4359 edges · 93 communities (91 shown, 2 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 82 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- AgentRightsView.vue
- workTypes.ts
- AgentWorkersView.vue
- WorkerHandoffView.vue
- routes.ts
- createDevopsI18n.ts
- CandidateVerificationView.vue
- AgentTeamList.vue
- DuplicatesView.vue
- WorkListView.vue
- WorkerHandoffsListView.vue
- FacetPanel.vue
- RepairCyclesView.vue
- VulnerabilityCasesListView.vue
- TriagesListView.vue
- intakeClient.ts
- RequestStatusListView.vue
- AgentCostsView.vue
- WorkContractsListView.vue
- AgentRolesListView.vue
- useWorkContractsList.ts
- IntegrationView.vue
- agentTeamClient.ts
- RunCheckpointsListView.vue
- ReportBugView.vue
- AggregatedList.vue
- DraftPullRequestView.vue
- VotesListView.vue
- ApprovalsView.vue
- ContractBody.vue
- VerificationsListView.vue
- requestStatusTypes.ts
- ErrorMessage.vue
- UserTicketView.vue
- agentTeamActions.ts
- ScreenshotMasker.vue
- VulnerabilityCaseView.vue
- RequestsAssistantView.vue
- requestsAssistant.ts
- RequestFeatureView.vue
- MyRequestsView.vue
- StateBadge.vue
- CustomOfferView.vue
- triagesTypes.ts
- ShippedView.vue
- TriageBoardView.vue
- PublicRequestsView.vue
- useWorkContract.ts
- VulnerabilityCase
- useContractApproval.ts
- useConnection
- requestVoteClient.ts
- TriageRow.vue
- compilerOptions
- compilerOptions
- vulnerabilityCasesTypes.ts
- triageList.ts
- useIntegrationText.ts
- TriageBadges.vue
- compilerOptions
- requestVote.ts
- TriageListTable.vue
- i18nKey
- AgentQualityView.vue
- WorkScreenFrame.vue
- revisionClient.ts
- currentRoles.ts
- vulnerabilityCaseList.ts
- RevisionsView.vue
- @simpleerp/api-client
- VulnerabilityCaseActions.vue
- useRunResumeText.ts
- RunsTable.vue
- VulnerabilityCaseListTable.vue
- BugOrFeatureRequestsView.vue
- SpecChecksView.vue
- DataTable.vue
- usePagedList.ts
- useLoadProgress
- FixPullRequestView.vue
- vue
- IntegrationPicks.vue
- RunActions.vue
- RunResumeView.vue
- SeveritySelect.vue
- pinia
- useRequestStatusStore
- useAgentTeamList
- intakeError.ts
- createRevisionClient
- createAgentQualityClient
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 132 edges
2. `i18nKey` - 72 edges
3. `vue-router` - 49 edges
4. `@simpleerp/api-client` - 25 edges
5. `useCurrentRolesStore` - 24 edges
6. `pinia` - 21 edges
7. `useConnection()` - 19 edges
8. `post()` - 17 edges
9. `KpiItem` - 17 edges
10. `useScreenState()` - 16 edges

## Surprising Connections (you probably didn't know these)
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `chips` --calls--> `t()`  [INFERRED]
  src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → src/components/shared/OfflineBanner.vue
- `groups` --calls--> `t()`  [INFERRED]
  src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → src/components/shared/OfflineBanner.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → src/components/shared/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (93 total, 2 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.05
Nodes (51): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, @eslint/js@*, eslint-plugin-vue@*, globals@*, jsdom@* (+43 more)

### Community 1 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 2 - "workTypes.ts"
Cohesion: 0.07
Nodes (33): WorkClient, workClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction (+25 more)

### Community 3 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, act(), acting, canAct, locked, offline, onStopRun() (+29 more)

### Community 4 - "WorkerHandoffView.vue"
Cohesion: 0.06
Nodes (41): describedby, errorId, helpId, invalid, props, canClear, canStop, confirmStop() (+33 more)

### Community 5 - "routes.ts"
Cohesion: 0.08
Nodes (28): vue-router, columns, facets, kpis, columns, facets, kpis, intakeRoutes (+20 more)

### Community 6 - "createDevopsI18n.ts"
Cohesion: 0.06
Nodes (31): lucide-vue-next@*, lucide-vue-next, createDevopsApp(), i18n, props, text, TONES, Catalogue (+23 more)

### Community 7 - "CandidateVerificationView.vue"
Cohesion: 0.07
Nodes (33): fetchVerification(), DataTableColumn, BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord (+25 more)

### Community 8 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 9 - "DuplicatesView.vue"
Cohesion: 0.07
Nodes (33): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+25 more)

### Community 10 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 11 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 12 - "FacetPanel.vue"
Cohesion: 0.06
Nodes (31): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+23 more)

### Community 13 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (33): decideRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles, busy (+25 more)

### Community 14 - "VulnerabilityCasesListView.vue"
Cohesion: 0.06
Nodes (35): emit, i18n, busy, byState, canCreate, chips, chooseView(), clearFilters() (+27 more)

### Community 15 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (34): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+26 more)

### Community 16 - "intakeClient.ts"
Cohesion: 0.11
Nodes (27): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+19 more)

### Community 17 - "RequestStatusListView.vue"
Cohesion: 0.06
Nodes (34): busy, chartItems, chips, chooseView(), clearFilters(), columns, empty, facets (+26 more)

### Community 18 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 19 - "WorkContractsListView.vue"
Cohesion: 0.08
Nodes (27): fetchContracts(), ContractState, AgentTeamAction, useWorkContractsList(), checksText(), countOf(), gapsText(), load() (+19 more)

### Community 20 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (27): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+19 more)

### Community 21 - "useWorkContractsList.ts"
Cohesion: 0.13
Nodes (27): Verification, WorkerHandoff, CountChartItem, height, max, props, summary, KpiItem (+19 more)

### Community 22 - "IntegrationView.vue"
Cohesion: 0.07
Nodes (26): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+18 more)

### Community 23 - "agentTeamClient.ts"
Cohesion: 0.10
Nodes (30): fetchHandoff(), fetchRepairs(), list(), ofRun(), one(), ProblemValues, resolveBaseUrl(), scalarValues() (+22 more)

### Community 24 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (25): fetchCheckpoints(), RunCheckpoint, COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router (+17 more)

### Community 25 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 26 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (29): attentionCount, busy, chartItems, chips, chooseView(), clearFilters(), columns, errorReference (+21 more)

### Community 27 - "DraftPullRequestView.vue"
Cohesion: 0.10
Nodes (23): t, t, props, t, tone, DraftCommand, DraftContext, DraftProblem (+15 more)

### Community 28 - "VotesListView.vue"
Cohesion: 0.08
Nodes (28): busy, chips, chooseView(), clearFilters(), COLUMNS, facets, FILTERS, groups (+20 more)

### Community 29 - "ApprovalsView.vue"
Cohesion: 0.09
Nodes (17): ApprovalClient, approvalClient, ApprovalClientOptions, createApprovalClient(), attempt(), send(), ApprovalQueue, SpecChecksState (+9 more)

### Community 30 - "ContractBody.vue"
Cohesion: 0.09
Nodes (24): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+16 more)

### Community 31 - "VerificationsListView.vue"
Cohesion: 0.09
Nodes (21): fetchVerifications(), VerificationState, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue, find() (+13 more)

### Community 32 - "requestStatusTypes.ts"
Cohesion: 0.14
Nodes (18): RequestStatusClient, NoticeKind, RequestComment, RequestCommentWire, RequestNotice, RequestNoticePage, RequestNoticePageWire, RequestNoticeWire (+10 more)

### Community 33 - "ErrorMessage.vue"
Cohesion: 0.09
Nodes (18): order, props, t, comment, emit, props, t, columns (+10 more)

### Community 34 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 35 - "agentTeamActions.ts"
Cohesion: 0.14
Nodes (24): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), sendBlockers(), sendToRepair() (+16 more)

### Community 36 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 37 - "VulnerabilityCaseView.vue"
Cohesion: 0.08
Nodes (19): i18n, TONES, i18n, advisory, canPublish, { current, versions, status, refusal, pending }, disabled, disclosureFlag (+11 more)

### Community 38 - "RequestsAssistantView.vue"
Cohesion: 0.09
Nodes (23): answeredOffline, ask(), asking, callOf(), canAsk, choose(), comment, i18n (+15 more)

### Community 39 - "requestsAssistant.ts"
Cohesion: 0.14
Nodes (19): createRequestsAssistantClient(), attempt(), post(), RequestsAssistantClient, AssistantAnswer, AssistantCall, AssistantExample, AssistantMessage (+11 more)

### Community 40 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 41 - "MyRequestsView.vue"
Cohesion: 0.09
Nodes (17): anyAction, canComment(), canVote(), COMMENTABLE, empty, errorCode, failure, frozen (+9 more)

### Community 42 - "StateBadge.vue"
Cohesion: 0.10
Nodes (16): props, resolvedTone, STATE_TONES, i18n, route, client, featureId, i18n (+8 more)

### Community 43 - "CustomOfferView.vue"
Cohesion: 0.09
Nodes (19): busy, canChoose, disabled, failed, i18n, loading, maintainer, missing (+11 more)

### Community 44 - "triagesTypes.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 45 - "ShippedView.vue"
Cohesion: 0.09
Nodes (19): canRate, chosen, i18n, loadFailure, notice, { online }, Phase, phase (+11 more)

### Community 46 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (16): i18n, { online }, Connection, actionsDisabled, COLUMNS, errorCode, failed, i18n (+8 more)

### Community 47 - "PublicRequestsView.vue"
Cohesion: 0.12
Nodes (20): canVote, change(), code, errorTitle, errorWhy, i18n, load(), loading (+12 more)

### Community 48 - "useWorkContract.ts"
Cohesion: 0.16
Nodes (16): reviseContract(), stopContractRun(), fetchContract(), t, ContractContext, ContractRecord, ContractState, Criterion (+8 more)

### Community 49 - "VulnerabilityCase"
Cohesion: 0.20
Nodes (10): VulnerabilityCasesClient, VulnerabilityCase, VulnerabilityCaseChange, VulnerabilityCaseFix, VulnerabilityCaseVersion, VulnerabilityDeadline, refusalOf(), useVulnerabilityCaseStore (+2 more)

### Community 50 - "useContractApproval.ts"
Cohesion: 0.18
Nodes (16): approveContract(), fetchApprovals(), ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES (+8 more)

### Community 51 - "useConnection"
Cohesion: 0.20
Nodes (11): createFactoryOfferClient(), attempt(), call(), FactoryOfferClient, FactoryOffer, FactoryOfferClientOptions, FactoryOfferWire, OfferChoice (+3 more)

### Community 52 - "requestVoteClient.ts"
Cohesion: 0.21
Nodes (13): toPublicRow(), PublicRequestPageWire, PublicRequestRow, RequestVoteClientOptions, RequestVotePageWire, RequestVoteRow, RequestVoteView, VoteReceipt (+5 more)

### Community 53 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 54 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 55 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 56 - "vulnerabilityCasesTypes.ts"
Cohesion: 0.19
Nodes (12): callCase(), toCase(), toVersion(), VulnerabilityCaseCreation, VulnerabilityCaseFacets, VulnerabilityCasePage, VulnerabilityCasePageWire, VulnerabilityCaseQuery (+4 more)

### Community 57 - "triageList.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriageView, i18n, items, props, FACETS (+6 more)

### Community 58 - "useIntegrationText.ts"
Cohesion: 0.17
Nodes (11): Conflict, locale, props, t, time, stateLabel(), t, Catalogue (+3 more)

### Community 59 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 60 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 61 - "requestVote.ts"
Cohesion: 0.22
Nodes (9): createRequestVoteClient(), attempt(), call(), RequestVoteClient, PublicRequestPage, RequestVotePage, RequestVoteQuery, RequestVotePhase (+1 more)

### Community 62 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (11): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+3 more)

### Community 63 - "i18nKey"
Cohesion: 0.15
Nodes (8): i18n, i18nKey, i18n, id, route, i18n, label, props

### Community 64 - "AgentQualityView.vue"
Cohesion: 0.15
Nodes (10): appliedFrom, appliedTo, draftFrom, draftTo, figureText(), frameKey, i18n, reloads (+2 more)

### Community 65 - "WorkScreenFrame.vue"
Cohesion: 0.14
Nodes (11): i18n, offline, { online }, phase, progress, props, record, shown (+3 more)

### Community 66 - "revisionClient.ts"
Cohesion: 0.21
Nodes (9): RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision, RevisionComment, RevisionPage, RevisionRound (+1 more)

### Community 67 - "currentRoles.ts"
Cohesion: 0.28
Nodes (10): askDraftChanges(), followDraft(), fetchDraft(), fetchCurrentRoles(), MeAnswer, useCurrentRolesStore, useDraftPullRequest(), follow() (+2 more)

### Community 68 - "vulnerabilityCaseList.ts"
Cohesion: 0.18
Nodes (11): createVulnerabilityCasesClient(), attempt(), call(), VulnerabilityCaseView, cell(), EXPORT_COLUMNS, FACETS, useVulnerabilityCaseListStore (+3 more)

### Community 69 - "RevisionsView.vue"
Cohesion: 0.15
Nodes (6): failed, i18n, replaced, roles, sending, typed

### Community 70 - "@simpleerp/api-client"
Cohesion: 0.20
Nodes (9): @simpleerp/api-client, AgentQualityClient, agentQualityClient, AgentQualityClientOptions, KindQuality, KpiFigure, KpiName, QualityReport (+1 more)

### Community 71 - "VulnerabilityCaseActions.vue"
Cohesion: 0.18
Nodes (10): canClose, canConfirm, canFix, emit, form, i18n, open, props (+2 more)

### Community 72 - "useRunResumeText.ts"
Cohesion: 0.20
Nodes (8): countOf(), interventions, props, t, total, Catalogue, RunResumeText, useRunResumeText()

### Community 73 - "RunsTable.vue"
Cohesion: 0.24
Nodes (10): RunRow, RunStage, RunState, COLUMNS, emit, pick(), props, rows (+2 more)

### Community 74 - "VulnerabilityCaseListTable.vue"
Cohesion: 0.18
Nodes (7): VulnerabilityCaseState, COLUMNS, emit, i18n, props, showPlaceholders, TONES

### Community 75 - "BugOrFeatureRequestsView.vue"
Cohesion: 0.22
Nodes (8): client, config, ListConfig, ListRequest, client, config, client, config

### Community 76 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 77 - "DataTable.vue"
Cohesion: 0.27
Nodes (8): DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy(), toggle()

### Community 78 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 79 - "useLoadProgress"
Cohesion: 0.31
Nodes (9): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load(), retry() (+1 more)

### Community 80 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 81 - "vue"
Cohesion: 0.22
Nodes (6): vue, *.vue, copied, props, short, t

### Community 82 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 83 - "RunActions.vue"
Cohesion: 0.32
Nodes (7): confirmAbandon(), confirming, emit, moving, position, submitMove(), t

### Community 84 - "RunResumeView.vue"
Cohesion: 0.29
Nodes (6): checkpointWhy, FINAL_STATES, readOnly, repositories, resume, t

### Community 85 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 86 - "pinia"
Cohesion: 0.33
Nodes (6): dependencies, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, pinia

### Community 87 - "useRequestStatusStore"
Cohesion: 0.40
Nodes (5): createRequestStatusClient(), attempt(), call(), RequestRating, useRequestStatusStore

### Community 89 - "intakeError.ts"
Cohesion: 0.50
Nodes (3): RFC-9457, IntakeErrorKind, IntakeProblem

### Community 90 - "createRevisionClient"
Cohesion: 1.00
Nodes (3): createRevisionClient(), attempt(), send()

### Community 91 - "createAgentQualityClient"
Cohesion: 1.00
Nodes (3): createAgentQualityClient(), attempt(), call()

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1119 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `package.json`, `AgentRightsView.vue`, `workTypes.ts`, `AgentWorkersView.vue`, `WorkerHandoffView.vue`, `createDevopsI18n.ts`, `CandidateVerificationView.vue`, `AgentTeamList.vue`, `DuplicatesView.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `FacetPanel.vue`, `RepairCyclesView.vue`, `VulnerabilityCasesListView.vue`, `TriagesListView.vue`, `RequestStatusListView.vue`, `AgentCostsView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `useWorkContractsList.ts`, `IntegrationView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `DraftPullRequestView.vue`, `VotesListView.vue`, `ApprovalsView.vue`, `ContractBody.vue`, `VerificationsListView.vue`, `requestStatusTypes.ts`, `ErrorMessage.vue`, `UserTicketView.vue`, `agentTeamActions.ts`, `ScreenshotMasker.vue`, `VulnerabilityCaseView.vue`, `RequestsAssistantView.vue`, `requestsAssistant.ts`, `RequestFeatureView.vue`, `MyRequestsView.vue`, `StateBadge.vue`, `CustomOfferView.vue`, `ShippedView.vue`, `TriageBoardView.vue`, `PublicRequestsView.vue`, `useWorkContract.ts`, `VulnerabilityCase`, `useContractApproval.ts`, `useConnection`, `TriageRow.vue`, `triageList.ts`, `useIntegrationText.ts`, `TriageBadges.vue`, `requestVote.ts`, `TriageListTable.vue`, `i18nKey`, `AgentQualityView.vue`, `WorkScreenFrame.vue`, `currentRoles.ts`, `RevisionsView.vue`, `VulnerabilityCaseActions.vue`, `useRunResumeText.ts`, `RunsTable.vue`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `DataTable.vue`, `usePagedList.ts`, `useLoadProgress`, `FixPullRequestView.vue`, `IntegrationPicks.vue`, `RunActions.vue`, `RunResumeView.vue`, `SeveritySelect.vue`, `pinia`?**
  _High betweenness centrality (0.398) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.05185185185185185 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `AgentRightsView.vue`, `workTypes.ts`, `AgentWorkersView.vue`, `WorkerHandoffView.vue`, `createDevopsI18n.ts`, `CandidateVerificationView.vue`, `AgentTeamList.vue`, `DuplicatesView.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `FacetPanel.vue`, `RepairCyclesView.vue`, `VulnerabilityCasesListView.vue`, `TriagesListView.vue`, `RequestStatusListView.vue`, `AgentCostsView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `useWorkContractsList.ts`, `IntegrationView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `DraftPullRequestView.vue`, `VotesListView.vue`, `ApprovalsView.vue`, `ContractBody.vue`, `VerificationsListView.vue`, `ErrorMessage.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `VulnerabilityCaseView.vue`, `RequestsAssistantView.vue`, `RequestFeatureView.vue`, `MyRequestsView.vue`, `StateBadge.vue`, `CustomOfferView.vue`, `ShippedView.vue`, `TriageBoardView.vue`, `PublicRequestsView.vue`, `TriageRow.vue`, `triageList.ts`, `useIntegrationText.ts`, `TriageBadges.vue`, `TriageListTable.vue`, `AgentQualityView.vue`, `WorkScreenFrame.vue`, `RevisionsView.vue`, `VulnerabilityCaseActions.vue`, `useRunResumeText.ts`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`?**
  _High betweenness centrality (0.088) - this node is a cross-community bridge._
- **Should `AgentRightsView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/api-client` connect `@simpleerp/api-client` to `package.json`, `AgentRightsView.vue`, `workTypes.ts`, `DuplicatesView.vue`, `RepairCyclesView.vue`, `AgentCostsView.vue`, `IntegrationView.vue`, `agentTeamClient.ts`, `ApprovalsView.vue`, `requestStatusTypes.ts`, `agentTeamActions.ts`, `requestsAssistant.ts`, `MyRequestsView.vue`, `CustomOfferView.vue`, `triagesTypes.ts`, `TriageBoardView.vue`, `useWorkContract.ts`, `useContractApproval.ts`, `useConnection`, `requestVoteClient.ts`, `vulnerabilityCasesTypes.ts`, `revisionClient.ts`, `pinia`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Should `workTypes.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07058823529411765 - nodes in this community are weakly interconnected._