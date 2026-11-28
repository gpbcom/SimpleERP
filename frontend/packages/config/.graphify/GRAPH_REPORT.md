# Graph Report - config

## Corpus Check
- 6 files · ~229 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 58 nodes · 72 edges · 9 communities (8 shown, 1 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- eslint.base.js
- compilerOptions
- tsconfig.json
- package.json
- devDependencies
- peerDependencies
- scripts
- vitest
- exports

## God Nodes (most connected - your core abstractions)
1. `compilerOptions` - 10 edges
2. `scripts` - 4 edges
3. `globals` - 4 edges
4. `exports` - 3 edges
5. `@eslint/js` - 3 edges
6. `eslint-plugin-vue` - 3 edges
7. `typescript-eslint` - 3 edges
8. `vue-eslint-parser` - 3 edges
9. `eslint` - 3 edges
10. `typescript` - 3 edges

## Surprising Connections (you probably didn't know these)
- `eslint@^10.16.0` --declares--> `eslint`  [EXTRACTED]
  package.json → package.json  _Bridges community 4 → community 5_

## Import Cycles
- None detected.

## Communities (9 total, 1 thin omitted)

### Community 0 - "eslint.base.js"
Cohesion: 0.22
Nodes (11): dependencies, @eslint/js@^10.0.1, eslint-plugin-vue@^10.12.1, globals@^17.14.0, typescript-eslint@^8.74.0, vue-eslint-parser@^10.4.2, @eslint/js, eslint-plugin-vue (+3 more)

### Community 1 - "compilerOptions"
Cohesion: 0.20
Nodes (10): compilerOptions, isolatedModules, jsx, lib, module, moduleResolution, skipLibCheck, strict (+2 more)

### Community 2 - "tsconfig.json"
Cohesion: 0.22
Nodes (7): $schema, compilerOptions, noEmit, types, exclude, extends, include

### Community 3 - "package.json"
Cohesion: 0.33
Nodes (5): files, name, private, type, version

### Community 4 - "devDependencies"
Cohesion: 0.40
Nodes (5): devDependencies, eslint@^10.16.0, @types/node@^22.0.0, eslint, @types/node

### Community 5 - "peerDependencies"
Cohesion: 0.40
Nodes (5): typescript@^6.0.3, peerDependencies, eslint@^10.16.0, typescript@^6.0.3, typescript

### Community 6 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, lint, test, typecheck

### Community 8 - "exports"
Cohesion: 0.67
Nodes (3): exports, ./eslint, ./tsconfig

## Knowledge Gaps
- **1 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `compilerOptions` connect `compilerOptions` to `tsconfig.json`?**
  _High betweenness centrality (0.073) - this node is a cross-community bridge._
- **Why does `scripts` connect `scripts` to `package.json`?**
  _High betweenness centrality (0.068) - this node is a cross-community bridge._
- **Why does `dependencies` connect `eslint.base.js` to `package.json`?**
  _High betweenness centrality (0.053) - this node is a cross-community bridge._