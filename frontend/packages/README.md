<p align="center">
  <h1 align="center">📦 Shared front-end packages</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Tests: Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>frontend/packages/</b> holds the <b>five TypeScript packages</b> that every SimpleERP front end shares: the
  <b>design tokens</b>, the <b>component library</b>, the <b>messages</b>, the <b>typed API client</b> and the
  <b>lint and type settings</b>. An app takes its look, its words and its calls to the back end from here, and
  nowhere else.
</p>

> [!NOTE]
> **Status:** all five packages are built and tested, from tickets `T0.07` (tokens), `T0.15` (components), `T0.16`
> (i18n), `T0.20` (API client) and `T0.02` (config). Only the back office uses them so far. The components are the
> six base ones of phase P0, and more come with the screens of later phases.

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

The packages sit under `frontend/` in the layout of
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md). Each is a private pnpm package in the
`@simpleerp` scope, and none holds a business rule.

| Package | Holds | README |
| --- | --- | --- |
| `@simpleerp/tokens` | Colours, spacing, density, typefaces, radius and elevation, in light and dark, as CSS variables and TypeScript | [tokens](tokens/README.md) |
| `@simpleerp/ui` | Vue components built on the tokens: button, card, form field, modal, toast, navigation item, icon and spinner | [ui](ui/README.md) |
| `@simpleerp/i18n` | French and English catalogues, formats per locale, error code to message keys, and the Vue plugin | [i18n](i18n/README.md) |
| `@simpleerp/api-client` | The client of the platform API, typed from its OpenAPI document, with its problem+json errors | [api-client](api-client/README.md) |
| `@simpleerp/config` | The shared ESLint and strict TypeScript settings | [config](config/README.md) |

| Delivers | Specification |
| --- | --- |
| The front-end stack | [D407](../../docs/specs/06-decisions/technical/d407-front-end.md) |
| Tokens: indigo, density, light and dark, typefaces | [D41](../../docs/specs/06-decisions/ux/d41-indigo-primary.md), [D42](../../docs/specs/06-decisions/ux/d42-density-per-role.md), [D43](../../docs/specs/06-decisions/ux/d43-light-and-dark.md), [D44](../../docs/specs/06-decisions/ux/d44-typefaces.md) |
| Icons | [D45](../../docs/specs/06-decisions/ux/d45-lucide-icons.md) |
| Languages | [D21](../../docs/specs/06-decisions/foundations/d21-languages.md) |
| Error messages | [D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md), [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| REST and OpenAPI | [REQ-T05-01](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md) |

## 💼 Business logic

The packages carry the promises that hold on every screen:

- **One look.** A component never holds a colour or a space of its own: it reads the tokens, so a change of brand or
  density is made once. A test checks the contrast of the token pairs
  ([Design tokens](../../docs/specs/04-ux/design-system/tokens.md)).
- **Light and dark.** Both themes come from the same tokens
  ([D43](../../docs/specs/06-decisions/ux/d43-light-and-dark.md)).
- **No text in code.** Every text of a screen is a key of a catalogue, so a language is added without touching a
  component ([Localisation](../../docs/specs/05-non-functional/localisation.md)).
- **Errors are never shown raw.** The API client turns a refused call into a typed error with its code, and the i18n
  package turns the code into a title, a reason and an action ([D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
- **The contract is the OpenAPI document.** The client's types are generated from the committed document of the
  platform service, so a change of the API that the front end does not follow fails a check
  ([REQ-T05-05](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).
- **Accessible by default.** The components follow [D46](../../docs/specs/06-decisions/ux/d46-accessibility-standard.md)
  and their tests run axe.

## ⚙️ How it works

```mermaid
flowchart LR
    subgraph PKG["frontend/packages"]
        CFG["config"]
        TK["tokens"]
        UI["ui"]
        I18["i18n"]
        API["api-client"]
    end
    OPENAPI[("backend/platform/openapi.json")]
    BO["backoffice"]
    UI --> TK
    OPENAPI -->|"openapi-typescript"| API
    BO --> UI & I18 & API & TK
    CFG -.->|"devDependency of every package and app"| UI
```

1. **Tokens are generated.** `pnpm --filter @simpleerp/tokens run build` reads the source under
   [`tokens/src/source/`](tokens/src/source), checks it (including contrast, in
   [`tokens/src/contrast/`](tokens/src/contrast)) and writes `dist/tokens.css`, `dist/tokens.ts` and the font files.
2. **Components use them.** [`ui`](ui/README.md) depends on the tokens, and its scripts build the tokens first. Its
   [`src/index.ts`](ui/src/index.ts) exports the components, and its `dist/ui.css` is the style sheet an app imports.
3. **Words come from catalogues.** [`i18n/src/index.ts`](i18n/src/index.ts) exports the plugin, the translation
   functions and `resolveErrorCode`, which maps a problem code to the keys of a title, a reason and an action.
4. **Calls are typed.** [`api-client/src/index.ts`](api-client/src/index.ts) exports `createApiClient` and the error
   classes. `pnpm --filter @simpleerp/api-client run generate` reads
   [`backend/platform/openapi.json`](../../backend/platform/openapi.json) and writes
   [`generated/platform.ts`](api-client/src/generated/platform.ts), and
   `check:generated` fails when the committed copy is stale.
5. **Settings are shared.** [`config`](config/README.md) exports `./eslint` and `./tsconfig`, which every package and
   app extends, so a rule changes in one place.

## 🕸️ Code graph

![graphify graph of packages](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `invalid()`,
`loadSource()` and `requireObject()` (the validation of the token source), `lucide-vue-next` (the icons of the UI),
`validateTypography()`, the `I18n` class and the `Catalogs` type. Its communities follow the packages: the UI
components around `UiModal.vue`, the i18n entry point, the tokens' source loader and the API client's entry point.
The [graph report](.graphify/GRAPH_REPORT.md) lists all of them.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages
```

## 📁 Structure

```text
packages/
├── api-client/             # @simpleerp/api-client
│   ├── scripts/            # generate.mjs: writes and checks the generated types
│   └── src/                # client/, problem/ (errors) and generated/ (platform.ts)
├── config/                 # @simpleerp/config: eslint.base.js and tsconfig.base.json
├── i18n/                   # @simpleerp/i18n
│   └── src/                # catalogs, formats, translate, errors, check and the plugin
├── tokens/                 # @simpleerp/tokens
│   └── src/                # source/ (the values), build/, generate/ and contrast/
└── ui/                     # @simpleerp/ui
    └── src/                # components/, errors/ and index.ts
```

Each package also has its own `tests/` folder, `tsconfig.json` and Vitest configuration.

## 🚀 Usage

An app lists the packages as workspace dependencies and imports them by name, as the
[back office](../backoffice/package.json) does:

```ts
import '@simpleerp/tokens/tokens.css'
import '@simpleerp/ui/style.css'
import { createApiClient } from '@simpleerp/api-client'
```

## ✅ Testing

```bash
pnpm --filter ./frontend/packages/<pkg> run lint
pnpm --filter ./frontend/packages/<pkg> run typecheck
pnpm --filter ./frontend/packages/<pkg> run test
```

## 📖 Related documentation

- [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) and
  [the design page](../../docs/technical/architecture/repository-layout.md)
- [D407 Front end](../../docs/specs/06-decisions/technical/d407-front-end.md)
- [Design system](../../docs/specs/04-ux/design-system/README.md)
- [The frontend folder](../README.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
