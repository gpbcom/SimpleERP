# Graph Report - devops

## Corpus Check
- 262 files · ~64,779 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1741 nodes · 3433 edges · 85 communities (79 shown, 6 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 62 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- i18nKey
- AgentRightsView.vue
- routes.ts
- CandidateVerificationView.vue
- RepairCyclesView.vue
- ContractBody.vue
- WorkListView.vue
- WorkerHandoffsListView.vue
- WorkerHandoffView.vue
- RunResumeView.vue
- DraftPullRequestView.vue
- TriagesListView.vue
- AgentCostsView.vue
- WorkContractsListView.vue
- agentTeamClient.ts
- RunCheckpointsListView.vue
- ReportBugView.vue
- AggregatedList.vue
- WorkersTable.vue
- AgentTeamList.vue
- ApprovalsView.vue
- VerificationsListView.vue
- intakeClient.ts
- workTypes.ts
- CommitId.vue
- AgentQualityView.vue
- UserTicketView.vue
- AgentRolesListView.vue
- TriageFacets.vue
- ScreenshotMasker.vue
- useAgentRolesList.ts
- RequestFeatureView.vue
- DuplicateRow.vue
- triagesTypes.ts
- DuplicatesView.vue
- agentTeamActions.ts
- AgentWorkersView.vue
- ContractApprovalView.vue
- IntegrationView.vue
- TriageRow.vue
- compilerOptions
- compilerOptions
- useRunResume.ts
- TriageBoardView.vue
- useScreenState.ts
- devDependencies
- TriageBadges.vue
- SpecsFeatureView.vue
- compilerOptions
- TriageListTable.vue
- vue
- revisionClient.ts
- createDevopsI18n.ts
- RevisionsView.vue
- package.json
- triageList.ts
- eslint.config.js
- useContractApproval.ts
- AppShell.vue
- IntakeClient
- currentRoles.ts
- SpecChecksView.vue
- DataTable.vue
- usePagedList.ts
- ApprovalTable.vue
- FixPullRequestView.vue
- pinia
- useContractApproval
- useLoadProgress
- scripts
- createIntakeClient
- SeveritySelect.vue
- intakeError.ts
- @vitejs/plugin-vue
- createDevopsApp.ts
- FormField.vue
- reload
- useAgentTeamList
- createRevisionClient
- LoadProgress.vue
- emit
- rowRecord
- tsconfig.json
- @playwright/test@*
- vite@*

## God Nodes (most connected - your core abstractions)
1. `vue` - 109 edges
2. `i18nKey` - 54 edges
3. `vue-router` - 44 edges
4. `useCurrentRolesStore` - 19 edges
5. `@simpleerp/api-client` - 18 edges
6. `post()` - 17 edges
7. `useScreenState()` - 16 edges
8. `compilerOptions` - 16 edges
9. `compilerOptions` - 16 edges
10. `useRunResume()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  src/views/agentTeam/shared/useScreenState.ts → src/components/triageList/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/triages/TriagesListView.vue → src/components/shared/OfflineBanner.vue
- `columns` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/agentRoles/AgentRolesListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue
- `savedViews` --calls--> `t()`  [INFERRED]
  src/views/agentTeam/agentRoles/AgentRolesListView.vue → src/views/agentTeam/shared/list/AgentTeamList.vue

## Import Cycles
- None detected.

## Communities (85 total, 6 thin omitted)

### Community 0 - "i18nKey"
Cohesion: 0.05
Nodes (34): workClient, props, resolvedTone, STATE_TONES, i18nKey, i18n, route, i18n (+26 more)

### Community 1 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 2 - "routes.ts"
Cohesion: 0.08
Nodes (28): vue-router, columns, facets, kpis, columns, facets, kpis, intakeRoutes (+20 more)

### Community 3 - "CandidateVerificationView.vue"
Cohesion: 0.07
Nodes (33): fetchVerification(), DataTableColumn, BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord (+25 more)

### Community 4 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 5 - "ContractBody.vue"
Cohesion: 0.07
Nodes (34): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+26 more)

### Community 6 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 7 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 8 - "WorkerHandoffView.vue"
Cohesion: 0.07
Nodes (36): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+28 more)

### Community 9 - "RunResumeView.vue"
Cohesion: 0.07
Nodes (32): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+24 more)

### Community 10 - "DraftPullRequestView.vue"
Cohesion: 0.09
Nodes (30): askDraftChanges(), followDraft(), fetchDraft(), t, t, props, t, tone (+22 more)

### Community 11 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 12 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 13 - "WorkContractsListView.vue"
Cohesion: 0.09
Nodes (28): fetchContracts(), ContractState, AgentTeamView, FacetField, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 14 - "agentTeamClient.ts"
Cohesion: 0.10
Nodes (30): fetchHandoff(), list(), one(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery() (+22 more)

### Community 15 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (24): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+16 more)

### Community 16 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 17 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (29): attentionCount, busy, chartItems, chips, chooseView(), clearFilters(), columns, errorReference (+21 more)

### Community 18 - "WorkersTable.vue"
Cohesion: 0.09
Nodes (22): Params, Blocker, Money, RoleState, useWorkersText(), Worker, WorkersItem, WorkerState (+14 more)

### Community 19 - "AgentTeamList.vue"
Cohesion: 0.06
Nodes (26): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, CONTROL_KEYS, createAction (+18 more)

### Community 20 - "ApprovalsView.vue"
Cohesion: 0.09
Nodes (17): ApprovalClient, approvalClient, ApprovalClientOptions, createApprovalClient(), attempt(), send(), ApprovalQueue, SpecChecksState (+9 more)

### Community 21 - "VerificationsListView.vue"
Cohesion: 0.09
Nodes (22): fetchVerifications(), VerificationState, AgentTeamAction, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 22 - "intakeClient.ts"
Cohesion: 0.13
Nodes (22): RETRIED_STATUSES, IntakeClientOptions, IntakeSubmission, ListPage, ListQuery, MaskRegion, RequestKind, RequestListQuery (+14 more)

### Community 23 - "workTypes.ts"
Cohesion: 0.12
Nodes (22): WorkClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction, RootCause (+14 more)

### Community 24 - "CommitId.vue"
Cohesion: 0.09
Nodes (22): Conflict, locale, props, t, time, stateLabel(), t, COLUMNS (+14 more)

### Community 25 - "AgentQualityView.vue"
Cohesion: 0.09
Nodes (22): @simpleerp/api-client, AgentQualityClient, agentQualityClient, AgentQualityClientOptions, createAgentQualityClient(), attempt(), call(), KindQuality (+14 more)

### Community 26 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 27 - "AgentRolesListView.vue"
Cohesion: 0.10
Nodes (20): RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router, { t, locale } (+12 more)

### Community 28 - "TriageFacets.vue"
Cohesion: 0.08
Nodes (22): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+14 more)

### Community 29 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 30 - "useAgentRolesList.ts"
Cohesion: 0.20
Nodes (21): fetchRoles(), CountChartItem, KpiItem, AgentRolesListModel, budgetText(), FacetField, toolsText(), load() (+13 more)

### Community 31 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 32 - "DuplicateRow.vue"
Cohesion: 0.14
Nodes (17): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+9 more)

### Community 33 - "triagesTypes.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 34 - "DuplicatesView.vue"
Cohesion: 0.11
Nodes (18): i18n, { online }, Connection, useConnection(), code, enabled, errorTitle, i18n (+10 more)

### Community 35 - "agentTeamActions.ts"
Cohesion: 0.20
Nodes (16): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), reviseContract(), sendBlockers() (+8 more)

### Community 36 - "AgentWorkersView.vue"
Cohesion: 0.12
Nodes (16): fetchWorkers(), ofRun(), act(), acting, canAct, locked, offline, onStopRun() (+8 more)

### Community 37 - "ContractApprovalView.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, screen (+4 more)

### Community 38 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (17): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+9 more)

### Community 39 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 40 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 41 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 42 - "useRunResume.ts"
Cohesion: 0.21
Nodes (14): fetchCheckpoint(), fetchRuns(), RunFailure, failureOf(), LIVE, RunResume, useRunResume(), apply() (+6 more)

### Community 43 - "TriageBoardView.vue"
Cohesion: 0.12
Nodes (13): actionsDisabled, COLUMNS, errorCode, failed, i18n, loading, now, { online } (+5 more)

### Community 44 - "useScreenState.ts"
Cohesion: 0.14
Nodes (9): narrow, t, online, props, t, Loaded, Refusal, SharedKey (+1 more)

### Community 45 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, jsdom@*, typescript@*, @vue/test-utils@*, vue-tsc@* (+7 more)

### Community 46 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 47 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 48 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 49 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 50 - "vue"
Cohesion: 0.15
Nodes (10): vue, height, max, props, summary, i18n, items, props (+2 more)

### Community 51 - "revisionClient.ts"
Cohesion: 0.21
Nodes (9): RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision, RevisionComment, RevisionPage, RevisionRound (+1 more)

### Community 52 - "createDevopsI18n.ts"
Cohesion: 0.19
Nodes (11): Catalogue, DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules, pickLanguage(), Translate (+3 more)

### Community 53 - "RevisionsView.vue"
Cohesion: 0.15
Nodes (6): failed, i18n, replaced, roles, sending, typed

### Community 54 - "package.json"
Cohesion: 0.17
Nodes (11): @types/jsdom@*, @types/node@*, engines, node, license, name, private, type (+3 more)

### Community 55 - "triageList.ts"
Cohesion: 0.18
Nodes (11): createTriagesClient(), attempt(), call(), TriageView, FACETS, TRANSITIONS, TriageChip, TriageFacet (+3 more)

### Community 56 - "eslint.config.js"
Cohesion: 0.18
Nodes (10): @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, @eslint/js, eslint-plugin-vue, globals (+2 more)

### Community 57 - "useContractApproval.ts"
Cohesion: 0.29
Nodes (9): ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES, Overlap, ContractApprovalScreen (+1 more)

### Community 58 - "AppShell.vue"
Cohesion: 0.20
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 59 - "IntakeClient"
Cohesion: 0.27
Nodes (5): IntakeClient, IntakeInput, IntakeReceipt, RequestItem, TicketDraft

### Community 60 - "currentRoles.ts"
Cohesion: 0.33
Nodes (6): fetchCurrentRoles(), MeAnswer, createDevopsRouter(), requireRole(), routes, useCurrentRolesStore

### Community 61 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 62 - "DataTable.vue"
Cohesion: 0.27
Nodes (8): DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy(), toggle()

### Community 63 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 64 - "ApprovalTable.vue"
Cohesion: 0.24
Nodes (6): columns, emit, flags(), props, rows, t

### Community 65 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 66 - "pinia"
Cohesion: 0.25
Nodes (8): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia

### Community 67 - "useContractApproval"
Cohesion: 0.39
Nodes (7): approveContract(), fetchApprovals(), useContractApproval(), act(), approve(), describe(), withComment()

### Community 68 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 69 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 70 - "createIntakeClient"
Cohesion: 0.33
Nodes (7): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), toBase64()

### Community 71 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 72 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): RFC-9457, IntakeError, IntakeErrorKind, IntakeProblem

### Community 73 - "@vitejs/plugin-vue"
Cohesion: 0.33
Nodes (4): @vitejs/plugin-vue@*, vitest@*, @vitejs/plugin-vue, vitest

### Community 75 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 76 - "reload"
Cohesion: 0.33
Nodes (6): chooseView(), clearFilters(), onSort(), reload(), removeChip(), toggleFacet()

### Community 78 - "createRevisionClient"
Cohesion: 1.00
Nodes (3): createRevisionClient(), attempt(), send()

### Community 80 - "emit"
Cohesion: 0.67
Nodes (3): emit, onToolbar(), run()

### Community 81 - "rowRecord"
Cohesion: 0.67
Nodes (3): rowRecord(), rowsOf(), selectedRows

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 865 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `i18nKey`, `AgentRightsView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `ContractBody.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `WorkerHandoffView.vue`, `RunResumeView.vue`, `DraftPullRequestView.vue`, `TriagesListView.vue`, `AgentCostsView.vue`, `WorkContractsListView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `WorkersTable.vue`, `AgentTeamList.vue`, `ApprovalsView.vue`, `VerificationsListView.vue`, `CommitId.vue`, `AgentQualityView.vue`, `UserTicketView.vue`, `AgentRolesListView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `useAgentRolesList.ts`, `RequestFeatureView.vue`, `DuplicateRow.vue`, `DuplicatesView.vue`, `agentTeamActions.ts`, `AgentWorkersView.vue`, `ContractApprovalView.vue`, `IntegrationView.vue`, `TriageRow.vue`, `useRunResume.ts`, `TriageBoardView.vue`, `useScreenState.ts`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `createDevopsI18n.ts`, `RevisionsView.vue`, `package.json`, `useContractApproval.ts`, `AppShell.vue`, `currentRoles.ts`, `SpecChecksView.vue`, `DataTable.vue`, `usePagedList.ts`, `ApprovalTable.vue`, `FixPullRequestView.vue`, `pinia`, `useLoadProgress`, `SeveritySelect.vue`, `createDevopsApp.ts`, `FormField.vue`, `LoadProgress.vue`?**
  _High betweenness centrality (0.425) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `i18nKey` be split into smaller, more focused modules?**
  _Cohesion score 0.048484848484848485 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `AgentRightsView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `ContractBody.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `WorkerHandoffView.vue`, `RunResumeView.vue`, `DraftPullRequestView.vue`, `TriagesListView.vue`, `AgentCostsView.vue`, `WorkContractsListView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `AggregatedList.vue`, `WorkersTable.vue`, `AgentTeamList.vue`, `ApprovalsView.vue`, `VerificationsListView.vue`, `CommitId.vue`, `AgentQualityView.vue`, `UserTicketView.vue`, `AgentRolesListView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `RequestFeatureView.vue`, `DuplicateRow.vue`, `DuplicatesView.vue`, `ContractApprovalView.vue`, `TriageRow.vue`, `TriageBoardView.vue`, `useScreenState.ts`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `vue`, `createDevopsI18n.ts`, `RevisionsView.vue`, `AppShell.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`?**
  _High betweenness centrality (0.058) - this node is a cross-community bridge._
- **Should `AgentRightsView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `routes.ts` to `i18nKey`, `AgentRightsView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `ContractBody.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `WorkerHandoffView.vue`, `DraftPullRequestView.vue`, `WorkContractsListView.vue`, `RunCheckpointsListView.vue`, `ApprovalsView.vue`, `VerificationsListView.vue`, `workTypes.ts`, `UserTicketView.vue`, `AgentRolesListView.vue`, `DuplicatesView.vue`, `AgentWorkersView.vue`, `IntegrationView.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `package.json`, `AppShell.vue`, `currentRoles.ts`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `pinia`?**
  _High betweenness centrality (0.055) - this node is a cross-community bridge._
- **Should `routes.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07770582793709528 - nodes in this community are weakly interconnected._