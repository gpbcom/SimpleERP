# Graph Report - devops

## Corpus Check
- 85 files · ~20,421 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 632 nodes · 1065 edges · 36 communities (32 shown, 4 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 16 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- intakeClient.ts
- AggregatedList.vue
- DuplicatesView.vue
- TriagesListView.vue
- ReportBugView.vue
- UserTicketView.vue
- TriageFacets.vue
- ScreenshotMasker.vue
- createDevopsI18n.ts
- DuplicateRow.vue
- vue
- RequestFeatureView.vue
- TriageRow.vue
- compilerOptions
- compilerOptions
- devDependencies
- compilerOptions
- TriageListTable.vue
- package.json
- eslint.config.js
- triages.ts
- triageBoard.ts
- DataTable.vue
- triageList.ts
- pinia
- TriageBulkBar.vue
- useLoadProgress
- scripts
- SeveritySelect.vue
- TriageBadges.vue
- @vitejs/plugin-vue
- createTriagesClient
- useOnline.ts
- tsconfig.json
- @axe-core/playwright@4.14.1
- jsdom@31.0.1

## God Nodes (most connected - your core abstractions)
1. `vue` - 34 edges
2. `i18nKey` - 19 edges
3. `compilerOptions` - 16 edges
4. `compilerOptions` - 16 edges
5. `compilerOptions` - 13 edges
6. `vue-router` - 11 edges
7. `createIntakeClient()` - 10 edges
8. `IntakeClient` - 9 edges
9. `IntakeError` - 9 edges
10. `Triage` - 9 edges

## Surprising Connections (you probably didn't know these)
- `resultCount` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `viewLabel()` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `load()` --calls--> `IntakeError`  [EXTRACTED]
  src/views/intake/UserTicketView.vue → src/api/intakeError.ts
- `chips` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue
- `groups` --calls--> `t()`  [INFERRED]
  src/views/lists/TriagesListView.vue → src/components/states/OfflineBanner.vue

## Import Cycles
- None detected.

## Communities (36 total, 4 thin omitted)

### Community 0 - "intakeClient.ts"
Cohesion: 0.08
Nodes (38): RFC-9457, createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem() (+30 more)

### Community 1 - "AggregatedList.vue"
Cohesion: 0.05
Nodes (40): KpiItem, i18n, items, props, ListState, Page, PAGE_SIZE, PagedList (+32 more)

### Community 2 - "DuplicatesView.vue"
Cohesion: 0.05
Nodes (35): props, timer, visible, i18n, { online }, Connection, useConnection(), i18nKey (+27 more)

### Community 3 - "TriagesListView.vue"
Cohesion: 0.07
Nodes (32): t(), allowed, busy, chips, chooseView(), clearFilters(), editFailed, empty (+24 more)

### Community 4 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 5 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 6 - "TriageFacets.vue"
Cohesion: 0.08
Nodes (21): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+13 more)

### Community 7 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 8 - "createDevopsI18n.ts"
Cohesion: 0.13
Nodes (17): vue-router, createDevopsApp(), Catalogue, createDevopsI18n(), DevopsI18n, flatten(), LANGUAGES, messagesFor() (+9 more)

### Community 9 - "DuplicateRow.vue"
Cohesion: 0.13
Nodes (17): createDuplicatesClient(), attempt(), call(), DuplicatesClient, DuplicateCandidate, DuplicatesAnswer, DuplicatesClientOptions, DuplicatesWireAnswer (+9 more)

### Community 10 - "vue"
Cohesion: 0.09
Nodes (16): vue, CountChartItem, height, max, props, summary, describedby, errorId (+8 more)

### Community 11 - "RequestFeatureView.vue"
Cohesion: 0.10
Nodes (21): canSend, client, dialog, example, Failure, failure, failureOf(), i18n (+13 more)

### Community 12 - "TriageRow.vue"
Cohesion: 0.18
Nodes (15): acknowledgeBy, confirmLabel, emit, i18n, locked, props, resolveBy, severityLabel (+7 more)

### Community 13 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 14 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 15 - "devDependencies"
Cohesion: 0.13
Nodes (15): devDependencies, axe-core@4.14.1, eslint@10.16.0, @playwright/test@1.65.1, @types/jsdom@30.0.0, @types/node@22.20.7, vite@8.4.0, vue-tsc@3.3.14 (+7 more)

### Community 16 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 17 - "TriageListTable.vue"
Cohesion: 0.18
Nodes (9): COLUMNS, emit, i18n, onPriority(), onSeverity(), props, SEVERITIES, showPlaceholders (+1 more)

### Community 18 - "package.json"
Cohesion: 0.17
Nodes (11): typescript@6.0.3, @vue/test-utils@2.6.0, engines, node, license, name, private, type (+3 more)

### Community 19 - "eslint.config.js"
Cohesion: 0.18
Nodes (10): @eslint/js@10.0.1, eslint-plugin-vue@10.12.1, globals@17.14.0, typescript-eslint@8.74.0, vue-eslint-parser@10.4.2, @eslint/js, eslint-plugin-vue, globals (+2 more)

### Community 20 - "triages.ts"
Cohesion: 0.31
Nodes (6): TriageChange, TriagePage, TriagePageWire, TriageQuery, TriagesClientOptions, TriageWire

### Community 21 - "triageBoard.ts"
Cohesion: 0.25
Nodes (5): TriagesClient, Triage, TriageBoardState, TriageBoardStatus, useTriageBoardStore

### Community 22 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 23 - "triageList.ts"
Cohesion: 0.20
Nodes (9): TriageView, FACETS, TRANSITIONS, TriageCellChange, TriageChip, TriageFacet, TriageListStatus, TriageTicket (+1 more)

### Community 24 - "pinia"
Cohesion: 0.22
Nodes (9): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, @simpleerp/api-client@workspace:*, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, pinia (+1 more)

### Community 25 - "TriageBulkBar.vue"
Cohesion: 0.29
Nodes (6): TriageState, button, choose(), emit, i18n, menuOpen

### Community 26 - "useLoadProgress"
Cohesion: 0.39
Nodes (7): LoadProgress, useLoadProgress(), clear(), start(), stop(), load(), load()

### Community 27 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 28 - "SeveritySelect.vue"
Cohesion: 0.33
Nodes (5): Severity, emit, i18n, onChange(), SEVERITIES

### Community 29 - "TriageBadges.vue"
Cohesion: 0.29
Nodes (5): i18n, props, Tone, tone, TONES

### Community 30 - "@vitejs/plugin-vue"
Cohesion: 0.33
Nodes (4): @vitejs/plugin-vue@6.0.11, vitest@5.1.2, @vitejs/plugin-vue, vitest

### Community 31 - "createTriagesClient"
Cohesion: 1.00
Nodes (3): createTriagesClient(), attempt(), call()

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 316 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **4 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `AggregatedList.vue`, `DuplicatesView.vue`, `TriagesListView.vue`, `ReportBugView.vue`, `UserTicketView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `createDevopsI18n.ts`, `DuplicateRow.vue`, `RequestFeatureView.vue`, `TriageRow.vue`, `TriageListTable.vue`, `package.json`, `DataTable.vue`, `pinia`, `TriageBulkBar.vue`, `useLoadProgress`, `SeveritySelect.vue`, `TriageBadges.vue`, `useOnline.ts`?**
  _High betweenness centrality (0.306) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `intakeClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07764876632801161 - nodes in this community are weakly interconnected._
- **Why does `i18nKey` connect `DuplicatesView.vue` to `AggregatedList.vue`, `TriagesListView.vue`, `ReportBugView.vue`, `UserTicketView.vue`, `TriageFacets.vue`, `ScreenshotMasker.vue`, `createDevopsI18n.ts`, `DuplicateRow.vue`, `vue`, `RequestFeatureView.vue`, `TriageRow.vue`, `TriageListTable.vue`, `TriageBulkBar.vue`, `SeveritySelect.vue`, `TriageBadges.vue`?**
  _High betweenness centrality (0.076) - this node is a cross-community bridge._
- **Should `AggregatedList.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05061224489795919 - nodes in this community are weakly interconnected._
- **Why does `devDependencies` connect `devDependencies` to `@axe-core/playwright@4.14.1`, `jsdom@31.0.1`, `package.json`, `eslint.config.js`, `@vitejs/plugin-vue`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Should `DuplicatesView.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05365402405180388 - nodes in this community are weakly interconnected._