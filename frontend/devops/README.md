<p align="center">
  <h1 align="center">🛠️ DevOps console</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Pinia" src="https://img.shields.io/badge/state-Pinia-FFD859">
  <img alt="nginx" src="https://img.shields.io/badge/serve-nginx-009639?logo=nginx&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: Vitest and Playwright" src="https://img.shields.io/badge/tests-Vitest%20%2B%20Playwright-6E9F18?logo=vitest&logoColor=white">
  <img alt="Licence UNLICENSED" src="https://img.shields.io/badge/licence-UNLICENSED-lightgrey">
</p>

<p align="center">
  <b>frontend/devops</b> is the <b>DevOps console</b>: the web app where a <b>customer</b> reports a <b>bug</b>, asks for
  a <b>feature</b>, and follows the <b>tickets</b> the team opened from them. It is a <b>Vue 3</b> single-page app, built
  by <b>Vite</b> and served by <b>nginx</b> from its own image, which reaches the DevOps service through <b>`/v1`</b>.
</p>

> [!NOTE]
> **Status:** the three intake screens (report a bug, request a feature, follow a ticket) and the three aggregated lists
> (bug or feature requests, user features, user tickets) are built, with their tests, their image and their French and
> English messages. The duplicate and triage screens come with ticket `T1.24`, and the customer screens with ticket
> `T1.35`. This console is the front end of the **closed hosted service**: it is self-contained and meant for the
> private repository (see [Overview](#-overview)).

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

The console is the screen side of the intake flow of the DevOps agents. A customer does not see the rest of SimpleERP's
back office: they see this app, which sends what they report to the DevOps service and shows them the state of what
they sent. The flow itself is [FL-F25-01](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md).

The console is a piece of the **closed hosted service**, not of the open-source edition
([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Its operating side is described in
[DevOps](../../docs/technical/operations/devops.md). It sits in `frontend/devops/` because the repository layout
([D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md), see
[repository layout](../../docs/technical/architecture/repository-layout.md)) gives every front end its own folder and
its own image. It is **self-contained**: it imports nothing from the other apps and holds its own tokens, messages and
components, so that it can live in the private repository on its own.

It delivers these specification pages:

| Delivers | Specification |
| --- | --- |
| Reporting a bug from SimpleERP | [UC-F25-01](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) |
| Requesting a feature from SimpleERP | [UC-F25-02](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) |
| Opening the user feature with its ticket | [UC-F25-03](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) |
| The screens of the intake and of the lists | [S-F25-01](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md), [S-F25-02](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md), [S-F25-03](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md), [S-F25-L01](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md), [S-F25-L02](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md), [S-F25-L03](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md) |
| The response budget of the screens | [D408](../../docs/specs/06-decisions/technical/d408-performance-and-profiles.md) |

## 💼 Business logic

The console enforces no rule of its own: the DevOps service decides what a report becomes. What the console guarantees is
what the customer sees and what leaves their browser. The rules it serves are:

- **The screenshot is masked before it leaves the browser.** A customer can hide the parts of a screen that hold their
  data. The masking runs in the browser, and the image is re-encoded, so no metadata of the original file is sent. A
  company needs this so that a bug report never carries customer data out of the company by accident.
- **Security reports stay private.** A report that describes a vulnerability is not shown as a public request. The
  console sends it on the private path of the service
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)).
- **"Received" in plain words.** After a report is sent, the customer reads what happened in words they know, not in a
  status code or an internal state
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
- **One USER feature, one ticket.** A request of a customer becomes one feature with one ticket, so that the team
  tracks each request once and the customer follows that one item
  ([BR-F25-02](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)).

## ⚙️ How it works

The app is a Vue 3 application that a few modules assemble. A route opens a view, the view calls the intake client,
and the client sends or reads through the DevOps service. The screenshot passes through the masker before it is sent.

```mermaid
flowchart TD
    MAIN["main.ts"] --> APP["createDevopsApp"]
    APP --> I18N["i18n plugin"]
    APP --> ROUTER["router"]
    APP --> PINIA["Pinia"]
    ROUTER --> ROUTES["routes.ts"]
    ROUTES --> LISTS["list views"]
    ROUTES --> INTAKE["intake views"]
    INTAKE --> MASK["ScreenshotMasker and maskScreenshot"]
    INTAKE --> CLIENT["intakeClient"]
    LISTS --> CLIENT
    CLIENT -->|"/v1 through nginx"| SERVICE[["DevOps service"]]
```

1. **The shell and the language.** [`src/main.ts`](src/main.ts) imports the tokens' stylesheet and calls
   [`createDevopsApp()`](src/app/createDevopsApp.ts), which installs Pinia, the router and the i18n plugin, then mounts
   [`App.vue`](src/App.vue). The app shell, [`AppShell.vue`](src/shell/AppShell.vue), reads its items from
   [`navigation/items.ts`](src/navigation/items.ts). The messages are in English and French
   ([`createDevopsI18n.ts`](src/i18n/createDevopsI18n.ts), catalogues under [`src/locales/`](src/locales/)), and the
   fallback is English.
2. **The intake client and its retries.** [`intakeClient.ts`](src/api/intakeClient.ts) is the one place that calls the
   service. It sends each report as JSON, with the screenshot in base64. It retries a call that the gateway refuses with
   a 502, 503 or 504 (`RETRIED_STATUSES`), after a pause of `retryDelayMs`, and turns any other failure into an
   [`IntakeError`](src/api/intakeError.ts) with the service's problem. The shapes of the calls are in
   [`intakeTypes.ts`](src/api/intakeTypes.ts).
3. **The masking.** [`maskScreenshot.ts`](src/screenshot/maskScreenshot.ts) draws the image on a canvas, hands its pixels
   to [`maskPixels.ts`](src/screenshot/maskPixels.ts), which blacks out the chosen areas, and writes a new PNG. The
   re-encoding drops every metadata block of the original file.
4. **The composables.** Three composables hold the state that several views share:
   [`usePagedList.ts`](src/lists/usePagedList.ts) pages a list, [`useLoadProgress.ts`](src/network/useLoadProgress.ts)
   tells a view that a call is still running, and [`useOnline.ts`](src/network/useOnline.ts) tells it that the browser has
   no network, so that [`OfflineBanner.vue`](src/components/OfflineBanner.vue) can show it.
5. **The views.** The intake views ([`ReportBugView.vue`](src/views/intake/ReportBugView.vue),
   [`RequestFeatureView.vue`](src/views/intake/RequestFeatureView.vue), [`UserTicketView.vue`](src/views/intake/UserTicketView.vue))
   use the masker and the form fields of [`FormField.vue`](src/components/FormField.vue). The list views
   ([`BugOrFeatureRequestsView.vue`](src/views/lists/BugOrFeatureRequestsView.vue),
   [`UserFeaturesView.vue`](src/views/lists/UserFeaturesView.vue), [`UserTicketsView.vue`](src/views/lists/UserTicketsView.vue))
   share [`AggregatedList.vue`](src/views/lists/AggregatedList.vue) and [`DataTable.vue`](src/components/DataTable.vue).
   A failed call shows [`ErrorMessage.vue`](src/components/ErrorMessage.vue), and an empty list shows
   [`EmptyState.vue`](src/components/EmptyState.vue).
6. **The routes.** [`routes.ts`](src/router/routes.ts) joins three route sets: the lists
   ([`listRoutes.ts`](src/views/lists/listRoutes.ts), at `/requests`, `/user-features` and `/user-tickets`), the intake
   routes ([`intakeRoutes.ts`](src/views/intake/intakeRoutes.ts)) and the ticket routes
   ([`userTicketRoutes.ts`](src/views/intake/userTicketRoutes.ts)). The views load lazily. `/` goes to `/requests`.
7. **The image and nginx.** The [`Dockerfile`](Dockerfile) builds the app in a Node stage, with the repository root as
   context, then copies the `dist/` folder into an unprivileged nginx image. [`nginx.conf`](nginx.conf) serves the assets
   with a long cache, `index.html` without one, and proxies `/v1/` to the DevOps service at `ERP_DEVOPS_URL`. Any other
   path falls back to `index.html`, so that the routes work on a reload.

## 🕸️ Code graph

![graphify graph of frontend/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and a
dashed edge a link graphify inferred rather than read. The [graph report](.graphify/GRAPH_REPORT.md) lists its
communities and its most connected nodes.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops
```

## 📁 Structure

```text
devops/
├── e2e/                    # Playwright tests of the three intake screens and the three lists
├── src/
│   ├── api/                # The intake client, its types and its error
│   ├── app/                # createDevopsApp, which assembles the app
│   ├── components/         # The shared components: tables, forms, messages, badges, charts
│   ├── i18n/               # The i18n plugin
│   ├── locales/            # The English and French messages
│   ├── lists/              # usePagedList, the paging of a list
│   ├── navigation/         # The items of the shell's navigation
│   ├── network/            # Load progress and the online state
│   ├── router/             # The router and its routes
│   ├── screenshot/         # The masking of a screenshot
│   ├── shell/              # AppShell, the frame of every page
│   ├── styles/             # The tokens' stylesheet
│   └── views/              # The intake and list views, with their routes
├── tests/                  # Vitest unit tests, and the stand-in intake server
├── Dockerfile              # The image: a Node build, then nginx
├── nginx.conf              # Serves the app and proxies /v1/ to the service
├── index.html              # The page that mounts the app
├── package.json            # The package @simpleerp/devops
└── vite.config.ts          # The Vite build and the Vitest settings
```

## 🚀 Usage

Run every command from the root of the repository, with pnpm (Node 22):

```bash
pnpm install --frozen-lockfile
pnpm --filter ./frontend/devops run dev
pnpm --filter ./frontend/devops run lint
pnpm --filter ./frontend/devops run typecheck
pnpm --filter ./frontend/devops run build
```

## 🔧 Configuration

| Setting | Where | Default | What it does |
| --- | --- | --- | --- |
| `ERP_DEVOPS_URL` | The image, read by nginx | `http://devops:8000` | The address of the DevOps service that `/v1/` is proxied to |
| `ERP_DEVOPS_PORT` | `compose.e2e.yaml` | `8081` | The host port the console is published on |
| `ERP_E2E_BASE_URL` | Playwright | `http://localhost:8081` | The address of the console the end-to-end tests open |

## ✅ Testing

Unit tests use Vitest in jsdom: the masking of pixels, the intake client against a stand-in server, the online and load
composables, the paging of lists and the catalogues of messages.

```bash
pnpm --filter ./frontend/devops run test
```

The end-to-end tests are Playwright tests in [`e2e/`](e2e/). They open the three intake screens and the three lists, in
light and dark mode, and check them with axe. They run against the real image started by
[`compose.e2e.yaml`](../../compose.e2e.yaml), never a development server. Point them at the running image with
`ERP_E2E_BASE_URL`:

```bash
ERP_E2E_BASE_URL=http://localhost:8081 pnpm --filter ./frontend/devops exec playwright test
```

## 📖 Related documentation

- [FL-F25-01 Intake](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md) and the
  [DevOps agents feature](../../docs/specs/02-functional/f25-devops-agents/README.md)
- [D388 Hosted edition, open core](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [DevOps design page](../../docs/technical/operations/devops.md)
- [Front end design](../../docs/technical/architecture/frontend.md) and the [front ends folder](../README.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · the closed hosted service's console</sub></p>
