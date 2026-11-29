# Graph Report - frontend

## Corpus Check
- 156 files · ~26,284 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 1070 nodes · 1619 edges · 90 communities (56 shown, 34 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 15 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UiModal.vue
- ref_vue
- intakeClient.ts
- token-source.ts
- i18n/package.json
- api-client/package.json
- config/package.json
- ReportBugView.vue
- ScreenshotMasker.vue
- UserTicketView.vue
- AggregatedList.vue
- tokens/package.json
- RequestFeatureView.vue
- createDevopsI18n.ts
- compilerOptions
- api-client/src/index.ts
- load-source.ts
- @simpleerp/i18n
- createBackofficePlugins.ts
- AppSidebar.vue
- compilerOptions
- compilerOptions
- compilerOptions
- ui/package.json
- dependencies
- FacetPanel.vue
- platformClient.ts
- devDependencies
- devDependencies
- compilerOptions
- ErrorOutlet.vue
- compilerOptions
- compilerOptions
- DataTable.vue
- devDependencies
- backoffice/package.json
- useErrorStore
- devops/package.json
- usePagedList.ts
- ref_vue_router
- compilerOptions
- dependencies
- api-client/tsconfig.json
- compilerOptions
- scripts
- backoffice/src/main.ts
- scripts
- useLoadProgress
- intakeError.ts
- CountChart.vue
- FormField.vue
- reload
- scripts
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- useOnline.ts
- devops/tsconfig.json
- globals@17.14.0
- @playwright/test@1.65.1
- @types/node@22.20.7
- typescript@6.0.3
- vite@8.4.0
- @vitejs/plugin-vue@6.0.11
- vitest@5.1.2
- vue-tsc@3.3.14
- @axe-core/playwright@4.14.1
- eslint@10.16.0
- globals@17.14.0
- jsdom@31.0.1
- @playwright/test@1.65.1
- typescript@6.0.3
- vite@8.4.0
- @vitejs/plugin-vue@6.0.11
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
1. `compilerOptions` - 16 edges
2. `compilerOptions` - 16 edges
3. `@simpleerp/i18n` - 13 edges
4. `compilerOptions` - 13 edges
5. `invalid()` - 12 edges
6. `loadSource()` - 11 edges
7. `createIntakeClient()` - 10 edges
8. `compilerOptions` - 10 edges
9. `requireObject()` - 10 edges
10. `compilerOptions` - 10 edges

## Surprising Connections (you probably didn't know these)
- `callPlatform()` --calls--> `toRefusal()`  [EXTRACTED]
  backoffice/src/api/platformClient.ts → backoffice/src/errors/toRefusal.ts
- `callPlatform()` --calls--> `useErrorStore`  [EXTRACTED]
  backoffice/src/api/platformClient.ts → backoffice/src/stores/errors.ts
- `label` --calls--> `t()`  [INFERRED]
  backoffice/src/shell/ThemeSwitch.vue → backoffice/src/errors/ErrorOutlet.vue
- `title` --calls--> `t()`  [INFERRED]
  backoffice/src/views/PlaceholderView.vue → backoffice/src/errors/ErrorOutlet.vue
- `call()` --calls--> `IntakeError`  [EXTRACTED]
  devops/src/api/intakeClient.ts → devops/src/api/intakeError.ts

## Import Cycles
- None detected.

## Communities (90 total, 34 thin omitted)

### Community 0 - "UiModal.vue"
Cohesion: 0.05
Nodes (41): attributes, emit, inert, isLink, onClick(), props, clickable, emit (+33 more)

### Community 1 - "ref_vue"
Cohesion: 0.07
Nodes (30): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, *.vue, availableLanguages(), catalogs, modules, compare() (+22 more)

### Community 2 - "intakeClient.ts"
Cohesion: 0.09
Nodes (34): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+26 more)

### Community 3 - "token-source.ts"
Cohesion: 0.07
Nodes (19): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+11 more)

### Community 4 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@10.16.0, jsdom@31.0.1, @simpleerp/config@workspace:*, typescript@6.0.3, vite@8.4.0, vitest@5.1.2, vue@3.5.46 (+28 more)

### Community 5 - "api-client/package.json"
Cohesion: 0.07
Nodes (35): dependencies, openapi-fetch@0.17.0, devDependencies, eslint@10.16.0, globals@17.14.0, openapi-typescript@7.13.0, prettier@3.10.1, @simpleerp/config@workspace:* (+27 more)

### Community 6 - "config/package.json"
Cohesion: 0.07
Nodes (35): dependencies, @eslint/js@^10.0.1, eslint-plugin-vue@^10.12.1, globals@^17.14.0, typescript-eslint@^8.74.0, vue-eslint-parser@^10.4.2, devDependencies, eslint@^10.16.0 (+27 more)

### Community 7 - "ReportBugView.vue"
Cohesion: 0.08
Nodes (29): canSend, caseState, client, dialog, Failure, failure, failureOf(), i18n (+21 more)

### Community 8 - "ScreenshotMasker.vue"
Cohesion: 0.11
Nodes (26): ScreenshotInput, MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas (+18 more)

### Community 9 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 10 - "AggregatedList.vue"
Cohesion: 0.08
Nodes (25): KpiItem, attentionCount, busy, chartItems, chips, columns, errorReference, facets (+17 more)

### Community 11 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@5.3.0, @fontsource/jetbrains-mono@5.3.0, @fontsource/plus-jakarta-sans@5.3.0, tsx@4.23.15, @types/node@22.20.7, typescript@5.9.3, vitest@5.1.2 (+21 more)

### Community 12 - "RequestFeatureView.vue"
Cohesion: 0.09
Nodes (21): canSend, client, dialog, example, Failure, failure, failureOf(), i18n (+13 more)

### Community 13 - "createDevopsI18n.ts"
Cohesion: 0.11
Nodes (17): createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), i18nKey, LANGUAGES, messagesFor() (+9 more)

### Community 14 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 15 - "api-client/src/index.ts"
Cohesion: 0.17
Nodes (13): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, components, $defs, operations, paths (+5 more)

### Community 16 - "load-source.ts"
Cohesion: 0.25
Nodes (19): FONT_ROLES, invalid(), isObject(), Json, loadSource(), requireObject(), requirePositiveInteger(), requireText() (+11 more)

### Community 17 - "@simpleerp/i18n"
Cohesion: 0.15
Nodes (11): layout, phone, { t }, { t }, theme, { t }, readStored(), ResolvedTheme (+3 more)

### Community 18 - "createBackofficePlugins.ts"
Cohesion: 0.20
Nodes (10): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter(), routes (+2 more)

### Community 19 - "AppSidebar.vue"
Cohesion: 0.13
Nodes (12): NavItem, NavItemId, navItems, collapsed, items, layout, symbol, { t } (+4 more)

### Community 20 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 21 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 22 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 23 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 24 - "dependencies"
Cohesion: 0.14
Nodes (14): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, @simpleerp/i18n@workspace:*, @simpleerp/tokens@workspace:*, @simpleerp/ui@workspace:*, vue@3.5.46, vue-router@5.5.3 (+6 more)

### Community 25 - "FacetPanel.vue"
Cohesion: 0.16
Nodes (11): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+3 more)

### Community 27 - "platformClient.ts"
Cohesion: 0.27
Nodes (9): @simpleerp/api-client@workspace:*, CallPlatformOptions, platformClient, Refusal, RefusalPresentation, isRecord(), stringParams(), toRefusal() (+1 more)

### Community 28 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@4.14.1, @axe-core/playwright@4.14.1, eslint@10.16.0, jsdom@31.0.1, @types/jsdom@30.0.0, @vue/test-utils@2.6.0, axe-core (+5 more)

### Community 29 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@4.14.1, eslint-plugin-vue@10.12.1, @types/jsdom@30.0.0, @types/node@22.20.7, typescript-eslint@8.74.0, @vue/test-utils@2.6.0, axe-core (+5 more)

### Community 30 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 31 - "ErrorOutlet.vue"
Cohesion: 0.18
Nodes (9): app, { banner, dialog }, errors, own, t(), label, route, { t } (+1 more)

### Community 32 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 33 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 34 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 35 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@4.14.1, @testing-library/jest-dom@8.0.0, @testing-library/vue@8.1.0, typescript@6.0.3, vite@8.4.0, axe-core, typescript (+3 more)

### Community 36 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): @simpleerp/config@workspace:*, engines, node, @simpleerp/config, license, name, private, type (+1 more)

### Community 37 - "useErrorStore"
Cohesion: 0.22
Nodes (3): FieldErrors, useFieldErrors(), useErrorStore

### Community 38 - "devops/package.json"
Cohesion: 0.20
Nodes (9): @eslint/js@10.0.1, engines, node, @eslint/js, license, name, private, type (+1 more)

### Community 39 - "usePagedList.ts"
Cohesion: 0.20
Nodes (6): ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList()

### Community 40 - "ref_vue_router"
Cohesion: 0.38
Nodes (4): routes, intakeRoutes, userTicketRoutes, listRoutes

### Community 41 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 42 - "dependencies"
Cohesion: 0.22
Nodes (9): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, pinia, vue (+1 more)

### Community 43 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 44 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 45 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 46 - "backoffice/src/main.ts"
Cohesion: 0.38
Nodes (3): checkPlatform(), callPlatform(), { app, router }

### Community 47 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 48 - "useLoadProgress"
Cohesion: 0.43
Nodes (6): LoadProgress, useLoadProgress(), clear(), start(), stop(), load()

### Community 49 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): IntakeError, IntakeErrorKind, IntakeProblem, RFC-9457

### Community 50 - "CountChart.vue"
Cohesion: 0.33
Nodes (5): CountChartItem, height, max, props, summary

### Community 51 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

### Community 52 - "reload"
Cohesion: 0.40
Nodes (5): chooseView(), clearFilters(), onFacets(), reload(), removeChip()

### Community 53 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 54 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 55 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 56 - "vue"
Cohesion: 0.50
Nodes (4): vue@3.5.46, vue, peerDependencies, vue@3.5.46

## Knowledge Gaps
- **6 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `RFC-9457`, `@simpleerp/config/tsconfig` (+1 more)
  These have ≤1 connection - possible missing edges. (Counts symbols only; 463 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **34 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `backoffice/package.json`, `useErrorStore`, `createBackofficePlugins.ts`, `AppSidebar.vue`, `dependencies`, `platformClient.ts`, `ErrorOutlet.vue`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _6 weakly-connected nodes found - possible missing edges._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._
- **Why does `@simpleerp/ui` connect `dependencies` to `backoffice/package.json`, `backoffice/src/main.ts`, `ErrorOutlet.vue`?**
  _High betweenness centrality (0.012) - this node is a cross-community bridge._
- **Should `ref_vue` be split into smaller, more focused modules?**
  _Cohesion score 0.07215686274509804 - nodes in this community are weakly interconnected._
- **Why does `scripts` connect `scripts` to `backoffice/package.json`?**
  _High betweenness centrality (0.008) - this node is a cross-community bridge._
- **Should `intakeClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.09065679925994449 - nodes in this community are weakly interconnected._