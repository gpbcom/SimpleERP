# Graph Report - frontend

## Corpus Check
- 363 files · ~79,629 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2394 nodes · 4391 edges · 149 communities (115 shown, 34 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 70 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- api-client/package.json
- DataTable.vue
- AgentRightsView.vue
- ref_vue_router
- ref_vue
- CandidateVerificationView.vue
- AgentTeamList.vue
- RepairCyclesView.vue
- i18nKey
- AggregatedList.vue
- WorkListView.vue
- WorkerHandoffsListView.vue
- i18n/src/index.ts
- intakeClient.ts
- RunResumeView.vue
- TriagesListView.vue
- ContractBody.vue
- i18n/package.json
- config/package.json
- AgentCostsView.vue
- IntegrationView.vue
- AgentRolesListView.vue
- RunCheckpointsListView.vue
- ReportBugView.vue
- WorkerHandoffView.vue
- VerificationsListView.vue
- agentTeamClient.ts
- ApprovalsView.vue
- workTypes.ts
- tokens/package.json
- UserTicketView.vue
- ScreenshotMasker.vue
- agentTeamActions.ts
- TriageFacets.vue
- RequestFeatureView.vue
- compilerOptions
- useVerificationsList.ts
- triagesTypes.ts
- TriageBoardView.vue
- AppSidebar.vue
- useContractApproval.ts
- AgentWorkersView.vue
- createDevopsI18n.ts
- ErrorMessage.vue
- TriageRow.vue
- DuplicatesView.vue
- compilerOptions
- compilerOptions
- useScreenState.ts
- dependencies
- revisionClient.ts
- duplicates.ts
- useIntegrationText.ts
- devDependencies
- TriageBadges.vue
- useDraftText.ts
- SpecsFeatureView.vue
- compilerOptions
- ui/package.json
- TriageListTable.vue
- AgentQualityView.vue
- devDependencies
- currentRoles.ts
- RevisionsView.vue
- createBackofficePlugins.ts
- triageList.ts
- devops/src/shell/AppShell.vue
- StateBadge.vue
- HandoffActions.vue
- compilerOptions
- platformClient.ts
- useErrorStore
- compilerOptions
- compilerOptions
- dependencies
- ref_simpleerp_api_client
- intakeError.ts
- devDependencies
- ref_lucide_vue_next
- UiModal.vue
- backoffice/package.json
- devops/package.json
- SpecChecksView.vue
- CommitId.vue
- FixPullRequestView.vue
- ErrorOutlet.vue
- PlaceholderView.vue
- ref_pinia
- compilerOptions
- api-client/tsconfig.json
- compilerOptions
- useLoadProgress
- IntegrationPicks.vue
- UiCard.vue
- UiFormField.vue
- scripts
- backoffice/src/main.ts
- scripts
- SeveritySelect.vue
- DraftPullRequestView.vue
- UiButton.vue
- @simpleerp/i18n
- DuplicateRow.vue
- FormField.vue
- OfflineBanner.vue
- draftPullRequestTypes.ts
- useAgentTeamList
- UiToast.vue
- ErrorDialog.vue
- scripts
- backoffice/src/env.d.ts
- agentQualityTypes.ts
- IntakeInput
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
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
1. `i18nKey` - 54 edges
2. `useCurrentRolesStore` - 19 edges
3. `post()` - 17 edges
4. `useScreenState()` - 16 edges
5. `compilerOptions` - 16 edges
6. `compilerOptions` - 16 edges
7. `useRunResume()` - 15 edges
8. `t()` - 15 edges
9. `KpiItem` - 14 edges
10. `default()` - 14 edges

## Surprising Connections (you probably didn't know these)
- `useErrorStore` --indirect_call--> `show()`  [INFERRED]
  backoffice/src/stores/errors/errors.ts → devops/src/components/triageList/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `useAgentTeamRefusals` --indirect_call--> `show()`  [INFERRED]
  devops/src/views/agentTeam/shared/useScreenState.ts → devops/src/components/triageList/TriageFacets.vue
- `createDevopsRouter()` --indirect_call--> `requireRole()`  [INFERRED]
  devops/src/router/createDevopsRouter.ts → devops/src/router/requireRole.ts

## Import Cycles
- None detected.

## Communities (149 total, 34 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.06
Nodes (38): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+30 more)

### Community 1 - "api-client/package.json"
Cohesion: 0.05
Nodes (48): dependencies, openapi-fetch@*, devDependencies, eslint@*, globals@*, openapi-typescript@*, prettier@*, @simpleerp/config@* (+40 more)

### Community 2 - "DataTable.vue"
Cohesion: 0.05
Nodes (37): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+29 more)

### Community 3 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 4 - "ref_vue_router"
Cohesion: 0.07
Nodes (29): requireRole(), routes, columns, facets, kpis, columns, facets, kpis (+21 more)

### Community 5 - "ref_vue"
Cohesion: 0.07
Nodes (34): fetchContracts(), ContractState, height, max, props, summary, *.vue, FacetField (+26 more)

### Community 6 - "CandidateVerificationView.vue"
Cohesion: 0.08
Nodes (33): fetchVerification(), one(), BADGE_TEXT_KEYS, BADGE_TONES, badgeKey(), MAX_CYCLES, VerificationCheckRecord, VerificationFindingRecord (+25 more)

### Community 7 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 8 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 9 - "i18nKey"
Cohesion: 0.06
Nodes (28): workClient, i18nKey, i18n, route, i18n, id, route, i18n (+20 more)

### Community 10 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (35): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount, busy (+27 more)

### Community 11 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 12 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (35): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+27 more)

### Community 13 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 14 - "intakeClient.ts"
Cohesion: 0.11
Nodes (27): createIntakeClient(), IntakeClient, pagePath(), RETRIED_STATUSES, IntakeClientOptions, IntakeSubmission, ListPage, ListQuery (+19 more)

### Community 15 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 16 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 17 - "ContractBody.vue"
Cohesion: 0.08
Nodes (30): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+22 more)

### Community 18 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 19 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 20 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 21 - "IntegrationView.vue"
Cohesion: 0.07
Nodes (27): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+19 more)

### Community 22 - "AgentRolesListView.vue"
Cohesion: 0.10
Nodes (26): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+18 more)

### Community 23 - "RunCheckpointsListView.vue"
Cohesion: 0.11
Nodes (24): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+16 more)

### Community 24 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 25 - "WorkerHandoffView.vue"
Cohesion: 0.09
Nodes (28): fetchHandoff(), checkColumns, checkRows, commitColumns, commitRows, i18n, props, t() (+20 more)

### Community 26 - "VerificationsListView.vue"
Cohesion: 0.08
Nodes (24): fetchVerifications(), VerificationState, AgentTeamAction, AgentTeamColumn, AgentTeamView, useVerificationsList(), countOf(), load() (+16 more)

### Community 27 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (28): list(), ofRun(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery(), AgentRole (+20 more)

### Community 28 - "ApprovalsView.vue"
Cohesion: 0.09
Nodes (17): ApprovalClient, approvalClient, ApprovalClientOptions, createApprovalClient(), attempt(), send(), ApprovalQueue, SpecChecksState (+9 more)

### Community 29 - "workTypes.ts"
Cohesion: 0.12
Nodes (22): WorkClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction, RootCause (+14 more)

### Community 30 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 31 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 32 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 33 - "agentTeamActions.ts"
Cohesion: 0.15
Nodes (23): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), sendBlockers(), sendToRepair() (+15 more)

### Community 34 - "TriageFacets.vue"
Cohesion: 0.09
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 35 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 36 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 37 - "useVerificationsList.ts"
Cohesion: 0.20
Nodes (19): CountChartItem, KpiItem, i18n, items, props, TriageKpi, AgentRolesListModel, RunCheckpointsListModel (+11 more)

### Community 38 - "triagesTypes.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 39 - "TriageBoardView.vue"
Cohesion: 0.10
Nodes (15): props, visible, actionsDisabled, COLUMNS, errorCode, failed, i18n, loading (+7 more)

### Community 40 - "AppSidebar.vue"
Cohesion: 0.13
Nodes (14): NavItem, NavItemId, navItems, layout, phone, collapsed, items, layout (+6 more)

### Community 41 - "useContractApproval.ts"
Cohesion: 0.18
Nodes (16): approveContract(), fetchApprovals(), ValuedProblemError, ApprovalContract, ApprovalState, ApprovalTask, Failure, LOCKED_STATES (+8 more)

### Community 42 - "AgentWorkersView.vue"
Cohesion: 0.13
Nodes (16): stopWorker(), fetchWorkers(), act(), acting, canAct, locked, offline, onStopRun() (+8 more)

### Community 43 - "createDevopsI18n.ts"
Cohesion: 0.16
Nodes (14): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+6 more)

### Community 44 - "ErrorMessage.vue"
Cohesion: 0.14
Nodes (12): order, props, t, comment, emit, props, t, screen (+4 more)

### Community 45 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 46 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (16): useDuplicatesStore, code, enabled, errorTitle, i18n, link(), loading, { online } (+8 more)

### Community 47 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 48 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 49 - "useScreenState.ts"
Cohesion: 0.20
Nodes (11): reviseContract(), stopContractRun(), fetchContract(), Loaded, Refusal, SharedKey, useAgentTeamRefusals, useScreenState() (+3 more)

### Community 50 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/i18n@*, @simpleerp/tokens@*, @simpleerp/ui@*, vue@* (+8 more)

### Community 51 - "revisionClient.ts"
Cohesion: 0.17
Nodes (12): createRevisionClient(), attempt(), send(), RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision (+4 more)

### Community 52 - "duplicates.ts"
Cohesion: 0.23
Nodes (10): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+2 more)

### Community 53 - "useIntegrationText.ts"
Cohesion: 0.17
Nodes (11): Conflict, locale, props, t, time, stateLabel(), t, Catalogue (+3 more)

### Community 54 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, axe-core@*, eslint@*, @playwright/test@*, @simpleerp/config@*, @types/jsdom@*, vitest@*, vue-tsc@* (+7 more)

### Community 55 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 56 - "useDraftText.ts"
Cohesion: 0.20
Nodes (9): t, t, DraftPullRequest, formatDate, t, find(), Tree, useDraftDate() (+1 more)

### Community 57 - "SpecsFeatureView.vue"
Cohesion: 0.16
Nodes (11): client, featureId, i18n, route, stateLabel(), statusOf(), t(), BoardStatus (+3 more)

### Community 58 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 59 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 60 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (10): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+2 more)

### Community 61 - "AgentQualityView.vue"
Cohesion: 0.15
Nodes (10): appliedFrom, appliedTo, draftFrom, draftTo, figureText(), frameKey, i18n, reloads (+2 more)

### Community 63 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 64 - "currentRoles.ts"
Cohesion: 0.28
Nodes (10): askDraftChanges(), followDraft(), fetchDraft(), fetchCurrentRoles(), MeAnswer, useCurrentRolesStore, useDraftPullRequest(), follow() (+2 more)

### Community 65 - "RevisionsView.vue"
Cohesion: 0.15
Nodes (6): failed, i18n, replaced, roles, sending, typed

### Community 66 - "createBackofficePlugins.ts"
Cohesion: 0.33
Nodes (6): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale()

### Community 67 - "triageList.ts"
Cohesion: 0.18
Nodes (11): createTriagesClient(), attempt(), call(), TriageView, FACETS, TRANSITIONS, TriageChip, TriageFacet (+3 more)

### Community 68 - "devops/src/shell/AppShell.vue"
Cohesion: 0.18
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 69 - "StateBadge.vue"
Cohesion: 0.17
Nodes (6): props, resolvedTone, STATE_TONES, i18n, id, route

### Community 70 - "HandoffActions.vue"
Cohesion: 0.20
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 71 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 72 - "platformClient.ts"
Cohesion: 0.33
Nodes (7): CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal()

### Community 73 - "useErrorStore"
Cohesion: 0.20
Nodes (4): FieldErrors, useFieldErrors(), useErrorStore, show()

### Community 74 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 75 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 76 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 77 - "ref_simpleerp_api_client"
Cohesion: 0.22
Nodes (8): AgentQualityClient, agentQualityClient, AgentQualityClientOptions, createAgentQualityClient(), attempt(), call(), QualityReport, QualityRecord

### Community 78 - "intakeError.ts"
Cohesion: 0.18
Nodes (9): call(), submit(), pause(), readProblem(), toBase64(), IntakeError, IntakeErrorKind, IntakeProblem (+1 more)

### Community 79 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 80 - "ref_lucide_vue_next"
Cohesion: 0.29
Nodes (5): a11y, props, emit, ErrorBannerProps, ErrorDialogProps

### Community 81 - "UiModal.vue"
Cohesion: 0.20
Nodes (8): content, emit, isError, onKeydown(), opener, panel, props, titleId

### Community 82 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): vite@*, engines, node, vite, license, name, private, type (+1 more)

### Community 83 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 84 - "SpecChecksView.vue"
Cohesion: 0.22
Nodes (6): createWorkClient(), attempt(), read(), client, i18n, route

### Community 85 - "CommitId.vue"
Cohesion: 0.20
Nodes (7): props, t, tone, copied, props, short, t

### Community 86 - "FixPullRequestView.vue"
Cohesion: 0.22
Nodes (5): client, i18n, outcomeText(), route, t()

### Community 87 - "ErrorOutlet.vue"
Cohesion: 0.22
Nodes (7): app, { banner, dialog }, errors, own, t(), label, title

### Community 88 - "PlaceholderView.vue"
Cohesion: 0.25
Nodes (6): createBackofficeRouter(), routes, vue-router, RouteMeta, route, { t }

### Community 89 - "ref_pinia"
Cohesion: 0.28
Nodes (6): { t }, theme, readStored(), ResolvedTheme, ThemePreference, useThemeStore

### Community 90 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 91 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 92 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 93 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 94 - "IntegrationPicks.vue"
Cohesion: 0.32
Nodes (7): COLUMNS, props, RESULT_KEYS, RESULT_TONES, resultLabel(), rows, t

### Community 95 - "UiCard.vue"
Cohesion: 0.29
Nodes (7): clickable, emit, heading, inputId, onChange(), props, titleId

### Community 96 - "UiFormField.vue"
Cohesion: 0.29
Nodes (7): emit, generatedId, inputId, message, messageId, onInput(), props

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

### Community 101 - "DraftPullRequestView.vue"
Cohesion: 0.33
Nodes (6): draft, loading, offline, problemText, route, t

### Community 102 - "UiButton.vue"
Cohesion: 0.33
Nodes (6): attributes, emit, inert, isLink, onClick(), props

### Community 103 - "@simpleerp/i18n"
Cohesion: 0.33
Nodes (3): { t }, { t }, @simpleerp/i18n

### Community 104 - "DuplicateRow.vue"
Cohesion: 0.40
Nodes (5): i18n, percent, props, stateLabel, t()

### Community 105 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 106 - "OfflineBanner.vue"
Cohesion: 0.40
Nodes (4): i18n, { online }, Connection, useConnection()

### Community 107 - "draftPullRequestTypes.ts"
Cohesion: 0.33
Nodes (5): DraftCommand, DraftContext, DraftProblem, DraftScreenshot, DraftState

### Community 109 - "UiToast.vue"
Cohesion: 0.40
Nodes (4): emit, icon, props, resume()

### Community 110 - "ErrorDialog.vue"
Cohesion: 0.33
Nodes (4): closeLabel, emit, props, whyId

### Community 111 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 112 - "backoffice/src/env.d.ts"
Cohesion: 0.50
Nodes (3): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue

### Community 113 - "agentQualityTypes.ts"
Cohesion: 0.50
Nodes (3): KindQuality, KpiFigure, KpiName

### Community 115 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 116 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 117 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1119 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `i18nKey` connect `i18nKey` to `DataTable.vue`, `AgentRightsView.vue`, `ref_vue`, `CandidateVerificationView.vue`, `AgentTeamList.vue`, `RepairCyclesView.vue`, `AggregatedList.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `RunResumeView.vue`, `TriagesListView.vue`, `ContractBody.vue`, `AgentCostsView.vue`, `AgentRolesListView.vue`, `RunCheckpointsListView.vue`, `ReportBugView.vue`, `WorkerHandoffView.vue`, `VerificationsListView.vue`, `ApprovalsView.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `TriageFacets.vue`, `RequestFeatureView.vue`, `useVerificationsList.ts`, `TriageBoardView.vue`, `createDevopsI18n.ts`, `ErrorMessage.vue`, `TriageRow.vue`, `DuplicatesView.vue`, `useScreenState.ts`, `useIntegrationText.ts`, `TriageBadges.vue`, `useDraftText.ts`, `SpecsFeatureView.vue`, `TriageListTable.vue`, `AgentQualityView.vue`, `RevisionsView.vue`, `devops/src/shell/AppShell.vue`, `StateBadge.vue`, `HandoffActions.vue`, `SpecChecksView.vue`, `FixPullRequestView.vue`, `SeveritySelect.vue`, `DuplicateRow.vue`, `OfflineBanner.vue`?**
  _High betweenness centrality (0.034) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058653846153846154 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `createBackofficePlugins.ts`, `platformClient.ts`, `useErrorStore`, `AppSidebar.vue`, `backoffice/package.json`, `dependencies`, `ErrorOutlet.vue`, `PlaceholderView.vue`, `ref_pinia`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `api-client/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.050816696914700546 - nodes in this community are weakly interconnected._
- **Should `DataTable.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05152394775036284 - nodes in this community are weakly interconnected._
- **Should `AgentRightsView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058823529411764705 - nodes in this community are weakly interconnected._