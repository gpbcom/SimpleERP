<p align="center">
  <h1 align="center">🖥️ Front ends</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Pinia" src="https://img.shields.io/badge/state-Pinia-FFD859">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Tests: Vitest and Playwright" src="https://img.shields.io/badge/tests-Vitest%20%2B%20Playwright-6E9F18?logo=vitest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>frontend/</b> holds every <b>SimpleERP front end</b>: the <b>back office</b> that people work in, the
  <b>customer and supplier portals</b> and the <b>offline-first mobile app</b>, all in <b>Vue 3 and TypeScript</b>,
  in one <b>pnpm workspace</b>. The apps share <b>design tokens</b>, <b>components</b>, <b>messages</b> and a
  <b>typed API client</b>, so every screen looks the same and reaches the back end the same way.
</p>

> [!NOTE]
> **Status:** the back office has its shell, its theme and language switches, its typed platform client and its error
> messages (tickets `T0.17`, `T0.20`, `T0.22` and `T0.23`), and its image. It has no business screen yet. The DevOps
> console (`devops/`) has its three intake screens and its three lists, with its image and its tests, and is the front
> end of the closed hosted service. The five shared packages are built. The mobile app is an empty package, and the
> portals do not exist: the roadmap brings them in phases P2, P4 and P5. The duplicate and triage screens of the
> console are built by `T1.24`, its agent-team screens by `T1.34`, which read endpoints (`/v1/agent-team/*`, and `/v1/me` for the roles) that the DevOps service does not serve yet: a pending service contract with no ticket, so the screens are hidden or show the error state until it lands. The read-only work screens of the agents' records (study, specs, bugs and their lists) are built by `T1.32`; the console's API endpoints for them come with the DevOps service, which is not part of this ticket. Its customer screens come with `T1.35`.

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

The folder follows the repository layout of
[D438](../docs/specs/06-decisions/technical/d438-repository-layout.md): the front ends are kept apart from the Python
back end, each app has exactly one image, and the packages they share live under `packages/`. The stack is the one of
[D407](../docs/specs/06-decisions/technical/d407-front-end.md): Vue 3 with TypeScript and Vite, Pinia for state, and
components built on the design system's tokens. The design is described in
[Front end](../docs/technical/architecture/frontend.md).

| Folder | What it is | State |
| --- | --- | --- |
| [`backoffice/`](backoffice/README.md) | The back-office web app, `@simpleerp/backoffice` | Shell built, no business screen |
| [`devops/`](devops/README.md) | The DevOps console of the closed hosted service, `@simpleerp/devops` | Intake, lists, agent-team and work screens built |
| [`mobile/`](mobile/README.md) | The offline-first mobile app, a progressive web app, `@simpleerp/mobile` | Empty package |
| `portals/<portal>/` | The customer and supplier portals | Not created yet |
| [`packages/`](packages/README.md) | Five shared packages: tokens, UI, i18n, API client and config | Built |

| Delivers | Specification |
| --- | --- |
| The front-end stack and its tests | [D407](../docs/specs/06-decisions/technical/d407-front-end.md) |
| One folder and one image per app | [D438](../docs/specs/06-decisions/technical/d438-repository-layout.md) |
| The app shell | [D47](../docs/specs/06-decisions/ux/d47-app-shell.md) |
| Error messages with a title, a why and an action | [D122](../docs/specs/06-decisions/ux/d122-error-message-standard.md) |

## 💼 Business logic

The front ends hold no business rule. The back-end services own the rules, and the screens show their answers. What
the front ends guarantee is the experience every person gets, whatever their role:

- **One look everywhere.** Every app uses the same tokens and components, so a person who knows the back office
  already knows a portal ([D41](../docs/specs/06-decisions/ux/d41-indigo-primary.md),
  [D43](../docs/specs/06-decisions/ux/d43-light-and-dark.md)).
- **Usable by everyone.** Keyboard, screen reader, contrast and focus follow
  [D46](../docs/specs/06-decisions/ux/d46-accessibility-standard.md).
- **In the person's language.** French and English at launch, with a change that needs no reload
  ([D21](../docs/specs/06-decisions/foundations/d21-languages.md)).
- **Errors in plain words.** A refused call shows a title, a reason and a button that fixes it, never a code
  ([D122](../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
- **One door to the back end.** An app reaches the services only through the API client, so rights and company
  context are applied in one place ([REQ-T05-03](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)).
- **Work in the field.** The mobile app is meant to keep working without a network
  ([REQ-T05-07](../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-07-offline-devices-and-sync.md),
  [D38](../docs/specs/06-decisions/ux/d38-offline-field-tasks.md)). It is not built yet.

## ⚙️ How it works

```mermaid
flowchart LR
    subgraph APPS["Apps"]
        BO["backoffice"]
        MO["mobile (empty)"]
        PO["portals (not created)"]
    end
    subgraph PKG["packages/"]
        UI["@simpleerp/ui"]
        TK["@simpleerp/tokens"]
        I18["@simpleerp/i18n"]
        API["@simpleerp/api-client"]
        CFG["@simpleerp/config"]
    end
    PLAT[["platform service, /v1"]]
    BO --> UI & I18 & API & TK
    UI --> TK
    BO -.->|"lint and TypeScript settings"| CFG
    API --> PLAT
```

1. **One workspace.** [`pnpm-workspace.yaml`](../pnpm-workspace.yaml) lists the apps and the packages, and one
   [`pnpm-lock.yaml`](../pnpm-lock.yaml) pins them all. Every package name is in the `@simpleerp` scope, which a test
   of `tests/conventions/` checks.
2. **Packages first.** The tokens are generated into CSS and TypeScript files, the UI library is built on them, and
   the API client is typed from the committed OpenAPI document of the platform service. Each package's own README
   says how.
3. **An app assembles them.** The back office imports the tokens' CSS and the UI's style sheet, installs the i18n
   plugin, and calls the platform through the API client. See [`backoffice/`](backoffice/README.md).
4. **One image per app.** A multi-stage `Dockerfile` in the app's folder builds it with the repository root as
   context, as [`backoffice/Dockerfile`](backoffice/Dockerfile) does.
5. **Tested on the real image.** Playwright tests live in each app's `e2e/` folder and run against the images
   started by [`compose.e2e.yaml`](../compose.e2e.yaml), never a development server
   ([Tests and traceability](../docs/technical/delivery/tests-and-traceability.md#playwright)).

## 🕸️ Code graph

![graphify graph of frontend](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `@simpleerp/i18n`,
`invalid()` and `requireObject()` (the checks of the tokens' source), `loadSource()`, `vue-router` and `pinia`. Its
communities follow the packages: the UI components around `UiModal.vue`, the i18n entry point, the tokens' source
loader, the API client's entry point and the back office's plugins. The [graph report](.graphify/GRAPH_REPORT.md)
lists all of them.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend
```

## 📁 Structure

```text
frontend/
├── backoffice/             # The back-office web app, with its Dockerfile and e2e/ tests
├── devops/                 # The DevOps console of the closed hosted service: intake, lists, agent-team and work screens
├── mobile/                 # The offline-first mobile app: an empty package for now
└── packages/               # The shared packages
    ├── api-client/         # The typed client of the platform API
    ├── config/             # Shared ESLint and TypeScript settings
    ├── i18n/               # Message catalogues, formats and the Vue plugin
    ├── tokens/             # The design tokens
    └── ui/                 # The component library
```

`portals/<portal>/` will join them when the portals are built.

## 🚀 Usage

Run every command from the root of the repository, with pnpm (Node 22):

```bash
pnpm install --frozen-lockfile
pnpm --filter ./frontend/backoffice run dev
pnpm --filter ./frontend/backoffice run lint
pnpm --filter ./frontend/backoffice run typecheck
```

## ✅ Testing

```bash
pnpm --filter ./frontend/backoffice run test
pnpm --filter ./frontend/packages/ui run test
```

Unit tests use Vitest in jsdom. Playwright tests run against the real images
([`compose.e2e.yaml`](../compose.e2e.yaml)).

## 📖 Related documentation

- [D407 Front end](../docs/specs/06-decisions/technical/d407-front-end.md)
- [D438 Repository layout](../docs/specs/06-decisions/technical/d438-repository-layout.md) and
  [the design page](../docs/technical/architecture/repository-layout.md)
- [Front end design](../docs/technical/architecture/frontend.md)
- [Design system](../docs/specs/04-ux/design-system/README.md)

<p align="center"><sub>Part of <a href="../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
