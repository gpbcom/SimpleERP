<p align="center">
  <h1 align="center">🧱 @simpleerp/ui</h1>
</p>

<p align="center">
  <img alt="TypeScript" src="https://img.shields.io/badge/language-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="axe-core" src="https://img.shields.io/badge/a11y-axe--core-6D28D9">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
</p>

<p align="center">
  <b>@simpleerp/ui</b> is the <b>component library</b> of the SimpleERP front ends: the <b>base components</b>, the
  icon and the spinner they are built on, and the <b>error message components</b>. Every colour, space and type style
  comes from the <b>design tokens</b>, so a component never holds a value of its own, and each one is tested in
  <b>light and dark</b> and for <b>accessibility</b>.
</p>

> [!NOTE]
> **Status:** the six base components, the icon and the spinner are built by
> [T0.15](../../../docs/tickets/T0.15/TICKET.md), and the error banner and dialog by
> [T0.23](../../../docs/tickets/T0.23/TICKET.md). The other components of the
> [design system](../../../docs/specs/04-ux/design-system/components/README.md), such as the data table, the tabs and the
> chart, are not built yet and come with the screens that need them.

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
([D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)), in the Vue 3, TypeScript and Vite stack
of [D407](../../../docs/specs/06-decisions/technical/d407-front-end.md). It depends on
[`@simpleerp/tokens`](../tokens/README.md) and `lucide-vue-next`, and Vue is a peer dependency. The
[back office](../../backoffice/package.json) imports it.

| Component | Specification | Use |
| --- | --- | --- |
| [`UiButton`](src/components/UiButton.vue) | [C-01](../../../docs/specs/04-ux/design-system/components/c-01-button.md) | An action, or a link that looks like one |
| [`UiFormField`](src/components/UiFormField.vue) | [C-02](../../../docs/specs/04-ux/design-system/components/c-02-form-field.md) | A labelled input with its help, error, unit and lock |
| [`UiCard`](src/components/UiCard.vue) | [C-04](../../../docs/specs/04-ux/design-system/components/c-04-card.md) | A titled block, a dashboard figure, or a selectable choice |
| [`UiModal`](src/components/UiModal.vue) | [C-05](../../../docs/specs/04-ux/design-system/components/c-05-modal.md) | A dialog that holds the focus until it is closed |
| [`UiToast`](src/components/UiToast.vue) | [C-06](../../../docs/specs/04-ux/design-system/components/c-06-toast.md) | A short message that closes by itself, unless it offers an action |
| [`UiNavItem`](src/components/UiNavItem.vue) | [C-08](../../../docs/specs/04-ux/design-system/components/c-08-navigation.md) | A link of the sidebar, with its current-page state and badge |
| [`UiIcon`](src/components/UiIcon.vue) | [D45](../../../docs/specs/06-decisions/ux/d45-lucide-icons.md) | One Lucide icon, at 16, 20 or 24 px |
| [`UiSpinner`](src/components/UiSpinner.vue) | [C-01](../../../docs/specs/04-ux/design-system/components/c-01-button.md), [C-02](../../../docs/specs/04-ux/design-system/components/c-02-form-field.md) | A turning icon for a busy action or field |
| [`ErrorBanner`](src/errors/ErrorBanner.vue) | [Error messages](../../../docs/specs/04-ux/design-system/patterns/error-messages.md), [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) | An error shown in the page, with its why, an action and its reference |
| [`ErrorDialog`](src/errors/ErrorDialog.vue) | [Error messages](../../../docs/specs/04-ux/design-system/patterns/error-messages.md), [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) | An error in an alert dialog, with its action and a cancel |

## 💼 Business logic

- **One interface, one behaviour.** Buttons, fields, cards and dialogs look and act the same on every screen, so a
  person who learns one screen knows the next ([D407](../../../docs/specs/06-decisions/technical/d407-front-end.md),
  [Components](../../../docs/specs/04-ux/design-system/components/README.md)).
- **Usable by everyone.** Every component is reachable by keyboard with a visible focus, and an automated axe-core check
  runs on each one. The colour of an error always comes with an icon and words
  ([D46](../../../docs/specs/06-decisions/ux/d46-accessibility-standard.md),
  [Accessibility](../../../docs/specs/04-ux/design-system/accessibility.md)).
- **Light and dark.** The components use only the CSS variables of the tokens, so they follow the theme the person chose
  ([D43](../../../docs/specs/06-decisions/ux/d43-light-and-dark.md)).
- **Clear error messages.** An error says in plain words what happened, why, and what to do as a button, with a small
  support reference and no jargon ([D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
  `ErrorBanner` is an alert region, and `ErrorDialog` is an `alertdialog` whose text is linked to it for screen readers.
- **No third party at run time.** The icons are Lucide icons bundled into the build, and nothing is fetched from outside
  ([D45](../../../docs/specs/06-decisions/ux/d45-lucide-icons.md)).

## ⚙️ How it works

```mermaid
flowchart LR
    tokens["@simpleerp/tokens: CSS variables"] --> comp["components/*.vue"]
    lucide["lucide-vue-next"] --> icon["UiIcon"]
    icon --> comp
    comp --> modal["UiModal"]
    comp --> button["UiButton"]
    modal --> dialog["ErrorDialog"]
    button --> banner["ErrorBanner"]
    button --> dialog
    index["src/index.ts"] --> build["vite build: dist/ui.js and ui.css"]
    comp --> index
    banner --> index
    dialog --> index
    build --> app["Front end"]
```

1. **Read the tokens.** Each component styles itself with `var(--color-*)`, `var(--space-*)`, `var(--radius-*)` and
   `var(--font-*)`, never a literal value. A front end imports the tokens stylesheet once, and a test of
   [`tokens-only.spec.ts`](tests/styles/tokens-only.spec.ts) fails on a literal colour or space in a base component.
2. **Compose from the basics.** [`UiIcon`](src/components/UiIcon.vue) wraps a Lucide component, and
   [`UiButton`](src/components/UiButton.vue) and [`UiFormField`](src/components/UiFormField.vue) use it with
   [`UiSpinner`](src/components/UiSpinner.vue) for a busy state.
3. **Build the error components on them.** [`ErrorBanner`](src/errors/ErrorBanner.vue) takes `title`, `why`, an optional
   action, a `reference` and a `referenceLabel`. [`ErrorDialog`](src/errors/ErrorDialog.vue) puts the same texts in an
   error-variant [`UiModal`](src/components/UiModal.vue) and points the panel's `aria-describedby` at the why. Their texts
   are given as props, so the components know no language. The code, the title keys and the languages come from
   [`@simpleerp/i18n`](../i18n/README.md).
4. **Export.** [`src/index.ts`](src/index.ts) exports every component by name, and the types `ErrorBannerProps` and
   `ErrorDialogProps`.
5. **Build.** [`vite.config.ts`](vite.config.ts) builds a library to `dist/ui.js` and `dist/ui.css`, with `vue`,
   `lucide-vue-next` and `@simpleerp/tokens` left external. The `development` export condition points at the source, so a
   dev server needs no build.

## 🕸️ Code graph

![graphify graph of frontend/packages/ui](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the dependencies
`lucide-vue-next` and `vue`, which the components share, then the `scripts` of `package.json` and
`@vitejs/plugin-vue`. The main communities are the components `UiButton.vue`, `UiModal.vue`, `UiCard.vue`,
`UiFormField.vue` and `UiToast.vue`. The [graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/ui
```

## 📁 Structure

```text
frontend/packages/ui/
├── package.json              # @simpleerp/ui, exports and scripts
├── vite.config.ts            # The library build: dist/ui.js and dist/ui.css
├── tsconfig.json             # Extends the strict settings of @simpleerp/config
├── eslint.config.js          # Extends the shared ESLint settings
├── vitest.config.ts          # The Vitest suite, in jsdom
├── src/
│   ├── index.ts              # The public exports
│   ├── env.d.ts              # Types of .vue files
│   ├── components/           # The base components, the icon and the spinner
│   └── errors/               # ErrorBanner and ErrorDialog
└── tests/
    ├── components/           # One spec per base component, in both themes
    ├── errors/               # The specs of the error components
    ├── styles/               # Tokens only, and a visible focus
    ├── build/                # No third party in the build
    └── helpers/              # Themes, rendering and the axe check
```

## 🚀 Usage

```ts
import "@simpleerp/ui/style.css";
import { UiButton, UiFormField } from "@simpleerp/ui";
```

The components use the tokens' CSS variables, so the front end must also import the tokens stylesheet once, at its entry
point, as the [tokens package](../tokens/README.md) describes. A `data-theme` attribute on the root element chooses
light or dark, and the device setting applies without it.

An error component takes its texts as props:

```vue
<ErrorBanner title="..." why="..." reference-label="ref." reference="RIGHTS-DENIED-02" />
```

Props are read from the `.vue` files, where each has a description. A prop without a default is required.

| Component | Main props | Events |
| --- | --- | --- |
| `UiButton` | `label`, `variant`, `icon`, `iconOnly`, `type`, `href`, `loading`, `disabled`, `disabledReason`, `block` | `click` |
| `UiFormField` | `label`, `modelValue`, `type`, `required`, `disabled`, `readonly`, `locked`, `loading`, `help`, `error`, `unit` | `update:modelValue`, `blur` |
| `UiCard` | `title`, `headingLevel`, `href`, `selectable`, `selected`, `figure`, `change`, `loading` | `update:selected` |
| `UiModal` | `open`, `title`, `variant`, `closeLabel` | `close` |
| `UiToast` | `message`, `kind`, `actionLabel`, `closeLabel`, `durationMs` | `action`, `close` |
| `UiNavItem` | `href`, `label`, `icon`, `current`, `badge`, `collapsed` | none |
| `UiIcon`, `UiSpinner` | `icon`, `size`, `label` | none |
| `ErrorBanner` | `title`, `why`, `actionLabel`, `reference`, `referenceLabel`, `dismissLabel` | `action`, `dismiss` |
| `ErrorDialog` | `open`, `title`, `why`, `actionLabel`, `cancelLabel`, `reference`, `referenceLabel` | `action`, `cancel` |

## ✅ Testing

```bash
pnpm --filter ./frontend/packages/ui run lint
pnpm --filter ./frontend/packages/ui run typecheck
pnpm --filter ./frontend/packages/ui run test
pnpm --filter ./frontend/packages/ui run build
```

`typecheck` and `test` build the tokens first. The suites run in jsdom, in both themes.

**Colour contrast is not tested here.** jsdom cannot compute colours, so the axe runs of the component tests disable the
`color-contrast` rule. Contrast is checked by the contrast test of the [tokens package](../tokens/README.md), and by the
Playwright axe runs of the screens ([Accessibility](../../../docs/specs/04-ux/design-system/accessibility.md)).

## 📖 Related documentation

- [Components](../../../docs/specs/04-ux/design-system/components/README.md), [Tokens](../../../docs/specs/04-ux/design-system/tokens.md), [Accessibility](../../../docs/specs/04-ux/design-system/accessibility.md), [Error messages](../../../docs/specs/04-ux/design-system/patterns/error-messages.md)
- [D43](../../../docs/specs/06-decisions/ux/d43-light-and-dark.md), [D45](../../../docs/specs/06-decisions/ux/d45-lucide-icons.md), [D46](../../../docs/specs/06-decisions/ux/d46-accessibility-standard.md), [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md)
- [D407 Front end](../../../docs/specs/06-decisions/technical/d407-front-end.md), [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), [Front end](../../../docs/technical/architecture/frontend.md)
- [T0.15 Base UI components](../../../docs/tickets/T0.15/TICKET.md) and [T0.23 Error messages on screen](../../../docs/tickets/T0.23/TICKET.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
