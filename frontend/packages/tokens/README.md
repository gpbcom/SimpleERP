<p align="center">
  <h1 align="center">🎨 @simpleerp/tokens</h1>
</p>

<p align="center">
  <img alt="TypeScript" src="https://img.shields.io/badge/language-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="CSS variables" src="https://img.shields.io/badge/output-CSS%20variables-1572B6?logo=css3&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>@simpleerp/tokens</b> holds the <b>design tokens</b> of SimpleERP: the <b>colours</b>, spacing, density,
  typography, radius and elevation values that every front end uses, in <b>light and dark</b> themes. One JSON file is
  the only source, and the build writes the <b>CSS variables</b>, a <b>typed TypeScript module</b> and the
  <b>fonts</b> from it.
</p>

> [!NOTE]
> **Status:** built by [T0.07](../../../docs/tickets/T0.07/TICKET.md). The colour contrast of every text pair is tested,
> and the components of [`@simpleerp/ui`](../ui/README.md) and the back office already use the output. Tokens for
> the specified patterns that no component uses yet are added with their components, phase by phase.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The package is one of the shared TypeScript packages of `frontend/packages/`
([D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)), in the front-end stack of
[D407](../../../docs/specs/06-decisions/technical/d407-front-end.md) and the
[front-end architecture](../../../docs/technical/architecture/frontend.md). It imports no other package.
[`@simpleerp/ui`](../ui/README.md) depends on it, and every front end imports its stylesheet once.

| Delivers | Specification |
| --- | --- |
| Colours, spacing, density, typography, radius and elevation | [Tokens](../../../docs/specs/04-ux/design-system/tokens.md), [Colours](../../../docs/specs/04-ux/visual-identity/colours.md), [Typography](../../../docs/specs/04-ux/visual-identity/typography.md) |
| An indigo primary colour | [D41](../../../docs/specs/06-decisions/ux/d41-indigo-primary.md) |
| Comfortable and compact density | [D42](../../../docs/specs/06-decisions/ux/d42-density-per-role.md) |
| Light and dark themes | [D43](../../../docs/specs/06-decisions/ux/d43-light-and-dark.md) |
| Three typefaces served by SimpleERP | [D44](../../../docs/specs/06-decisions/ux/d44-typefaces.md) |
| Contrast that meets the standard | [D46](../../../docs/specs/06-decisions/ux/d46-accessibility-standard.md) |

## 💼 Business logic

- **One look everywhere.** The back office, the portals and the mobile app take their colours, spaces and type from the
  same file, so a customer, a supplier and an employee see one product ([D41](../../../docs/specs/06-decisions/ux/d41-indigo-primary.md)).
- **Light or dark, as the person prefers.** Both themes carry every colour. Without a choice, the device setting applies
  ([D43](../../../docs/specs/06-decisions/ux/d43-light-and-dark.md)).
- **Density that fits the role.** A sales clerk with long lists can use the compact density, and a casual user keeps the
  comfortable one. Phones always stay comfortable ([D42](../../../docs/specs/06-decisions/ux/d42-density-per-role.md)).
- **Readable by everyone.** Every text colour pair is tested against the contrast ratios of the accessibility standard,
  so a low-contrast colour cannot ship ([D46](../../../docs/specs/06-decisions/ux/d46-accessibility-standard.md)).
- **No call to a third party.** The fonts are copied from pinned packages and served by SimpleERP itself, so a screen
  never asks Google for a font and a self-hosted company keeps its data on its servers
  ([D44](../../../docs/specs/06-decisions/ux/d44-typefaces.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    json["src/source/tokens.json"] --> load["loadSource"]
    load --> css["renderCss"]
    load --> ts["renderTypeScript"]
    load --> faces["renderFontFaces"]
    load --> fonts["copyFonts"]
    faces --> distCss["dist/tokens.css"]
    css --> distCss
    ts --> distTs["dist/tokens.ts"]
    fonts --> distFonts["dist/fonts/"]
    json --> contrast["contrast tests"]
```

1. **Hold the values once.** [`tokens.json`](src/source/tokens.json) is the only file to edit. It has the sections
   `colors`, `spacing`, `density`, `typography`, `radius`, `elevation` and `fonts`. Its TypeScript shape is
   [`token-source.ts`](src/source/token-source.ts).
2. **Validate the source.** [`loadSource`](src/source/load-source.ts) reads the file and checks every section. A wrong
   value throws a [`TokenSourceError`](src/source/token-source-error.ts) that names it, so an invalid source leaves no
   output.
3. **Write the CSS.** [`renderCss`](src/generate/render-css.ts) writes the variables of both themes and both densities,
   and [`renderFontFaces`](src/generate/render-font-faces.ts) writes the `@font-face` rules, into `dist/tokens.css`.
4. **Write the TypeScript.** [`renderTypeScript`](src/generate/render-typescript.ts) writes `dist/tokens.ts`, the typed
   `tokens` constant with the same values as the CSS.
5. **Copy the fonts.** [`copyFonts`](src/generate/copy-fonts.ts) copies the woff2 files of the three typefaces and their
   licences into `dist/fonts/`. A missing file throws a
   [`FontFileMissingError`](src/generate/font-file-missing-error.ts).
6. **Run the build.** [`buildTokens`](src/build/build-tokens.ts) chains the steps, and
   [`main.ts`](src/build/main.ts) runs it, prints each written path and sets the exit code to 1 on a source or font
   error. The output is deterministic.
7. **Check the contrast.** [`contrastRatio`](src/contrast/contrast-ratio.ts) computes the WCAG ratio of two colours, and
   [`palette-contrast.test.ts`](tests/contrast/palette-contrast.test.ts) applies it to each text pair of both themes.

| File of `dist/` | Holds |
| --- | --- |
| `tokens.css` | The font faces and the CSS variables of both themes and of both densities |
| `tokens.ts` | The `tokens` constant, typed, with the same values as the CSS |
| `fonts/` | The woff2 files of the three typefaces and their OFL licences |

`dist/` is built and is not committed, so a package that reads it, such as `@simpleerp/ui`, runs the build first.

## 🕸️ Code graph

![graphify graph of frontend/packages/tokens](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the validators of the source,
`invalid()`, `loadSource()`, `requireObject()`, `validateTypography()` and `validateFonts()`, then `TokenSource`,
`renderCss()` and `TokenSourceError`. The main communities are `load-source.ts`, `token-source.ts` and
`contrast-ratio.ts`. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/tokens
```

## 📁 Structure

```text
frontend/packages/tokens/
├── package.json              # @simpleerp/tokens, exports of dist/
├── tsconfig.json             # TypeScript settings
├── vitest.config.ts          # The Vitest suite
├── src/
│   ├── source/               # tokens.json, its types, its loader and its error
│   ├── generate/             # renderCss, renderTypeScript, renderFontFaces and copyFonts
│   ├── build/                # buildTokens and the entry point main.ts
│   └── contrast/             # The WCAG contrast ratio
├── tests/                    # Mirrors src/: source, generators, build and contrast
└── dist/                     # Built output, not committed: tokens.css, tokens.ts and fonts/
```

## 🚀 Usage

A front end imports the stylesheet once, at its entry point, and the typed values where it needs them:

```ts
import "@simpleerp/tokens/tokens.css";
import { tokens } from "@simpleerp/tokens";
```

The fonts are served from `@simpleerp/tokens/fonts/*`, as the font faces of `tokens.css` point to them.

- **Theme.** Set `data-theme="light"` or `data-theme="dark"` on the root element. Without it, `prefers-color-scheme`
  applies (D43).
- **Density.** Set `data-density="compact"` on the root element. The comfortable density is the default, and phones under
  768 px always use it (D42).

| CSS variable | Holds |
| --- | --- |
| `--color-*` | The colours of the current theme, such as `--color-primary` and `--color-text-muted` |
| `--space-*` | The spacing scale |
| `--row-height`, `--cell-padding`, `--field-height`, `--body-size` | The values of the current density |
| `--font-family-*` | The families of the headings, the body and the code |
| `--font-*` | The type styles: size, line height and weight |
| `--radius-*` | The radius values |
| `--elevation-*` | The elevation (shadow) values |

## ✅ Testing

```bash
pnpm --filter ./frontend/packages/tokens run build
pnpm --filter ./frontend/packages/tokens run test
pnpm --filter ./frontend/packages/tokens run typecheck
```

The Vitest suites cover the source, the generators, the build and the contrast checks. A pair that falls below its ratio
fails the test.

## 📖 Related documentation

- [Tokens](../../../docs/specs/04-ux/design-system/tokens.md), [Colours](../../../docs/specs/04-ux/visual-identity/colours.md), [Typography](../../../docs/specs/04-ux/visual-identity/typography.md)
- [D41](../../../docs/specs/06-decisions/ux/d41-indigo-primary.md), [D42](../../../docs/specs/06-decisions/ux/d42-density-per-role.md), [D43](../../../docs/specs/06-decisions/ux/d43-light-and-dark.md), [D44](../../../docs/specs/06-decisions/ux/d44-typefaces.md), [D46](../../../docs/specs/06-decisions/ux/d46-accessibility-standard.md)
- [D407 Front end](../../../docs/specs/06-decisions/technical/d407-front-end.md), [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), [Front end](../../../docs/technical/architecture/frontend.md)
- [T0.07 Design tokens package](../../../docs/tickets/T0.07/TICKET.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
