<p align="center">
  <h1 align="center">📐 Shared models</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="mypy" src="https://img.shields.io/badge/types-mypy-2A6DB2">
  <img alt="Licence AGPL-3.0" src="https://img.shields.io/badge/licence-AGPL--3.0-663399">
</p>

<p align="center">
  <b>erp_models</b> holds the <b>shared Pydantic models</b> of every <b>public contract</b> of SimpleERP: API
  resources, events, money, paging, configuration, catalogues, error codes, enums and their <b>SE exceptions</b>. Each
  one is defined once here, by kind and by entity, and every service, shared library, <code>plugins/</code> and
  <code>sdk/</code> imports it, so that no two of them read a different shape. The closed devops service keeps no
  models package of its own: its models are here too.
</p>

> [!NOTE]
> **Status:** the models of the open product and of the devops service are gathered here (T1.42, then T1.44 by entity,
> then T1.46 for the devops service, [D581](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)):
> the base models, ids, UTC timestamps, money, paging, idempotency keys, the events, the configuration and context
> models, the catalogues, the records, the request and response schemas, the output contracts and the testing helpers.
> The vulnerability case models of [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
> (T1.28) are here too: the case, its notices, the advisory change, their configuration section and their requests.
> The resources of the business areas that have no service yet (customers, invoices and the others) are not here: each
> arrives with the ticket that builds its service, from phase P2 onwards
> ([roadmap](../../docs/specs/00-vision/roadmap/phases/README.md)).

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

`erp_models` is the bottom of the [back end](../README.md). It imports no service and no library of
[`backend/shared/`](../shared/README.md), only Pydantic and PyYAML ([`pyproject.toml`](pyproject.toml)). Services, the
shared libraries, `plugins/` and `sdk/` import it, as the layout of
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) says. Its rules are those of a service's
`models` layer: a model loads and validates, and never logs. The database a service uses is named by its
[`DatabaseChoice`](src/erp_models/configuration/platform/database_choice.py), and its connection by `DatabaseConfig`, which
[`common-storage-lib`](../shared/common-storage-lib/README.md) reads from its settings; neither holds SQLAlchemy.

**Layout revised.** `erp_models` is the one models library of the open product, and since
[D581](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md) it is also
the home of the devops service's models. It revises
[D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and
[D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md), under which the closed
devops service kept a `models/` package of its own. Every Pydantic model, enum and model exception is defined here,
organised by kind and never by the package that uses it. With
[D588](../../docs/specs/06-decisions/technical/d588-erp-models-grouped-by-entity.md), each kind is split by the domains
of the devops service's `service/` layer, then by entity, and an entity's files are named without its prefix:
`schema/responses/agent/quality/` holds `report.py` (`QualityReport`) and `summary.py` (`QualitySummary`), and a part
used by one model only sits in a sub-folder of its whole (`records/agent/devops_agent/run/`). `importers.yaml` lists the
packages that import each module, the devops service among them. Each folder's enums share one `enums.py`, and a model's exceptions one
`exceptions/<model>_exceptions.py`.

| Kind | Holds | Import path | Specification |
| --- | --- | --- | --- |
| `base` | `ErpModel`, a Pydantic model that forbids unknown keys, `FrozenErpModel`, the same and frozen, `OpaqueId`, the base of opaque texts, `NoPayload`, the empty payload or query of an entity that takes none, and `TextGuard`, which refuses the NUL character in any text | `erp_models.base.erp_model.ErpModel`, `erp_models.base.frozen_erp_model.FrozenErpModel`, `erp_models.base.opaque_id.OpaqueId`, `erp_models.base.no_payload.NoPayload`, `erp_models.base.text_guard.TextGuard` | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md), [D576 Repository layout](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) |
| `ids` | The four opaque ids, each in its own file: `CompanyId` (a company), `RecordId` (any record), `UserId` (a user) and `RequestId` (a request) | `erp_models.ids.company_id.CompanyId`, `erp_models.ids.record_id.RecordId`, `erp_models.ids.user_id.UserId`, `erp_models.ids.request_id.RequestId` | [D591 Typed identifiers](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md), [E-T01-01 Company](../../docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md) |
| `money` | `Money`, an exact `Decimal` with an ISO 4217 code, with `zero`, `add` and `total`, and its exceptions in `money/exceptions/` | `erp_models.money.money.Money`, `erp_models.money.exceptions` | [REQ-T10-03 Money decimals](../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md) |
| `times` | `UtcTimestamp`, an aware instant converted to UTC, naive times being refused | `erp_models.times.utc_timestamp.UtcTimestamp` | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| `paging` | `CursorPage[ItemT]`, with `items`, `next_cursor` and `has_more`; `ListPage`, the offset page; `PageFilter`, the paging query; `ListingQuery`, the listing query of a list endpoint, and `ListingCounts`, the counts it answers with | `erp_models.paging.cursor_page.CursorPage`, `erp_models.paging.list_page.ListPage`, `erp_models.paging.page_filter.PageFilter`, `erp_models.paging.listing_query.ListingQuery`, `erp_models.paging.listing_counts.ListingCounts` | [REQ-T05-02 Paging and idempotency](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-02-paging-and-idempotency.md) |
| `idempotency` | `IdempotencyKey`, equal and hashable by value | `erp_models.idempotency.key.IdempotencyKey` | [REQ-T05-02 Paging and idempotency](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-02-paging-and-idempotency.md) |
| `events` | `EventEnvelope`, frozen: event id, type, company, UTC instant and a JSON payload; `usage.py`, the usage event of metering | `erp_models.events.envelope.EventEnvelope`, `erp_models.events.usage.UsageEvent` | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| `catalogs` | `YamlCatalog`, with `load(path)`, which reads a UTF-8 YAML mapping; `assistant/` (`AssistantTool`, `ToolEffect` and `AssistantToolCatalog`, the MCP tools and A2A skills of the assistant, D411, D412); `copy/`, `country/` (with `rule_version.py`), `refusal/` and `request/`, the catalogues of their domain, each with its own model | `erp_models.catalogs.yaml_catalog`, [`catalogs/`](src/erp_models/catalogs/) | [Configuration](../../docs/technical/architecture/configuration.md) |
| `configuration` | The sections of a service's `conf/app.yaml`, by domain: `context.py`, `country_rules.py`, and `agent/`, `copy/`, `github/`, `request/`, `spend/` and `platform/` (with `platform.py` and `database.py`, the `DatabaseConfig` of the PostgreSQL database that holds every record, D593), on `section.py`, the base of every section | [`configuration/`](src/erp_models/configuration/), `erp_models.configuration.platform` | [Configuration](../../docs/technical/architecture/configuration.md) |
| `context` | `RequestContext`, `UserContext`, `RecordRef` and `RightsDecision`, the context and rights a request carries, each in its own file, and `enums.py` | `erp_models.context.request.RequestContext`, `erp_models.context.rights_decision.RightsDecision` | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| `errors` | `ErrorCatalog` and `ErrorCodeEntry`, the catalogue of error codes | `erp_models.errors.catalog.ErrorCatalog`, `erp_models.errors.code_entry.ErrorCodeEntry` | [D122 Error message standard](../../docs/specs/06-decisions/ux/d122-error-message-standard.md) |
| `exceptions` | `SEException`, `SEError` and `SEInvalidModelException`, the bases of every `SE` exception, in `base_exceptions.py`; `errors/`, the error families the libraries raise, by domain (`access_errors.py`, `metering_errors.py`, `outbox_errors.py`, `configuration/`, `operations/`...) | `erp_models.exceptions.base_exceptions`, `erp_models.exceptions.errors` | [REQ-T05-03 Problem JSON](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| `records` | One folder per domain (`agent/`, `copy/`, `github/`, `platform/`, `request/`, `spend/`), each holding its entities' files and folders, with their `exceptions/` and, when they have enums, their `enums.py` | [`records/`](src/erp_models/records/) | [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) |
| `schema` | The request and response schemas of the API, by domain: `requests/` (the inputs) and `responses/` (the outputs), each split into `agent/`, `assistant/` (`requests/` only, with `tool_call.py`), `copy/`, `github/`, `platform/` and `request/` (`responses/` also has `spend/`), and the resources `metering/` (`paid_call`, `settlement`, `budget_check`, `reservation`) and `problem/` | [`schema/`](src/erp_models/schema/) | [REQ-T05-03 Problem JSON](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md) |
| `outputs` | `contract/`, the contract change and the contract report of the output contracts; `assistant/`, the `AssistantToolOutcome` of a tool call and its `ToolOutcomeStatus` (BR-F3-34) | `erp_models.outputs.contract.report.ContractReport` | [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) |
| `testing` | `postgres/`, the connection and server configuration of a test database; `stand_in/`, the answers of a stand-in server; `synthetic/`, the catalogue, company and user of synthetic data | `erp_models.testing.postgres.connection.PostgresConnection`, `erp_models.testing.stand_in.answer.StandInAnswer`, `erp_models.testing.synthetic.company.SyntheticCompany` | [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md) |

## 💼 Business logic

Shared models enforce, in one place, the rules a company cannot afford to see differ between two services.

- **Each model has one definition.** A contract is defined once, in its entity's folder here, so that the service that
  publishes it and the service that reads it cannot disagree about its shape. A package that needs a model imports it;
  it never copies it, and a change to a shared rule is made once for every package that uses it.
- **An amount is exact.** `Money` is a `Decimal` with an ISO 4217 code. Floats are refused, nothing is rounded here
  (the country pack rounds, [D293](../../docs/specs/06-decisions/country-packs/d293-capabilities-take-legal-rules-from-the-pack.md)),
  and a sum of two currencies is refused, so an invoice never adds euros to dollars
  ([REQ-T10-03](../../docs/specs/03-technical/t10-translations-and-notifications/requirements/req-t10-03-money-decimals.md)).
- **Text holds no NUL character.** PostgreSQL cannot store the NUL character in a text, so `TextGuard` refuses it in a text, a list or a mapping, keys included, before any record reaches the database (D593). The refusal never quotes the text, which may be a secret.
- **Time is UTC.** `UtcTimestamp` refuses a naive time and converts an aware one to UTC, so two services never
  disagree about when something happened.
- **A company is an opaque id.** `CompanyId` carries no meaning a caller could rely on, which keeps each company's
  data apart ([E-T01-01](../../docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md)).
- **An identifier is typed, never plain text.** A company, a record, a user and a request are each held as their own
  opaque id, so one kind of id cannot be passed where another is expected
  ([D591](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).
- **A list is paged by cursor and a command is safe to repeat.** `CursorPage` and `IdempotencyKey` are the API's
  contract ([REQ-T05-02](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-02-paging-and-idempotency.md)).
- **An event that happened never changes.** `EventEnvelope` is frozen, and its payload schema belongs to the service
  that publishes the event type.
- **An operation an entity does not offer is refused, never half-done.** `SEOperationNotSupportedError` answers `405`
  with its code `OPERATION-NOT-SUPPORTED-01`, so a caller learns at once that the route does not exist for that entity,
  and no record is changed on the way. `NoPayload` gives an entity that takes no body or query an explicit empty
  contract, and any key sent to it is refused
  ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).
- **An error always has a message a person can act on.** Each code has a title, a reason and an action, and an unknown
  code is refused, so no screen shows a bare code
  ([D122](../../docs/specs/06-decisions/ux/d122-error-message-standard.md),
  [Error messages pattern](../../docs/specs/04-ux/design-system/patterns/error-messages.md)).
- **The devops service's records are shared too.** Its run, read, write and right records are defined here, so that
  the devops service and the tools that read its runs cannot disagree about what a run costs or who may act
  ([D581](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)).
- **A customer is told in plain words, and an AI is named.** The notice of a request status carries its text from
  the notice catalogue, and its AI disclosure is part of the model, so that no notice reaches a customer without it
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
- **A vulnerability is fixed with a failing test first, and reported on time.** `VulnerabilityCase` refuses a fix
  that has no failing test and a disclosure that comes before its fix, and it only carries the reporting deadlines of
  an exploited vulnerability, so a case cannot claim a fix it does not have
  ([BR-F25-08](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md),
  [BR-F25-15](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)).
- **A deadline notice names its deadline.** A `VulnerabilityNotice` for a near deadline carries the deadline and its due
  time and goes to the maintainers, and every other notice goes to the reporter. The advisory moves between states
  through `GithubAdvisoryChange`, which carries only the state it is moved to.
- **A declined request stays visible as a vote.** `RequestVote` records one vote per company and request, and the public
  list of declined requests is a `PublicRequest`, so the demand for a feature is counted in public
  ([BR-F25-17](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md),
  [E-F25-14](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)).
- **Every capability is reachable from the assistant, and a write waits for the person.** `AssistantTool` describes
  one MCP tool and A2A skill: the endpoint it calls, the roles allowed to call it and its `ToolEffect` (`read`, `write`
  or `irreversible`). `AssistantToolCatalog` lists the tools and the operations left out on purpose, and refuses an
  operation that is both. An `AssistantToolCall` carries the caller's role, company and confirmation, and an
  `AssistantToolOutcome` answers in plain words, with a `ToolOutcomeStatus` of `served`, `refused`,
  `confirmation-needed`, `invalid` or `failed`
  ([BR-F3-34](../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md),
  [D411 MCP server and client](../../docs/specs/06-decisions/technical/d411-mcp-server-and-client.md),
  [D412 A2A agents](../../docs/specs/06-decisions/technical/d412-a2a-agents.md)).

## ⚙️ How it works

```mermaid
flowchart TD
    ErpModel --> FrozenErpModel
    FrozenErpModel --> Money & CursorPage & EventEnvelope & ErrorCodeEntry & YamlCatalog & OpaqueId & NoPayload & Records[records/]
    OpaqueId --> CompanyId & RecordId & UserId & RequestId
    CompanyId & RecordId & UtcTimestamp --> EventEnvelope
    CompanyId & UserId --> UserContext
    RequestId --> RequestContext
    CompanyId & RecordId --> RecordRef
    YamlCatalog --> ErrorCatalog & RefusalCatalog & CountryPack & ConfigSection
    ErrorCatalog -->|resolve code| ErrorCodeEntry
    SEException --> SEError & SEInvalidModelException
    SEError --> SEOperationNotSupportedError
    SEInvalidModelException --> Field[SE Model Invalid Field]
    SEOperationNotSupportedError -->|answered 405| Problem[problem+json]
    Importers[importers.yaml] -->|generated, checked by a test| Packages[workspace packages]
    VulnerabilityCaseConfig -->|cases_path, notices_path| VulnerabilityCase
    VulnerabilityCase -->|one notice per deadline or change| VulnerabilityNotice
    VulnerabilityCase -->|state| VulnerabilityCaseState
    GithubAdvisoryChange -->|moves| GithubAdvisoryState
    VulnerabilityCaseItem -->|extends| VulnerabilityCase
    VulnerabilityCaseFix & VulnerabilityCaseChange & VulnerabilityCaseCreation -->|request bodies| VulnerabilityCase
    AssistantToolCatalog -->|lists| AssistantTool
    AssistantTool -->|effect| ToolEffect
    AssistantToolCall -->|calls| AssistantTool
    AssistantToolOutcome -->|answers| ToolOutcomeStatus
```

1. **Base models.** [`ErpModel`](src/erp_models/base/erp_model.py) forbids unknown keys, and
   [`FrozenErpModel`](src/erp_models/base/frozen_erp_model.py) adds immutability. Money, paging, the event envelope,
   the error entries, the catalogues and the records all derive from them, which makes `FrozenErpModel` the most
   connected node of the graph. [`NoPayload`](src/erp_models/base/no_payload.py) derives from it with no field, so an
   entity that takes no payload refuses every key it is sent.
2. **Validators.** Every field has its own `@field_validator`, in mode `before`, that raises the field's own `SE`
   exception, for example [`Money`](src/erp_models/money/money.py). `None` becomes the default, a `bool` is refused
   where a number is expected, and strings are stripped.
3. **Exceptions.** A model's exceptions share one grouped file, `exceptions/<model>_exceptions.py`, opened by its base
   `SEInvalid<Model>Exception`, and an error family shares `exceptions/<domain>_errors.py`. The folder's `__init__.py`
   re-exports them through a sorted `__all__`, so callers import from the package (`erp_models.money.exceptions`).
   The layout follows [D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md) and,
   by entity, [D580](../../docs/specs/06-decisions/technical/d580-one-folder-per-entity.md).
4. **Catalogues.** [`YamlCatalog.load(path)`](src/erp_models/catalogs/yaml_catalog.py) reads a UTF-8 YAML
   mapping and raises the catalogue's `UNREADABLE` exception, so data stays out of Python code. The country and refusal
   catalogues of [`catalogs/`](src/erp_models/catalogs/) are read the same way.
5. **Importers.** [`importers.yaml`](importers.yaml) maps each module of `erp_models` to the workspace packages that
   import it, the devops service included. It is generated by [`importers.py`](../../.github/scripts/models/importers.py)
   from the imports, never edited by hand, and [`test_model_importers.py`](../../tests/ci/models/test_model_importers.py)
   checks that it is up to date. CI's change detection and the start rule read it, so a change to one model selects only
   the packages that import it.

### Opaque ids

The four identifiers of the contracts are opaque ids, one type each, in [`ids/`](src/erp_models/ids/)
([D591](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)):

| Type | Names | File |
| --- | --- | --- |
| `CompanyId` | The company an operation belongs to ([E-T01-01](../../docs/specs/03-technical/t01-companies-and-data-isolation/data/e-t01-01-company.md)) | [`ids/company_id.py`](src/erp_models/ids/company_id.py) |
| `RecordId` | Any record, such as an event, a run or a reservation | [`ids/record_id.py`](src/erp_models/ids/record_id.py) |
| `UserId` | The user who calls | [`ids/user_id.py`](src/erp_models/ids/user_id.py) |
| `RequestId` | The request of one call, as the request context carries it (D591 keeps a `X-Request-ID` only when it is valid) | [`ids/request_id.py`](src/erp_models/ids/request_id.py) |

All four derive from [`OpaqueId`](src/erp_models/base/opaque_id.py), which holds one `value`, a non-empty text stripped
of its surrounding spaces. Each subclass only sets its own `INVALID_VALUE` exception, in its `ids/exceptions/` folder.

- **How an id is read.** It is read from a plain text (`"C-12"`), from the form `{"value": "C-12"}`, or from an instance
  of the type. A mapping with other keys is passed on to the model, which refuses it, and an id of another type is
  refused, so a `UserId` is never taken for a `RequestId`.
- **How an id is written.** It is written as its text (`"C-12"`), in JSON and in Python, and its JSON schema is a plain
  string. The API therefore answers the id as a text, never as an object.
- **`OpaqueId.text_of`.** The validators of the models that hold an id start with it: it gives the text of an
  instance, of a `{"value": ...}` mapping, or returns any other input unchanged, so each validator can then refuse a
  non-text with its own exception.

```python
from erp_models.ids.record_id import RecordId

RecordId.model_validate("C-12").value == "C-12"
RecordId(value="C-12").model_dump(mode="json") == "C-12"
```

Some identifiers are not opaque ids and stay text: those of other systems, such as a GitHub login, an issue number or an
advisory id, and a request number, which is an `int`. An id that names a file or a path keeps the checks it has.

### Request statuses, notices, votes and webhooks

The T1.26 models follow a customer's request from its GitHub events to the notice it reads. Each is defined once, by
kind, in its folder here, and imported by the devops service.

| Kind | Model | Folder | What it holds |
| --- | --- | --- | --- |
| Record | `RequestStatus` (extended) | [`records/request/status.py`](src/erp_models/records/request/status.py) | One status change of a request, with its `RequestState`: `RECEIVED`, `STUDIED`, `PLANNED`, `SHIPPED` or `DECLINED`, and its release once shipped |
| Record | `RequestNotice` | [`records/request/notice/`](src/erp_models/records/request/notice/) | One notice to a reporter, on a `NoticeChannel` (app or email) and of a `NoticeKind`, with its text and its AI disclosure (E-F25-09) |
| Record | `RequestVote` | [`records/request/vote/`](src/erp_models/records/request/vote/) | One vote of a company on a declined request, with its `VoteState` (E-F25-14) |
| Record | `RequestWebhook` | [`records/request/webhook/`](src/erp_models/records/request/webhook/) | One "request status changed" webhook, of a `WebhookEvent`, for the outbox of the company |
| Configuration | `RequestStatusConfig` | [`configuration/request/`](src/erp_models/configuration/request/) | The `vote_threshold`, the votes past which a declined request, already public, is studied again (BR-F25-17), the `studied_label` and the paths of the statuses, notices, webhooks, votes and notice catalogue |
| Catalogue | `RequestNoticeCatalog` | [`catalogs/request/`](src/erp_models/catalogs/request/) | The texts of [`request-notices.yaml`](../devops/conf/catalogs/request-notices.yaml), read with `YamlCatalog` |
| Request schema | `GithubRequestEvent` | [`schema/requests/request/intake/`](src/erp_models/schema/requests/request/intake/) | One GitHub event on a request: its action, label, milestone, state reason and time |
| Request schema | `RequestStatusQuery` | [`schema/requests/request/status/`](src/erp_models/schema/requests/request/status/) | The company, cursor and limit of a page of statuses |
| Request schema | `VoteCasting` | [`schema/requests/request/vote/`](src/erp_models/schema/requests/request/vote/) | The body of a vote: the request only |
| Response schema | `RequestStatusItem` | [`schema/responses/request/status/`](src/erp_models/schema/responses/request/status/) | The status of one request as the company reads it |
| Response schema | `PublicRequest` | [`schema/responses/request/request/`](src/erp_models/schema/responses/request/request/) | One declined request on the public list, with its votes and whether the caller voted |

Each of these folders holds its own `exceptions/` (`SEInvalid...Exception` and its field errors), and the enums of
the notices, the webhooks, the votes and the GitHub events sit in their folder's `enums.py`.

### The customer's follow-up and the votes

The T1.35 models let a customer follow a request after its status: comment on it, rate it once shipped, answer the
feature-factory offer, and read its votes. Each is defined once, by kind, in its folder here, and imported by the
devops service ([UC-F25-14](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md),
[UC-F25-15](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md),
[UC-F25-16](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)).

| Kind | Model | Folder | What it holds |
| --- | --- | --- | --- |
| Record | `RequestComment` | [`records/request/comment.py`](src/erp_models/records/request/comment.py) | One comment a company left on one request, with its text, its author and its time (UC-F25-14) |
| Record | `RequestRating` | [`records/request/rating.py`](src/erp_models/records/request/rating.py) | One company's rating of one shipped request, an integer from `RATING_MIN` to `RATING_MAX` (UC-F25-15) |
| Record | `RequestOfferChoice` | [`records/request/offer/`](src/erp_models/records/request/offer/) | The owner's choice on the feature-factory offer of one request, with its `OfferChoice` (`ACCEPTED` or `DECLINED`) and its time (UC-F25-16, BR-F25-10) |
| Request schema | `CommentPosting` | [`schema/requests/request/request/`](src/erp_models/schema/requests/request/request/) | The body of a comment: its text, stripped and of 1 to `TEXT_MAX` characters |
| Request schema | `RatingGiving` | [`schema/requests/request/request/`](src/erp_models/schema/requests/request/request/) | The body of a rating: the rating alone |
| Request schema | `OfferChoosing` | [`schema/requests/request/request/`](src/erp_models/schema/requests/request/request/) | The body that accepts or declines the offer: its `choice` alone |
| Request schema | `RequestVoteQuery` | [`schema/requests/request/vote/`](src/erp_models/schema/requests/request/vote/) | The filters and paging of the company's votes (S-F25-L14): the saved `view`, the `state` and the `request` to keep, the `voter` (the `company` query parameter), the `cursor` and the `limit` |
| Response schema | `FactoryOffer` | [`schema/responses/request/request/`](src/erp_models/schema/responses/request/request/) | The feature-factory offer as the owner reads it: its text, with the AI disclosed, its `factory_link` (none until F19 exists), and the `choice` and its time once made (UC-F25-16) |
| Response schema | `RequestVotePage` | [`schema/responses/request/vote/`](src/erp_models/schema/responses/request/vote/) | One page of the company's votes (`ListPage`), with `new_this_month`, the count of votes cast this month (S-F25-L14) |
| Request enum | `ReadView.OPEN_COUNTED` | [`schema/requests/github/read/enums.py`](src/erp_models/schema/requests/github/read/enums.py) | The saved view `open-counted` of the votes: the votes that are counted (S-F25-L14) |

The enums of the offer choice sit in [`records/request/offer/enums.py`](src/erp_models/records/request/offer/enums.py),
and each folder holds its own `exceptions/`.

### Vulnerability cases

The T1.28 models follow a reported vulnerability of SimpleERP from its report to its disclosure, as
[E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md) defines it under
[UC-F25-22](../../docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md).
Each is defined once, in its folder here, and imported by the devops service.

```mermaid
stateDiagram-v2
    [*] --> reported
    reported --> confirmed
    reported --> closed : not a vulnerability
    confirmed --> fixed
    fixed --> disclosed
    disclosed --> [*]
    closed --> [*]
```

| Kind | Model | Folder | What it holds |
| --- | --- | --- | --- |
| Record | `VulnerabilityCase` | [`records/github/vulnerability_case/`](src/erp_models/records/github/vulnerability_case/) | One version of a case: its advisory, its `VulnerabilityCaseState`, its `VulnerabilitySeverity`, whether it is exploited, the times of its reporting and its fix, and who changed it. A fix needs a failing test, a disclosure needs a fix, and the reporting times only exist for an exploited vulnerability (BR-F25-08, BR-F25-15) |
| Record | `VulnerabilityNotice` | [`records/github/vulnerability_case/`](src/erp_models/records/github/vulnerability_case/) | One notice of a case, of a `VulnerabilityNoticeKind` for a `VulnerabilityNoticeAudience`. A deadline notice carries its `VulnerabilityDeadline` (`disclosure`, `early-warning`, `final-report` or `notification`) and its due time (UC-F25-22) |
| Record | `GithubAdvisoryChange` | [`records/github/advisory/change.py`](src/erp_models/records/github/advisory/change.py) | What the service sends to move a private advisory to another `GithubAdvisoryState` |
| Configuration | `VulnerabilityCaseConfig` | [`configuration/github/`](src/erp_models/configuration/github/) | The `cases_path` and `notices_path` of the JSON lines files, the disclosure delay in days and the deadline alerts (BR-F25-15). It is the `vulnerability_cases` section of `DevOpsConfig`, next to the request status section |
| Request schema | `VulnerabilityCaseCreation` | [`schema/requests/github/vulnerability_case/creation.py`](src/erp_models/schema/requests/github/vulnerability_case/creation.py) | The body that opens a case: its advisory, severity, exploitation and author |
| Request schema | `VulnerabilityCaseFix` | [`schema/requests/github/vulnerability_case/fix.py`](src/erp_models/schema/requests/github/vulnerability_case/fix.py) | The body that records a fix: its release, its release time and its failing test (BR-F25-08) |
| Request schema | `VulnerabilityCaseChange` | [`schema/requests/github/vulnerability_case/change.py`](src/erp_models/schema/requests/github/vulnerability_case/change.py) | The body that changes the severity or the exploitation of a case, and no other field |
| Request schema | `VulnerabilityCaseQuery` | [`schema/requests/github/vulnerability_case/query.py`](src/erp_models/schema/requests/github/vulnerability_case/query.py) | The filters of the list of cases (S-F25-L12): a free-text `view`, the state, severity, exploitation and advisory to keep, and the `cursor` and `limit` of the page |
| Response schema | `VulnerabilityCaseItem` | [`schema/responses/github/vulnerability_case/item.py`](src/erp_models/schema/responses/github/vulnerability_case/item.py) | One case as the list shows it: the case itself, plus the dates the service computes for each deadline and whether it has passed |
| Request enum | `ReadView.OPEN` | [`schema/requests/github/read/enums.py`](src/erp_models/schema/requests/github/read/enums.py) | The saved view `open` of a list (S-F25-L01 to S-F25-L03): the rows that are not finished |

Each of these folders holds its own `exceptions/`, and the enums of a folder sit in its `enums.py`.

### Free-form documents, request bodies and serialization

Public signatures name their shapes, so no endpoint or contract takes a bare JSON dictionary
([D590](../../docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md)). A document whose
shape the service does not own is a named `RootModel[Dict[str, JsonValue]]`, with one `root` field, its description
and its validator. Pydantic refuses `extra="forbid"` on a `RootModel`, so it is left out there. These are the seven
free-form models, each in the folder of its entity:

| Model | Folder | What its `root` holds |
| --- | --- | --- |
| `OpenApiDocument` | [`outputs/contract/`](src/erp_models/outputs/contract/) | The OpenAPI document of a service |
| `RawConfiguration` | [`configuration/`](src/erp_models/configuration/) | A configuration section read as it is written |
| `LoggerConfiguration` | [`configuration/platform/`](src/erp_models/configuration/platform/) | The logging configuration of `logger.yaml` |
| `CompanySource` | [`records/copy/company/`](src/erp_models/records/copy/company/) | The source document of a company copy |
| `A2aAgentCard` | [`schema/responses/agent/`](src/erp_models/schema/responses/agent/) | The agent card of the A2A protocol |
| `ToolInputSchema` | [`schema/responses/agent/`](src/erp_models/schema/responses/agent/) | The JSON Schema of an agent tool's input |
| `McpToolArguments` | [`schema/requests/assistant/`](src/erp_models/schema/requests/assistant/) | The arguments of an MCP tool call |

The request bodies of the devops features are named models of `schema/requests/`, one per operation, and refuse any
key they do not know:

- [`VulnerabilityCaseCreationBody`](src/erp_models/schema/requests/github/vulnerability_case/body/creation.py),
  [`VulnerabilityCaseChangeBody`](src/erp_models/schema/requests/github/vulnerability_case/body/change.py) and
  [`VulnerabilityCaseFixBody`](src/erp_models/schema/requests/github/vulnerability_case/body/fix.py) hold the fields
  and validators of a vulnerability case's body. Their `VulnerabilityCaseCreation`, `VulnerabilityCaseChange` and
  `VulnerabilityCaseFix` subclasses add only `changed_by`. A refused field raises the body's exception, which the base
  exception of the subclass also catches.
- [`VoteBallot`](src/erp_models/schema/requests/request/vote/ballot.py) is the ballot of a company on a declined
  request.
- [`BudgetSetting`](src/erp_models/schema/requests/spend/budget/setting.py) is the setting of a budget.

`DevOpsAgentRun`, the record of one devops agent run in [`records/agent/devops_agent/run/run.py`](src/erp_models/records/agent/devops_agent/run/run.py),
sets `json_schema_mode_override="serialization"` in its `model_config`. Its JSON Schema therefore describes what the
service writes, and a request body that embeds it is documented with the same shape.

### Exceptions and error codes

Every error raised by a shared contract derives from one of three bases in
[`exceptions/base_exceptions.py`](src/erp_models/exceptions/base_exceptions.py). Each class carries a stable `CODE`, which the
API reports with the message, and each message text comes from a translation key.

| Base | `CODE` | Parent of |
| --- | --- | --- |
| `SEException` | `UNEXPECTED-ERROR-01` | The root of every `SE` exception |
| `SEError` | `SERVICE-FAILURE-01` | Every layer error, `SE<Domain>Error`, such as [`SEOperationNotSupportedError`](src/erp_models/exceptions/errors/operations/operation_not_supported_errors.py) (`OPERATION-NOT-SUPPORTED-01`, answered 405) |
| `SEInvalidModelException` | `INVALID-INPUT-01` | Every model exception, `SEInvalid<Model>Exception` |

- **An `SE` exception never subclasses `ValueError`.** Pydantic catches a `ValueError` raised inside a validator and
  wraps it in its own `ValidationError`, so the specific exception would be lost to the caller. The bases derive from
  `Exception`, and a validator raises the specific class directly.
- A subclass sets its own `CODE`, and a subclass that sets none keeps the code of its base.
- An exception raised from a cause keeps it: `raise SEError(...) from error`.

### The error code catalogue

[`conf/catalogs/error-codes.yaml`](conf/catalogs/error-codes.yaml) lists every error code the platform reports, as a
mapping under `codes`:

```yaml
codes:
  SITE-CLOSE-01:
    title: errors.site_close_01.title
    why: errors.site_close_01.why
    action: errors.site_close_01.action
    reference: SITE-CLOSE-01
```

- `title`, `why` and `action` are translation keys, not texts. The texts belong to the translation catalogues of P2.
- `reference` repeats the code and points to the specification that defines it.

```mermaid
flowchart LR
    YAML[error-codes.yaml] -->|load path| CAT[ErrorCatalog]
    CAT -->|resolve code| ENTRY[ErrorCodeEntry]
    CAT -->|unknown code| ERR[SEErrorCatalogUnknownCode]
```

- [`ErrorCatalog.load(path)`](src/erp_models/errors/catalog.py) reads the YAML as UTF-8 and
  validates it. A missing or malformed file raises `SEErrorCatalogUnreadable`.
- `ErrorCatalog.resolve(code)` returns the entry of a known code. An unknown code, including an empty one or one in
  lower case, raises `SEErrorCatalogUnknownCode`, so no caller shows a code without an entry.

**Adding an error code** takes two places in one change: a new entry in `error-codes.yaml`, with its three translation
keys and its `reference`, and the exception that raises it, which sets `CODE` to the same value.
[`test_error_codes_data.py`](tests/errors/error_codes_data/test_error_codes_data.py) loads the file and checks every entry, so
an entry with a missing field fails the build.

### Response models

Every endpoint answers with a Pydantic model, so a response has the same schema in the OpenAPI document and in the code
that reads it ([D587](../../docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md)). The response
models live in `schema/responses/<domain>/<entity>/`, beside the request schemas of `schema/requests/`,
so no service declares a response shape of its own.

```mermaid
flowchart LR
    Endpoint["service endpoint"] -->|returns| Response["schema/responses/domain/"]
    Response --> Spend["spend: BudgetVersion, BudgetStatus, RunAdmission"]
    Response --> Notices["spend: BudgetNoticePage of the BudgetNotice record"]
    Response --> Costs["spend: RequestCostsPage of RequestCosts, KindCost and the RunCost record"]
    Response --> Agent["agent: QualitySummary"]
    Response --> Request["request: RequestVoteReceipt"]
```

- **The spend answers** are `BudgetVersion`, `BudgetStatus` and `RunAdmission`, the budget and admission of one
  request, with `BudgetNoticePage` of `BudgetNotice` records for the budget notices, and `RequestCostsPage`,
  `RequestCosts`, `KindCost` and the `RunCost` record for the costs of a request and of its runs.
- **One model per entity** (D588): the service builds these models and the endpoint returns them as they are, so their
  fields carry the names the API answers (`request_id`, `kind`, `run_count`). `BudgetNotice` is stored as it is, so it
  keeps the keys `request` and `notice_kind` in its file and answers `request_id` and `kind` through
  `serialization_alias`.
- **The agent answer** is `QualitySummary`, the summary of the quality reports of the agents.
- **The request answer** is `RequestVoteReceipt`, which confirms one vote on a declined request
  ([BR-F25-17](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)).

Each of these models is frozen, refuses unknown keys and has its own exceptions, as every other model of this folder
([repository layout](../../docs/technical/architecture/repository-layout.md)).

### StrEnum conventions

Every `StrEnum` of a folder shares that folder's one `enums.py`, sorted by name, and no folder is named `enums`
([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)). The
[`test_str_enum_conventions.py`](tests/test_str_enum_conventions.py) test enforces these rules on every `StrEnum`:

- the class carries `@unique`
- its members are listed under `Attributes:` in the docstring
- it sits in its folder's `enums.py`, whose enums are sorted by name
- no folder is named `enums`

## 🕸️ Code graph

![graphify graph of backend/models](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are `FrozenErpModel`,
`SEInvalidModelException`, `DevOpsAgentRun`, `SEInvalidVulnerabilityCaseException`, `SEInvalidDevOpsAgentRunException`,
`AuditEntry`, `PaidCall`, `CompanyId`, `YamlCatalog` and `DevOpsConfig`. Its communities group the exceptions of each
model, the devops records, the vulnerability cases, the configuration sections, the catalogues and the events. The [graph report](.graphify/GRAPH_REPORT.md) lists every
community.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/models
```

## 📁 Structure

```text
backend/models/
├── pyproject.toml                       # The uv package erp-models (Pydantic, PyYAML)
├── importers.yaml                       # The packages that import each module, devops included: generated, never edited by hand
├── conf/catalogs/
│   └── error-codes.yaml                 # The error-code catalogue: keys only
├── src/erp_models/
│   ├── base/                            # ErpModel, FrozenErpModel, OpaqueId (the base of the ids), NoPayload (no field, every key refused), text_guard.py (TextGuard, the NUL refusal)
│   ├── catalogs/                        # yaml_catalog.py (YamlCatalog); assistant/tool/ (AssistantTool, ToolEffect, AssistantToolCatalog), copy/masking/, country/, refusal/, request/
│   ├── configuration/                   # section.py (the base), context.py, country_rules.py; agent/, copy/, github/, platform/ (database.py: DatabaseConfig), request/ (triage/), spend/
│   ├── context/                         # request.py, user.py, record_ref.py, rights_decision.py and enums.py
│   ├── errors/                          # catalog.py (ErrorCatalog), code_entry.py (ErrorCodeEntry)
│   ├── events/                          # envelope.py (EventEnvelope), usage.py (UsageEvent)
│   ├── exceptions/                      # base_exceptions.py (SEException, SEError, SEInvalidModelException), errors/ (the error families)
│   ├── idempotency/                     # key.py (IdempotencyKey)
│   ├── ids/                             # company_id.py (CompanyId), record_id.py (RecordId), user_id.py (UserId), request_id.py (RequestId), exceptions/
│   ├── money/                           # money.py (Money) and its exceptions/
│   ├── outputs/                         # contract/ (ContractChange, ContractReport and their enums.py), assistant/ (AssistantToolOutcome, ToolOutcomeStatus)
│   ├── paging/                          # cursor_page.py (CursorPage), list_page.py (ListPage), page_filter.py (PageFilter), listing_query.py (ListingQuery), listing_counts.py (ListingCounts)
│   ├── records/                         # by domain: agent/, copy/, github/, platform/, request/, spend/, then by entity, with their exceptions/
│   ├── schema/                          # metering/ (budget_check, paid_call, reservation, settlement), problem/
│   │   ├── requests/                    # the request schemas, by domain then entity: agent/devops_agent/, assistant/, copy/, github/, platform/audit/, request/
│   │   └── responses/                   # the response schemas, by domain then entity: agent/quality/, copy/ (mcp/), github/, platform/ (audit/, health/), request/, spend/ (budget/, cost/)
│   ├── testing/                         # postgres/ (connection and server config), stand_in/ (answers), synthetic/ (catalogue, company, user)
│   └── times/                           # utc_timestamp.py (UtcTimestamp)
└── tests/                               # Mirrors src/erp_models/, plus the StrEnum conventions
```

Each entity folder holds its models, named without the entity's prefix, its `exceptions/` folder with one grouped file
per model (`<model>_exceptions.py`) or error family (`<domain>_errors.py`), and its `enums.py` when it has enums. The
kinds (`records/`, `schema/requests/`, `schema/responses/`, `configuration/`, `catalogs/`, `outputs/`) are split by
the domains of `service/`, then hold one singular folder per entity, a part used by one model in a sub-folder of its
whole and a part several models share one level up; a kind folder itself is plural because it names a group (D588).

## 🚀 Usage

```python
from erp_models.money.money import Money

total = Money.total("EUR", [Money(amount="10.50", currency="EUR"), Money(amount="2.00", currency="EUR")])
```

A service imports a model from its full path and an exception from its package, for example
`from erp_models.money.exceptions import SEMoneyCurrencyMismatch`.

## ✅ Testing

Run the package's tests and type checks from the repository root:

```bash
uv run pytest backend/models/tests -n 2
uv run mypy backend/models/src
```

Every model has the same set of tests: defaults, full construction, `None` becoming the default, bad values, unknown
keys and a round trip.

## 📖 Related documentation

- [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md), the
  [Repository layout](../../docs/technical/architecture/repository-layout.md) and
  [Backend](../../docs/technical/architecture/backend.md) pages.
- [D581 A service package holds only its layers and utils](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md),
  [D576 Repository layout after mega trends](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)
  for the models library and `importers.yaml`, and [D580 One folder per entity](../../docs/specs/06-decisions/technical/d580-one-folder-per-entity.md).
- [D406 Back end](../../docs/specs/06-decisions/technical/d406-back-end.md) and the [API](../../docs/technical/interfaces/api.md) design page.
- [D591 Every identifier is typed with its opaque id](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md) and [BR-F25-17 Declined requests stay public as votes](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md).
- [REQ-T05-03 Problem JSON](../../docs/specs/03-technical/t05-api-and-webhooks/requirements/req-t05-03-problem-json.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · AGPL-3.0</sub></p>
