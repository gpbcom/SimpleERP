# Graph Report - api-client

## Corpus Check
- 11 files · ~1,325 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 76 nodes · 105 edges · 12 communities (9 shown, 3 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- index.ts
- generate.mjs
- tsconfig.json
- package.json
- devDependencies
- scripts
- platform.ts
- globals
- openapi-fetch
- vitest
- typescript@6.0.3
- engines

## God Nodes (most connected - your core abstractions)
1. `scripts` - 6 edges
2. `ApiProblemError` - 5 edges
3. `ApiUnexpectedResponseError` - 5 edges
4. `toApiError()` - 5 edges
5. `compilerOptions` - 4 edges
6. `openapi-fetch` - 3 edges
7. `@simpleerp/config` - 3 edges
8. `globals` - 3 edges
9. `openapi-typescript` - 3 edges
10. `prettier` - 3 edges

## Surprising Connections (you probably didn't know these)
- `toApiError()` --calls--> `ApiProblemError`  [EXTRACTED]
  src/problem/to-api-error.ts → src/problem/api-problem-error.ts
- `toApiError()` --calls--> `ApiUnexpectedResponseError`  [EXTRACTED]
  src/problem/to-api-error.ts → src/problem/api-unexpected-response-error.ts

## Import Cycles
- None detected.

## Communities (12 total, 3 thin omitted)

### Community 0 - "index.ts"
Cohesion: 0.25
Nodes (8): ApiClientOptions, createApiClient(), PlatformClient, rejectNonSuccess, ApiProblemError, ApiUnexpectedResponseError, PROBLEM_CODE_MEMBER, toApiError()

### Community 1 - "generate.mjs"
Cohesion: 0.28
Nodes (5): openapi-typescript@7.13.0, openapi-typescript, generate(), main(), parseArgs()

### Community 2 - "tsconfig.json"
Cohesion: 0.22
Nodes (8): @simpleerp/config/tsconfig, compilerOptions, noEmit, resolveJsonModule, types, exclude, extends, include

### Community 3 - "package.json"
Cohesion: 0.25
Nodes (7): exports, license, name, private, type, types, version

### Community 4 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, eslint@10.16.0, prettier@3.10.1, @types/node@22.20.7, eslint, prettier, @types/node

### Community 5 - "scripts"
Cohesion: 0.33
Nodes (6): scripts, check:generated, generate, lint, test, typecheck

### Community 6 - "platform.ts"
Cohesion: 0.33
Nodes (5): components, $defs, operations, paths, webhooks

### Community 7 - "globals"
Cohesion: 0.40
Nodes (4): globals@17.14.0, @simpleerp/config@workspace:*, globals, @simpleerp/config

### Community 8 - "openapi-fetch"
Cohesion: 0.67
Nodes (3): dependencies, openapi-fetch@0.17.0, openapi-fetch

## Knowledge Gaps
- **1 isolated node(s):** `@simpleerp/config/tsconfig`
  These have ≤1 connection - possible missing edges. (Counts symbols only; 32 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **3 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `openapi-fetch` connect `openapi-fetch` to `index.ts`, `package.json`?**
  _High betweenness centrality (0.356) - this node is a cross-community bridge._
- **What connects `@simpleerp/config/tsconfig` to the rest of the system?**
  _1 weakly-connected nodes found - possible missing edges._
- **Why does `scripts` connect `scripts` to `package.json`?**
  _High betweenness centrality (0.114) - this node is a cross-community bridge._
- **Why does `devDependencies` connect `devDependencies` to `generate.mjs`, `package.json`, `globals`, `vitest`, `typescript@6.0.3`?**
  _High betweenness centrality (0.096) - this node is a cross-community bridge._