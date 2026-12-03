# Graph Report - devops

## Corpus Check
- 238 files · ~58,235 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1562 nodes · 3106 edges · 75 communities (73 shown, 2 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 60 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- AgentWorkersView.vue
- useWorkContract.ts
- WorkerHandoffView.vue
- CandidateVerificationView.vue
- RepairCyclesView.vue
- WorkListView.vue
- routes.ts
- WorkerHandoffsListView.vue
- TriagesListView.vue
- WorkContractsListView.vue
- AgentRolesListView.vue
- vue
- createDevopsI18n.ts
- ReportBugView.vue
- i18nKey
- AgentTeamList.vue
- RunCheckpointsListView.vue
- agentTeamClient.ts
- intakeClient.ts
- VerificationsListView.vue
- RunResumeView.vue
- UserTicketView.vue
- useRunResume.ts
- workTypes.ts
- TriageBoardView.vue
- ScreenshotMasker.vue
- AggregatedList.vue
- triages.ts
- RequestFeatureView.vue
- agentTeamActions.ts
- WorkScreenFrame.vue
- ContractApprovalView.vue
- useContractApproval.ts
- IntegrationView.vue
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- TriageBadges.vue
- useScreenState.ts
- SpecsFeatureView.vue
- compilerOptions
- triageList.ts
- TriageFacets.vue
- TriageListTable.vue
- CommitId.vue
- stores/duplicates.ts
- BugOrFeatureRequestsView.vue
- FacetPanel.vue
- useIntegrationText.ts
- useDraftText.ts
- intakeError.ts
- ApprovalTable.vue
- SpecChecksView.vue
- DataTable.vue
- usePagedList.ts
- useDraftPullRequest.ts
- FixPullRequestView.vue
- RunsTable.vue
- useLoadProgress
- IntegrationPicks.vue
- SpecPullRequestView.vue
- @simpleerp/api-client
- SeveritySelect.vue
- DraftPullRequestView.vue
- DuplicateRow.vue
- FormField.vue
- reload
- useAgentTeamList
- reload
- createDuplicatesClient
- emit
- rowRecord
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 104 edges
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
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  src/views/agentTeam/shared/useScreenState.ts → src/components/triage-list/TriageFacets.vue
- `createDevopsRouter()` --indirect_call--> `requireRole()`  [INFERRED]
  src/router/createDevopsRouter.ts → src/router/requireRole.ts
- `columns` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/AgentRolesListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue

## Import Cycles
- None detected.

## Communities (75 total, 2 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.05
Nodes (51): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, @eslint/js@*, eslint-plugin-vue@*, globals@*, jsdom@* (+43 more)

### Community 1 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, Blocker, Money, RoleState, useWorkersText(), Worker, WorkersItem (+29 more)

### Community 2 - "useWorkContract.ts"
Cohesion: 0.07
Nodes (37): ScreenStateName, criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames() (+29 more)

### Community 3 - "WorkerHandoffView.vue"
Cohesion: 0.06
Nodes (38): fetchHandoff(), canClear, canStop, confirmStop(), decision, emit, i18n, missing (+30 more)

### Community 4 - "CandidateVerificationView.vue"
Cohesion: 0.08
Nodes (32): fetchVerification(), BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord, VerificationRecord (+24 more)

### Community 5 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 6 - "WorkListView.vue"
Cohesion: 0.07
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 7 - "routes.ts"
Cohesion: 0.09
Nodes (24): vue-router, requireRole(), routes, intakeRoutes, userTicketRoutes, listRoutes, COLUMNS, FACETS (+16 more)

### Community 8 - "WorkerHandoffsListView.vue"
Cohesion: 0.07
Nodes (34): fetchHandoffs(), actions, columns, savedViews, actions, columns, savedViews, lookup() (+26 more)

### Community 9 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 10 - "WorkContractsListView.vue"
Cohesion: 0.08
Nodes (28): fetchContracts(), ContractState, AgentTeamAction, AgentTeamColumn, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 11 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (26): fetchRoles(), RoleState, ACTION_ROLES, ATTENTION_FIRST_ROLES, badgeKey(), ROLE_STATES, STATE_TONES, WRITES_VALUES (+18 more)

### Community 12 - "vue"
Cohesion: 0.16
Nodes (26): vue, RunCheckpoint, Verification, WorkerHandoff, CountChartItem, height, max, props (+18 more)

### Community 13 - "createDevopsI18n.ts"
Cohesion: 0.08
Nodes (23): lucide-vue-next@*, lucide-vue-next, createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES (+15 more)

### Community 14 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 15 - "i18nKey"
Cohesion: 0.08
Nodes (20): workClient, i18nKey, i18n, route, i18n, id, route, i18n (+12 more)

### Community 16 - "AgentTeamList.vue"
Cohesion: 0.06
Nodes (26): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, CONTROL_KEYS, createAction (+18 more)

### Community 17 - "RunCheckpointsListView.vue"
Cohesion: 0.10
Nodes (24): fetchCheckpoints(), ACTION_ROLES, CHECKPOINT_STATES, DEFAULT_VIEWS, hasCause(), SAVED_VIEWS, STATE_TONES, stateKey() (+16 more)

### Community 18 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (27): fetchContract(), list(), one(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery() (+19 more)

### Community 19 - "intakeClient.ts"
Cohesion: 0.14
Nodes (20): IntakeClient, RETRIED_STATUSES, IntakeClientOptions, IntakeInput, IntakeReceipt, IntakeSubmission, ListPage, ListQuery (+12 more)

### Community 20 - "VerificationsListView.vue"
Cohesion: 0.09
Nodes (21): fetchVerifications(), VerificationState, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue, find() (+13 more)

### Community 21 - "RunResumeView.vue"
Cohesion: 0.10
Nodes (22): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+14 more)

### Community 22 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 23 - "useRunResume.ts"
Cohesion: 0.12
Nodes (22): Updated, fetchCheckpoint(), fetchRuns(), ofRun(), fetchCurrentRoles(), MeAnswer, show(), useCurrentRolesStore (+14 more)

### Community 24 - "workTypes.ts"
Cohesion: 0.13
Nodes (20): WorkClient, WorkClientOptions, AgentPullRequest, AgentTicket, Reproduction, RootCause, SpecCheckReport, SpecsFeature (+12 more)

### Community 25 - "TriageBoardView.vue"
Cohesion: 0.08
Nodes (20): props, timer, visible, i18n, { online }, Connection, useConnection(), actionsDisabled (+12 more)

### Community 26 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 27 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (24): attentionCount, busy, chartItems, chips, columns, errorReference, facets, groups (+16 more)

### Community 28 - "triages.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire (+6 more)

### Community 29 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 30 - "agentTeamActions.ts"
Cohesion: 0.18
Nodes (19): abandonRun(), askDraftChanges(), clearBlocker(), followDraft(), moveRun(), post(), refuseContract(), rerunRun() (+11 more)

### Community 31 - "WorkScreenFrame.vue"
Cohesion: 0.11
Nodes (12): useOnline(), i18n, offline, online, phase, progress, props, record (+4 more)

### Community 32 - "ContractApprovalView.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, Catalogue (+4 more)

### Community 33 - "useContractApproval.ts"
Cohesion: 0.18
Nodes (15): approveContract(), fetchApprovals(), ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES (+7 more)

### Community 34 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (17): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+9 more)

### Community 35 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 36 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 37 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 38 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 39 - "TriageBadges.vue"
Cohesion: 0.13
Nodes (11): TriageState, button, choose(), emit, i18n, menuOpen, i18n, props (+3 more)

### Community 40 - "useScreenState.ts"
Cohesion: 0.14
Nodes (9): narrow, t, online, props, t, Loaded, Refusal, SharedKey (+1 more)

### Community 41 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 42 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 43 - "triageList.ts"
Cohesion: 0.15
Nodes (12): TriageView, i18n, items, props, FACETS, TRANSITIONS, TriageChip, TriageFacet (+4 more)

### Community 44 - "TriageFacets.vue"
Cohesion: 0.16
Nodes (11): FacetGroup, button, close(), closeButton, emit, i18n, onKey(), open (+3 more)

### Community 45 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 46 - "CommitId.vue"
Cohesion: 0.16
Nodes (9): props, t, tone, stateLabel(), t, copied, props, short (+1 more)

### Community 47 - "stores/duplicates.ts"
Cohesion: 0.28
Nodes (7): DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer, FiledRequest, DuplicatesStatus

### Community 48 - "BugOrFeatureRequestsView.vue"
Cohesion: 0.21
Nodes (9): createIntakeClient(), pagePath(), ListRequest, client, config, client, config, client (+1 more)

### Community 49 - "FacetPanel.vue"
Cohesion: 0.18
Nodes (10): button, close(), emit, FacetOption, onDocumentKey(), open, phone, props (+2 more)

### Community 50 - "useIntegrationText.ts"
Cohesion: 0.19
Nodes (9): Conflict, locale, props, t, time, Catalogue, IntegrationText, useIntegrationLocale() (+1 more)

### Community 51 - "useDraftText.ts"
Cohesion: 0.23
Nodes (7): t, formatDate, t, find(), Tree, useDraftDate(), useDraftText()

### Community 52 - "intakeError.ts"
Cohesion: 0.18
Nodes (9): RFC-9457, call(), submit(), pause(), readProblem(), toBase64(), IntakeError, IntakeErrorKind (+1 more)

### Community 53 - "ApprovalTable.vue"
Cohesion: 0.22
Nodes (7): DataTableColumn, columns, emit, flags(), props, rows, t

### Community 54 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 55 - "DataTable.vue"
Cohesion: 0.27
Nodes (8): DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy(), toggle()

### Community 56 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 57 - "useDraftPullRequest.ts"
Cohesion: 0.29
Nodes (7): t, DraftCommand, DraftContext, DraftProblem, DraftPullRequest, DraftScreenshot, DraftState

### Community 58 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 59 - "RunsTable.vue"
Cohesion: 0.31
Nodes (8): RunState, COLUMNS, emit, pick(), props, rows, t, TONES

### Community 60 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 61 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 62 - "SpecPullRequestView.vue"
Cohesion: 0.25
Nodes (3): i18n, id, route

### Community 63 - "@simpleerp/api-client"
Cohesion: 0.29
Nodes (7): dependencies, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, pinia, @simpleerp/api-client

### Community 64 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 65 - "DraftPullRequestView.vue"
Cohesion: 0.33
Nodes (6): draft, loading, offline, problemText, route, t

### Community 66 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 67 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 68 - "reload"
Cohesion: 0.33
Nodes (6): chooseView(), clearFilters(), onSort(), reload(), removeChip(), toggleFacet()

### Community 70 - "reload"
Cohesion: 0.40
Nodes (5): chooseView(), clearFilters(), onFacets(), reload(), removeChip()

### Community 71 - "createDuplicatesClient"
Cohesion: 1.00
Nodes (3): createDuplicatesClient(), attempt(), call()

### Community 72 - "emit"
Cohesion: 0.67
Nodes (3): emit, onToolbar(), run()

### Community 73 - "rowRecord"
Cohesion: 0.67
Nodes (3): rowRecord(), rowsOf(), selectedRows

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 773 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `package.json`, `AgentWorkersView.vue`, `useWorkContract.ts`, `WorkerHandoffView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `createDevopsI18n.ts`, `ReportBugView.vue`, `i18nKey`, `AgentTeamList.vue`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `RunResumeView.vue`, `UserTicketView.vue`, `useRunResume.ts`, `TriageBoardView.vue`, `ScreenshotMasker.vue`, `AggregatedList.vue`, `RequestFeatureView.vue`, `WorkScreenFrame.vue`, `ContractApprovalView.vue`, `useContractApproval.ts`, `IntegrationView.vue`, `TriageRow.vue`, `DuplicatesView.vue`, `TriageBadges.vue`, `useScreenState.ts`, `SpecsFeatureView.vue`, `triageList.ts`, `TriageFacets.vue`, `TriageListTable.vue`, `CommitId.vue`, `stores/duplicates.ts`, `FacetPanel.vue`, `useIntegrationText.ts`, `useDraftText.ts`, `ApprovalTable.vue`, `SpecChecksView.vue`, `DataTable.vue`, `usePagedList.ts`, `useDraftPullRequest.ts`, `FixPullRequestView.vue`, `RunsTable.vue`, `useLoadProgress`, `IntegrationPicks.vue`, `SpecPullRequestView.vue`, `@simpleerp/api-client`, `SeveritySelect.vue`, `DraftPullRequestView.vue`, `DuplicateRow.vue`, `FormField.vue`?**
  _High betweenness centrality (0.407) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.05185185185185185 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `AgentWorkersView.vue`, `useWorkContract.ts`, `WorkerHandoffView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `createDevopsI18n.ts`, `ReportBugView.vue`, `AgentTeamList.vue`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `RunResumeView.vue`, `UserTicketView.vue`, `TriageBoardView.vue`, `ScreenshotMasker.vue`, `AggregatedList.vue`, `RequestFeatureView.vue`, `WorkScreenFrame.vue`, `ContractApprovalView.vue`, `TriageRow.vue`, `DuplicatesView.vue`, `TriageBadges.vue`, `useScreenState.ts`, `SpecsFeatureView.vue`, `triageList.ts`, `TriageFacets.vue`, `TriageListTable.vue`, `useIntegrationText.ts`, `useDraftText.ts`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SpecPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Should `AgentWorkersView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `routes.ts` to `package.json`, `AgentWorkersView.vue`, `useWorkContract.ts`, `WorkerHandoffView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `createDevopsI18n.ts`, `i18nKey`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `UserTicketView.vue`, `workTypes.ts`, `IntegrationView.vue`, `DuplicatesView.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `BugOrFeatureRequestsView.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SpecPullRequestView.vue`, `@simpleerp/api-client`, `DraftPullRequestView.vue`?**
  _High betweenness centrality (0.062) - this node is a cross-community bridge._
- **Should `useWorkContract.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.06753006475485661 - nodes in this community are weakly interconnected._