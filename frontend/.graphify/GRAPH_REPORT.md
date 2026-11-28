# Graph Report - frontend

## Corpus Check
- 101 files · ~14,792 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 647 nodes · 957 edges · 55 communities (33 shown, 22 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 7 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UiModal.vue
- i18n/src/index.ts
- config/package.json
- i18n/package.json
- api-client/package.json
- ErrorOutlet.vue
- token-source.ts
- tokens/package.json
- compilerOptions
- api-client/src/index.ts
- load-source.ts
- ui/package.json
- AppSidebar.vue
- @simpleerp/i18n
- devDependencies
- createBackofficePlugins.ts
- compilerOptions
- compilerOptions
- compilerOptions
- devDependencies
- backoffice/package.json
- dependencies
- vue-router
- compilerOptions
- api-client/tsconfig.json
- compilerOptions
- theme.ts
- scripts
- items.ts
- scripts
- main.ts
- mobile/package.json
- contrast-ratio.ts
- vue
- backoffice/tsconfig.json
- @axe-core/playwright@4.14.1
- eslint@10.16.0
- globals@17.14.0
- jsdom@31.0.1
- @simpleerp/config@workspace:*
- vite@8.4.0
- @vue/test-utils@2.6.0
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
1. `@simpleerp/i18n` - 13 edges
2. `invalid()` - 12 edges
3. `loadSource()` - 11 edges
4. `compilerOptions` - 10 edges
5. `requireObject()` - 10 edges
6. `compilerOptions` - 10 edges
7. `vue-router` - 9 edges
8. `pinia` - 8 edges
9. `scripts` - 7 edges
10. `compilerOptions` - 7 edges

## Surprising Connections (you probably didn't know these)
- `label` --calls--> `t()`  [INFERRED]
  backoffice/src/shell/ThemeSwitch.vue → backoffice/src/errors/ErrorOutlet.vue
- `title` --calls--> `t()`  [INFERRED]
  backoffice/src/views/PlaceholderView.vue → backoffice/src/errors/ErrorOutlet.vue
- `checkPlatform()` --calls--> `callPlatform()`  [EXTRACTED]
  backoffice/src/api/checkPlatform.ts → backoffice/src/api/platformClient.ts
- `callPlatform()` --calls--> `toRefusal()`  [EXTRACTED]
  backoffice/src/api/platformClient.ts → backoffice/src/errors/toRefusal.ts
- `callPlatform()` --calls--> `useErrorStore`  [EXTRACTED]
  backoffice/src/api/platformClient.ts → backoffice/src/stores/errors.ts

## Import Cycles
- None detected.

## Communities (55 total, 22 thin omitted)

### Community 0 - "UiModal.vue"
Cohesion: 0.05
Nodes (41): attributes, emit, inert, isLink, onClick(), props, clickable, emit (+33 more)

### Community 1 - "i18n/src/index.ts"
Cohesion: 0.08
Nodes (29): @simpleerp/tokens/tokens.css, @simpleerp/ui/style.css, *.vue, availableLanguages(), catalogs, modules, compare(), findMissingKeys() (+21 more)

### Community 2 - "config/package.json"
Cohesion: 0.06
Nodes (35): dependencies, @eslint/js@^10.0.1, eslint-plugin-vue@^10.12.1, globals@^17.14.0, typescript-eslint@^8.74.0, vue-eslint-parser@^10.4.2, devDependencies, eslint@^10.16.0 (+27 more)

### Community 3 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@10.16.0, jsdom@31.0.1, @simpleerp/config@workspace:*, typescript@6.0.3, vite@8.4.0, vitest@5.1.2, vue@3.5.46 (+28 more)

### Community 4 - "api-client/package.json"
Cohesion: 0.07
Nodes (35): dependencies, openapi-fetch@0.17.0, devDependencies, eslint@10.16.0, globals@17.14.0, openapi-typescript@7.13.0, prettier@3.10.1, @simpleerp/config@workspace:* (+27 more)

### Community 5 - "ErrorOutlet.vue"
Cohesion: 0.10
Nodes (18): @simpleerp/api-client@workspace:*, checkPlatform(), callPlatform(), CallPlatformOptions, platformClient, app, { banner, dialog }, errors (+10 more)

### Community 6 - "token-source.ts"
Cohesion: 0.10
Nodes (19): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+11 more)

### Community 7 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): devDependencies, @fontsource/inter@5.3.0, @fontsource/jetbrains-mono@5.3.0, @fontsource/plus-jakarta-sans@5.3.0, tsx@4.23.15, @types/node@22.20.7, typescript@5.9.3, vitest@5.1.2 (+21 more)

### Community 8 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 9 - "api-client/src/index.ts"
Cohesion: 0.17
Nodes (13): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, components, $defs, operations, paths (+5 more)

### Community 10 - "load-source.ts"
Cohesion: 0.25
Nodes (19): FONT_ROLES, invalid(), isObject(), Json, loadSource(), requireObject(), requirePositiveInteger(), requireText() (+11 more)

### Community 11 - "ui/package.json"
Cohesion: 0.15
Nodes (14): dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*, engines, node, exports, ./style.css, lucide-vue-next (+6 more)

### Community 12 - "AppSidebar.vue"
Cohesion: 0.18
Nodes (9): layout, phone, collapsed, items, layout, symbol, { t }, useLayoutStore (+1 more)

### Community 13 - "@simpleerp/i18n"
Cohesion: 0.17
Nodes (9): @simpleerp/i18n@workspace:*, t(), { t }, label, { t }, theme, { t }, title (+1 more)

### Community 14 - "devDependencies"
Cohesion: 0.15
Nodes (13): devDependencies, axe-core@4.14.1, @playwright/test@1.65.1, @types/jsdom@30.0.0, @types/node@22.20.7, typescript@6.0.3, @vitejs/plugin-vue@6.0.11, axe-core (+5 more)

### Community 15 - "createBackofficePlugins.ts"
Cohesion: 0.31
Nodes (7): createBackofficeApp(), BackofficeOptions, createBackofficePlugins(), createBackofficeI18n(), BackofficeLocale, resolveInitialLocale(), createBackofficeRouter()

### Community 16 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 17 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 18 - "compilerOptions"
Cohesion: 0.18
Nodes (10): compilerOptions, composite, customConditions, noEmit, paths, tsBuildInfoFile, types, extends (+2 more)

### Community 20 - "devDependencies"
Cohesion: 0.18
Nodes (11): devDependencies, axe-core@4.14.1, @testing-library/jest-dom@8.0.0, @testing-library/vue@8.1.0, typescript@6.0.3, vite@8.4.0, axe-core, typescript (+3 more)

### Community 21 - "backoffice/package.json"
Cohesion: 0.20
Nodes (9): vitest@5.1.2, engines, node, vitest, license, name, private, type (+1 more)

### Community 22 - "dependencies"
Cohesion: 0.20
Nodes (10): dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*, @simpleerp/ui@workspace:*, vue@3.5.46, vue-router@5.5.3, lucide-vue-next, @simpleerp/tokens (+2 more)

### Community 23 - "vue-router"
Cohesion: 0.31
Nodes (6): routes, vue-router, RouteMeta, route, { t }, vue-router

### Community 24 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, composite, noEmit, tsBuildInfoFile, types, extends, include, @simpleerp/config/tsconfig

### Community 25 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 26 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 27 - "theme.ts"
Cohesion: 0.33
Nodes (6): pinia@4.1.0, readStored(), ResolvedTheme, ThemePreference, useThemeStore, pinia

### Community 28 - "scripts"
Cohesion: 0.29
Nodes (7): scripts, build, dev, lint, preview, test, typecheck

### Community 29 - "items.ts"
Cohesion: 0.33
Nodes (5): NavItem, NavItemId, navItems, { t }, tabs

### Community 30 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 32 - "mobile/package.json"
Cohesion: 0.50
Nodes (3): name, private, version

### Community 33 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 34 - "vue"
Cohesion: 0.50
Nodes (4): vue@3.5.46, vue, peerDependencies, vue@3.5.46

## Knowledge Gaps
- **5 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 255 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **22 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `@simpleerp/i18n` connect `@simpleerp/i18n` to `ErrorOutlet.vue`, `AppSidebar.vue`, `createBackofficePlugins.ts`, `backoffice/package.json`, `vue-router`, `items.ts`?**
  _High betweenness centrality (0.030) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _5 weakly-connected nodes found - possible missing edges._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05137844611528822 - nodes in this community are weakly interconnected._
- **Why does `pinia` connect `theme.ts` to `ErrorOutlet.vue`, `AppSidebar.vue`, `backoffice/package.json`, `createBackofficePlugins.ts`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `i18n/src/index.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.07653061224489796 - nodes in this community are weakly interconnected._
- **Why does `vue-router` connect `vue-router` to `AppSidebar.vue`, `backoffice/package.json`, `dependencies`, `createBackofficePlugins.ts`?**
  _High betweenness centrality (0.013) - this node is a cross-community bridge._
- **Should `config/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.06342494714587738 - nodes in this community are weakly interconnected._