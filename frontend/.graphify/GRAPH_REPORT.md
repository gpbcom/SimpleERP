# Graph Report - frontend

## Corpus Check
- 412 files · ~98,663 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 2862 nodes · 5316 edges · 161 communities (126 shown, 35 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 89 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- api-client/package.json
- RequestsAssistantView.vue
- UiModal.vue
- AgentRightsView.vue
- AgentWorkersView.vue
- devops/src/router/routes.ts
- AgentTeamList.vue
- RepairCyclesView.vue
- ContractBody.vue
- WorkListView.vue
- WorkerHandoffsListView.vue
- FacetPanel.vue
- i18n/src/index.ts
- DraftPullRequestView.vue
- TriagesListView.vue
- RunResumeView.vue
- VulnerabilityCasesListView.vue
- RequestStatusListView.vue
- i18n/package.json
- config/package.json
- AgentCostsView.vue
- AgentRolesListView.vue
- WorkContractsListView.vue
- ReportBugView.vue
- WorkScreenFrame.vue
- i18nKey
- AggregatedList.vue
- VotesListView.vue
- ref_simpleerp_api_client
- RunCheckpointsListView.vue
- VerificationsListView.vue
- ref_vue
- agentTeamClient.ts
- intakeClient.ts
- workTypes.ts
- tokens/package.json
- RevisionsView.vue
- agentTeamActions.ts
- ApprovalTable.vue
- UserTicketView.vue
- AgentQualityView.vue
- ApprovalsView.vue
- ScreenshotMasker.vue
- RequestFeatureView.vue
- MyRequestsView.vue
- compilerOptions
- IntegrationPicks.vue
- requestStatusTypes.ts
- CustomOfferView.vue
- DuplicateRow.vue
- triagesTypes.ts
- useScreenState.ts
- ShippedView.vue
- DuplicatesView.vue
- PublicRequestsView.vue
- vulnerabilityCasesTypes.ts
- VulnerabilityCase
- ErrorMessage.vue
- SpecsFeatureView.vue
- useConnection
- createDevopsI18n.ts
- StateBadge.vue
- @simpleerp/i18n
- IntegrationView.vue
- BugOrFeatureRequestsView.vue
- requestVoteClient.ts
- TriageRow.vue
- compilerOptions
- compilerOptions
- WorkerHandoffView.vue
- HandoffContent.vue
- TriageBoardView.vue
- triageList.ts
- CandidateVerificationView.vue
- TriageBadges.vue
- vulnerabilityCaseList.ts
- compilerOptions
- ui/package.json
- dependencies
- requestVote.ts
- TriageListTable.vue
- devDependencies
- createBackofficePlugins.ts
- devDependencies
- requestStatus.ts
- FixPullRequestView.vue
- VulnerabilityCaseActions.vue
- HandoffActions.vue
- compilerOptions
- platformClient.ts
- ref_pinia
- compilerOptions
- compilerOptions
- dependencies
- VulnerabilityCaseListTable.vue
- DataTable.vue
- devops/src/shell/AppShell.vue
- devDependencies
- backoffice/package.json
- ErrorOutlet.vue
- useErrorStore
- devops/package.json
- currentRoles.ts
- usePagedList.ts
- useLoadProgress
- compilerOptions
- VerificationChecks.vue
- api-client/tsconfig.json
- compilerOptions
- PlaceholderView.vue
- scripts
- backoffice/src/main.ts
- backoffice/src/navigation/items.ts
- scripts
- SeveritySelect.vue
- intakeError.ts
- FormField.vue
- useAgentTeamList
- OfflineBanner.vue
- scripts
- backoffice/src/env.d.ts
- MaskedText.vue
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- createApprovalClient
- devops/tsconfig.json
- ui/src/env.d.ts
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
1. `i18nKey` - 72 edges
2. `useCurrentRolesStore` - 24 edges
3. `useConnection()` - 19 edges
4. `post()` - 17 edges
5. `KpiItem` - 17 edges
6. `useScreenState()` - 16 edges
7. `compilerOptions` - 16 edges
8. `compilerOptions` - 16 edges
9. `VulnerabilityCase` - 15 edges
10. `useRunResume()` - 15 edges

## Surprising Connections (you probably didn't know these)
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/triages/TriagesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `chips` --calls--> `t()`  [INFERRED]
  devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `groups` --calls--> `t()`  [INFERRED]
  devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → devops/src/components/shared/OfflineBanner.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/vulnerabilityCases/VulnerabilityCasesListView.vue → devops/src/components/shared/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (161 total, 35 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.06
Nodes (38): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+30 more)

### Community 1 - "api-client/package.json"
Cohesion: 0.05
Nodes (48): dependencies, openapi-fetch@*, devDependencies, eslint@*, globals@*, openapi-typescript@*, prettier@*, @simpleerp/config@* (+40 more)

### Community 2 - "RequestsAssistantView.vue"
Cohesion: 0.05
Nodes (46): createRequestsAssistantClient(), attempt(), post(), RequestsAssistantClient, AssistantAnswer, AssistantCall, AssistantExample, AssistantMessage (+38 more)

### Community 3 - "UiModal.vue"
Cohesion: 0.05
Nodes (41): attributes, emit, inert, isLink, onClick(), props, clickable, emit (+33 more)

### Community 4 - "AgentRightsView.vue"
Cohesion: 0.06
Nodes (41): AgentRightClient, agentRightClient, AgentRightClientOptions, createAgentRightClient(), attempt(), call(), ActorRole, AGENT_PERMISSIONS (+33 more)

### Community 5 - "AgentWorkersView.vue"
Cohesion: 0.06
Nodes (37): fetchWorkers(), Params, act(), acting, canAct, locked, offline, onStopRun() (+29 more)

### Community 6 - "devops/src/router/routes.ts"
Cohesion: 0.08
Nodes (27): columns, facets, kpis, columns, facets, kpis, intakeRoutes, listRoutes (+19 more)

### Community 7 - "AgentTeamList.vue"
Cohesion: 0.05
Nodes (38): activeView, AgentTeamFacetOption, bulkActions, busy, chartShown, chips, chooseView(), clearFilters() (+30 more)

### Community 8 - "RepairCyclesView.vue"
Cohesion: 0.07
Nodes (35): decideRepairs(), fetchRepairs(), RepairDecision, DECISIONS, t, HandoffRefusal, Repair, RepairCycles (+27 more)

### Community 9 - "ContractBody.vue"
Cohesion: 0.07
Nodes (34): criteriaColumns, gaps, list(), overlaps, props, roleColumns, roleNames(), t (+26 more)

### Community 10 - "WorkListView.vue"
Cohesion: 0.06
Nodes (35): chartBars, chips, clearFilters(), closeButton, closeDrawer(), drawerButton, drawerOpen, facetGroups (+27 more)

### Community 11 - "WorkerHandoffsListView.vue"
Cohesion: 0.06
Nodes (36): fetchHandoffs(), HandoffState, actions, columns, savedViews, actions, columns, savedViews (+28 more)

### Community 12 - "FacetPanel.vue"
Cohesion: 0.06
Nodes (31): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+23 more)

### Community 13 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 14 - "DraftPullRequestView.vue"
Cohesion: 0.09
Nodes (30): askDraftChanges(), followDraft(), fetchDraft(), t, t, props, t, tone (+22 more)

### Community 15 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (34): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+26 more)

### Community 16 - "RunResumeView.vue"
Cohesion: 0.08
Nodes (30): confirmAbandon(), confirming, emit, moving, position, submitMove(), t, countOf() (+22 more)

### Community 17 - "VulnerabilityCasesListView.vue"
Cohesion: 0.07
Nodes (33): busy, byState, canCreate, chips, chooseView(), clearFilters(), creating, creationFailed (+25 more)

### Community 18 - "RequestStatusListView.vue"
Cohesion: 0.06
Nodes (34): busy, chartItems, chips, chooseView(), clearFilters(), columns, empty, facets (+26 more)

### Community 19 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@*, jsdom@*, @simpleerp/config@*, typescript@*, vite@*, vitest@*, vue@* (+28 more)

### Community 20 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@*, eslint-plugin-vue@*, globals@*, typescript-eslint@*, vue-eslint-parser@*, devDependencies, eslint@* (+27 more)

### Community 21 - "AgentCostsView.vue"
Cohesion: 0.09
Nodes (24): AgentCostClient, agentCostClient, AgentCostClientOptions, createAgentCostClient(), attempt(), call(), BudgetNotice, BudgetNoticePage (+16 more)

### Community 22 - "AgentRolesListView.vue"
Cohesion: 0.10
Nodes (26): fetchRoles(), RoleState, attentionFirst, COLUMN_FIELDS, currentRoles, { load, facets, kpis, chart }, ready, router (+18 more)

### Community 23 - "WorkContractsListView.vue"
Cohesion: 0.09
Nodes (27): fetchContracts(), ContractState, AgentTeamView, useWorkContractsList(), checksText(), countOf(), gapsText(), load() (+19 more)

### Community 24 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 25 - "WorkScreenFrame.vue"
Cohesion: 0.07
Nodes (22): workClient, i18n, id, route, i18n, id, route, i18n (+14 more)

### Community 26 - "i18nKey"
Cohesion: 0.07
Nodes (23): i18n, TONES, i18n, i18n, emit, i18n, i18nKey, advisory (+15 more)

### Community 27 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (29): attentionCount, busy, chartItems, chips, chooseView(), clearFilters(), columns, errorReference (+21 more)

### Community 28 - "VotesListView.vue"
Cohesion: 0.08
Nodes (28): busy, chips, chooseView(), clearFilters(), COLUMNS, facets, FILTERS, groups (+20 more)

### Community 29 - "ref_simpleerp_api_client"
Cohesion: 0.12
Nodes (24): approveContract(), reviseContract(), stopContractRun(), fetchApprovals(), fetchContract(), ValuedProblemError, ApprovalContract, ApprovalState (+16 more)

### Community 30 - "RunCheckpointsListView.vue"
Cohesion: 0.10
Nodes (23): fetchCheckpoints(), COLUMN_FIELDS, currentRoles, defaultView, { load, facets, kpis, chart }, ready, router, { t, locale } (+15 more)

### Community 31 - "VerificationsListView.vue"
Cohesion: 0.08
Nodes (22): fetchVerifications(), VerificationState, AgentTeamAction, useVerificationsList(), countOf(), load(), valueOptions(), Catalogue (+14 more)

### Community 32 - "ref_vue"
Cohesion: 0.18
Nodes (22): CountChartItem, height, max, props, summary, KpiItem, *.vue, AgentRolesListModel (+14 more)

### Community 33 - "agentTeamClient.ts"
Cohesion: 0.11
Nodes (27): list(), ProblemValues, resolveBaseUrl(), scalarValues(), send(), withQuery(), AgentRole, AgentRun (+19 more)

### Community 34 - "intakeClient.ts"
Cohesion: 0.14
Nodes (20): IntakeClient, RETRIED_STATUSES, IntakeClientOptions, IntakeInput, IntakeReceipt, IntakeSubmission, ListPage, ListQuery (+12 more)

### Community 35 - "workTypes.ts"
Cohesion: 0.12
Nodes (22): WorkClient, WorkClientOptions, AgentPullRequest, AgentRunRecord, AgentTicket, ApprovalRecord, Reproduction, RootCause (+14 more)

### Community 36 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@*, @fontsource/jetbrains-mono@*, @fontsource/plus-jakarta-sans@*, tsx@*, @types/node@*, typescript@*, vitest@* (+21 more)

### Community 37 - "RevisionsView.vue"
Cohesion: 0.09
Nodes (18): createRevisionClient(), attempt(), send(), RevisionClient, revisionClient, RevisionClientOptions, PullRequestState, Revision (+10 more)

### Community 38 - "agentTeamActions.ts"
Cohesion: 0.14
Nodes (25): abandonRun(), clearBlocker(), moveRun(), post(), refuseContract(), rerunRun(), sendBlockers(), sendToRepair() (+17 more)

### Community 39 - "ApprovalTable.vue"
Cohesion: 0.09
Nodes (18): order, props, t, comment, emit, props, t, columns (+10 more)

### Community 40 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 41 - "AgentQualityView.vue"
Cohesion: 0.10
Nodes (21): AgentQualityClient, agentQualityClient, AgentQualityClientOptions, createAgentQualityClient(), attempt(), call(), KindQuality, KpiFigure (+13 more)

### Community 42 - "ApprovalsView.vue"
Cohesion: 0.10
Nodes (14): ApprovalClient, approvalClient, ApprovalClientOptions, ApprovalQueue, SpecChecksState, WaitingTicket, answers, busy (+6 more)

### Community 43 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 44 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (23): OnlineState, useOnline(), canSend, client, dialog, example, Failure, failure (+15 more)

### Community 45 - "MyRequestsView.vue"
Cohesion: 0.09
Nodes (17): anyAction, canComment(), canVote(), COMMENTABLE, empty, errorCode, failure, frozen (+9 more)

### Community 46 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 47 - "IntegrationPicks.vue"
Cohesion: 0.11
Nodes (18): Conflict, locale, props, t, time, stateLabel(), t, COLUMNS (+10 more)

### Community 48 - "requestStatusTypes.ts"
Cohesion: 0.15
Nodes (15): NoticeKind, RequestCommentWire, RequestNoticePage, RequestNoticePageWire, RequestNoticeWire, RequestRatingWire, RequestStatus, RequestStatusClientOptions (+7 more)

### Community 49 - "CustomOfferView.vue"
Cohesion: 0.09
Nodes (19): busy, canChoose, disabled, failed, i18n, loading, maintainer, missing (+11 more)

### Community 50 - "DuplicateRow.vue"
Cohesion: 0.15
Nodes (15): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+7 more)

### Community 51 - "triagesTypes.ts"
Cohesion: 0.16
Nodes (11): TriagesClient, Triage, TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire (+3 more)

### Community 52 - "useScreenState.ts"
Cohesion: 0.10
Nodes (13): copied, props, short, t, narrow, t, online, props (+5 more)

### Community 53 - "ShippedView.vue"
Cohesion: 0.09
Nodes (19): canRate, chosen, i18n, loadFailure, notice, { online }, Phase, phase (+11 more)

### Community 54 - "DuplicatesView.vue"
Cohesion: 0.10
Nodes (18): props, visible, useDuplicatesStore, code, enabled, errorTitle, i18n, link() (+10 more)

### Community 55 - "PublicRequestsView.vue"
Cohesion: 0.12
Nodes (20): canVote, change(), code, errorTitle, errorWhy, i18n, load(), loading (+12 more)

### Community 56 - "vulnerabilityCasesTypes.ts"
Cohesion: 0.16
Nodes (15): createVulnerabilityCasesClient(), attempt(), call(), callCase(), toCase(), toVersion(), VulnerabilityCaseCreation, VulnerabilityCaseFacets (+7 more)

### Community 57 - "VulnerabilityCase"
Cohesion: 0.20
Nodes (10): VulnerabilityCasesClient, VulnerabilityCase, VulnerabilityCaseChange, VulnerabilityCaseFix, VulnerabilityCaseVersion, VulnerabilityDeadline, refusalOf(), useVulnerabilityCaseStore (+2 more)

### Community 58 - "ErrorMessage.vue"
Cohesion: 0.16
Nodes (12): BADGE_TEXT_KEYS, BADGE_TONES, MAX_CYCLES, VerificationFindingRecord, VerificationRecord, VerificationVerdict, find(), Tree (+4 more)

### Community 59 - "SpecsFeatureView.vue"
Cohesion: 0.12
Nodes (13): i18n, route, client, featureId, i18n, route, stateLabel(), statusOf() (+5 more)

### Community 60 - "useConnection"
Cohesion: 0.20
Nodes (11): createFactoryOfferClient(), attempt(), call(), FactoryOfferClient, FactoryOffer, FactoryOfferClientOptions, FactoryOfferWire, OfferChoice (+3 more)

### Community 61 - "createDevopsI18n.ts"
Cohesion: 0.15
Nodes (13): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+5 more)

### Community 62 - "StateBadge.vue"
Cohesion: 0.11
Nodes (9): props, resolvedTone, STATE_TONES, client, i18n, route, i18n, id (+1 more)

### Community 63 - "@simpleerp/i18n"
Cohesion: 0.15
Nodes (11): layout, phone, { t }, { t }, theme, { t }, readStored(), ResolvedTheme (+3 more)

### Community 64 - "IntegrationView.vue"
Cohesion: 0.12
Nodes (17): stopRun(), fetchIntegration(), busy, canAct, code, finished, IntegrationContext, item (+9 more)

### Community 65 - "BugOrFeatureRequestsView.vue"
Cohesion: 0.14
Nodes (14): createIntakeClient(), call(), submit(), pagePath(), pause(), readProblem(), toBase64(), client (+6 more)

### Community 66 - "requestVoteClient.ts"
Cohesion: 0.21
Nodes (13): toPublicRow(), PublicRequestPageWire, PublicRequestRow, RequestVoteClientOptions, RequestVotePageWire, RequestVoteRow, RequestVoteView, VoteReceipt (+5 more)

### Community 67 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 68 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 69 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 70 - "WorkerHandoffView.vue"
Cohesion: 0.14
Nodes (14): fetchHandoff(), one(), act(), failed, handoffId, i18n, loadedState, maintainer (+6 more)

### Community 71 - "HandoffContent.vue"
Cohesion: 0.15
Nodes (15): checkColumns, checkRows, commitColumns, commitRows, i18n, props, t(), BADGE_TONES (+7 more)

### Community 72 - "TriageBoardView.vue"
Cohesion: 0.12
Nodes (14): actionsDisabled, COLUMNS, confirm(), errorCode, failed, i18n, loading, now (+6 more)

### Community 73 - "triageList.ts"
Cohesion: 0.14
Nodes (14): createTriagesClient(), attempt(), call(), TriageView, i18n, items, props, FACETS (+6 more)

### Community 74 - "CandidateVerificationView.vue"
Cohesion: 0.16
Nodes (13): fetchVerification(), badgeKey(), busy, canRepair, canSendBlockers, cyclesLeft, failed, loadedState (+5 more)

### Community 75 - "TriageBadges.vue"
Cohesion: 0.14
Nodes (11): TriageState, i18n, props, Tone, tone, TONES, button, choose() (+3 more)

### Community 76 - "vulnerabilityCaseList.ts"
Cohesion: 0.15
Nodes (12): VulnerabilityCaseView, i18n, items, props, cell(), EXPORT_COLUMNS, FACETS, useVulnerabilityCaseListStore (+4 more)

### Community 77 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 78 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@*, @simpleerp/tokens@*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 79 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, @simpleerp/i18n@*, @simpleerp/tokens@*, vue@*, vue-router@* (+6 more)

### Community 80 - "requestVote.ts"
Cohesion: 0.22
Nodes (9): createRequestVoteClient(), attempt(), call(), RequestVoteClient, PublicRequestPage, RequestVotePage, RequestVoteQuery, RequestVotePhase (+1 more)

### Community 81 - "TriageListTable.vue"
Cohesion: 0.16
Nodes (11): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+3 more)

### Community 83 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, globals@*, @playwright/test@*, @simpleerp/config@*, @vue/test-utils@*, axe-core (+5 more)

### Community 84 - "createBackofficePlugins.ts"
Cohesion: 0.31
Nodes (7): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter()

### Community 85 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@*, @axe-core/playwright@*, eslint@*, eslint-plugin-vue@*, @types/jsdom@*, @vue/test-utils@*, axe-core (+5 more)

### Community 86 - "requestStatus.ts"
Cohesion: 0.22
Nodes (9): createRequestStatusClient(), attempt(), call(), RequestStatusClient, RequestComment, RequestNotice, RequestRating, RequestStatusPhase (+1 more)

### Community 87 - "FixPullRequestView.vue"
Cohesion: 0.18
Nodes (8): createWorkClient(), attempt(), read(), client, i18n, outcomeText(), route, t()

### Community 88 - "VulnerabilityCaseActions.vue"
Cohesion: 0.18
Nodes (10): canClose, canConfirm, canFix, emit, form, i18n, open, props (+2 more)

### Community 89 - "HandoffActions.vue"
Cohesion: 0.20
Nodes (10): canClear, canStop, confirmStop(), decision, emit, i18n, missing, panel (+2 more)

### Community 90 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 91 - "platformClient.ts"
Cohesion: 0.33
Nodes (7): CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal()

### Community 92 - "ref_pinia"
Cohesion: 0.20
Nodes (7): collapsed, items, layout, symbol, { t }, useLayoutStore, Viewport

### Community 93 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 94 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 95 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@*, pinia@*, @simpleerp/api-client@*, vue@*, vue-router@*, lucide-vue-next, pinia (+3 more)

### Community 96 - "VulnerabilityCaseListTable.vue"
Cohesion: 0.18
Nodes (7): VulnerabilityCaseState, COLUMNS, emit, i18n, props, showPlaceholders, TONES

### Community 97 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 98 - "devops/src/shell/AppShell.vue"
Cohesion: 0.20
Nodes (7): NavigationItem, navigationItems, i18n, query, rolesStore, route, visibleItems

### Community 99 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@*, @testing-library/jest-dom@*, @testing-library/vue@*, typescript@*, vite@*, axe-core, typescript (+3 more)

### Community 100 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): @types/node@*, engines, node, @types/node, license, name, private, type (+1 more)

### Community 101 - "ErrorOutlet.vue"
Cohesion: 0.20
Nodes (9): @simpleerp/ui@*, app, { banner, dialog }, errors, own, t(), label, title (+1 more)

### Community 102 - "useErrorStore"
Cohesion: 0.22
Nodes (3): FieldErrors, useFieldErrors(), useErrorStore

### Community 103 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@*, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 104 - "currentRoles.ts"
Cohesion: 0.33
Nodes (6): fetchCurrentRoles(), MeAnswer, createDevopsRouter(), requireRole(), routes, useCurrentRolesStore

### Community 105 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 106 - "useLoadProgress"
Cohesion: 0.31
Nodes (9): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load(), retry() (+1 more)

### Community 107 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 108 - "VerificationChecks.vue"
Cohesion: 0.28
Nodes (7): VerificationCheckRecord, columns, output, props, rows, t, unreadable

### Community 109 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 110 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 111 - "PlaceholderView.vue"
Cohesion: 0.29
Nodes (5): routes, vue-router, RouteMeta, route, { t }

### Community 112 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 113 - "backoffice/src/main.ts"
Cohesion: 0.38
Nodes (3): checkPlatform(), callPlatform(), { app, router }

### Community 114 - "backoffice/src/navigation/items.ts"
Cohesion: 0.33
Nodes (5): NavItem, NavItemId, navItems, { t }, tabs

### Community 115 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 116 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 117 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): IntakeError, IntakeErrorKind, IntakeProblem, RFC-9457

### Community 118 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 120 - "OfflineBanner.vue"
Cohesion: 0.40
Nodes (3): i18n, { online }, Connection

### Community 121 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 122 - "backoffice/src/env.d.ts"
Cohesion: 0.50
Nodes (3): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue

### Community 123 - "MaskedText.vue"
Cohesion: 0.50
Nodes (3): i18n, label, props

### Community 124 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 125 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 126 - "vue"
Cohesion: 0.50
Nodes (4): vue@*, vue, peerDependencies, vue@*

### Community 128 - "createApprovalClient"
Cohesion: 1.00
Nodes (3): createApprovalClient(), attempt(), send()

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 1373 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **35 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `i18nKey` connect `i18nKey` to `RequestsAssistantView.vue`, `AgentRightsView.vue`, `AgentWorkersView.vue`, `AgentTeamList.vue`, `RepairCyclesView.vue`, `ContractBody.vue`, `WorkListView.vue`, `WorkerHandoffsListView.vue`, `FacetPanel.vue`, `DraftPullRequestView.vue`, `TriagesListView.vue`, `RunResumeView.vue`, `VulnerabilityCasesListView.vue`, `RequestStatusListView.vue`, `AgentCostsView.vue`, `AgentRolesListView.vue`, `WorkContractsListView.vue`, `ReportBugView.vue`, `WorkScreenFrame.vue`, `AggregatedList.vue`, `VotesListView.vue`, `RunCheckpointsListView.vue`, `VerificationsListView.vue`, `RevisionsView.vue`, `ApprovalTable.vue`, `UserTicketView.vue`, `AgentQualityView.vue`, `ApprovalsView.vue`, `ScreenshotMasker.vue`, `RequestFeatureView.vue`, `MyRequestsView.vue`, `IntegrationPicks.vue`, `CustomOfferView.vue`, `DuplicateRow.vue`, `useScreenState.ts`, `ShippedView.vue`, `DuplicatesView.vue`, `PublicRequestsView.vue`, `ErrorMessage.vue`, `SpecsFeatureView.vue`, `createDevopsI18n.ts`, `StateBadge.vue`, `TriageRow.vue`, `WorkerHandoffView.vue`, `HandoffContent.vue`, `TriageBoardView.vue`, `triageList.ts`, `TriageBadges.vue`, `vulnerabilityCaseList.ts`, `TriageListTable.vue`, `FixPullRequestView.vue`, `VulnerabilityCaseActions.vue`, `HandoffActions.vue`, `VulnerabilityCaseListTable.vue`, `devops/src/shell/AppShell.vue`, `SeveritySelect.vue`, `OfflineBanner.vue`, `MaskedText.vue`?**
  _High betweenness centrality (0.040) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.058653846153846154 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `backoffice/package.json`, `ErrorOutlet.vue`, `useErrorStore`, `dependencies`, `PlaceholderView.vue`, `backoffice/src/navigation/items.ts`, `createBackofficePlugins.ts`, `platformClient.ts`, `ref_pinia`?**
  _High betweenness centrality (0.023) - this node is a cross-community bridge._
- **Should `api-client/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.050816696914700546 - nodes in this community are weakly interconnected._
- **Why does `createDuplicatesClient()` connect `DuplicateRow.vue` to `DuplicatesView.vue`?**
  _High betweenness centrality (0.009) - this node is a cross-community bridge._
- **Should `RequestsAssistantView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05451127819548872 - nodes in this community are weakly interconnected._