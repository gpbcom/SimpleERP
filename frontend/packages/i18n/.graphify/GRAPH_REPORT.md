# Graph Report - i18n

## Corpus Check
- 18 files · ~2,840 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 89 nodes · 141 edges · 15 communities (9 shown, 6 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- createI18n.ts
- package.json
- compilerOptions
- errorCatalog.ts
- devDependencies
- catalogs.ts
- index.ts
- scripts
- findMissingKeys.ts
- @simpleerp/config
- vitest
- jsdom@31.0.1
- typescript@6.0.3
- vite@8.4.0
- yaml@2.9.1

## God Nodes (most connected - your core abstractions)
1. `I18n` - 7 edges
2. `vue` - 6 edges
3. `Catalogs` - 6 edges
4. `Catalog` - 5 edges
5. `compilerOptions` - 5 edges
6. `scripts` - 4 edges
7. `flatten()` - 4 edges
8. `findMissingKeys()` - 4 edges
9. `@simpleerp/config` - 3 edges
10. `vitest` - 3 edges

## Surprising Connections (you probably didn't know these)
- None detected - all connections are within the same source files.

## Import Cycles
- None detected.

## Communities (15 total, 6 thin omitted)

### Community 0 - "createI18n.ts"
Cohesion: 0.16
Nodes (11): vue@3.5.46, peerDependencies, vue@^3.5.0, vue, createI18n(), I18N_KEY, pickCatalog(), useI18n() (+3 more)

### Community 1 - "package.json"
Cohesion: 0.20
Nodes (9): engines, node, exports, license, main, name, private, type (+1 more)

### Community 2 - "compilerOptions"
Cohesion: 0.22
Nodes (8): @simpleerp/config/tsconfig, compilerOptions, lib, noEmit, resolveJsonModule, types, extends, include

### Community 3 - "errorCatalog.ts"
Cohesion: 0.22
Nodes (6): ERROR_COMMON_KEYS, errorCatalog, ErrorCatalogEntry, errorCatalogs, FALLBACK_ENTRY, resolveErrorCode()

### Community 4 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, eslint@10.16.0, @vue/test-utils@2.6.0, vue-tsc@3.3.14, eslint, @vue/test-utils, vue-tsc

### Community 5 - "catalogs.ts"
Cohesion: 0.29
Nodes (5): availableLanguages(), catalogs, modules, Catalog, Catalogs

### Community 6 - "index.ts"
Cohesion: 0.43
Nodes (3): formatDate(), formatMoney(), formatNumber()

### Community 7 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, lint, test, typecheck

### Community 8 - "findMissingKeys.ts"
Cohesion: 0.83
Nodes (3): compare(), findMissingKeys(), flatten()

## Knowledge Gaps
- **1 isolated node(s):** `@simpleerp/config/tsconfig`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 29 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **6 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `createI18n.ts` to `package.json`?**
  _High betweenness centrality (0.415) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Why does `devDependencies` connect `devDependencies` to `createI18n.ts`, `package.json`, `@simpleerp/config`, `vitest`, `jsdom@31.0.1`, `typescript@6.0.3`, `vite@8.4.0`, `yaml@2.9.1`?**
  _High betweenness centrality (0.116) - this node is a cross-community bridge._
- **Why does `scripts` connect `scripts` to `package.json`?**
  _High betweenness centrality (0.060) - this node is a cross-community bridge._