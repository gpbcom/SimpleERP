# T1.26: Request status, notifications and votes, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)
- [UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [E-F25-14](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [🔀 FL-F25-05 Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10 Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [D432 DevOps agents coverage](../../specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md)
- [D482 F25 gaps and improvements](../../specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md)
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#requirement)
- [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
<!-- /ticket:specs -->

## Summary

T1.26 is planned as 15 tasks in 7 waves. All of the work is in backend/devops and erp_models.

- **Wave 1 (7 test-writers, K01-K07):** one per concern: the record models, the configuration and notice catalogue, the request and response models, the two repositories, the status service, the vote service, and the two routers. The router tests also raise the endpoint count in tests/api/test_app.py from 25 to 33.
- **Wave 2 (K08-K10):** the erp_models implementations. RequestStatus is extended with reason, title and changed_at. New models: RequestNotice, RequestVote, RequestWebhook, RequestStatusConfig, RequestNoticeCatalog, GithubRequestEvent, VoteCasting, RequestStatusQuery, RequestStatusItem and PublicRequest. Also the request_status section of conf/app.yaml and conf/catalogs/request-notices.yaml.
- **Wave 3 (K11):** the two append-only JSON lines repositories. RequestStatusRepository keeps each status change and also stores the notices and webhooks as named methods, as BudgetRepository does. RequestVoteRepository keeps the votes.
- **Wave 4 (K12):** RequestStatusService. It turns GitHub events into statuses, checks each change against the lifecycle and records the in-app and email notices in plain words with the AI disclosure, plus the "request status changed" webhook. It also covers the feature-factory offer, studying a request again, and each customer's own list.
- **Wave 5 (K13):** RequestVoteService. One vote per company, withdrawal, the anonymised public list, and studied again past the threshold of 25.
- **Wave 6 (K14):** RequestStatusRouter and RequestVoteRouter, the new administrator role, the problem answers, the wiring in AppFactory and the regenerated OpenAPI snapshot.
- **Wave 7 (K15):** the doc-writer updates the READMEs and graphs of backend/devops and backend/models.

The plan avoids T1.36's files, docs/technical/operations/devops.md and docs/technical/delivery/ci-cd-and-stages.md. It touches none of the shared files and puts no new Python file in a folder already at the limit of five; the new test folders hold at most five each. The specifications leave several points open, for example how GitHub events map to statuses, how notices and webhooks are delivered, and how the caller's company is known. Each one gets the most cautious option and is listed under assumptions.

## Assumptions

- The vote threshold is 25, as BR-F25-17 states; it is configurable, and no other value is set.
- Until F19 exists, the offer of the feature factory is made without a link to it, as the roadmap row says.
- The 'studied' status is in the roadmap row and the notifications page but not in the E-F25-09 lifecycle (Planned, Received, Shipped, Declined); the ticket delivers the statuses of the roadmap row.
- The design pages of docs/technical/ do not yet describe the DevOps service itself; the ticket follows the functional specifications for its behaviour.
- TICKET.md and PROGRESS.md already existed and were complete, so they were kept unchanged.
- The specifications do not say which GitHub event means which status. The mapping chosen: an issue opened gives received. The configurable label `studied` gives studied. A milestone named as a release (x.y.z, an optional leading v) gives planned for that release. An issue closed as not planned gives declined, with the maintainer's reason. A published release gives shipped for every request planned in that release. Other events change nothing.
- The status lifecycle is: received to studied, planned or declined; studied to planned or declined; planned to another release, shipped or declined; declined to studied (studied again after votes); shipped is final. E-F25-09's diagram (Planned to Received) is read together with the roadmap row's statuses, as TICKET.md's assumption says. The same event sent twice writes nothing. A GitHub event outside this lifecycle, or for an issue no intake record filed, is skipped with a log rather than refused, because GitHub resends events.
- A planned request must name its release (acceptance criterion 3), and a declined one its reason (acceptance criterion 2). The RequestStatus model enforces both.
- The request number is the USER ticket's GitHub issue number (E-F25-09 example #313). Its reporters are the intake records that filed that ticket. Records of the private-advisory and person routes never reach a status, a notice, a webhook or the customer's list (BR-F25-12).
- Notifications in the app and by email (notifications page) are written as notice records, one per recipient and channel, in an append-only file. The platform's channels deliver them. The recipient is the company and the reporter as the intake recorded them, and no email address is invented.
- The 'request status changed' webhook (integrations page) is written to an outbox file, one event per reporting company and change, and is delivered by the platform's webhooks (T5). This ticket sends nothing over HTTP.
- The plain words and the AI disclosure (BR-F25-09, BR-F25-01, CR-FR-056) are English sentences in backend/devops/conf/catalogs/request-notices.yaml, loaded by RequestNoticeCatalog. Translation is left to the front end of T1.35.
- 'Useful to one customer only' (BR-F25-10) means that every reporter and every voter of the request belongs to one company. A maintainer makes the offer through POST /v1/request-statuses/{request_id}/factory-offer. The offer declines the request with the catalogue's reason, so it stays public (BR-F25-17). It carries no price and no link until F19 exists.
- BR-F25-17 says 'passing 25 votes', so a request is studied again when its counted votes are strictly more than the configured threshold (26 with 25), and only while it is declined. The voters are told (UC-F25-24). A withdrawn vote stops counting, and its company may vote again.
- The caller's company comes from an X-SimpleERP-Company header set by the gateway, as the role comes from X-SimpleERP-Role. The closed service may not link the platform's AGPL context library (D388). RoleGuard gains the `administrator` role that UC-F25-14 and UC-F25-24 name. The GitHub events reach the service through a relay that calls with the maintainer role; checking GitHub's webhook signature is out of scope.
- The public list shows the USER ticket's title as the GitHub events carry it. The intake already sanitised that title of company and person names. The list's model has no company or person field.
- Statuses, notices, webhooks and votes are kept in append-only JSON lines files under data/, like the other stores of the closed service, until it has its database. The append-only status file is E-F25-09's audit of every change.
- RequestService's existing RequestItem (the maintainers' list) keeps its status as it is. The customer reads statuses through the new /v1/request-statuses routes. tests/api/openapi-before.json is regenerated because the routes are added.
- Six new routes take the cursor and limit paging of the existing lists, with a limit of at most 50, to meet the performance target (API calls 95 % within 300 ms).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | 7 of 7 |
| 2 | [K08](#k08), [K09](#k09), [K10](#k10) | 3 of 3 |
| 3 | [K11](#k11) | 1 of 1 |
| 4 | [K12](#k12) | 1 of 1 |
| 5 | [K13](#k13) | 1 of 1 |
| 6 | [K14](#k14) | 1 of 1 |
| 7 | [K15](#k15) | 1 of 1 |
| 8 | [K16](#k16) | 1 of 1 |
| 9 | [K17](#k17) | 1 of 1 |
| 10 | [K18](#k18) | 1 of 1 |
| 11 | [K19](#k19) | 1 of 1 |
| 12 | [K20](#k20) | 1 of 1 |
| 13 | [K21](#k21) | 1 of 1 |
| 14 | [K22](#k22) | 1 of 1 |
| 15 | [K23](#k23) | 1 of 1 |
| 16 | [K24](#k24) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests of the request status, notice, vote and webhook records | 🧪 test-writer | none | [K08](#k08) |
| 1 | [K02](#k02) Tests of the request status configuration and the notice catalogue | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K03](#k03) Tests of the GitHub event, vote casting, status query, status item and public request models | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K04](#k04) Tests of the request status and vote repositories | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K05](#k05) Tests of the request status service | 🧪 test-writer | none | [K12](#k12) |
| 1 | [K06](#k06) Tests of the request vote service | 🧪 test-writer | none | [K13](#k13) |
| 1 | [K07](#k07) Tests of the request status and request vote routes | 🧪 test-writer | none | [K14](#k14) |
| 2 | [K08](#k08) Request status, notice, vote and webhook records in erp_models | 🐍 implementer | [K01](#k01) | [K11](#k11), [K12](#k12), [K15](#k15) |
| 2 | [K09](#k09) Request status configuration, notice catalogue and their data files | 🐍 implementer | [K02](#k02) | [K12](#k12), [K15](#k15) |
| 2 | [K10](#k10) GitHub event, vote casting, status query, status item and public request models | 🐍 implementer | [K03](#k03) | [K12](#k12), [K15](#k15) |
| 3 | [K11](#k11) Request status and vote repositories | 🐍 implementer | [K04](#k04), [K08](#k08) | [K12](#k12), [K15](#k15) |
| 4 | [K12](#k12) Request status service: GitHub events, notices, webhooks and the feature-factory offer | 🐍 implementer | [K05](#k05), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11) | [K13](#k13), [K14](#k14), [K15](#k15) |
| 5 | [K13](#k13) Request vote service: one vote per company, withdrawal, public list and threshold | 🐍 implementer | [K06](#k06), [K12](#k12) | [K14](#k14), [K15](#k15) |
| 6 | [K14](#k14) Request status and request vote routes, wiring and problem answers | 🐍 implementer | [K07](#k07), [K12](#k12), [K13](#k13) | [K15](#k15) |
| 7 | [K15](#k15) READMEs and graphs of backend/devops and backend/models | 📝 doc-writer | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | [K16](#k16) |
| 8 | [K16](#k16) One shared paging base, clock and company provider in devops | 🐍 implementer | [K15](#k15) | [K17](#k17) |
| 9 | [K17](#k17) Shared page builder, no logger passed, idempotent factory offer | 🐍 implementer | [K16](#k16) | [K18](#k18), [K19](#k19) |
| 10 | [K18](#k18) README states the outbox, not sent email | 📝 doc-writer | [K17](#k17) | none |
| 11 | [K19](#k19) Shared list and GitHub read helpers in the service bases | 🐍 implementer | [K17](#k17) | [K20](#k20), [K21](#k21) |
| 12 | [K20](#k20) README names the shared bases | 📝 doc-writer | [K19](#k19) | none |
| 13 | [K21](#k21) One reporter loop, no logger passed in AppFactory, an empty VIEWS refused | 🐍 implementer | [K19](#k19) | [K22](#k22) |
| 14 | [K22](#k22) Request routers grouped in api/v1/request | 🐍 implementer | [K21](#k21) | [K23](#k23) |
| 15 | [K23](#k23) Docs and D582 name the grouped request routers | 📝 doc-writer | [K22](#k22) | [K24](#k24) |
| 16 | [K24](#k24) No logger passed when a class is built in devops | 🐍 implementer | [K23](#k23) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests of the request status, notice, vote and webhook records"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests of the request status configuration and the notice catalogue"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests of the GitHub event, vote casting, status query, status item and public request models"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests of the request status and vote repositories"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests of the request status service"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests of the request vote service"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests of the request status and request vote routes"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K08["K08 · 🐍 implementer<br/>Request status, notice, vote and webhook records in erp_models"]:::implementer
    K09["K09 · 🐍 implementer<br/>Request status configuration, notice catalogue and their data files"]:::implementer
    K10["K10 · 🐍 implementer<br/>GitHub event, vote casting, status query, status item and public request models"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🐍 implementer<br/>Request status and vote repositories"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K12["K12 · 🐍 implementer<br/>Request status service: GitHub events, notices, webhooks and the feature-factory offer"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Request vote service: one vote per company, withdrawal, public list and threshold"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K14["K14 · 🐍 implementer<br/>Request status and request vote routes, wiring and problem answers"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K15["K15 · 📝 doc-writer<br/>READMEs and graphs of backend/devops and backend/models"]:::doc_writer
  end
  subgraph W8["Wave 8"]
    direction TB
    K16["K16 · 🐍 implementer<br/>One shared paging base, clock and company provider in devops"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K17["K17 · 🐍 implementer<br/>Shared page builder, no logger passed, idempotent factory offer"]:::implementer
  end
  subgraph W10["Wave 10"]
    direction TB
    K18["K18 · 📝 doc-writer<br/>README states the outbox, not sent email"]:::doc_writer
  end
  subgraph W11["Wave 11"]
    direction TB
    K19["K19 · 🐍 implementer<br/>Shared list and GitHub read helpers in the service bases"]:::implementer
  end
  subgraph W12["Wave 12"]
    direction TB
    K20["K20 · 📝 doc-writer<br/>README names the shared bases"]:::doc_writer
  end
  subgraph W13["Wave 13"]
    direction TB
    K21["K21 · 🐍 implementer<br/>One reporter loop, no logger passed in AppFactory, an empty VIEWS refused"]:::implementer
  end
  subgraph W14["Wave 14"]
    direction TB
    K22["K22 · 🐍 implementer<br/>Request routers grouped in api/v1/request"]:::implementer
  end
  subgraph W15["Wave 15"]
    direction TB
    K23["K23 · 📝 doc-writer<br/>Docs and D582 name the grouped request routers"]:::doc_writer
  end
  subgraph W16["Wave 16"]
    direction TB
    K24["K24 · 🐍 implementer<br/>No logger passed when a class is built in devops"]:::implementer
  end
  K01 --> K08
  K02 --> K09
  K03 --> K10
  K04 --> K11
  K08 --> K11
  K05 --> K12
  K08 --> K12
  K09 --> K12
  K10 --> K12
  K11 --> K12
  K06 --> K13
  K12 --> K13
  K07 --> K14
  K12 --> K14
  K13 --> K14
  K08 --> K15
  K09 --> K15
  K10 --> K15
  K11 --> K15
  K12 --> K15
  K13 --> K15
  K14 --> K15
  K15 --> K16
  K16 --> K17
  K17 --> K18
  K17 --> K19
  K19 --> K20
  K19 --> K21
  K21 --> K22
  K22 --> K23
  K23 --> K24
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests of the request status, notice, vote and webhook records

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K08](#k08) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/records/request/test_status.py`
- `backend/models/tests/records/request/notice/test_notice.py`
- `backend/models/tests/records/request/notice/test_enums.py`
- `backend/models/tests/records/request/vote/test_vote.py`
- `backend/models/tests/records/request/vote/test_enums.py`
- `backend/models/tests/records/request/webhook/test_webhook.py`
- `backend/models/tests/records/request/webhook/test_enums.py`

**Done when:** The seven test files exist and `uv run ruff check backend/models/tests/records/request` passes. `uv run --package erp-models pytest backend/models/tests/records/request -n 2` fails only because the modules and fields of the interface are not written yet (ImportError or the new-field assertions), never on a test's own error.

**Brief:**

Write the tests of the erp_models records that T1.26 adds or extends, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- Rewrite backend/models/tests/records/request/test_status.py for the extended RequestStatus. Cover the three new fields, the frozen model, the planned-without-release rule, the declined-without-reason rule and the existing shipped-without-release rule.
- Write one Test&lt;Model> class per new model (RequestNotice, RequestVote, RequestWebhook). Each class has the six tests AGENT.md requires: test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip.
- Add one TestEnums class per new enums.py.
- Assert the specific exception with pytest.raises, and use parametrize for the bad values of one behaviour: bool for a number, empty or blank strings, a naive datetime, an unknown enum value.
- Follow AGENT.md, Tests: no __init__.py, no docstrings, no import comments, no mocks.

The interface below is pinned: the implementer of K08 writes exactly these names.

Interface (the tests and the code meet on it): Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra="forbid", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises that field's exception.

Validator rules for every model:
- None becomes the default.
- bool is refused where an int is expected.
- Strings are stripped, and an empty string is refused.
- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.
- An enum field accepts the enum or its value.
- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.

1. erp_models.records.request.status.RequestStatus (existing file, extended)
- ClassVars:
  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+") (existing)
  - REQUEST_MIN: int = 1 (existing)
  - REASON_LENGTH_MAX: int = 500
  - TITLE_LENGTH_MAX: int = 200
- model_config = ConfigDict(extra="forbid", frozen=True)
- Fields:
  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.
  - status: RequestState, from erp_models.records.request.enums (RECEIVED "received", STUDIED "studied", PLANNED "planned", SHIPPED "shipped", DECLINED "declined"). Raises SERequestStatusInvalidStatus.
  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.
  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.
  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.
  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.
- @model_validator(mode="after") rules:
  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).
  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.
  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.
- Exceptions:
  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.
  - SEInvalidRequestStatusException(Exception) comes first.
  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.

2. erp_models.records.request.notice.enums
- NoticeChannel(StrEnum), @unique: APP = "app", EMAIL = "email".
- NoticeKind(StrEnum), @unique: FACTORY_OFFER = "factory-offer", SHIPPED = "shipped", STATUS_CHANGED = "status-changed", STUDIED_AGAIN = "studied-again".

erp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.
- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.
- Fields:
  - request: int, at least REQUEST_MIN.
  - company: str: the company told.
  - reporter: Optional[str] = None: the person told, None for a voting company.
  - channel: NoticeChannel.
  - kind: NoticeKind.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.
  - ai_disclosed: bool = True, only a bool.
  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.
  - created_at: datetime, required and timezone-aware.
- Exceptions:
  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.
  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.

3. erp_models.records.request.vote.enums
- VoteState(StrEnum), @unique: COUNTED = "counted", WITHDRAWN = "withdrawn".

erp_models.records.request.vote.vote.RequestVote (E-F25-14)
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - request: int, at least REQUEST_MIN.
  - company: str: the voting company, never shown publicly.
  - voted_at: datetime, timezone-aware.
  - state: VoteState = VoteState.COUNTED.
- Exceptions:
  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.
  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.

4. erp_models.records.request.webhook.enums
- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = "request-status-changed".

erp_models.records.request.webhook.webhook.RequestWebhook: one "request status changed" event for one reporting company.
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.
  - request: int, at least REQUEST_MIN.
  - company: str.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - occurred_at: datetime, timezone-aware.
- Exceptions:
  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.
  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.

### <a id="k02"></a>K02: Tests of the request status configuration and the notice catalogue

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/configuration/request/status_config/test_status_config.py`
- `backend/models/tests/configuration/platform/devops_config/test_devops_config.py`
- `backend/models/tests/catalogs/request/notice_catalog/test_notice_catalog.py`

**Done when:** The three test files exist and `uv run ruff check backend/models/tests/configuration backend/models/tests/catalogs` passes. `uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/catalogs/request -n 2` fails only on the modules and the field the interface pins and K09 has not written yet.

**Brief:**

Write the tests of the configuration section and of the notice catalogue of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: BR-F25-17 (the vote threshold is configurable, 25 by default: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-09 (plain words: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01 (the AI is disclosed: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- TestRequestStatusConfig: the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip), plus the distinct-paths rule and a threshold of 0 refused.
- Extend test_devops_config.py with the request_status section: its default, a mapping accepted, a non-mapping refused with SEDevOpsConfigInvalidRequestStatus. Keep every existing test.
- TestRequestNoticeCatalog:
  - the six model tests;
  - load() from a YAML file in tmp_path, and a missing or broken file raising SERequestNoticeCatalogUnreadable;
  - a missing or extra key refused with SERequestNoticeCatalogInvalidTexts;
  - text() replacing {release} and {reason} and ending with ai_disclosure;
  - text() of an unknown key refused.
- These tests must not read the service's conf folder.
- Follow AGENT.md, Tests.

The interface below is pinned for K09.

Interface (the tests and the code meet on it): Package erp_models. Validator rules for every model:
- Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises its own exception.
- None becomes the default.
- bool is refused for an int.
- Strings are stripped, and an empty string is refused.
- Each model base exception subclasses Exception.

1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)
- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = ".jsonl", CATALOG_SUFFIX: str = ".yaml".
- model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)
- Fields:
  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.
  - studied_label: str = "studied": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.
  - statuses_path: str = "data/request-statuses.jsonl". Raises SERequestStatusConfigInvalidStatusesPath.
  - notices_path: str = "data/request-notices.jsonl". Raises SERequestStatusConfigInvalidNoticesPath.
  - webhooks_path: str = "data/request-webhooks.jsonl". Raises SERequestStatusConfigInvalidWebhooksPath.
  - votes_path: str = "data/request-votes.jsonl". Raises SERequestStatusConfigInvalidVotesPath.
  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.
  - notice_catalog_path: str = "conf/catalogs/request-notices.yaml", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.
- @model_validator(mode="after"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.
- Exceptions:
  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.
  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.

2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:
- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description="The settings of the request statuses, notices and votes.")
- validate_request_status(mode="before"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.
- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.

3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)
- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.
- ClassVars:
  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable
  - KEYS: Tuple[str, ...] = ("received", "studied", "planned", "shipped", "declined", "studied-again", "factory-offer", "factory-offer-reason")
  - RELEASE_PLACEHOLDER: str = "{release}"
  - REASON_PLACEHOLDER: str = "{reason}"
- Fields:
  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.
  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.
- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str
  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.
  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.
- Exceptions:
  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.
  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.

4. Data files of backend/devops:
- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.
- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.

### <a id="k03"></a>K03: Tests of the GitHub event, vote casting, status query, status item and public request models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/schema/requests/request/github_event/test_github_event.py`
- `backend/models/tests/schema/requests/request/github_event/test_enums.py`
- `backend/models/tests/schema/requests/request/vote_casting/test_vote_casting.py`
- `backend/models/tests/schema/requests/request/status_query/test_status_query.py`
- `backend/models/tests/schema/responses/request/status_item/test_status_item.py`
- `backend/models/tests/schema/responses/request/public_request/test_public_request.py`

**Done when:** The six test files exist and `uv run ruff check backend/models/tests/schema` passes. `uv run --package erp-models pytest backend/models/tests/schema/requests/request backend/models/tests/schema/responses/request -n 2` fails only on the modules K10 has not written yet.

**Brief:**

Write the tests of the request and response models of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- Write one Test&lt;Model> class per model with the six model tests of AGENT.md.
- Also cover these cases:
  - GitHub's "not_planned" is read as GithubStateReason.NOT_PLANNED;
  - a release "v3.4.0" is read as "3.4.0";
  - the two missing-field rules of GithubRequestEvent;
  - the limit bounds of RequestStatusQuery;
  - PublicRequest has no company or person field: model_fields holds none of "company", "reporter", "companies", and such a key is refused as unknown (acceptance criterion 6).
- Write TestEnums for github_event/enums.py.
- Follow AGENT.md, Tests.

The interface below is pinned for K10.

Interface (the tests and the code meet on it): Package erp_models. Every model has model_config = ConfigDict(extra="forbid", frozen=True) and a Field(description=...) on every field.

Validator rules for every model:
- Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises its own exception.
- None becomes the default.
- bool is refused for an int.
- Strings are stripped, and an empty string is refused.
- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.
- An enum field accepts the enum or its value.
- Each model base exception subclasses Exception.

1. erp_models.schema.requests.request.github_event.enums
- GithubEventAction(StrEnum), @unique: CLOSED = "closed", LABELED = "labeled", MILESTONED = "milestoned", OPENED = "opened", PUBLISHED = "published".
- GithubStateReason(StrEnum), @unique: COMPLETED = "completed", NOT_PLANNED = "not-planned".

erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.
- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = "v".
- Fields:
  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.
  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.
  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.
  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.
  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.
  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so "not_planned" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.
  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.
  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.
  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.
- @model_validator(mode="after") rules:
  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.
  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.
- Exceptions:
  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.
  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.

2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.
  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.
- Exceptions:
  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.
  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.

3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery
- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.
- Fields:
  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.
  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.
  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.
- Exceptions:
  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.
  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.

4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - reference: str: the submission identifier.
  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.
  - kind: RequestKind, from erp_models.records.request.enums.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - changed_at: Optional[datetime] = None, timezone-aware.
- Exceptions:
  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.
  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.

5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).
- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.
- Fields:
  - request: int, at least REQUEST_MIN.
  - title: Optional[str] = None.
  - reason: str.
  - votes: int, VOTES_MIN or more.
  - voted: bool = False, only a bool: whether the caller's company voted.
  - declined_at: datetime, timezone-aware.
- **It has no company and no person field.**
- Exceptions:
  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.
  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes.

### <a id="k04"></a>K04: Tests of the request status and vote repositories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/status/conftest.py`
- `backend/devops/tests/storage/request/status/test_statuses.py`
- `backend/devops/tests/storage/request/status/test_notices_and_webhooks.py`
- `backend/devops/tests/storage/request/status/test_failures.py`
- `backend/devops/tests/storage/request/status/test_unsupported_operations.py`
- `backend/devops/tests/storage/request/vote/conftest.py`
- `backend/devops/tests/storage/request/vote/test_votes.py`
- `backend/devops/tests/storage/request/vote/test_failures.py`
- `backend/devops/tests/storage/request/vote/test_unsupported_operations.py`

**Done when:** The nine files exist and `uv run ruff check backend/devops/tests/storage/request` passes. `uv run --package devops pytest backend/devops/tests/storage/request/status backend/devops/tests/storage/request/vote -n 2` fails only on the modules K08 and K11 have not written yet.

**Brief:**

Write the tests of the two repositories of T1.26 in backend/devops, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 (every change audited: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (one vote per company, counted then withdrawn: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the repository layout (docs/technical/architecture/repository-layout.md, D438 docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- Use real files in tmp_path, never mocks. Each conftest.py builds the repository on tmp_path files.
- Model the tests on backend/devops/tests/storage/spend/budget/budget/.
- Cover:
  - append and read-last;
  - the history oldest first;
  - list_latest ordering;
  - notices filtered by company and channel, newest first;
  - webhooks per request;
  - a vote withdrawn then cast again;
  - list giving only counted votes, one per company;
  - a damaged line raising the record's unreadable error;
  - update and delete raising SEOperationNotSupportedError;
  - no company, reporter, reason or text in the captured logs. The helper backend/devops/tests/support/logs/log_capture.py may be used.
- Keep at most five Python test files a folder, conftest.py aside (AGENT.md, File shape).

The interface below is pinned for K11.

Interface (the tests and the code meet on it): These are the erp_models models the repositories store. Each one is frozen, with extra="forbid", and is written as one JSON line with model_dump_json().
- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.
- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP "app", EMAIL "email") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.
- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.
- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED "counted", WITHDRAWN "withdrawn") is in erp_models.records.request.vote.enums.
- NoPayload is erp_models.base.no_payload.NoPayload.
- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported("update") or self._unsupported("delete").

1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])
- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).
- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.
- Status changes:
  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.
  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.
  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.
  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.
  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.
  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).
- Notices:
  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.
  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).
- Webhooks:
  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.
  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.
- Errors:
  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.
  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.
  - A missing file reads as empty.
- Exceptions:
  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.
  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.
  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.

2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])
- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None
- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.
- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.
- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.
- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.
- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.
- Exceptions:
  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.
  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.
  - Re-exported by erp_devops.storage.request.exceptions.

Both repositories:
- The blocking file work runs through asyncio.to_thread.
- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**

PLANNED and SHIPPED statuses take a release of three dotted numbers, such as "1.0.0": RequestStatus refuses "1.0".

### <a id="k05"></a>K05: Tests of the request status service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/status/conftest.py`
- `backend/devops/tests/service/request/status/test_changes.py`
- `backend/devops/tests/service/request/status/test_github_events.py`
- `backend/devops/tests/service/request/status/test_notices.py`
- `backend/devops/tests/service/request/status/test_factory_offer.py`
- `backend/devops/tests/service/request/status/test_reads.py`
- `backend/devops/tests/service/request/status/seeding/seeding.py`

**Done when:** The six files exist and `uv run ruff check backend/devops/tests/service/request/status` passes. `uv run --package devops pytest backend/devops/tests/service/request/status -n 2` fails only on the modules K08 to K12 have not written yet.

**Brief:**

Write the tests of RequestStatusService, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).

Acceptance criteria to cover:
- 1: each status change notifies the reporter in the app and by email, in plain words, with the AI disclosed.
- 2: a declined request shows its reason.
- 3: a planned request shows its release.
- 4: a shipped request tells the owner and the voters.
- 5: the feature-factory offer for a request of one company, refused for two.
- 9: a customer lists only its own requests.
- 10: the webhook is written on each change.

Also cover:
- the transitions table, with a refused jump such as SHIPPED to RECEIVED;
- replayed events writing nothing;
- the GitHub event mapping, including skipped labels, milestones that are not releases and unknown issues;
- private routes never read;
- cursor paging and a bad cursor;
- update and delete unsupported;
- in test_notices.py, that backend/devops/conf/catalogs/request-notices.yaml loads as a RequestNoticeCatalog.

How to write them:
- In conftest.py, build real repositories on tmp_path and a catalogue YAML in tmp_path.
- Seed intake records with erp_devops.storage.request.request.RequestRepository.create(IntakeRecord(...)), with route public-issue and ticket_number set.
- Use backend/devops/tests/support/triage/fixed_clock.py (FixedClock(moment).now) as the clock.
- No mocks. At most five test files in the folder, conftest.py aside.

The interface below is pinned for K12.

Interface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])

Base and models:
- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).
- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.
- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.
- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.
- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.
- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.
- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.
- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].
- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = "studied", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.
- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.
- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).

Repositories:
- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).
- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.
- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].

ClassVars:
- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}
- CURSOR_PREFIX: str = "o"
- CURSOR_PATTERN: re.Pattern[str] = re.compile(r"o[0-9]{1,9}")
- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)

Constructor:
- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
- Defaults:
  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))
  - RequestVoteRepository(Path(config.votes_path))
  - RequestRepository(Path(intake.records_dir))
  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))
  - clock None means datetime.now(UTC).

Reporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).

async def create(self, payload: RequestStatus) -> RequestStatus
- current is the last change of payload.request, or RECEIVED when there is none.
- No reporter raises SERequestStatusUnknownRequestError.
- The same status and release as the last change returns that change and writes nothing.
- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.
- A payload without a title takes the last change's title.
- What it writes:
  - the change;
  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;
  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;
  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text("shipped", release);
  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text("studied-again").
- Returns the stored change.

async def record(self, event: GithubRequestEvent) -> List[RequestStatus]
- Returns the changes made, possibly none.
- Mapping:
  - OPENED gives RECEIVED.
  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.
  - MILESTONED gives PLANNED when the milestone, with one leading "v" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.
  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.
  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.
- changed_at = event.occurred_at and title = event.title.
- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.

async def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)
- No reporter raises SERequestStatusUnknownRequestError.
- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.
- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts["factory-offer-reason"], changed_at = clock)).
- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text("factory-offer") and factory_link None until F19 exists.
- Returns those notices.

Other public methods:
- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).
- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.
- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.
- async def list(self, query: RequestStatusQuery) -> ListPage
  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).
  - Items are RequestStatusItem.model_dump(mode="json"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).
  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.
  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).
- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode="json"), paged the same way.
- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.
- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.

Errors:
- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.
- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.

**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**

### <a id="k06"></a>K06: Tests of the request vote service

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/vote/conftest.py`
- `backend/devops/tests/service/request/vote/test_casting.py`
- `backend/devops/tests/service/request/vote/test_threshold.py`
- `backend/devops/tests/service/request/vote/test_withdrawal.py`
- `backend/devops/tests/service/request/vote/test_public_list.py`
- `backend/devops/tests/service/request/vote/test_unsupported_operations.py`
- `backend/devops/tests/service/request/vote/support/decliner.py`

**Done when:** The six files exist and `uv run ruff check backend/devops/tests/service/request/vote` passes. `uv run --package devops pytest backend/devops/tests/service/request/vote -n 2` fails only on the modules K08 to K13 have not written yet.

**Brief:**

Write the tests of RequestVoteService, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), UC-F25-15 (voters told when it ships: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).

Acceptance criteria to cover:
- 6: the public list of declined requests shows no company or person name. Assert that no item key is company or reporter, and that the seeded company and reporter strings appear nowhere in the dumped page.
- 7: a second vote of the same company is refused with SERequestVoteDuplicateError.
- 8: 26 votes with a threshold of 25 make the request studied again, and 25 votes leave it declined. The voters get a STUDIED_AGAIN notice.

Also cover:
- a vote on a request that is not declined, refused with SERequestVoteNotPublicError;
- a withdrawal, and a company voting again after it;
- withdrawing with no vote, refused with SERequestVoteNotFoundError;
- the voted flag;
- cursor paging;
- update unsupported.

How to write them:
- In conftest.py, build a RequestStatusService on tmp_path repositories with a catalogue YAML in tmp_path, seed intake records (public-issue route, ticket_number set) and decline a request through RequestStatusService.create.
- Build the RequestVoteService with statuses= that service and a FixedClock (backend/devops/tests/support/triage/fixed_clock.py).
- No mocks. At most five test files, conftest.py aside.

The interface below is pinned for K13.

Interface (the tests and the code meet on it): erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])

Base and models:
- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).
- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.
- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.
- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.
- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.
- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.
- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).
- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.

erp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):
- async get(request: int) -> Optional[RequestStatus]
- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.
- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.
- async create(payload: RequestStatus) -> RequestStatus

ClassVars: CURSOR_PREFIX: str = "o", CURSOR_PATTERN: re.Pattern[str] = re.compile(r"o[0-9]{1,9}").

Constructor:
- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).

async def create(self, payload: VoteCasting) -> RequestVote
- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.
- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.
- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).
- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.
- Returns the vote.

Other public methods:
- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.
- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.
- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported("update"), that is SEOperationNotSupportedError.
- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).
  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.
  - Items are PublicRequest.model_dump(mode="json"), with no company or person in any item.
  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.
  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).

Errors:
- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.
- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.

**No company is logged: only request numbers and counts.**

### <a id="k07"></a>K07: Tests of the request status and request vote routes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/request/status/conftest.py`
- `backend/devops/tests/api/v1/request/status/test_events.py`
- `backend/devops/tests/api/v1/request/status/test_reads.py`
- `backend/devops/tests/api/v1/request/status/test_factory_offer.py`
- `backend/devops/tests/api/v1/request/vote/conftest.py`
- `backend/devops/tests/api/v1/request/vote/test_votes.py`
- `backend/devops/tests/api/v1/request/vote/test_public.py`
- `backend/devops/tests/api/test_app.py`
- `backend/devops/tests/api/v1/request/status/seeder.py`

**Done when:** The eight files exist and `uv run ruff check backend/devops/tests/api` passes. `uv run --package devops pytest backend/devops/tests/api/v1/request_status backend/devops/tests/api/v1/request_vote backend/devops/tests/api/test_app.py -n 2` fails only on the routes and modules that K08 to K14 have not written yet.

**Brief:**

Write the HTTP tests of the routes of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the performance requirement (docs/specs/05-non-functional/performance.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- In each conftest.py, build the application with AppFactory(DevOpsConfig(...)).build(). Point intake.records_dir and every request_status path at tmp_path files, keep notice_catalog_path at its default (the service folder's catalogue, found by AppFactory), and use fastapi.testclient.TestClient.
- Seed intake records with erp_devops.storage.request.request.RequestRepository.create(IntakeRecord(...)), with route public-issue and ticket_number set.
- Model the tests on backend/devops/tests/api/v1/budget/.
- Cover, through HTTP:
  - acceptance criteria 1 to 10 end to end: an event posted, the caller's notices listed, the declined reason and the planned release read, shipped notices, the factory offer, the anonymised public list, a duplicate vote answered 409, 26 votes with the threshold 25 giving studied, only own requests, webhooks written in the webhooks file;
  - roles refused with 403, and a missing company header refused with 403;
  - another company's request answered 404;
  - a bad event answered 422 naming the field;
  - a vote body with another key answered 422.
- In backend/devops/tests/api/test_app.py, change only:
  - the endpoint count of test_every_endpoint_function_is_a_coroutine_function, from 25 to 33;
  - add a parametrized test that the OpenAPI document lists /v1/request-statuses/github-events, /v1/request-statuses, /v1/request-statuses/notices, /v1/request-statuses/{request_id}, /v1/request-statuses/{request_id}/factory-offer, /v1/request-votes, /v1/request-votes/public and /v1/request-votes/{request_id}.
- No mocks. Follow AGENT.md, Tests.

The interface below is pinned for K14.

Interface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = "administrator". It sits beside HEADER = "X-SimpleERP-Role", MAINTAINER = "maintainer", HOSTING_ENGINEER = "hosting-engineer" and OWNER = "owner". A missing or unknown role answers 403.

erp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)
- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.
- ClassVars:
  - COMPANY_HEADER: str = "X-SimpleERP-Company"
  - PREFIX: str = "/v1/request-statuses"
  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)
  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)
  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None
- @property def router(self) -> APIRouter: tags=["Request statuses"], with the routes added in this order:
  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode="json").
  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.
  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.
  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.
  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.
- Endpoints:
  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]
  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem
  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse
- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.

erp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)
- ClassVars:
  - COMPANY_HEADER: str = "X-SimpleERP-Company"
  - PREFIX: str = "/v1/request-votes"
  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
  - BODY_KEYS: Tuple[str, ...] = ("request_id",)
- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None
- @property def router(self) -> APIRouter: tags=["Request votes"], with the routes added in this order:
  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.
  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {"request_id": int}, and any other key answers 422. 201 with {"request_id": int, "state": "counted", "voted_at": ISO text}, never the company.
  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.
- Endpoints:
  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse
  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response

Services called, each with its errors:
- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.
- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.
- All of these errors are re-exported by erp_devops.service.request.exceptions.

Problem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:
- ANSWERS map these to the code ProblemHandler.REQUEST_CODE ("DEVOPS-REQUEST-01"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.
- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.
- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.

erp_devops.api.app.AppFactory.build():
- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);
- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);
- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;
- adds the TAGS {"name": "Request statuses", ...} and {"name": "Request votes", ...}.
- The application then serves 33 endpoints, every one an async def.

### <a id="k08"></a>K08: Request status, notice, vote and webhook records in erp_models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K11](#k11), [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/records/request/status.py`
- `backend/models/src/erp_models/records/request/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/exceptions/request_status_exceptions.py`
- `backend/models/src/erp_models/records/request/notice/__init__.py`
- `backend/models/src/erp_models/records/request/notice/notice.py`
- `backend/models/src/erp_models/records/request/notice/enums.py`
- `backend/models/src/erp_models/records/request/notice/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/notice/exceptions/request_notice_exceptions.py`
- `backend/models/src/erp_models/records/request/vote/__init__.py`
- `backend/models/src/erp_models/records/request/vote/vote.py`
- `backend/models/src/erp_models/records/request/vote/enums.py`
- `backend/models/src/erp_models/records/request/vote/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/vote/exceptions/request_vote_exceptions.py`
- `backend/models/src/erp_models/records/request/webhook/__init__.py`
- `backend/models/src/erp_models/records/request/webhook/webhook.py`
- `backend/models/src/erp_models/records/request/webhook/enums.py`
- `backend/models/src/erp_models/records/request/webhook/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/records/request -n 2` passes, `uv run ruff check backend/models` passes, `uv run mypy backend/models/src` passes, and `uv run pytest tests/conventions -n 2` passes on the new files.

**Brief:**

Write the records of T1.26 in erp_models so that K01's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 and the models library (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).

What to do:
- Extend records/request/status.py. RequestStatus has no importer outside its test.
- Add the notice/, vote/ and webhook/ entity folders, each with its model file, its enums.py and its exceptions/ package.
- Follow AGENT.md: Pydantic models, File shape, Exceptions and Docstrings. That means one class a file, enums sorted by name in enums.py, model exceptions in exceptions/&lt;model>_exceptions.py with the base first, a sorted __all__ in exceptions/__init__.py, a Google docstring on every class and method, no logging in models, and messages "Invalid &lt;field>: {value!r}." then "Must be ..." with the # noqa: E501 line form.
- Copy the validator style of the existing records/request/status.py and records/request/intake_record/intake_record.py.
- Do not edit backend/models/importers.yaml: the integration redraws it.

Interface (the tests and the code meet on it): Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra="forbid", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises that field's exception.

Validator rules for every model:
- None becomes the default.
- bool is refused where an int is expected.
- Strings are stripped, and an empty string is refused.
- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.
- An enum field accepts the enum or its value.
- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.

1. erp_models.records.request.status.RequestStatus (existing file, extended)
- ClassVars:
  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r"[0-9]+\.[0-9]+\.[0-9]+") (existing)
  - REQUEST_MIN: int = 1 (existing)
  - REASON_LENGTH_MAX: int = 500
  - TITLE_LENGTH_MAX: int = 200
- model_config = ConfigDict(extra="forbid", frozen=True)
- Fields:
  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.
  - status: RequestState, from erp_models.records.request.enums (RECEIVED "received", STUDIED "studied", PLANNED "planned", SHIPPED "shipped", DECLINED "declined"). Raises SERequestStatusInvalidStatus.
  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.
  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.
  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.
  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.
- @model_validator(mode="after") rules:
  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).
  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.
  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.
- Exceptions:
  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.
  - SEInvalidRequestStatusException(Exception) comes first.
  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.

2. erp_models.records.request.notice.enums
- NoticeChannel(StrEnum), @unique: APP = "app", EMAIL = "email".
- NoticeKind(StrEnum), @unique: FACTORY_OFFER = "factory-offer", SHIPPED = "shipped", STATUS_CHANGED = "status-changed", STUDIED_AGAIN = "studied-again".

erp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.
- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.
- Fields:
  - request: int, at least REQUEST_MIN.
  - company: str: the company told.
  - reporter: Optional[str] = None: the person told, None for a voting company.
  - channel: NoticeChannel.
  - kind: NoticeKind.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.
  - ai_disclosed: bool = True, only a bool.
  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.
  - created_at: datetime, required and timezone-aware.
- Exceptions:
  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.
  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.

3. erp_models.records.request.vote.enums
- VoteState(StrEnum), @unique: COUNTED = "counted", WITHDRAWN = "withdrawn".

erp_models.records.request.vote.vote.RequestVote (E-F25-14)
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - request: int, at least REQUEST_MIN.
  - company: str: the voting company, never shown publicly.
  - voted_at: datetime, timezone-aware.
  - state: VoteState = VoteState.COUNTED.
- Exceptions:
  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.
  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.

4. erp_models.records.request.webhook.enums
- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = "request-status-changed".

erp_models.records.request.webhook.webhook.RequestWebhook: one "request status changed" event for one reporting company.
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.
  - request: int, at least REQUEST_MIN.
  - company: str.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - occurred_at: datetime, timezone-aware.
- Exceptions:
  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.
  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.

### <a id="k09"></a>K09: Request status configuration, notice catalogue and their data files

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K02](#k02) | [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/configuration/request/status_config/__init__.py`
- `backend/models/src/erp_models/configuration/request/status_config/status_config.py`
- `backend/models/src/erp_models/configuration/request/status_config/exceptions/__init__.py`
- `backend/models/src/erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py`
- `backend/models/src/erp_models/configuration/platform/devops_config/devops_config.py`
- `backend/models/src/erp_models/configuration/platform/devops_config/exceptions/__init__.py`
- `backend/models/src/erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py`
- `backend/models/src/erp_models/catalogs/request/notice_catalog/__init__.py`
- `backend/models/src/erp_models/catalogs/request/notice_catalog/notice_catalog.py`
- `backend/models/src/erp_models/catalogs/request/notice_catalog/exceptions/__init__.py`
- `backend/models/src/erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py`
- `backend/devops/conf/app.yaml`
- `backend/devops/conf/catalogs/request-notices.yaml`

**Done when:** `uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/catalogs -n 2` passes, `uv run --package devops pytest backend/devops/tests/conf -n 2` passes, `uv run ruff check backend/models` and `uv run mypy backend/models/src` pass, and `python3 -c "import yaml,sys; yaml.safe_load(open('backend/devops/conf/catalogs/request-notices.yaml', encoding='utf-8'))"` exits 0.

**Brief:**

Write the configuration section and the notice catalogue of T1.26, with their data files, so that K02's tests and backend/devops/tests/conf/test_app_yaml.py pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: BR-F25-17 (the vote threshold is configurable, 25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-09 (plain words: received, studied, planned, shipped, declined with the reason: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01 (the AI disclosed, CR-FR-056: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- Model RequestStatusConfig on erp_models.configuration.platform.store_config.store_config.StoreConfig.
- Model RequestNoticeCatalog on erp_models.catalogs.request.security_term_catalog.
- Add the request_status section to DevOpsConfig with its validator and exception.
- Write backend/devops/conf/app.yaml's request_status: section with every default written out. test_app_yaml.py requires the file's keys to be exactly DevOpsConfig's fields and every default written.
- Write backend/devops/conf/catalogs/request-notices.yaml with the eight texts and the AI disclosure, in short plain British English, kebab-case keys and no em dash:
  - "planned" names {release}, "shipped" names {release} and "declined" names {reason};
  - "factory-offer" offers the feature factory with no price and no link, since F19 does not exist yet;
  - "factory-offer-reason" is the reason a request offered to the factory is declined;
  - ai_disclosure says the notice is written by SimpleERP's DevOps agents, an AI.
- Follow AGENT.md: Pydantic models, Data and enums, Exceptions and Docstrings.
- Do not edit backend/models/importers.yaml.

Interface (the tests and the code meet on it): Package erp_models. Validator rules for every model:
- Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises its own exception.
- None becomes the default.
- bool is refused for an int.
- Strings are stripped, and an empty string is refused.
- Each model base exception subclasses Exception.

1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)
- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = ".jsonl", CATALOG_SUFFIX: str = ".yaml".
- model_config = ConfigDict(extra="forbid", validate_default=True, frozen=True)
- Fields:
  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.
  - studied_label: str = "studied": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.
  - statuses_path: str = "data/request-statuses.jsonl". Raises SERequestStatusConfigInvalidStatusesPath.
  - notices_path: str = "data/request-notices.jsonl". Raises SERequestStatusConfigInvalidNoticesPath.
  - webhooks_path: str = "data/request-webhooks.jsonl". Raises SERequestStatusConfigInvalidWebhooksPath.
  - votes_path: str = "data/request-votes.jsonl". Raises SERequestStatusConfigInvalidVotesPath.
  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.
  - notice_catalog_path: str = "conf/catalogs/request-notices.yaml", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.
- @model_validator(mode="after"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.
- Exceptions:
  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.
  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.

2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:
- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description="The settings of the request statuses, notices and votes.")
- validate_request_status(mode="before"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.
- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.

3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)
- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.
- ClassVars:
  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable
  - KEYS: Tuple[str, ...] = ("received", "studied", "planned", "shipped", "declined", "studied-again", "factory-offer", "factory-offer-reason")
  - RELEASE_PLACEHOLDER: str = "{release}"
  - REASON_PLACEHOLDER: str = "{reason}"
- Fields:
  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.
  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.
- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str
  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.
  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.
- Exceptions:
  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.
  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.

4. Data files of backend/devops:
- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.
- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.

### <a id="k10"></a>K10: GitHub event, vote casting, status query, status item and public request models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/schema/requests/request/github_event/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/github_event/github_event.py`
- `backend/models/src/erp_models/schema/requests/request/github_event/enums.py`
- `backend/models/src/erp_models/schema/requests/request/github_event/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/vote_casting/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/vote_casting/vote_casting.py`
- `backend/models/src/erp_models/schema/requests/request/vote_casting/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/status_query.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py`
- `backend/models/src/erp_models/schema/responses/request/status_item/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/status_item/status_item.py`
- `backend/models/src/erp_models/schema/responses/request/status_item/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py`
- `backend/models/src/erp_models/schema/responses/request/public_request/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/public_request/public_request.py`
- `backend/models/src/erp_models/schema/responses/request/public_request/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py`
- `tests/conventions/helpers.py`
- `tests/conventions/layouts/test_transition_removed.py`
- `tests/conventions/file_names/test_layer_name_scanner.py`
- `tests/conventions/file_names/layer_name_scanner.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/schema -n 2` passes, `uv run ruff check backend/models` and `uv run mypy backend/models/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files. tests/conventions/file_names passes with public_request.py and test_public_request.py listed in ENTITY_NAMED_FILES. uv run pytest tests/conventions/layouts tests/conventions/file_names passes.

**Brief:**

Write the request and response models of T1.26 in erp_models so that K03's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (no company or person name: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), D438 and the models library (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).

What to do:
- Model the files on schema/requests/request/triage_creation/ and schema/responses/request/item/.
- GithubStateReason's validator reads GitHub's snake value by replacing underscores with hyphens. Never write the snake literal in src, since values are kebab case (D583).
- PublicRequest must have no company or person field.
- Follow AGENT.md: Pydantic models, File shape, Exceptions and Docstrings.
- Do not edit backend/models/importers.yaml.
- K08 writes erp_models.records.request.status.RequestStatus.RELEASE_PATTERN, which this task imports; the pattern already exists on develop.

Interface (the tests and the code meet on it): Package erp_models. Every model has model_config = ConfigDict(extra="forbid", frozen=True) and a Field(description=...) on every field.

Validator rules for every model:
- Each field has its own @field_validator(mode="before"), named validate_&lt;field>, which raises its own exception.
- None becomes the default.
- bool is refused for an int.
- Strings are stripped, and an empty string is refused.
- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.
- An enum field accepts the enum or its value.
- Each model base exception subclasses Exception.

1. erp_models.schema.requests.request.github_event.enums
- GithubEventAction(StrEnum), @unique: CLOSED = "closed", LABELED = "labeled", MILESTONED = "milestoned", OPENED = "opened", PUBLISHED = "published".
- GithubStateReason(StrEnum), @unique: COMPLETED = "completed", NOT_PLANNED = "not-planned".

erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.
- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = "v".
- Fields:
  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.
  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.
  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.
  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.
  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.
  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so "not_planned" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.
  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.
  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.
  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.
- @model_validator(mode="after") rules:
  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.
  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.
- Exceptions:
  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.
  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.

2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.
  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.
- Exceptions:
  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.
  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.

3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery
- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.
- Fields:
  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.
  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.
  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.
- Exceptions:
  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.
  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.

4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).
- ClassVar: REQUEST_MIN: int = 1.
- Fields:
  - reference: str: the submission identifier.
  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.
  - kind: RequestKind, from erp_models.records.request.enums.
  - status: RequestState.
  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.
  - reason: Optional[str] = None.
  - changed_at: Optional[datetime] = None, timezone-aware.
- Exceptions:
  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.
  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.

5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).
- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.
- Fields:
  - request: int, at least REQUEST_MIN.
  - title: Optional[str] = None.
  - reason: str.
  - votes: int, VOTES_MIN or more.
  - voted: bool = False, only a bool: whether the caller's company voted.
  - declined_at: datetime, timezone-aware.
- **It has no company and no person field.**
- Exceptions:
  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.
  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes. Add the two entries of PublicRequest to ENTITY_NAMED_FILES in tests/conventions/helpers.py (D579), next to the bug_or_feature_request ones: "backend/models/src/erp_models/schema/responses/request/public_request/public_request.py": "PublicRequest" and "backend/models/tests/schema/responses/request/public_request/test_public_request.py": "PublicRequest".

Update the two tests that count the ENTITY_NAMED_FILES entries to the six entries: test_the_entity_named_files_are_the_four_of_d579 in tests/conventions/layouts/test_transition_removed.py (its ENTITY_FILES and its name) and test_the_listed_entities_default_to_the_helpers_constant in tests/conventions/file_names/test_layer_name_scanner.py (6, not 4).

Fix LayerNameScanner._singular in tests/conventions/file_names/layer_name_scanner.py: a name ending in "status" is already singular and stays as it is (request_status stays request_status), while "statuses" still becomes "status". Add a test of it in tests/conventions/file_names/test_layer_name_scanner.py, so that misnamed_routers accepts backend/devops/src/erp_devops/api/v1/request_status/request_status.py.

### <a id="k11"></a>K11: Request status and vote repositories

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K08](#k08) | [K12](#k12), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/status.py`
- `backend/devops/src/erp_devops/storage/request/vote.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/request_status_storage_errors.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/request_vote_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.

**Brief:**

Write the storage layer of T1.26 in backend/devops so that K04's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: E-F25-09 (every change audited: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- Model both repositories on erp_devops.storage.spend.budget.BudgetRepository: a JsonLinesRepository subclass, private parse helpers that raise the record's unreadable error, blocking work through asyncio.to_thread, and _unsupported for update and delete.
- The notices and webhooks are named methods of the status repository, as BudgetRepository keeps its notices (AGENT.md, "Every operation on one entity is in one class and one file").
- storage/request/ then holds three Python files and storage/request/exceptions/ three, within the limit of five.
- Follow AGENT.md: Layout, File shape, Logging (DEBUG and INFO through self.logger, ERROR before each raise, never a company, reporter, reason or text), Exceptions, Docstrings and Typing.

Interface (the tests and the code meet on it): These are the erp_models models the repositories store. Each one is frozen, with extra="forbid", and is written as one JSON line with model_dump_json().
- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.
- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP "app", EMAIL "email") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.
- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.
- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED "counted", WITHDRAWN "withdrawn") is in erp_models.records.request.vote.enums.
- NoPayload is erp_models.base.no_payload.NoPayload.
- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported("update") or self._unsupported("delete").

1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])
- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).
- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.
- Status changes:
  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.
  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.
  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.
  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.
  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.
  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).
- Notices:
  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.
  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).
- Webhooks:
  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.
  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.
- Errors:
  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.
  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.
  - A missing file reads as empty.
- Exceptions:
  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.
  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.
  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.

2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])
- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None
- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.
- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.
- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.
- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.
- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.
- Exceptions:
  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.
  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.
  - Re-exported by erp_devops.storage.request.exceptions.

Both repositories:
- The blocking file work runs through asyncio.to_thread.
- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**

### <a id="k12"></a>K12: Request status service: GitHub events, notices, webhooks and the feature-factory offer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K05](#k05), [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11) | [K13](#k13), [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/request/exceptions/request_status_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request/status -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.

**Brief:**

Write RequestStatusService in backend/devops so that K05's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D432 (docs/specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md).

What to do:
- Build the class the way erp_devops.service.request.request.RequestService and erp_devops.service.spend.budget.BudgetService are built: the repositories and catalogue as optional constructor arguments, the cursor helpers as private methods, and _unsupported for update and delete.
- service/request/ then holds three Python files, and service/request/exceptions/ four after this task (five after K13).
- Follow AGENT.md: Layout (service imports storage, never api), File shape (sync methods before async ones in each banner), Logging (never a company, reporter, reason, title or text, a WARNING for each skipped change, an ERROR before each raise), Exceptions, Docstrings and Typing.

Interface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])

Base and models:
- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).
- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.
- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.
- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.
- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.
- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.
- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.
- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].
- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = "studied", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.
- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.
- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).

Repositories:
- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).
- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.
- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].

ClassVars:
- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}
- CURSOR_PREFIX: str = "o"
- CURSOR_PATTERN: re.Pattern[str] = re.compile(r"o[0-9]{1,9}")
- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)

Constructor:
- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
- Defaults:
  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))
  - RequestVoteRepository(Path(config.votes_path))
  - RequestRepository(Path(intake.records_dir))
  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))
  - clock None means datetime.now(UTC).

Reporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).

async def create(self, payload: RequestStatus) -> RequestStatus
- current is the last change of payload.request, or RECEIVED when there is none.
- No reporter raises SERequestStatusUnknownRequestError.
- The same status and release as the last change returns that change and writes nothing.
- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.
- A payload without a title takes the last change's title.
- What it writes:
  - the change;
  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;
  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;
  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text("shipped", release);
  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text("studied-again").
- Returns the stored change.

async def record(self, event: GithubRequestEvent) -> List[RequestStatus]
- Returns the changes made, possibly none.
- Mapping:
  - OPENED gives RECEIVED.
  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.
  - MILESTONED gives PLANNED when the milestone, with one leading "v" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.
  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.
  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.
- changed_at = event.occurred_at and title = event.title.
- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.

async def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)
- No reporter raises SERequestStatusUnknownRequestError.
- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.
- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts["factory-offer-reason"], changed_at = clock)).
- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text("factory-offer") and factory_link None until F19 exists.
- Returns those notices.

Other public methods:
- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).
- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.
- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.
- async def list(self, query: RequestStatusQuery) -> ListPage
  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).
  - Items are RequestStatusItem.model_dump(mode="json"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).
  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.
  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).
- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode="json"), paged the same way.
- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.
- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.

Errors:
- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.
- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.

**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**

### <a id="k13"></a>K13: Request vote service: one vote per company, withdrawal, public list and threshold

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K06](#k06), [K12](#k12) | [K14](#k14), [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/vote.py`
- `backend/devops/src/erp_devops/service/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/request/exceptions/request_vote_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.

**Brief:**

Write RequestVoteService in backend/devops so that K06's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md).

What to do:
- The service builds the RequestStatusService it needs when it is given none (AGENT.md, "A service builds its own repositories, and the services it needs").
- Add the vote error family and its re-exports to erp_devops.service.request.exceptions, keeping K12's.
- service/request/exceptions/ then holds five Python files, the limit.
- Follow AGENT.md: Layout, File shape (sync methods before async ones), Logging (never a company, an ERROR before each raise), Exceptions, Docstrings and Typing.

Interface (the tests and the code meet on it): erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])

Base and models:
- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).
- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.
- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.
- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.
- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.
- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.
- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).
- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.

erp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):
- async get(request: int) -> Optional[RequestStatus]
- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.
- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.
- async create(payload: RequestStatus) -> RequestStatus

ClassVars: CURSOR_PREFIX: str = "o", CURSOR_PATTERN: re.Pattern[str] = re.compile(r"o[0-9]{1,9}").

Constructor:
- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None
- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).

async def create(self, payload: VoteCasting) -> RequestVote
- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.
- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.
- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).
- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.
- Returns the vote.

Other public methods:
- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.
- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.
- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported("update"), that is SEOperationNotSupportedError.
- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).
  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.
  - Items are PublicRequest.model_dump(mode="json"), with no company or person in any item.
  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.
  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).

Errors:
- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.
- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.

**No company is logged: only request numbers and counts.**

### <a id="k14"></a>K14: Request status and request vote routes, wiring and problem answers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K07](#k07), [K12](#k12), [K13](#k13) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request_status/__init__.py`
- `backend/devops/src/erp_devops/api/v1/request_status/request_status.py`
- `backend/devops/src/erp_devops/api/v1/request_vote/__init__.py`
- `backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py`
- `backend/devops/src/erp_devops/api/role_guard.py`
- `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/tests/api/openapi-before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes in full, including tests/api/test_app.py with 33 endpoints and tests/api/test_openapi.py. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Write the api layer of T1.26 in backend/devops so that K07's tests pass, with the whole devops suite still green. Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the performance requirement (docs/specs/05-non-functional/performance.md), D438 and the repository layout (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).

What to do:
- Write both routers as class routers on ResourceRouter, the way erp_devops.api.v1.budget.budget.BudgetsRouter is written: RoleGuard dependencies per route, add_api_route in the pinned order (/notices before /{request_id}), no business rule, and an INFO log in every endpoint.
- Each endpoint docstring follows BudgetsRouter: a Google docstring with no form feed line (\f), since tests/conventions/endpoints only allows a form feed in module-level endpoints.
- Add RoleGuard.ADMINISTRATOR.
- Add the problem answers to RunProblemHandler.
- Wire both services and routers in AppFactory.build(), passing the services rather than storing them on app.state, so that api/dependencies.py is unchanged and api imports no storage.
- Regenerate backend/devops/tests/api/openapi-before.json from the built application, as json.dumps(app.openapi(), indent=2, sort_keys=True) plus a final newline, so that tests/api/test_openapi.py passes.
- api/ keeps four Python files and api/exception_handlers/ four.
- Follow AGENT.md: Layout, File shape, Logging (never a company or a header value), Docstrings and Typing.

Interface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = "administrator". It sits beside HEADER = "X-SimpleERP-Role", MAINTAINER = "maintainer", HOSTING_ENGINEER = "hosting-engineer" and OWNER = "owner". A missing or unknown role answers 403.

erp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)
- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.
- ClassVars:
  - COMPANY_HEADER: str = "X-SimpleERP-Company"
  - PREFIX: str = "/v1/request-statuses"
  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)
  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)
  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None
- @property def router(self) -> APIRouter: tags=["Request statuses"], with the routes added in this order:
  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode="json").
  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.
  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.
  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.
  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.
- Endpoints:
  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]
  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem
  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse
- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.

erp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)
- ClassVars:
  - COMPANY_HEADER: str = "X-SimpleERP-Company"
  - PREFIX: str = "/v1/request-votes"
  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
  - BODY_KEYS: Tuple[str, ...] = ("request_id",)
- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None
- @property def router(self) -> APIRouter: tags=["Request votes"], with the routes added in this order:
  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.
  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {"request_id": int}, and any other key answers 422. 201 with {"request_id": int, "state": "counted", "voted_at": ISO text}, never the company.
  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.
- Endpoints:
  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage
  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse
  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response

Services called, each with its errors:
- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.
- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.
- All of these errors are re-exported by erp_devops.service.request.exceptions.

Problem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:
- ANSWERS map these to the code ProblemHandler.REQUEST_CODE ("DEVOPS-REQUEST-01"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.
- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.
- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.

erp_devops.api.app.AppFactory.build():
- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);
- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);
- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;
- adds the TAGS {"name": "Request statuses", ...} and {"name": "Request votes", ...}.
- The application then serves 33 endpoints, every one an async def.

### <a id="k15"></a>K15: READMEs and graphs of backend/devops and backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K08](#k08), [K09](#k09), [K10](#k10), [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/models/README.md`
- `backend/models/.graphify/graph.svg`
- `backend/models/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/models` print nothing.

**Brief:**

Update the READMEs of the two packages that T1.26 changes (TKT-29, the readme skill in .claude/skills/readme/). Ticket: docs/tickets/T1.26/TICKET.md.

Specifications applied: UC-F25-14, UC-F25-15, UC-F25-16, UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to write:
- backend/devops/README.md describes:
  - the request statuses computed from GitHub events;
  - the notices in the app and by email, with the AI disclosed;
  - the "request status changed" webhook outbox;
  - the feature-factory offer;
  - the public declined list and the votes with their threshold;
  - the new request_status section of conf/app.yaml and conf/catalogs/request-notices.yaml;
  - the eight new routes and their roles, with the X-SimpleERP-Company header.
  Update its Mermaid diagram.
- backend/models/README.md lists the new records (notice, vote, webhook), the extended RequestStatus, RequestStatusConfig, RequestNoticeCatalog and the schema models.
- Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.
- Do not touch backend/README.md, backend/models/importers.yaml or any docs/technical page. backend/README.md is a container that the integration redraws. docs/technical/operations/devops.md and docs/technical/delivery/ci-cd-and-stages.md are held by T1.36.
- Plain British English, no em dash.

### <a id="k16"></a>K16: One shared paging base, clock and company provider in devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K15](#k15) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/bases/paged.py`
- `backend/devops/src/erp_devops/service/github/user/feature.py`
- `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/vote.py`
- `backend/devops/src/erp_devops/utils/clock/__init__.py`
- `backend/devops/src/erp_devops/utils/clock/clock.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/v1/request_status/request_status.py`
- `backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py`
- `backend/devops/tests/service/bases/test_paged.py`
- `backend/devops/tests/utils/clock/test_clock.py`
- `backend/devops/tests/api/test_dependencies.py`
- `backend/devops/tests/api/openapi-before.json`
- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/tests/service/bases/sample_paged.py`

**Done when:** Each of CURSOR_PREFIX, CURSOR_PATTERN, _encode, _offset_of, _check_limit, _now, COMPANY_HEADER and _company_of is defined at most once under backend/devops/src (grep proves it); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; tests/api/test_openapi.py passes; ruff check, ruff format --check and mypy pass on the changed files; readmes.py check prints nothing for backend/devops.

**Brief:**

Remove the duplicated paging, clock and company helpers of backend/devops, so that each exists once, with the whole devops suite and tests/conventions still green and every route answering exactly as before. Ticket: docs/tickets/T1.26/TICKET.md. The person asked for it at the code review (no redundancy, AGENT.md "One service and one repository per entity" and "Classes of one layer that share a public method name share a base class").

Today the same code is copied:
- CURSOR_PREFIX, CURSOR_PATTERN, _encode and _offset_of in UserFeatureService (service/github/user/feature.py), UserTicketService (service/github/user/ticket/ticket.py), RequestService (service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py); LIMIT_MIN, LIMIT_MAX and _check_limit in the first three.
- _now (the given clock, or datetime.now(UTC)) in RequestService, RequestStatusService and RequestVoteService.
- COMPANY_HEADER = "X-SimpleERP-Company" and _company_of (403 with detail "SECompanyMissing" when the header is missing or blank) in RequestStatusRouter (api/v1/request_status/request_status.py) and RequestVoteRouter (api/v1/request_vote/request_vote.py).

What to do:
- service/bases/paged.py: PagedService, a generic subclass of erp_devops.service.bases.base.BaseService with the same type parameters, holding CURSOR_PREFIX, CURSOR_PATTERN, LIMIT_MIN, LIMIT_MAX and the helpers _encode(offset) -> str, _offset_of(cursor) -> int (raises SEReadInvalidCursorError) and _check_limit(limit) -> None (raises SEReadInvalidLimitError), with the bodies, logs and messages they have today. The five services subclass PagedService instead of BaseService and lose their copies. A service that does not check limits today simply does not call _check_limit.
- utils/clock/clock.py: Clock, built from an optional Callable[[], datetime] and a logger, with now() -> datetime returning the given clock's time, or datetime.now(UTC) without one, logging as _now does today. The three services keep their clock constructor argument (the tests pass it), build a Clock from it, and call it instead of their _now copy; RequestVoteService still hands the same clock to the RequestStatusService it builds.
- api/dependencies.py: get_company(request: Request) -> str, the provider that reads X-SimpleERP-Company, strips it, logs at ERROR and raises HTTPException(403, detail="SECompanyMissing") when it is missing or blank, and never logs the company. Both routers take the company through Depends(get_company) and lose COMPANY_HEADER and _company_of. The provider reads the Request, so the OpenAPI document must not change: tests/api/test_openapi.py passes with openapi-before.json as it is; regenerate it only if the test proves the document changed.
- Tests: backend/devops/tests/service/bases/test_paged.py (a sample PagedService, as tests/service/bases/sample.py does for BaseService: round trip of a cursor, None is offset 0, a foreign or tampered cursor and a bool or out-of-range limit refused with their exceptions), backend/devops/tests/utils/clock/test_clock.py (the given clock is used, the system time is timezone-aware UTC without one), and the get_company cases in backend/devops/tests/api/test_dependencies.py (present, stripped, missing and blank). The existing service and route tests stay unchanged and pass.
- backend/devops/README.md: name PagedService, Clock and get_company where the README describes the service bases, the utils and the api dependencies, then redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.
- Follow AGENT.md: Layout (utils imports only utils and erp_models), File shape (one class per file, async after sync, banners, five Python files per folder at most), Imports, Typing, Docstrings and Logging.

Interface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService(BaseService[...]) with ClassVars CURSOR_PREFIX: str = "o", CURSOR_PATTERN: re.Pattern[str] = re.compile(r"o[0-9]{1,9}"), LIMIT_MIN: int = 1, LIMIT_MAX: int = 50, and _encode(offset: int) -> str, _offset_of(cursor: Optional[str]) -> int, _check_limit(limit: int) -> None. erp_devops.utils.clock.clock.Clock(source: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) with now() -> datetime. erp_devops.api.dependencies.get_company(request: Request) -> str.

### <a id="k17"></a>K17: Shared page builder, no logger passed, idempotent factory offer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 9 | [K16](#k16) | [K18](#k18), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/bases/paged.py`
- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/vote.py`
- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/tests/service/bases/test_paged.py`
- `backend/devops/tests/service/request/status/test_factory_offer.py`

**Done when:** ListPage( appears once under backend/devops/src/erp_devops/service (in paged.py); no 'logger)' or 'logger=logger' argument remains where the four services build a class; offering the factory twice writes one set of notices (test); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files.

**Brief:**

Close four follow-ups of T1.26's review round (docs/tickets/T1.26/REVIEW.md) that the person asked to fix before the push, with the whole devops suite and tests/conventions still green and every route answering as before. Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- No redundancy: move RequestStatusService._page (service/request/status.py) into PagedService (service/bases/paged.py) unchanged, and make RequestVoteService.list (service/request/vote.py) use it instead of building its ListPage by hand. Add its cases to backend/devops/tests/service/bases/test_paged.py (a full page with a next cursor, the last page without one). Remove the empty 'Internal Helpers Methods' banner of RequestVoteService.
- Never pass a logger when creating a class (the person's rule, AGENT.md Logging: the class makes its own getLogger(__name__)): in RequestStatusService, RequestVoteService and RequestService, build Clock, the repositories and RequestStatusService without the logger argument, as UserFeatureService and UserTicketService already do. Constructors keep their own optional logger parameter.
- BR-F25-10: offer_factory on a request that is already declined returns an empty list and writes no new FACTORY_OFFER notice, so that offering twice is a no-op. Add the test to backend/devops/tests/service/request/status/test_factory_offer.py.
- api/app.py: the AppFactory Notes no longer say that the status and vote services are kept off app.state 'so that api/dependencies.py is unchanged'; give the true reason or drop it.
- Follow AGENT.md: File shape, Typing, Docstrings and Logging.

Interface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService gains _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int) -> ListPage, moved unchanged from RequestStatusService._page; RequestStatusService and RequestVoteService both call it and keep no copy. RequestStatusService.offer_factory(request: int) -> List[RequestNotice] returns [] and writes no notice when the request is already declined.

### <a id="k18"></a>K18: README states the outbox, not sent email

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 10 | [K17](#k17) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** backend/devops/README.md no longer says notices are sent by email; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.

**Brief:**

Correct backend/devops/README.md where it says more than the code does (T1.26 review follow-up, TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- Lines about 28 and 231 say the customer is told 'by email' and that the email notices are 'in place'. The code only writes each email notice to the notices outbox file and each 'request status changed' webhook to the webhooks outbox file; nothing sends either yet. Say so, in the words items 2 and 3 of 'How it works' already use.
- Name PagedService._page where the README describes the service bases, as K17 moves it there.
- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.

### <a id="k19"></a>K19: Shared list and GitHub read helpers in the service bases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 11 | [K17](#k17) | [K20](#k20), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/bases/paged.py`
- `backend/devops/src/erp_devops/service/bases/user_issue.py`
- `backend/devops/src/erp_devops/service/github/user/feature.py`
- `backend/devops/src/erp_devops/service/github/user/ticket/ticket.py`
- `backend/devops/src/erp_devops/service/request/request.py`
- `backend/devops/tests/service/bases/test_paged.py`
- `backend/devops/tests/service/bases/sample_paged.py`

**Done when:** No method body is repeated across the classes of backend/devops/src/erp_devops/service but the one-line raise self._unsupported(...) stubs; ListPage( appears once under service/ (in paged.py); no service overrides _page; uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.

**Brief:**

Remove the method bodies that T1.26's devops services still repeat, as the person asked before the push (NO REDUNDANCY), with every route answering exactly as before and the whole devops suite and tests/conventions green. Ticket: docs/tickets/T1.26/TICKET.md.

Today UserFeatureService (service/github/user/feature.py), UserTicketService (service/github/user/ticket/ticket.py) and RequestService (service/request/request.py) each hold the same _facets, the same filtered _page(rows, filters, offset, limit) and the same _view_of, word for word; each _page also overrides PagedService._page with another signature. UserFeatureService and UserTicketService also share, word for word, _source_error, _feature, _by_update, _public_records and _issues.

What to do:
- Move _facets, the filtered page (renamed _filtered_page, so that it no longer overrides _page) and _view_of into PagedService (service/bases/paged.py), with VIEWS and FACETS as empty ClassVar defaults the services override. _page gains an optional facets argument so that it stays the only place under service/ that builds a ListPage.
- Create service/bases/user_issue.py holding UserIssueService, the abstract base of the two GitHub user services, with the five read helpers moved unchanged, its attributes listed under Attributes:.
- Make UserFeatureService and UserTicketService subclass UserIssueService, and keep in the three services only their VIEWS and FACETS and what is theirs alone. Delete every moved copy.
- Add the cases of _facets, _filtered_page and _view_of to backend/devops/tests/service/bases/test_paged.py, on the sample of sample_paged.py (give it VIEWS and FACETS). The moved GitHub helpers stay covered by the existing tests of the two services, which must pass unchanged.
- Keep at most five Python files per folder (service/bases/ will hold four). Follow AGENT.md: File shape (one class per file, async methods after sync ones in each banner), Typing, Docstrings, Logging; never pass a logger when creating a class.

Interface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService gains VIEWS: ClassVar[Tuple[ReadView, ...]] = () and FACETS: ClassVar[Tuple[str, ...]] = (); _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int, facets: Optional[Dict[str, Dict[str, int]]] = None) -> ListPage, still the only place that builds a ListPage; _facets(rows: List[Dict[str, JsonValue]]) -> Dict[str, Dict[str, int]]; _filtered_page(rows: List[Dict[str, JsonValue]], filters: Dict[str, str], offset: int, limit: int) -> ListPage (filters the rows, counts the facets of the matching rows, cuts the page through _page); _view_of(view: Optional[str]) -> ReadView, raising SEReadInvalidViewError, each moved unchanged from RequestService. New erp_devops.service.bases.user_issue.UserIssueService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT]), abstract, with the attributes user_tickets (UserTicketRepository) and requests (RequestRepository) its subclasses set, and _source_error(error: SEGithubError) -> SEReadError, _feature(issue: int, ticket: int) -> UserFeatureItem, _by_update(pairs: List[Tuple[Dict[str, JsonValue], str]], view: ReadView) -> List[Dict[str, JsonValue]], async _public_records() -> List[IntakeRecord] and async _issues(labels: List[str]) -> List[ReadIssue], each moved unchanged from UserFeatureService. UserFeatureService and UserTicketService subclass UserIssueService; RequestService keeps PagedService; the three keep only their VIEWS and FACETS and call _filtered_page and _view_of, with no copy of any moved method.

### <a id="k20"></a>K20: README names the shared bases

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 12 | [K19](#k19) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** backend/devops/README.md names UserIssueService and the list helpers of PagedService; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.

**Brief:**

Bring backend/devops/README.md up to date with K19 (TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- Where the README describes the service bases (about line 275, and the bases/ line of the tree, about line 641), say that PagedService also holds the views, the facets and the filtered page of the lists (_view_of, _facets, _filtered_page), and name the new UserIssueService (src/erp_devops/service/bases/user_issue.py), the base of UserFeatureService and UserTicketService that holds their GitHub reads, as a working link.
- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.

### <a id="k21"></a>K21: One reporter loop, no logger passed in AppFactory, an empty VIEWS refused

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 13 | [K19](#k19) | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/bases/paged.py`
- `backend/devops/src/erp_devops/service/exceptions/read_errors.py`
- `backend/devops/src/erp_devops/service/exceptions/__init__.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/tests/service/bases/test_paged.py`
- `backend/devops/tests/service/bases/sample_paged.py`
- `backend/devops/tests/service/exceptions/test_read_errors.py`
- `backend/devops/tests/api/test_app.py`
- `backend/devops/tests/service/bases/paged/sample_unviewed.py`

**Done when:** The loop over reporters and channels appears once in status.py (in _notify_reporters); no class built in api/app.py receives a logger argument; _view_of on a service with no VIEWS raises SEReadNoViewError (test); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.

**Brief:**

Close three follow-ups of T1.26's last review (docs/tickets/T1.26/REVIEW.md) that the person asked to fix before the push, with every route answering exactly as before and the whole devops suite and tests/conventions green. Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- No redundancy: offer_factory (service/request/status.py) repeats the loop of _tell_reporters over each reporter and channel. Move that loop into one helper, _notify_reporters, that both call. _tell_reporters keeps its webhooks per company; offer_factory keeps its checks, its decline and its notices without a reason. The notices written stay exactly the same (test_factory_offer.py and test_notices.py pass unchanged).
- Never pass a logger when creating a class (the person's rule; AGENT.md Logging: each class makes its own getLogger(__name__)): in api/app.py, AppFactory passes logger=self.logger or self.logger to ConfigurationService, CopyService, CopyMcpServer, AppLifespan, HealthService, RequestService, UserTicketService, UserFeatureService, RunProblemHandler, RequestStatusService and RequestVoteService. Build every one of them without it, in _load too. Constructors keep their own optional logger parameter; application.state.logger stays. Update backend/devops/tests/api/test_app.py only if a test relied on the logger being passed.
- PagedService._view_of (service/bases/paged.py) raises an IndexError when a service sets no VIEWS. Raise the new SEReadNoViewError instead, after an ERROR log, and add the case to backend/devops/tests/service/bases/test_paged.py (a sample with no VIEWS) and to backend/devops/tests/service/exceptions/test_read_errors.py.
- Follow AGENT.md: File shape (async methods after sync ones in each banner), Exceptions (docstring 'Raised when a list names no saved view.'), Typing, Docstrings, Logging, Messages.

Interface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService gains async _notify_reporters(stored: RequestStatus, reporters: List[IntakeRecord], kind: NoticeKind, text: str, keep_reason: bool = True) -> List[RequestNotice], which writes one notice per reporter and channel, each (company, reporter) pair once, and returns them; _tell_reporters and offer_factory both call it and keep no loop of their own over the reporters and channels (offer_factory passes keep_reason=False, so its notices carry no reason, as today). erp_devops.service.exceptions gains SEReadNoViewError(SEReadError), in read_errors.py and re-exported by exceptions/__init__.py in its sorted __all__; PagedService._view_of(view: Optional[str]) -> ReadView logs an ERROR and raises SEReadNoViewError when the service sets no VIEWS, instead of an IndexError. AppFactory (api/app.py) passes no logger to any class it creates, its _load classmethod included.

### <a id="k22"></a>K22: Request routers grouped in api/v1/request

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 14 | [K21](#k21) | [K23](#k23) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`
- `backend/devops/src/erp_devops/api/v1/request_status/__init__.py`
- `backend/devops/src/erp_devops/api/v1/request_status/request_status.py`
- `backend/devops/src/erp_devops/api/v1/request_vote/__init__.py`
- `backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/tests/api/v1/request/conftest.py`
- `backend/devops/tests/api/v1/request/helpers.py`
- `backend/devops/tests/api/v1/request/test_requests_reads.py`
- `backend/devops/tests/api/v1/request/test_requests_submit.py`
- `backend/devops/tests/api/v1/request/test_requests_submit_failures.py`
- `backend/devops/tests/api/v1/request/request/conftest.py`
- `backend/devops/tests/api/v1/request/request/helpers.py`
- `backend/devops/tests/api/v1/request/request/test_reads.py`
- `backend/devops/tests/api/v1/request/request/test_submit.py`
- `backend/devops/tests/api/v1/request/request/test_submit_failures.py`
- `backend/devops/tests/api/v1/request_status/conftest.py`
- `backend/devops/tests/api/v1/request_status/request_status_seeder.py`
- `backend/devops/tests/api/v1/request_status/test_request_status_events.py`
- `backend/devops/tests/api/v1/request_status/test_request_status_factory_offer.py`
- `backend/devops/tests/api/v1/request_status/test_request_status_reads.py`
- `backend/devops/tests/api/v1/request/status/conftest.py`
- `backend/devops/tests/api/v1/request/status/seeder.py`
- `backend/devops/tests/api/v1/request/status/test_events.py`
- `backend/devops/tests/api/v1/request/status/test_factory_offer.py`
- `backend/devops/tests/api/v1/request/status/test_reads.py`
- `backend/devops/tests/api/v1/request_vote/conftest.py`
- `backend/devops/tests/api/v1/request_vote/test_request_votes_public.py`
- `backend/devops/tests/api/v1/request_vote/test_request_votes.py`
- `backend/devops/tests/api/v1/request/vote/conftest.py`
- `backend/devops/tests/api/v1/request/vote/test_public.py`
- `backend/devops/tests/api/v1/request/vote/test_votes.py`
- `tests/conventions/helpers.py`
- `tests/conventions/file_names/layer_name_scanner.py`
- `tests/conventions/file_names/test_layer_name_scanner.py`
- `backend/devops/tests/api/v1/conftest.py`
- `backend/devops/tests/api/v1/budget/test_budget_notices.py`
- `backend/devops/tests/api/v1/copy/test_copy_wiring.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_devops_agent_rights.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_devops_agent_run.py`
- `backend/devops/tests/api/v1/budget/test_notices.py`
- `backend/devops/tests/api/v1/copy/test_wiring.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_rights.py`
- `backend/devops/tests/api/v1/devops_agent/devops_agent/test_run.py`

**Done when:** No folder under backend/devops/src/erp_devops/api/v1 or backend/devops/tests/api/v1 starts with request_; api/v1/request/ holds request.py, status.py and vote.py; uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.

**Brief:**

Merge the request routers of the devops API into one folder, as the person asked on 2026-12-08: 'All request related folders will be merged into one folder: backend/devops/src/erp_devops/api/v1/request. Remove the request_ prefix.' This extends D582 (folders grouped by domain) to api/v1/ for the request domain. Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- Moves keep the code (D580, D582): move api/v1/request_status/request_status.py to api/v1/request/status.py and api/v1/request_vote/request_vote.py to api/v1/request/vote.py, unchanged but for their imports; delete both old folders with their __init__.py, and update the imports of api/app.py. The class names, the URL paths, the tags and backend/devops/tests/api/openapi-before.json do not change.
- Move the tests to mirror the source, dropping the prefix their folders already say: tests/api/v1/request/*.py to tests/api/v1/request/request/ (test_requests_reads.py becomes test_reads.py, test_requests_submit.py test_submit.py, test_requests_submit_failures.py test_submit_failures.py), tests/api/v1/request_status/* to tests/api/v1/request/status/ (request_status_seeder.py becomes seeder.py, test_request_status_events.py test_events.py, test_request_status_factory_offer.py test_factory_offer.py, test_request_status_reads.py test_reads.py) and tests/api/v1/request_vote/* to tests/api/v1/request/vote/ (test_request_votes_public.py becomes test_public.py, test_request_votes.py test_votes.py). Fix the imports of the seeder and helpers; each sub-folder keeps its own conftest.py, and no conftest.py is left at tests/api/v1/request/ so the fixtures do not mix.
- The conventions must accept the new shape and still catch a wrong one: add the two api/v1 areas to DOMAIN_AREAS in tests/conventions/helpers.py, and make LayerNameScanner.misnamed_routers (tests/conventions/file_names/layer_name_scanner.py) accept a router at api/v1/&lt;domain>/&lt;entity>.py inside such an area. Add the cases to tests/conventions/file_names/test_layer_name_scanner.py: api/v1/request/status.py accepted in an area, api/v1/request/request_status.py and api/v1/request/statuses.py reported, api/v1/audit/audit.py still accepted.
- Keep at most five Python files per folder (conftest.py and __init__.py do not count). Follow AGENT.md: File shape, Imports, Docstrings; the conventions tests follow the rules of tests/.

Interface (the tests and the code meet on it): The routers of the request domain sit in one folder, erp_devops.api.v1.request, with no 'request_' prefix: api/v1/request/request.py (RequestRouter, unchanged), api/v1/request/status.py (RequestStatusRouter, moved unchanged from api/v1/request_status/request_status.py) and api/v1/request/vote.py (RequestVoteRouter, moved unchanged from api/v1/request_vote/request_vote.py); the folders api/v1/request_status/ and api/v1/request_vote/ are deleted. api/app.py imports RequestStatusRouter from erp_devops.api.v1.request.status and RequestVoteRouter from erp_devops.api.v1.request.vote. The tests mirror it: backend/devops/tests/api/v1/request/request/ (conftest.py, helpers.py, test_reads.py, test_submit.py, test_submit_failures.py), backend/devops/tests/api/v1/request/status/ (conftest.py, seeder.py, test_events.py, test_factory_offer.py, test_reads.py) and backend/devops/tests/api/v1/request/vote/ (conftest.py, test_public.py, test_votes.py). tests/conventions/helpers.py DOMAIN_AREAS gains the areas backend/devops/src/erp_devops/api/v1 and backend/devops/tests/api/v1, each with the sub-folders audit, budget, copy, cost, devops_agent, health, quality, request, user_feature, user_ticket. LayerNameScanner.misnamed_routers accepts, below an api/v1 folder that is a DOMAIN_AREAS area, a router at &lt;domain>/&lt;entity>.py whose folder and file names are singular and whose file name does not repeat the folder's prefix; api/v1/&lt;entity>/&lt;entity>.py stays accepted everywhere, and api/v1/request/request_status.py is still reported.

Added by the person on 2026-12-08 after the first try was blocked (TKT-19): once api/v1 is a DOMAIN_AREAS area, tests/conventions/entity_folders reports the test files that repeat their folder's prefix. Rename them, with their content unchanged: tests/api/v1/budget/test_budget_notices.py to tests/api/v1/budget/test_notices.py, tests/api/v1/copy/test_copy_wiring.py to tests/api/v1/copy/test_wiring.py, tests/api/v1/devops_agent/devops_agent/test_devops_agent_rights.py to tests/api/v1/devops_agent/devops_agent/test_rights.py, tests/api/v1/devops_agent/devops_agent/test_devops_agent_run.py to tests/api/v1/devops_agent/devops_agent/test_run.py. backend/devops/tests/api/v1/conftest.py imports tests.api.v1.request.helpers; change it to tests.api.v1.request.request.helpers. After the move, no Python file under backend/devops/src/erp_devops/api/v1 or backend/devops/tests/api/v1 starts with its folder's name followed by an underscore (test_ excluded).

### <a id="k23"></a>K23: Docs and D582 name the grouped request routers

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 15 | [K22](#k22) | [K24](#k24) |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `AGENT.md`
- `docs/technical/architecture/conventions.md`

**Done when:** No document outside docs/tickets/ and docs/specs/ links api/v1/request_status or api/v1/request_vote; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.

**Brief:**

Write down K22's move (TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.

What to do:
- AGENT.md (about lines 185 and 225) and docs/technical/architecture/conventions.md (about line 40): a router is api/v1/&lt;entity>/&lt;entity>.py, or api/v1/&lt;domain>/&lt;entity>.py in a folder grouped by domain (D582), as api/v1/request/status.py.
- backend/devops/README.md: the api/v1 description (about lines 319 to 330) and the tree name api/v1/request/ with request.py, status.py and vote.py, as working links; no link to request_status/ or request_vote/ is left.
- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.

The person decided on 2026-12-08 that D582 is updated on its own specification branch, not by this task: docs/specs/ stays read-only here.

### <a id="k24"></a>K24: No logger passed when a class is built in devops

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 16 | [K23](#k23) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/src/erp_devops/api/v1/budget/budget.py`
- `backend/devops/src/erp_devops/api/v1/cost/cost.py`
- `backend/devops/src/erp_devops/api/v1/quality/quality.py`
- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`
- `backend/devops/src/erp_devops/service/agent/devops_agent.py`
- `backend/devops/src/erp_devops/service/agent/quality.py`
- `backend/devops/src/erp_devops/service/copy/copy.py`
- `backend/devops/src/erp_devops/service/platform/audit.py`
- `backend/devops/src/erp_devops/service/platform/configuration.py`
- `backend/devops/src/erp_devops/service/spend/budget.py`
- `backend/devops/src/erp_devops/service/spend/cost.py`
- `backend/devops/tests/api/test_app.py`
- `tests/conventions/logger_passing/logger_passing_scanner.py`
- `tests/conventions/logger_passing/test_logger_passing_scanner.py`
- `tests/conventions/logger_passing/test_logger_passing.py`
- `docs/technical/architecture/conventions.md`

**Done when:** No call in backend/devops/src builds a class with a logger argument; tests/conventions/logger_passing/ passes and fails if one comes back; the devops suite and tests/conventions are green.

**Brief:**

Close the logger finding of T1.26's review round 1 (K21's done_when and interface, not met), which the person decided on 2026-12-08 to fix in this ticket. Ticket: docs/tickets/T1.26/TICKET.md.

The person's rule: never pass a logger when creating a class. Each class makes its own logger, as AGENT.md Logging shows (self.logger = logger if logger else getLogger(__name__)), and every constructor keeps its optional logger parameter.

What to do:
- In backend/devops/src/erp_devops/, build every class without a logger argument, positional or keyword. Today 35 calls pass one: in api/app.py AuditService, DevOpsAgentService, BudgetService, CostService, QualityService, CopiesRouter, CostsRouter, BudgetsRouter, QualityRouter, RequestStatusRouter, RequestVoteRouter and cls(config, logger) in create(); RoleGuard(..., self.logger) in the budget, cost, quality, request/status and request/vote routers; DevOpsAgentRepository and AuditRepository in service/agent/devops_agent.py; DevOpsAgentRepository, EvaluationSetBuilder and KpiCalculator in service/agent/quality.py; CopyRepository, CompanySourceRepository, Masker, HealthDataGuard and CopyRefreshJobFactory in service/copy/copy.py; AuditRepository in service/platform/audit.py; ConfigurationRepository in service/platform/configuration.py; BudgetRepository and CostService in service/spend/budget.py; DevOpsAgentRepository in service/spend/cost.py. A factory that passes its logger on to the runnable it creates stops doing so too. application.state.logger and AppFactory's own logger stay; every route answers exactly as before.
- Add the check under tests/conventions/logger_passing/: a LoggerPassingScanner (logger_passing_scanner.py) that reads the Python files of given src folders with ast and reports each call that builds a class (a callee named in CapWords, or cls) with an argument named logger or self.logger, positional or keyword, as '&lt;path>:&lt;line> &lt;Callee>: a logger is passed.'; test_logger_passing_scanner.py proves it on small trees in tmp_path (keyword, positional, cls, and a call without a logger that is not reported); test_logger_passing.py asserts the list is empty for backend/devops/src. The other packages still pass loggers (backend/platform, backend/shared/outbox, backend/shared/testing): they are not scanned yet, and the test says so in a ClassVar with its reason, so a later ticket adds them.
- docs/technical/architecture/conventions.md: add the rule to the list of rules a test enforces, with its test, in the shape of the other entries.
- Follow AGENT.md: File shape (one class per file, async methods after sync ones in each banner), Tests (named as sentences, no unittest.mock), and keep AGENT.md itself unchanged (the always-loaded budget has 16 bytes left).

Interface: Every class of erp_devops is built without a logger and makes its own. tests/conventions/logger_passing/logger_passing_scanner.py: class LoggerPassingScanner(root: Path, folders: Tuple[str, ...]), offenders() -> List[str], each '&lt;path>:&lt;line> &lt;Callee>: a logger is passed.'

Run uv run --package erp-devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 under systemd-run --user --scope -q -p MemoryMax=6G.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests of the request status, notice, vote and webhook records",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/records/request/test_status.py",
      "backend/models/tests/records/request/notice/test_notice.py",
      "backend/models/tests/records/request/notice/test_enums.py",
      "backend/models/tests/records/request/vote/test_vote.py",
      "backend/models/tests/records/request/vote/test_enums.py",
      "backend/models/tests/records/request/webhook/test_webhook.py",
      "backend/models/tests/records/request/webhook/test_enums.py"
    ],
    "brief": "Write the tests of the erp_models records that T1.26 adds or extends, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- Rewrite backend/models/tests/records/request/test_status.py for the extended RequestStatus. Cover the three new fields, the frozen model, the planned-without-release rule, the declined-without-reason rule and the existing shipped-without-release rule.\n- Write one Test<Model> class per new model (RequestNotice, RequestVote, RequestWebhook). Each class has the six tests AGENT.md requires: test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip.\n- Add one TestEnums class per new enums.py.\n- Assert the specific exception with pytest.raises, and use parametrize for the bad values of one behaviour: bool for a number, empty or blank strings, a naive datetime, an unknown enum value.\n- Follow AGENT.md, Tests: no __init__.py, no docstrings, no import comments, no mocks.\n\nThe interface below is pinned: the implementer of K08 writes exactly these names.\n\nInterface (the tests and the code meet on it): Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises that field's exception.\n\nValidator rules for every model:\n- None becomes the default.\n- bool is refused where an int is expected.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.\n\n1. erp_models.records.request.status.RequestStatus (existing file, extended)\n- ClassVars:\n  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r\"[0-9]+\\.[0-9]+\\.[0-9]+\") (existing)\n  - REQUEST_MIN: int = 1 (existing)\n  - REASON_LENGTH_MAX: int = 500\n  - TITLE_LENGTH_MAX: int = 200\n- model_config = ConfigDict(extra=\"forbid\", frozen=True)\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.\n  - status: RequestState, from erp_models.records.request.enums (RECEIVED \"received\", STUDIED \"studied\", PLANNED \"planned\", SHIPPED \"shipped\", DECLINED \"declined\"). Raises SERequestStatusInvalidStatus.\n  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.\n  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.\n  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.\n  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.\n- @model_validator(mode=\"after\") rules:\n  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).\n  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.\n  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.\n- Exceptions:\n  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.\n  - SEInvalidRequestStatusException(Exception) comes first.\n  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.\n\n2. erp_models.records.request.notice.enums\n- NoticeChannel(StrEnum), @unique: APP = \"app\", EMAIL = \"email\".\n- NoticeKind(StrEnum), @unique: FACTORY_OFFER = \"factory-offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status-changed\", STUDIED_AGAIN = \"studied-again\".\n\nerp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.\n- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the company told.\n  - reporter: Optional[str] = None: the person told, None for a voting company.\n  - channel: NoticeChannel.\n  - kind: NoticeKind.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.\n  - ai_disclosed: bool = True, only a bool.\n  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.\n  - created_at: datetime, required and timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.\n  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.\n\n3. erp_models.records.request.vote.enums\n- VoteState(StrEnum), @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\".\n\nerp_models.records.request.vote.vote.RequestVote (E-F25-14)\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the voting company, never shown publicly.\n  - voted_at: datetime, timezone-aware.\n  - state: VoteState = VoteState.COUNTED.\n- Exceptions:\n  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.\n  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.\n\n4. erp_models.records.request.webhook.enums\n- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = \"request-status-changed\".\n\nerp_models.records.request.webhook.webhook.RequestWebhook: one \"request status changed\" event for one reporting company.\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.\n  - request: int, at least REQUEST_MIN.\n  - company: str.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - occurred_at: datetime, timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.\n  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.",
    "done_when": "The seven test files exist and `uv run ruff check backend/models/tests/records/request` passes. `uv run --package erp-models pytest backend/models/tests/records/request -n 2` fails only because the modules and fields of the interface are not written yet (ImportError or the new-field assertions), never on a test's own error.",
    "interface": "Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises that field's exception.\n\nValidator rules for every model:\n- None becomes the default.\n- bool is refused where an int is expected.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.\n\n1. erp_models.records.request.status.RequestStatus (existing file, extended)\n- ClassVars:\n  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r\"[0-9]+\\.[0-9]+\\.[0-9]+\") (existing)\n  - REQUEST_MIN: int = 1 (existing)\n  - REASON_LENGTH_MAX: int = 500\n  - TITLE_LENGTH_MAX: int = 200\n- model_config = ConfigDict(extra=\"forbid\", frozen=True)\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.\n  - status: RequestState, from erp_models.records.request.enums (RECEIVED \"received\", STUDIED \"studied\", PLANNED \"planned\", SHIPPED \"shipped\", DECLINED \"declined\"). Raises SERequestStatusInvalidStatus.\n  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.\n  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.\n  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.\n  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.\n- @model_validator(mode=\"after\") rules:\n  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).\n  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.\n  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.\n- Exceptions:\n  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.\n  - SEInvalidRequestStatusException(Exception) comes first.\n  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.\n\n2. erp_models.records.request.notice.enums\n- NoticeChannel(StrEnum), @unique: APP = \"app\", EMAIL = \"email\".\n- NoticeKind(StrEnum), @unique: FACTORY_OFFER = \"factory-offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status-changed\", STUDIED_AGAIN = \"studied-again\".\n\nerp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.\n- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the company told.\n  - reporter: Optional[str] = None: the person told, None for a voting company.\n  - channel: NoticeChannel.\n  - kind: NoticeKind.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.\n  - ai_disclosed: bool = True, only a bool.\n  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.\n  - created_at: datetime, required and timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.\n  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.\n\n3. erp_models.records.request.vote.enums\n- VoteState(StrEnum), @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\".\n\nerp_models.records.request.vote.vote.RequestVote (E-F25-14)\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the voting company, never shown publicly.\n  - voted_at: datetime, timezone-aware.\n  - state: VoteState = VoteState.COUNTED.\n- Exceptions:\n  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.\n  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.\n\n4. erp_models.records.request.webhook.enums\n- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = \"request-status-changed\".\n\nerp_models.records.request.webhook.webhook.RequestWebhook: one \"request status changed\" event for one reporting company.\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.\n  - request: int, at least REQUEST_MIN.\n  - company: str.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - occurred_at: datetime, timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.\n  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests of the request status configuration and the notice catalogue",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/configuration/request/status_config/test_status_config.py",
      "backend/models/tests/configuration/platform/devops_config/test_devops_config.py",
      "backend/models/tests/catalogs/request/notice_catalog/test_notice_catalog.py"
    ],
    "brief": "Write the tests of the configuration section and of the notice catalogue of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: BR-F25-17 (the vote threshold is configurable, 25 by default: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-09 (plain words: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01 (the AI is disclosed: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- TestRequestStatusConfig: the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip), plus the distinct-paths rule and a threshold of 0 refused.\n- Extend test_devops_config.py with the request_status section: its default, a mapping accepted, a non-mapping refused with SEDevOpsConfigInvalidRequestStatus. Keep every existing test.\n- TestRequestNoticeCatalog:\n  - the six model tests;\n  - load() from a YAML file in tmp_path, and a missing or broken file raising SERequestNoticeCatalogUnreadable;\n  - a missing or extra key refused with SERequestNoticeCatalogInvalidTexts;\n  - text() replacing {release} and {reason} and ending with ai_disclosure;\n  - text() of an unknown key refused.\n- These tests must not read the service's conf folder.\n- Follow AGENT.md, Tests.\n\nThe interface below is pinned for K09.\n\nInterface (the tests and the code meet on it): Package erp_models. Validator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- Each model base exception subclasses Exception.\n\n1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)\n- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = \".jsonl\", CATALOG_SUFFIX: str = \".yaml\".\n- model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)\n- Fields:\n  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.\n  - studied_label: str = \"studied\": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.\n  - statuses_path: str = \"data/request-statuses.jsonl\". Raises SERequestStatusConfigInvalidStatusesPath.\n  - notices_path: str = \"data/request-notices.jsonl\". Raises SERequestStatusConfigInvalidNoticesPath.\n  - webhooks_path: str = \"data/request-webhooks.jsonl\". Raises SERequestStatusConfigInvalidWebhooksPath.\n  - votes_path: str = \"data/request-votes.jsonl\". Raises SERequestStatusConfigInvalidVotesPath.\n  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.\n  - notice_catalog_path: str = \"conf/catalogs/request-notices.yaml\", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.\n- @model_validator(mode=\"after\"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.\n- Exceptions:\n  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.\n  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.\n\n2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:\n- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description=\"The settings of the request statuses, notices and votes.\")\n- validate_request_status(mode=\"before\"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.\n- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.\n\n3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)\n- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.\n- ClassVars:\n  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable\n  - KEYS: Tuple[str, ...] = (\"received\", \"studied\", \"planned\", \"shipped\", \"declined\", \"studied-again\", \"factory-offer\", \"factory-offer-reason\")\n  - RELEASE_PLACEHOLDER: str = \"{release}\"\n  - REASON_PLACEHOLDER: str = \"{reason}\"\n- Fields:\n  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.\n  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.\n- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str\n  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.\n  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.\n- Exceptions:\n  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.\n  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.\n\n4. Data files of backend/devops:\n- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.\n- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.",
    "done_when": "The three test files exist and `uv run ruff check backend/models/tests/configuration backend/models/tests/catalogs` passes. `uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/catalogs/request -n 2` fails only on the modules and the field the interface pins and K09 has not written yet.",
    "interface": "Package erp_models. Validator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- Each model base exception subclasses Exception.\n\n1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)\n- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = \".jsonl\", CATALOG_SUFFIX: str = \".yaml\".\n- model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)\n- Fields:\n  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.\n  - studied_label: str = \"studied\": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.\n  - statuses_path: str = \"data/request-statuses.jsonl\". Raises SERequestStatusConfigInvalidStatusesPath.\n  - notices_path: str = \"data/request-notices.jsonl\". Raises SERequestStatusConfigInvalidNoticesPath.\n  - webhooks_path: str = \"data/request-webhooks.jsonl\". Raises SERequestStatusConfigInvalidWebhooksPath.\n  - votes_path: str = \"data/request-votes.jsonl\". Raises SERequestStatusConfigInvalidVotesPath.\n  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.\n  - notice_catalog_path: str = \"conf/catalogs/request-notices.yaml\", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.\n- @model_validator(mode=\"after\"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.\n- Exceptions:\n  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.\n  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.\n\n2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:\n- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description=\"The settings of the request statuses, notices and votes.\")\n- validate_request_status(mode=\"before\"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.\n- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.\n\n3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)\n- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.\n- ClassVars:\n  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable\n  - KEYS: Tuple[str, ...] = (\"received\", \"studied\", \"planned\", \"shipped\", \"declined\", \"studied-again\", \"factory-offer\", \"factory-offer-reason\")\n  - RELEASE_PLACEHOLDER: str = \"{release}\"\n  - REASON_PLACEHOLDER: str = \"{reason}\"\n- Fields:\n  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.\n  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.\n- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str\n  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.\n  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.\n- Exceptions:\n  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.\n  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.\n\n4. Data files of backend/devops:\n- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.\n- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests of the GitHub event, vote casting, status query, status item and public request models",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/schema/requests/request/github_event/test_github_event.py",
      "backend/models/tests/schema/requests/request/github_event/test_enums.py",
      "backend/models/tests/schema/requests/request/vote_casting/test_vote_casting.py",
      "backend/models/tests/schema/requests/request/status_query/test_status_query.py",
      "backend/models/tests/schema/responses/request/status_item/test_status_item.py",
      "backend/models/tests/schema/responses/request/public_request/test_public_request.py"
    ],
    "brief": "Write the tests of the request and response models of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- Write one Test<Model> class per model with the six model tests of AGENT.md.\n- Also cover these cases:\n  - GitHub's \"not_planned\" is read as GithubStateReason.NOT_PLANNED;\n  - a release \"v3.4.0\" is read as \"3.4.0\";\n  - the two missing-field rules of GithubRequestEvent;\n  - the limit bounds of RequestStatusQuery;\n  - PublicRequest has no company or person field: model_fields holds none of \"company\", \"reporter\", \"companies\", and such a key is refused as unknown (acceptance criterion 6).\n- Write TestEnums for github_event/enums.py.\n- Follow AGENT.md, Tests.\n\nThe interface below is pinned for K10.\n\nInterface (the tests and the code meet on it): Package erp_models. Every model has model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field.\n\nValidator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception.\n\n1. erp_models.schema.requests.request.github_event.enums\n- GithubEventAction(StrEnum), @unique: CLOSED = \"closed\", LABELED = \"labeled\", MILESTONED = \"milestoned\", OPENED = \"opened\", PUBLISHED = \"published\".\n- GithubStateReason(StrEnum), @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not-planned\".\n\nerp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.\n- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = \"v\".\n- Fields:\n  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.\n  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.\n  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.\n  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.\n  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.\n  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so \"not_planned\" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.\n  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.\n  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.\n  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.\n- @model_validator(mode=\"after\") rules:\n  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.\n  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.\n- Exceptions:\n  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.\n  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.\n\n2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.\n  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.\n- Exceptions:\n  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.\n  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.\n\n3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery\n- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.\n- Fields:\n  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.\n  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.\n  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.\n- Exceptions:\n  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.\n\n4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - reference: str: the submission identifier.\n  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.\n  - kind: RequestKind, from erp_models.records.request.enums.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - changed_at: Optional[datetime] = None, timezone-aware.\n- Exceptions:\n  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.\n\n5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).\n- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - title: Optional[str] = None.\n  - reason: str.\n  - votes: int, VOTES_MIN or more.\n  - voted: bool = False, only a bool: whether the caller's company voted.\n  - declined_at: datetime, timezone-aware.\n- **It has no company and no person field.**\n- Exceptions:\n  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.\n  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes.",
    "done_when": "The six test files exist and `uv run ruff check backend/models/tests/schema` passes. `uv run --package erp-models pytest backend/models/tests/schema/requests/request backend/models/tests/schema/responses/request -n 2` fails only on the modules K10 has not written yet.",
    "interface": "Package erp_models. Every model has model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field.\n\nValidator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception.\n\n1. erp_models.schema.requests.request.github_event.enums\n- GithubEventAction(StrEnum), @unique: CLOSED = \"closed\", LABELED = \"labeled\", MILESTONED = \"milestoned\", OPENED = \"opened\", PUBLISHED = \"published\".\n- GithubStateReason(StrEnum), @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not-planned\".\n\nerp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.\n- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = \"v\".\n- Fields:\n  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.\n  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.\n  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.\n  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.\n  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.\n  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so \"not_planned\" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.\n  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.\n  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.\n  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.\n- @model_validator(mode=\"after\") rules:\n  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.\n  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.\n- Exceptions:\n  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.\n  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.\n\n2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.\n  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.\n- Exceptions:\n  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.\n  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.\n\n3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery\n- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.\n- Fields:\n  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.\n  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.\n  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.\n- Exceptions:\n  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.\n\n4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - reference: str: the submission identifier.\n  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.\n  - kind: RequestKind, from erp_models.records.request.enums.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - changed_at: Optional[datetime] = None, timezone-aware.\n- Exceptions:\n  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.\n\n5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).\n- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - title: Optional[str] = None.\n  - reason: str.\n  - votes: int, VOTES_MIN or more.\n  - voted: bool = False, only a bool: whether the caller's company voted.\n  - declined_at: datetime, timezone-aware.\n- **It has no company and no person field.**\n- Exceptions:\n  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.\n  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests of the request status and vote repositories",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/status/conftest.py",
      "backend/devops/tests/storage/request/status/test_statuses.py",
      "backend/devops/tests/storage/request/status/test_notices_and_webhooks.py",
      "backend/devops/tests/storage/request/status/test_failures.py",
      "backend/devops/tests/storage/request/status/test_unsupported_operations.py",
      "backend/devops/tests/storage/request/vote/conftest.py",
      "backend/devops/tests/storage/request/vote/test_votes.py",
      "backend/devops/tests/storage/request/vote/test_failures.py",
      "backend/devops/tests/storage/request/vote/test_unsupported_operations.py"
    ],
    "brief": "Write the tests of the two repositories of T1.26 in backend/devops, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 (every change audited: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (one vote per company, counted then withdrawn: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the repository layout (docs/technical/architecture/repository-layout.md, D438 docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- Use real files in tmp_path, never mocks. Each conftest.py builds the repository on tmp_path files.\n- Model the tests on backend/devops/tests/storage/spend/budget/budget/.\n- Cover:\n  - append and read-last;\n  - the history oldest first;\n  - list_latest ordering;\n  - notices filtered by company and channel, newest first;\n  - webhooks per request;\n  - a vote withdrawn then cast again;\n  - list giving only counted votes, one per company;\n  - a damaged line raising the record's unreadable error;\n  - update and delete raising SEOperationNotSupportedError;\n  - no company, reporter, reason or text in the captured logs. The helper backend/devops/tests/support/logs/log_capture.py may be used.\n- Keep at most five Python test files a folder, conftest.py aside (AGENT.md, File shape).\n\nThe interface below is pinned for K11.\n\nInterface (the tests and the code meet on it): These are the erp_models models the repositories store. Each one is frozen, with extra=\"forbid\", and is written as one JSON line with model_dump_json().\n- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.\n- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP \"app\", EMAIL \"email\") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED \"counted\", WITHDRAWN \"withdrawn\") is in erp_models.records.request.vote.enums.\n- NoPayload is erp_models.base.no_payload.NoPayload.\n- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported(\"update\") or self._unsupported(\"delete\").\n\n1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])\n- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).\n- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.\n- Status changes:\n  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.\n  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.\n  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.\n  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.\n  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).\n- Notices:\n  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.\n  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).\n- Webhooks:\n  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.\n  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.\n- Errors:\n  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.\n  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.\n  - A missing file reads as empty.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.\n  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.\n  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.\n\n2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])\n- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None\n- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.\n- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.\n- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.\n- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.\n  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.\n  - Re-exported by erp_devops.storage.request.exceptions.\n\nBoth repositories:\n- The blocking file work runs through asyncio.to_thread.\n- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**\n\nPLANNED and SHIPPED statuses take a release of three dotted numbers, such as \"1.0.0\": RequestStatus refuses \"1.0\".",
    "done_when": "The nine files exist and `uv run ruff check backend/devops/tests/storage/request` passes. `uv run --package devops pytest backend/devops/tests/storage/request/status backend/devops/tests/storage/request/vote -n 2` fails only on the modules K08 and K11 have not written yet.",
    "interface": "These are the erp_models models the repositories store. Each one is frozen, with extra=\"forbid\", and is written as one JSON line with model_dump_json().\n- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.\n- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP \"app\", EMAIL \"email\") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED \"counted\", WITHDRAWN \"withdrawn\") is in erp_models.records.request.vote.enums.\n- NoPayload is erp_models.base.no_payload.NoPayload.\n- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported(\"update\") or self._unsupported(\"delete\").\n\n1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])\n- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).\n- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.\n- Status changes:\n  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.\n  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.\n  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.\n  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.\n  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).\n- Notices:\n  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.\n  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).\n- Webhooks:\n  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.\n  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.\n- Errors:\n  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.\n  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.\n  - A missing file reads as empty.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.\n  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.\n  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.\n\n2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])\n- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None\n- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.\n- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.\n- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.\n- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.\n  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.\n  - Re-exported by erp_devops.storage.request.exceptions.\n\nBoth repositories:\n- The blocking file work runs through asyncio.to_thread.\n- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests of the request status service",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/status/conftest.py",
      "backend/devops/tests/service/request/status/test_changes.py",
      "backend/devops/tests/service/request/status/test_github_events.py",
      "backend/devops/tests/service/request/status/test_notices.py",
      "backend/devops/tests/service/request/status/test_factory_offer.py",
      "backend/devops/tests/service/request/status/test_reads.py",
      "backend/devops/tests/service/request/status/seeding/seeding.py"
    ],
    "brief": "Write the tests of RequestStatusService, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).\n\nAcceptance criteria to cover:\n- 1: each status change notifies the reporter in the app and by email, in plain words, with the AI disclosed.\n- 2: a declined request shows its reason.\n- 3: a planned request shows its release.\n- 4: a shipped request tells the owner and the voters.\n- 5: the feature-factory offer for a request of one company, refused for two.\n- 9: a customer lists only its own requests.\n- 10: the webhook is written on each change.\n\nAlso cover:\n- the transitions table, with a refused jump such as SHIPPED to RECEIVED;\n- replayed events writing nothing;\n- the GitHub event mapping, including skipped labels, milestones that are not releases and unknown issues;\n- private routes never read;\n- cursor paging and a bad cursor;\n- update and delete unsupported;\n- in test_notices.py, that backend/devops/conf/catalogs/request-notices.yaml loads as a RequestNoticeCatalog.\n\nHow to write them:\n- In conftest.py, build real repositories on tmp_path and a catalogue YAML in tmp_path.\n- Seed intake records with erp_devops.storage.request.request.RequestRepository.create(IntakeRecord(...)), with route public-issue and ticket_number set.\n- Use backend/devops/tests/support/triage/fixed_clock.py (FixedClock(moment).now) as the clock.\n- No mocks. At most five test files in the folder, conftest.py aside.\n\nThe interface below is pinned for K12.\n\nInterface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).\n- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.\n- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.\n- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.\n- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.\n- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = \"studied\", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.\n- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).\n\nRepositories:\n- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.\n- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].\n\nClassVars:\n- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}\n- CURSOR_PREFIX: str = \"o\"\n- CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\")\n- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults:\n  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))\n  - RequestVoteRepository(Path(config.votes_path))\n  - RequestRepository(Path(intake.records_dir))\n  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))\n  - clock None means datetime.now(UTC).\n\nReporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).\n\nasync def create(self, payload: RequestStatus) -> RequestStatus\n- current is the last change of payload.request, or RECEIVED when there is none.\n- No reporter raises SERequestStatusUnknownRequestError.\n- The same status and release as the last change returns that change and writes nothing.\n- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.\n- A payload without a title takes the last change's title.\n- What it writes:\n  - the change;\n  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;\n  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;\n  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text(\"shipped\", release);\n  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text(\"studied-again\").\n- Returns the stored change.\n\nasync def record(self, event: GithubRequestEvent) -> List[RequestStatus]\n- Returns the changes made, possibly none.\n- Mapping:\n  - OPENED gives RECEIVED.\n  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.\n  - MILESTONED gives PLANNED when the milestone, with one leading \"v\" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.\n  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.\n  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.\n- changed_at = event.occurred_at and title = event.title.\n- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.\n\nasync def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)\n- No reporter raises SERequestStatusUnknownRequestError.\n- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.\n- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts[\"factory-offer-reason\"], changed_at = clock)).\n- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text(\"factory-offer\") and factory_link None until F19 exists.\n- Returns those notices.\n\nOther public methods:\n- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).\n- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.\n- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.\n- async def list(self, query: RequestStatusQuery) -> ListPage\n  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).\n  - Items are RequestStatusItem.model_dump(mode=\"json\"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).\n  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode=\"json\"), paged the same way.\n- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.\n- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.\n- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.\n\n**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**",
    "done_when": "The six files exist and `uv run ruff check backend/devops/tests/service/request/status` passes. `uv run --package devops pytest backend/devops/tests/service/request/status -n 2` fails only on the modules K08 to K12 have not written yet.",
    "interface": "erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).\n- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.\n- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.\n- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.\n- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.\n- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = \"studied\", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.\n- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).\n\nRepositories:\n- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.\n- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].\n\nClassVars:\n- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}\n- CURSOR_PREFIX: str = \"o\"\n- CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\")\n- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults:\n  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))\n  - RequestVoteRepository(Path(config.votes_path))\n  - RequestRepository(Path(intake.records_dir))\n  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))\n  - clock None means datetime.now(UTC).\n\nReporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).\n\nasync def create(self, payload: RequestStatus) -> RequestStatus\n- current is the last change of payload.request, or RECEIVED when there is none.\n- No reporter raises SERequestStatusUnknownRequestError.\n- The same status and release as the last change returns that change and writes nothing.\n- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.\n- A payload without a title takes the last change's title.\n- What it writes:\n  - the change;\n  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;\n  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;\n  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text(\"shipped\", release);\n  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text(\"studied-again\").\n- Returns the stored change.\n\nasync def record(self, event: GithubRequestEvent) -> List[RequestStatus]\n- Returns the changes made, possibly none.\n- Mapping:\n  - OPENED gives RECEIVED.\n  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.\n  - MILESTONED gives PLANNED when the milestone, with one leading \"v\" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.\n  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.\n  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.\n- changed_at = event.occurred_at and title = event.title.\n- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.\n\nasync def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)\n- No reporter raises SERequestStatusUnknownRequestError.\n- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.\n- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts[\"factory-offer-reason\"], changed_at = clock)).\n- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text(\"factory-offer\") and factory_link None until F19 exists.\n- Returns those notices.\n\nOther public methods:\n- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).\n- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.\n- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.\n- async def list(self, query: RequestStatusQuery) -> ListPage\n  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).\n  - Items are RequestStatusItem.model_dump(mode=\"json\"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).\n  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode=\"json\"), paged the same way.\n- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.\n- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.\n- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.\n\n**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests of the request vote service",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/vote/conftest.py",
      "backend/devops/tests/service/request/vote/test_casting.py",
      "backend/devops/tests/service/request/vote/test_threshold.py",
      "backend/devops/tests/service/request/vote/test_withdrawal.py",
      "backend/devops/tests/service/request/vote/test_public_list.py",
      "backend/devops/tests/service/request/vote/test_unsupported_operations.py",
      "backend/devops/tests/service/request/vote/support/decliner.py"
    ],
    "brief": "Write the tests of RequestVoteService, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), UC-F25-15 (voters told when it ships: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).\n\nAcceptance criteria to cover:\n- 6: the public list of declined requests shows no company or person name. Assert that no item key is company or reporter, and that the seeded company and reporter strings appear nowhere in the dumped page.\n- 7: a second vote of the same company is refused with SERequestVoteDuplicateError.\n- 8: 26 votes with a threshold of 25 make the request studied again, and 25 votes leave it declined. The voters get a STUDIED_AGAIN notice.\n\nAlso cover:\n- a vote on a request that is not declined, refused with SERequestVoteNotPublicError;\n- a withdrawal, and a company voting again after it;\n- withdrawing with no vote, refused with SERequestVoteNotFoundError;\n- the voted flag;\n- cursor paging;\n- update unsupported.\n\nHow to write them:\n- In conftest.py, build a RequestStatusService on tmp_path repositories with a catalogue YAML in tmp_path, seed intake records (public-issue route, ticket_number set) and decline a request through RequestStatusService.create.\n- Build the RequestVoteService with statuses= that service and a FixedClock (backend/devops/tests/support/triage/fixed_clock.py).\n- No mocks. At most five test files, conftest.py aside.\n\nThe interface below is pinned for K13.\n\nInterface (the tests and the code meet on it): erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.\n- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.\n- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.\n\nerp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):\n- async get(request: int) -> Optional[RequestStatus]\n- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.\n- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.\n- async create(payload: RequestStatus) -> RequestStatus\n\nClassVars: CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\").\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).\n\nasync def create(self, payload: VoteCasting) -> RequestVote\n- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.\n- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.\n- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).\n- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.\n- Returns the vote.\n\nOther public methods:\n- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.\n- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported(\"update\"), that is SEOperationNotSupportedError.\n- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).\n  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.\n  - Items are PublicRequest.model_dump(mode=\"json\"), with no company or person in any item.\n  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.\n- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.\n\n**No company is logged: only request numbers and counts.**",
    "done_when": "The six files exist and `uv run ruff check backend/devops/tests/service/request/vote` passes. `uv run --package devops pytest backend/devops/tests/service/request/vote -n 2` fails only on the modules K08 to K13 have not written yet.",
    "interface": "erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.\n- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.\n- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.\n\nerp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):\n- async get(request: int) -> Optional[RequestStatus]\n- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.\n- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.\n- async create(payload: RequestStatus) -> RequestStatus\n\nClassVars: CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\").\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).\n\nasync def create(self, payload: VoteCasting) -> RequestVote\n- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.\n- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.\n- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).\n- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.\n- Returns the vote.\n\nOther public methods:\n- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.\n- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported(\"update\"), that is SEOperationNotSupportedError.\n- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).\n  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.\n  - Items are PublicRequest.model_dump(mode=\"json\"), with no company or person in any item.\n  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.\n- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.\n\n**No company is logged: only request numbers and counts.**",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests of the request status and request vote routes",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/request/status/conftest.py",
      "backend/devops/tests/api/v1/request/status/test_events.py",
      "backend/devops/tests/api/v1/request/status/test_reads.py",
      "backend/devops/tests/api/v1/request/status/test_factory_offer.py",
      "backend/devops/tests/api/v1/request/vote/conftest.py",
      "backend/devops/tests/api/v1/request/vote/test_votes.py",
      "backend/devops/tests/api/v1/request/vote/test_public.py",
      "backend/devops/tests/api/test_app.py",
      "backend/devops/tests/api/v1/request/status/seeder.py"
    ],
    "brief": "Write the HTTP tests of the routes of T1.26, before the code exists (TKT-4). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the performance requirement (docs/specs/05-non-functional/performance.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- In each conftest.py, build the application with AppFactory(DevOpsConfig(...)).build(). Point intake.records_dir and every request_status path at tmp_path files, keep notice_catalog_path at its default (the service folder's catalogue, found by AppFactory), and use fastapi.testclient.TestClient.\n- Seed intake records with erp_devops.storage.request.request.RequestRepository.create(IntakeRecord(...)), with route public-issue and ticket_number set.\n- Model the tests on backend/devops/tests/api/v1/budget/.\n- Cover, through HTTP:\n  - acceptance criteria 1 to 10 end to end: an event posted, the caller's notices listed, the declined reason and the planned release read, shipped notices, the factory offer, the anonymised public list, a duplicate vote answered 409, 26 votes with the threshold 25 giving studied, only own requests, webhooks written in the webhooks file;\n  - roles refused with 403, and a missing company header refused with 403;\n  - another company's request answered 404;\n  - a bad event answered 422 naming the field;\n  - a vote body with another key answered 422.\n- In backend/devops/tests/api/test_app.py, change only:\n  - the endpoint count of test_every_endpoint_function_is_a_coroutine_function, from 25 to 33;\n  - add a parametrized test that the OpenAPI document lists /v1/request-statuses/github-events, /v1/request-statuses, /v1/request-statuses/notices, /v1/request-statuses/{request_id}, /v1/request-statuses/{request_id}/factory-offer, /v1/request-votes, /v1/request-votes/public and /v1/request-votes/{request_id}.\n- No mocks. Follow AGENT.md, Tests.\n\nThe interface below is pinned for K14.\n\nInterface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\". It sits beside HEADER = \"X-SimpleERP-Role\", MAINTAINER = \"maintainer\", HOSTING_ENGINEER = \"hosting-engineer\" and OWNER = \"owner\". A missing or unknown role answers 403.\n\nerp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)\n- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-statuses\"\n  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request statuses\"], with the routes added in this order:\n  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode=\"json\").\n  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.\n  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.\n  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.\n  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.\n- Endpoints:\n  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]\n  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem\n  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse\n- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.\n\nerp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-votes\"\n  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n  - BODY_KEYS: Tuple[str, ...] = (\"request_id\",)\n- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request votes\"], with the routes added in this order:\n  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.\n  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {\"request_id\": int}, and any other key answers 422. 201 with {\"request_id\": int, \"state\": \"counted\", \"voted_at\": ISO text}, never the company.\n  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.\n- Endpoints:\n  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse\n  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response\n\nServices called, each with its errors:\n- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.\n- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.\n- All of these errors are re-exported by erp_devops.service.request.exceptions.\n\nProblem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:\n- ANSWERS map these to the code ProblemHandler.REQUEST_CODE (\"DEVOPS-REQUEST-01\"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.\n- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.\n- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.\n\nerp_devops.api.app.AppFactory.build():\n- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);\n- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);\n- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;\n- adds the TAGS {\"name\": \"Request statuses\", ...} and {\"name\": \"Request votes\", ...}.\n- The application then serves 33 endpoints, every one an async def.",
    "done_when": "The eight files exist and `uv run ruff check backend/devops/tests/api` passes. `uv run --package devops pytest backend/devops/tests/api/v1/request_status backend/devops/tests/api/v1/request_vote backend/devops/tests/api/test_app.py -n 2` fails only on the routes and modules that K08 to K14 have not written yet.",
    "interface": "erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\". It sits beside HEADER = \"X-SimpleERP-Role\", MAINTAINER = \"maintainer\", HOSTING_ENGINEER = \"hosting-engineer\" and OWNER = \"owner\". A missing or unknown role answers 403.\n\nerp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)\n- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-statuses\"\n  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request statuses\"], with the routes added in this order:\n  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode=\"json\").\n  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.\n  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.\n  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.\n  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.\n- Endpoints:\n  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]\n  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem\n  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse\n- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.\n\nerp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-votes\"\n  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n  - BODY_KEYS: Tuple[str, ...] = (\"request_id\",)\n- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request votes\"], with the routes added in this order:\n  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.\n  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {\"request_id\": int}, and any other key answers 422. 201 with {\"request_id\": int, \"state\": \"counted\", \"voted_at\": ISO text}, never the company.\n  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.\n- Endpoints:\n  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse\n  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response\n\nServices called, each with its errors:\n- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.\n- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.\n- All of these errors are re-exported by erp_devops.service.request.exceptions.\n\nProblem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:\n- ANSWERS map these to the code ProblemHandler.REQUEST_CODE (\"DEVOPS-REQUEST-01\"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.\n- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.\n- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.\n\nerp_devops.api.app.AppFactory.build():\n- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);\n- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);\n- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;\n- adds the TAGS {\"name\": \"Request statuses\", ...} and {\"name\": \"Request votes\", ...}.\n- The application then serves 33 endpoints, every one an async def.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Request status, notice, vote and webhook records in erp_models",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/models/src/erp_models/records/request/status.py",
      "backend/models/src/erp_models/records/request/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/exceptions/request_status_exceptions.py",
      "backend/models/src/erp_models/records/request/notice/__init__.py",
      "backend/models/src/erp_models/records/request/notice/notice.py",
      "backend/models/src/erp_models/records/request/notice/enums.py",
      "backend/models/src/erp_models/records/request/notice/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/notice/exceptions/request_notice_exceptions.py",
      "backend/models/src/erp_models/records/request/vote/__init__.py",
      "backend/models/src/erp_models/records/request/vote/vote.py",
      "backend/models/src/erp_models/records/request/vote/enums.py",
      "backend/models/src/erp_models/records/request/vote/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/vote/exceptions/request_vote_exceptions.py",
      "backend/models/src/erp_models/records/request/webhook/__init__.py",
      "backend/models/src/erp_models/records/request/webhook/webhook.py",
      "backend/models/src/erp_models/records/request/webhook/enums.py",
      "backend/models/src/erp_models/records/request/webhook/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py"
    ],
    "brief": "Write the records of T1.26 in erp_models so that K01's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 and the models library (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).\n\nWhat to do:\n- Extend records/request/status.py. RequestStatus has no importer outside its test.\n- Add the notice/, vote/ and webhook/ entity folders, each with its model file, its enums.py and its exceptions/ package.\n- Follow AGENT.md: Pydantic models, File shape, Exceptions and Docstrings. That means one class a file, enums sorted by name in enums.py, model exceptions in exceptions/<model>_exceptions.py with the base first, a sorted __all__ in exceptions/__init__.py, a Google docstring on every class and method, no logging in models, and messages \"Invalid <field>: {value!r}.\" then \"Must be ...\" with the # noqa: E501 line form.\n- Copy the validator style of the existing records/request/status.py and records/request/intake_record/intake_record.py.\n- Do not edit backend/models/importers.yaml: the integration redraws it.\n\nInterface (the tests and the code meet on it): Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises that field's exception.\n\nValidator rules for every model:\n- None becomes the default.\n- bool is refused where an int is expected.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.\n\n1. erp_models.records.request.status.RequestStatus (existing file, extended)\n- ClassVars:\n  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r\"[0-9]+\\.[0-9]+\\.[0-9]+\") (existing)\n  - REQUEST_MIN: int = 1 (existing)\n  - REASON_LENGTH_MAX: int = 500\n  - TITLE_LENGTH_MAX: int = 200\n- model_config = ConfigDict(extra=\"forbid\", frozen=True)\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.\n  - status: RequestState, from erp_models.records.request.enums (RECEIVED \"received\", STUDIED \"studied\", PLANNED \"planned\", SHIPPED \"shipped\", DECLINED \"declined\"). Raises SERequestStatusInvalidStatus.\n  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.\n  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.\n  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.\n  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.\n- @model_validator(mode=\"after\") rules:\n  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).\n  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.\n  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.\n- Exceptions:\n  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.\n  - SEInvalidRequestStatusException(Exception) comes first.\n  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.\n\n2. erp_models.records.request.notice.enums\n- NoticeChannel(StrEnum), @unique: APP = \"app\", EMAIL = \"email\".\n- NoticeKind(StrEnum), @unique: FACTORY_OFFER = \"factory-offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status-changed\", STUDIED_AGAIN = \"studied-again\".\n\nerp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.\n- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the company told.\n  - reporter: Optional[str] = None: the person told, None for a voting company.\n  - channel: NoticeChannel.\n  - kind: NoticeKind.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.\n  - ai_disclosed: bool = True, only a bool.\n  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.\n  - created_at: datetime, required and timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.\n  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.\n\n3. erp_models.records.request.vote.enums\n- VoteState(StrEnum), @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\".\n\nerp_models.records.request.vote.vote.RequestVote (E-F25-14)\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the voting company, never shown publicly.\n  - voted_at: datetime, timezone-aware.\n  - state: VoteState = VoteState.COUNTED.\n- Exceptions:\n  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.\n  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.\n\n4. erp_models.records.request.webhook.enums\n- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = \"request-status-changed\".\n\nerp_models.records.request.webhook.webhook.RequestWebhook: one \"request status changed\" event for one reporting company.\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.\n  - request: int, at least REQUEST_MIN.\n  - company: str.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - occurred_at: datetime, timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.\n  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/records/request -n 2` passes, `uv run ruff check backend/models` passes, `uv run mypy backend/models/src` passes, and `uv run pytest tests/conventions -n 2` passes on the new files.",
    "interface": "Package erp_models (backend/models/src/erp_models/). Every model is a pydantic BaseModel with model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field. Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises that field's exception.\n\nValidator rules for every model:\n- None becomes the default.\n- bool is refused where an int is expected.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception (not ValueError), and every field exception subclasses its model base.\n\n1. erp_models.records.request.status.RequestStatus (existing file, extended)\n- ClassVars:\n  - RELEASE_PATTERN: re.Pattern[str] = re.compile(r\"[0-9]+\\.[0-9]+\\.[0-9]+\") (existing)\n  - REQUEST_MIN: int = 1 (existing)\n  - REASON_LENGTH_MAX: int = 500\n  - TITLE_LENGTH_MAX: int = 200\n- model_config = ConfigDict(extra=\"forbid\", frozen=True)\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SERequestStatusInvalidRequest.\n  - status: RequestState, from erp_models.records.request.enums (RECEIVED \"received\", STUDIED \"studied\", PLANNED \"planned\", SHIPPED \"shipped\", DECLINED \"declined\"). Raises SERequestStatusInvalidStatus.\n  - release: Optional[str] = None, a stripped text that fully matches RELEASE_PATTERN. Raises SERequestStatusInvalidRelease.\n  - reason: Optional[str] = None, stripped, 1 to REASON_LENGTH_MAX characters. Raises SERequestStatusInvalidReason.\n  - title: Optional[str] = None, stripped, 1 to TITLE_LENGTH_MAX characters: the sanitised title of the USER ticket. Raises SERequestStatusInvalidTitle.\n  - changed_at: datetime, required and timezone-aware. Raises SERequestStatusInvalidChangedAt.\n- @model_validator(mode=\"after\") rules:\n  - SHIPPED without a release raises SERequestStatusShippedWithoutRelease (existing).\n  - PLANNED without a release raises SERequestStatusPlannedWithoutRelease.\n  - DECLINED without a reason raises SERequestStatusDeclinedWithoutReason.\n- Exceptions:\n  - File: erp_models/records/request/exceptions/request_status_exceptions.py. erp_models.records.request.exceptions re-exports them with a sorted __all__.\n  - SEInvalidRequestStatusException(Exception) comes first.\n  - Then these, all subclasses of SEInvalidRequestStatusException: SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidChangedAt, SERequestStatusInvalidReason, SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusInvalidTitle, SERequestStatusPlannedWithoutRelease, SERequestStatusShippedWithoutRelease.\n\n2. erp_models.records.request.notice.enums\n- NoticeChannel(StrEnum), @unique: APP = \"app\", EMAIL = \"email\".\n- NoticeKind(StrEnum), @unique: FACTORY_OFFER = \"factory-offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status-changed\", STUDIED_AGAIN = \"studied-again\".\n\nerp_models.records.request.notice.notice.RequestNotice: one notice to one recipient on one channel.\n- ClassVars: REQUEST_MIN: int = 1, TEXT_LENGTH_MAX: int = 2000.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the company told.\n  - reporter: Optional[str] = None: the person told, None for a voting company.\n  - channel: NoticeChannel.\n  - kind: NoticeKind.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - text: str, stripped, 1 to TEXT_LENGTH_MAX characters: the plain words, the AI disclosure included.\n  - ai_disclosed: bool = True, only a bool.\n  - factory_link: Optional[str] = None: the link to the feature factory, None until F19 exists.\n  - created_at: datetime, required and timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/notice/exceptions/request_notice_exceptions.py, re-exported by erp_models.records.request.notice.exceptions.\n  - SEInvalidRequestNoticeException(Exception), then SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidCreatedAt, SERequestNoticeInvalidFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidReason, SERequestNoticeInvalidRelease, SERequestNoticeInvalidReporter, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeInvalidText.\n\n3. erp_models.records.request.vote.enums\n- VoteState(StrEnum), @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\".\n\nerp_models.records.request.vote.vote.RequestVote (E-F25-14)\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - company: str: the voting company, never shown publicly.\n  - voted_at: datetime, timezone-aware.\n  - state: VoteState = VoteState.COUNTED.\n- Exceptions:\n  - File: erp_models/records/request/vote/exceptions/request_vote_exceptions.py, re-exported by erp_models.records.request.vote.exceptions.\n  - SEInvalidRequestVoteException(Exception), then SERequestVoteInvalidCompany, SERequestVoteInvalidRequest, SERequestVoteInvalidState, SERequestVoteInvalidVotedAt.\n\n4. erp_models.records.request.webhook.enums\n- WebhookEvent(StrEnum), @unique: REQUEST_STATUS_CHANGED = \"request-status-changed\".\n\nerp_models.records.request.webhook.webhook.RequestWebhook: one \"request status changed\" event for one reporting company.\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - event: WebhookEvent = WebhookEvent.REQUEST_STATUS_CHANGED.\n  - request: int, at least REQUEST_MIN.\n  - company: str.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - occurred_at: datetime, timezone-aware.\n- Exceptions:\n  - File: erp_models/records/request/webhook/exceptions/request_webhook_exceptions.py, re-exported by erp_models.records.request.webhook.exceptions.\n  - SEInvalidRequestWebhookException(Exception), then SERequestWebhookInvalidCompany, SERequestWebhookInvalidEvent, SERequestWebhookInvalidOccurredAt, SERequestWebhookInvalidReason, SERequestWebhookInvalidRelease, SERequestWebhookInvalidRequest, SERequestWebhookInvalidStatus.",
    "wave": 2
  },
  {
    "id": "K09",
    "title": "Request status configuration, notice catalogue and their data files",
    "agent": "implementer",
    "depends_on": [
      "K02"
    ],
    "files": [
      "backend/models/src/erp_models/configuration/request/status_config/__init__.py",
      "backend/models/src/erp_models/configuration/request/status_config/status_config.py",
      "backend/models/src/erp_models/configuration/request/status_config/exceptions/__init__.py",
      "backend/models/src/erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py",
      "backend/models/src/erp_models/configuration/platform/devops_config/devops_config.py",
      "backend/models/src/erp_models/configuration/platform/devops_config/exceptions/__init__.py",
      "backend/models/src/erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py",
      "backend/models/src/erp_models/catalogs/request/notice_catalog/__init__.py",
      "backend/models/src/erp_models/catalogs/request/notice_catalog/notice_catalog.py",
      "backend/models/src/erp_models/catalogs/request/notice_catalog/exceptions/__init__.py",
      "backend/models/src/erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py",
      "backend/devops/conf/app.yaml",
      "backend/devops/conf/catalogs/request-notices.yaml"
    ],
    "brief": "Write the configuration section and the notice catalogue of T1.26, with their data files, so that K02's tests and backend/devops/tests/conf/test_app_yaml.py pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: BR-F25-17 (the vote threshold is configurable, 25: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-09 (plain words: received, studied, planned, shipped, declined with the reason: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01 (the AI disclosed, CR-FR-056: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- Model RequestStatusConfig on erp_models.configuration.platform.store_config.store_config.StoreConfig.\n- Model RequestNoticeCatalog on erp_models.catalogs.request.security_term_catalog.\n- Add the request_status section to DevOpsConfig with its validator and exception.\n- Write backend/devops/conf/app.yaml's request_status: section with every default written out. test_app_yaml.py requires the file's keys to be exactly DevOpsConfig's fields and every default written.\n- Write backend/devops/conf/catalogs/request-notices.yaml with the eight texts and the AI disclosure, in short plain British English, kebab-case keys and no em dash:\n  - \"planned\" names {release}, \"shipped\" names {release} and \"declined\" names {reason};\n  - \"factory-offer\" offers the feature factory with no price and no link, since F19 does not exist yet;\n  - \"factory-offer-reason\" is the reason a request offered to the factory is declined;\n  - ai_disclosure says the notice is written by SimpleERP's DevOps agents, an AI.\n- Follow AGENT.md: Pydantic models, Data and enums, Exceptions and Docstrings.\n- Do not edit backend/models/importers.yaml.\n\nInterface (the tests and the code meet on it): Package erp_models. Validator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- Each model base exception subclasses Exception.\n\n1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)\n- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = \".jsonl\", CATALOG_SUFFIX: str = \".yaml\".\n- model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)\n- Fields:\n  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.\n  - studied_label: str = \"studied\": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.\n  - statuses_path: str = \"data/request-statuses.jsonl\". Raises SERequestStatusConfigInvalidStatusesPath.\n  - notices_path: str = \"data/request-notices.jsonl\". Raises SERequestStatusConfigInvalidNoticesPath.\n  - webhooks_path: str = \"data/request-webhooks.jsonl\". Raises SERequestStatusConfigInvalidWebhooksPath.\n  - votes_path: str = \"data/request-votes.jsonl\". Raises SERequestStatusConfigInvalidVotesPath.\n  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.\n  - notice_catalog_path: str = \"conf/catalogs/request-notices.yaml\", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.\n- @model_validator(mode=\"after\"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.\n- Exceptions:\n  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.\n  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.\n\n2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:\n- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description=\"The settings of the request statuses, notices and votes.\")\n- validate_request_status(mode=\"before\"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.\n- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.\n\n3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)\n- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.\n- ClassVars:\n  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable\n  - KEYS: Tuple[str, ...] = (\"received\", \"studied\", \"planned\", \"shipped\", \"declined\", \"studied-again\", \"factory-offer\", \"factory-offer-reason\")\n  - RELEASE_PLACEHOLDER: str = \"{release}\"\n  - REASON_PLACEHOLDER: str = \"{reason}\"\n- Fields:\n  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.\n  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.\n- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str\n  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.\n  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.\n- Exceptions:\n  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.\n  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.\n\n4. Data files of backend/devops:\n- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.\n- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/configuration backend/models/tests/catalogs -n 2` passes, `uv run --package devops pytest backend/devops/tests/conf -n 2` passes, `uv run ruff check backend/models` and `uv run mypy backend/models/src` pass, and `python3 -c \"import yaml,sys; yaml.safe_load(open('backend/devops/conf/catalogs/request-notices.yaml', encoding='utf-8'))\"` exits 0.",
    "interface": "Package erp_models. Validator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- Each model base exception subclasses Exception.\n\n1. erp_models.configuration.request.status_config.status_config.RequestStatusConfig(BaseModel)\n- ClassVars: VOTE_THRESHOLD_MIN: int = 1, SUFFIX: str = \".jsonl\", CATALOG_SUFFIX: str = \".yaml\".\n- model_config = ConfigDict(extra=\"forbid\", validate_default=True, frozen=True)\n- Fields:\n  - vote_threshold: int = 25, an int of VOTE_THRESHOLD_MIN or more. Raises SERequestStatusConfigInvalidVoteThreshold.\n  - studied_label: str = \"studied\": the GitHub label that marks a request studied. Raises SERequestStatusConfigInvalidStudiedLabel.\n  - statuses_path: str = \"data/request-statuses.jsonl\". Raises SERequestStatusConfigInvalidStatusesPath.\n  - notices_path: str = \"data/request-notices.jsonl\". Raises SERequestStatusConfigInvalidNoticesPath.\n  - webhooks_path: str = \"data/request-webhooks.jsonl\". Raises SERequestStatusConfigInvalidWebhooksPath.\n  - votes_path: str = \"data/request-votes.jsonl\". Raises SERequestStatusConfigInvalidVotesPath.\n  - Each of the four paths is a stripped, non-empty text ending in SUFFIX, relative to the working folder.\n  - notice_catalog_path: str = \"conf/catalogs/request-notices.yaml\", a stripped text ending in CATALOG_SUFFIX. Raises SERequestStatusConfigInvalidNoticeCatalogPath.\n- @model_validator(mode=\"after\"): the four .jsonl paths must differ. The first path that repeats an earlier one, in the order statuses, notices, webhooks, votes, raises its own field's exception.\n- Exceptions:\n  - File: erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py, re-exported by erp_models.configuration.request.status_config.exceptions.\n  - SEInvalidRequestStatusConfigException(Exception), then SERequestStatusConfigInvalidNoticeCatalogPath, SERequestStatusConfigInvalidNoticesPath, SERequestStatusConfigInvalidStatusesPath, SERequestStatusConfigInvalidStudiedLabel, SERequestStatusConfigInvalidVoteThreshold, SERequestStatusConfigInvalidVotesPath, SERequestStatusConfigInvalidWebhooksPath.\n\n2. erp_models.configuration.platform.devops_config.devops_config.DevOpsConfig (existing) gains one field and its validator:\n- request_status: RequestStatusConfig = Field(default_factory=RequestStatusConfig, description=\"The settings of the request statuses, notices and votes.\")\n- validate_request_status(mode=\"before\"): None becomes the default, and a dict or a RequestStatusConfig passes. Anything else raises SEDevOpsConfigInvalidRequestStatus.\n- SEDevOpsConfigInvalidRequestStatus is new. It subclasses SEInvalidDevOpsConfigException, lives in erp_models/configuration/platform/devops_config/exceptions/devops_config_exceptions.py and is re-exported by its package.\n\n3. erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog(YamlCatalog)\n- YamlCatalog is erp_models.catalogs.yaml_catalog.yaml_catalog.YamlCatalog, a frozen model. Its @classmethod load(cls, path: Path) -> Self raises cls.UNREADABLE.\n- ClassVars:\n  - UNREADABLE: Type[Exception] = SERequestNoticeCatalogUnreadable\n  - KEYS: Tuple[str, ...] = (\"received\", \"studied\", \"planned\", \"shipped\", \"declined\", \"studied-again\", \"factory-offer\", \"factory-offer-reason\")\n  - RELEASE_PLACEHOLDER: str = \"{release}\"\n  - REASON_PLACEHOLDER: str = \"{reason}\"\n- Fields:\n  - texts: Dict[str, str]: exactly the KEYS, each a stripped, non-empty sentence in plain words. A sentence may hold RELEASE_PLACEHOLDER or REASON_PLACEHOLDER. A missing key, an extra key or an empty sentence raises SERequestNoticeCatalogInvalidTexts.\n  - ai_disclosure: str, stripped and non-empty: the sentence that tells the reader the notice comes from the DevOps agents, an AI (CR-FR-056). Raises SERequestNoticeCatalogInvalidAiDisclosure.\n- Public method: def text(self, key: str, release: Optional[str] = None, reason: Optional[str] = None) -> str\n  - Returns the sentence of key with RELEASE_PLACEHOLDER replaced by release and REASON_PLACEHOLDER by reason (an empty string when None), using str.replace and never str.format, followed by one space and ai_disclosure.\n  - A key not in KEYS raises SERequestNoticeCatalogInvalidTexts.\n- Exceptions:\n  - File: erp_models/catalogs/request/notice_catalog/exceptions/request_notice_catalog_exceptions.py, re-exported by erp_models.catalogs.request.notice_catalog.exceptions.\n  - SEInvalidRequestNoticeCatalogException(Exception), then SERequestNoticeCatalogInvalidAiDisclosure, SERequestNoticeCatalogInvalidTexts, SERequestNoticeCatalogUnreadable, all subclasses of SEInvalidRequestNoticeCatalogException.\n\n4. Data files of backend/devops:\n- conf/app.yaml gains a request_status: section that writes out every default of RequestStatusConfig.\n- conf/catalogs/request-notices.yaml holds texts (the eight KEYS) and ai_disclosure, in plain British English.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "GitHub event, vote casting, status query, status item and public request models",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/models/src/erp_models/schema/requests/request/github_event/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/github_event/github_event.py",
      "backend/models/src/erp_models/schema/requests/request/github_event/enums.py",
      "backend/models/src/erp_models/schema/requests/request/github_event/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/vote_casting/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/vote_casting/vote_casting.py",
      "backend/models/src/erp_models/schema/requests/request/vote_casting/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/status_query.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py",
      "backend/models/src/erp_models/schema/responses/request/status_item/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/status_item/status_item.py",
      "backend/models/src/erp_models/schema/responses/request/status_item/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py",
      "backend/models/src/erp_models/schema/responses/request/public_request/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/public_request/public_request.py",
      "backend/models/src/erp_models/schema/responses/request/public_request/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py",
      "tests/conventions/helpers.py",
      "tests/conventions/layouts/test_transition_removed.py",
      "tests/conventions/file_names/test_layer_name_scanner.py",
      "tests/conventions/file_names/layer_name_scanner.py"
    ],
    "brief": "Write the request and response models of T1.26 in erp_models so that K03's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (no company or person name: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), D438 and the models library (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).\n\nWhat to do:\n- Model the files on schema/requests/request/triage_creation/ and schema/responses/request/item/.\n- GithubStateReason's validator reads GitHub's snake value by replacing underscores with hyphens. Never write the snake literal in src, since values are kebab case (D583).\n- PublicRequest must have no company or person field.\n- Follow AGENT.md: Pydantic models, File shape, Exceptions and Docstrings.\n- Do not edit backend/models/importers.yaml.\n- K08 writes erp_models.records.request.status.RequestStatus.RELEASE_PATTERN, which this task imports; the pattern already exists on develop.\n\nInterface (the tests and the code meet on it): Package erp_models. Every model has model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field.\n\nValidator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception.\n\n1. erp_models.schema.requests.request.github_event.enums\n- GithubEventAction(StrEnum), @unique: CLOSED = \"closed\", LABELED = \"labeled\", MILESTONED = \"milestoned\", OPENED = \"opened\", PUBLISHED = \"published\".\n- GithubStateReason(StrEnum), @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not-planned\".\n\nerp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.\n- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = \"v\".\n- Fields:\n  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.\n  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.\n  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.\n  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.\n  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.\n  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so \"not_planned\" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.\n  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.\n  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.\n  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.\n- @model_validator(mode=\"after\") rules:\n  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.\n  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.\n- Exceptions:\n  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.\n  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.\n\n2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.\n  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.\n- Exceptions:\n  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.\n  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.\n\n3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery\n- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.\n- Fields:\n  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.\n  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.\n  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.\n- Exceptions:\n  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.\n\n4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - reference: str: the submission identifier.\n  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.\n  - kind: RequestKind, from erp_models.records.request.enums.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - changed_at: Optional[datetime] = None, timezone-aware.\n- Exceptions:\n  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.\n\n5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).\n- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - title: Optional[str] = None.\n  - reason: str.\n  - votes: int, VOTES_MIN or more.\n  - voted: bool = False, only a bool: whether the caller's company voted.\n  - declined_at: datetime, timezone-aware.\n- **It has no company and no person field.**\n- Exceptions:\n  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.\n  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes. Add the two entries of PublicRequest to ENTITY_NAMED_FILES in tests/conventions/helpers.py (D579), next to the bug_or_feature_request ones: \"backend/models/src/erp_models/schema/responses/request/public_request/public_request.py\": \"PublicRequest\" and \"backend/models/tests/schema/responses/request/public_request/test_public_request.py\": \"PublicRequest\".\n\nUpdate the two tests that count the ENTITY_NAMED_FILES entries to the six entries: test_the_entity_named_files_are_the_four_of_d579 in tests/conventions/layouts/test_transition_removed.py (its ENTITY_FILES and its name) and test_the_listed_entities_default_to_the_helpers_constant in tests/conventions/file_names/test_layer_name_scanner.py (6, not 4).\n\nFix LayerNameScanner._singular in tests/conventions/file_names/layer_name_scanner.py: a name ending in \"status\" is already singular and stays as it is (request_status stays request_status), while \"statuses\" still becomes \"status\". Add a test of it in tests/conventions/file_names/test_layer_name_scanner.py, so that misnamed_routers accepts backend/devops/src/erp_devops/api/v1/request_status/request_status.py.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/schema -n 2` passes, `uv run ruff check backend/models` and `uv run mypy backend/models/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files. tests/conventions/file_names passes with public_request.py and test_public_request.py listed in ENTITY_NAMED_FILES. uv run pytest tests/conventions/layouts tests/conventions/file_names passes.",
    "interface": "Package erp_models. Every model has model_config = ConfigDict(extra=\"forbid\", frozen=True) and a Field(description=...) on every field.\n\nValidator rules for every model:\n- Each field has its own @field_validator(mode=\"before\"), named validate_<field>, which raises its own exception.\n- None becomes the default.\n- bool is refused for an int.\n- Strings are stripped, and an empty string is refused.\n- A datetime must be timezone-aware: a datetime, or an ISO 8601 text with an offset.\n- An enum field accepts the enum or its value.\n- Each model base exception subclasses Exception.\n\n1. erp_models.schema.requests.request.github_event.enums\n- GithubEventAction(StrEnum), @unique: CLOSED = \"closed\", LABELED = \"labeled\", MILESTONED = \"milestoned\", OPENED = \"opened\", PUBLISHED = \"published\".\n- GithubStateReason(StrEnum), @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not-planned\".\n\nerp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: the part of a GitHub issue or release event that moves a request.\n- ClassVars: REQUEST_MIN: int = 1, RELEASE_PREFIX: str = \"v\".\n- Fields:\n  - action: GithubEventAction. Raises SEGithubRequestEventInvalidAction.\n  - request: Optional[int] = None, at least REQUEST_MIN: the issue number of the USER ticket. Raises SEGithubRequestEventInvalidRequest.\n  - title: Optional[str] = None: the issue's title. Raises SEGithubRequestEventInvalidTitle.\n  - label: Optional[str] = None: the label added. Raises SEGithubRequestEventInvalidLabel.\n  - milestone: Optional[str] = None: the title of the milestone set. Raises SEGithubRequestEventInvalidMilestone.\n  - state_reason: Optional[GithubStateReason] = None: GitHub's value with its underscores read as hyphens, so \"not_planned\" is NOT_PLANNED. Raises SEGithubRequestEventInvalidStateReason.\n  - reason: Optional[str] = None: the maintainer's reason for declining. Raises SEGithubRequestEventInvalidReason.\n  - release: Optional[str] = None: the tag of the published release. One leading RELEASE_PREFIX is removed, then the text must match erp_models.records.request.status.RequestStatus.RELEASE_PATTERN. Raises SEGithubRequestEventInvalidRelease.\n  - occurred_at: datetime, required and timezone-aware. Raises SEGithubRequestEventInvalidOccurredAt.\n- @model_validator(mode=\"after\") rules:\n  - request None with an action other than PUBLISHED raises SEGithubRequestEventMissingRequest.\n  - release None with PUBLISHED raises SEGithubRequestEventMissingRelease.\n- Exceptions:\n  - File: erp_models/schema/requests/request/github_event/exceptions/github_request_event_exceptions.py, re-exported by erp_models.schema.requests.request.github_event.exceptions.\n  - SEInvalidGithubRequestEventException(Exception), then SEGithubRequestEventInvalidAction, SEGithubRequestEventInvalidLabel, SEGithubRequestEventInvalidMilestone, SEGithubRequestEventInvalidOccurredAt, SEGithubRequestEventInvalidReason, SEGithubRequestEventInvalidRelease, SEGithubRequestEventInvalidRequest, SEGithubRequestEventInvalidStateReason, SEGithubRequestEventInvalidTitle, SEGithubRequestEventMissingRelease, SEGithubRequestEventMissingRequest.\n\n2. erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - request: int, at least REQUEST_MIN. Raises SEVoteCastingInvalidRequest.\n  - company: str: the voting company, from the caller's context. Raises SEVoteCastingInvalidCompany.\n- Exceptions:\n  - File: erp_models/schema/requests/request/vote_casting/exceptions/vote_casting_exceptions.py, re-exported by its package.\n  - SEInvalidVoteCastingException(Exception), then SEVoteCastingInvalidCompany, SEVoteCastingInvalidRequest.\n\n3. erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery\n- ClassVars: LIMIT_MIN: int = 1, LIMIT_MAX: int = 50.\n- Fields:\n  - company: str: the caller's company. Raises SERequestStatusQueryInvalidCompany.\n  - cursor: Optional[str] = None: the opaque cursor of the next page. Raises SERequestStatusQueryInvalidCursor.\n  - limit: int = 50, from LIMIT_MIN to LIMIT_MAX. Raises SERequestStatusQueryInvalidLimit.\n- Exceptions:\n  - File: erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusQueryException(Exception), then SERequestStatusQueryInvalidCompany, SERequestStatusQueryInvalidCursor, SERequestStatusQueryInvalidLimit.\n\n4. erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: one of a customer's own requests with its status (UC-F25-14).\n- ClassVar: REQUEST_MIN: int = 1.\n- Fields:\n  - reference: str: the submission identifier.\n  - request: Optional[int] = None, at least REQUEST_MIN: the USER ticket number, None until it is filed.\n  - kind: RequestKind, from erp_models.records.request.enums.\n  - status: RequestState.\n  - release: Optional[str] = None, matching RequestStatus.RELEASE_PATTERN.\n  - reason: Optional[str] = None.\n  - changed_at: Optional[datetime] = None, timezone-aware.\n- Exceptions:\n  - File: erp_models/schema/responses/request/status_item/exceptions/request_status_item_exceptions.py, re-exported by its package.\n  - SEInvalidRequestStatusItemException(Exception), then SERequestStatusItemInvalidChangedAt, SERequestStatusItemInvalidKind, SERequestStatusItemInvalidReason, SERequestStatusItemInvalidReference, SERequestStatusItemInvalidRelease, SERequestStatusItemInvalidRequest, SERequestStatusItemInvalidStatus.\n\n5. erp_models.schema.responses.request.public_request.public_request.PublicRequest: a declined request in the public list (BR-F25-17).\n- ClassVars: REQUEST_MIN: int = 1, VOTES_MIN: int = 0.\n- Fields:\n  - request: int, at least REQUEST_MIN.\n  - title: Optional[str] = None.\n  - reason: str.\n  - votes: int, VOTES_MIN or more.\n  - voted: bool = False, only a bool: whether the caller's company voted.\n  - declined_at: datetime, timezone-aware.\n- **It has no company and no person field.**\n- Exceptions:\n  - File: erp_models/schema/responses/request/public_request/exceptions/public_request_exceptions.py, re-exported by its package.\n  - SEInvalidPublicRequestException(Exception), then SEPublicRequestInvalidDeclinedAt, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVoted, SEPublicRequestInvalidVotes.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Request status and vote repositories",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K08"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/status.py",
      "backend/devops/src/erp_devops/storage/request/vote.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/request_status_storage_errors.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/request_vote_storage_errors.py"
    ],
    "brief": "Write the storage layer of T1.26 in backend/devops so that K04's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: E-F25-09 (every change audited: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- Model both repositories on erp_devops.storage.spend.budget.BudgetRepository: a JsonLinesRepository subclass, private parse helpers that raise the record's unreadable error, blocking work through asyncio.to_thread, and _unsupported for update and delete.\n- The notices and webhooks are named methods of the status repository, as BudgetRepository keeps its notices (AGENT.md, \"Every operation on one entity is in one class and one file\").\n- storage/request/ then holds three Python files and storage/request/exceptions/ three, within the limit of five.\n- Follow AGENT.md: Layout, File shape, Logging (DEBUG and INFO through self.logger, ERROR before each raise, never a company, reporter, reason or text), Exceptions, Docstrings and Typing.\n\nInterface (the tests and the code meet on it): These are the erp_models models the repositories store. Each one is frozen, with extra=\"forbid\", and is written as one JSON line with model_dump_json().\n- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.\n- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP \"app\", EMAIL \"email\") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED \"counted\", WITHDRAWN \"withdrawn\") is in erp_models.records.request.vote.enums.\n- NoPayload is erp_models.base.no_payload.NoPayload.\n- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported(\"update\") or self._unsupported(\"delete\").\n\n1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])\n- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).\n- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.\n- Status changes:\n  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.\n  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.\n  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.\n  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.\n  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).\n- Notices:\n  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.\n  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).\n- Webhooks:\n  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.\n  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.\n- Errors:\n  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.\n  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.\n  - A missing file reads as empty.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.\n  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.\n  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.\n\n2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])\n- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None\n- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.\n- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.\n- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.\n- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.\n  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.\n  - Re-exported by erp_devops.storage.request.exceptions.\n\nBoth repositories:\n- The blocking file work runs through asyncio.to_thread.\n- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.",
    "interface": "These are the erp_models models the repositories store. Each one is frozen, with extra=\"forbid\", and is written as one JSON line with model_dump_json().\n- erp_models.records.request.status.RequestStatus: request: int, status: RequestState, release: Optional[str], reason: Optional[str], title: Optional[str], changed_at: datetime. RequestState is in erp_models.records.request.enums: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED.\n- erp_models.records.request.notice.notice.RequestNotice: request: int, company: str, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status: RequestState, release: Optional[str], reason: Optional[str], text: str, ai_disclosed: bool = True, factory_link: Optional[str], created_at: datetime. NoticeChannel (APP \"app\", EMAIL \"email\") and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event: WebhookEvent = REQUEST_STATUS_CHANGED, request: int, company: str, status: RequestState, release: Optional[str], reason: Optional[str], occurred_at: datetime.\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED \"counted\", WITHDRAWN \"withdrawn\") is in erp_models.records.request.vote.enums.\n- NoPayload is erp_models.base.no_payload.NoPayload.\n- SEOperationNotSupportedError is erp_models.exceptions.errors.operations.operation_not_supported_errors.SEOperationNotSupportedError. A repository raises it through self._unsupported(\"update\") or self._unsupported(\"delete\").\n\n1. erp_devops.storage.request.status.RequestStatusRepository(JsonLinesRepository[RequestStatus, int, RequestStatus, NoPayload, int], BaseRepository[RequestStatus, int, RequestStatus, NoPayload, int])\n- The bases are erp_devops.storage.bases.json_lines.JsonLinesRepository and erp_devops.storage.bases.base.BaseRepository. JsonLinesRepository provides _append(line, path=None) and _read_lines(path=None).\n- def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, logger: Optional[Logger] = None) -> None. statuses_path is self.path.\n- Status changes:\n  - async def create(self, payload: RequestStatus) -> RequestStatus: appends one status change and returns it.\n  - async def read(self, key: int) -> Optional[RequestStatus]: the last change of request key, None when there is none.\n  - async def update(self, key: int, change: NoPayload) -> RequestStatus: raises SEOperationNotSupportedError.\n  - async def delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n  - async def list(self, query: int) -> List[RequestStatus]: every change of request query, oldest first.\n  - async def list_latest(self) -> List[RequestStatus]: the last change of each request, the most recently changed first (changed_at descending, then request number ascending).\n- Notices:\n  - async def create_notice(self, payload: RequestNotice) -> RequestNotice: appends to notices_path.\n  - async def list_notices(self, company: str, channel: NoticeChannel) -> List[RequestNotice]: that company's notices on that channel, newest first (created_at descending).\n- Webhooks:\n  - async def create_webhook(self, payload: RequestWebhook) -> RequestWebhook: appends to webhooks_path.\n  - async def list_webhooks(self, request: int) -> List[RequestWebhook]: that request's webhooks, oldest first.\n- Errors:\n  - A line that does not validate raises SERequestStatusRecordUnreadableError for a status, SERequestNoticeRecordUnreadableError for a notice and SERequestWebhookRecordUnreadableError for a webhook.\n  - The file errors of the base stay as they are: SEJsonLinesFileUnwritableError and SEJsonLinesFileUnreadableError of erp_devops.storage.bases.exceptions.json_lines_file_errors.\n  - A missing file reads as empty.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_status_storage_errors.py.\n  - SERequestStatusStorageError(Exception), then SERequestNoticeRecordUnreadableError, SERequestStatusRecordUnreadableError, SERequestWebhookRecordUnreadableError, all subclasses of SERequestStatusStorageError.\n  - erp_devops.storage.request.exceptions re-exports them beside the existing intake record errors, with a sorted __all__.\n\n2. erp_devops.storage.request.vote.RequestVoteRepository(JsonLinesRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int], BaseRepository[RequestVote, Tuple[int, str], RequestVote, NoPayload, int])\n- def __init__(self, votes_path: Path, logger: Optional[Logger] = None) -> None\n- async def create(self, payload: RequestVote) -> RequestVote: appends one line, a counted vote or its withdrawal, and returns it.\n- async def read(self, key: Tuple[int, str]) -> Optional[RequestVote]: the last line of that (request, company), counted or withdrawn. None when there is none.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raises SEOperationNotSupportedError.\n- async def delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError, since a withdrawal is a WITHDRAWN line.\n- async def list(self, query: int) -> List[RequestVote]: the votes on request query whose last line is COUNTED, one per company, oldest first.\n- Exceptions:\n  - File: erp_devops/storage/request/exceptions/request_vote_storage_errors.py.\n  - SERequestVoteStorageError(Exception), then SERequestVoteRecordUnreadableError(SERequestVoteStorageError), raised for a line that does not validate.\n  - Re-exported by erp_devops.storage.request.exceptions.\n\nBoth repositories:\n- The blocking file work runs through asyncio.to_thread.\n- **A log never holds a company, a reporter, a reason or a text: only request numbers, counts and paths.**",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Request status service: GitHub events, notices, webhooks and the feature-factory offer",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K08",
      "K09",
      "K10",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/request/exceptions/request_status_errors.py"
    ],
    "brief": "Write RequestStatusService in backend/devops so that K05's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D432 (docs/specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md).\n\nWhat to do:\n- Build the class the way erp_devops.service.request.request.RequestService and erp_devops.service.spend.budget.BudgetService are built: the repositories and catalogue as optional constructor arguments, the cursor helpers as private methods, and _unsupported for update and delete.\n- service/request/ then holds three Python files, and service/request/exceptions/ four after this task (five after K13).\n- Follow AGENT.md: Layout (service imports storage, never api), File shape (sync methods before async ones in each banner), Logging (never a company, reporter, reason, title or text, a WARNING for each skipped change, an ERROR before each raise), Exceptions, Docstrings and Typing.\n\nInterface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).\n- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.\n- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.\n- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.\n- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.\n- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = \"studied\", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.\n- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).\n\nRepositories:\n- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.\n- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].\n\nClassVars:\n- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}\n- CURSOR_PREFIX: str = \"o\"\n- CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\")\n- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults:\n  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))\n  - RequestVoteRepository(Path(config.votes_path))\n  - RequestRepository(Path(intake.records_dir))\n  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))\n  - clock None means datetime.now(UTC).\n\nReporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).\n\nasync def create(self, payload: RequestStatus) -> RequestStatus\n- current is the last change of payload.request, or RECEIVED when there is none.\n- No reporter raises SERequestStatusUnknownRequestError.\n- The same status and release as the last change returns that change and writes nothing.\n- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.\n- A payload without a title takes the last change's title.\n- What it writes:\n  - the change;\n  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;\n  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;\n  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text(\"shipped\", release);\n  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text(\"studied-again\").\n- Returns the stored change.\n\nasync def record(self, event: GithubRequestEvent) -> List[RequestStatus]\n- Returns the changes made, possibly none.\n- Mapping:\n  - OPENED gives RECEIVED.\n  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.\n  - MILESTONED gives PLANNED when the milestone, with one leading \"v\" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.\n  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.\n  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.\n- changed_at = event.occurred_at and title = event.title.\n- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.\n\nasync def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)\n- No reporter raises SERequestStatusUnknownRequestError.\n- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.\n- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts[\"factory-offer-reason\"], changed_at = clock)).\n- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text(\"factory-offer\") and factory_link None until F19 exists.\n- Returns those notices.\n\nOther public methods:\n- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).\n- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.\n- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.\n- async def list(self, query: RequestStatusQuery) -> ListPage\n  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).\n  - Items are RequestStatusItem.model_dump(mode=\"json\"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).\n  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode=\"json\"), paged the same way.\n- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.\n- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.\n- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.\n\n**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request/status -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.",
    "interface": "erp_devops.service.request.status.RequestStatusService(BaseService[RequestStatus, int, RequestStatus, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items: List[Dict[str, JsonValue]], next_cursor: Optional[str], total: int, facets).\n- erp_models.records.request.status.RequestStatus: request, status: RequestState, release, reason, title, changed_at. A PLANNED or SHIPPED status needs a release, and a DECLINED one needs a reason.\n- erp_models.records.request.notice.notice.RequestNotice: request, company, reporter: Optional[str], channel: NoticeChannel, kind: NoticeKind, status, release, reason, text, ai_disclosed, factory_link, created_at. NoticeChannel (APP, EMAIL) and NoticeKind (FACTORY_OFFER, SHIPPED, STATUS_CHANGED, STUDIED_AGAIN) are in erp_models.records.request.notice.enums.\n- erp_models.records.request.webhook.webhook.RequestWebhook: event = REQUEST_STATUS_CHANGED, request, company, status, release, reason, occurred_at.\n- erp_models.records.request.vote.vote.RequestVote, with VoteState COUNTED and WITHDRAWN.\n- erp_models.schema.requests.request.github_event.github_event.GithubRequestEvent: action: GithubEventAction (OPENED, LABELED, MILESTONED, CLOSED, PUBLISHED), request: Optional[int], title, label, milestone, state_reason: Optional[GithubStateReason] (COMPLETED, NOT_PLANNED), reason, release, occurred_at.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company, cursor: Optional[str], limit: int = 50.\n- erp_models.schema.responses.request.status_item.status_item.RequestStatusItem: reference, request: Optional[int], kind, status, release, reason, changed_at: Optional[datetime].\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold = 25, studied_label = \"studied\", statuses_path, notices_path, webhooks_path, votes_path, notice_catalog_path.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing): records_dir.\n- erp_models.catalogs.request.notice_catalog.notice_catalog.RequestNoticeCatalog: texts: Dict[str, str], ai_disclosure, text(key, release=None, reason=None) -> str, and load(path).\n\nRepositories:\n- erp_devops.storage.request.status.RequestStatusRepository(statuses_path, notices_path, webhooks_path, logger): create, read(int), list(int), list_latest(), create_notice, list_notices(company, channel), create_webhook, list_webhooks(request).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path, logger): create, read((request, company)), list(request) giving the counted votes.\n- erp_devops.storage.request.request.RequestRepository(records_dir, logger) (existing): create(IntakeRecord), list(IntakeRecordQuery) -> List[IntakeRecord].\n\nClassVars:\n- TRANSITIONS: Dict[RequestState, Tuple[RequestState, ...]] = {RECEIVED: (STUDIED, PLANNED, DECLINED), STUDIED: (PLANNED, DECLINED), PLANNED: (PLANNED, SHIPPED, DECLINED), DECLINED: (STUDIED,), SHIPPED: ()}\n- CURSOR_PREFIX: str = \"o\"\n- CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\")\n- CHANNELS: Tuple[NoticeChannel, ...] = (NoticeChannel.APP, NoticeChannel.EMAIL)\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, statuses: Optional[RequestStatusRepository] = None, votes: Optional[RequestVoteRepository] = None, requests: Optional[RequestRepository] = None, catalog: Optional[RequestNoticeCatalog] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults:\n  - RequestStatusRepository(Path(config.statuses_path), Path(config.notices_path), Path(config.webhooks_path))\n  - RequestVoteRepository(Path(config.votes_path))\n  - RequestRepository(Path(intake.records_dir))\n  - RequestNoticeCatalog.load(Path(config.notice_catalog_path))\n  - clock None means datetime.now(UTC).\n\nReporters: the reporters of request N are the intake records whose ticket_number is N and whose route is IntakeRoute.PUBLIC_ISSUE (erp_models.schema.requests.request.intake_submission.enums). Records of the PRIVATE_ADVISORY or PERSON routes never reach a status, a notice or a webhook (BR-F25-12).\n\nasync def create(self, payload: RequestStatus) -> RequestStatus\n- current is the last change of payload.request, or RECEIVED when there is none.\n- No reporter raises SERequestStatusUnknownRequestError.\n- The same status and release as the last change returns that change and writes nothing.\n- With no history, a RECEIVED payload is recorded. Otherwise a payload.status not in TRANSITIONS[current] raises SERequestStatusTransitionError.\n- A payload without a title takes the last change's title.\n- What it writes:\n  - the change;\n  - for each reporter and each of CHANNELS, a RequestNotice: company and reporter from the record; kind SHIPPED when the status is SHIPPED, else STATUS_CHANGED; text = catalog.text(status value, release, reason); ai_disclosed True; created_at from the clock;\n  - one RequestWebhook per distinct reporter company, with occurred_at = payload.changed_at;\n  - when SHIPPED, a SHIPPED notice to each company with a counted vote (reporter None) on each channel, with text catalog.text(\"shipped\", release);\n  - when STUDIED after DECLINED, a STUDIED_AGAIN notice to each voting company on each channel, with text catalog.text(\"studied-again\").\n- Returns the stored change.\n\nasync def record(self, event: GithubRequestEvent) -> List[RequestStatus]\n- Returns the changes made, possibly none.\n- Mapping:\n  - OPENED gives RECEIVED.\n  - LABELED with label == config.studied_label gives STUDIED. Any other label gives nothing.\n  - MILESTONED gives PLANNED when the milestone, with one leading \"v\" removed, matches RequestStatus.RELEASE_PATTERN, with release = that milestone. Any other milestone gives nothing.\n  - CLOSED with state_reason NOT_PLANNED gives DECLINED with reason = event.reason. A reason of None raises SERequestStatusReasonMissingError. Any other CLOSED gives nothing.\n  - PUBLISHED gives SHIPPED, with release = event.release, for every request whose last change is PLANNED with that release.\n- changed_at = event.occurred_at and title = event.title.\n- An issue that no reporter files is skipped with a DEBUG log. A change outside TRANSITIONS is skipped with a WARNING log. Neither raises.\n\nasync def offer_factory(self, request: int) -> List[RequestNotice] (BR-F25-10)\n- No reporter raises SERequestStatusUnknownRequestError.\n- When the reporters' and counted voters' companies are more than one, it raises SERequestStatusFactoryOfferRefusedError.\n- Otherwise it calls create(RequestStatus(DECLINED, reason = catalog.texts[\"factory-offer-reason\"], changed_at = clock)).\n- Then it writes a FACTORY_OFFER notice to each reporter on each channel, with text catalog.text(\"factory-offer\") and factory_link None until F19 exists.\n- Returns those notices.\n\nOther public methods:\n- async def study_again(self, request: int) -> RequestStatus: create(STUDIED, changed_at = clock), from DECLINED (BR-F25-17).\n- async def get(self, key: int) -> Optional[RequestStatus]: the last change, None when there is none.\n- async def get_own(self, company: str, request: int) -> RequestStatusItem: the status of a request that company reported. SEReadNotFoundError (erp_devops.service.exceptions) when it reported none, the same answer for another company's request.\n- async def list(self, query: RequestStatusQuery) -> ListPage\n  - The intake records whose submission.request.company is query.company and whose route is PUBLIC_ISSUE, in the order of RequestRepository.list(IntakeRecordQuery(recently_changed_first=True)).\n  - Items are RequestStatusItem.model_dump(mode=\"json\"): reference = submission_id, request = ticket_number, kind, and the status, release, reason and changed_at of the last change (RECEIVED and None when there is none).\n  - total is the number of matching records. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n- async def list_notices(self, query: RequestStatusQuery) -> ListPage: the APP notices of query.company, newest first, as RequestNotice.model_dump(mode=\"json\"), paged the same way.\n- async def list_declined(self) -> List[RequestStatus]: the last changes whose status is DECLINED, the most recently changed first.\n- async def update(self, key: int, change: NoPayload) -> RequestStatus and async def delete(self, key: int) -> None raise self._unsupported(...), that is SEOperationNotSupportedError.\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_status_errors.py, re-exported by erp_devops.service.request.exceptions.\n- SERequestStatusError(Exception), then SERequestStatusFactoryOfferRefusedError, SERequestStatusReasonMissingError, SERequestStatusTransitionError, SERequestStatusUnknownRequestError, all subclasses of SERequestStatusError.\n\n**No company, reporter, reason, title or text is logged: only request numbers, statuses and counts.**",
    "wave": 4
  },
  {
    "id": "K13",
    "title": "Request vote service: one vote per company, withdrawal, public list and threshold",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K12"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/vote.py",
      "backend/devops/src/erp_devops/service/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/request/exceptions/request_vote_errors.py"
    ],
    "brief": "Write RequestVoteService in backend/devops so that K06's tests pass. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md), the service and repository layers (docs/technical/architecture/service-and-repository-layers.md).\n\nWhat to do:\n- The service builds the RequestStatusService it needs when it is given none (AGENT.md, \"A service builds its own repositories, and the services it needs\").\n- Add the vote error family and its re-exports to erp_devops.service.request.exceptions, keeping K12's.\n- service/request/exceptions/ then holds five Python files, the limit.\n- Follow AGENT.md: Layout, File shape (sync methods before async ones), Logging (never a company, an ERROR before each raise), Exceptions, Docstrings and Typing.\n\nInterface (the tests and the code meet on it): erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.\n- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.\n- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.\n\nerp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):\n- async get(request: int) -> Optional[RequestStatus]\n- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.\n- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.\n- async create(payload: RequestStatus) -> RequestStatus\n\nClassVars: CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\").\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).\n\nasync def create(self, payload: VoteCasting) -> RequestVote\n- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.\n- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.\n- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).\n- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.\n- Returns the vote.\n\nOther public methods:\n- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.\n- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported(\"update\"), that is SEOperationNotSupportedError.\n- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).\n  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.\n  - Items are PublicRequest.model_dump(mode=\"json\"), with no company or person in any item.\n  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.\n- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.\n\n**No company is logged: only request numbers and counts.**",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes on the new files.",
    "interface": "erp_devops.service.request.vote.RequestVoteService(BaseService[RequestVote, Tuple[int, str], VoteCasting, NoPayload, RequestStatusQuery])\n\nBase and models:\n- BaseService is erp_devops.service.bases.base.BaseService. Its list returns erp_models.paging.list_page.list_page.ListPage (items, next_cursor, total, facets).\n- erp_models.records.request.vote.vote.RequestVote: request: int, company: str, voted_at: datetime, state: VoteState = COUNTED. VoteState (COUNTED, WITHDRAWN) is in erp_models.records.request.vote.enums.\n- erp_models.schema.requests.request.vote_casting.vote_casting.VoteCasting: request: int, company: str.\n- erp_models.schema.requests.request.status_query.status_query.RequestStatusQuery: company: str, cursor: Optional[str] = None, limit: int = 50.\n- erp_models.schema.responses.request.public_request.public_request.PublicRequest: request, title: Optional[str], reason: str, votes: int, voted: bool, declined_at: datetime. It has no company or person field.\n- erp_models.configuration.request.status_config.status_config.RequestStatusConfig: vote_threshold: int = 25, votes_path, and the other paths.\n- erp_models.configuration.request.intake_config.intake_config.IntakeConfig (existing).\n- erp_devops.storage.request.vote.RequestVoteRepository(votes_path: Path, logger): create(RequestVote), read((request, company)) giving the last line counted or withdrawn, list(request) giving the counted votes one per company.\n\nerp_devops.service.request.status.RequestStatusService(config, intake, statuses=None, votes=None, requests=None, catalog=None, clock=None, logger=None):\n- async get(request: int) -> Optional[RequestStatus]\n- async list_declined() -> List[RequestStatus]: the last changes that are DECLINED, the most recently changed first.\n- async study_again(request: int) -> RequestStatus: DECLINED to STUDIED, which notifies the voting companies with STUDIED_AGAIN notices.\n- async create(payload: RequestStatus) -> RequestStatus\n\nClassVars: CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\").\n\nConstructor:\n- def __init__(self, config: RequestStatusConfig, intake: IntakeConfig, votes: Optional[RequestVoteRepository] = None, statuses: Optional[RequestStatusService] = None, clock: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) -> None\n- Defaults: RequestVoteRepository(Path(config.votes_path)) and RequestStatusService(config, intake, clock=clock, logger=logger). clock None means datetime.now(UTC).\n\nasync def create(self, payload: VoteCasting) -> RequestVote\n- When the last status of payload.request (statuses.get) is missing or not DECLINED, it raises SERequestVoteNotPublicError.\n- When payload.company already has a COUNTED vote on it, it raises SERequestVoteDuplicateError.\n- Otherwise it appends RequestVote(request, company, voted_at = clock, state COUNTED).\n- Then, when the counted votes are strictly more than config.vote_threshold, it calls await statuses.study_again(request): 26 votes with a threshold of 25 make the request studied again, and 25 leave it declined.\n- Returns the vote.\n\nOther public methods:\n- async def get(self, key: Tuple[int, str]) -> Optional[RequestVote]: the counted vote of (request, company), None when there is none or it was withdrawn.\n- async def delete(self, key: Tuple[int, str]) -> None: withdraws the vote by appending it again with state WITHDRAWN and voted_at = clock. No counted vote raises SERequestVoteNotFoundError. The company may vote again afterwards.\n- async def update(self, key: Tuple[int, str], change: NoPayload) -> RequestVote: raise self._unsupported(\"update\"), that is SEOperationNotSupportedError.\n- async def list(self, query: RequestStatusQuery) -> ListPage: the public list (BR-F25-17).\n  - One PublicRequest per entry of statuses.list_declined(), in that order: request, title, reason, votes = the number of counted votes, voted = whether query.company has a counted vote, declined_at = changed_at.\n  - Items are PublicRequest.model_dump(mode=\"json\"), with no company or person in any item.\n  - total is the number of declined requests. next_cursor is the base64 of CURSOR_PREFIX plus the next offset, or None.\n  - A bad cursor raises SEReadInvalidCursorError (erp_devops.service.exceptions).\n\nErrors:\n- File: erp_devops/service/request/exceptions/request_vote_errors.py, re-exported by erp_devops.service.request.exceptions with a sorted __all__.\n- SERequestVoteError(Exception), then SERequestVoteDuplicateError, SERequestVoteNotFoundError, SERequestVoteNotPublicError, all subclasses of SERequestVoteError.\n\n**No company is logged: only request numbers and counts.**",
    "wave": 5
  },
  {
    "id": "K14",
    "title": "Request status and request vote routes, wiring and problem answers",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K12",
      "K13"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request_status/__init__.py",
      "backend/devops/src/erp_devops/api/v1/request_status/request_status.py",
      "backend/devops/src/erp_devops/api/v1/request_vote/__init__.py",
      "backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py",
      "backend/devops/src/erp_devops/api/role_guard.py",
      "backend/devops/src/erp_devops/api/exception_handlers/run_problem.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/tests/api/openapi-before.json"
    ],
    "brief": "Write the api layer of T1.26 in backend/devops so that K07's tests pass, with the whole devops suite still green. Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), the performance requirement (docs/specs/05-non-functional/performance.md), D438 and the repository layout (docs/specs/06-decisions/technical/d438-repository-layout.md, docs/technical/architecture/repository-layout.md).\n\nWhat to do:\n- Write both routers as class routers on ResourceRouter, the way erp_devops.api.v1.budget.budget.BudgetsRouter is written: RoleGuard dependencies per route, add_api_route in the pinned order (/notices before /{request_id}), no business rule, and an INFO log in every endpoint.\n- Each endpoint docstring follows BudgetsRouter: a Google docstring with no form feed line (\\f), since tests/conventions/endpoints only allows a form feed in module-level endpoints.\n- Add RoleGuard.ADMINISTRATOR.\n- Add the problem answers to RunProblemHandler.\n- Wire both services and routers in AppFactory.build(), passing the services rather than storing them on app.state, so that api/dependencies.py is unchanged and api imports no storage.\n- Regenerate backend/devops/tests/api/openapi-before.json from the built application, as json.dumps(app.openapi(), indent=2, sort_keys=True) plus a final newline, so that tests/api/test_openapi.py passes.\n- api/ keeps four Python files and api/exception_handlers/ four.\n- Follow AGENT.md: Layout, File shape, Logging (never a company or a header value), Docstrings and Typing.\n\nInterface (the tests and the code meet on it): erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\". It sits beside HEADER = \"X-SimpleERP-Role\", MAINTAINER = \"maintainer\", HOSTING_ENGINEER = \"hosting-engineer\" and OWNER = \"owner\". A missing or unknown role answers 403.\n\nerp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)\n- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-statuses\"\n  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request statuses\"], with the routes added in this order:\n  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode=\"json\").\n  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.\n  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.\n  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.\n  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.\n- Endpoints:\n  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]\n  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem\n  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse\n- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.\n\nerp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-votes\"\n  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n  - BODY_KEYS: Tuple[str, ...] = (\"request_id\",)\n- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request votes\"], with the routes added in this order:\n  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.\n  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {\"request_id\": int}, and any other key answers 422. 201 with {\"request_id\": int, \"state\": \"counted\", \"voted_at\": ISO text}, never the company.\n  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.\n- Endpoints:\n  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse\n  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response\n\nServices called, each with its errors:\n- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.\n- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.\n- All of these errors are re-exported by erp_devops.service.request.exceptions.\n\nProblem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:\n- ANSWERS map these to the code ProblemHandler.REQUEST_CODE (\"DEVOPS-REQUEST-01\"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.\n- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.\n- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.\n\nerp_devops.api.app.AppFactory.build():\n- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);\n- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);\n- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;\n- adds the TAGS {\"name\": \"Request statuses\", ...} and {\"name\": \"Request votes\", ...}.\n- The application then serves 33 endpoints, every one an async def.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes in full, including tests/api/test_app.py with 33 endpoints and tests/api/test_openapi.py. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\". It sits beside HEADER = \"X-SimpleERP-Role\", MAINTAINER = \"maintainer\", HOSTING_ENGINEER = \"hosting-engineer\" and OWNER = \"owner\". A missing or unknown role answers 403.\n\nerp_devops.api.v1.request_status.request_status.RequestStatusRouter(ResourceRouter)\n- ResourceRouter is erp_devops.api.v1.resource.ResourceRouter, with the abstract property router.\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-statuses\"\n  - RECORDERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - OFFERERS: Tuple[str, ...] = (RoleGuard.MAINTAINER,)\n  - READERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n- def __init__(self, statuses: RequestStatusService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request statuses\"], with the routes added in this order:\n  1. POST /v1/request-statuses/github-events, to record_event (RECORDERS): 200. The body is a GithubRequestEvent mapping, and the answer is a JSON list of the changes made, each RequestStatus.model_dump(mode=\"json\").\n  2. GET /v1/request-statuses/notices, to notices (READERS): query cursor and limit. The answer is a ListPage of the caller company's in-app notices.\n  3. GET /v1/request-statuses, to statuses (READERS): query cursor and limit. The answer is a ListPage of RequestStatusItem items, the caller company's own requests only.\n  4. GET /v1/request-statuses/{request_id}, to status (READERS): a RequestStatusItem. An unknown request or another company's request answers 404.\n  5. POST /v1/request-statuses/{request_id}/factory-offer, to offer_factory (OFFERERS): 201 with the JSON list of the RequestNotice dumps.\n- Endpoints:\n  - async def record_event(self, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> List[Dict[str, JsonValue]]\n  - async def notices(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def statuses(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def status(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> RequestStatusItem\n  - async def offer_factory(self, request_id: Annotated[int, Path(ge=1, description=...)]) -> JSONResponse\n- The company is the COMPANY_HEADER value. A missing or blank header raises HTTPException 403.\n\nerp_devops.api.v1.request_vote.request_vote.RequestVoteRouter(ResourceRouter)\n- ClassVars:\n  - COMPANY_HEADER: str = \"X-SimpleERP-Company\"\n  - PREFIX: str = \"/v1/request-votes\"\n  - VOTERS: Tuple[str, ...] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n  - BODY_KEYS: Tuple[str, ...] = (\"request_id\",)\n- def __init__(self, votes: RequestVoteService, logger: Optional[Logger] = None) -> None\n- @property def router(self) -> APIRouter: tags=[\"Request votes\"], with the routes added in this order:\n  1. GET /v1/request-votes/public, to public (VOTERS): query cursor and limit. A ListPage of PublicRequest items with no company or person name.\n  2. POST /v1/request-votes, to cast (VOTERS): the body is exactly {\"request_id\": int}, and any other key answers 422. 201 with {\"request_id\": int, \"state\": \"counted\", \"voted_at\": ISO text}, never the company.\n  3. DELETE /v1/request-votes/{request_id}, to withdraw (VOTERS): 204.\n- Endpoints:\n  - async def public(self, request: Request, cursor: Annotated[Optional[str], Query(description=...)] = None, limit: Annotated[int, Query(description=...)] = 50) -> ListPage\n  - async def cast(self, request: Request, payload: Annotated[Dict[str, JsonValue], Body(description=...)]) -> JSONResponse\n  - async def withdraw(self, request: Request, request_id: Annotated[int, Path(ge=1, description=...)]) -> Response\n\nServices called, each with its errors:\n- erp_devops.service.request.status.RequestStatusService: record(GithubRequestEvent) -> List[RequestStatus], list_notices(RequestStatusQuery) -> ListPage, list(RequestStatusQuery) -> ListPage, get_own(company, request) -> RequestStatusItem (SEReadNotFoundError), offer_factory(request) -> List[RequestNotice]. Its errors are SERequestStatusUnknownRequestError, SERequestStatusTransitionError, SERequestStatusFactoryOfferRefusedError and SERequestStatusReasonMissingError.\n- erp_devops.service.request.vote.RequestVoteService: create(VoteCasting) -> RequestVote, delete((request, company)), list(RequestStatusQuery) -> ListPage. Its errors are SERequestVoteDuplicateError, SERequestVoteNotPublicError and SERequestVoteNotFoundError.\n- All of these errors are re-exported by erp_devops.service.request.exceptions.\n\nProblem answers, added to erp_devops.api.exception_handlers.run_problem.RunProblemHandler:\n- ANSWERS map these to the code ProblemHandler.REQUEST_CODE (\"DEVOPS-REQUEST-01\"): SERequestStatusUnknownRequestError 404, SERequestStatusTransitionError 409, SERequestStatusFactoryOfferRefusedError 409, SERequestStatusReasonMissingError 422, SERequestVoteDuplicateError 409, SERequestVoteNotPublicError 409, SERequestVoteNotFoundError 404.\n- SEInvalidGithubRequestEventException, SEInvalidVoteCastingException, SEInvalidRequestStatusQueryException and SEInvalidRequestStatusException join FIELD_ERRORS, answered 422 with the field at fault named.\n- The existing SEReadNotFoundError (404) and SEReadInvalidCursorError (422) answers stay.\n\nerp_devops.api.app.AppFactory.build():\n- builds RequestStatusService(config.request_status, with notice_catalog_path located by _locate, the located intake config, logger=self.logger);\n- builds RequestVoteService(the same config, intake, statuses=that service, logger=self.logger);\n- includes RequestStatusRouter(...).router and RequestVoteRouter(...).router;\n- adds the TAGS {\"name\": \"Request statuses\", ...} and {\"name\": \"Request votes\", ...}.\n- The application then serves 33 endpoints, every one an async def.",
    "wave": 6
  },
  {
    "id": "K15",
    "title": "READMEs and graphs of backend/devops and backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K08",
      "K09",
      "K10",
      "K11",
      "K12",
      "K13",
      "K14"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/models/README.md",
      "backend/models/.graphify/graph.svg",
      "backend/models/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update the READMEs of the two packages that T1.26 changes (TKT-29, the readme skill in .claude/skills/readme/). Ticket: docs/tickets/T1.26/TICKET.md.\n\nSpecifications applied: UC-F25-14, UC-F25-15, UC-F25-16, UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to write:\n- backend/devops/README.md describes:\n  - the request statuses computed from GitHub events;\n  - the notices in the app and by email, with the AI disclosed;\n  - the \"request status changed\" webhook outbox;\n  - the feature-factory offer;\n  - the public declined list and the votes with their threshold;\n  - the new request_status section of conf/app.yaml and conf/catalogs/request-notices.yaml;\n  - the eight new routes and their roles, with the X-SimpleERP-Company header.\n  Update its Mermaid diagram.\n- backend/models/README.md lists the new records (notice, vote, webhook), the extended RequestStatus, RequestStatusConfig, RequestNoticeCatalog and the schema models.\n- Redraw each graph with `python3 .claude/scripts/docs/readmes.py graph --folder <folder>`.\n- Do not touch backend/README.md, backend/models/importers.yaml or any docs/technical page. backend/README.md is a container that the integration redraws. docs/technical/operations/devops.md and docs/technical/delivery/ci-cd-and-stages.md are held by T1.36.\n- Plain British English, no em dash.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/models` print nothing.",
    "interface": "",
    "wave": 7
  },
  {
    "id": "K16",
    "title": "One shared paging base, clock and company provider in devops",
    "agent": "implementer",
    "depends_on": [
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/bases/paged.py",
      "backend/devops/src/erp_devops/service/github/user/feature.py",
      "backend/devops/src/erp_devops/service/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/vote.py",
      "backend/devops/src/erp_devops/utils/clock/__init__.py",
      "backend/devops/src/erp_devops/utils/clock/clock.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/v1/request_status/request_status.py",
      "backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py",
      "backend/devops/tests/service/bases/test_paged.py",
      "backend/devops/tests/utils/clock/test_clock.py",
      "backend/devops/tests/api/test_dependencies.py",
      "backend/devops/tests/api/openapi-before.json",
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/tests/service/bases/sample_paged.py"
    ],
    "brief": "Remove the duplicated paging, clock and company helpers of backend/devops, so that each exists once, with the whole devops suite and tests/conventions still green and every route answering exactly as before. Ticket: docs/tickets/T1.26/TICKET.md. The person asked for it at the code review (no redundancy, AGENT.md \"One service and one repository per entity\" and \"Classes of one layer that share a public method name share a base class\").\n\nToday the same code is copied:\n- CURSOR_PREFIX, CURSOR_PATTERN, _encode and _offset_of in UserFeatureService (service/github/user/feature.py), UserTicketService (service/github/user/ticket/ticket.py), RequestService (service/request/request.py), RequestStatusService (service/request/status.py) and RequestVoteService (service/request/vote.py); LIMIT_MIN, LIMIT_MAX and _check_limit in the first three.\n- _now (the given clock, or datetime.now(UTC)) in RequestService, RequestStatusService and RequestVoteService.\n- COMPANY_HEADER = \"X-SimpleERP-Company\" and _company_of (403 with detail \"SECompanyMissing\" when the header is missing or blank) in RequestStatusRouter (api/v1/request_status/request_status.py) and RequestVoteRouter (api/v1/request_vote/request_vote.py).\n\nWhat to do:\n- service/bases/paged.py: PagedService, a generic subclass of erp_devops.service.bases.base.BaseService with the same type parameters, holding CURSOR_PREFIX, CURSOR_PATTERN, LIMIT_MIN, LIMIT_MAX and the helpers _encode(offset) -> str, _offset_of(cursor) -> int (raises SEReadInvalidCursorError) and _check_limit(limit) -> None (raises SEReadInvalidLimitError), with the bodies, logs and messages they have today. The five services subclass PagedService instead of BaseService and lose their copies. A service that does not check limits today simply does not call _check_limit.\n- utils/clock/clock.py: Clock, built from an optional Callable[[], datetime] and a logger, with now() -> datetime returning the given clock's time, or datetime.now(UTC) without one, logging as _now does today. The three services keep their clock constructor argument (the tests pass it), build a Clock from it, and call it instead of their _now copy; RequestVoteService still hands the same clock to the RequestStatusService it builds.\n- api/dependencies.py: get_company(request: Request) -> str, the provider that reads X-SimpleERP-Company, strips it, logs at ERROR and raises HTTPException(403, detail=\"SECompanyMissing\") when it is missing or blank, and never logs the company. Both routers take the company through Depends(get_company) and lose COMPANY_HEADER and _company_of. The provider reads the Request, so the OpenAPI document must not change: tests/api/test_openapi.py passes with openapi-before.json as it is; regenerate it only if the test proves the document changed.\n- Tests: backend/devops/tests/service/bases/test_paged.py (a sample PagedService, as tests/service/bases/sample.py does for BaseService: round trip of a cursor, None is offset 0, a foreign or tampered cursor and a bool or out-of-range limit refused with their exceptions), backend/devops/tests/utils/clock/test_clock.py (the given clock is used, the system time is timezone-aware UTC without one), and the get_company cases in backend/devops/tests/api/test_dependencies.py (present, stripped, missing and blank). The existing service and route tests stay unchanged and pass.\n- backend/devops/README.md: name PagedService, Clock and get_company where the README describes the service bases, the utils and the api dependencies, then redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.\n- Follow AGENT.md: Layout (utils imports only utils and erp_models), File shape (one class per file, async after sync, banners, five Python files per folder at most), Imports, Typing, Docstrings and Logging.\n\nInterface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService(BaseService[...]) with ClassVars CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\"), LIMIT_MIN: int = 1, LIMIT_MAX: int = 50, and _encode(offset: int) -> str, _offset_of(cursor: Optional[str]) -> int, _check_limit(limit: int) -> None. erp_devops.utils.clock.clock.Clock(source: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) with now() -> datetime. erp_devops.api.dependencies.get_company(request: Request) -> str.",
    "done_when": "Each of CURSOR_PREFIX, CURSOR_PATTERN, _encode, _offset_of, _check_limit, _now, COMPANY_HEADER and _company_of is defined at most once under backend/devops/src (grep proves it); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; tests/api/test_openapi.py passes; ruff check, ruff format --check and mypy pass on the changed files; readmes.py check prints nothing for backend/devops.",
    "interface": "erp_devops.service.bases.paged.PagedService(BaseService[...]) with ClassVars CURSOR_PREFIX: str = \"o\", CURSOR_PATTERN: re.Pattern[str] = re.compile(r\"o[0-9]{1,9}\"), LIMIT_MIN: int = 1, LIMIT_MAX: int = 50, and _encode(offset: int) -> str, _offset_of(cursor: Optional[str]) -> int, _check_limit(limit: int) -> None. erp_devops.utils.clock.clock.Clock(source: Optional[Callable[[], datetime]] = None, logger: Optional[Logger] = None) with now() -> datetime. erp_devops.api.dependencies.get_company(request: Request) -> str.",
    "wave": 8
  },
  {
    "id": "K17",
    "title": "Shared page builder, no logger passed, idempotent factory offer",
    "agent": "implementer",
    "depends_on": [
      "K16"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/bases/paged.py",
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/vote.py",
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/tests/service/bases/test_paged.py",
      "backend/devops/tests/service/request/status/test_factory_offer.py"
    ],
    "brief": "Close four follow-ups of T1.26's review round (docs/tickets/T1.26/REVIEW.md) that the person asked to fix before the push, with the whole devops suite and tests/conventions still green and every route answering as before. Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- No redundancy: move RequestStatusService._page (service/request/status.py) into PagedService (service/bases/paged.py) unchanged, and make RequestVoteService.list (service/request/vote.py) use it instead of building its ListPage by hand. Add its cases to backend/devops/tests/service/bases/test_paged.py (a full page with a next cursor, the last page without one). Remove the empty 'Internal Helpers Methods' banner of RequestVoteService.\n- Never pass a logger when creating a class (the person's rule, AGENT.md Logging: the class makes its own getLogger(__name__)): in RequestStatusService, RequestVoteService and RequestService, build Clock, the repositories and RequestStatusService without the logger argument, as UserFeatureService and UserTicketService already do. Constructors keep their own optional logger parameter.\n- BR-F25-10: offer_factory on a request that is already declined returns an empty list and writes no new FACTORY_OFFER notice, so that offering twice is a no-op. Add the test to backend/devops/tests/service/request/status/test_factory_offer.py.\n- api/app.py: the AppFactory Notes no longer say that the status and vote services are kept off app.state 'so that api/dependencies.py is unchanged'; give the true reason or drop it.\n- Follow AGENT.md: File shape, Typing, Docstrings and Logging.\n\nInterface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService gains _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int) -> ListPage, moved unchanged from RequestStatusService._page; RequestStatusService and RequestVoteService both call it and keep no copy. RequestStatusService.offer_factory(request: int) -> List[RequestNotice] returns [] and writes no notice when the request is already declined.",
    "done_when": "ListPage( appears once under backend/devops/src/erp_devops/service (in paged.py); no 'logger)' or 'logger=logger' argument remains where the four services build a class; offering the factory twice writes one set of notices (test); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files.",
    "interface": "erp_devops.service.bases.paged.PagedService gains _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int) -> ListPage, moved unchanged from RequestStatusService._page; RequestStatusService and RequestVoteService both call it and keep no copy. RequestStatusService.offer_factory(request: int) -> List[RequestNotice] returns [] and writes no notice when the request is already declined.",
    "wave": 9
  },
  {
    "id": "K18",
    "title": "README states the outbox, not sent email",
    "agent": "doc-writer",
    "depends_on": [
      "K17"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Correct backend/devops/README.md where it says more than the code does (T1.26 review follow-up, TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- Lines about 28 and 231 say the customer is told 'by email' and that the email notices are 'in place'. The code only writes each email notice to the notices outbox file and each 'request status changed' webhook to the webhooks outbox file; nothing sends either yet. Say so, in the words items 2 and 3 of 'How it works' already use.\n- Name PagedService._page where the README describes the service bases, as K17 moves it there.\n- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.",
    "done_when": "backend/devops/README.md no longer says notices are sent by email; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.",
    "interface": "",
    "wave": 10
  },
  {
    "id": "K19",
    "title": "Shared list and GitHub read helpers in the service bases",
    "agent": "implementer",
    "depends_on": [
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/bases/paged.py",
      "backend/devops/src/erp_devops/service/bases/user_issue.py",
      "backend/devops/src/erp_devops/service/github/user/feature.py",
      "backend/devops/src/erp_devops/service/github/user/ticket/ticket.py",
      "backend/devops/src/erp_devops/service/request/request.py",
      "backend/devops/tests/service/bases/test_paged.py",
      "backend/devops/tests/service/bases/sample_paged.py"
    ],
    "brief": "Remove the method bodies that T1.26's devops services still repeat, as the person asked before the push (NO REDUNDANCY), with every route answering exactly as before and the whole devops suite and tests/conventions green. Ticket: docs/tickets/T1.26/TICKET.md.\n\nToday UserFeatureService (service/github/user/feature.py), UserTicketService (service/github/user/ticket/ticket.py) and RequestService (service/request/request.py) each hold the same _facets, the same filtered _page(rows, filters, offset, limit) and the same _view_of, word for word; each _page also overrides PagedService._page with another signature. UserFeatureService and UserTicketService also share, word for word, _source_error, _feature, _by_update, _public_records and _issues.\n\nWhat to do:\n- Move _facets, the filtered page (renamed _filtered_page, so that it no longer overrides _page) and _view_of into PagedService (service/bases/paged.py), with VIEWS and FACETS as empty ClassVar defaults the services override. _page gains an optional facets argument so that it stays the only place under service/ that builds a ListPage.\n- Create service/bases/user_issue.py holding UserIssueService, the abstract base of the two GitHub user services, with the five read helpers moved unchanged, its attributes listed under Attributes:.\n- Make UserFeatureService and UserTicketService subclass UserIssueService, and keep in the three services only their VIEWS and FACETS and what is theirs alone. Delete every moved copy.\n- Add the cases of _facets, _filtered_page and _view_of to backend/devops/tests/service/bases/test_paged.py, on the sample of sample_paged.py (give it VIEWS and FACETS). The moved GitHub helpers stay covered by the existing tests of the two services, which must pass unchanged.\n- Keep at most five Python files per folder (service/bases/ will hold four). Follow AGENT.md: File shape (one class per file, async methods after sync ones in each banner), Typing, Docstrings, Logging; never pass a logger when creating a class.\n\nInterface (the tests and the code meet on it): erp_devops.service.bases.paged.PagedService gains VIEWS: ClassVar[Tuple[ReadView, ...]] = () and FACETS: ClassVar[Tuple[str, ...]] = (); _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int, facets: Optional[Dict[str, Dict[str, int]]] = None) -> ListPage, still the only place that builds a ListPage; _facets(rows: List[Dict[str, JsonValue]]) -> Dict[str, Dict[str, int]]; _filtered_page(rows: List[Dict[str, JsonValue]], filters: Dict[str, str], offset: int, limit: int) -> ListPage (filters the rows, counts the facets of the matching rows, cuts the page through _page); _view_of(view: Optional[str]) -> ReadView, raising SEReadInvalidViewError, each moved unchanged from RequestService. New erp_devops.service.bases.user_issue.UserIssueService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT]), abstract, with the attributes user_tickets (UserTicketRepository) and requests (RequestRepository) its subclasses set, and _source_error(error: SEGithubError) -> SEReadError, _feature(issue: int, ticket: int) -> UserFeatureItem, _by_update(pairs: List[Tuple[Dict[str, JsonValue], str]], view: ReadView) -> List[Dict[str, JsonValue]], async _public_records() -> List[IntakeRecord] and async _issues(labels: List[str]) -> List[ReadIssue], each moved unchanged from UserFeatureService. UserFeatureService and UserTicketService subclass UserIssueService; RequestService keeps PagedService; the three keep only their VIEWS and FACETS and call _filtered_page and _view_of, with no copy of any moved method.",
    "done_when": "No method body is repeated across the classes of backend/devops/src/erp_devops/service but the one-line raise self._unsupported(...) stubs; ListPage( appears once under service/ (in paged.py); no service overrides _page; uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.",
    "interface": "erp_devops.service.bases.paged.PagedService gains VIEWS: ClassVar[Tuple[ReadView, ...]] = () and FACETS: ClassVar[Tuple[str, ...]] = (); _page(rows: List[Dict[str, JsonValue]], total: int, offset: int, limit: int, facets: Optional[Dict[str, Dict[str, int]]] = None) -> ListPage, still the only place that builds a ListPage; _facets(rows: List[Dict[str, JsonValue]]) -> Dict[str, Dict[str, int]]; _filtered_page(rows: List[Dict[str, JsonValue]], filters: Dict[str, str], offset: int, limit: int) -> ListPage (filters the rows, counts the facets of the matching rows, cuts the page through _page); _view_of(view: Optional[str]) -> ReadView, raising SEReadInvalidViewError, each moved unchanged from RequestService. New erp_devops.service.bases.user_issue.UserIssueService[ResourceT, KeyT: Hashable, CreateT, ChangeT, QueryT](PagedService[ResourceT, KeyT, CreateT, ChangeT, QueryT]), abstract, with the attributes user_tickets (UserTicketRepository) and requests (RequestRepository) its subclasses set, and _source_error(error: SEGithubError) -> SEReadError, _feature(issue: int, ticket: int) -> UserFeatureItem, _by_update(pairs: List[Tuple[Dict[str, JsonValue], str]], view: ReadView) -> List[Dict[str, JsonValue]], async _public_records() -> List[IntakeRecord] and async _issues(labels: List[str]) -> List[ReadIssue], each moved unchanged from UserFeatureService. UserFeatureService and UserTicketService subclass UserIssueService; RequestService keeps PagedService; the three keep only their VIEWS and FACETS and call _filtered_page and _view_of, with no copy of any moved method.",
    "wave": 11
  },
  {
    "id": "K20",
    "title": "README names the shared bases",
    "agent": "doc-writer",
    "depends_on": [
      "K19"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Bring backend/devops/README.md up to date with K19 (TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- Where the README describes the service bases (about line 275, and the bases/ line of the tree, about line 641), say that PagedService also holds the views, the facets and the filtered page of the lists (_view_of, _facets, _filtered_page), and name the new UserIssueService (src/erp_devops/service/bases/user_issue.py), the base of UserFeatureService and UserTicketService that holds their GitHub reads, as a working link.\n- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.",
    "done_when": "backend/devops/README.md names UserIssueService and the list helpers of PagedService; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.",
    "interface": "",
    "wave": 12
  },
  {
    "id": "K21",
    "title": "One reporter loop, no logger passed in AppFactory, an empty VIEWS refused",
    "agent": "implementer",
    "depends_on": [
      "K19"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/bases/paged.py",
      "backend/devops/src/erp_devops/service/exceptions/read_errors.py",
      "backend/devops/src/erp_devops/service/exceptions/__init__.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/tests/service/bases/test_paged.py",
      "backend/devops/tests/service/bases/sample_paged.py",
      "backend/devops/tests/service/exceptions/test_read_errors.py",
      "backend/devops/tests/api/test_app.py",
      "backend/devops/tests/service/bases/paged/sample_unviewed.py"
    ],
    "brief": "Close three follow-ups of T1.26's last review (docs/tickets/T1.26/REVIEW.md) that the person asked to fix before the push, with every route answering exactly as before and the whole devops suite and tests/conventions green. Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- No redundancy: offer_factory (service/request/status.py) repeats the loop of _tell_reporters over each reporter and channel. Move that loop into one helper, _notify_reporters, that both call. _tell_reporters keeps its webhooks per company; offer_factory keeps its checks, its decline and its notices without a reason. The notices written stay exactly the same (test_factory_offer.py and test_notices.py pass unchanged).\n- Never pass a logger when creating a class (the person's rule; AGENT.md Logging: each class makes its own getLogger(__name__)): in api/app.py, AppFactory passes logger=self.logger or self.logger to ConfigurationService, CopyService, CopyMcpServer, AppLifespan, HealthService, RequestService, UserTicketService, UserFeatureService, RunProblemHandler, RequestStatusService and RequestVoteService. Build every one of them without it, in _load too. Constructors keep their own optional logger parameter; application.state.logger stays. Update backend/devops/tests/api/test_app.py only if a test relied on the logger being passed.\n- PagedService._view_of (service/bases/paged.py) raises an IndexError when a service sets no VIEWS. Raise the new SEReadNoViewError instead, after an ERROR log, and add the case to backend/devops/tests/service/bases/test_paged.py (a sample with no VIEWS) and to backend/devops/tests/service/exceptions/test_read_errors.py.\n- Follow AGENT.md: File shape (async methods after sync ones in each banner), Exceptions (docstring 'Raised when a list names no saved view.'), Typing, Docstrings, Logging, Messages.\n\nInterface (the tests and the code meet on it): erp_devops.service.request.status.RequestStatusService gains async _notify_reporters(stored: RequestStatus, reporters: List[IntakeRecord], kind: NoticeKind, text: str, keep_reason: bool = True) -> List[RequestNotice], which writes one notice per reporter and channel, each (company, reporter) pair once, and returns them; _tell_reporters and offer_factory both call it and keep no loop of their own over the reporters and channels (offer_factory passes keep_reason=False, so its notices carry no reason, as today). erp_devops.service.exceptions gains SEReadNoViewError(SEReadError), in read_errors.py and re-exported by exceptions/__init__.py in its sorted __all__; PagedService._view_of(view: Optional[str]) -> ReadView logs an ERROR and raises SEReadNoViewError when the service sets no VIEWS, instead of an IndexError. AppFactory (api/app.py) passes no logger to any class it creates, its _load classmethod included.",
    "done_when": "The loop over reporters and channels appears once in status.py (in _notify_reporters); no class built in api/app.py receives a logger argument; _view_of on a service with no VIEWS raises SEReadNoViewError (test); uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.",
    "interface": "erp_devops.service.request.status.RequestStatusService gains async _notify_reporters(stored: RequestStatus, reporters: List[IntakeRecord], kind: NoticeKind, text: str, keep_reason: bool = True) -> List[RequestNotice], which writes one notice per reporter and channel, each (company, reporter) pair once, and returns them; _tell_reporters and offer_factory both call it and keep no loop of their own over the reporters and channels (offer_factory passes keep_reason=False, so its notices carry no reason, as today). erp_devops.service.exceptions gains SEReadNoViewError(SEReadError), in read_errors.py and re-exported by exceptions/__init__.py in its sorted __all__; PagedService._view_of(view: Optional[str]) -> ReadView logs an ERROR and raises SEReadNoViewError when the service sets no VIEWS, instead of an IndexError. AppFactory (api/app.py) passes no logger to any class it creates, its _load classmethod included.",
    "wave": 13
  },
  {
    "id": "K22",
    "title": "Request routers grouped in api/v1/request",
    "agent": "implementer",
    "depends_on": [
      "K21"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py",
      "backend/devops/src/erp_devops/api/v1/request_status/__init__.py",
      "backend/devops/src/erp_devops/api/v1/request_status/request_status.py",
      "backend/devops/src/erp_devops/api/v1/request_vote/__init__.py",
      "backend/devops/src/erp_devops/api/v1/request_vote/request_vote.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/tests/api/v1/request/conftest.py",
      "backend/devops/tests/api/v1/request/helpers.py",
      "backend/devops/tests/api/v1/request/test_requests_reads.py",
      "backend/devops/tests/api/v1/request/test_requests_submit.py",
      "backend/devops/tests/api/v1/request/test_requests_submit_failures.py",
      "backend/devops/tests/api/v1/request/request/conftest.py",
      "backend/devops/tests/api/v1/request/request/helpers.py",
      "backend/devops/tests/api/v1/request/request/test_reads.py",
      "backend/devops/tests/api/v1/request/request/test_submit.py",
      "backend/devops/tests/api/v1/request/request/test_submit_failures.py",
      "backend/devops/tests/api/v1/request_status/conftest.py",
      "backend/devops/tests/api/v1/request_status/request_status_seeder.py",
      "backend/devops/tests/api/v1/request_status/test_request_status_events.py",
      "backend/devops/tests/api/v1/request_status/test_request_status_factory_offer.py",
      "backend/devops/tests/api/v1/request_status/test_request_status_reads.py",
      "backend/devops/tests/api/v1/request/status/conftest.py",
      "backend/devops/tests/api/v1/request/status/seeder.py",
      "backend/devops/tests/api/v1/request/status/test_events.py",
      "backend/devops/tests/api/v1/request/status/test_factory_offer.py",
      "backend/devops/tests/api/v1/request/status/test_reads.py",
      "backend/devops/tests/api/v1/request_vote/conftest.py",
      "backend/devops/tests/api/v1/request_vote/test_request_votes_public.py",
      "backend/devops/tests/api/v1/request_vote/test_request_votes.py",
      "backend/devops/tests/api/v1/request/vote/conftest.py",
      "backend/devops/tests/api/v1/request/vote/test_public.py",
      "backend/devops/tests/api/v1/request/vote/test_votes.py",
      "tests/conventions/helpers.py",
      "tests/conventions/file_names/layer_name_scanner.py",
      "tests/conventions/file_names/test_layer_name_scanner.py",
      "backend/devops/tests/api/v1/conftest.py",
      "backend/devops/tests/api/v1/budget/test_budget_notices.py",
      "backend/devops/tests/api/v1/copy/test_copy_wiring.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_devops_agent_rights.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_devops_agent_run.py",
      "backend/devops/tests/api/v1/budget/test_notices.py",
      "backend/devops/tests/api/v1/copy/test_wiring.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_rights.py",
      "backend/devops/tests/api/v1/devops_agent/devops_agent/test_run.py"
    ],
    "brief": "Merge the request routers of the devops API into one folder, as the person asked on 2026-12-08: 'All request related folders will be merged into one folder: backend/devops/src/erp_devops/api/v1/request. Remove the request_ prefix.' This extends D582 (folders grouped by domain) to api/v1/ for the request domain. Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- Moves keep the code (D580, D582): move api/v1/request_status/request_status.py to api/v1/request/status.py and api/v1/request_vote/request_vote.py to api/v1/request/vote.py, unchanged but for their imports; delete both old folders with their __init__.py, and update the imports of api/app.py. The class names, the URL paths, the tags and backend/devops/tests/api/openapi-before.json do not change.\n- Move the tests to mirror the source, dropping the prefix their folders already say: tests/api/v1/request/*.py to tests/api/v1/request/request/ (test_requests_reads.py becomes test_reads.py, test_requests_submit.py test_submit.py, test_requests_submit_failures.py test_submit_failures.py), tests/api/v1/request_status/* to tests/api/v1/request/status/ (request_status_seeder.py becomes seeder.py, test_request_status_events.py test_events.py, test_request_status_factory_offer.py test_factory_offer.py, test_request_status_reads.py test_reads.py) and tests/api/v1/request_vote/* to tests/api/v1/request/vote/ (test_request_votes_public.py becomes test_public.py, test_request_votes.py test_votes.py). Fix the imports of the seeder and helpers; each sub-folder keeps its own conftest.py, and no conftest.py is left at tests/api/v1/request/ so the fixtures do not mix.\n- The conventions must accept the new shape and still catch a wrong one: add the two api/v1 areas to DOMAIN_AREAS in tests/conventions/helpers.py, and make LayerNameScanner.misnamed_routers (tests/conventions/file_names/layer_name_scanner.py) accept a router at api/v1/<domain>/<entity>.py inside such an area. Add the cases to tests/conventions/file_names/test_layer_name_scanner.py: api/v1/request/status.py accepted in an area, api/v1/request/request_status.py and api/v1/request/statuses.py reported, api/v1/audit/audit.py still accepted.\n- Keep at most five Python files per folder (conftest.py and __init__.py do not count). Follow AGENT.md: File shape, Imports, Docstrings; the conventions tests follow the rules of tests/.\n\nInterface (the tests and the code meet on it): The routers of the request domain sit in one folder, erp_devops.api.v1.request, with no 'request_' prefix: api/v1/request/request.py (RequestRouter, unchanged), api/v1/request/status.py (RequestStatusRouter, moved unchanged from api/v1/request_status/request_status.py) and api/v1/request/vote.py (RequestVoteRouter, moved unchanged from api/v1/request_vote/request_vote.py); the folders api/v1/request_status/ and api/v1/request_vote/ are deleted. api/app.py imports RequestStatusRouter from erp_devops.api.v1.request.status and RequestVoteRouter from erp_devops.api.v1.request.vote. The tests mirror it: backend/devops/tests/api/v1/request/request/ (conftest.py, helpers.py, test_reads.py, test_submit.py, test_submit_failures.py), backend/devops/tests/api/v1/request/status/ (conftest.py, seeder.py, test_events.py, test_factory_offer.py, test_reads.py) and backend/devops/tests/api/v1/request/vote/ (conftest.py, test_public.py, test_votes.py). tests/conventions/helpers.py DOMAIN_AREAS gains the areas backend/devops/src/erp_devops/api/v1 and backend/devops/tests/api/v1, each with the sub-folders audit, budget, copy, cost, devops_agent, health, quality, request, user_feature, user_ticket. LayerNameScanner.misnamed_routers accepts, below an api/v1 folder that is a DOMAIN_AREAS area, a router at <domain>/<entity>.py whose folder and file names are singular and whose file name does not repeat the folder's prefix; api/v1/<entity>/<entity>.py stays accepted everywhere, and api/v1/request/request_status.py is still reported.\n\nAdded by the person on 2026-12-08 after the first try was blocked (TKT-19): once api/v1 is a DOMAIN_AREAS area, tests/conventions/entity_folders reports the test files that repeat their folder's prefix. Rename them, with their content unchanged: tests/api/v1/budget/test_budget_notices.py to tests/api/v1/budget/test_notices.py, tests/api/v1/copy/test_copy_wiring.py to tests/api/v1/copy/test_wiring.py, tests/api/v1/devops_agent/devops_agent/test_devops_agent_rights.py to tests/api/v1/devops_agent/devops_agent/test_rights.py, tests/api/v1/devops_agent/devops_agent/test_devops_agent_run.py to tests/api/v1/devops_agent/devops_agent/test_run.py. backend/devops/tests/api/v1/conftest.py imports tests.api.v1.request.helpers; change it to tests.api.v1.request.request.helpers. After the move, no Python file under backend/devops/src/erp_devops/api/v1 or backend/devops/tests/api/v1 starts with its folder's name followed by an underscore (test_ excluded).",
    "done_when": "No folder under backend/devops/src/erp_devops/api/v1 or backend/devops/tests/api/v1 starts with request_; api/v1/request/ holds request.py, status.py and vote.py; uv run --package devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 pass; ruff and mypy pass on the changed files; backend/devops/tests/api/openapi-before.json is unchanged.",
    "interface": "The routers of the request domain sit in one folder, erp_devops.api.v1.request, with no 'request_' prefix: api/v1/request/request.py (RequestRouter, unchanged), api/v1/request/status.py (RequestStatusRouter, moved unchanged from api/v1/request_status/request_status.py) and api/v1/request/vote.py (RequestVoteRouter, moved unchanged from api/v1/request_vote/request_vote.py); the folders api/v1/request_status/ and api/v1/request_vote/ are deleted. api/app.py imports RequestStatusRouter from erp_devops.api.v1.request.status and RequestVoteRouter from erp_devops.api.v1.request.vote. The tests mirror it: backend/devops/tests/api/v1/request/request/ (conftest.py, helpers.py, test_reads.py, test_submit.py, test_submit_failures.py), backend/devops/tests/api/v1/request/status/ (conftest.py, seeder.py, test_events.py, test_factory_offer.py, test_reads.py) and backend/devops/tests/api/v1/request/vote/ (conftest.py, test_public.py, test_votes.py). tests/conventions/helpers.py DOMAIN_AREAS gains the areas backend/devops/src/erp_devops/api/v1 and backend/devops/tests/api/v1, each with the sub-folders audit, budget, copy, cost, devops_agent, health, quality, request, user_feature, user_ticket. LayerNameScanner.misnamed_routers accepts, below an api/v1 folder that is a DOMAIN_AREAS area, a router at <domain>/<entity>.py whose folder and file names are singular and whose file name does not repeat the folder's prefix; api/v1/<entity>/<entity>.py stays accepted everywhere, and api/v1/request/request_status.py is still reported.",
    "wave": 14
  },
  {
    "id": "K23",
    "title": "Docs and D582 name the grouped request routers",
    "agent": "doc-writer",
    "depends_on": [
      "K22"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "AGENT.md",
      "docs/technical/architecture/conventions.md"
    ],
    "brief": "Write down K22's move (TKT-29). Ticket: docs/tickets/T1.26/TICKET.md.\n\nWhat to do:\n- AGENT.md (about lines 185 and 225) and docs/technical/architecture/conventions.md (about line 40): a router is api/v1/<entity>/<entity>.py, or api/v1/<domain>/<entity>.py in a folder grouped by domain (D582), as api/v1/request/status.py.\n- backend/devops/README.md: the api/v1 description (about lines 319 to 330) and the tree name api/v1/request/ with request.py, status.py and vote.py, as working links; no link to request_status/ or request_vote/ is left.\n- Redraw the graph with python3 .claude/scripts/docs/readmes.py graph --folder backend/devops; readmes.py check prints nothing for backend/devops.\n\nThe person decided on 2026-12-08 that D582 is updated on its own specification branch, not by this task: docs/specs/ stays read-only here.",
    "done_when": "No document outside docs/tickets/ and docs/specs/ links api/v1/request_status or api/v1/request_vote; python3 .claude/scripts/docs/readmes.py check prints nothing for backend/devops.",
    "interface": "",
    "wave": 15
  },
  {
    "id": "K24",
    "title": "No logger passed when a class is built in devops",
    "agent": "implementer",
    "depends_on": [
      "K23"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/src/erp_devops/api/v1/budget/budget.py",
      "backend/devops/src/erp_devops/api/v1/cost/cost.py",
      "backend/devops/src/erp_devops/api/v1/quality/quality.py",
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py",
      "backend/devops/src/erp_devops/service/agent/devops_agent.py",
      "backend/devops/src/erp_devops/service/agent/quality.py",
      "backend/devops/src/erp_devops/service/copy/copy.py",
      "backend/devops/src/erp_devops/service/platform/audit.py",
      "backend/devops/src/erp_devops/service/platform/configuration.py",
      "backend/devops/src/erp_devops/service/spend/budget.py",
      "backend/devops/src/erp_devops/service/spend/cost.py",
      "backend/devops/tests/api/test_app.py",
      "tests/conventions/logger_passing/logger_passing_scanner.py",
      "tests/conventions/logger_passing/test_logger_passing_scanner.py",
      "tests/conventions/logger_passing/test_logger_passing.py",
      "docs/technical/architecture/conventions.md"
    ],
    "brief": "Close the logger finding of T1.26's review round 1 (K21's done_when and interface, not met), which the person decided on 2026-12-08 to fix in this ticket. Ticket: docs/tickets/T1.26/TICKET.md.\n\nThe person's rule: never pass a logger when creating a class. Each class makes its own logger, as AGENT.md Logging shows (self.logger = logger if logger else getLogger(__name__)), and every constructor keeps its optional logger parameter.\n\nWhat to do:\n- In backend/devops/src/erp_devops/, build every class without a logger argument, positional or keyword. Today 35 calls pass one: in api/app.py AuditService, DevOpsAgentService, BudgetService, CostService, QualityService, CopiesRouter, CostsRouter, BudgetsRouter, QualityRouter, RequestStatusRouter, RequestVoteRouter and cls(config, logger) in create(); RoleGuard(..., self.logger) in the budget, cost, quality, request/status and request/vote routers; DevOpsAgentRepository and AuditRepository in service/agent/devops_agent.py; DevOpsAgentRepository, EvaluationSetBuilder and KpiCalculator in service/agent/quality.py; CopyRepository, CompanySourceRepository, Masker, HealthDataGuard and CopyRefreshJobFactory in service/copy/copy.py; AuditRepository in service/platform/audit.py; ConfigurationRepository in service/platform/configuration.py; BudgetRepository and CostService in service/spend/budget.py; DevOpsAgentRepository in service/spend/cost.py. A factory that passes its logger on to the runnable it creates stops doing so too. application.state.logger and AppFactory's own logger stay; every route answers exactly as before.\n- Add the check under tests/conventions/logger_passing/: a LoggerPassingScanner (logger_passing_scanner.py) that reads the Python files of given src folders with ast and reports each call that builds a class (a callee named in CapWords, or cls) with an argument named logger or self.logger, positional or keyword, as '<path>:<line> <Callee>: a logger is passed.'; test_logger_passing_scanner.py proves it on small trees in tmp_path (keyword, positional, cls, and a call without a logger that is not reported); test_logger_passing.py asserts the list is empty for backend/devops/src. The other packages still pass loggers (backend/platform, backend/shared/outbox, backend/shared/testing): they are not scanned yet, and the test says so in a ClassVar with its reason, so a later ticket adds them.\n- docs/technical/architecture/conventions.md: add the rule to the list of rules a test enforces, with its test, in the shape of the other entries.\n- Follow AGENT.md: File shape (one class per file, async methods after sync ones in each banner), Tests (named as sentences, no unittest.mock), and keep AGENT.md itself unchanged (the always-loaded budget has 16 bytes left).\n\nInterface: Every class of erp_devops is built without a logger and makes its own. tests/conventions/logger_passing/logger_passing_scanner.py: class LoggerPassingScanner(root: Path, folders: Tuple[str, ...]), offenders() -> List[str], each '<path>:<line> <Callee>: a logger is passed.'\n\nRun uv run --package erp-devops pytest backend/devops/tests -n 2 and uv run pytest tests/conventions -n 2 under systemd-run --user --scope -q -p MemoryMax=6G.",
    "done_when": "No call in backend/devops/src builds a class with a logger argument; tests/conventions/logger_passing/ passes and fails if one comes back; the devops suite and tests/conventions are green.",
    "interface": "Every class of erp_devops is built without a logger and makes its own. tests/conventions/logger_passing/logger_passing_scanner.py: class LoggerPassingScanner(root: Path, folders: Tuple[str, ...]), offenders() -> List[str], each '<path>:<line> <Callee>: a logger is passed.'",
    "wave": 16
  }
]
```

</details>
