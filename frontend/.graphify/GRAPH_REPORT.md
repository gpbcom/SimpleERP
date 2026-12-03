# Graph Report - frontend

## Corpus Check
- 333 files · ~72,822 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2207 nodes · 4061 edges · 136 communities (102 shown, 34 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 68 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- api-client/package.json
- UiModal.vue
- WorkerHandoffsListView.vue
- CandidateVerificationView.vue
- RepairCyclesView.vue
- AggregatedList.vue
- WorkListView.vue
- i18nKey
- i18n/src/index.ts
- DraftPullRequestView.vue
- RunResumeView.vue
- TriagesListView.vue
- i18n/package.json
- IntegrationView.vue
- config/package.json
- WorkContractsListView.vue
- AgentRolesListView.vue
- devops/src/router/routes.ts
- ReportBugView.vue
- agentTeamClient.ts
- WorkersTable.vue
- AgentTeamList.vue
- RunCheckpointsListView.vue
- VerificationsListView.vue
- intakeClient.ts
- CommitId.vue
- tokens/package.json
- ErrorMessage.vue
- UserTicketView.vue
- workTypes.ts
- ScreenshotMasker.vue
- TriageFacets.vue
- useWorkContract.ts
- triagesTypes.ts
- ContractBody.vue
- RequestFeatureView.vue
- compilerOptions
- TriageBoardView.vue
- AppSidebar.vue
- useRunResume.ts
- createDevopsI18n.ts
- useRunCheckpointsList.ts
- platformClient.ts
- useContractApproval.ts
- AgentWorkersView.vue
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- ref_pinia
- HandoffContent.vue
- dependencies
- devDependencies
- ref_vue
- TriageBadges.vue
- SpecsFeatureView.vue
- WorkScreenFrame.vue
- compilerOptions
- ui/package.json
- triageList.ts
- TriageListTable.vue
- devDependencies
- agentTeamActions.ts
- duplicates.ts
- BugOrFeatureRequestsView.vue
- WorkerHandoffView.vue
- createBackofficePlugins.ts
- HandoffActions.vue
- compilerOptions
- ref_vue_router
- useErrorStore
- compilerOptions
- compilerOptions
- dependencies
- intakeError.ts
- devops/src/shell/AppShell.vue
- devDependencies
- backoffice/package.json
- devops/package.json
- currentRoles.ts
- SpecChecksView.vue
- DataTable.vue
- FixPullRequestView.vue
- compilerOptions
- api-client/tsconfig.json
- compilerOptions
- useLoadProgress
- scripts
- scripts
- SeveritySelect.vue
- @simpleerp/i18n
- DuplicateRow.vue
- FormField.vue
- reload
- useAgentTeamList
- scripts
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- createDuplicatesClient
- LoadProgress.vue
- emit
- rowRecord
- devops/tsconfig.json
- @axe-core/playwright@*
- globals@*
- jsdom@*
- @types/node@*
- typescript@*
- @vitejs/plugin-vue@*
- @vue/test-utils@*
- @eslint/js@*
- globals@*
- jsdom@*
- @playwright/test@*
- @types/node@*
- typescript@*
- typescript-eslint@*
- vite@*
- vitest@*
- vue-eslint-parser@*
- vue-tsc@*
- eslint@*
- globals@*
- jsdom@*
- postcss@*
- @simpleerp/config@*
- @testing-library/user-event@*
- @types/node@*
- @vitejs/plugin-vue@*
- vitest@*
- @vue/test-utils@*
- vue-tsc@*

## God Nodes (most connected - your core abstractions)
1. `i18nKey` - 48 edges
2. `post()` - 17 edges
3. `useScreenState()` - 16 edges
4. `compilerOptions` - 16 edges
5. `compilerOptions` - 16 edges
6. `useCurrentRolesStore` - 15 edges
7. `useRunResume()` - 15 edges
8. `t()` - 15 edges
9. `KpiItem` - 14 edges
10. `@simpleerp/i18n` - 13 edges

## Surprising Connections (you probably didn't know these)
- `useErrorStore` --indirect_call--> `show()`  [INFERRED]
  backoffice/src/stores/errors/errors.ts → devops/src/components/triageList/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  devops/src/views/agentTeam/shared/useScreenState.ts → devops/src/components/triageList/TriageFacets.vue
- `columns` --calls--> `t()`  [INFERRED]
  devops/src/views/agentTeam/agentRoles/AgentRolesListView.vue → devops/src/views/agentTeam/shared/list/AgentTeamList.vue

## Import Cycles
- None detected.

## Communities (136 total, 34 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.06
Nodes (38): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+30 more)

### Community 1 - "api-client/package.json"
Cohesion: 0.05
Nodes (48): dependencies, openapi-fetch@*, devDependencies, eslint@*, globals@*, openapi-typescript@*, prettier@*, @simpleerp/config@* (+40 more)

### Community 2 - "UiModal.vue"
Cohesion: 0.05
Nodes (41): attributes, emit, inert, isLink, onClick(), props, clickable, emit (+33 more)

### Community 3 - "WorkerHandoffsListView.vue"
Cohesion: 0.07
Nodes (37): fetchHandoffs(), HandoffState, WorkerHandoff, actions, columns, savedViews, actions, columns (+29 more)

### Community 4 - "CandidateVerificationView.vue"
Cohesion: 0.08
Nodes (33): fetchVerification(), DataTableColumn, BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord (+25 more)

### Community 5 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 6 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (35): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount, busy (+27 more)

### Community 7 - "WorkListView.vue"
Cohesion: 0.07
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 8 - "i18nKey"
Cohesion: 0.06
Nodes (23): workClient, props, resolvedTone, STATE_TONES, i18nKey, i18n, route, i18n (+15 more)

### Community 9 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 10 - "DraftPullRequestView.vue"
Cohesion: 0.09
Nodes (30): askDraftChanges(), followDraft(), fetchDraft(), t, t, props, t, tone (+22 more)

### Community 11 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 12 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 13 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 14 - "IntegrationView.vue"
Cohesion: 0.07
Nodes (27): stopRun(), fetchIntegration(), ofRun(), busy, canAct, code, finished, IntegrationContext (+19 more)

### Community 15 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 16 - "WorkContractsListView.vue"
Cohesion: 0.09
Nodes (28): fetchContracts(), ContractState, AgentTeamView, FacetField, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 17 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (27): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+19 more)

### Community 18 - "devops/src/router/routes.ts"
Cohesion: 0.09
Nodes (21): intakeRoutes, listRoutes, userTicketRoutes, COLUMNS, FACETS, KPIS, columns, kpis (+13 more)

### Community 19 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 20 - "agentTeamClient.ts"
Cohesion: 0.10
Nodes (29): fetchHandoff(), list(), one(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery() (+21 more)

### Community 21 - "WorkersTable.vue"
Cohesion: 0.09
Nodes (22): Params, Blocker, Money, RoleState, useWorkersText(), Worker, WorkersItem, WorkerState (+14 more)

### Community 22 - "AgentTeamList.vue"
Cohesion: 0.06
Nodes (26): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, CONTROL_KEYS, createAction (+18 more)

### Community 23 - "RunCheckpointsListView.vue"
Cohesion: 0.10
Nodes (23): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+15 more)

### Community 24 - "VerificationsListView.vue"
Cohesion: 0.08
Nodes (22): fetchVerifications(), VerificationState, AgentTeamAction, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 25 - "intakeClient.ts"
Cohesion: 0.14
Nodes (20): IntakeClient, RETRIED_STATUSES, IntakeClientOptions, IntakeInput, IntakeReceipt, IntakeSubmission, ListPage, ListQuery (+12 more)

### Community 26 - "CommitId.vue"
Cohesion: 0.09
Nodes (22): Conflict, locale, props, t, time, stateLabel(), t, COLUMNS (+14 more)

### Community 27 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 28 - "ErrorMessage.vue"
Cohesion: 0.09
Nodes (18): order, props, t, comment, emit, props, t, columns (+10 more)

### Community 29 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 30 - "workTypes.ts"
Cohesion: 0.13
Nodes (20): WorkClient, WorkClientOptions, AgentPullRequest, AgentTicket, Reproduction, RootCause, SpecCheckReport, SpecsFeature (+12 more)

### Community 31 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 32 - "TriageFacets.vue"
Cohesion: 0.09
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 33 - "useWorkContract.ts"
Cohesion: 0.11
Nodes (19): fetchContract(), ScreenStateName, t, ContractContext, ContractRecord, ContractState, Criterion, FINAL_STATES (+11 more)

### Community 34 - "triagesTypes.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire (+6 more)

### Community 35 - "ContractBody.vue"
Cohesion: 0.12
Nodes (20): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+12 more)

### Community 36 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 37 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 38 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (17): i18n, { online }, Connection, useConnection(), actionsDisabled, COLUMNS, errorCode, failed (+9 more)

### Community 39 - "AppSidebar.vue"
Cohesion: 0.13
Nodes (14): NavItem, NavItemId, navItems, layout, phone, collapsed, items, layout (+6 more)

### Community 40 - "useRunResume.ts"
Cohesion: 0.18
Nodes (16): fetchCheckpoint(), fetchRuns(), RunFailure, RunRow, RunStage, failureOf(), LIVE, RunResume (+8 more)

### Community 41 - "createDevopsI18n.ts"
Cohesion: 0.15
Nodes (13): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+5 more)

### Community 42 - "useRunCheckpointsList.ts"
Cohesion: 0.29
Nodes (15): CountChartItem, KpiItem, AgentRolesListModel, RunCheckpointsListModel, ValueField, AgentTeamFacet, AGENT_TEAM_PAGE_SIZE, AgentTeamListModel (+7 more)

### Community 43 - "platformClient.ts"
Cohesion: 0.19
Nodes (10): checkPlatform(), callPlatform(), CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams() (+2 more)

### Community 44 - "useContractApproval.ts"
Cohesion: 0.18
Nodes (15): approveContract(), fetchApprovals(), ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES (+7 more)

### Community 45 - "AgentWorkersView.vue"
Cohesion: 0.13
Nodes (15): fetchWorkers(), act(), acting, canAct, locked, offline, onStopRun(), onStopWorker() (+7 more)

### Community 46 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 47 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 48 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 49 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 50 - "ref_pinia"
Cohesion: 0.14
Nodes (13): app, { banner, dialog }, errors, own, t(), label, { t }, theme (+5 more)

### Community 51 - "HandoffContent.vue"
Cohesion: 0.15
Nodes (15): checkColumns, checkRows, commitColumns, commitRows, i18n, props, t(), BADGE_TONES (+7 more)

### Community 52 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/i18n@*, @simpleerp/tokens@*, @simpleerp/ui@*, vue@* (+8 more)

### Community 53 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, axe-core@*, eslint@*, @playwright/test@*, @simpleerp/config@*, @types/jsdom@*, vitest@*, vue-tsc@* (+7 more)

### Community 54 - "ref_vue"
Cohesion: 0.13
Nodes (10): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, height, max, props, summary, *.vue (+2 more)

### Community 55 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 56 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 57 - "WorkScreenFrame.vue"
Cohesion: 0.13
Nodes (11): i18n, offline, { online }, phase, progress, props, record, shown (+3 more)

### Community 58 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 59 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 60 - "triageList.ts"
Cohesion: 0.15
Nodes (12): TriageView, i18n, items, props, FACETS, TRANSITIONS, TriageChip, TriageFacet (+4 more)

### Community 61 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 63 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 64 - "agentTeamActions.ts"
Cohesion: 0.28
Nodes (12): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), reviseContract(), sendBlockers() (+4 more)

### Community 65 - "duplicates.ts"
Cohesion: 0.28
Nodes (7): DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer, FiledRequest, DuplicatesStatus

### Community 66 - "BugOrFeatureRequestsView.vue"
Cohesion: 0.21
Nodes (9): createIntakeClient(), pagePath(), client, config, ListRequest, client, config, client (+1 more)

### Community 67 - "WorkerHandoffView.vue"
Cohesion: 0.18
Nodes (11): act(), failed, handoffId, i18n, loadedState, maintainer, onClear(), onStop() (+3 more)

### Community 68 - "createBackofficePlugins.ts"
Cohesion: 0.33
Nodes (6): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale()

### Community 69 - "HandoffActions.vue"
Cohesion: 0.20
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 70 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 71 - "ref_vue_router"
Cohesion: 0.24
Nodes (6): createBackofficeRouter(), routes, vue-router, RouteMeta, route, { t }

### Community 72 - "useErrorStore"
Cohesion: 0.20
Nodes (4): FieldErrors, useFieldErrors(), useErrorStore, show()

### Community 73 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 74 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 75 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 76 - "intakeError.ts"
Cohesion: 0.18
Nodes (9): call(), submit(), pause(), readProblem(), toBase64(), IntakeError, IntakeErrorKind, IntakeProblem (+1 more)

### Community 77 - "devops/src/shell/AppShell.vue"
Cohesion: 0.20
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 78 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 79 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): vite@*, engines, node, vite, license, name, private, type (+1 more)

### Community 80 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 81 - "currentRoles.ts"
Cohesion: 0.33
Nodes (6): fetchCurrentRoles(), MeAnswer, createDevopsRouter(), requireRole(), routes, useCurrentRolesStore

### Community 82 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 83 - "DataTable.vue"
Cohesion: 0.27
Nodes (8): DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy(), toggle()

### Community 84 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 85 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 86 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 87 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 88 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 89 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 90 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 91 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 92 - "@simpleerp/i18n"
Cohesion: 0.33
Nodes (3): { t }, { t }, @simpleerp/i18n

### Community 93 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 94 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 95 - "reload"
Cohesion: 0.33
Nodes (6): chooseView(), clearFilters(), onSort(), reload(), removeChip(), toggleFacet()

### Community 97 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 98 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 99 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 100 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

### Community 102 - "createDuplicatesClient"
Cohesion: 1.00
Nodes (3): createDuplicatesClient(), attempt(), call()

### Community 104 - "emit"
Cohesion: 0.67
Nodes (3): emit, onToolbar(), run()

### Community 105 - "rowRecord"
Cohesion: 0.67
Nodes (3): rowRecord(), rowsOf(), selectedRows

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1026 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `createBackofficePlugins.ts`, `AppSidebar.vue`, `useErrorStore`, `ref_vue_router`, `platformClient.ts`, `backoffice/package.json`, `ref_pinia`, `dependencies`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058653846153846154 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `WorkerHandoffsListView.vue`, `CandidateVerificationView.vue`, `RepairCyclesView.vue`, `AggregatedList.vue`, `WorkListView.vue`, `DraftPullRequestView.vue`, `RunResumeView.vue`, `TriagesListView.vue`, `IntegrationView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `ReportBugView.vue`, `WorkersTable.vue`, `AgentTeamList.vue`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `CommitId.vue`, `ErrorMessage.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `TriageFacets.vue`, `ContractBody.vue`, `RequestFeatureView.vue`, `TriageBoardView.vue`, `createDevopsI18n.ts`, `TriageRow.vue`, `DuplicatesView.vue`, `HandoffContent.vue`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `WorkScreenFrame.vue`, `triageList.ts`, `TriageListTable.vue`, `WorkerHandoffView.vue`, `HandoffActions.vue`, `devops/src/shell/AppShell.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`?**
  _High betweenness centrality (0.027) - this node is a cross-community bridge._
- **Should `api-client/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.050816696914700546 - nodes in this community are weakly interconnected._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._
- **Should `WorkerHandoffsListView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.06871035940803383 - nodes in this community are weakly interconnected._