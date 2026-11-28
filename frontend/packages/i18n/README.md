<p align="center">
  <h1 align="center">🌍 @simpleerp/i18n</h1>
</p>

<p align="center">
  <img alt="TypeScript" src="https://img.shields.io/badge/language-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>@simpleerp/i18n</b> is the <b>internationalisation package</b> of the SimpleERP front ends. It holds the
  <b>message catalogues</b> of each language, the <b>formatting of dates, numbers and money</b> per locale, the
  <b>error message catalogue</b>, and the Vue plugin that applies the user's language <b>without a reload</b>.
</p>

> [!NOTE]
> **Status:** the translator, the formatters and the missing-key check are built by
> [T0.16](../../../docs/tickets/T0.16/TICKET.md), and the error catalogue by
> [T0.23](../../../docs/tickets/T0.23/TICKET.md). French and English are the two languages at launch. The review
> workflow of the translations (a machine draft, then a human review) comes in phase P2.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Adding a key or a language](#-adding-a-key-or-a-language)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The package is one of the shared TypeScript packages of `frontend/packages/`
([D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)), in the Vue 3 stack of
[D407](../../../docs/specs/06-decisions/technical/d407-front-end.md) and the
[front-end architecture](../../../docs/technical/architecture/frontend.md). Vue is a peer dependency. The
[back office](../../backoffice/package.json) imports it today, and the portals and the mobile app will.

| Delivers | Specification |
| --- | --- |
| French and English catalogues, every text of a screen in a file | [D21](../../../docs/specs/06-decisions/foundations/d21-languages.md), [Localisation](../../../docs/specs/05-non-functional/localisation.md) |
| Dates, numbers and money formatted per locale, money exact | [REQ-T10-03](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md) |
| A check that fails on a key missing from a language | [REQ-T10-01](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-01-translation-catalogues.md) |
| The titles, whys and actions of the error codes, in both languages | [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) |

## 💼 Business logic

- **People work in their own language.** French and English are complete at launch, and every text of a screen lives in
  a catalogue, so nothing is hard-coded in one language ([D21](../../../docs/specs/06-decisions/foundations/d21-languages.md)).
  A community member or a plugin can add a language by adding a file
  ([Localisation](../../../docs/specs/05-non-functional/localisation.md)).
- **A language switch takes effect at once.** The screens that show text change language without a reload, so no work in
  progress is lost.
- **No half-translated screen.** A key present in one language and absent from another fails the test suite, so a key added
  in English only cannot reach CI
  ([REQ-T10-01](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-01-translation-catalogues.md)).
- **Money is never rounded by accident.** An amount stays an exact decimal string from end to end, with its currency, so a
  formatted sum keeps every digit it was given
  ([REQ-T10-03](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)).
- **Errors speak plainly.** Each error code has a short title, a sentence saying why and an action, in the user's
  language, and a small support reference ([D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
  An unknown code falls back to a generic message and never shows a raw code.

## ⚙️ How it works

```mermaid
flowchart LR
    json["catalogs/en.json, fr.json"] --> cat["catalogs"]
    cat --> create["createI18n"]
    errjson["catalogues/en, fr errors.json"] --> errcat["errorCatalogs"]
    errcat --> create
    create -->|"app.use"| app["Vue app"]
    app --> use["useI18n: t, locale, setLocale"]
    code["problem+json code"] --> resolve["resolveErrorCode"]
    resolve -->|"keys"| use
    cat --> check["findMissingKeys"]
    check --> ci["tests and CI"]
```

1. **Load the catalogues.** [`catalogs.ts`](src/catalogs/catalogs.ts) reads every `*.json` file of its folder at build
   time and keys it by the file name, so `fr.json` gives `fr`. `availableLanguages()` lists the codes, sorted.
2. **Create the translator.** [`createI18n`](src/translate/createI18n.ts) takes a locale and the catalogues, checks that
   one matches the language of the BCP 47 tag, and throws a `RangeError` when none does. The active locale is a
   reactive reference.
3. **Translate.** `t(key, params)` follows the dotted key through the catalogue, then fills the `{name}` placeholders.
   A missing key returns the key itself, so a gap is visible and never blank.
4. **Install and read.** `app.use(createI18n(...))` provides the translator under `I18N_KEY`.
   [`useI18n`](src/translate/useI18n.ts) injects it into a component. `setLocale` changes the reactive locale, and the
   components that call `t` render again.
5. **Format.** [`formatMoney`](src/format/formatMoney.ts) validates the decimal string and the ISO 4217 code, then lets
   `Intl.NumberFormat` print the string as it is, padding to the currency's minor digits and never rounding.
   [`formatNumber`](src/format/formatNumber.ts) and [`formatDate`](src/format/formatDate.ts) format for the locale the
   caller passes.
6. **Check the catalogues.** [`findMissingKeys`](src/check/findMissingKeys.ts) flattens each catalogue to dotted leaf
   paths, takes the union as the expected set, and reports every language that lacks a path or holds a blank string.
   [`catalogsComplete.test.ts`](tests/catalogs/catalogsComplete.test.ts) runs it on the real catalogues.
7. **Explain an error.** [`resolveErrorCode`](src/errors/errorCatalog.ts) maps a support code, such as
   `RIGHTS-DENIED-02`, to the keys of its title, why and action in
   [`errors.json`](src/catalogues/en/errors.json), and to a fallback entry for a code it does not know. The texts are in
   `errorCatalogs`, which an app turns into its own translator. The back office does it in
   [`ErrorOutlet.vue`](../../backoffice/src/errors/ErrorOutlet.vue) and shows the result with the
   components of [`@simpleerp/ui`](../ui/README.md).

## 🕸️ Code graph

![graphify graph of frontend/packages/i18n](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the types `I18n`, `Catalogs`
and `Catalog`, the dependency `vue` and the functions `flatten()` and `findMissingKeys()`. The main communities are
`createI18n.ts`, `errorCatalog.ts`, `catalogs.ts`, `index.ts` and `findMissingKeys.ts`. The
[graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/i18n
```

## 📁 Structure

```text
frontend/packages/i18n/
├── package.json              # @simpleerp/i18n, Vue as a peer dependency
├── tsconfig.json             # Extends the strict settings of @simpleerp/config
├── eslint.config.js          # Extends the shared ESLint settings
├── vitest.config.ts          # The Vitest suite, in jsdom
├── src/
│   ├── index.ts              # The public API
│   ├── types.ts              # Catalog, Catalogs, MissingKey, TranslateParams and I18n
│   ├── catalogs/             # One <code>.json per language, and the loader
│   ├── catalogues/           # The error texts, en/errors.json and fr/errors.json
│   ├── errors/               # The error catalogue and resolveErrorCode
│   ├── translate/            # createI18n and useI18n
│   ├── format/               # formatMoney, formatNumber and formatDate
│   └── check/                # findMissingKeys
└── tests/                    # Mirrors src/, including the missing-key check
```

## 🚀 Usage

An app installs the translator once, with the user's locale and the catalogues:

```ts
import { catalogs, createI18n } from "@simpleerp/i18n";

app.use(createI18n({ locale: "fr-FR", catalogs }));
```

A component reads it with `useI18n()`, which gives:

- `t`, the translation of a dotted key, with its placeholders filled from the parameters
- `locale`, the active language, reactive
- `setLocale`, which switches the language for the whole app

The formatting functions take the locale as their last argument, so the caller chooses it:

```ts
formatMoney("-12.50", "EUR", "fr-FR"); // the amount is an exact decimal string
```

## 🔧 Adding a key or a language

- **A key.** Add it to every `src/catalogs/<language>.json`, with its text in each language. The test suite compares the
  catalogues and fails when one lacks it.
- **A language.** Create `src/catalogs/<code>.json` with every key of the other catalogues. The package finds the file and
  lists the language in `availableLanguages`, with no code change.

## ✅ Testing

```bash
pnpm --filter ./frontend/packages/i18n run lint
pnpm --filter ./frontend/packages/i18n run typecheck
pnpm --filter ./frontend/packages/i18n run test
```

## 📖 Related documentation

- [D21 Languages](../../../docs/specs/06-decisions/foundations/d21-languages.md) and [Localisation](../../../docs/specs/05-non-functional/localisation.md)
- [REQ-T10-01 Translation catalogues reviewed](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-01-translation-catalogues.md)
- [REQ-T10-03 Money as exact decimals](../../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)
- [D122 Error message standard](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) and [Error messages pattern](../../../docs/specs/04-ux/design-system/patterns/error-messages.md)
- [D407 Front end](../../../docs/specs/06-decisions/technical/d407-front-end.md), [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md), [Front end](../../../docs/technical/architecture/frontend.md)
- [T0.16](../../../docs/tickets/T0.16/TICKET.md) and [T0.23](../../../docs/tickets/T0.23/TICKET.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
