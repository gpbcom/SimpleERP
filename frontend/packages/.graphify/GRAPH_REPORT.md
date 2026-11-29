# Graph Report - packages

## Corpus Check
- 64 files · ~11,170 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 447 nodes · 651 edges · 29 communities (19 shown, 10 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UiModal.vue
- config/package.json
- i18n/src/index.ts
- i18n/package.json
- api-client/package.json
- token-source.ts
- tokens/package.json
- compilerOptions
- api-client/src/index.ts
- load-source.ts
- devDependencies
- compilerOptions
- ref_vitest
- ui/package.json
- api-client/tsconfig.json
- compilerOptions
- scripts
- dependencies
- contrast-ratio.ts
- vue
- postcss
- @testing-library/jest-dom
- @testing-library/user-event
- @testing-library/vue
- eslint@10.16.0
- typescript@6.0.3
- vitest@5.1.2
- @vue/test-utils@2.6.0
- vue-tsc@3.3.14

## God Nodes (most connected - your core abstractions)
1. `invalid()` - 12 edges
2. `loadSource()` - 11 edges
3. `lucide-vue-next` - 11 edges
4. `compilerOptions` - 10 edges
5. `requireObject()` - 10 edges
6. `compilerOptions` - 10 edges
7. `I18n` - 7 edges
8. `validateTypography()` - 7 edges
9. `scripts` - 6 edges
10. `Catalogs` - 6 edges

## Surprising Connections (you probably didn't know these)
- `toApiError()` --calls--> `ApiProblemError`  [EXTRACTED]
  api-client/src/problem/to-api-error.ts → api-client/src/problem/api-problem-error.ts
- `toApiError()` --calls--> `ApiUnexpectedResponseError`  [EXTRACTED]
  api-client/src/problem/to-api-error.ts → api-client/src/problem/api-unexpected-response-error.ts
- `copyFonts()` --calls--> `FontFileMissingError`  [EXTRACTED]
  tokens/src/generate/copy-fonts.ts → tokens/src/generate/font-file-missing-error.ts
- `invalid()` --calls--> `TokenSourceError`  [EXTRACTED]
  tokens/src/source/load-source.ts → tokens/src/source/token-source-error.ts
- `loadSource()` --calls--> `TokenSourceError`  [EXTRACTED]
  tokens/src/source/load-source.ts → tokens/src/source/token-source-error.ts

## Import Cycles
- None detected.

## Communities (29 total, 10 thin omitted)

### Community 0 - "UiModal.vue"
Cohesion: 0.05
Nodes (44): lucide-vue-next, attributes, emit, inert, isLink, onClick(), props, clickable (+36 more)

### Community 1 - "config/package.json"
Cohesion: 0.06
Nodes (35): dependencies, @eslint/js@^10.0.1, eslint-plugin-vue@^10.12.1, globals@^17.14.0, typescript-eslint@^8.74.0, vue-eslint-parser@^10.4.2, devDependencies, eslint@^10.16.0 (+27 more)

### Community 2 - "i18n/src/index.ts"
Cohesion: 0.10
Nodes (24): availableLanguages(), catalogs, modules, compare(), findMissingKeys(), flatten(), ERROR_COMMON_KEYS, errorCatalog (+16 more)

### Community 3 - "i18n/package.json"
Cohesion: 0.07
Nodes (36): devDependencies, eslint@10.16.0, jsdom@31.0.1, @simpleerp/config@workspace:*, typescript@6.0.3, vite@8.4.0, vitest@5.1.2, vue@3.5.46 (+28 more)

### Community 4 - "api-client/package.json"
Cohesion: 0.07
Nodes (35): dependencies, openapi-fetch@0.17.0, devDependencies, eslint@10.16.0, globals@17.14.0, openapi-typescript@7.13.0, prettier@3.10.1, @simpleerp/config@workspace:* (+27 more)

### Community 5 - "token-source.ts"
Cohesion: 0.10
Nodes (19): generate(), main(), parseArgs(), copyFonts(), FontFileMissingError, baseDeclarations(), densityDeclarations(), renderCss() (+11 more)

### Community 6 - "tokens/package.json"
Cohesion: 0.08
Nodes (29): @fontsource/inter, @fontsource/jetbrains-mono, @fontsource/plus-jakarta-sans, tsx, devDependencies, @fontsource/inter@5.3.0, @fontsource/jetbrains-mono@5.3.0, @fontsource/plus-jakarta-sans@5.3.0 (+21 more)

### Community 7 - "compilerOptions"
Cohesion: 0.08
Nodes (22): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+14 more)

### Community 8 - "api-client/src/index.ts"
Cohesion: 0.17
Nodes (13): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, components, $defs, operations, paths (+5 more)

### Community 9 - "load-source.ts"
Cohesion: 0.25
Nodes (19): FONT_ROLES, invalid(), isObject(), Json, loadSource(), requireObject(), requirePositiveInteger(), requireText() (+11 more)

### Community 10 - "devDependencies"
Cohesion: 0.15
Nodes (13): axe-core, devDependencies, axe-core@4.14.1, globals@17.14.0, jsdom@31.0.1, @simpleerp/config@workspace:*, @types/node@22.20.7, vite@8.4.0 (+5 more)

### Community 11 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 13 - "ui/package.json"
Cohesion: 0.20
Nodes (9): engines, node, exports, ./style.css, license, name, private, type (+1 more)

### Community 14 - "api-client/tsconfig.json"
Cohesion: 0.22
Nodes (8): compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include, @simpleerp/config/tsconfig

### Community 15 - "compilerOptions"
Cohesion: 0.22
Nodes (8): compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include, @simpleerp/config/tsconfig

### Community 16 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 17 - "dependencies"
Cohesion: 0.50
Nodes (4): @simpleerp/tokens, dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*

### Community 18 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 19 - "vue"
Cohesion: 0.50
Nodes (4): vue@3.5.46, vue, peerDependencies, vue@3.5.46

## Knowledge Gaps
- **2 isolated node(s):** `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 170 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **10 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `lucide-vue-next` connect `UiModal.vue` to `dependencies`, `ui/package.json`?**
  _High betweenness centrality (0.067) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig`, `@simpleerp/config/tsconfig` to the rest of the system?**
  _2 weakly-connected nodes found - possible missing edges._
- **Should `UiModal.vue` be split into smaller, more focused modules?**
  _Cohesion score 0.05027322404371585 - nodes in this community are weakly interconnected._
- **Why does `openapi-fetch` connect `api-client/package.json` to `api-client/src/index.ts`?**
  _High betweenness centrality (0.020) - this node is a cross-community bridge._
- **Should `config/package.json` be split into smaller, more focused modules?**
  _Cohesion score 0.06423034330011074 - nodes in this community are weakly interconnected._
- **Why does `openapi-typescript` connect `api-client/package.json` to `token-source.ts`?**
  _High betweenness centrality (0.015) - this node is a cross-community bridge._
- **Should `i18n/src/index.ts` be split into smaller, more focused modules?**
  _Cohesion score 0.0975609756097561 - nodes in this community are weakly interconnected._