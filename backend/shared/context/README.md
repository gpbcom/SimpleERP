<p align="center">
  <h1 align="center">🛡️ erp_context</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_context</b> is the shared library through which every SimpleERP service knows <b>which company and which
  user</b> a request is for, and decides whether that user <b>may do an action</b> on a record. Every refusal is
  <b>coded, logged and answered as <code>application/problem+json</code></b>.
</p>

> [!NOTE]
> **Status:** built by `T0.09`. The library reads the company and user from request headers and evaluates the policies
> a service registers. It ships **no allowing policy**, so every action is denied until a service registers one.
> Signing in and checking tokens (the identity engine, [T2](../../../docs/specs/03-technical/t02-identity-and-access/README.md))
> are not part of it and are not built yet.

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

`erp_context` sits in [`backend/shared/`](../README.md), in the layout of
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md). It imports `erp_models` (for `CompanyId`)
and FastAPI, and every service imports it. It has the layers `api`, `service` and `storage` of
[AGENT.md](../../../AGENT.md#layout). Its public models are no longer in the library: they live in the shared models of
[`erp_models`](../../models/README.md) (D576), in `context/`, `configuration/`, `catalogs/refusals/`,
`schema/problem/` and `exceptions/errors/`, so that every service and plugin reads the same contract.

| Delivers | Specification |
| --- | --- |
| The company context at every layer | [REQ-T01-02](../../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md) |
| Rights as policies in one library | [REQ-T02-02](../../../docs/specs/03-technical/t02-identity-and-access/requirements/req-t02-02-policies-one-library.md) |
| The decision interface | [I-T02-02](../../../docs/specs/03-technical/t02-identity-and-access/interfaces/i-t02-02-policy-decision-library.md) |
| Refusals logged for the audit trail | [REQ-T02-06](../../../docs/specs/03-technical/t02-identity-and-access/requirements/req-t02-06-refusals-audited.md) |
| Errors as problem documents | [REQ-T05-03](../../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md), [D122](../../../docs/specs/06-decisions/ux/d122-error-message-standard.md) |

## 💼 Business logic

A company that shares one platform with others needs a proof that its data stays its own.

- **Company isolation.** A request names its company once. The library binds it for the whole request, so that
  storage code filters every query on that company and never reads the request object
  ([REQ-T01-02](../../../docs/specs/03-technical/t01-companies-and-data-isolation/requirements/req-t01-02-company-context-everywhere.md)).
- **Identifiers are typed.** The user, the company, the request and the record of a decision are a `UserId`, a
  `CompanyId`, a `RequestId` and a `RecordId`, never a plain text, so that a company id cannot be passed where a user id
  is expected ([D591](../../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
- **A record of another company is always refused,** whatever the policies say.
- **Deny by default, and deny wins.** With no policy that allows the action, the answer is no. When one policy denies
  it, no other policy can allow it ([D414](../../../docs/specs/06-decisions/technical/d414-security-design.md)).
- **One place decides.** A route and a background job get the same answer, because both call the same decision
  ([REQ-T02-02](../../../docs/specs/03-technical/t02-identity-and-access/requirements/req-t02-02-policies-one-library.md)).
  A test of `tests/api/rights/` checks that parity.
- **A refused operation is answered plainly.** An operation the platform does not support gets a 405 problem document
  that names the reason from the catalogue and never quotes the error, so that no internal detail reaches the caller
  ([D576](../../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- **Every refusal is traceable.** It has a code, its HTTP status and translation keys, and it is logged with who asked,
  what and why ([REQ-T02-06](../../../docs/specs/03-technical/t02-identity-and-access/requirements/req-t02-06-refusals-audited.md)).
  The problem document names the request id as its `instance`, so support can find the exact occurrence.

## ⚙️ How it works

```mermaid
sequenceDiagram
    participant C as Client
    participant M as CompanyContextMiddleware
    participant S as CompanyContextService
    participant R as Route
    participant G as RightsGuard
    participant RS as RightsService
    C->>M: request with X-Company-Id and X-User-Id
    M->>M: public path? pass through
    M->>S: bind(RequestContext)
    S-->>M: token
    M->>R: call the route
    R->>G: check(action, record)
    G->>S: current()
    G->>RS: enforce(user, action, record)
    RS-->>G: allowed, or SEAccessDeniedError
    G-->>R: answer
    M->>S: release(token)
```

1. **Read the headers.** [`CompanyContextMiddleware`](src/erp_context/api/company_context/company_context.py)
   lets a path of `ContextConfig.public_paths` through, answers a websocket with a close, and otherwise reads the
   company, user and request headers into a `CompanyId`, a `UserId` and a `RequestId`. A missing request id is replaced
   by a generated one, so one request keeps one id from the first middleware to the problem document. A service that
   also mounts the request-context middleware of `erp_logging` sends the same `X-Request-ID` header, so its log lines
   carry that id too.
2. **Refuse when the identity is missing.** No or invalid company raises `SEAccessNoCompanyError` (400), and no user
   raises `SEAccessNoUserError` (401). The middleware logs it and answers with the problem document.
3. **Bind the context.** [`CompanyContextService.bind`](src/erp_context/service/company_context/company_context.py)
   stores a `RequestContext` in [`RequestContextStore`](src/erp_context/storage/request_context/request_context.py), a
   `ContextVar`, and `release` resets it when the request ends, even on failure.
4. **Read it below the routes.** `CompanyContextService.current` returns the context, or raises
   `SEAccessNoCompanyError` when none is bound. `peek` returns `None` instead. Each public method starts with an
   `INFO` line that names its ids, before its work.
5. **Decide a right.** [`RightsService.decide`](src/erp_context/service/rights/rights.py) first compares the
   `CompanyId` of the record (its `RecordId` is the one it names) with the user's (`other-company`). It then asks every
   [`Policy`](src/erp_context/service/policy/policy.py) to vote `ALLOW`, `DENY` or `ABSTAIN`, and logs each vote at
   `INFO`. A deny wins, an allow without a deny passes, and no vote at all is `no-policy`.
6. **Enforce in a route.** [`RightsGuard.check`](src/erp_context/api/rights/rights_guard.py) takes the user from the
   bound context and calls `RightsService.enforce`, which raises `SEAccessDeniedError`.
7. **Answer the refusal.** [`RefusalHandler`](src/erp_context/api/refusal/refusal.py) turns an `SEAccessError`
   into a `Problem` through the `ProblemBuilder`, using the [`RefusalCatalog`](conf/catalogs/refusal-codes.yaml).
8. **Answer an unsupported operation.** [`OperationNotSupportedHandler`](src/erp_context/api/operation_not_supported/operation_not_supported.py)
   answers `SEOperationNotSupportedError` with the status 405 as `application/problem+json`. It fills the body from the
   error catalogue of `erp_models`, under the code `OPERATION-NOT-SUPPORTED-01`, and never quotes the message of the
   error. A service registers it once with `app.add_exception_handler(SEOperationNotSupportedError, handler)`.

**Logs.** Every public method of the service and the rights guard starts with an `INFO` line
([D589](../../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)), and every policy vote is
logged at `INFO`. Each class logs its steps at `DEBUG`, each refused request at `WARNING`, and each refusal at `ERROR`
just before it is raised, with the code or the user id, never a secret or a header value.

## 🕸️ Code graph

![graphify graph of backend/shared/context](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `CompanyContextService`, `ProblemResponse`,
`CompanyContextMiddleware`, `RightsService` and `ProblemBuilder`. Its communities are the middleware, the rights service,
the problem document and the refusal handlers. The
[graph report](.graphify/GRAPH_REPORT.md) lists them all.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/shared/context
```

## 📁 Structure

```text
backend/shared/context/
├── pyproject.toml                    # The uv package erp-context (erp-models, fastapi, pydantic)
├── conf/catalogs/
│   └── refusal-codes.yaml            # One code per refusal reason
├── src/erp_context/
│   ├── api/
│   │   ├── company_context/          # CompanyContextMiddleware
│   │   ├── operation_not_supported/  # OperationNotSupportedHandler (405)
│   │   ├── problem/                  # ProblemBuilder, ProblemResponse (problem.py)
│   │   ├── refusal/                  # RefusalHandler
│   │   └── rights/                   # RightsGuard
│   ├── service/
│   │   ├── company_context/          # CompanyContextService
│   │   ├── policy/                   # the Policy contract
│   │   └── rights/                   # RightsService
│   └── storage/
│       └── request_context/          # RequestContextStore, a ContextVar
│                                     # Models: erp_models.context (RequestContext, UserContext, RecordRef,
│                                     # RightsDecision, PolicyEffect, RefusalReason), erp_models.configuration
│                                     # (ContextConfig), erp_models.catalogs.refusals (RefusalCatalog, RefusalCode),
│                                     # erp_models.schema.problems (Problem), erp_models.exceptions.errors
└── tests/                            # Mirrors src/erp_context/: api, service, storage
```

## 🚀 Usage

1. **Add the middleware.** `CompanyContextMiddleware` takes the application, a `ContextConfig`, the
   `CompanyContextService` and a `ProblemBuilder`.
2. **Register the refusal handler** once on the FastAPI application, for `SEAccessError`.
3. **Give `RightsService` its policies,** each a `Policy` that answers a `PolicyEffect` for an action on a
   `RecordRef`. In a route call `RightsGuard.check(action, record)`. Anywhere else call
   `RightsService.allowed(user, action, record)`, or `decide` for a `RightsDecision`.
4. **Read the context in storage** from `CompanyContextService`, never from the request.
5. **Answer an unsupported operation** by registering `OperationNotSupportedHandler` for `SEOperationNotSupportedError`,
   with the `ErrorCatalog` of `erp_models` and the `CompanyContextService`.

### Refusal codes

| Reason | Code | Status |
| --- | --- | --- |
| `no-company` | `CONTEXT-COMPANY-01` | 400 |
| `no-user` | `CONTEXT-USER-01` | 401 |
| `no-policy` | `RIGHTS-DENIED-01` | 403 |
| `policy-denied` | `RIGHTS-DENIED-02` | 403 |
| `other-company` | `RIGHTS-COMPANY-01` | 403 |

The problem document carries the code, the status, the translation keys of the title, the reason and the action, and
a `reference`.

## 🔧 Configuration

`ContextConfig` is a section a service writes in its `conf/app.yaml`:

| Field | Default | Meaning |
| --- | --- | --- |
| `company_header` | `X-Company-Id` | The request header that carries the company |
| `user_header` | `X-User-Id` | The request header that carries the user |
| `request_header` | `X-Request-Id` | The request header that carries the request id |
| `public_paths` | a list of paths | The paths that need no company and no user |

## ✅ Testing

```bash
uv run --package erp-context pytest backend/shared/context/tests -n 2
```

The tests use real policies, such as an allowing test policy, and no mocks.

## 📖 Related documentation

- [T1 Companies and data isolation](../../../docs/specs/03-technical/t01-companies-and-data-isolation/README.md) and
  [T2 Identity and access](../../../docs/specs/03-technical/t02-identity-and-access/README.md)
- [D406 Back end](../../../docs/specs/06-decisions/technical/d406-back-end.md),
  [D410 API style](../../../docs/specs/06-decisions/technical/d410-api-style-and-auth.md) and
  [D414 Security design](../../../docs/specs/06-decisions/technical/d414-security-design.md)
- [Ticket T0.09](../../../docs/tickets/T0.09/TICKET.md) and its [EXPLAIN](../../../docs/tickets/T0.09/EXPLAIN.md)

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
