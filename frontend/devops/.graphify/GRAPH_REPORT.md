# Graph Report - devops

## Corpus Check
- 55 files · ~11,502 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 418 nodes · 662 edges · 18 communities (16 shown, 2 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 8 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- vue
- intakeClient.ts
- AggregatedList.vue
- ReportBugView.vue
- UserTicketView.vue
- ScreenshotMasker.vue
- RequestFeatureView.vue
- compilerOptions
- compilerOptions
- compilerOptions
- FacetPanel.vue
- DataTable.vue
- useLoadProgress
- intakeError.ts
- FormField.vue
- useOnline.ts
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 19 edges
2. `compilerOptions` - 16 edges
3. `compilerOptions` - 16 edges
4. `compilerOptions` - 13 edges
5. `createIntakeClient()` - 10 edges
6. `vue-router` - 9 edges
7. `IntakeClient` - 9 edges
8. `IntakeError` - 9 edges
9. `scripts` - 7 edges
10. `ListPage` - 7 edges

## Surprising Connections (you probably didn't know these)
- `call()` --calls--> `IntakeError`  [EXTRACTED]
  src/api/intakeClient.ts → src/api/intakeError.ts
- `load()` --calls--> `IntakeError`  [EXTRACTED]
  src/views/intake/UserTicketView.vue → src/api/intakeError.ts
- `MaskerChange` --references--> `ScreenshotInput`  [EXTRACTED]
  src/views/intake/ScreenshotMasker.vue → src/api/intakeTypes.ts
- `ListConfig` --references--> `ListPage`  [EXTRACTED]
  src/views/lists/AggregatedList.vue → src/api/intakeTypes.ts
- `createDevopsApp()` --calls--> `createDevopsI18n()`  [EXTRACTED]
  src/app/createDevopsApp.ts → src/i18n/createDevopsI18n.ts

## Import Cycles
- None detected.

## Communities (18 total, 2 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.05
Nodes (51): devDependencies, axe-core@4.14.1, @axe-core/playwright@4.14.1, eslint@10.16.0, @eslint/js@10.0.1, eslint-plugin-vue@10.12.1, globals@17.14.0, jsdom@31.0.1 (+43 more)

### Community 1 - "vue"
Cohesion: 0.06
Nodes (36): dependencies, lucide-vue-next@1.0.0, pinia@4.1.0, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, pinia, vue (+28 more)

### Community 2 - "intakeClient.ts"
Cohesion: 0.09
Nodes (34): createIntakeClient(), call(), submit(), IntakeClient, pagePath(), pause(), readProblem(), RETRIED_STATUSES (+26 more)

### Community 3 - "AggregatedList.vue"
Cohesion: 0.06
Nodes (36): KpiItem, ListState, Page, PAGE_SIZE, PagedList, PageQuery, usePagedList(), attentionCount (+28 more)

### Community 4 - "ReportBugView.vue"
Cohesion: 0.07
Nodes (31): ScreenshotInput, canSend, caseState, client, dialog, Failure, failure, failureOf() (+23 more)

### Community 5 - "UserTicketView.vue"
Cohesion: 0.08
Nodes (27): client, errorAction, errorReference, errorTitle, errorWhy, failure, FEATURE_NEXT, filedIssue (+19 more)

### Community 6 - "ScreenshotMasker.vue"
Cohesion: 0.12
Nodes (24): MaskArea, maskPixels(), maskScreenshot(), areaBetween(), areas, bitmap, canvas, clear() (+16 more)

### Community 7 - "RequestFeatureView.vue"
Cohesion: 0.09
Nodes (21): canSend, client, dialog, example, Failure, failure, failureOf(), i18n (+13 more)

### Community 8 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 9 - "compilerOptions"
Cohesion: 0.11
Nodes (17): compilerOptions, composite, isolatedModules, jsx, lib, module, moduleResolution, noEmit (+9 more)

### Community 10 - "compilerOptions"
Cohesion: 0.13
Nodes (14): compilerOptions, composite, isolatedModules, lib, module, moduleResolution, noEmit, resolveJsonModule (+6 more)

### Community 11 - "FacetPanel.vue"
Cohesion: 0.16
Nodes (11): button, close(), emit, FacetGroup, FacetOption, onDocumentKey(), open, phone (+3 more)

### Community 12 - "DataTable.vue"
Cohesion: 0.24
Nodes (9): DataTableColumn, DataTableSort, emit, keyOf(), props, Row, selectedSet, sortBy() (+1 more)

### Community 13 - "useLoadProgress"
Cohesion: 0.43
Nodes (6): LoadProgress, useLoadProgress(), clear(), start(), stop(), load()

### Community 14 - "intakeError.ts"
Cohesion: 0.33
Nodes (4): RFC-9457, IntakeError, IntakeErrorKind, IntakeProblem

### Community 15 - "FormField.vue"
Cohesion: 0.33
Nodes (5): describedby, errorId, helpId, invalid, props

## Knowledge Gaps
- **1 isolated node(s):** `RFC-9457`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 209 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **2 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `package.json`, `AggregatedList.vue`, `ReportBugView.vue`, `UserTicketView.vue`, `ScreenshotMasker.vue`, `RequestFeatureView.vue`, `FacetPanel.vue`, `DataTable.vue`, `useLoadProgress`, `FormField.vue`, `useOnline.ts`?**
  _High betweenness centrality (0.297) - this node is a cross-community bridge._
- **What connects `RFC-9457` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.05185185185185185 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `vue` to `package.json`, `UserTicketView.vue`?**
  _High betweenness centrality (0.036) - this node is a cross-community bridge._
- **Should `vue` be split into smaller, more focused modules?**
  _Cohesion score 0.058069381598793365 - nodes in this community are weakly interconnected._
- **Should `intakeClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.09065679925994449 - nodes in this community are weakly interconnected._
- **Should `AggregatedList.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05656565656565657 - nodes in this community are weakly interconnected._