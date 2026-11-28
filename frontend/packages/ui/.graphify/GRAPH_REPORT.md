# Graph Report - ui

## Corpus Check
- 17 files · ~3,818 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 126 nodes · 180 edges · 21 communities (13 shown, 8 thin omitted)
- Extraction: 99% EXTRACTED · 1% INFERRED · 0% AMBIGUOUS · INFERRED: 2 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- UiButton.vue
- vue
- UiModal.vue
- package.json
- @vitejs/plugin-vue
- UiCard.vue
- UiFormField.vue
- devDependencies
- tsconfig.json
- UiToast.vue
- globals
- scripts
- dependencies
- axe-core@4.14.1
- eslint@10.16.0
- postcss@8.5.34
- @testing-library/jest-dom@8.0.0
- @testing-library/user-event@14.6.13
- @testing-library/vue@8.1.0
- @types/node@22.20.7
- vue-tsc@3.3.14

## God Nodes (most connected - your core abstractions)
1. `lucide-vue-next` - 11 edges
2. `vue` - 11 edges
3. `scripts` - 5 edges
4. `@vitejs/plugin-vue` - 4 edges
5. `@simpleerp/config` - 3 edges
6. `globals` - 3 edges
7. `vite` - 3 edges
8. `vitest` - 3 edges
9. `compilerOptions` - 3 edges
10. `engines` - 2 edges

## Surprising Connections (you probably didn't know these)
- `lucide-vue-next@1.0.0` --declares--> `lucide-vue-next`  [EXTRACTED]
  package.json → package.json  _Bridges community 12 → community 0_

## Import Cycles
- None detected.

## Communities (21 total, 8 thin omitted)

### Community 0 - "UiButton.vue"
Cohesion: 0.18
Nodes (12): lucide-vue-next, attributes, emit, inert, isLink, onClick(), props, a11y (+4 more)

### Community 1 - "vue"
Cohesion: 0.15
Nodes (10): vue@3.5.46, peerDependencies, vue@3.5.46, vue, @simpleerp/tokens/tokens.css, *.vue, closeLabel, emit (+2 more)

### Community 2 - "UiModal.vue"
Cohesion: 0.20
Nodes (8): content, emit, isError, onKeydown(), opener, panel, props, titleId

### Community 3 - "package.json"
Cohesion: 0.20
Nodes (9): engines, node, exports, ./style.css, license, name, private, type (+1 more)

### Community 4 - "@vitejs/plugin-vue"
Cohesion: 0.25
Nodes (6): vite@8.4.0, @vitejs/plugin-vue@6.0.11, vitest@5.1.2, vite, @vitejs/plugin-vue, vitest

### Community 5 - "UiCard.vue"
Cohesion: 0.29
Nodes (7): clickable, emit, heading, inputId, onChange(), props, titleId

### Community 6 - "UiFormField.vue"
Cohesion: 0.29
Nodes (7): emit, generatedId, inputId, message, messageId, onInput(), props

### Community 7 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, jsdom@31.0.1, typescript@6.0.3, @vue/test-utils@2.6.0, jsdom, typescript, @vue/test-utils

### Community 8 - "tsconfig.json"
Cohesion: 0.29
Nodes (6): ../config/tsconfig.base.json, compilerOptions, noEmit, types, extends, include

### Community 9 - "UiToast.vue"
Cohesion: 0.40
Nodes (4): emit, icon, props, resume()

### Community 10 - "globals"
Cohesion: 0.40
Nodes (4): globals@17.14.0, @simpleerp/config@workspace:*, globals, @simpleerp/config

### Community 11 - "scripts"
Cohesion: 0.40
Nodes (5): scripts, build, lint, test, typecheck

### Community 12 - "dependencies"
Cohesion: 0.50
Nodes (4): dependencies, lucide-vue-next@1.0.0, @simpleerp/tokens@workspace:*, @simpleerp/tokens

## Knowledge Gaps
- **1 isolated node(s):** `../config/tsconfig.base.json`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 53 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **8 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `vue` connect `vue` to `UiButton.vue`, `UiModal.vue`, `package.json`, `UiCard.vue`, `UiFormField.vue`, `UiToast.vue`?**
  _High betweenness centrality (0.308) - this node is a cross-community bridge._
- **What connects `../config/tsconfig.base.json` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Why does `lucide-vue-next` connect `UiButton.vue` to `UiModal.vue`, `package.json`, `UiCard.vue`, `UiFormField.vue`, `UiToast.vue`, `dependencies`?**
  _High betweenness centrality (0.220) - this node is a cross-community bridge._
- **Why does `devDependencies` connect `devDependencies` to `vue`, `package.json`, `@vitejs/plugin-vue`, `globals`, `axe-core@4.14.1`, `eslint@10.16.0`, `postcss@8.5.34`, `@testing-library/jest-dom@8.0.0`, `@testing-library/user-event@14.6.13`, `@testing-library/vue@8.1.0`, `@types/node@22.20.7`, `vue-tsc@3.3.14`?**
  _High betweenness centrality (0.142) - this node is a cross-community bridge._