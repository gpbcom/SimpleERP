<p align="center">
  <h1 align="center">🔌 @simpleerp/api-client</h1>
</p>

<p align="center">
  <img alt="TypeScript" src="https://img.shields.io/badge/language-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="openapi-fetch" src="https://img.shields.io/badge/client-openapi--fetch-6BA539?logo=openapiinitiative&logoColor=white">
  <img alt="Vitest" src="https://img.shields.io/badge/tests-Vitest-6E9F18?logo=vitest&logoColor=white">
  <img alt="pnpm" src="https://img.shields.io/badge/packaging-pnpm-F69220?logo=pnpm&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>@simpleerp/api-client</b> is the <b>typed client</b> that the SimpleERP front ends use to call the
  <b>platform API</b>. Its types are <b>generated from the committed OpenAPI document</b>, and every refused call
  rejects with a <b>typed error that carries the support code</b> of the refusal, so a screen can show a clear message
  and never a raw failure.
</p>

> [!NOTE]
> **Status:** built by [T0.20](../../../docs/tickets/T0.20/TICKET.md). The client covers the paths of the `platform`
> service that exist today, and the back office already uses it to show refused calls
> ([T0.23](../../../docs/tickets/T0.23/TICKET.md)). The paths of the other services are added as their OpenAPI
> documents are committed, phase by phase.

## 📑 Table of contents

- [🔭 Overview](#-overview)
- [💼 Business logic](#-business-logic)
- [⚙️ How it works](#️-how-it-works)
- [🕸️ Code graph](#️-code-graph)
- [📁 Structure](#-structure)
- [🚀 Usage](#-usage)
- [🔧 Generating the client](#-generating-the-client)
- [✅ Testing](#-testing)
- [📖 Related documentation](#-related-documentation)

## 🔭 Overview

The package is one of the shared TypeScript packages of `frontend/packages/`
([D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md)). It is built on
[`openapi-fetch`](https://openapi-ts.dev/openapi-fetch/) and on `openapi-typescript`, in the Vue 3 and TypeScript stack
of [D407](../../../docs/specs/06-decisions/technical/d407-front-end.md). The back office
([`frontend/backoffice`](../../backoffice/package.json)) imports it, and so will the portals and the mobile app.

It exports `createApiClient`, the types `ApiClientOptions`, `PlatformClient` and `PlatformPaths`, the two error classes
`ApiProblemError` and `ApiUnexpectedResponseError`, and the mapping `toApiError` with `PROBLEM_CODE_MEMBER`.

| Delivers | Specification |
| --- | --- |
| A client generated from the OpenAPI document of the service | [D406](../../../docs/specs/06-decisions/technical/d406-back-end.md), [REQ-T05-01](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md) |
| Refused calls as typed errors with the D122 code | [REQ-T05-03](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md), [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) |
| A stale client fails the build | [REQ-T05-05](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md) |

## 💼 Business logic

- **The front end follows the API contract.** The client is not written by hand. A field the API removes or renames
  makes the generated types change, and the front end that used it fails to compile instead of failing in front of a
  user ([D406](../../../docs/specs/06-decisions/technical/d406-back-end.md),
  [REQ-T05-05](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)).
- **A refusal becomes a clear message.** Every error of the API is a problem+json answer with a support code such as
  `RIGHTS-DENIED-02`. The client turns it into an error that holds the code, so the screen can look up its title, its
  why and its action in the user's language ([D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md)).
- **No secret reaches a screen.** Only the code and the HTTP status are copied. The rest of the problem body is dropped
  on purpose, so that no internal detail of a refusal appears in a front end's logs or on its screens
  ([REQ-T05-03](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md)).
- **An answer that does not fit is still safe.** A non-2xx answer that is not problem+json, or that has no usable code,
  becomes an `ApiUnexpectedResponseError` with its status. The screen then shows the generic message.

## ⚙️ How it works

```mermaid
flowchart LR
    spec["platform/openapi.json"] -->|"pnpm run generate"| types["src/generated/platform.ts"]
    types --> client["createApiClient"]
    screen["Front end"] --> client
    client -->|"HTTP /v1"| api["platform API"]
    api -->|"non-2xx answer"| mw["rejectNonSuccess"]
    mw --> map["toApiError"]
    map --> problem["ApiProblemError: code and status"]
    map --> other["ApiUnexpectedResponseError: status"]
```

1. **Generate the types.** [`scripts/generate.mjs`](scripts/generate.mjs) reads
   [`openapi.json`](../../../backend/platform/openapi.json) of the `platform` service, runs `openapi-typescript`
   and writes [`src/generated/platform.ts`](src/generated/platform.ts) with a "do not edit" header. Its `--check` mode
   compares instead of writing.
2. **Build the client.** [`createApiClient`](src/client/create-api-client.ts) takes `baseUrl`, optional `headers` and an
   optional `fetch`, builds an `openapi-fetch` client on the generated paths and adds one middleware to it. The paths
   carry the `/v1` prefix, so `baseUrl` is the root of the API.
3. **Intercept every answer.** The middleware `rejectNonSuccess` in the same file lets a 2xx answer through. For any
   other status it reads the body, only when the content type is `application/problem+json`, and throws.
4. **Map the answer.** [`toApiError`](src/problem/to-api-error.ts) returns an
   [`ApiProblemError`](src/problem/api-problem-error.ts) when the media type is problem+json and the body has a
   non-empty string `code`. In every other case it returns an
   [`ApiUnexpectedResponseError`](src/problem/api-unexpected-response-error.ts). Both carry the status.
5. **Show it.** The caller catches the error. In the back office,
   [`toRefusal.ts`](../../backoffice/src/errors/toRefusal.ts) turns the code into a message with the catalogue of
   [`@simpleerp/i18n`](../i18n/README.md) and the components of [`@simpleerp/ui`](../ui/README.md).

| Error | When | Fields |
| --- | --- | --- |
| `ApiProblemError` | The answer is `application/problem+json` and carries a `code` member | `code`, the D122 support code. `status`, the HTTP status |
| `ApiUnexpectedResponseError` | Any other non-2xx answer, or a problem body without a usable `code` | `status`, the HTTP status |

## 🕸️ Code graph

![graphify graph of frontend/packages/api-client](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `ApiProblemError`,
`ApiUnexpectedResponseError` and `toApiError()`, which form the error community of `index.ts`, then the `scripts` of
`package.json` and the generator `generate.mjs`. The [graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/packages/api-client
```

## 📁 Structure

```text
frontend/packages/api-client/
├── package.json              # @simpleerp/api-client, scripts generate and check:generated
├── tsconfig.json             # Extends the strict settings of @simpleerp/config
├── eslint.config.js          # Extends the shared ESLint settings
├── vitest.config.ts          # The Vitest suite
├── scripts/
│   └── generate.mjs          # The generator, with its --check mode
├── src/
│   ├── index.ts              # The public exports
│   ├── client/               # createApiClient and its options
│   ├── problem/              # The two error classes and toApiError
│   └── generated/            # The generated path types, never edited by hand
└── tests/                    # Client, error mapping, generator check and fixtures
```

## 🚀 Usage

```ts
import { createApiClient } from '@simpleerp/api-client'

const client = createApiClient({ baseUrl: 'http://localhost:8000' })

const { data } = await client.GET('/v1/health')
```

`baseUrl` is required. `headers` are sent with every call, such as the company or the authorisation. `fetch` is the
global `fetch` by default.

## 🔧 Generating the client

`src/generated/` is generated and is never edited by hand. After the API of `platform` changes, export its OpenAPI
document to [`backend/platform/openapi.json`](../../../backend/platform/openapi.json) (see
[API](../../../docs/technical/interfaces/api.md#http)), then run:

```bash
pnpm --filter ./frontend/packages/api-client run generate
pnpm --filter ./frontend/packages/api-client run check:generated
```

Both scripts pass `--input ../../../backend/platform/openapi.json`, so the generator reads the document of the
`platform` service from its folder under `backend/`, and writes `src/generated/platform.ts`.

| Script | Does |
| --- | --- |
| `lint` | Lints the package with ESLint |
| `typecheck` | Type-checks the package with `tsc --noEmit` |
| `test` | Runs the Vitest suite |
| `generate` | Reads `backend/platform/openapi.json` and writes `src/generated/platform.ts` |
| `check:generated` | Reads `backend/platform/openapi.json` and fails when `src/generated/platform.ts` differs from what `generate` would write |

## ✅ Testing

```bash
pnpm --filter ./frontend/packages/api-client run test
```

The suite includes [`check-generated.test.ts`](tests/generate/check-generated.test.ts), so it fails when the committed
client is stale, and [`renamed-field.test.ts`](tests/generate/renamed-field.test.ts), which shows a renamed field
changing the generated types. A local server of [`problem-server.ts`](tests/helpers/problem-server.ts) answers the
client tests with real problem+json responses. CI runs the suite with the other front-end tests.

## 📖 Related documentation

- [D406 Back end](../../../docs/specs/06-decisions/technical/d406-back-end.md), [D407 Front end](../../../docs/specs/06-decisions/technical/d407-front-end.md), [D122 Error message standard](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md)
- [REQ-T05-01](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-01-rest-openapi.md), [REQ-T05-03](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md), [REQ-T05-05](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-05-contract-tests.md)
- [Back end](../../../docs/technical/architecture/backend.md), [Front end](../../../docs/technical/architecture/frontend.md), [API](../../../docs/technical/interfaces/api.md)
- [EXPLAIN of T0.20](../../../docs/tickets/T0.20/EXPLAIN.md) and [its design choices](../../../docs/tickets/T0.20/IMPLEMENTATION.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
