# Graph Report - devops

## Corpus Check
- 213 files · ~49,165 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1371 nodes · 2705 edges · 74 communities (68 shown, 6 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 56 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- CandidateVerificationView.vue
- AgentWorkersView.vue
- WorkerHandoffView.vue
- createDevopsI18n.ts
- RepairCyclesView.vue
- ContractBody.vue
- DraftPullRequestView.vue
- RunResumeView.vue
- AgentTeamList.vue
- TriagesListView.vue
- AgentRolesListView.vue
- ReportBugView.vue
- AggregatedList.vue
- VerificationsListView.vue
- agentTeamClient.ts
- intakeClient.ts
- RunCheckpointsListView.vue
- ApprovalTable.vue
- UserTicketView.vue
- TriageFacets.vue
- ScreenshotMasker.vue
- WorkContractsListView.vue
- RequestFeatureView.vue
- triages.ts
- useWorkContractsList.ts
- i18nKey
- IntegrationView.vue
- useScreenState.ts
- useRunResume.ts
- TriageBoardView.vue
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- WorkerHandoffsListView.vue
- useIntegrationText.ts
- triageList.ts
- TriageListTable.vue
- compilerOptions
- devDependencies
- stores/duplicates.ts
- package.json
- t
- eslint.config.js
- useContractApproval.ts
- agentTeamActions.ts
- useWorkContract.ts
- IntakeClient
- usePagedList.ts
- CommitId.vue
- vue
- useContractApproval
- IntegrationPicks.vue
- pinia
- scripts
- useWorkContractsList
- createIntakeClient
- SeveritySelect.vue
- DuplicateRow.vue
- intakeError.ts
- @vitejs/plugin-vue
- useWorkerHandoffsList
- states/OfflineBanner.vue
- useWorkerHandoffsText.ts
- useLoadProgress
- reload
- useAgentTeamList
- CountChart.vue
- createDuplicatesClient
- useOnline.ts
- tsconfig.json
- @types/jsdom@*
- vite@*
- vue-tsc@*

## God Nodes (most connected - your core abstractions)
1. `vue` - 91 edges
2. `i18nKey` - 37 edges
3. `vue-router` - 26 edges
4. `post()` - 17 edges
5. `useScreenState()` - 16 edges
6. `compilerOptions` - 16 edges
7. `compilerOptions` - 16 edges
8. `useCurrentRolesStore` - 15 edges
9. `useRunResume()` - 15 edges
10. `t()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  src/views/agentTeam/shared/useScreenState.ts → src/components/triage-list/TriageFacets.vue
- `columns` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/WorkerHandoffsListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue
- `actions` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/WorkerHandoffsListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (74 total, 6 thin omitted)

### Community 0 - "CandidateVerificationView.vue"
Cohesion: 0.06
Nodes (41): fetchVerification(), DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet (+33 more)

### Community 1 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, Blocker, Money, RoleState, useWorkersText(), Worker, WorkersItem (+29 more)

### Community 2 - "WorkerHandoffView.vue"
Cohesion: 0.06
Nodes (42): clearBlocker(), describedby, errorId, helpId, invalid, props, canClear, canStop (+34 more)

### Community 3 - "createDevopsI18n.ts"
Cohesion: 0.07
Nodes (30): vue-router, fetchCurrentRoles(), MeAnswer, createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten() (+22 more)

### Community 4 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 5 - "ContractBody.vue"
Cohesion: 0.07
Nodes (34): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+26 more)

### Community 6 - "DraftPullRequestView.vue"
Cohesion: 0.09
Nodes (30): askDraftChanges(), followDraft(), fetchDraft(), t, t, props, t, tone (+22 more)

### Community 7 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 8 - "AgentTeamList.vue"
Cohesion: 0.06
Nodes (32): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, CONTROL_KEYS, createAction (+24 more)

### Community 9 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 10 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (27): fetchRoles(), RoleState, ACTION_ROLES, ATTENTION_FIRST_ROLES, badgeKey(), ROLE_STATES, STATE_TONES, WRITES_VALUES (+19 more)

### Community 11 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 12 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (29): attentionCount, busy, chartItems, chips, chooseView(), clearFilters(), columns, errorReference (+21 more)

### Community 13 - "VerificationsListView.vue"
Cohesion: 0.08
Nodes (22): fetchVerifications(), VerificationState, AgentTeamAction, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 14 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (28): fetchHandoff(), list(), one(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery() (+20 more)

### Community 15 - "intakeClient.ts"
Cohesion: 0.13
Nodes (22): RETRIED_STATUSES, IntakeClientOptions, IntakeSubmission, ListPage, ListQuery, MaskRegion, RequestKind, RequestListQuery (+14 more)

### Community 16 - "RunCheckpointsListView.vue"
Cohesion: 0.13
Nodes (24): fetchCheckpoints(), ACTION_ROLES, CHECKPOINT_STATES, DEFAULT_VIEWS, hasCause(), SAVED_VIEWS, STATE_TONES, stateKey() (+16 more)

### Community 17 - "ApprovalTable.vue"
Cohesion: 0.09
Nodes (18): order, props, t, comment, emit, props, t, columns (+10 more)

### Community 18 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 19 - "TriageFacets.vue"
Cohesion: 0.08
Nodes (22): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+14 more)

### Community 20 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 21 - "WorkContractsListView.vue"
Cohesion: 0.10
Nodes (19): ContractState, WorkContractRow, Catalogue, find(), useWorkContractsText(), ACTION_ROLES, badgeKey(), CONTRACT_STATES (+11 more)

### Community 22 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (21): canSend, client, dialog, example, Failure, failure, failureOf(), i18n (+13 more)

### Community 23 - "triages.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 24 - "useWorkContractsList.ts"
Cohesion: 0.28
Nodes (16): CountChartItem, KpiItem, AgentRolesListModel, RunCheckpointsListModel, AgentTeamFacet, AGENT_TEAM_PAGE_SIZE, AgentTeamListModel, AgentTeamListState (+8 more)

### Community 25 - "i18nKey"
Cohesion: 0.11
Nodes (13): TriageState, button, choose(), emit, i18n, menuOpen, i18n, props (+5 more)

### Community 26 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (18): stopRun(), fetchIntegration(), ofRun(), busy, canAct, code, finished, IntegrationContext (+10 more)

### Community 27 - "useScreenState.ts"
Cohesion: 0.12
Nodes (11): @simpleerp/api-client@*, @simpleerp/api-client, narrow, t, online, props, t, Loaded (+3 more)

### Community 28 - "useRunResume.ts"
Cohesion: 0.19
Nodes (15): Updated, fetchCheckpoint(), fetchRuns(), RunFailure, RunRow, RunStage, failureOf(), LIVE (+7 more)

### Community 29 - "TriageBoardView.vue"
Cohesion: 0.12
Nodes (13): actionsDisabled, COLUMNS, errorCode, failed, i18n, loading, now, { online } (+5 more)

### Community 30 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 31 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 32 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 33 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 34 - "WorkerHandoffsListView.vue"
Cohesion: 0.14
Nodes (14): HandoffState, ACTION_ROLES, HANDOFF_STATES, STATE_TONES, actions, CLOSED_STATES, COLUMN_FIELDS, columns (+6 more)

### Community 35 - "useIntegrationText.ts"
Cohesion: 0.17
Nodes (11): IntegrationResource, Conflict, locale, props, t, time, t, Catalogue (+3 more)

### Community 36 - "triageList.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriageView, i18n, items, props, FACETS (+6 more)

### Community 37 - "TriageListTable.vue"
Cohesion: 0.15
Nodes (11): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+3 more)

### Community 38 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 39 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, jsdom@*, @types/node@*, @vue/test-utils@*, axe-core (+5 more)

### Community 40 - "stores/duplicates.ts"
Cohesion: 0.28
Nodes (7): DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer, FiledRequest, DuplicatesStatus

### Community 41 - "package.json"
Cohesion: 0.17
Nodes (11): @playwright/test@*, typescript@*, engines, node, license, name, private, type (+3 more)

### Community 42 - "t"
Cohesion: 0.17
Nodes (12): actions, columns, savedViews, actions, columns, savedViews, lookup(), resultCount (+4 more)

### Community 43 - "eslint.config.js"
Cohesion: 0.18
Nodes (10): @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, @eslint/js, eslint-plugin-vue, globals (+2 more)

### Community 44 - "useContractApproval.ts"
Cohesion: 0.29
Nodes (9): ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES, Overlap, ContractApprovalScreen (+1 more)

### Community 45 - "agentTeamActions.ts"
Cohesion: 0.38
Nodes (9): abandonRun(), moveRun(), post(), refuseContract(), rerunRun(), reviseContract(), sendBlockers(), sendToRepair() (+1 more)

### Community 46 - "useWorkContract.ts"
Cohesion: 0.36
Nodes (7): stopContractRun(), fetchContract(), useAgentTeamRefusals, useScreenState(), readReason(), useWorkContract(), load()

### Community 47 - "IntakeClient"
Cohesion: 0.27
Nodes (5): IntakeClient, IntakeInput, IntakeReceipt, RequestItem, TicketDraft

### Community 48 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 49 - "CommitId.vue"
Cohesion: 0.22
Nodes (6): stateLabel(), t, copied, props, short, t

### Community 50 - "vue"
Cohesion: 0.22
Nodes (6): vue, props, timer, visible, *.vue, LoadProgress

### Community 51 - "useContractApproval"
Cohesion: 0.39
Nodes (7): approveContract(), fetchApprovals(), useContractApproval(), act(), approve(), describe(), withComment()

### Community 52 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 53 - "pinia"
Cohesion: 0.29
Nodes (7): dependencies, lucide-vue-next@*, pinia@*, vue@*, vue-router@*, lucide-vue-next, pinia

### Community 54 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 55 - "useWorkContractsList"
Cohesion: 0.48
Nodes (7): fetchContracts(), useWorkContractsList(), checksText(), countOf(), gapsText(), load(), valueOptions()

### Community 56 - "createIntakeClient"
Cohesion: 0.33
Nodes (7): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), toBase64()

### Community 57 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 58 - "DuplicateRow.vue"
Cohesion: 0.33
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 59 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): RFC-9457, IntakeError, IntakeErrorKind, IntakeProblem

### Community 60 - "@vitejs/plugin-vue"
Cohesion: 0.33
Nodes (4): @vitejs/plugin-vue@*, vitest@*, @vitejs/plugin-vue, vitest

### Community 61 - "useWorkerHandoffsList"
Cohesion: 0.47
Nodes (6): fetchHandoffs(), useWorkerHandoffsList(), countOf(), load(), valueOptions(), badgeKey()

### Community 62 - "states/OfflineBanner.vue"
Cohesion: 0.40
Nodes (4): i18n, { online }, Connection, useConnection()

### Community 63 - "useWorkerHandoffsText.ts"
Cohesion: 0.40
Nodes (3): Catalogue, find(), useWorkerHandoffsText()

### Community 64 - "useLoadProgress"
Cohesion: 0.60
Nodes (6): useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 65 - "reload"
Cohesion: 0.33
Nodes (6): chooseView(), clearFilters(), onSort(), reload(), removeChip(), toggleFacet()

### Community 67 - "CountChart.vue"
Cohesion: 0.40
Nodes (4): height, max, props, summary

### Community 68 - "createDuplicatesClient"
Cohesion: 1.00
Nodes (3): createDuplicatesClient(), attempt(), call()

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 655 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `WorkerHandoffView.vue`, `createDevopsI18n.ts`, `RepairCyclesView.vue`, `ContractBody.vue`, `DraftPullRequestView.vue`, `RunResumeView.vue`, `AgentTeamList.vue`, `TriagesListView.vue`, `AgentRolesListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `VerificationsListView.vue`, `RunCheckpointsListView.vue`, `ApprovalTable.vue`, `UserTicketView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `WorkContractsListView.vue`, `RequestFeatureView.vue`, `useWorkContractsList.ts`, `i18nKey`, `IntegrationView.vue`, `useScreenState.ts`, `useRunResume.ts`, `TriageBoardView.vue`, `TriageRow.vue`, `DuplicatesView.vue`, `WorkerHandoffsListView.vue`, `useIntegrationText.ts`, `triageList.ts`, `TriageListTable.vue`, `stores/duplicates.ts`, `package.json`, `useContractApproval.ts`, `useWorkContract.ts`, `usePagedList.ts`, `CommitId.vue`, `IntegrationPicks.vue`, `pinia`, `SeveritySelect.vue`, `DuplicateRow.vue`, `states/OfflineBanner.vue`, `useWorkerHandoffsText.ts`, `CountChart.vue`, `useOnline.ts`?**
  _High betweenness centrality (0.434) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `CandidateVerificationView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05844155844155844 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `WorkerHandoffView.vue`, `createDevopsI18n.ts`, `RepairCyclesView.vue`, `ContractBody.vue`, `DraftPullRequestView.vue`, `RunResumeView.vue`, `AgentTeamList.vue`, `TriagesListView.vue`, `AgentRolesListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `VerificationsListView.vue`, `ApprovalTable.vue`, `UserTicketView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `WorkContractsListView.vue`, `RequestFeatureView.vue`, `useScreenState.ts`, `TriageBoardView.vue`, `TriageRow.vue`, `DuplicatesView.vue`, `useIntegrationText.ts`, `triageList.ts`, `TriageListTable.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`, `states/OfflineBanner.vue`, `useWorkerHandoffsText.ts`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Should `AgentWorkersView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05714285714285714 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `createDevopsI18n.ts` to `CandidateVerificationView.vue`, `AgentWorkersView.vue`, `WorkerHandoffView.vue`, `WorkerHandoffsListView.vue`, `RepairCyclesView.vue`, `TriageListTable.vue`, `DraftPullRequestView.vue`, `ContractBody.vue`, `package.json`, `AgentRolesListView.vue`, `VerificationsListView.vue`, `RunCheckpointsListView.vue`, `UserTicketView.vue`, `pinia`, `WorkContractsListView.vue`, `IntegrationView.vue`, `DuplicatesView.vue`?**
  _High betweenness centrality (0.038) - this node is a cross-community bridge._
- **Should `WorkerHandoffView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.055272108843537414 - nodes in this community are weakly interconnected._