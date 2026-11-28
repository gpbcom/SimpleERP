# Graph Report - tokens

## Corpus Check
- 12 files · ~2,958 words
- Verdict: corpus is large enough that graph structure adds value.

## Summary
- 96 nodes · 153 edges · 13 communities (8 shown, 5 thin omitted)
- Extraction: 100% EXTRACTED · 0% INFERRED · 0% AMBIGUOUS
- Token cost: 0 input · 0 output

## Community Hubs (Navigation)
- load-source.ts
- token-source.ts
- compilerOptions
- package.json
- copy-fonts.ts
- devDependencies
- scripts
- contrast-ratio.ts
- vitest
- exports
- @fontsource/jetbrains-mono@5.3.0
- @fontsource/plus-jakarta-sans@5.3.0
- typescript@5.9.3

## God Nodes (most connected - your core abstractions)
1. `invalid()` - 12 edges
2. `loadSource()` - 11 edges
3. `requireObject()` - 10 edges
4. `compilerOptions` - 10 edges
5. `validateTypography()` - 7 edges
6. `validateFonts()` - 6 edges
7. `TokenSource` - 6 edges
8. `renderCss()` - 5 edges
9. `requireText()` - 5 edges
10. `TokenSourceError` - 5 edges

## Surprising Connections (you probably didn't know these)
- `copyFonts()` --calls--> `FontFileMissingError`  [EXTRACTED]
  src/generate/copy-fonts.ts → src/generate/font-file-missing-error.ts
- `invalid()` --calls--> `TokenSourceError`  [EXTRACTED]
  src/source/load-source.ts → src/source/token-source-error.ts
- `loadSource()` --calls--> `TokenSourceError`  [EXTRACTED]
  src/source/load-source.ts → src/source/token-source-error.ts

## Import Cycles
- None detected.

## Communities (13 total, 5 thin omitted)

### Community 0 - "load-source.ts"
Cohesion: 0.25
Nodes (19): FONT_ROLES, invalid(), isObject(), Json, loadSource(), requireObject(), requirePositiveInteger(), requireText() (+11 more)

### Community 1 - "token-source.ts"
Cohesion: 0.17
Nodes (14): baseDeclarations(), densityDeclarations(), renderCss(), renderDeclarations(), themeDeclarations(), pick(), renderTypeScript(), DensityValue (+6 more)

### Community 2 - "compilerOptions"
Cohesion: 0.17
Nodes (11): compilerOptions, lib, module, moduleResolution, noEmit, resolveJsonModule, skipLibCheck, strict (+3 more)

### Community 3 - "package.json"
Cohesion: 0.25
Nodes (7): engines, node, license, name, private, type, version

### Community 5 - "devDependencies"
Cohesion: 0.29
Nodes (7): devDependencies, @fontsource/inter@5.3.0, tsx@4.23.15, @types/node@22.20.7, @fontsource/inter, tsx, @types/node

### Community 6 - "scripts"
Cohesion: 0.50
Nodes (4): scripts, build, test, typecheck

### Community 7 - "contrast-ratio.ts"
Cohesion: 0.83
Nodes (3): contrastRatio(), linearise(), relativeLuminance()

### Community 9 - "exports"
Cohesion: 0.67
Nodes (3): exports, ./fonts/*, ./tokens.css

## Knowledge Gaps
- **5 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `TokenSource` connect `token-source.ts` to `load-source.ts`, `copy-fonts.ts`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Why does `devDependencies` connect `devDependencies` to `package.json`, `vitest`, `@fontsource/jetbrains-mono@5.3.0`, `@fontsource/plus-jakarta-sans@5.3.0`, `typescript@5.9.3`?**
  _High betweenness centrality (0.024) - this node is a cross-community bridge._
- **Why does `scripts` connect `scripts` to `package.json`?**
  _High betweenness centrality (0.019) - this node is a cross-community bridge._