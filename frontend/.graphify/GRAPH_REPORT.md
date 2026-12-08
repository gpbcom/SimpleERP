# Graph Report - frontend

## Corpus Check
- 381 files · ~86,279 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2557 nodes · 4716 edges · 156 communities (120 shown, 36 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 80 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- AgentRightsView.vue
- intakeClient.ts
- ref_vue_router
- WorkerHandoffView.vue
- AgentTeamList.vue
- RepairCyclesView.vue
- WorkerHandoffsListView.vue
- CandidateVerificationView.vue
- AggregatedList.vue
- WorkListView.vue
- workTypes.ts
- FacetPanel.vue
- RunResumeView.vue
- i18n/src/index.ts
- i18n/package.json
- useContractApproval.ts
- config/package.json
- AgentCostsView.vue
- WorkContractsListView.vue
- AgentRolesListView.vue
- ErrorMessage.vue
- ReportBugView.vue
- VulnerabilityCasesListView.vue
- DraftPullRequestView.vue
- agentTeamActions.ts
- RunCheckpointsListView.vue
- ApprovalsView.vue
- useRunCheckpointsList.ts
- CommitId.vue
- TriagesListView.vue
- api-client/package.json
- tokens/package.json
- IntegrationView.vue
- VerificationsListView.vue
- createDevopsI18n.ts
- UserTicketView.vue
- RequestFeatureView.vue
- ScreenshotMasker.vue
- WorkScreenFrame.vue
- agentTeamClient.ts
- useScreenState.ts
- TriageListTable.vue
- VulnerabilityCaseView.vue
- triagesTypes.ts
- compilerOptions
- ref_pinia
- TriageBoardView.vue
- api-client/src/index.ts
- load-source.ts
- AppSidebar.vue
- StateBadge.vue
- VulnerabilityCase
- DuplicatesView.vue
- token-source.ts
- AgentWorkersView.vue
- TriageRow.vue
- compilerOptions
- compilerOptions
- vulnerabilityCasesTypes.ts
- revisionClient.ts
- SpecsFeatureView.vue
- compilerOptions
- ui/package.json
- dependencies
- @simpleerp/i18n
- vulnerabilityCaseList.ts
- t
- AgentQualityView.vue
- devDependencies
- createBackofficePlugins.ts
- devDependencies
- currentRoles.ts
- RevisionsView.vue
- WorkersTable.vue
- devops/src/shell/AppShell.vue
- VulnerabilityCaseActions.vue
- generate.mjs
- compilerOptions
- platformClient.ts
- compilerOptions
- compilerOptions
- dependencies
- ref_simpleerp_api_client
- VulnerabilityCaseListTable.vue
- createDevopsApp.ts
- DataTable.vue
- devDependencies
- ref_lucide_vue_next
- UiModal.vue
- backoffice/package.json
- ErrorOutlet.vue
- ref_vue
- useErrorStore
- devops/package.json
- SpecChecksView.vue
- agentWorkers/types.ts
- ApprovalTable.vue
- compilerOptions
- WorkerBlockers.vue
- api-client/tsconfig.json
- compilerOptions
- PlaceholderView.vue
- TriageBulkBar.vue
- useLoadProgress
- UiCard.vue
- UiFormField.vue
- scripts
- backoffice/src/main.ts
- scripts
- SeveritySelect.vue
- UiButton.vue
- FormField.vue
- useAgentTeamList
- scripts
- UiToast.vue
- ErrorDialog.vue
- scripts
- agentQualityTypes.ts
- IntakeInput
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
1. `i18nKey` - 64 edges
2. `useCurrentRolesStore` - 21 edges
3. `post()` - 17 edges
4. `useScreenState()` - 16 edges
5. `compilerOptions` - 16 edges
6. `compilerOptions` - 16 edges
7. `VulnerabilityCase` - 15 edges
8. `KpiItem` - 15 edges
9. `useRunResume()` - 15 edges
10. `t()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `useVulnerabilityCaseStore` --indirect_call--> `confirm()`  [INFERRED]
  devops/src/stores/vulnerabilityCase/vulnerabilityCase.ts → devops/src/views/triageBoard/TriageBoardView.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → devops/src/components/shared/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (156 total, 36 thin omitted)

### Community 0 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 1 - "intakeClient.ts"
Cohesion: 0.08
Nodes (36): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+28 more)

### Community 2 - "ref_vue_router"
Cohesion: 0.08
Nodes (27): columns, facets, kpis, columns, facets, kpis, intakeRoutes, listRoutes (+19 more)

### Community 3 - "WorkerHandoffView.vue"
Cohesion: 0.06
Nodes (38): fetchHandoff(), canClear, canStop, confirmStop(), decision, emit, i18n, missing (+30 more)

### Community 4 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 5 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 6 - "WorkerHandoffsListView.vue"
Cohesion: 0.07
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 7 - "CandidateVerificationView.vue"
Cohesion: 0.08
Nodes (32): fetchVerification(), BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord, VerificationRecord (+24 more)

### Community 8 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (35): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount, busy (+27 more)

### Community 9 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 10 - "workTypes.ts"
Cohesion: 0.09
Nodes (28): WorkClient, workClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction (+20 more)

### Community 11 - "FacetPanel.vue"
Cohesion: 0.06
Nodes (31): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+23 more)

### Community 12 - "RunResumeView.vue"
Cohesion: 0.07
Nodes (32): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+24 more)

### Community 13 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 14 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 15 - "useContractApproval.ts"
Cohesion: 0.09
Nodes (26): approveContract(), fetchApprovals(), order, props, t, comment, emit, props (+18 more)

### Community 16 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 17 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 18 - "WorkContractsListView.vue"
Cohesion: 0.08
Nodes (28): fetchContracts(), ContractState, AgentTeamAction, AgentTeamView, useWorkContractsList(), checksText(), countOf(), gapsText() (+20 more)

### Community 19 - "AgentRolesListView.vue"
Cohesion: 0.09
Nodes (27): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+19 more)

### Community 20 - "ErrorMessage.vue"
Cohesion: 0.09
Nodes (25): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+17 more)

### Community 21 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 22 - "VulnerabilityCasesListView.vue"
Cohesion: 0.07
Nodes (28): busy, canCreate, chooseView(), clearFilters(), creating, creationFailed, empty, FACETS (+20 more)

### Community 23 - "DraftPullRequestView.vue"
Cohesion: 0.10
Nodes (23): t, t, props, t, tone, DraftCommand, DraftContext, DraftProblem (+15 more)

### Community 24 - "agentTeamActions.ts"
Cohesion: 0.12
Nodes (28): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), reviseContract(), sendBlockers() (+20 more)

### Community 25 - "RunCheckpointsListView.vue"
Cohesion: 0.10
Nodes (23): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+15 more)

### Community 26 - "ApprovalsView.vue"
Cohesion: 0.09
Nodes (17): ApprovalClient, approvalClient, ApprovalClientOptions, createApprovalClient(), attempt(), send(), ApprovalQueue, SpecChecksState (+9 more)

### Community 27 - "useRunCheckpointsList.ts"
Cohesion: 0.17
Nodes (23): CountChartItem, height, max, props, summary, KpiItem, i18n, items (+15 more)

### Community 28 - "CommitId.vue"
Cohesion: 0.09
Nodes (22): Conflict, locale, props, t, time, stateLabel(), t, COLUMNS (+14 more)

### Community 29 - "TriagesListView.vue"
Cohesion: 0.08
Nodes (25): allowed, busy, chooseView(), clearFilters(), editFailed, empty, FACETS, i18n (+17 more)

### Community 30 - "api-client/package.json"
Cohesion: 0.09
Nodes (29): dependencies, openapi-fetch@*, devDependencies, eslint@*, globals@*, openapi-typescript@*, prettier@*, @simpleerp/config@* (+21 more)

### Community 31 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 32 - "IntegrationView.vue"
Cohesion: 0.08
Nodes (24): stopRun(), fetchIntegration(), ofRun(), busy, canAct, code, finished, IntegrationContext (+16 more)

### Community 33 - "VerificationsListView.vue"
Cohesion: 0.09
Nodes (21): fetchVerifications(), VerificationState, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue, find() (+13 more)

### Community 34 - "createDevopsI18n.ts"
Cohesion: 0.09
Nodes (20): i18n, emit, i18n, Catalogue, DevopsI18n, flatten(), i18nKey, LANGUAGES (+12 more)

### Community 35 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 36 - "RequestFeatureView.vue"
Cohesion: 0.08
Nodes (25): props, visible, OnlineState, useOnline(), canSend, client, dialog, example (+17 more)

### Community 37 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 38 - "WorkScreenFrame.vue"
Cohesion: 0.08
Nodes (18): i18n, id, route, i18n, id, route, default(), i18n (+10 more)

### Community 39 - "agentTeamClient.ts"
Cohesion: 0.12
Nodes (24): list(), ProblemValues, withQuery(), AgentRole, AgentRun, AgentTeamListQuery, AgentTeamOptions, CheckpointState (+16 more)

### Community 40 - "useScreenState.ts"
Cohesion: 0.12
Nodes (20): fetchContract(), one(), Loaded, Refusal, ScreenStateName, SharedKey, useAgentTeamRefusals, useScreenState() (+12 more)

### Community 41 - "TriageListTable.vue"
Cohesion: 0.09
Nodes (22): TriageView, i18n, items, props, COLUMNS, emit, i18n, onPriority() (+14 more)

### Community 42 - "VulnerabilityCaseView.vue"
Cohesion: 0.08
Nodes (19): i18n, TONES, i18n, advisory, canPublish, { current, versions, status, refusal, pending }, disabled, disclosureFlag (+11 more)

### Community 43 - "triagesTypes.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire (+6 more)

### Community 44 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 45 - "ref_pinia"
Cohesion: 0.14
Nodes (15): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+7 more)

### Community 46 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (18): i18n, { online }, Connection, useConnection(), actionsDisabled, COLUMNS, confirm(), errorCode (+10 more)

### Community 47 - "api-client/src/index.ts"
Cohesion: 0.17
Nodes (13): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, components, $defs, operations, paths (+5 more)

### Community 48 - "load-source.ts"
Cohesion: 0.25
Nodes (19): FONT_ROLES, invalid(), isObject(), Json, loadSource(), requireObject(), requirePositiveInteger(), requireText() (+11 more)

### Community 49 - "AppSidebar.vue"
Cohesion: 0.12
Nodes (14): NavItem, NavItemId, navItems, layout, phone, collapsed, items, layout (+6 more)

### Community 50 - "StateBadge.vue"
Cohesion: 0.10
Nodes (13): props, resolvedTone, STATE_TONES, i18n, props, Tone, tone, TONES (+5 more)

### Community 51 - "VulnerabilityCase"
Cohesion: 0.20
Nodes (10): VulnerabilityCasesClient, VulnerabilityCase, VulnerabilityCaseChange, VulnerabilityCaseFix, VulnerabilityCaseVersion, VulnerabilityDeadline, refusalOf(), useVulnerabilityCaseStore (+2 more)

### Community 52 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 53 - "token-source.ts"
Cohesion: 0.17
Nodes (14): baseDeclarations(), densityDeclarations(), renderCss(), renderDeclarations(), themeDeclarations(), pick(), renderTypeScript(), DensityValue (+6 more)

### Community 54 - "AgentWorkersView.vue"
Cohesion: 0.13
Nodes (15): fetchWorkers(), act(), acting, canAct, locked, offline, onStopRun(), onStopWorker() (+7 more)

### Community 55 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 56 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 57 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 58 - "vulnerabilityCasesTypes.ts"
Cohesion: 0.19
Nodes (12): callCase(), toCase(), toVersion(), VulnerabilityCaseCreation, VulnerabilityCaseFacets, VulnerabilityCasePage, VulnerabilityCasePageWire, VulnerabilityCaseQuery (+4 more)

### Community 59 - "revisionClient.ts"
Cohesion: 0.17
Nodes (12): createRevisionClient(), attempt(), send(), RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision (+4 more)

### Community 60 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 61 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 62 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 63 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/i18n@*, @simpleerp/tokens@*, vue@*, vue-router@* (+6 more)

### Community 64 - "@simpleerp/i18n"
Cohesion: 0.18
Nodes (9): { t }, { t }, theme, { t }, readStored(), ResolvedTheme, ThemePreference, useThemeStore (+1 more)

### Community 65 - "vulnerabilityCaseList.ts"
Cohesion: 0.16
Nodes (12): createVulnerabilityCasesClient(), attempt(), call(), VulnerabilityCaseView, cell(), EXPORT_COLUMNS, FACETS, useVulnerabilityCaseListStore (+4 more)

### Community 66 - "t"
Cohesion: 0.20
Nodes (14): t(), chips, groups, orderOf(), resultCount, valueLabel(), viewLabel(), byState (+6 more)

### Community 67 - "AgentQualityView.vue"
Cohesion: 0.15
Nodes (10): appliedFrom, appliedTo, draftFrom, draftTo, figureText(), frameKey, i18n, reloads (+2 more)

### Community 69 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, globals@*, @playwright/test@*, @simpleerp/config@*, @vue/test-utils@*, axe-core (+5 more)

### Community 70 - "createBackofficePlugins.ts"
Cohesion: 0.31
Nodes (7): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter()

### Community 71 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 72 - "currentRoles.ts"
Cohesion: 0.28
Nodes (10): askDraftChanges(), followDraft(), fetchDraft(), fetchCurrentRoles(), MeAnswer, useCurrentRolesStore, useDraftPullRequest(), follow() (+2 more)

### Community 73 - "RevisionsView.vue"
Cohesion: 0.15
Nodes (6): failed, i18n, replaced, roles, sending, typed

### Community 74 - "WorkersTable.vue"
Cohesion: 0.17
Nodes (9): RoleState, WorkerState, columns, props, ROLE_BADGES, rows, t, Tone (+1 more)

### Community 76 - "devops/src/shell/AppShell.vue"
Cohesion: 0.18
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 77 - "VulnerabilityCaseActions.vue"
Cohesion: 0.18
Nodes (10): canClose, canConfirm, canFix, emit, form, i18n, open, props (+2 more)

### Community 78 - "generate.mjs"
Cohesion: 0.24
Nodes (5): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError

### Community 79 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 80 - "platformClient.ts"
Cohesion: 0.33
Nodes (7): CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal()

### Community 81 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 82 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 83 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 84 - "ref_simpleerp_api_client"
Cohesion: 0.22
Nodes (8): AgentQualityClient, agentQualityClient, AgentQualityClientOptions, createAgentQualityClient(), attempt(), call(), QualityReport, QualityRecord

### Community 85 - "VulnerabilityCaseListTable.vue"
Cohesion: 0.18
Nodes (7): VulnerabilityCaseState, COLUMNS, emit, i18n, props, showPlaceholders, TONES

### Community 86 - "createDevopsApp.ts"
Cohesion: 0.29
Nodes (6): createDevopsApp(), createDevopsI18n(), pickLanguage(), createDevopsRouter(), requireRole(), routes

### Community 87 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 88 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 89 - "ref_lucide_vue_next"
Cohesion: 0.29
Nodes (5): a11y, props, emit, ErrorBannerProps, ErrorDialogProps

### Community 90 - "UiModal.vue"
Cohesion: 0.20
Nodes (8): content, emit, isError, onKeydown(), opener, panel, props, titleId

### Community 91 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): @types/node@*, engines, node, @types/node, license, name, private, type (+1 more)

### Community 92 - "ErrorOutlet.vue"
Cohesion: 0.20
Nodes (9): @simpleerp/ui@*, app, { banner, dialog }, errors, own, t(), label, title (+1 more)

### Community 93 - "ref_vue"
Cohesion: 0.20
Nodes (6): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, *.vue, @simpleerp/tokens/tokens.css, *.vue

### Community 94 - "useErrorStore"
Cohesion: 0.22
Nodes (3): FieldErrors, useFieldErrors(), useErrorStore

### Community 95 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 96 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 97 - "agentWorkers/types.ts"
Cohesion: 0.29
Nodes (7): Params, Money, useWorkersText(), WorkersItem, WorkersText, t, t

### Community 98 - "ApprovalTable.vue"
Cohesion: 0.24
Nodes (6): columns, emit, flags(), props, rows, t

### Community 99 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 100 - "WorkerBlockers.vue"
Cohesion: 0.22
Nodes (6): Blocker, Worker, blockers, opened, props, t

### Community 101 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 102 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 103 - "PlaceholderView.vue"
Cohesion: 0.29
Nodes (5): routes, vue-router, RouteMeta, route, { t }

### Community 104 - "TriageBulkBar.vue"
Cohesion: 0.29
Nodes (6): TriageState, button, choose(), emit, i18n, menuOpen

### Community 105 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 106 - "UiCard.vue"
Cohesion: 0.29
Nodes (7): clickable, emit, heading, inputId, onChange(), props, titleId

### Community 107 - "UiFormField.vue"
Cohesion: 0.29
Nodes (7): emit, generatedId, inputId, message, messageId, onInput(), props

### Community 108 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 109 - "backoffice/src/main.ts"
Cohesion: 0.38
Nodes (3): checkPlatform(), callPlatform(), { app, router }

### Community 110 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 111 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 112 - "UiButton.vue"
Cohesion: 0.33
Nodes (6): attributes, emit, inert, isLink, onClick(), props

### Community 113 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 115 - "scripts"
Cohesion: 0.33
Nodes (6): scripts, check:generated, generate, lint, test, typecheck

### Community 116 - "UiToast.vue"
Cohesion: 0.40
Nodes (4): emit, icon, props, resume()

### Community 117 - "ErrorDialog.vue"
Cohesion: 0.33
Nodes (4): closeLabel, emit, props, whyId

### Community 118 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 119 - "agentQualityTypes.ts"
Cohesion: 0.50
Nodes (3): KindQuality, KpiFigure, KpiName

### Community 121 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 122 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 123 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1210 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **36 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `i18nKey` connect `createDevopsI18n.ts` to `AgentRightsView.vue`, `WorkerHandoffView.vue`, `AgentTeamList.vue`, `RepairCyclesView.vue`, `WorkerHandoffsListView.vue`, `CandidateVerificationView.vue`, `AggregatedList.vue`, `WorkListView.vue`, `workTypes.ts`, `FacetPanel.vue`, `RunResumeView.vue`, `useContractApproval.ts`, `AgentCostsView.vue`, `WorkContractsListView.vue`, `AgentRolesListView.vue`, `ErrorMessage.vue`, `ReportBugView.vue`, `VulnerabilityCasesListView.vue`, `DraftPullRequestView.vue`, `RunCheckpointsListView.vue`, `ApprovalsView.vue`, `useRunCheckpointsList.ts`, `CommitId.vue`, `TriagesListView.vue`, `VerificationsListView.vue`, `UserTicketView.vue`, `RequestFeatureView.vue`, `ScreenshotMasker.vue`, `WorkScreenFrame.vue`, `useScreenState.ts`, `TriageListTable.vue`, `VulnerabilityCaseView.vue`, `ref_pinia`, `TriageBoardView.vue`, `StateBadge.vue`, `DuplicatesView.vue`, `TriageRow.vue`, `SpecsFeatureView.vue`, `AgentQualityView.vue`, `RevisionsView.vue`, `devops/src/shell/AppShell.vue`, `VulnerabilityCaseActions.vue`, `VulnerabilityCaseListTable.vue`, `SpecChecksView.vue`, `agentWorkers/types.ts`, `TriageBulkBar.vue`, `SeveritySelect.vue`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `AgentRightsView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `createBackofficePlugins.ts`, `PlaceholderView.vue`, `platformClient.ts`, `AppSidebar.vue`, `backoffice/package.json`, `ErrorOutlet.vue`, `useErrorStore`, `dependencies`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Should `intakeClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.08163265306122448 - nodes in this community are weakly interconnected._
- **Why does `useDraftPullRequest()` connect `currentRoles.ts` to `useScreenState.ts`, `DraftPullRequestView.vue`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `ref_vue_router` be split into smaller, more focused modules?**
  _Cohesion score 0.0782608695652174 - nodes in this community are weakly interconnected._