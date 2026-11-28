<p align="center">
  <h1 align="center">🛠️ @simpleerp/config</h1>
</p>

<p align="center">
  <img alt="TypeScript strict" src="https://img.shields.io/badge/language-TypeScript%20strict-3178C6?logo=typescript&logoColor=white">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="ESLint" src="https://img.shields.io/badge/lint-ESLint%20flat%20config-4B32C3?logo=eslint&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
</p>

<p align="center">
  <b>@simpleerp/config</b> holds the <b>ESLint settings</b> and the <b>strict TypeScript settings</b> that every
  SimpleERP front end shares. Each front end <b>extends them instead of writing its own</b>, so the same code rules
  apply to the back office, the portals, the mobile app and the shared packages.
</p>

> [!NOTE]
> **Status:** built by [T0.02](../../../docs/tickets/T0.02/TICKET.md). The two settings are used today by the
> back office and by the shared packages. The portals and the mobile app extend them when they are created in their
> own phases.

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

The package is private to the workspace and never published. It lives in `frontend/packages/config/`, in the layout of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), and carries the lint and type rules of
the front-end stack of [D407](../../../docs/specs/06-decisions/technical/d407-front-end.md) (Vue 3 with TypeScript). It
imports no other package of the workspace. [`@simpleerp/api-client`](../api-client/README.md),
[`@simpleerp/i18n`](../i18n/README.md), [`@simpleerp/ui`](../ui/README.md) and the
[back office](../../backoffice/package.json) list it as a development dependency.

| Import path | File | Holds |
| --- | --- | --- |
| `@simpleerp/config/eslint` | [`eslint.base.js`](eslint.base.js) | The shared ESLint flat configuration |
| `@simpleerp/config/tsconfig` | [`tsconfig.base.json`](tsconfig.base.json) | The strict TypeScript compiler options |

## 💼 Business logic

- **One code standard for every screen.** A company gets a back office, portals and a mobile app that behave alike
  because their code is held to the same rules, whoever wrote it, person or agent
  ([D407](../../../docs/specs/06-decisions/technical/d407-front-end.md)).
- **Errors are found before users find them.** `strict` mode refuses code that may read an undefined value, and the
  ESLint rules refuse common mistakes. CI runs both on every pull request, so a defect fails a check instead of
  reaching a screen ([AGENT.md](../../../AGENT.md), "CI/CD").
- **One place to change a rule.** A rule changed here changes everywhere at once, so the front ends cannot drift apart.

## ⚙️ How it works

```mermaid
flowchart LR
    Config["@simpleerp/config"] -->|"/eslint"| Lint["eslint.config.js of each front end"]
    Config -->|"/tsconfig"| Types["tsconfig.json of each front end"]
    Lint --> Front["backoffice, portals, mobile, packages"]
    Types --> Front
    Front --> CI["lint and typecheck in CI"]
```

1. **Export two files.** The `exports` of [`package.json`](package.json) map `./eslint` to
   [`eslint.base.js`](eslint.base.js) and `./tsconfig` to [`tsconfig.base.json`](tsconfig.base.json), and nothing else.
2. **Build the ESLint array.** [`eslint.base.js`](eslint.base.js) stacks the recommended rules of `@eslint/js`,
   `typescript-eslint` and `eslint-plugin-vue`, then sets ECMAScript 2022 modules with browser globals. For `.vue` files
   it uses `vue-eslint-parser` with the TypeScript parser inside, and it turns off `vue/multi-word-component-names`.
3. **Set the compiler options.** [`tsconfig.base.json`](tsconfig.base.json) turns on `strict`, targets ES2022, resolves
   modules the way a bundler does and keeps `isolatedModules` on, as Vite needs.
4. **Extend them.** A front end spreads the array in its own `eslint.config.js` and extends the tsconfig, then adds only
   what is its own, such as `include`. The package itself does the same in [`eslint.config.js`](eslint.config.js) and
   [`tsconfig.json`](tsconfig.json).
5. **Check them.** The tests run the shared settings on deliberately broken fixtures and expect the errors, so a weakened
   setting fails the suite.

## 🕸️ Code graph

![graphify graph of frontend/packages/config](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. The package is configuration, so its graph shows files and
settings rather than classes. Its most connected nodes are `compilerOptions` (the strict options), then `scripts`,
`globals` and `exports`, and the ESLint plugins `@eslint/js`, `eslint-plugin-vue`, `typescript-eslint` and
`vue-eslint-parser`. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/config
```

## 📁 Structure

```text
frontend/packages/config/
├── package.json              # @simpleerp/config and its two exports
├── eslint.base.js            # The shared ESLint flat configuration
├── tsconfig.base.json        # The strict TypeScript compiler options
├── eslint.config.js          # Lints this package with the shared settings
├── tsconfig.json             # Type-checks this package
├── vitest.config.ts          # The Vitest suite
└── tests/
    ├── eslint-settings.test.ts     # The shared lint rules, run on the fixtures
    ├── strict-typescript.test.ts   # The strict options, run on the fixtures
    └── fixtures/                   # Deliberately broken front ends, never built
```

## 🚀 Usage

A front end under `frontend/backoffice/`, `frontend/portals/<portal>/` or `frontend/mobile/` uses the package in three
steps.

1. Add it as a development dependency, with the workspace version:

   ```json
   "devDependencies": {
     "@simpleerp/config": "workspace:*"
   }
   ```

2. Extend the ESLint settings from `eslint.config.js`:

   ```js
   import shared from "@simpleerp/config/eslint";

   export default [...shared];
   ```

3. Extend the strict TypeScript options from `tsconfig.json`, and give the front end its own `include`:

   ```json
   {
     "extends": "@simpleerp/config/tsconfig",
     "include": ["src/**/*.ts", "src/**/*.vue"]
   }
   ```

## ✅ Testing

Run the scripts from the repository root, with the pnpm filter of [AGENT.md](../../../AGENT.md):

```bash
pnpm --filter ./frontend/packages/config run lint
pnpm --filter ./frontend/packages/config run typecheck
pnpm --filter ./frontend/packages/config run test
```

The folder `tests/fixtures/` holds two deliberately broken front ends:
[`eslint-front-end/`](tests/fixtures/eslint-front-end/eslint.config.js) breaks the lint rules, and
[`strict-front-end/`](tests/fixtures/strict-front-end/tsconfig.json) breaks the strict type rules. The tests run the shared
settings on them and expect the errors. A fixture is never a real front end and is never built: its errors are the
point.

## 📖 Related documentation

- [D407 Front end](../../../docs/specs/06-decisions/technical/d407-front-end.md) and [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)
- [Front end](../../../docs/technical/architecture/frontend.md) and [Repository layout](../../../docs/technical/architecture/repository-layout.md)
- [T0.02 Conventions for the shared libraries and the front ends](../../../docs/tickets/T0.02/TICKET.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
