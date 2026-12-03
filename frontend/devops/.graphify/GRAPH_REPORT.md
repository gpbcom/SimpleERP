# Graph Report - devops

## Corpus Check
- 232 files · ~57,974 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1554 nodes · 3103 edges · 73 communities (71 shown, 2 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 60 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- CandidateVerificationView.vue
- AgentWorkersView.vue
- DraftPullRequestView.vue
- RepairCyclesView.vue
- WorkerHandoffView.vue
- WorkListView.vue
- i18nKey
- RunResumeView.vue
- AgentTeamList.vue
- TriagesListView.vue
- agentTeamClient.ts
- WorkContractsListView.vue
- vue
- RunCheckpointsListView.vue
- AgentRolesListView.vue
- ErrorMessage.vue
- createDevopsI18n.ts
- ReportBugView.vue
- AggregatedList.vue
- intakeClient.ts
- UserTicketView.vue
- workListTypes.ts
- VerificationsListView.vue
- workTypes.ts
- ScreenshotMasker.vue
- TriageFacets.vue
- RequestFeatureView.vue
- TriageBoardView.vue
- triagesTypes.ts
- useWorkContract.ts
- DuplicatesView.vue
- ContractApprovalView.vue
- TriageRow.vue
- compilerOptions
- compilerOptions
- WorkerHandoffsListView.vue
- IntegrationView.vue
- duplicates.ts
- useIntegrationText.ts
- TriageBadges.vue
- SpecsFeatureView.vue
- WorkScreenFrame.vue
- compilerOptions
- TriageListTable.vue
- useScreenState.ts
- routes.ts
- triageList.ts
- t
- agentTeamActions.ts
- useRunResume.ts
- IntakeClient
- SpecChecksView.vue
- usePagedList.ts
- ApprovalTable.vue
- useContractApproval.ts
- OfflineNotice.vue
- FixPullRequestView.vue
- useRunResume
- useContractApproval
- useLoadProgress
- IntegrationPicks.vue
- createIntakeClient
- SeveritySelect.vue
- intakeError.ts
- useWorkerHandoffsList
- DuplicateRow.vue
- FormField.vue
- useWorkerHandoffsText.ts
- CommitId.vue
- reload
- useAgentTeamList
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 103 edges
2. `i18nKey` - 48 edges
3. `vue-router` - 40 edges
4. `post()` - 17 edges
5. `useScreenState()` - 16 edges
6. `compilerOptions` - 16 edges
7. `compilerOptions` - 16 edges
8. `useCurrentRolesStore` - 15 edges
9. `useRunResume()` - 15 edges
10. `t()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `actions` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue
- `columns` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/workerHandoffs/WorkerHandoffsListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  src/views/agentTeam/shared/useScreenState.ts → src/components/triageList/TriageFacets.vue

## Import Cycles
- None detected.

## Communities (73 total, 2 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.05
Nodes (51): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, @eslint/js@*, eslint-plugin-vue@*, globals@*, jsdom@* (+43 more)

### Community 1 - "CandidateVerificationView.vue"
Cohesion: 0.06
Nodes (41): fetchVerification(), DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet (+33 more)

### Community 2 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, act(), acting, canAct, locked, offline, onStopRun() (+29 more)

### Community 3 - "DraftPullRequestView.vue"
Cohesion: 0.08
Nodes (33): askDraftChanges(), followDraft(), fetchDraft(), fetchCurrentRoles(), MeAnswer, useCurrentRolesStore, t, t (+25 more)

### Community 4 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 5 - "WorkerHandoffView.vue"
Cohesion: 0.07
Nodes (36): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+28 more)

### Community 6 - "WorkListView.vue"
Cohesion: 0.07
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 7 - "i18nKey"
Cohesion: 0.06
Nodes (23): workClient, props, resolvedTone, STATE_TONES, i18nKey, i18n, route, i18n (+15 more)

### Community 8 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 9 - "AgentTeamList.vue"
Cohesion: 0.06
Nodes (32): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, CONTROL_KEYS, createAction (+24 more)

### Community 10 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 11 - "agentTeamClient.ts"
Cohesion: 0.09
Nodes (33): fetchHandoff(), fetchIntegration(), list(), ofRun(), one(), ProblemValues, resolveBaseUrl(), scalarValues() (+25 more)

### Community 12 - "WorkContractsListView.vue"
Cohesion: 0.08
Nodes (28): fetchContracts(), ContractState, AgentTeamAction, AgentTeamView, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 13 - "vue"
Cohesion: 0.14
Nodes (26): vue, CountChartItem, height, max, props, summary, KpiItem, i18n (+18 more)

### Community 14 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (25): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+17 more)

### Community 15 - "AgentRolesListView.vue"
Cohesion: 0.10
Nodes (26): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+18 more)

### Community 16 - "ErrorMessage.vue"
Cohesion: 0.09
Nodes (25): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+17 more)

### Community 17 - "createDevopsI18n.ts"
Cohesion: 0.08
Nodes (23): lucide-vue-next@*, lucide-vue-next, createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES (+15 more)

### Community 18 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 19 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (29): attentionCount, busy, chartItems, chips, chooseView(), clearFilters(), columns, errorReference (+21 more)

### Community 20 - "intakeClient.ts"
Cohesion: 0.13
Nodes (22): RETRIED_STATUSES, IntakeClientOptions, IntakeSubmission, ListPage, ListQuery, MaskRegion, RequestKind, RequestListQuery (+14 more)

### Community 21 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 22 - "workListTypes.ts"
Cohesion: 0.10
Nodes (18): COLUMNS, FACETS, KPIS, columns, kpis, COLUMNS, FACETS, KPIS (+10 more)

### Community 23 - "VerificationsListView.vue"
Cohesion: 0.10
Nodes (21): fetchVerifications(), VerificationState, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue, find() (+13 more)

### Community 24 - "workTypes.ts"
Cohesion: 0.13
Nodes (20): WorkClient, WorkClientOptions, AgentPullRequest, AgentTicket, Reproduction, RootCause, SpecCheckReport, SpecsFeature (+12 more)

### Community 25 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 26 - "TriageFacets.vue"
Cohesion: 0.09
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 27 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 28 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (17): i18n, { online }, Connection, useConnection(), actionsDisabled, COLUMNS, errorCode, failed (+9 more)

### Community 29 - "triagesTypes.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 30 - "useWorkContract.ts"
Cohesion: 0.15
Nodes (17): stopContractRun(), fetchContract(), show(), useAgentTeamRefusals, useScreenState(), ContractContext, ContractRecord, ContractState (+9 more)

### Community 31 - "DuplicatesView.vue"
Cohesion: 0.10
Nodes (18): props, visible, useDuplicatesStore, code, enabled, errorTitle, i18n, link() (+10 more)

### Community 32 - "ContractApprovalView.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, screen (+4 more)

### Community 33 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 34 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 35 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 36 - "WorkerHandoffsListView.vue"
Cohesion: 0.14
Nodes (14): HandoffState, actions, CLOSED_STATES, COLUMN_FIELDS, columns, commitsOf(), currentRoles, { load, facets, kpis, chart } (+6 more)

### Community 37 - "IntegrationView.vue"
Cohesion: 0.13
Nodes (15): stopRun(), busy, canAct, code, finished, IntegrationContext, item, refusals (+7 more)

### Community 38 - "duplicates.ts"
Cohesion: 0.23
Nodes (10): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+2 more)

### Community 39 - "useIntegrationText.ts"
Cohesion: 0.17
Nodes (11): Conflict, locale, props, t, time, stateLabel(), t, Catalogue (+3 more)

### Community 40 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 41 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 42 - "WorkScreenFrame.vue"
Cohesion: 0.13
Nodes (11): i18n, offline, { online }, phase, progress, props, record, shown (+3 more)

### Community 43 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 44 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 45 - "useScreenState.ts"
Cohesion: 0.17
Nodes (10): dependencies, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, pinia, @simpleerp/api-client, Loaded (+2 more)

### Community 46 - "routes.ts"
Cohesion: 0.32
Nodes (6): vue-router, requireRole(), routes, intakeRoutes, listRoutes, userTicketRoutes

### Community 47 - "triageList.ts"
Cohesion: 0.18
Nodes (11): createTriagesClient(), attempt(), call(), TriageView, FACETS, TRANSITIONS, TriageCellChange, TriageChip (+3 more)

### Community 48 - "t"
Cohesion: 0.17
Nodes (12): actions, columns, savedViews, actions, columns, savedViews, lookup(), resultCount (+4 more)

### Community 49 - "agentTeamActions.ts"
Cohesion: 0.35
Nodes (10): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), reviseContract(), sendBlockers() (+2 more)

### Community 50 - "useRunResume.ts"
Cohesion: 0.31
Nodes (8): Updated, ValuedProblemError, RunFailure, RunRow, RunStage, LIVE, RunResume, ScreenState

### Community 51 - "IntakeClient"
Cohesion: 0.27
Nodes (5): IntakeClient, IntakeInput, IntakeReceipt, RequestItem, TicketDraft

### Community 52 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 53 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 54 - "ApprovalTable.vue"
Cohesion: 0.24
Nodes (6): columns, emit, flags(), props, rows, t

### Community 55 - "useContractApproval.ts"
Cohesion: 0.33
Nodes (8): ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES, Overlap, ContractApprovalScreen, ScreenStateName

### Community 56 - "OfflineNotice.vue"
Cohesion: 0.20
Nodes (6): narrow, t, online, props, t, useSharedText()

### Community 57 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 58 - "useRunResume"
Cohesion: 0.33
Nodes (8): fetchCheckpoint(), fetchRuns(), failureOf(), useRunResume(), apply(), openRun(), perform(), select()

### Community 59 - "useContractApproval"
Cohesion: 0.39
Nodes (7): approveContract(), fetchApprovals(), useContractApproval(), act(), approve(), describe(), withComment()

### Community 60 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 61 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 62 - "createIntakeClient"
Cohesion: 0.33
Nodes (7): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), toBase64()

### Community 63 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 64 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): RFC-9457, IntakeError, IntakeErrorKind, IntakeProblem

### Community 65 - "useWorkerHandoffsList"
Cohesion: 0.47
Nodes (6): fetchHandoffs(), useWorkerHandoffsList(), countOf(), load(), valueOptions(), badgeKey()

### Community 66 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 67 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 68 - "useWorkerHandoffsText.ts"
Cohesion: 0.40
Nodes (3): Catalogue, find(), useWorkerHandoffsText()

### Community 69 - "CommitId.vue"
Cohesion: 0.33
Nodes (4): copied, props, short, t

### Community 70 - "reload"
Cohesion: 0.33
Nodes (6): chooseView(), clearFilters(), onSort(), reload(), removeChip(), toggleFacet()

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 772 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `package.json`, `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `DraftPullRequestView.vue`, `RepairCyclesView.vue`, `WorkerHandoffView.vue`, `WorkListView.vue`, `i18nKey`, `RunResumeView.vue`, `AgentTeamList.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `RunCheckpointsListView.vue`, `AgentRolesListView.vue`, `ErrorMessage.vue`, `createDevopsI18n.ts`, `ReportBugView.vue`, `AggregatedList.vue`, `UserTicketView.vue`, `VerificationsListView.vue`, `ScreenshotMasker.vue`, `TriageFacets.vue`, `RequestFeatureView.vue`, `TriageBoardView.vue`, `useWorkContract.ts`, `DuplicatesView.vue`, `ContractApprovalView.vue`, `TriageRow.vue`, `WorkerHandoffsListView.vue`, `IntegrationView.vue`, `duplicates.ts`, `useIntegrationText.ts`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `WorkScreenFrame.vue`, `TriageListTable.vue`, `useScreenState.ts`, `useRunResume.ts`, `SpecChecksView.vue`, `usePagedList.ts`, `ApprovalTable.vue`, `useContractApproval.ts`, `OfflineNotice.vue`, `FixPullRequestView.vue`, `useLoadProgress`, `IntegrationPicks.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`, `FormField.vue`, `useWorkerHandoffsText.ts`, `CommitId.vue`?**
  _High betweenness centrality (0.404) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.05185185185185185 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `DraftPullRequestView.vue`, `RepairCyclesView.vue`, `WorkerHandoffView.vue`, `WorkListView.vue`, `RunResumeView.vue`, `AgentTeamList.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `vue`, `RunCheckpointsListView.vue`, `AgentRolesListView.vue`, `ErrorMessage.vue`, `createDevopsI18n.ts`, `ReportBugView.vue`, `AggregatedList.vue`, `UserTicketView.vue`, `VerificationsListView.vue`, `ScreenshotMasker.vue`, `TriageFacets.vue`, `RequestFeatureView.vue`, `TriageBoardView.vue`, `DuplicatesView.vue`, `ContractApprovalView.vue`, `TriageRow.vue`, `useIntegrationText.ts`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `WorkScreenFrame.vue`, `TriageListTable.vue`, `useScreenState.ts`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`, `useWorkerHandoffsText.ts`?**
  _High betweenness centrality (0.066) - this node is a cross-community bridge._
- **Should `CandidateVerificationView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.06079664570230608 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `routes.ts` to `package.json`, `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `DraftPullRequestView.vue`, `RepairCyclesView.vue`, `WorkerHandoffView.vue`, `WorkListView.vue`, `i18nKey`, `WorkContractsListView.vue`, `RunCheckpointsListView.vue`, `AgentRolesListView.vue`, `ErrorMessage.vue`, `createDevopsI18n.ts`, `UserTicketView.vue`, `workListTypes.ts`, `VerificationsListView.vue`, `workTypes.ts`, `DuplicatesView.vue`, `WorkerHandoffsListView.vue`, `IntegrationView.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `useScreenState.ts`, `SpecChecksView.vue`, `FixPullRequestView.vue`?**
  _High betweenness centrality (0.057) - this node is a cross-community bridge._
- **Should `AgentWorkersView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._