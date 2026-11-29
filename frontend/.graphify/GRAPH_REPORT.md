# Graph Report - frontend

## Corpus Check
- 186 files · ~35,203 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1285 nodes · 2023 edges · 111 communities (77 shown, 34 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 24 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- intakeClient.ts
- i18n/src/index.ts
- i18n/package.json
- api-client/package.json
- config/package.json
- ReportBugView.vue
- platformClient.ts
- TriagesListView.vue
- tokens/package.json
- UserTicketView.vue
- ScreenshotMasker.vue
- AggregatedList.vue
- createDevopsI18n.ts
- TriageFacets.vue
- DuplicateRow.vue
- compilerOptions
- RequestFeatureView.vue
- TriageListTable.vue
- api-client/src/index.ts
- TriageBoardView.vue
- DuplicatesView.vue
- TriageRow.vue
- compilerOptions
- compilerOptions
- dependencies
- devDependencies
- compilerOptions
- ui/package.json
- createBackofficePlugins.ts
- @simpleerp/i18n
- triageBoard.ts
- AppSidebar.vue
- devDependencies
- compilerOptions
- compilerOptions
- compilerOptions
- dependencies
- triages.ts
- DataTable.vue
- devDependencies
- ref_lucide_vue_next
- UiModal.vue
- backoffice/package.json
- ref_vue
- devops/package.json
- usePagedList.ts
- ErrorOutlet.vue
- compilerOptions
- api-client/tsconfig.json
- compilerOptions
- PlaceholderView.vue
- TriageBadges.vue
- useLoadProgress
- ref_vue_router
- UiCard.vue
- UiFormField.vue
- scripts
- backoffice/src/navigation/items.ts
- scripts
- SeveritySelect.vue
- TriageKpiStrip.vue
- i18nKey
- t
- TriageBulkBar.vue
- UiButton.vue
- intakeError.ts
- CountChart.vue
- FormField.vue
- UiToast.vue
- ErrorDialog.vue
- reload
- scripts
- states/LoadProgress.vue
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- useOnline.ts
- devops/tsconfig.json
- @axe-core/playwright@4.14.1
- globals@17.14.0
- jsdom@31.0.1
- @types/node@22.20.7
- typescript@6.0.3
- @vitejs/plugin-vue@6.0.11
- @vue/test-utils@2.6.0
- @eslint/js@10.0.1
- globals@17.14.0
- jsdom@31.0.1
- @playwright/test@1.65.1
- @types/node@22.20.7
- typescript@6.0.3
- typescript-eslint@8.74.0
- vite@8.4.0
- vitest@5.1.2
- vue-eslint-parser@10.4.2
- vue-tsc@3.3.14
- eslint@10.16.0
- globals@17.14.0
- jsdom@31.0.1
- postcss@8.5.34
- @simpleerp/config@workspace:*
- @testing-library/user-event@14.6.13
- @types/node@22.20.7
- @vitejs/plugin-vue@6.0.11
- vitest@5.1.2
- @vue/test-utils@2.6.0
- vue-tsc@3.3.14

## God Nodes (most connected - your core abstractions)
1. `i18nKey` - 19 edges
2. `compilerOptions` - 16 edges
3. `compilerOptions` - 16 edges
4. `@simpleerp/i18n` - 13 edges
5. `compilerOptions` - 13 edges
6. `invalid()` - 12 edges
7. `loadSource()` - 11 edges
8. `createIntakeClient()` - 10 edges
9. `compilerOptions` - 10 edges
10. `requireObject()` - 10 edges

## Surprising Connections (you probably didn't know these)
- `useErrorStore` --indirect_call--> `show()`  [INFERRED]
  backoffice/src/stores/errors.ts → devops/src/components/triage-list/TriageFacets.vue
- `resultCount` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  devops/src/views/lists/TriagesListView.vue → devops/src/components/states/OfflineBanner.vue
- `label` --calls--> `t()`  [INFERRED]
  backoffice/src/shell/ThemeSwitch.vue → backoffice/src/errors/ErrorOutlet.vue
- `title` --calls--> `t()`  [INFERRED]
  backoffice/src/views/PlaceholderView.vue → backoffice/src/errors/ErrorOutlet.vue

## Import Cycles
- None detected.

## Communities (111 total, 34 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.08
Nodes (38): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+30 more)

### Community 1 - "intakeClient.ts"
Cohesion: 0.09
Nodes (34): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+26 more)

### Community 2 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 3 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@10.16.0, jsdom@31.0.1, @simpleerp/config@workspace:*, typescript@6.0.3, vite@8.4.0, vitest@5.1.2, vue@3.5.46 (+28 more)

### Community 4 - "api-client/package.json"
Cohesion: 0.07
Nodes (35): dependencies, openapi-fetch@0.17.0, devDependencies, eslint@10.16.0, globals@17.14.0, openapi-typescript@7.13.0, prettier@3.10.1, @simpleerp/config@workspace:* (+27 more)

### Community 5 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@^10.0.1, eslint-plugin-vue@^10.12.1, globals@^17.14.0, typescript-eslint@^8.74.0, vue-eslint-parser@^10.4.2, devDependencies, eslint@^10.16.0 (+27 more)

### Community 6 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 7 - "platformClient.ts"
Cohesion: 0.11
Nodes (14): checkPlatform(), callPlatform(), CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams() (+6 more)

### Community 8 - "TriagesListView.vue"
Cohesion: 0.08
Nodes (25): allowed, busy, chooseView(), clearFilters(), editFailed, empty, FACETS, i18n (+17 more)

### Community 9 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@5.3.0, @fontsource/jetbrains-mono@5.3.0, @fontsource/plus-jakarta-sans@5.3.0, tsx@4.23.15, @types/node@22.20.7, typescript@5.9.3, vitest@5.1.2 (+21 more)

### Community 10 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 11 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 12 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (24): attentionCount, busy, chartItems, chips, columns, errorReference, facets, groups (+16 more)

### Community 13 - "createDevopsI18n.ts"
Cohesion: 0.10
Nodes (17): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor(), modules (+9 more)

### Community 14 - "TriageFacets.vue"
Cohesion: 0.09
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 15 - "DuplicateRow.vue"
Cohesion: 0.13
Nodes (17): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+9 more)

### Community 16 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 17 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (21): canSend, client, dialog, example, Failure, failure, failureOf(), i18n (+13 more)

### Community 18 - "TriageListTable.vue"
Cohesion: 0.11
Nodes (18): TriageView, COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES (+10 more)

### Community 19 - "api-client/src/index.ts"
Cohesion: 0.17
Nodes (13): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, components, $defs, operations, paths (+5 more)

### Community 20 - "TriageBoardView.vue"
Cohesion: 0.11
Nodes (13): actionsDisabled, COLUMNS, errorCode, failed, i18n, loading, now, { online } (+5 more)

### Community 21 - "DuplicatesView.vue"
Cohesion: 0.12
Nodes (14): code, enabled, errorTitle, i18n, loading, { online }, requestId, route (+6 more)

### Community 22 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 23 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 24 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 25 - "dependencies"
Cohesion: 0.12
Nodes (16): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, @simpleerp/api-client@workspace:*, @simpleerp/i18n@workspace:*, @simpleerp/tokens@workspace:*, @simpleerp/ui@workspace:*, vue@3.5.46 (+8 more)

### Community 26 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, axe-core@4.14.1, eslint@10.16.0, @playwright/test@1.65.1, @simpleerp/config@workspace:*, @types/jsdom@30.0.0, vitest@5.1.2, vue-tsc@3.3.14 (+7 more)

### Community 27 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 28 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 29 - "createBackofficePlugins.ts"
Cohesion: 0.29
Nodes (7): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter()

### Community 30 - "@simpleerp/i18n"
Cohesion: 0.18
Nodes (9): { t }, { t }, theme, { t }, readStored(), ResolvedTheme, ThemePreference, useThemeStore (+1 more)

### Community 31 - "triageBoard.ts"
Cohesion: 0.20
Nodes (8): createTriagesClient(), attempt(), call(), TriagesClient, Triage, TriageBoardState, TriageBoardStatus, useTriageBoardStore

### Community 33 - "AppSidebar.vue"
Cohesion: 0.19
Nodes (9): layout, phone, collapsed, items, layout, symbol, { t }, useLayoutStore (+1 more)

### Community 34 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@4.14.1, @axe-core/playwright@4.14.1, eslint@10.16.0, eslint-plugin-vue@10.12.1, @types/jsdom@30.0.0, @vue/test-utils@2.6.0, axe-core (+5 more)

### Community 36 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 37 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 38 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 39 - "dependencies"
Cohesion: 0.18
Nodes (11): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, @simpleerp/api-client@workspace:*, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, pinia (+3 more)

### Community 40 - "triages.ts"
Cohesion: 0.31
Nodes (6): TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire

### Community 41 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 42 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@4.14.1, @testing-library/jest-dom@8.0.0, @testing-library/vue@8.1.0, typescript@6.0.3, vite@8.4.0, axe-core, typescript (+3 more)

### Community 43 - "ref_lucide_vue_next"
Cohesion: 0.29
Nodes (5): a11y, props, emit, ErrorBannerProps, ErrorDialogProps

### Community 44 - "UiModal.vue"
Cohesion: 0.20
Nodes (8): content, emit, isError, onKeydown(), opener, panel, props, titleId

### Community 45 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): vite@8.4.0, engines, node, vite, license, name, private, type (+1 more)

### Community 46 - "ref_vue"
Cohesion: 0.20
Nodes (6): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, *.vue, @simpleerp/tokens/tokens.css, *.vue

### Community 47 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @vitejs/plugin-vue@6.0.11, engines, node, @vitejs/plugin-vue, license, name, private, type (+1 more)

### Community 48 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 49 - "ErrorOutlet.vue"
Cohesion: 0.22
Nodes (7): app, { banner, dialog }, errors, own, t(), label, title

### Community 50 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 51 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 52 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 53 - "PlaceholderView.vue"
Cohesion: 0.29
Nodes (5): routes, vue-router, RouteMeta, route, { t }

### Community 54 - "TriageBadges.vue"
Cohesion: 0.25
Nodes (6): TriageState, i18n, props, Tone, tone, TONES

### Community 55 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 56 - "ref_vue_router"
Cohesion: 0.46
Nodes (3): intakeRoutes, userTicketRoutes, listRoutes

### Community 57 - "UiCard.vue"
Cohesion: 0.29
Nodes (7): clickable, emit, heading, inputId, onChange(), props, titleId

### Community 58 - "UiFormField.vue"
Cohesion: 0.29
Nodes (7): emit, generatedId, inputId, message, messageId, onInput(), props

### Community 59 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 60 - "backoffice/src/navigation/items.ts"
Cohesion: 0.33
Nodes (5): NavItem, NavItemId, navItems, { t }, tabs

### Community 61 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 62 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 63 - "TriageKpiStrip.vue"
Cohesion: 0.33
Nodes (5): KpiItem, i18n, items, props, TriageKpi

### Community 64 - "i18nKey"
Cohesion: 0.33
Nodes (5): i18n, { online }, Connection, useConnection(), i18nKey

### Community 65 - "t"
Cohesion: 0.38
Nodes (7): t(), chips, groups, orderOf(), resultCount, valueLabel(), viewLabel()

### Community 66 - "TriageBulkBar.vue"
Cohesion: 0.33
Nodes (5): button, choose(), emit, i18n, menuOpen

### Community 67 - "UiButton.vue"
Cohesion: 0.33
Nodes (6): attributes, emit, inert, isLink, onClick(), props

### Community 68 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): IntakeError, IntakeErrorKind, IntakeProblem, RFC-9457

### Community 69 - "CountChart.vue"
Cohesion: 0.33
Nodes (5): CountChartItem, height, max, props, summary

### Community 70 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 71 - "UiToast.vue"
Cohesion: 0.40
Nodes (4): emit, icon, props, resume()

### Community 72 - "ErrorDialog.vue"
Cohesion: 0.33
Nodes (4): closeLabel, emit, props, whyId

### Community 73 - "reload"
Cohesion: 0.40
Nodes (5): chooseView(), clearFilters(), onFacets(), reload(), removeChip()

### Community 74 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 75 - "states/LoadProgress.vue"
Cohesion: 0.50
Nodes (3): props, timer, visible

### Community 76 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 77 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 78 - "vue"
Cohesion: 0.50
Nodes (4): vue@3.5.46, vue, peerDependencies, vue@3.5.46

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 569 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `AppSidebar.vue`, `platformClient.ts`, `backoffice/package.json`, `ErrorOutlet.vue`, `PlaceholderView.vue`, `dependencies`, `backoffice/src/navigation/items.ts`, `createBackofficePlugins.ts`?**
  _High betweenness centrality (0.045) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `load-source.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07764876632801161 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `i18nKey` to `TriageBulkBar.vue`, `ReportBugView.vue`, `TriagesListView.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `AggregatedList.vue`, `createDevopsI18n.ts`, `TriageFacets.vue`, `DuplicateRow.vue`, `RequestFeatureView.vue`, `TriageListTable.vue`, `TriageBoardView.vue`, `DuplicatesView.vue`, `TriageBadges.vue`, `TriageRow.vue`, `SeveritySelect.vue`, `TriageKpiStrip.vue`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Should `intakeClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.09065679925994449 - nodes in this community are weakly interconnected._
- **Why does `scripts` connect `scripts` to `backoffice/package.json`?**
  _High betweenness centrality (0.009) - this node is a cross-community bridge._
- **Should `i18n/src/index.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.0975609756097561 - nodes in this community are weakly interconnected._