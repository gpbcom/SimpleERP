# Graph Report - backoffice

## Corpus Check
- 36 files · ~3,670 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 194 nodes · 303 edges · 11 communities (10 shown, 1 thin omitted)
- Extraction: 98% EXTRACTED · 2% INFERRED · 0% AMBIGUOUS · INFERRED: 5 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- package.json
- vue
- createBackofficePlugins.ts
- platformClient.ts
- @simpleerp/i18n
- compilerOptions
- compilerOptions
- ErrorOutlet.vue
- compilerOptions
- scripts
- tsconfig.json

## God Nodes (most connected - your core abstractions)
1. `vue` - 15 edges
2. `@simpleerp/i18n` - 13 edges
3. `vue-router` - 9 edges
4. `pinia` - 8 edges
5. `scripts` - 7 edges
6. `compilerOptions` - 7 edges
7. `compilerOptions` - 7 edges
8. `createBackofficePlugins()` - 6 edges
9. `useErrorStore` - 6 edges
10. `lucide-vue-next` - 5 edges

## Surprising Connections (you probably didn't know these)
- `label` --calls--> `t()`  [INFERRED]
  src/shell/ThemeSwitch.vue → src/errors/ErrorOutlet.vue
- `title` --calls--> `t()`  [INFERRED]
  src/views/PlaceholderView.vue → src/errors/ErrorOutlet.vue
- `checkPlatform()` --calls--> `callPlatform()`  [EXTRACTED]
  src/api/checkPlatform.ts → src/api/platformClient.ts
- `callPlatform()` --calls--> `toRefusal()`  [EXTRACTED]
  src/api/platformClient.ts → src/errors/toRefusal.ts
- `callPlatform()` --calls--> `useErrorStore`  [EXTRACTED]
  src/api/platformClient.ts → src/stores/errors.ts

## Import Cycles
- None detected.

## Communities (11 total, 1 thin omitted)

### Community 0 - "package.json"
Cohesion: 0.07
Nodes (38): devDependencies, axe-core@4.14.1, @axe-core/playwright@4.14.1, eslint@10.16.0, globals@17.14.0, jsdom@31.0.1, @playwright/test@1.65.1, @simpleerp/config@workspace:* (+30 more)

### Community 1 - "vue"
Cohesion: 0.09
Nodes (22): vue, @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, NavItem, NavItemId, navItems, layout (+14 more)

### Community 2 - "createBackofficePlugins.ts"
Cohesion: 0.13
Nodes (16): pinia@4.1.0, pinia, vue-router, createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale (+8 more)

### Community 3 - "platformClient.ts"
Cohesion: 0.13
Nodes (14): @simpleerp/api-client@workspace:*, @simpleerp/api-client, checkPlatform(), callPlatform(), CallPlatformOptions, platformClient, Refusal, RefusalPresentation (+6 more)

### Community 4 - "@simpleerp/i18n"
Cohesion: 0.14
Nodes (13): dependencies, lucide-vue-next@1.0.0, @simpleerp/i18n@workspace:*, @simpleerp/tokens@workspace:*, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, @simpleerp/i18n (+5 more)

### Community 5 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 6 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 7 - "ErrorOutlet.vue"
Cohesion: 0.20
Nodes (9): @simpleerp/ui@workspace:*, @simpleerp/ui, app, { banner, dialog }, errors, own, t(), label (+1 more)

### Community 8 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 9 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

## Knowledge Gaps
- **3 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 83 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `package.json`, `vue`, `createBackofficePlugins.ts`, `platformClient.ts`, `ErrorOutlet.vue`?**
  _High betweenness centrality (0.169) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _3 weakly-connected nodes found - possible missing edges._
- **Should `package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.06736353077816493 - nodes in this community are weakly interconnected._
- **Why does `vue` connect `vue` to `package.json`, `createBackofficePlugins.ts`, `platformClient.ts`, `@simpleerp/i18n`, `ErrorOutlet.vue`?**
  _High betweenness centrality (0.159) - this node is a cross-community bridge._
- **Should `vue` be split into smaller, more focused modules?**
  _Cohesion score 0.09425287356321839 - nodes in this community are weakly interconnected._
- **Should `createBackofficePlugins.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.12698412698412698 - nodes in this community are weakly interconnected._
- **Should `platformClient.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.12615384615384614 - nodes in this community are weakly interconnected._