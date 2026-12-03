# Graph Report - frontend

## Corpus Check
- 339 files · ~73,083 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2215 nodes · 4064 edges · 142 communities (107 shown, 35 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 68 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- api-client/package.json
- UiModal.vue
- AgentWorkersView.vue
- intakeClient.ts
- AgentTeamList.vue
- RepairCyclesView.vue
- AggregatedList.vue
- WorkerHandoffsListView.vue
- WorkListView.vue
- i18nKey
- i18n/src/index.ts
- TriagesListView.vue
- ref_vue_router
- i18n/package.json
- config/package.json
- WorkContractsListView.vue
- AgentRolesListView.vue
- ReportBugView.vue
- DraftPullRequestView.vue
- VerificationsListView.vue
- agentTeamClient.ts
- RunCheckpointsListView.vue
- useAgentRolesList.ts
- tokens/package.json
- UserTicketView.vue
- useScreenState.ts
- workTypes.ts
- ScreenshotMasker.vue
- TriageFacets.vue
- TriageBoardView.vue
- RequestFeatureView.vue
- compilerOptions
- RunResumeView.vue
- triages.ts
- DataTable.vue
- ErrorMessage.vue
- IntegrationView.vue
- WorkScreenFrame.vue
- ContractApprovalView.vue
- useRunResume.ts
- createDevopsI18n.ts
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- agentTeamActions.ts
- triageList.ts
- useIntegrationText.ts
- HandoffContent.vue
- WorkerHandoffView.vue
- stores/duplicates.ts
- TriageBadges.vue
- CandidateVerificationView.vue
- SpecsFeatureView.vue
- compilerOptions
- ui/package.json
- dependencies
- AppSidebar.vue
- TriageListTable.vue
- WorkContractView.vue
- devDependencies
- ref_pinia
- devDependencies
- ref_simpleerp_api_client
- createBackofficePlugins.ts
- devops/src/shell/AppShell.vue
- CommitId.vue
- HandoffActions.vue
- compilerOptions
- compilerOptions
- compilerOptions
- dependencies
- useContractApproval.ts
- devDependencies
- backoffice/package.json
- ErrorOutlet.vue
- ref_vue
- useErrorStore
- devops/package.json
- currentRoles.ts
- SpecChecksView.vue
- ApprovalTable.vue
- OfflineNotice.vue
- ContractFooter.vue
- FixPullRequestView.vue
- PlaceholderView.vue
- @simpleerp/i18n
- compilerOptions
- VerificationChecks.vue
- RunsTable.vue
- api-client/tsconfig.json
- compilerOptions
- useContractApproval
- useLoadProgress
- IntegrationPicks.vue
- scripts
- backoffice/src/main.ts
- scripts
- SeveritySelect.vue
- DuplicateRow.vue
- FormField.vue
- useAgentTeamList
- scripts
- IntakeInput
- states/LoadProgress.vue
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- devops/tsconfig.json
- eslint@*
- jsdom@*
- @types/jsdom@*
- typescript@*
- vite@*
- @vitejs/plugin-vue@*
- vitest@*
- vue-tsc@*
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
  backoffice/src/stores/errors.ts → devops/src/components/triage-list/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `columns` --calls--> `t()`  [INFERRED]
  devops/src/views/agentTeam/AgentRolesListView.vue → devops/src/views/agentTeam/shared/list/AgentTeamList.vue
- `savedViews` --calls--> `t()`  [INFERRED]
  devops/src/views/agentTeam/AgentRolesListView.vue → devops/src/views/agentTeam/shared/list/AgentTeamList.vue

## Import Cycles
- None detected.

## Communities (142 total, 35 thin omitted)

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

### Community 4 - "intakeClient.ts"
Cohesion: 0.08
Nodes (36): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+28 more)

### Community 5 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 6 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 7 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (35): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount, busy (+27 more)

### Community 8 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 9 - "WorkListView.vue"
Cohesion: 0.07
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 10 - "i18nKey"
Cohesion: 0.06
Nodes (23): workClient, i18nKey, i18n, route, i18n, id, route, i18n (+15 more)

### Community 11 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 12 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 13 - "ref_vue_router"
Cohesion: 0.10
Nodes (21): intakeRoutes, userTicketRoutes, listRoutes, COLUMNS, FACETS, KPIS, columns, kpis (+13 more)

### Community 14 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 15 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 16 - "WorkContractsListView.vue"
Cohesion: 0.09
Nodes (26): fetchContracts(), ContractState, useWorkContractsList(), checksText(), countOf(), gapsText(), load(), valueOptions() (+18 more)

### Community 17 - "AgentRolesListView.vue"
Cohesion: 0.08
Nodes (26): fetchRoles(), RoleState, ACTION_ROLES, ATTENTION_FIRST_ROLES, badgeKey(), ROLE_STATES, STATE_TONES, WRITES_VALUES (+18 more)

### Community 18 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 19 - "DraftPullRequestView.vue"
Cohesion: 0.10
Nodes (23): t, t, props, t, tone, DraftCommand, DraftContext, DraftProblem (+15 more)

### Community 20 - "VerificationsListView.vue"
Cohesion: 0.08
Nodes (22): fetchVerifications(), VerificationState, AgentTeamAction, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 21 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (27): list(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery(), AgentRole, AgentRun (+19 more)

### Community 22 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (23): fetchCheckpoints(), ACTION_ROLES, CHECKPOINT_STATES, DEFAULT_VIEWS, hasCause(), SAVED_VIEWS, STATE_TONES, stateKey() (+15 more)

### Community 23 - "useAgentRolesList.ts"
Cohesion: 0.20
Nodes (22): CountChartItem, height, max, props, summary, KpiItem, AgentRolesListModel, FacetField (+14 more)

### Community 24 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 25 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 26 - "useScreenState.ts"
Cohesion: 0.11
Nodes (21): reviseContract(), fetchContract(), one(), show(), Loaded, Refusal, SharedKey, useAgentTeamRefusals (+13 more)

### Community 27 - "workTypes.ts"
Cohesion: 0.13
Nodes (20): WorkClient, WorkClientOptions, AgentPullRequest, AgentTicket, Reproduction, RootCause, SpecCheckReport, SpecsFeature (+12 more)

### Community 28 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 29 - "TriageFacets.vue"
Cohesion: 0.09
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 30 - "TriageBoardView.vue"
Cohesion: 0.09
Nodes (17): i18n, { online }, Connection, useConnection(), actionsDisabled, COLUMNS, errorCode, failed (+9 more)

### Community 31 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 32 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 33 - "RunResumeView.vue"
Cohesion: 0.12
Nodes (17): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, t (+9 more)

### Community 34 - "triages.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 35 - "DataTable.vue"
Cohesion: 0.14
Nodes (17): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+9 more)

### Community 36 - "ErrorMessage.vue"
Cohesion: 0.16
Nodes (12): BADGE_TEXT_KEYS, BADGE_TONES, MAX_CYCLES, VerificationFindingRecord, VerificationRecord, VerificationVerdict, find(), Tree (+4 more)

### Community 37 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (18): stopRun(), fetchIntegration(), ofRun(), busy, canAct, code, finished, IntegrationContext (+10 more)

### Community 38 - "WorkScreenFrame.vue"
Cohesion: 0.11
Nodes (12): useOnline(), i18n, offline, online, phase, progress, props, record (+4 more)

### Community 39 - "ContractApprovalView.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, Catalogue (+4 more)

### Community 40 - "useRunResume.ts"
Cohesion: 0.20
Nodes (15): rerunRun(), fetchCheckpoint(), fetchRuns(), RunFailure, RunRow, RunStage, failureOf(), LIVE (+7 more)

### Community 41 - "createDevopsI18n.ts"
Cohesion: 0.16
Nodes (13): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+5 more)

### Community 42 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 43 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 44 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 45 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 46 - "agentTeamActions.ts"
Cohesion: 0.21
Nodes (16): abandonRun(), askDraftChanges(), followDraft(), moveRun(), post(), refuseContract(), sendBlockers(), sendToRepair() (+8 more)

### Community 47 - "triageList.ts"
Cohesion: 0.13
Nodes (15): createTriagesClient(), attempt(), call(), TriageView, i18n, items, props, FACETS (+7 more)

### Community 48 - "useIntegrationText.ts"
Cohesion: 0.15
Nodes (11): Conflict, locale, props, t, time, stateLabel(), t, Catalogue (+3 more)

### Community 49 - "HandoffContent.vue"
Cohesion: 0.15
Nodes (15): checkColumns, checkRows, commitColumns, commitRows, i18n, props, t(), BADGE_TONES (+7 more)

### Community 50 - "WorkerHandoffView.vue"
Cohesion: 0.16
Nodes (14): clearBlocker(), fetchHandoff(), act(), failed, handoffId, i18n, loadedState, maintainer (+6 more)

### Community 51 - "stores/duplicates.ts"
Cohesion: 0.23
Nodes (10): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+2 more)

### Community 52 - "TriageBadges.vue"
Cohesion: 0.13
Nodes (11): TriageState, button, choose(), emit, i18n, menuOpen, i18n, props (+3 more)

### Community 53 - "CandidateVerificationView.vue"
Cohesion: 0.16
Nodes (13): fetchVerification(), badgeKey(), busy, canRepair, canSendBlockers, cyclesLeft, failed, loadedState (+5 more)

### Community 54 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 55 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 56 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 57 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/i18n@*, @simpleerp/tokens@*, vue@*, vue-router@* (+6 more)

### Community 58 - "AppSidebar.vue"
Cohesion: 0.16
Nodes (10): NavItem, NavItemId, navItems, collapsed, items, layout, symbol, { t } (+2 more)

### Community 59 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 60 - "WorkContractView.vue"
Cohesion: 0.19
Nodes (8): t, Catalogue, find(), useWorkContractText(), route, router, screen, t

### Community 62 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, globals@*, @playwright/test@*, @simpleerp/config@*, @vue/test-utils@*, axe-core (+5 more)

### Community 63 - "ref_pinia"
Cohesion: 0.21
Nodes (8): layout, phone, useLayoutStore, Viewport, readStored(), ResolvedTheme, ThemePreference, useThemeStore

### Community 64 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 65 - "ref_simpleerp_api_client"
Cohesion: 0.30
Nodes (7): CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal()

### Community 66 - "createBackofficePlugins.ts"
Cohesion: 0.33
Nodes (6): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale()

### Community 67 - "devops/src/shell/AppShell.vue"
Cohesion: 0.18
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 68 - "CommitId.vue"
Cohesion: 0.18
Nodes (9): countOf(), interventions, props, t, total, copied, props, short (+1 more)

### Community 69 - "HandoffActions.vue"
Cohesion: 0.20
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 70 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 71 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 72 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 73 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 74 - "useContractApproval.ts"
Cohesion: 0.29
Nodes (9): ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES, Overlap, ContractApprovalScreen (+1 more)

### Community 75 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 76 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): @types/node@*, engines, node, @types/node, license, name, private, type (+1 more)

### Community 77 - "ErrorOutlet.vue"
Cohesion: 0.20
Nodes (9): @simpleerp/ui@*, app, { banner, dialog }, errors, own, t(), label, title (+1 more)

### Community 78 - "ref_vue"
Cohesion: 0.20
Nodes (6): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, *.vue, @simpleerp/tokens/tokens.css, *.vue

### Community 79 - "useErrorStore"
Cohesion: 0.22
Nodes (3): FieldErrors, useFieldErrors(), useErrorStore

### Community 80 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 81 - "currentRoles.ts"
Cohesion: 0.33
Nodes (6): fetchCurrentRoles(), MeAnswer, createDevopsRouter(), requireRole(), routes, useCurrentRolesStore

### Community 82 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 83 - "ApprovalTable.vue"
Cohesion: 0.24
Nodes (6): columns, emit, flags(), props, rows, t

### Community 84 - "OfflineNotice.vue"
Cohesion: 0.20
Nodes (6): narrow, t, online, props, t, useSharedText()

### Community 85 - "ContractFooter.vue"
Cohesion: 0.29
Nodes (9): canSend, close(), comment, confirmStop(), dialog, emit, props, sendRevision() (+1 more)

### Community 86 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 87 - "PlaceholderView.vue"
Cohesion: 0.25
Nodes (6): createBackofficeRouter(), routes, vue-router, RouteMeta, route, { t }

### Community 88 - "@simpleerp/i18n"
Cohesion: 0.25
Nodes (5): { t }, { t }, theme, { t }, @simpleerp/i18n

### Community 89 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 90 - "VerificationChecks.vue"
Cohesion: 0.28
Nodes (7): VerificationCheckRecord, columns, output, props, rows, t, unreadable

### Community 91 - "RunsTable.vue"
Cohesion: 0.31
Nodes (8): RunState, COLUMNS, emit, pick(), props, rows, t, TONES

### Community 92 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 93 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 94 - "useContractApproval"
Cohesion: 0.39
Nodes (7): approveContract(), fetchApprovals(), useContractApproval(), act(), approve(), describe(), withComment()

### Community 95 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 96 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 97 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 98 - "backoffice/src/main.ts"
Cohesion: 0.38
Nodes (3): checkPlatform(), callPlatform(), { app, router }

### Community 99 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 100 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 101 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 102 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 104 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 106 - "states/LoadProgress.vue"
Cohesion: 0.50
Nodes (3): props, timer, visible

### Community 107 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 108 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 109 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1027 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `i18nKey` connect `i18nKey` to `AgentWorkersView.vue`, `AgentTeamList.vue`, `RepairCyclesView.vue`, `AggregatedList.vue`, `WorkerHandoffsListView.vue`, `WorkListView.vue`, `TriagesListView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `ReportBugView.vue`, `DraftPullRequestView.vue`, `VerificationsListView.vue`, `RunCheckpointsListView.vue`, `UserTicketView.vue`, `useScreenState.ts`, `ScreenshotMasker.vue`, `TriageFacets.vue`, `TriageBoardView.vue`, `RequestFeatureView.vue`, `RunResumeView.vue`, `ErrorMessage.vue`, `WorkScreenFrame.vue`, `ContractApprovalView.vue`, `createDevopsI18n.ts`, `TriageRow.vue`, `DuplicatesView.vue`, `triageList.ts`, `useIntegrationText.ts`, `HandoffContent.vue`, `WorkerHandoffView.vue`, `TriageBadges.vue`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `WorkContractView.vue`, `devops/src/shell/AppShell.vue`, `HandoffActions.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`?**
  _High betweenness centrality (0.033) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058653846153846154 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `ref_simpleerp_api_client`, `createBackofficePlugins.ts`, `backoffice/package.json`, `ErrorOutlet.vue`, `useErrorStore`, `PlaceholderView.vue`, `dependencies`, `AppSidebar.vue`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `api-client/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.050816696914700546 - nodes in this community are weakly interconnected._
- **Why does `useAgentTeamList()` connect `useAgentTeamList` to `AgentTeamList.vue`, `useAgentRolesList.ts`?**
  _High betweenness centrality (0.017) - this node is a cross-community bridge._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._