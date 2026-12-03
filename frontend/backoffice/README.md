<p align="center">
  <h1 align="center">🗂️ Back office</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Pinia" src="https://img.shields.io/badge/state-Pinia-FFD859">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Unit tests: Vitest" src="https://img.shields.io/badge/unit-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="End-to-end: Playwright" src="https://img.shields.io/badge/e2e-Playwright-2EAD33?logo=playwright&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>Back office</b> is the <b>web app</b> the people of a company work in all day. It is a <b>Vue 3</b> single-page
  app with an <b>app shell</b> (sidebar, top bar, phone tab bar), <b>light and dark themes</b>, <b>French and
  English</b>, and <b>error messages in plain words</b>, served from its own nginx image.
</p>

> [!NOTE]
> **Status:** the shell (`T0.17`), the typed platform client (`T0.20`), the Playwright scaffold (`T0.22`) and the error
> messages (`T0.23`) are built, and the image exists. The two routes, Home and Tasks, show a placeholder. The business
> screens come with their features from phase P2 on, and the assistant panel with F3 in phase P3.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Configuration](#-configuration)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The back office is `frontend/backoffice/` in the layout of
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md), on the stack of
[D407](../../docs/specs/06-decisions/technical/d407-front-end.md): Vue 3, TypeScript, Vite, Pinia and vue-router. It
imports four of the [shared packages](../packages/README.md): the tokens, the UI components, the i18n package and the
API client. It calls only the `platform` service, through the same origin.

| Delivers | Specification |
| --- | --- |
| The app shell: sidebar, top bar, tab bar, skip link | [D47](../../docs/specs/06-decisions/ux/d47-app-shell.md), [C-08 Navigation](../../docs/specs/04-ux/design-system/components/c-08-navigation.md) |
| Light, dark and the device's choice | [D43](../../docs/specs/06-decisions/ux/d43-light-and-dark.md) |
| French and English | [D21](../../docs/specs/06-decisions/foundations/d21-languages.md) |
| Accessibility and responsive layout | [D46](../../docs/specs/06-decisions/ux/d46-accessibility-standard.md), [Responsive](../../docs/specs/04-ux/design-system/responsive.md) |
| Error messages on screen | [D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md), [REQ-T05-03](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| One image per front end | [D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) |

No screen page `S-Fnn-mm` is built yet. The shell is specified by D47 and C-08, and the phase page says the shell has
no business screen ([P0](../../docs/specs/00-vision/roadmap/phases/01-p0-foundations.md)). The assistant panel
([D49](../../docs/specs/06-decisions/ux/d49-assistant-side-panel.md)) is not built.

## 💼 Business logic

What a person can do today, and why it matters:

- **Move around.** A sidebar lists Home, Tasks and Assistant, and a bottom tab bar replaces it below 768 px, with a
  Me tab ([D47](../../docs/specs/06-decisions/ux/d47-app-shell.md)). The current page carries `aria-current="page"`.
  Assistant and Me are shown disabled, because their screens do not exist yet.
- **Work the way they see best.** The theme follows the device, and a manual choice of light or dark is kept for the
  next visit. A person who works at night, or who needs contrast, is not forced into one theme
  ([D43](../../docs/specs/06-decisions/ux/d43-light-and-dark.md)).
- **Work in their language.** French or English, taken from the browser, changed without a reload
  ([D21](../../docs/specs/06-decisions/foundations/d21-languages.md)).
- **Use the keyboard or a screen reader.** A skip link leads to the content, and the shell follows
  [D46](../../docs/specs/06-decisions/ux/d46-accessibility-standard.md).
- **Understand a refusal.** When the platform refuses a call, the person reads a title, a reason and a button that
  fixes it, with a small support reference. A faulty field is marked, and the message is linked to it
  ([D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).

The top bar's search, assistant, notifications, site switcher and user menu are placeholders, marked
`aria-disabled="true"`. Only the search field and the theme switch are live.

## ⚙️ How it works

```mermaid
flowchart LR
    MAIN["main.ts"] --> APP["createBackofficeApp"]
    APP --> PLUG["createBackofficePlugins"]
    PLUG --> ROUTER["router"]
    PLUG --> PINIA["Pinia stores: layout, theme, errors"]
    PLUG --> I18N["i18n plugin"]
    APP --> SHELL["AppShell: sidebar, top bar, tab bar"]
    SHELL --> VIEW["PlaceholderView"]
    MAIN --> CHECK["checkPlatform"]
    CHECK --> CALL["callPlatform"]
    CALL --> CLIENT["@simpleerp/api-client"]
    CLIENT -->|"GET /v1/health"| NGINX["nginx proxy /v1/"]
    NGINX --> PLAT[["platform service"]]
    CALL -->|"on error"| REF["toRefusal"]
    REF --> STORE["error store"]
    STORE --> OUTLET["ErrorOutlet"]
```

1. **Start.** [`src/main.ts`](src/main.ts) imports the tokens' CSS, the UI style sheet and
   [`styles/base.css`](src/styles/base.css), builds the app, and mounts it once the router is ready.
2. **Assemble.** [`createBackofficeApp.ts`](src/app/createBackofficeApp.ts) creates the Vue app and installs the plugins
   built by [`createBackofficePlugins.ts`](src/app/createBackofficePlugins.ts): the router, Pinia, and i18n in the
   language chosen by [`resolveInitialLocale.ts`](src/i18n/resolveInitialLocale.ts) from `navigator.languages`.
   [`createBackofficeI18n.ts`](src/i18n/createBackofficeI18n.ts) loads the catalogues of [`src/locales/shared/`](src/locales/shared/en.json).
3. **Route.** [`routes.ts`](src/router/routes.ts) declares Home and Tasks, both on
   [`PlaceholderView.vue`](src/views/placeholder/PlaceholderView.vue), each with a `titleKey`, and sends any other path home.
   [`createBackofficeRouter.ts`](src/router/createBackofficeRouter.ts) uses the browser history.
4. **Frame.** [`AppShell.vue`](src/shell/AppShell.vue) lays out [`AppSidebar.vue`](src/shell/AppSidebar.vue),
   [`TopBar.vue`](src/shell/TopBar.vue), [`BottomTabBar.vue`](src/shell/BottomTabBar.vue) and
   [`SkipLink.vue`](src/shell/SkipLink.vue). Both bars read one list, [`navigation/items.ts`](src/navigation/items.ts),
   where each item says in which bar it shows.
5. **Layout state.** [`stores/layout/layout.ts`](src/stores/layout/layout.ts) follows two media queries (phone under 768 px, desktop
   from 1200 px). The sidebar is collapsed by default on a tablet, and a person's choice wins.
6. **Theme.** [`stores/theme/theme.ts`](src/stores/theme/theme.ts) keeps the preference (`system`, `light` or `dark`) in
   `localStorage` under `simpleerp.theme`, follows `prefers-color-scheme`, and writes `data-theme` on `<html>`, which
   the tokens read. [`ThemeSwitch.vue`](src/shell/ThemeSwitch.vue) toggles it.
7. **Call the platform.** [`api/platform/platformClient.ts`](src/api/platform/platformClient.ts) builds the one typed client on the
   page's own origin. `callPlatform` runs a call and, on failure, puts a refusal in the error store and rethrows.
   [`api/platform/checkPlatform.ts`](src/api/platform/checkPlatform.ts) calls `GET /v1/health` once at start.
8. **Explain the refusal.** [`errors/toRefusal.ts`](src/errors/toRefusal.ts) maps an `ApiProblemError` to message keys
   with `resolveErrorCode` of the i18n package. It never copies the body or a stack trace. A refusal with a `field`
   becomes a field error ([`useFieldErrors.ts`](src/errors/useFieldErrors.ts)).
9. **Show it.** [`stores/errors/errors.ts`](src/stores/errors/errors.ts) holds the refusals as a dialog, a banner or field errors,
   with an optional retry action. [`ErrorOutlet.vue`](src/errors/ErrorOutlet.vue) renders them translated.
10. **Serve.** The [`Dockerfile`](Dockerfile) builds the tokens, the UI and the app, and copies the result into an
    unprivileged nginx. [`nginx.conf`](nginx.conf) serves the app on port 8080 with a fallback to `index.html`, and
    proxies `/v1/` to `ERP_PLATFORM_URL`.

## 🕸️ Code graph

![graphify graph of backoffice](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `vue`,
`@simpleerp/i18n`, `vue-router`, `pinia`, `createBackofficePlugins()` and `useErrorStore`. Its communities are
the package manifest, the Vue and shell components, the plugin assembly, the platform client and the error outlet.
The [graph report](.graphify/GRAPH_REPORT.md) lists all of them.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/backoffice
```

## 📁 Structure

```text
backoffice/
├── Dockerfile              # Multi-stage image: Vite build, then unprivileged nginx
├── nginx.conf              # Static files, fallback to index.html, /v1/ proxied to the platform
├── package.json            # @simpleerp/backoffice and its scripts
├── vite.config.ts          # Vite and Vitest (jsdom) configuration
├── index.html              # The page that hosts the app
├── e2e/                    # Playwright tests: shell, preferences, errors, accessibility, scaffold
├── tests/                  # Vitest unit tests, mirroring src/
└── src/
    ├── main.ts             # Entry point
    ├── App.vue             # Root component
    ├── app/                # Creation of the app and its plugins
    ├── api/                # The platform client and the health check, in platform/
    ├── errors/             # Refusals, their mapping, the outlet and field errors
    ├── i18n/               # The i18n setup and the choice of the initial locale
    ├── locales/            # French and English message catalogues
    ├── navigation/         # The navigation items of the sidebar and the tab bar
    ├── router/             # Routes and router
    ├── shell/              # Shell components
    ├── stores/             # Pinia stores: layout, theme, errors, one folder each
    ├── styles/             # The base stylesheet
    └── views/              # Page views: placeholder/, the view of the two routes
```

## 🚀 Usage

Run the commands from the root of the repository, with pnpm (Node 22):

```bash
pnpm --filter ./frontend/backoffice run dev
pnpm --filter ./frontend/backoffice run build
pnpm --filter ./frontend/backoffice run lint
pnpm --filter ./frontend/backoffice run typecheck
pnpm --filter ./frontend/backoffice run test
```

- `dev` starts the Vite development server. It is for building the app, not for its tests.
- `build` type-checks the project and builds it for production.
- `lint` runs ESLint, `typecheck` runs `vue-tsc` on the app and on `e2e/`, and `test` runs Vitest once.

The image is built with the repository root as context:

```bash
docker build -f frontend/backoffice/Dockerfile .
```

## 🔧 Configuration

| Name | Where | Default | Does |
| --- | --- | --- | --- |
| `ERP_PLATFORM_URL` | Image environment | `http://platform:8000` | Where nginx proxies `/v1/` |
| `ERP_E2E_BASE_URL` | Playwright | `http://localhost:8080` | The address of the image under test |
| `simpleerp.theme` | Browser `localStorage` | Not set (follows the device) | The person's theme choice |

## ✅ Testing

Unit tests use Vitest in jsdom, in [`tests/`](tests/setup.ts). The Playwright tests of [`e2e/`](e2e/playwright.config.ts)
run against the real images started by [`compose.e2e.yaml`](../../compose.e2e.yaml), never a development server. Their
four projects (light and dark, English and French), the `@smoke` tag, the accessibility check and the reports are
described in the [Playwright section](../../docs/technical/delivery/tests-and-traceability.md#playwright) of the tests
and traceability page.

```bash
pnpm --filter ./frontend/backoffice run test
```

## 📖 Related documentation

- [D407 Front end](../../docs/specs/06-decisions/technical/d407-front-end.md) and
  [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md)
- [Repository layout](../../docs/technical/architecture/repository-layout.md) and
  [Front end design](../../docs/technical/architecture/frontend.md)
- [D47 App shell](../../docs/specs/06-decisions/ux/d47-app-shell.md) and
  [C-08 Navigation](../../docs/specs/04-ux/design-system/components/c-08-navigation.md)
- [The shared packages](../packages/README.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
