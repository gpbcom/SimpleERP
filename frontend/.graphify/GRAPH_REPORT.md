# Graph Report - frontend

## Corpus Check
- 314 files · ~64,013 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2024 nodes · 3663 edges · 133 communities (98 shown, 35 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 64 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- api-client/package.json
- UiModal.vue
- AgentWorkersView.vue
- DuplicatesView.vue
- AgentTeamList.vue
- RepairCyclesView.vue
- ContractBody.vue
- WorkerHandoffsListView.vue
- i18n/src/index.ts
- RunResumeView.vue
- TriagesListView.vue
- i18n/package.json
- config/package.json
- WorkContractsListView.vue
- createDevopsI18n.ts
- ref_vue
- ReportBugView.vue
- CandidateVerificationView.vue
- agentTeamClient.ts
- AgentRolesListView.vue
- RunCheckpointsListView.vue
- tokens/package.json
- VerificationsListView.vue
- intakeClient.ts
- UserTicketView.vue
- TriageBoardView.vue
- ScreenshotMasker.vue
- AggregatedList.vue
- RequestFeatureView.vue
- triages.ts
- compilerOptions
- AppSidebar.vue
- i18nKey
- ContractApprovalView.vue
- IntegrationView.vue
- useRunResume.ts
- TriageRow.vue
- devops/src/router/routes.ts
- compilerOptions
- compilerOptions
- HandoffContent.vue
- WorkerHandoffView.vue
- useScreenState.ts
- @simpleerp/i18n
- useDraftText.ts
- compilerOptions
- ui/package.json
- triageList.ts
- TriageFacets.vue
- TriageListTable.vue
- CommitId.vue
- dependencies
- devDependencies
- createBackofficePlugins.ts
- devDependencies
- useDraftPullRequest.ts
- HandoffActions.vue
- FacetPanel.vue
- useIntegrationText.ts
- ref_simpleerp_api_client
- compilerOptions
- useErrorStore
- compilerOptions
- compilerOptions
- dependencies
- useWorkContract.ts
- useContractApproval.ts
- DataTable.vue
- devDependencies
- backoffice/package.json
- ErrorOutlet.vue
- devops/package.json
- agentTeamActions.ts
- usePagedList.ts
- ApprovalTable.vue
- ref_vue_router
- compilerOptions
- VerificationChecks.vue
- api-client/tsconfig.json
- compilerOptions
- useContractApproval
- IntegrationPicks.vue
- scripts
- backoffice/src/main.ts
- scripts
- createIntakeClient
- SeveritySelect.vue
- DraftPullRequestView.vue
- intakeError.ts
- FormField.vue
- draftPullRequestTypes.ts
- useAgentTeamList
- reload
- scripts
- backoffice/src/env.d.ts
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- devops/tsconfig.json
- ui/src/env.d.ts
- @axe-core/playwright@*
- jsdom@*
- @playwright/test@*
- @types/jsdom@*
- @types/node@*
- vite@*
- @vitejs/plugin-vue@*
- vitest@*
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
1. `i18nKey` - 37 edges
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
  backoffice/src/stores/errors.ts → devops/src/components/triage-list/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  devops/src/views/agentTeam/shared/useScreenState.ts → devops/src/components/triage-list/TriageFacets.vue
- `columns` --calls--> `t()`  [INFERRED]
  devops/src/views/agentTeam/AgentRolesListView.vue → devops/src/views/agentTeam/shared/list/AgentTeamList.vue

## Import Cycles
- None detected.

## Communities (133 total, 35 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.06
Nodes (38): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+30 more)

### Community 1 - "api-client/package.json"
Cohesion: 0.05
Nodes (48): dependencies, openapi-fetch@*, devDependencies, eslint@*, globals@*, openapi-typescript@*, prettier@*, @simpleerp/config@* (+40 more)

### Community 2 - "UiModal.vue"
Cohesion: 0.05
Nodes (41): attributes, emit, inert, isLink, onClick(), props, clickable, emit (+33 more)

### Community 3 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, Blocker, Money, RoleState, useWorkersText(), Worker, WorkersItem (+29 more)

### Community 4 - "DuplicatesView.vue"
Cohesion: 0.06
Nodes (38): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+30 more)

### Community 5 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 6 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 7 - "ContractBody.vue"
Cohesion: 0.07
Nodes (34): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+26 more)

### Community 8 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 9 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 10 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 11 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 12 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 13 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 14 - "WorkContractsListView.vue"
Cohesion: 0.08
Nodes (27): fetchContracts(), ContractState, AgentTeamAction, useWorkContractsList(), checksText(), countOf(), gapsText(), load() (+19 more)

### Community 15 - "createDevopsI18n.ts"
Cohesion: 0.08
Nodes (23): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+15 more)

### Community 16 - "ref_vue"
Cohesion: 0.16
Nodes (25): RunCheckpoint, Verification, WorkerHandoff, CountChartItem, height, max, props, summary (+17 more)

### Community 17 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 18 - "CandidateVerificationView.vue"
Cohesion: 0.11
Nodes (23): BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationFindingRecord, VerificationRecord, VerificationVerdict, find() (+15 more)

### Community 19 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (28): fetchVerification(), list(), ofRun(), one(), ProblemValues, resolveBaseUrl(), scalarValues(), send() (+20 more)

### Community 20 - "AgentRolesListView.vue"
Cohesion: 0.11
Nodes (25): fetchRoles(), RoleState, ACTION_ROLES, ATTENTION_FIRST_ROLES, badgeKey(), ROLE_STATES, STATE_TONES, WRITES_VALUES (+17 more)

### Community 21 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (23): fetchCheckpoints(), ACTION_ROLES, CHECKPOINT_STATES, DEFAULT_VIEWS, hasCause(), SAVED_VIEWS, STATE_TONES, stateKey() (+15 more)

### Community 22 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 23 - "VerificationsListView.vue"
Cohesion: 0.09
Nodes (22): fetchVerifications(), VerificationState, AgentTeamColumn, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 24 - "intakeClient.ts"
Cohesion: 0.15
Nodes (19): IntakeClient, RETRIED_STATUSES, IntakeClientOptions, IntakeInput, IntakeReceipt, IntakeSubmission, ListPage, ListQuery (+11 more)

### Community 25 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 26 - "TriageBoardView.vue"
Cohesion: 0.08
Nodes (20): props, timer, visible, i18n, { online }, Connection, useConnection(), actionsDisabled (+12 more)

### Community 27 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 28 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (24): attentionCount, busy, chartItems, chips, columns, errorReference, facets, groups (+16 more)

### Community 29 - "RequestFeatureView.vue"
Cohesion: 0.09
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 30 - "triages.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire (+6 more)

### Community 31 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 32 - "AppSidebar.vue"
Cohesion: 0.12
Nodes (14): NavItem, NavItemId, navItems, layout, phone, collapsed, items, layout (+6 more)

### Community 33 - "i18nKey"
Cohesion: 0.11
Nodes (13): TriageState, button, choose(), emit, i18n, menuOpen, i18n, props (+5 more)

### Community 34 - "ContractApprovalView.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, Catalogue (+4 more)

### Community 35 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (17): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+9 more)

### Community 36 - "useRunResume.ts"
Cohesion: 0.19
Nodes (15): Updated, fetchCheckpoint(), fetchRuns(), RunFailure, RunRow, RunStage, failureOf(), LIVE (+7 more)

### Community 37 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 38 - "devops/src/router/routes.ts"
Cohesion: 0.16
Nodes (11): intakeRoutes, userTicketRoutes, ListConfig, ListRequest, client, config, listRoutes, client (+3 more)

### Community 39 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 40 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 41 - "HandoffContent.vue"
Cohesion: 0.15
Nodes (15): checkColumns, checkRows, commitColumns, commitRows, i18n, props, t(), BADGE_TONES (+7 more)

### Community 42 - "WorkerHandoffView.vue"
Cohesion: 0.15
Nodes (13): fetchHandoff(), act(), failed, handoffId, i18n, loadedState, maintainer, onClear() (+5 more)

### Community 43 - "useScreenState.ts"
Cohesion: 0.14
Nodes (9): narrow, t, online, props, t, Loaded, Refusal, SharedKey (+1 more)

### Community 44 - "@simpleerp/i18n"
Cohesion: 0.16
Nodes (10): @simpleerp/i18n@*, { t }, { t }, theme, { t }, readStored(), ResolvedTheme, ThemePreference (+2 more)

### Community 45 - "useDraftText.ts"
Cohesion: 0.20
Nodes (9): t, t, DraftPullRequest, formatDate, t, find(), Tree, useDraftDate() (+1 more)

### Community 46 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 47 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 48 - "triageList.ts"
Cohesion: 0.15
Nodes (12): TriageView, i18n, items, props, FACETS, TRANSITIONS, TriageCellChange, TriageChip (+4 more)

### Community 49 - "TriageFacets.vue"
Cohesion: 0.16
Nodes (11): FacetGroup, button, close(), closeButton, emit, i18n, onKey(), open (+3 more)

### Community 50 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 51 - "CommitId.vue"
Cohesion: 0.16
Nodes (9): props, t, tone, stateLabel(), t, copied, props, short (+1 more)

### Community 53 - "dependencies"
Cohesion: 0.15
Nodes (13): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/tokens@*, vue@*, vue-router@*, lucide-vue-next (+5 more)

### Community 54 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, eslint@*, globals@*, @simpleerp/config@*, typescript@*, @vue/test-utils@*, axe-core (+5 more)

### Community 55 - "createBackofficePlugins.ts"
Cohesion: 0.31
Nodes (7): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter()

### Community 56 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 57 - "useDraftPullRequest.ts"
Cohesion: 0.28
Nodes (10): askDraftChanges(), followDraft(), fetchDraft(), fetchCurrentRoles(), MeAnswer, useCurrentRolesStore, useDraftPullRequest(), follow() (+2 more)

### Community 58 - "HandoffActions.vue"
Cohesion: 0.18
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 59 - "FacetPanel.vue"
Cohesion: 0.18
Nodes (10): button, close(), emit, FacetOption, onDocumentKey(), open, phone, props (+2 more)

### Community 60 - "useIntegrationText.ts"
Cohesion: 0.19
Nodes (9): Conflict, locale, props, t, time, Catalogue, IntegrationText, useIntegrationLocale() (+1 more)

### Community 61 - "ref_simpleerp_api_client"
Cohesion: 0.30
Nodes (7): CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal()

### Community 62 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 63 - "useErrorStore"
Cohesion: 0.20
Nodes (4): FieldErrors, useFieldErrors(), useErrorStore, show()

### Community 64 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 65 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 66 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 67 - "useWorkContract.ts"
Cohesion: 0.33
Nodes (8): reviseContract(), stopContractRun(), fetchContract(), useAgentTeamRefusals, useScreenState(), readReason(), useWorkContract(), load()

### Community 68 - "useContractApproval.ts"
Cohesion: 0.29
Nodes (9): ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES, Overlap, ContractApprovalScreen (+1 more)

### Community 69 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 70 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 71 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): vue-tsc@*, engines, node, vue-tsc, license, name, private, type (+1 more)

### Community 72 - "ErrorOutlet.vue"
Cohesion: 0.20
Nodes (9): @simpleerp/ui@*, app, { banner, dialog }, errors, own, t(), label, title (+1 more)

### Community 73 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 74 - "agentTeamActions.ts"
Cohesion: 0.38
Nodes (9): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), sendBlockers(), sendToRepair() (+1 more)

### Community 75 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 76 - "ApprovalTable.vue"
Cohesion: 0.24
Nodes (6): columns, emit, flags(), props, rows, t

### Community 77 - "ref_vue_router"
Cohesion: 0.31
Nodes (5): routes, vue-router, RouteMeta, route, { t }

### Community 78 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 79 - "VerificationChecks.vue"
Cohesion: 0.28
Nodes (7): VerificationCheckRecord, columns, output, props, rows, t, unreadable

### Community 80 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 81 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 82 - "useContractApproval"
Cohesion: 0.39
Nodes (7): approveContract(), fetchApprovals(), useContractApproval(), act(), approve(), describe(), withComment()

### Community 83 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 84 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 85 - "backoffice/src/main.ts"
Cohesion: 0.38
Nodes (3): checkPlatform(), callPlatform(), { app, router }

### Community 86 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 87 - "createIntakeClient"
Cohesion: 0.33
Nodes (7): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), toBase64()

### Community 88 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 89 - "DraftPullRequestView.vue"
Cohesion: 0.33
Nodes (6): draft, loading, offline, problemText, route, t

### Community 90 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): IntakeError, IntakeErrorKind, IntakeProblem, RFC-9457

### Community 91 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 92 - "draftPullRequestTypes.ts"
Cohesion: 0.33
Nodes (5): DraftCommand, DraftContext, DraftProblem, DraftScreenshot, DraftState

### Community 94 - "reload"
Cohesion: 0.40
Nodes (5): chooseView(), clearFilters(), onFacets(), reload(), removeChip()

### Community 95 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 96 - "backoffice/src/env.d.ts"
Cohesion: 0.50
Nodes (3): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue

### Community 97 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 98 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 99 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 909 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `AppSidebar.vue`, `backoffice/package.json`, `ErrorOutlet.vue`, `ref_vue_router`, `createBackofficePlugins.ts`, `ref_simpleerp_api_client`, `useErrorStore`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058653846153846154 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `AgentWorkersView.vue`, `DuplicatesView.vue`, `AgentTeamList.vue`, `RepairCyclesView.vue`, `ContractBody.vue`, `WorkerHandoffsListView.vue`, `RunResumeView.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `createDevopsI18n.ts`, `ReportBugView.vue`, `CandidateVerificationView.vue`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `UserTicketView.vue`, `TriageBoardView.vue`, `ScreenshotMasker.vue`, `AggregatedList.vue`, `RequestFeatureView.vue`, `ContractApprovalView.vue`, `TriageRow.vue`, `HandoffContent.vue`, `WorkerHandoffView.vue`, `useScreenState.ts`, `useDraftText.ts`, `triageList.ts`, `TriageFacets.vue`, `TriageListTable.vue`, `HandoffActions.vue`, `useIntegrationText.ts`, `SeveritySelect.vue`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `api-client/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.050816696914700546 - nodes in this community are weakly interconnected._
- **Why does `scripts` connect `scripts` to `backoffice/package.json`?**
  _High betweenness centrality (0.010) - this node is a cross-community bridge._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._