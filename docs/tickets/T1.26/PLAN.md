# T1.26: Request status, notifications and votes, plan

**Plan:** 🟢 Approved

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

T1.26 builds, inside the closed service `backend/devops`, the customer's side of a request. It has six parts.

1. The E-F25-09 request status, worked out from GitHub issue events in plain words: received, studied, planned with its release, shipped with its release, declined with its reason.
2. Notices of each change to the reporter, in the app and by email, with the AI disclosed. When a request ships, the voters are told too.
3. The feature-factory offer for a custom need. It is recorded as a decline with `custom=true` and has no F19 link yet.
4. Declined requests listed publicly and anonymised, with E-F25-14 votes: one vote per company, a vote can be withdrawn, and with more than 25 votes the request is studied again.
5. The "request status changed" webhook.
6. A customer reads only its own company's statuses.

The graph has 8 test-writer tasks in wave 1. The implementer tasks then go layer by layer: models (requests and GitHub event, notices and votes, configuration), then storage (three JSON-lines repositories and the webhook sender), then services (notices, then request status, then votes and the assembler), then the api routers and wiring. A doc-writer task last updates `backend/devops/README.md` and its graph.

New code goes in new sub-folders, so no folder passes five files: `models/notices`, `models/votes`, `models/config/requests`, `storage/request_status|notices|votes|webhooks`, `service/notices|request_status|votes`, `api/v1/request_status|votes`. `backend/devops/api/dependencies.py` is not changed: the routers are classes, like `BudgetsRouter`. No file of the open ticket T1.32 and no shared root file is touched. `backend/README.md` is a container README: `ticket_tree.py integrate` redraws it, so no task owns it.

## Assumptions

- The vote threshold is 25, as BR-F25-17 states; it is configurable, and no other value is set.
- Until F19 exists, the feature-factory offer is made without a link to it.
- The 'studied' status is in the roadmap row and the notifications page but not in the E-F25-09 lifecycle; the ticket delivers the roadmap row's statuses.
- The `docs/technical` pages do not yet describe the DevOps service itself; the ticket follows the functional specifications for its behaviour.
- `TICKET.md` and `PROGRESS.md` already existed and were complete, so they were kept unchanged. No `check_ticket.py` was run (no shell tool).
- The spec does not say which GitHub events give which status. The plan maps them as follows (TKT-8): `opened` gives received. Removing the `needs-maintainer-approval` label, which the intake App puts on every user issue (D433), gives studied. `milestoned` gives planned, with the milestone title as the release. `closed` with state_reason `completed` and a milestone gives shipped, with that release. `closed` with state_reason `not_planned` gives declined. Every other event changes nothing.
- GitHub's issues webhook reaches the service through a relay that posts a flattened `GithubIssueEvent` to `POST /v1/github/issue-events` with the maintainer role. Checking GitHub's webhook signature is out of scope here.
- The reason for a decline travels with the event, written by the maintainer. A decline without a reason is refused with 422, so the customer always sees one (UC-F25-14 acceptance 2).
- The caller's company is read from the header `X-SimpleERP-Company`, beside the existing `X-SimpleERP-Role`. RoleGuard gains the `administrator` role, since UC-F25-14 and UC-F25-24 name owners and administrators.
- Notices are stored, one per channel (`in_app` and `email`), in `data/request_notices.jsonl`. The platform's mail relay delivers the email ones. This ticket sends no SMTP. The texts are rendered from the notice kind and status by the screens of T1.35 and the mail relay.
- The AI is disclosed by a field `ai_disclosed=true` on every notice, which the model enforces (BR-F25-01, CR-FR-056). The wording is left to the renderers.
- The "request status changed" webhook goes to the URLs in `requests.webhook_urls` of `conf/app.yaml`, empty by default. Its body holds the request number, status, release, reason, custom flag and time, never the company, the reporter or the title. A failed delivery is logged at WARNING and does not undo the change.
- "Passing 25 votes" means more counted votes than the threshold: the 26th vote with a threshold of 25 triggers the new study. It happens once, because the request then leaves the declined list. The threshold is `requests.vote_threshold`, 25 by default (BR-F25-17, configurable).
- The agents' detection of a custom need (UC-F25-16, AI involvement "Detects") is recorded through `POST /v1/requests/{id}/feature-factory-offer` by the maintainer role. The offer declines the request with `custom=true`, so it stays public as votes (BR-F25-17), and carries no F19 link or price until F19 exists.
- Voting companies are told as a company (recipient null) when a request they voted for ships or is studied again. The reporter's company gets only its reporter's notice.
- Withdrawing a vote (UC-F25-24 alternative flow 3a, E-F25-14 Withdrawn) is delivered, and a company may vote again after withdrawing.
- The customer's own list is the new `GET /v1/request-statuses`. The intake list `GET /v1/requests` and its RequestService (still always 'received') are left unchanged.
- Rating a shipped feature (UC-F25-15 step 4) and commenting on a request (UC-F25-14 step 4) are not among the ticket's acceptance criteria and are not delivered here.
- Security reports never get a status, a notice or a public line, since they are never matched to a GitHub issue event (BR-F25-12).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K11](#k11) | 2 of 2 |
| 3 | [K10](#k10), [K12](#k12), [K14](#k14) | 3 of 3 |
| 4 | [K13](#k13) | 1 of 1 |
| 5 | [K15](#k15) | 1 of 1 |
| 6 | [K16](#k16) | 1 of 1 |
| 7 | [K17](#k17) | 1 of 1 |
| 8 | [K18](#k18) | 1 of 1 |
| 9 | [K19](#k19) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Tests: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums | 🧪 test-writer | none | [K09](#k09) |
| 1 | [K02](#k02) Tests: RequestNotice, Vote, PublicRequest and their enums | 🧪 test-writer | none | [K10](#k10) |
| 1 | [K03](#k03) Tests: RequestsConfig, the requests section of DevopsConfig and conf/app.yaml | 🧪 test-writer | none | [K11](#k11) |
| 1 | [K04](#k04) Tests: RequestStatusRepository, RequestNoticeRepository and VoteRepository | 🧪 test-writer | none | [K12](#k12), [K13](#k13) |
| 1 | [K05](#k05) Tests: StatusWebhookRepository sends the request status changed webhook | 🧪 test-writer | none | [K14](#k14) |
| 1 | [K06](#k06) Tests: RequestStatusService (GitHub events, notices, offer, own-company reads) and RequestNoticeService | 🧪 test-writer | none | [K15](#k15), [K16](#k16) |
| 1 | [K07](#k07) Tests: VoteService (public list, one vote per company, threshold, withdrawal) and RequestStatusServices | 🧪 test-writer | none | [K17](#k17) |
| 1 | [K08](#k08) Tests: the request status and public requests routes | 🧪 test-writer | none | [K18](#k18) |
| 2 | [K09](#k09) Models: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums | 🐍 implementer | [K01](#k01) | [K10](#k10), [K12](#k12), [K14](#k14) |
| 2 | [K11](#k11) Configuration: RequestsConfig, DevopsConfig.requests and the requests section of conf/app.yaml | 🐍 implementer | [K03](#k03) | [K17](#k17) |
| 3 | [K10](#k10) Models: RequestNotice, Vote, PublicRequest and their enums | 🐍 implementer | [K02](#k02), [K09](#k09) | [K13](#k13) |
| 3 | [K12](#k12) Storage: RequestStatusRepository | 🐍 implementer | [K04](#k04), [K09](#k09) | [K16](#k16) |
| 3 | [K14](#k14) Storage: StatusWebhookRepository sends the request status changed webhook | 🐍 implementer | [K05](#k05), [K09](#k09) | [K16](#k16) |
| 4 | [K13](#k13) Storage: RequestNoticeRepository and VoteRepository | 🐍 implementer | [K04](#k04), [K10](#k10) | [K15](#k15), [K16](#k16) |
| 5 | [K15](#k15) Service: RequestNoticeService tells the reporter and the voters, in the app and by email | 🐍 implementer | [K06](#k06), [K13](#k13) | [K16](#k16) |
| 6 | [K16](#k16) Service: RequestStatusService computes the status from GitHub events, tells the customer and sends the webhook | 🐍 implementer | [K06](#k06), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | [K17](#k17) |
| 7 | [K17](#k17) Service: VoteService (public anonymised list, one vote per company, studied again past the threshold) and the RequestStatusServices assembler | 🐍 implementer | [K07](#k07), [K16](#k16), [K11](#k11) | [K18](#k18) |
| 8 | [K18](#k18) API: the request status and public requests routers, roles, problems and wiring | 🐍 implementer | [K08](#k08), [K17](#k17) | [K19](#k19) |
| 9 | [K19](#k19) README: backend/devops explains request status, notices, votes and the webhook | 📝 doc-writer | [K18](#k18) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Tests: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Tests: RequestNotice, Vote, PublicRequest and their enums"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Tests: RequestsConfig, the requests section of DevopsConfig and conf/app.yaml"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Tests: RequestStatusRepository, RequestNoticeRepository and VoteRepository"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Tests: StatusWebhookRepository sends the request status changed webhook"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Tests: RequestStatusService (GitHub events, notices, offer, own-company reads) and RequestNoticeService"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Tests: VoteService (public list, one vote per company, threshold, withdrawal) and RequestStatusServices"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Tests: the request status and public requests routes"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🐍 implementer<br/>Models: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums"]:::implementer
    K11["K11 · 🐍 implementer<br/>Configuration: RequestsConfig, DevopsConfig.requests and the requests section of conf/app.yaml"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K10["K10 · 🐍 implementer<br/>Models: RequestNotice, Vote, PublicRequest and their enums"]:::implementer
    K12["K12 · 🐍 implementer<br/>Storage: RequestStatusRepository"]:::implementer
    K14["K14 · 🐍 implementer<br/>Storage: StatusWebhookRepository sends the request status changed webhook"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K13["K13 · 🐍 implementer<br/>Storage: RequestNoticeRepository and VoteRepository"]:::implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K15["K15 · 🐍 implementer<br/>Service: RequestNoticeService tells the reporter and the voters, in the app and by email"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K16["K16 · 🐍 implementer<br/>Service: RequestStatusService computes the status from GitHub events, tells the customer and sends the webhook"]:::implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K17["K17 · 🐍 implementer<br/>Service: VoteService (public anonymised list, one vote per company, studied again past the threshold) and the RequestStatusServices assembler"]:::implementer
  end
  subgraph W8["Wave 8"]
    direction TB
    K18["K18 · 🐍 implementer<br/>API: the request status and public requests routers, roles, problems and wiring"]:::implementer
  end
  subgraph W9["Wave 9"]
    direction TB
    K19["K19 · 📝 doc-writer<br/>README: backend/devops explains request status, notices, votes and the webhook"]:::doc_writer
  end
  K01 --> K09
  K03 --> K11
  K02 --> K10
  K09 --> K10
  K04 --> K12
  K09 --> K12
  K05 --> K14
  K09 --> K14
  K04 --> K13
  K10 --> K13
  K06 --> K15
  K13 --> K15
  K06 --> K16
  K12 --> K16
  K13 --> K16
  K14 --> K16
  K15 --> K16
  K07 --> K17
  K16 --> K17
  K11 --> K17
  K08 --> K18
  K17 --> K18
  K18 --> K19
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Tests: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/requests/test_request_status.py`
- `backend/devops/tests/models/requests/test_request_status_change.py`
- `backend/devops/tests/models/github/issues/test_github_issue_event.py`
- `backend/devops/tests/models/github/test_enums.py`

**Done when:** `uv run ruff check backend/devops/tests/models/requests backend/devops/tests/models/github` passes, and `uv run --package devops pytest backend/devops/tests/models/requests -n 2` then `uv run --package devops pytest backend/devops/tests/models/github -n 2` fail only on the pinned names not existing yet (ImportError or AttributeError) or the new rules not being enforced. The existing tests of those folders that do not touch the new interface still pass.

**Brief:**

Write the failing tests, before the code, for the request-status models of ticket T1.26 in the closed service backend/devops (package erp_devops), on the interface below. Do not change it.

Specifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), BR-F25-09 The customer is told in plain words (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): planned shows its release, declined shows its reason. BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md) for the custom flag. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

What to do:
- Extend backend/devops/tests/models/requests/test_request_status.py (it exists, one TestRequestStatus class). Cover the new reason field: stripped, empty refused, longer than REASON_LENGTH_MAX refused, non-str refused. Cover the new rules: planned without a release is refused with SERequestStatusPlannedWithoutRelease, and declined without a reason is refused with SERequestStatusDeclinedWithoutReason. Keep the existing tests passing for valid cases, and keep the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip).
- Add test_request_status_change.py with one TestRequestStatusChange class and the six model tests. Also cover: a naive changed_at is refused, custom=True on a non-declined status is refused (SERequestStatusChangeCustomNotDeclined), and the model is frozen.
- Add tests/models/github/issues/test_github_issue_event.py with one TestGithubIssueEvent class and the six model tests. Cover: number 0 and True are refused, an empty title is refused, optional strings stay None or are stripped, and an unknown action string is accepted.
- Extend tests/models/github/test_enums.py (one TestEnums class) for GithubIssueAction and GithubStateReason: their values, @unique, and the file sorted by class name.
Assert the specific exception class every time. Use parametrize for cases of the same behaviour. No mocks. No __init__.py in tests. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra="forbid". Every field has Field(description=...) and a validate_&lt;field> (mode="before") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.

1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]
   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500
   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)
   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.
   model_validator(mode="after"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.
   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.

2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra="forbid": one recorded change of a request's status, with whose request it is.
   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)
   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).
   model_validator(mode="after"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.
   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.

3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):
   GithubIssueAction(StrEnum) @unique: CLOSED = "closed", MILESTONED = "milestoned", OPENED = "opened", UNLABELED = "unlabeled"
   GithubStateReason(StrEnum) @unique: COMPLETED = "completed", NOT_PLANNED = "not_planned"

4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra="forbid": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.
   ClassVar NUMBER_MIN: int = 1
   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)
   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.
   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.

### <a id="k02"></a>K02: Tests: RequestNotice, Vote, PublicRequest and their enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/notices/test_request_notice.py`
- `backend/devops/tests/models/notices/test_enums.py`
- `backend/devops/tests/models/votes/test_vote.py`
- `backend/devops/tests/models/votes/test_public_request.py`
- `backend/devops/tests/models/votes/test_enums.py`

**Done when:** `uv run ruff check backend/devops/tests/models/notices backend/devops/tests/models/votes` passes, and `uv run --package devops pytest backend/devops/tests/models/notices -n 2` and `uv run --package devops pytest backend/devops/tests/models/votes -n 2` fail only with ImportError on the pinned modules.

**Brief:**

Write the failing tests, before the code, for the notice and vote models of ticket T1.26 in backend/devops (package erp_devops), on the interface below.

Specifications applied: the F25 notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md): the reporter is told at each change, in the app and by email. BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md). BR-F25-01, the AI is disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md). E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). BR-F25-17, declined requests stay public, anonymised (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md): no F19 link yet. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

What to do:
- One Test&lt;Model> class per file, each with the six model tests: test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip.
- RequestNotice: ai_disclosed=False is refused with SERequestNoticeNotDisclosed. A status whose request differs is refused with SERequestNoticeRequestMismatch. A naive raised_at is refused.
- PublicRequest: passing company, reporter or any other unknown key is refused (acceptance 6: no company or person name). votes=-1 and votes=True are refused.
- Vote: a naive cast_at is refused, and the state defaults to COUNTED.
- One test_enums.py per folder, each with one TestEnums class: the values, @unique, and each enums.py sorted by class name.
Assert the specific exception. No mocks. No __init__.py. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra="forbid". Every field has Field(description=...) and a validate_&lt;field> (mode="before") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).

1. erp_devops.models.notices.enums (new, sorted by class name):
   NoticeChannel(StrEnum) @unique: EMAIL = "email", IN_APP = "in_app"
   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = "feature_factory_offer", SHIPPED = "shipped", STATUS_CHANGED = "status_changed", STUDIED_AGAIN = "studied_again"

2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra="forbid": one notice to a customer about a request.
   ClassVar REQUEST_MIN: int = 1
   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime
   model_validator(mode="after"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.
   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.

3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = "counted", WITHDRAWN = "withdrawn"

4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra="forbid": a hosted company's vote on a public request (E-F25-14).
   ClassVar REQUEST_MIN: int = 1
   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime
   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.

5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra="forbid": one declined request as the public list shows it, anonymised (BR-F25-17).
   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0
   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)
   It has no company, reporter or person field, and extra="forbid" refuses them.
   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.
   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.

### <a id="k03"></a>K03: Tests: RequestsConfig, the requests section of DevopsConfig and conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/models/config/requests/test_requests_config.py`
- `backend/devops/tests/models/devops_configs/test_devops_config.py`
- `backend/devops/tests/conf/test_app_yaml.py`

**Done when:** `uv run ruff check backend/devops/tests/models/config backend/devops/tests/conf/test_app_yaml.py` passes, and `uv run --package devops pytest backend/devops/tests/models/config/requests -n 2` fails only with ImportError on the pinned modules. The new tests in test_devops_config.py and test_app_yaml.py fail only for the missing requests section.

**Brief:**

Write the failing tests, before the code, for the configuration of request statuses, notices, votes and the status webhook (ticket T1.26, backend/devops).

Specifications applied: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): the vote threshold is configurable and is 25. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md): the "request status changed" webhook. E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). AGENT.md "Layout": conf/app.yaml writes out every default.

What to do:
- Add tests/models/config/requests/test_requests_config.py with one TestRequestsConfig class and the six model tests. Cover: vote_threshold 0 and True are refused; a webhook URL without http:// or https:// is refused; webhook_timeout_s 0 and True are refused; an int timeout is accepted.
- Extend tests/models/config/test_devops_config.py: DevopsConfig().requests == RequestsConfig(); a mapping for requests is accepted; a non-mapping value is refused with SEDevopsConfigInvalidRequests; None becomes the default.
- Extend tests/conf/test_app_yaml.py, keeping its existing tests: the file writes out the requests section exactly as {statuses_path: data/request_statuses.jsonl, notices_path: data/request_notices.jsonl, votes_path: data/votes.jsonl, vote_threshold: 25, webhook_urls: [], webhook_timeout_s: 10.0}, and DevopsConfig loads it as RequestsConfig().
Do not add a file to backend/devops/tests/conf/: it has 5 Python files, the limit. Only edit test_app_yaml.py. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): 1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra="forbid", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.
   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)
   Fields and defaults: statuses_path: str = "data/request_statuses.jsonl"; notices_path: str = "data/request_notices.jsonl"; votes_path: str = "data/votes.jsonl"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)
   Each field has Field(description=...) and a validate_&lt;field> (mode="before"). None becomes the default. Paths are stripped and must not be empty.
   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.
2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.
3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.

### <a id="k04"></a>K04: Tests: RequestStatusRepository, RequestNoticeRepository and VoteRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K12](#k12), [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request_status/test_request_status_repository.py`
- `backend/devops/tests/storage/request_status/helpers.py`
- `backend/devops/tests/storage/notices/test_request_notice_repository.py`
- `backend/devops/tests/storage/votes/test_vote_repository.py`

**Done when:** `uv run ruff check backend/devops/tests/storage/request_status backend/devops/tests/storage/notices backend/devops/tests/storage/votes` passes, and `uv run --package devops pytest <each folder> -n 2` fails only with ImportError on the pinned modules.

**Brief:**

Write the failing tests, before the code, for the three append-only JSON-lines repositories of ticket T1.26 (backend/devops). They keep the status changes (E-F25-09, every change audited), the notices and the votes (E-F25-14).

Specifications: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md): one vote per company, Counted then Withdrawn. The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

The repositories follow the existing pattern of erp_devops.storage.budgets.budget_notice_repository.BudgetNoticeRepository and its tests (backend/devops/tests/storage/budgets/). Use real files under tmp_path, with no mocks.

Cover:
- create then read;
- the last line wins;
- list order and slicing;
- history order;
- an unreadable line raises the repository's *RecordUnreadableError;
- an unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError;
- a missing file reads as empty;
- the notices list keeps only the company asked;
- VoteRepository.update appends a withdrawal that read then returns, and refuses a change whose request or company differs from the key (SEVoteStorageMismatchError);
- VoteRepository.list gives one vote per company, the last one.
Put the shared builders (a_change, a_notice, a_vote) in tests/storage/request_status/helpers.py and import them by full path. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): All three subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.
Models used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom), erp_devops.models.notices.request_notice.RequestNotice (notice_id, request, company, recipient, kind, channel, status, ai_disclosed, feature_factory_link, raised_at), erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.

1. erp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])
   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.
   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.
   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.
   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.
   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].
   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.
   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).

2. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])
   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.
   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.
   async update / delete: raise SEOperationNotSupportedError.
   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.
   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).

3. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])
   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).
   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.
   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.
   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.
   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.
   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).

### <a id="k05"></a>K05: Tests: StatusWebhookRepository sends the request status changed webhook

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/webhooks/test_status_webhook_repository.py`

**Done when:** `uv run ruff check backend/devops/tests/storage/webhooks` passes, and `uv run --package devops pytest backend/devops/tests/storage/webhooks -n 2` fails only with ImportError on the pinned module.

**Brief:**

Write the failing tests, before the code, for the sender of the "request status changed" webhook of the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), ticket T1.26 acceptance 10, in backend/devops. Data: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Use the existing stand-in HTTP server of backend/devops/tests/support/stand_in/ (stand_in_server.py and its siblings) as a real local server. Read those files first. Do not add a file to that folder: it holds 5 Python files, the limit.

Cover:
- one POST per configured URL, with the exact JSON body below;
- the body never holds the company, the reporter or the title;
- no URL means no call and no error;
- a URL answering 500, or a closed port, raises SEWebhookDeliveryError, but only after the other URLs were tried;
- read, update, delete and list raise SEOperationNotSupportedError.
One TestStatusWebhookRepository class. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])
  EVENT: ClassVar[str] = "request.status_changed"
  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None
  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {"event": EVENT, "request": payload.status.request, "status": payload.status.status value, "release": Optional[str], "reason": Optional[str], "custom": bool, "changed_at": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.
  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.
  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).
Models used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.

### <a id="k06"></a>K06: Tests: RequestStatusService (GitHub events, notices, offer, own-company reads) and RequestNoticeService

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request_status/request_status_service/conftest.py`
- `backend/devops/tests/service/request_status/request_status_service/helpers.py`
- `backend/devops/tests/service/request_status/request_status_service/test_github_events.py`
- `backend/devops/tests/service/request_status/request_status_service/test_study_and_offer.py`
- `backend/devops/tests/service/request_status/request_status_service/test_reads.py`
- `backend/devops/tests/service/notices/test_request_notice_service.py`

**Done when:** `uv run ruff check backend/devops/tests/service/request_status backend/devops/tests/service/notices` passes, and `uv run --package devops pytest backend/devops/tests/service/request_status/request_status_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/notices -n 2` fail only with ImportError on the pinned modules.

**Brief:**

Write the failing tests, before the code, for the request status and notice services of ticket T1.26 (backend/devops). They cover acceptance criteria 1 to 5, 9 and 10 of docs/tickets/T1.26/TICKET.md.

Specifications:
- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only, planned shows the release, declined shows the reason.
- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md): owner and voters told when it ships.
- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md) and BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md).
- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md) and BR-F25-01, AI disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md).
- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).
- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) and FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md).

Use real repositories on tmp_path, and no mocks:
- seed intake records with the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir) and erp_devops.models.intake.intake_record.IntakeRecord (see backend/devops/tests/storage/request/request/helpers.py for builders);
- seed votes with VoteRepository;
- use StatusWebhookRepository([], 1.0) for no webhook, and a URL to a closed local port for the delivery failure (the change must stay, with a WARNING logged; see backend/devops/tests/support/logs/log_capture.py);
- use the stand-in server of backend/devops/tests/support/stand_in/ to see the webhook sent once per change. Do not add files to that folder.

Cover:
- each event mapping;
- unknown actions and unknown issues ignored;
- a security request is never matched;
- the same status twice gives no second notice;
- a decline without a reason is refused and stores nothing;
- shipped tells the reporter (IN_APP and EMAIL, ai_disclosed true) and each COUNTED voter company (a WITHDRAWN one is not told);
- study_again and offer_feature_factory (custom true, NoticeKind.FEATURE_FACTORY_OFFER, feature_factory_link None);
- read refuses another company's request with SERequestStatusUnknownRequestError;
- list_of_company never returns another company's request;
- declined;
- RequestNoticeService.list keeps IN_APP only and checks the page bounds.
One Test class per file. Shared builders go in helpers.py and fixtures in conftest.py. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): 1. erp_devops.service.notices.request_notice_service.RequestNoticeService
   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200
   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None
   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).
   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.
   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset &lt; 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].
   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).

2. erp_devops.service.request_status.request_status_service.RequestStatusService
   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)
   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None
   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)
   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:
     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):
        - "opened" -> RECEIVED;
        - "unlabeled" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value ("needs-maintainer-approval") -> STUDIED;
        - "milestoned" with a milestone -> PLANNED, release = milestone;
        - "closed" with state_reason "completed" and a milestone -> SHIPPED, release = milestone;
        - "closed" with state_reason "not_planned" -> DECLINED, reason = event.reason.
        Any other event returns None, and nothing is stored or sent.
     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.
     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.
     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.
     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.
   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.
   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.
   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).
   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.
   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.
   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).

Used from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, NoticeChannel, RequestNotice, Vote and VoteState as pinned in their model tasks.

### <a id="k07"></a>K07: Tests: VoteService (public list, one vote per company, threshold, withdrawal) and RequestStatusServices

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/votes/vote_service/conftest.py`
- `backend/devops/tests/service/votes/vote_service/helpers.py`
- `backend/devops/tests/service/votes/vote_service/test_public_requests.py`
- `backend/devops/tests/service/votes/vote_service/test_casting.py`
- `backend/devops/tests/service/votes/vote_service/test_threshold.py`
- `backend/devops/tests/service/request_status/test_request_status_services.py`

**Done when:** `uv run ruff check backend/devops/tests/service/votes backend/devops/tests/service/request_status/test_request_status_services.py` passes, and `uv run --package devops pytest backend/devops/tests/service/votes/vote_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/request_status/test_request_status_services.py` fail only with ImportError on the pinned modules.

**Brief:**

Write the failing tests, before the code, for the vote service and the assembler of ticket T1.26 (backend/devops). They cover acceptance criteria 6, 7 and 8 of docs/tickets/T1.26/TICKET.md.

Specifications: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): public, no company or person name, studied again past the threshold. UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): one vote per company, a second one refused, withdraw (alternative flow 3a). E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).

Use real things on tmp_path, with no mocks. Build a real RequestStatusService with real repositories and StatusWebhookRepository([], 1.0). Seed declined requests through statuses' repository or through record_event with intake records (builders in backend/devops/tests/storage/request/request/helpers.py). Load the real sanitiser catalogue with SanitiserCatalog.load(&lt;repo>/backend/devops/conf/catalogs/sanitiser_patterns.yaml).

Cover:
- the public list holds only declined requests;
- a title or reason naming the company or the reporter (any case) comes out with the sanitiser's replacement, and the serialised PublicRequest never contains the company or the reporter;
- the vote counts count COUNTED only;
- a second COUNTED vote of the same company raises SEVoteDuplicateError;
- a vote on a non-declined or unknown request raises SEVoteRequestNotPublicError;
- with threshold 25, the 26th vote calls study_again: the status becomes STUDIED, the reporter and voters get NoticeKind.STUDIED_AGAIN, and the request leaves the public list. The 25th vote does not;
- withdraw sets WITHDRAWN, and without a COUNTED vote raises SEVoteNotFoundError;
- voting again after a withdrawal is accepted.
In test_request_status_services.py, check that RequestStatusServices(IntakeConfig(records_dir=..., sanitiser_catalog_path=...), RequestsConfig(statuses_path=..., notices_path=..., votes_path=...)) exposes the pinned attributes, of the pinned types, on the configured paths. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): 1. erp_devops.service.votes.vote_service.VoteService
   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None
   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)
   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.
   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.
   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.
   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).

2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).
   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None
   Attributes:
   - statuses: RequestStatusRepository(Path(requests.statuses_path))
   - notices: RequestNoticeRepository(Path(requests.notices_path))
   - votes: VoteRepository(Path(requests.votes_path))
   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)
   - intake_records: RequestRepository(intake.records_dir)
   - notice_service: RequestNoticeService(notices)
   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)
   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)
   - logger
   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)

Used from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.

### <a id="k08"></a>K08: Tests: the request status and public requests routes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/request_status/conftest.py`
- `backend/devops/tests/api/v1/request_status/test_request_status_router.py`
- `backend/devops/tests/api/v1/request_status/test_github_issue_events.py`
- `backend/devops/tests/api/v1/votes/conftest.py`
- `backend/devops/tests/api/v1/votes/test_public_requests_router.py`

**Done when:** `uv run ruff check backend/devops/tests/api/v1/request_status backend/devops/tests/api/v1/votes` passes, and `uv run --package devops pytest backend/devops/tests/api/v1/request_status -n 2` and `uv run --package devops pytest backend/devops/tests/api/v1/votes -n 2` fail on the routes not existing yet (404 or ImportError on the pinned modules), and on nothing else.

**Brief:**

Write the failing tests, before the code, for the HTTP API of ticket T1.26 (backend/devops). Requests and their status are reached through the API within roles, per the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).

Specifications: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only. UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md). UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).

Build the real application with erp_devops.api.app_factory.AppFactory(DevopsConfig(...)).build() and fastapi.testclient.TestClient. Point the intake records_dir, the store paths and the requests paths (statuses_path, notices_path, votes_path) at tmp_path, the way backend/devops/tests/api/v1/budgets/ and tests/api/v1/intake/requests/conftest.py do. Seed intake records with RequestRepository and IntakeRecord (builders in backend/devops/tests/storage/request/request/helpers.py). Drive the statuses through POST /v1/github/issue-events with the maintainer role.

Cover:
- a wrong or missing role answers 403 on every route;
- a missing company header answers 403;
- an event body with an unknown key, or a decline with no reason, answers 422 problem+json;
- an ignored event answers changed false;
- GET /v1/request-statuses lists only the caller's company, and no item holds company or reporter;
- reading another company's request answers 404;
- planned shows the release, and declined shows the reason;
- notices are IN_APP only, with ai_disclosed true;
- the feature-factory offer answers custom true;
- the public list has no company or reporter name anywhere in the body;
- a second vote answers 409, the vote answer never names the company, and DELETE withdraws;
- with a 25 threshold, the 26th vote moves the request to studied.
Do not edit backend/devops/tests/api/test_openapi.py or openapi_before.json: the api implementer regenerates the snapshot. Follow AGENT.md, "Tests".

Interface (the tests and the code meet on it): 1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = "administrator" and COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company" (the header naming the caller's company). HEADER stays "X-SimpleERP-Role". MAINTAINER = "maintainer" and OWNER = "owner" are unchanged.

2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter
   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)
   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None
   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail "SECompanyMissing", when it is missing or empty.
   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {"request": int, "status": str, "release": Optional[str], "reason": Optional[str], "title": str, "custom": bool, "changed_at": ISO str}. It never holds company or reporter.
   @property router -> APIRouter, tags ["Request status"]:
     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {"changed": bool, "item": item or null}
     GET /v1/request-statuses (READERS, company header) -> 200 {"items": [item, ...]}, for the caller's company only, newest first
     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's
     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {"items": [RequestNotice.model_dump(mode="json"), ...], "offset": int, "limit": int}, the caller's company's IN_APP notices; 422 for a bad page
     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {"reason": str} -> 200 item (custom true, status declined); 404 when the request has no status

3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter
   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None
   @property router -> APIRouter, tags ["Public requests"]:
     GET /v1/public-requests (VOTERS) -> 200 {"items": [PublicRequest.model_dump(mode="json"), ...]}
     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {"request": int, "state": "counted", "cast_at": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public
     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {"request": int, "state": "withdrawn", "cast_at": ISO str}; 404 when the company has no counted vote

4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.

5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {"name": "Request status", ...} and {"name": "Public requests", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).

### <a id="k09"></a>K09: Models: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K01](#k01) | [K10](#k10), [K12](#k12), [K14](#k14) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/requests/request_status.py`
- `backend/devops/src/erp_devops/models/requests/request_status_change.py`
- `backend/devops/src/erp_devops/models/requests/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/requests/exceptions/request_status_exceptions.py`
- `backend/devops/src/erp_devops/models/requests/exceptions/request_status_change_exceptions.py`
- `backend/devops/src/erp_devops/models/github/enums.py`
- `backend/devops/src/erp_devops/models/github/issues/github_issue_event.py`
- `backend/devops/src/erp_devops/models/github/issues/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/requests -n 2` and `uv run --package devops pytest backend/devops/tests/models/github -n 2` pass, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing on the changed files. `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the request-status models of ticket T1.26 in the closed service backend/devops (its own models/ package, erp_devops.models), exactly on the interface below, so that the tests of task K01 pass.

Specifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.

Follow AGENT.md:
- "Pydantic models": Field(description), validate_&lt;field> mode="before" without @classmethod, None becomes the default, bool refused, strings stripped.
- "Exceptions": grouped files opened by their base, re-exported with a sorted __all__.
- "Messages": "Invalid &lt;field>: {value!r}." then "Must be ...".
- Google docstrings listing every attribute. Models never log.
- No `|` unions.
Follow the existing request_status.py as the model of shape. models/requests/ goes from 3 to 4 Python files, and models/github/issues/ from 3 to 4: both stay within the limit of 5. GithubIssueEvent keeps action and state_reason as raw str: the enums are used by the service to match them.

Interface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra="forbid". Every field has Field(description=...) and a validate_&lt;field> (mode="before") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.

1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]
   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500
   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)
   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.
   model_validator(mode="after"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.
   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.

2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra="forbid": one recorded change of a request's status, with whose request it is.
   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)
   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).
   model_validator(mode="after"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.
   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.

3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):
   GithubIssueAction(StrEnum) @unique: CLOSED = "closed", MILESTONED = "milestoned", OPENED = "opened", UNLABELED = "unlabeled"
   GithubStateReason(StrEnum) @unique: COMPLETED = "completed", NOT_PLANNED = "not_planned"

4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra="forbid": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.
   ClassVar NUMBER_MIN: int = 1
   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)
   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.
   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.

### <a id="k11"></a>K11: Configuration: RequestsConfig, DevopsConfig.requests and the requests section of conf/app.yaml

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K03](#k03) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/config/requests/__init__.py`
- `backend/devops/src/erp_devops/models/config/requests/requests_config.py`
- `backend/devops/src/erp_devops/models/config/requests/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/config/requests/exceptions/requests_config_exceptions.py`
- `backend/devops/src/erp_devops/models/devops_configs/devops_config.py`
- `backend/devops/src/erp_devops/models/config/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py`
- `backend/devops/conf/app.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/config -n 2` and `uv run --package devops pytest backend/devops/tests/conf -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the configuration of the request statuses, notices, votes and status webhook of ticket T1.26 (backend/devops), exactly on the interface below, so that the tests of task K03 pass.

Specifications applied: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): the vote threshold is configurable and is 25. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md): the "request status changed" webhook. E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md).

Shape RequestsConfig like erp_devops/models/config/budgets/budgets_config.py. Add DevopsConfig.requests with its validator, like validate_store, and add SEDevopsConfigInvalidRequests to devops_config_exceptions.py and its __init__ re-export. Write the requests section into backend/devops/conf/app.yaml with every default written out (AGENT.md "Layout"). Follow AGENT.md: "Pydantic models", "Exceptions", "Messages", "Naming" (units in names: webhook_timeout_s).

Interface (the tests and the code meet on it): 1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra="forbid", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.
   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)
   Fields and defaults: statuses_path: str = "data/request_statuses.jsonl"; notices_path: str = "data/request_notices.jsonl"; votes_path: str = "data/votes.jsonl"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)
   Each field has Field(description=...) and a validate_&lt;field> (mode="before"). None becomes the default. Paths are stripped and must not be empty.
   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.
2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.
3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.

### <a id="k10"></a>K10: Models: RequestNotice, Vote, PublicRequest and their enums

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K02](#k02), [K09](#k09) | [K13](#k13) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/models/notices/__init__.py`
- `backend/devops/src/erp_devops/models/notices/enums.py`
- `backend/devops/src/erp_devops/models/notices/request_notice.py`
- `backend/devops/src/erp_devops/models/notices/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/notices/exceptions/request_notice_exceptions.py`
- `backend/devops/src/erp_devops/models/votes/__init__.py`
- `backend/devops/src/erp_devops/models/votes/enums.py`
- `backend/devops/src/erp_devops/models/votes/vote.py`
- `backend/devops/src/erp_devops/models/votes/public_request.py`
- `backend/devops/src/erp_devops/models/votes/exceptions/__init__.py`
- `backend/devops/src/erp_devops/models/votes/exceptions/vote_exceptions.py`
- `backend/devops/src/erp_devops/models/votes/exceptions/public_request_exceptions.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/models/notices -n 2` and `uv run --package devops pytest backend/devops/tests/models/votes -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean on the new files, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the notice and vote models of ticket T1.26 in backend/devops (erp_devops.models.notices and erp_devops.models.votes, both new packages), exactly on the interface below, so that the tests of task K02 pass. RequestNotice uses RequestStatus, from task K09.

Specifications applied: the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01, the AI disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).

Follow AGENT.md: "Pydantic models", "Exceptions", "Data and enums" (StrEnum @unique, members under Attributes:, enums.py sorted) and "Messages". Models never log. Shape the files like erp_devops/models/requests/request_status.py and its exceptions.

Interface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra="forbid". Every field has Field(description=...) and a validate_&lt;field> (mode="before") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).

1. erp_devops.models.notices.enums (new, sorted by class name):
   NoticeChannel(StrEnum) @unique: EMAIL = "email", IN_APP = "in_app"
   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = "feature_factory_offer", SHIPPED = "shipped", STATUS_CHANGED = "status_changed", STUDIED_AGAIN = "studied_again"

2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra="forbid": one notice to a customer about a request.
   ClassVar REQUEST_MIN: int = 1
   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime
   model_validator(mode="after"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.
   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.

3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = "counted", WITHDRAWN = "withdrawn"

4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra="forbid": a hosted company's vote on a public request (E-F25-14).
   ClassVar REQUEST_MIN: int = 1
   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime
   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.

5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra="forbid": one declined request as the public list shows it, anonymised (BR-F25-17).
   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0
   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)
   It has no company, reporter or person field, and extra="forbid" refuses them.
   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.
   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.

### <a id="k12"></a>K12: Storage: RequestStatusRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K04](#k04), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request_status/__init__.py`
- `backend/devops/src/erp_devops/storage/request_status/request_status_repository.py`
- `backend/devops/src/erp_devops/storage/request_status/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/request_status/exceptions/request_status_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request_status -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement RequestStatusRepository, the append-only store of the request status changes (E-F25-09: every change kept, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md). This is ticket T1.26 in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/request_status/ (task K04) pass.

Copy the shape of erp_devops/storage/budgets/budget_notice_repository.py and its storage errors: JsonLinesRepository, _parse with the RecordUnreadable error, asyncio.to_thread, unsupported operations through the base's helper, and never logging a line's content (the changes hold the company and the reporter). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging", "Exceptions" (family SE&lt;Domain>Error in &lt;domain>_errors.py, the cause kept), docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): All three repositories of this ticket subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.

erp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])
   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.
   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.
   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.
   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.
   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].
   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.
   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).
Models: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom); erp_devops.models.base.no_payload.NoPayload.

### <a id="k14"></a>K14: Storage: StatusWebhookRepository sends the request status changed webhook

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K05](#k05), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/webhooks/__init__.py`
- `backend/devops/src/erp_devops/storage/webhooks/status_webhook_repository.py`
- `backend/devops/src/erp_devops/storage/webhooks/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/webhooks/exceptions/webhook_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/webhooks -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the sender of the "request status changed" webhook of the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), for ticket T1.26 acceptance 10, in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/webhooks/ (task K05) pass. Data: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md).

Use httpx.AsyncClient, as erp_devops/storage/user_ticket/user_ticket_repository.py does: httpx is already a dependency of the devops package. Do not touch pyproject.toml or uv.lock.
- **The body never holds the company, the reporter or the title**: a subscriber learns the request number and its status only.
- Try every URL. Log each failure at WARNING with the URL index and the error type name. Then log at ERROR and raise SEWebhookDeliveryError once, from the last error.
- Never log the body.
Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging", "Exceptions", "Messages", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])
  EVENT: ClassVar[str] = "request.status_changed"
  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None
  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {"event": EVENT, "request": payload.status.request, "status": payload.status.status value, "release": Optional[str], "reason": Optional[str], "custom": bool, "changed_at": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.
  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.
  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).
Models used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.

### <a id="k13"></a>K13: Storage: RequestNoticeRepository and VoteRepository

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K04](#k04), [K10](#k10) | [K15](#k15), [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/notices/__init__.py`
- `backend/devops/src/erp_devops/storage/notices/request_notice_repository.py`
- `backend/devops/src/erp_devops/storage/notices/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/notices/exceptions/request_notice_storage_errors.py`
- `backend/devops/src/erp_devops/storage/votes/__init__.py`
- `backend/devops/src/erp_devops/storage/votes/vote_repository.py`
- `backend/devops/src/erp_devops/storage/votes/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/votes/exceptions/vote_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/notices -n 2` and `uv run --package devops pytest backend/devops/tests/storage/votes -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement RequestNoticeRepository and VoteRepository, the append-only stores of the notices to the customers and of the votes (E-F25-14, one line per change, docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). This is ticket T1.26 in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/notices/ and backend/devops/tests/storage/votes/ (task K04) pass. The notifications page: docs/specs/02-functional/f25-devops-agents/notifications.md.

Copy the shape of erp_devops/storage/budgets/budget_notice_repository.py: JsonLinesRepository, _parse with the RecordUnreadable error, asyncio.to_thread, and unsupported operations through the base's helper. Never log a line's content, a company or a reporter; log counts and request numbers only. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging" (ERROR just before raising), "Exceptions", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): Both subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.

1. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])
   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.
   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.
   async update / delete: raise SEOperationNotSupportedError.
   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.
   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).

2. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])
   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).
   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.
   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.
   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.
   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.
   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).
Models: erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.

### <a id="k15"></a>K15: Service: RequestNoticeService tells the reporter and the voters, in the app and by email

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K06](#k06), [K13](#k13) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/notices/__init__.py`
- `backend/devops/src/erp_devops/service/notices/request_notice_service.py`
- `backend/devops/src/erp_devops/service/notices/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/notices/exceptions/request_notice_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/notices -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement RequestNoticeService (ticket T1.26, backend/devops) on the interface below, so that backend/devops/tests/service/notices/test_request_notice_service.py (task K06) passes.

Specifications:
- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md): the reporter is told at each change, by in-app and email.
- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md): plain words.
- BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md): the AI disclosed, so every notice has ai_disclosed=True.
- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md): voters told too.
- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): voters told when studied again or shipped.
The EMAIL notices are stored for the platform's mail relay to deliver. No SMTP is sent from this service (an assumption of the plan). Never log a company, a reporter or a notice's content: log counts, kinds and request numbers. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging", "Exceptions", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): erp_devops.service.notices.request_notice_service.RequestNoticeService
   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200
   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None
   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).
   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.
   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset &lt; 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].
   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).
Used: erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository (create, list((company, offset, limit))), erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.notices.enums.NoticeChannel and NoticeKind, erp_devops.models.requests.request_status_change.RequestStatusChange.

### <a id="k16"></a>K16: Service: RequestStatusService computes the status from GitHub events, tells the customer and sends the webhook

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 6 | [K06](#k06), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request_status/__init__.py`
- `backend/devops/src/erp_devops/service/request_status/request_status_service.py`
- `backend/devops/src/erp_devops/service/request_status/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/request_status/exceptions/request_status_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request_status/request_status_service -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement RequestStatusService (ticket T1.26, backend/devops) on the interface below, so that the tests of backend/devops/tests/service/request_status/request_status_service/ (task K06) pass. They cover acceptance criteria 1 to 5, 9 and 10 of docs/tickets/T1.26/TICKET.md.

Specifications:
- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md).
- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only, so another company's request answers the same error as an unknown one.
- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md).
- UC-F25-16 and BR-F25-10 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md): declined with custom=True, offered without an F19 link until F19 exists.
- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).
- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).
- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), D432 (docs/specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md).
Use match/case on GithubIssueAction and GithubStateReason (AGENT.md "Data and enums"). **A security request (submission.security) is never matched** (BR-F25-12). Never log a company, a reporter, a title or a reason: log request numbers, statuses and counts. A webhook failure is a WARNING and does not undo the change. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging", "Exceptions", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): erp_devops.service.request_status.request_status_service.RequestStatusService
   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)
   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None
   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)
   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:
     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):
        - "opened" -> RECEIVED;
        - "unlabeled" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value ("needs-maintainer-approval") -> STUDIED;
        - "milestoned" with a milestone -> PLANNED, release = milestone;
        - "closed" with state_reason "completed" and a milestone -> SHIPPED, release = milestone;
        - "closed" with state_reason "not_planned" -> DECLINED, reason = event.reason.
        Any other event returns None, and nothing is stored or sent.
     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.
     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.
     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.
     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.
   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.
   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.
   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).
   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.
   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.
   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).

Used from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestNoticeService (notify_reporter, notify_voters), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, Vote and VoteState as pinned in their tasks.

### <a id="k17"></a>K17: Service: VoteService (public anonymised list, one vote per company, studied again past the threshold) and the RequestStatusServices assembler

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 7 | [K07](#k07), [K16](#k16), [K11](#k11) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/votes/__init__.py`
- `backend/devops/src/erp_devops/service/votes/vote_service.py`
- `backend/devops/src/erp_devops/service/votes/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/votes/exceptions/vote_errors.py`
- `backend/devops/src/erp_devops/service/request_status/request_status_services.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/votes/vote_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/request_status -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement VoteService and the assembler RequestStatusServices (ticket T1.26, backend/devops) on the interface below, so that the tests of backend/devops/tests/service/votes/vote_service/ and backend/devops/tests/service/request_status/test_request_status_services.py (task K07) pass. They cover acceptance criteria 6, 7 and 8 of docs/tickets/T1.26/TICKET.md.

Specifications:
- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): public, never a company or person name, studied again when it passes the threshold.
- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): one vote per company, a second one refused, withdraw.
- E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md) and D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).
Anonymise as erp_devops.service.request.request_service.RequestService._replace does: known values first, longest first, any case, then the SanitiserCatalog patterns, each replaced by catalog.replacement. Do not change request_service.py. Shape RequestStatusServices like erp_devops/service/budgets/budget_services.py: it builds the repositories, so that api never imports storage. Never log a company or a title. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Logging", "Exceptions", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): 1. erp_devops.service.votes.vote_service.VoteService
   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None
   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)
   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.
   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.
   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.
   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).

2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).
   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None
   Attributes:
   - statuses: RequestStatusRepository(Path(requests.statuses_path))
   - notices: RequestNoticeRepository(Path(requests.notices_path))
   - votes: VoteRepository(Path(requests.votes_path))
   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)
   - intake_records: RequestRepository(intake.records_dir)
   - notice_service: RequestNoticeService(notices)
   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)
   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)
   - logger
   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)

Used from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.

### <a id="k18"></a>K18: API: the request status and public requests routers, roles, problems and wiring

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 8 | [K08](#k08), [K17](#k17) | [K19](#k19) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/role_guard.py`
- `backend/devops/src/erp_devops/api/v1/request_status/__init__.py`
- `backend/devops/src/erp_devops/api/v1/request_status/request_status_router.py`
- `backend/devops/src/erp_devops/api/v1/votes/__init__.py`
- `backend/devops/src/erp_devops/api/v1/votes/public_requests_router.py`
- `backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py`
- `backend/devops/src/erp_devops/api/app_factory.py`
- `backend/devops/tests/api/openapi_before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests/api -n 2` passes, including tests/api/test_openapi.py, test_app_factory.py and the new request_status and votes folders. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.

**Brief:**

Implement the HTTP API of ticket T1.26 in backend/devops on the interface below, so that the tests of backend/devops/tests/api/v1/request_status/ and backend/devops/tests/api/v1/votes/ (task K08) pass and the existing api tests keep passing. Requests and their status are reached through the API within roles, per the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).

Specifications: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): owner and administrator, own company. UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md): the maintainer offers. UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): owners and administrators of hosted companies. BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md).

Write the routers as classes, like erp_devops/api/v1/budgets/budgets_router.py, so that api/dependencies.py is not touched. The api/ folder is at 4 of 5 Python files: add no file to it. Rules:
- Routers hold no business rules.
- A route never answers a company or a reporter, except the caller's own notices.
- The company comes from RoleGuard.COMPANY_HEADER.
Wire RequestStatusServices in AppFactory.build with the intake copy whose sanitiser path is already located. Add the two tags. Extend OperationProblemHandler.ANSWERS and INVALID_REQUESTS. Regenerate backend/devops/tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi(), written with json.dumps(..., indent=2, sort_keys=True) as test_openapi.py checks. Do not edit test_openapi.py. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: "Layout" (api imports service, never storage), "Logging", docstrings, and async after sync in each banner section.

Interface (the tests and the code meet on it): 1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = "administrator" and COMPANY_HEADER: ClassVar[str] = "X-SimpleERP-Company" (the header naming the caller's company). HEADER stays "X-SimpleERP-Role". MAINTAINER = "maintainer" and OWNER = "owner" are unchanged.

2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter
   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)
   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None
   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail "SECompanyMissing", when it is missing or empty.
   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {"request": int, "status": str, "release": Optional[str], "reason": Optional[str], "title": str, "custom": bool, "changed_at": ISO str}. It never holds company or reporter.
   @property router -> APIRouter, tags ["Request status"]:
     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {"changed": bool, "item": item or null}
     GET /v1/request-statuses (READERS, company header) -> 200 {"items": [item, ...]}, for the caller's company only, newest first
     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's
     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {"items": [RequestNotice.model_dump(mode="json"), ...], "offset": int, "limit": int}, the caller's company's IN_APP notices; 422 for a bad page
     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {"reason": str} -> 200 item (custom true, status declined); 404 when the request has no status

3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter
   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)
   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None
   @property router -> APIRouter, tags ["Public requests"]:
     GET /v1/public-requests (VOTERS) -> 200 {"items": [PublicRequest.model_dump(mode="json"), ...]}
     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {"request": int, "state": "counted", "cast_at": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public
     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {"request": int, "state": "withdrawn", "cast_at": ISO str}; 404 when the company has no counted vote

4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.

5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {"name": "Request status", ...} and {"name": "Public requests", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).

### <a id="k19"></a>K19: README: backend/devops explains request status, notices, votes and the webhook

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 9 | [K18](#k18) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/devops/.graphify/graph.svg`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.

**Brief:**

Update backend/devops/README.md for ticket T1.26, in the shape of the root README.md (the readme skill in .claude/skills/readme/, TKT-29).

Specifications to explain, with their IDs:
- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- UC-F25-14, UC-F25-15, UC-F25-16, UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/)
- BR-F25-09, BR-F25-10, BR-F25-17, BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/)
- the notifications and integrations pages (docs/specs/02-functional/f25-devops-agents/notifications.md, integrations.md)
- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- D432 and D482 (docs/specs/06-decisions/f25-devops-agents/)

What to do:
- In 💼 Business logic, add how the customer is told in plain words, the feature-factory offer, and the anonymised public votes with their threshold.
- In ⚙️ How it works, add the step-by-step mechanism, each step linked to its file: GithubIssueEvent -> RequestStatusService.record_event -> RequestStatusRepository -> RequestNoticeService (in-app and email) -> StatusWebhookRepository, and VoteService -> study_again. Extend the Mermaid diagram.
- In 📁 Structure, add the new folders: models/notices, models/votes, models/config/requests, storage/request_status|notices|votes|webhooks, service/notices|request_status|votes, api/v1/request_status|votes.
- In Configuration, add the requests section of conf/app.yaml.
- In Usage, add the new routes and their roles.
Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit backend/README.md, a container README that `ticket_tree.py integrate` redraws. Do not change docs/specs/. British English, no em dashes.

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Tests: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/requests/test_request_status.py",
      "backend/devops/tests/models/requests/test_request_status_change.py",
      "backend/devops/tests/models/github/issues/test_github_issue_event.py",
      "backend/devops/tests/models/github/test_enums.py"
    ],
    "brief": "Write the failing tests, before the code, for the request-status models of ticket T1.26 in the closed service backend/devops (package erp_devops), on the interface below. Do not change it.\n\nSpecifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), BR-F25-09 The customer is told in plain words (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): planned shows its release, declined shows its reason. BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md) for the custom flag. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nWhat to do:\n- Extend backend/devops/tests/models/requests/test_request_status.py (it exists, one TestRequestStatus class). Cover the new reason field: stripped, empty refused, longer than REASON_LENGTH_MAX refused, non-str refused. Cover the new rules: planned without a release is refused with SERequestStatusPlannedWithoutRelease, and declined without a reason is refused with SERequestStatusDeclinedWithoutReason. Keep the existing tests passing for valid cases, and keep the six model tests (test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip).\n- Add test_request_status_change.py with one TestRequestStatusChange class and the six model tests. Also cover: a naive changed_at is refused, custom=True on a non-declined status is refused (SERequestStatusChangeCustomNotDeclined), and the model is frozen.\n- Add tests/models/github/issues/test_github_issue_event.py with one TestGithubIssueEvent class and the six model tests. Cover: number 0 and True are refused, an empty title is refused, optional strings stay None or are stripped, and an unknown action string is accepted.\n- Extend tests/models/github/test_enums.py (one TestEnums class) for GithubIssueAction and GithubStateReason: their values, @unique, and the file sorted by class name.\nAssert the specific exception class every time. Use parametrize for cases of the same behaviour. No mocks. No __init__.py in tests. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.\n\n1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]\n   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500\n   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)\n   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.\n   model_validator(mode=\"after\"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.\n   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.\n\n2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra=\"forbid\": one recorded change of a request's status, with whose request it is.\n   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)\n   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).\n   model_validator(mode=\"after\"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.\n   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.\n\n3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):\n   GithubIssueAction(StrEnum) @unique: CLOSED = \"closed\", MILESTONED = \"milestoned\", OPENED = \"opened\", UNLABELED = \"unlabeled\"\n   GithubStateReason(StrEnum) @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not_planned\"\n\n4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra=\"forbid\": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.\n   ClassVar NUMBER_MIN: int = 1\n   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)\n   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.\n   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.",
    "done_when": "`uv run ruff check backend/devops/tests/models/requests backend/devops/tests/models/github` passes, and `uv run --package devops pytest backend/devops/tests/models/requests -n 2` then `uv run --package devops pytest backend/devops/tests/models/github -n 2` fail only on the pinned names not existing yet (ImportError or AttributeError) or the new rules not being enforced. The existing tests of those folders that do not touch the new interface still pass.",
    "interface": "Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.\n\n1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]\n   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500\n   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)\n   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.\n   model_validator(mode=\"after\"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.\n   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.\n\n2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra=\"forbid\": one recorded change of a request's status, with whose request it is.\n   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)\n   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).\n   model_validator(mode=\"after\"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.\n   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.\n\n3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):\n   GithubIssueAction(StrEnum) @unique: CLOSED = \"closed\", MILESTONED = \"milestoned\", OPENED = \"opened\", UNLABELED = \"unlabeled\"\n   GithubStateReason(StrEnum) @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not_planned\"\n\n4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra=\"forbid\": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.\n   ClassVar NUMBER_MIN: int = 1\n   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)\n   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.\n   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Tests: RequestNotice, Vote, PublicRequest and their enums",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/notices/test_request_notice.py",
      "backend/devops/tests/models/notices/test_enums.py",
      "backend/devops/tests/models/votes/test_vote.py",
      "backend/devops/tests/models/votes/test_public_request.py",
      "backend/devops/tests/models/votes/test_enums.py"
    ],
    "brief": "Write the failing tests, before the code, for the notice and vote models of ticket T1.26 in backend/devops (package erp_devops), on the interface below.\n\nSpecifications applied: the F25 notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md): the reporter is told at each change, in the app and by email. BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md). BR-F25-01, the AI is disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md). E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). BR-F25-17, declined requests stay public, anonymised (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md): no F19 link yet. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nWhat to do:\n- One Test<Model> class per file, each with the six model tests: test_defaults, test_full_valid_construction, test_none_becomes_the_default, test_rejects_bad_values, test_rejects_unknown_keys, test_round_trip.\n- RequestNotice: ai_disclosed=False is refused with SERequestNoticeNotDisclosed. A status whose request differs is refused with SERequestNoticeRequestMismatch. A naive raised_at is refused.\n- PublicRequest: passing company, reporter or any other unknown key is refused (acceptance 6: no company or person name). votes=-1 and votes=True are refused.\n- Vote: a naive cast_at is refused, and the state defaults to COUNTED.\n- One test_enums.py per folder, each with one TestEnums class: the values, @unique, and each enums.py sorted by class name.\nAssert the specific exception. No mocks. No __init__.py. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).\n\n1. erp_devops.models.notices.enums (new, sorted by class name):\n   NoticeChannel(StrEnum) @unique: EMAIL = \"email\", IN_APP = \"in_app\"\n   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = \"feature_factory_offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status_changed\", STUDIED_AGAIN = \"studied_again\"\n\n2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra=\"forbid\": one notice to a customer about a request.\n   ClassVar REQUEST_MIN: int = 1\n   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime\n   model_validator(mode=\"after\"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.\n   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.\n\n3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\"\n\n4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra=\"forbid\": a hosted company's vote on a public request (E-F25-14).\n   ClassVar REQUEST_MIN: int = 1\n   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime\n   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.\n\n5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra=\"forbid\": one declined request as the public list shows it, anonymised (BR-F25-17).\n   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0\n   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)\n   It has no company, reporter or person field, and extra=\"forbid\" refuses them.\n   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.\n   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.",
    "done_when": "`uv run ruff check backend/devops/tests/models/notices backend/devops/tests/models/votes` passes, and `uv run --package devops pytest backend/devops/tests/models/notices -n 2` and `uv run --package devops pytest backend/devops/tests/models/votes -n 2` fail only with ImportError on the pinned modules.",
    "interface": "Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).\n\n1. erp_devops.models.notices.enums (new, sorted by class name):\n   NoticeChannel(StrEnum) @unique: EMAIL = \"email\", IN_APP = \"in_app\"\n   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = \"feature_factory_offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status_changed\", STUDIED_AGAIN = \"studied_again\"\n\n2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra=\"forbid\": one notice to a customer about a request.\n   ClassVar REQUEST_MIN: int = 1\n   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime\n   model_validator(mode=\"after\"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.\n   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.\n\n3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\"\n\n4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra=\"forbid\": a hosted company's vote on a public request (E-F25-14).\n   ClassVar REQUEST_MIN: int = 1\n   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime\n   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.\n\n5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra=\"forbid\": one declined request as the public list shows it, anonymised (BR-F25-17).\n   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0\n   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)\n   It has no company, reporter or person field, and extra=\"forbid\" refuses them.\n   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.\n   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Tests: RequestsConfig, the requests section of DevopsConfig and conf/app.yaml",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/models/config/requests/test_requests_config.py",
      "backend/devops/tests/models/devops_configs/test_devops_config.py",
      "backend/devops/tests/conf/test_app_yaml.py"
    ],
    "brief": "Write the failing tests, before the code, for the configuration of request statuses, notices, votes and the status webhook (ticket T1.26, backend/devops).\n\nSpecifications applied: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): the vote threshold is configurable and is 25. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md): the \"request status changed\" webhook. E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). AGENT.md \"Layout\": conf/app.yaml writes out every default.\n\nWhat to do:\n- Add tests/models/config/requests/test_requests_config.py with one TestRequestsConfig class and the six model tests. Cover: vote_threshold 0 and True are refused; a webhook URL without http:// or https:// is refused; webhook_timeout_s 0 and True are refused; an int timeout is accepted.\n- Extend tests/models/config/test_devops_config.py: DevopsConfig().requests == RequestsConfig(); a mapping for requests is accepted; a non-mapping value is refused with SEDevopsConfigInvalidRequests; None becomes the default.\n- Extend tests/conf/test_app_yaml.py, keeping its existing tests: the file writes out the requests section exactly as {statuses_path: data/request_statuses.jsonl, notices_path: data/request_notices.jsonl, votes_path: data/votes.jsonl, vote_threshold: 25, webhook_urls: [], webhook_timeout_s: 10.0}, and DevopsConfig loads it as RequestsConfig().\nDo not add a file to backend/devops/tests/conf/: it has 5 Python files, the limit. Only edit test_app_yaml.py. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): 1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra=\"forbid\", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.\n   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)\n   Fields and defaults: statuses_path: str = \"data/request_statuses.jsonl\"; notices_path: str = \"data/request_notices.jsonl\"; votes_path: str = \"data/votes.jsonl\"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)\n   Each field has Field(description=...) and a validate_<field> (mode=\"before\"). None becomes the default. Paths are stripped and must not be empty.\n   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.\n2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.\n3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.",
    "done_when": "`uv run ruff check backend/devops/tests/models/config backend/devops/tests/conf/test_app_yaml.py` passes, and `uv run --package devops pytest backend/devops/tests/models/config/requests -n 2` fails only with ImportError on the pinned modules. The new tests in test_devops_config.py and test_app_yaml.py fail only for the missing requests section.",
    "interface": "1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra=\"forbid\", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.\n   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)\n   Fields and defaults: statuses_path: str = \"data/request_statuses.jsonl\"; notices_path: str = \"data/request_notices.jsonl\"; votes_path: str = \"data/votes.jsonl\"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)\n   Each field has Field(description=...) and a validate_<field> (mode=\"before\"). None becomes the default. Paths are stripped and must not be empty.\n   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.\n2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.\n3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Tests: RequestStatusRepository, RequestNoticeRepository and VoteRepository",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request_status/test_request_status_repository.py",
      "backend/devops/tests/storage/request_status/helpers.py",
      "backend/devops/tests/storage/notices/test_request_notice_repository.py",
      "backend/devops/tests/storage/votes/test_vote_repository.py"
    ],
    "brief": "Write the failing tests, before the code, for the three append-only JSON-lines repositories of ticket T1.26 (backend/devops). They keep the status changes (E-F25-09, every change audited), the notices and the votes (E-F25-14).\n\nSpecifications: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md): one vote per company, Counted then Withdrawn. The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nThe repositories follow the existing pattern of erp_devops.storage.budgets.budget_notice_repository.BudgetNoticeRepository and its tests (backend/devops/tests/storage/budgets/). Use real files under tmp_path, with no mocks.\n\nCover:\n- create then read;\n- the last line wins;\n- list order and slicing;\n- history order;\n- an unreadable line raises the repository's *RecordUnreadableError;\n- an unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError;\n- a missing file reads as empty;\n- the notices list keeps only the company asked;\n- VoteRepository.update appends a withdrawal that read then returns, and refuses a change whose request or company differs from the key (SEVoteStorageMismatchError);\n- VoteRepository.list gives one vote per company, the last one.\nPut the shared builders (a_change, a_notice, a_vote) in tests/storage/request_status/helpers.py and import them by full path. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): All three subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom), erp_devops.models.notices.request_notice.RequestNotice (notice_id, request, company, recipient, kind, channel, status, ai_disclosed, feature_factory_link, raised_at), erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.\n\n1. erp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])\n   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.\n   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.\n   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.\n   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].\n   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.\n   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).\n\n2. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])\n   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.\n   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.\n   async update / delete: raise SEOperationNotSupportedError.\n   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.\n   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).\n\n3. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])\n   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).\n   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.\n   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.\n   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.\n   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).",
    "done_when": "`uv run ruff check backend/devops/tests/storage/request_status backend/devops/tests/storage/notices backend/devops/tests/storage/votes` passes, and `uv run --package devops pytest <each folder> -n 2` fails only with ImportError on the pinned modules.",
    "interface": "All three subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom), erp_devops.models.notices.request_notice.RequestNotice (notice_id, request, company, recipient, kind, channel, status, ai_disclosed, feature_factory_link, raised_at), erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.\n\n1. erp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])\n   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.\n   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.\n   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.\n   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].\n   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.\n   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).\n\n2. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])\n   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.\n   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.\n   async update / delete: raise SEOperationNotSupportedError.\n   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.\n   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).\n\n3. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])\n   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).\n   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.\n   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.\n   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.\n   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Tests: StatusWebhookRepository sends the request status changed webhook",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/webhooks/test_status_webhook_repository.py"
    ],
    "brief": "Write the failing tests, before the code, for the sender of the \"request status changed\" webhook of the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), ticket T1.26 acceptance 10, in backend/devops. Data: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nUse the existing stand-in HTTP server of backend/devops/tests/support/stand_in/ (stand_in_server.py and its siblings) as a real local server. Read those files first. Do not add a file to that folder: it holds 5 Python files, the limit.\n\nCover:\n- one POST per configured URL, with the exact JSON body below;\n- the body never holds the company, the reporter or the title;\n- no URL means no call and no error;\n- a URL answering 500, or a closed port, raises SEWebhookDeliveryError, but only after the other URLs were tried;\n- read, update, delete and list raise SEOperationNotSupportedError.\nOne TestStatusWebhookRepository class. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])\n  EVENT: ClassVar[str] = \"request.status_changed\"\n  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None\n  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {\"event\": EVENT, \"request\": payload.status.request, \"status\": payload.status.status value, \"release\": Optional[str], \"reason\": Optional[str], \"custom\": bool, \"changed_at\": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.\n  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.\n  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run ruff check backend/devops/tests/storage/webhooks` passes, and `uv run --package devops pytest backend/devops/tests/storage/webhooks -n 2` fails only with ImportError on the pinned module.",
    "interface": "erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])\n  EVENT: ClassVar[str] = \"request.status_changed\"\n  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None\n  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {\"event\": EVENT, \"request\": payload.status.request, \"status\": payload.status.status value, \"release\": Optional[str], \"reason\": Optional[str], \"custom\": bool, \"changed_at\": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.\n  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.\n  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Tests: RequestStatusService (GitHub events, notices, offer, own-company reads) and RequestNoticeService",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request_status/request_status_service/conftest.py",
      "backend/devops/tests/service/request_status/request_status_service/helpers.py",
      "backend/devops/tests/service/request_status/request_status_service/test_github_events.py",
      "backend/devops/tests/service/request_status/request_status_service/test_study_and_offer.py",
      "backend/devops/tests/service/request_status/request_status_service/test_reads.py",
      "backend/devops/tests/service/notices/test_request_notice_service.py"
    ],
    "brief": "Write the failing tests, before the code, for the request status and notice services of ticket T1.26 (backend/devops). They cover acceptance criteria 1 to 5, 9 and 10 of docs/tickets/T1.26/TICKET.md.\n\nSpecifications:\n- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only, planned shows the release, declined shows the reason.\n- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md): owner and voters told when it ships.\n- UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md) and BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md).\n- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md) and BR-F25-01, AI disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md).\n- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).\n- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) and FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md).\n\nUse real repositories on tmp_path, and no mocks:\n- seed intake records with the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir) and erp_devops.models.intake.intake_record.IntakeRecord (see backend/devops/tests/storage/request/request/helpers.py for builders);\n- seed votes with VoteRepository;\n- use StatusWebhookRepository([], 1.0) for no webhook, and a URL to a closed local port for the delivery failure (the change must stay, with a WARNING logged; see backend/devops/tests/support/logs/log_capture.py);\n- use the stand-in server of backend/devops/tests/support/stand_in/ to see the webhook sent once per change. Do not add files to that folder.\n\nCover:\n- each event mapping;\n- unknown actions and unknown issues ignored;\n- a security request is never matched;\n- the same status twice gives no second notice;\n- a decline without a reason is refused and stores nothing;\n- shipped tells the reporter (IN_APP and EMAIL, ai_disclosed true) and each COUNTED voter company (a WITHDRAWN one is not told);\n- study_again and offer_feature_factory (custom true, NoticeKind.FEATURE_FACTORY_OFFER, feature_factory_link None);\n- read refuses another company's request with SERequestStatusUnknownRequestError;\n- list_of_company never returns another company's request;\n- declined;\n- RequestNoticeService.list keeps IN_APP only and checks the page bounds.\nOne Test class per file. Shared builders go in helpers.py and fixtures in conftest.py. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): 1. erp_devops.service.notices.request_notice_service.RequestNoticeService\n   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200\n   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None\n   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).\n   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.\n   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset < 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].\n   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).\n\n2. erp_devops.service.request_status.request_status_service.RequestStatusService\n   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)\n   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None\n   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)\n   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:\n     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):\n        - \"opened\" -> RECEIVED;\n        - \"unlabeled\" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value (\"needs-maintainer-approval\") -> STUDIED;\n        - \"milestoned\" with a milestone -> PLANNED, release = milestone;\n        - \"closed\" with state_reason \"completed\" and a milestone -> SHIPPED, release = milestone;\n        - \"closed\" with state_reason \"not_planned\" -> DECLINED, reason = event.reason.\n        Any other event returns None, and nothing is stored or sent.\n     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.\n     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.\n     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.\n     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.\n   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.\n   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.\n   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).\n   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.\n   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.\n   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).\n\nUsed from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, NoticeChannel, RequestNotice, Vote and VoteState as pinned in their model tasks.",
    "done_when": "`uv run ruff check backend/devops/tests/service/request_status backend/devops/tests/service/notices` passes, and `uv run --package devops pytest backend/devops/tests/service/request_status/request_status_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/notices -n 2` fail only with ImportError on the pinned modules.",
    "interface": "1. erp_devops.service.notices.request_notice_service.RequestNoticeService\n   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200\n   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None\n   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).\n   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.\n   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset < 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].\n   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).\n\n2. erp_devops.service.request_status.request_status_service.RequestStatusService\n   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)\n   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None\n   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)\n   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:\n     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):\n        - \"opened\" -> RECEIVED;\n        - \"unlabeled\" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value (\"needs-maintainer-approval\") -> STUDIED;\n        - \"milestoned\" with a milestone -> PLANNED, release = milestone;\n        - \"closed\" with state_reason \"completed\" and a milestone -> SHIPPED, release = milestone;\n        - \"closed\" with state_reason \"not_planned\" -> DECLINED, reason = event.reason.\n        Any other event returns None, and nothing is stored or sent.\n     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.\n     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.\n     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.\n     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.\n   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.\n   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.\n   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).\n   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.\n   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.\n   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).\n\nUsed from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, NoticeChannel, RequestNotice, Vote and VoteState as pinned in their model tasks.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Tests: VoteService (public list, one vote per company, threshold, withdrawal) and RequestStatusServices",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/votes/vote_service/conftest.py",
      "backend/devops/tests/service/votes/vote_service/helpers.py",
      "backend/devops/tests/service/votes/vote_service/test_public_requests.py",
      "backend/devops/tests/service/votes/vote_service/test_casting.py",
      "backend/devops/tests/service/votes/vote_service/test_threshold.py",
      "backend/devops/tests/service/request_status/test_request_status_services.py"
    ],
    "brief": "Write the failing tests, before the code, for the vote service and the assembler of ticket T1.26 (backend/devops). They cover acceptance criteria 6, 7 and 8 of docs/tickets/T1.26/TICKET.md.\n\nSpecifications: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): public, no company or person name, studied again past the threshold. UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): one vote per company, a second one refused, withdraw (alternative flow 3a). E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).\n\nUse real things on tmp_path, with no mocks. Build a real RequestStatusService with real repositories and StatusWebhookRepository([], 1.0). Seed declined requests through statuses' repository or through record_event with intake records (builders in backend/devops/tests/storage/request/request/helpers.py). Load the real sanitiser catalogue with SanitiserCatalog.load(<repo>/backend/devops/conf/catalogs/sanitiser_patterns.yaml).\n\nCover:\n- the public list holds only declined requests;\n- a title or reason naming the company or the reporter (any case) comes out with the sanitiser's replacement, and the serialised PublicRequest never contains the company or the reporter;\n- the vote counts count COUNTED only;\n- a second COUNTED vote of the same company raises SEVoteDuplicateError;\n- a vote on a non-declined or unknown request raises SEVoteRequestNotPublicError;\n- with threshold 25, the 26th vote calls study_again: the status becomes STUDIED, the reporter and voters get NoticeKind.STUDIED_AGAIN, and the request leaves the public list. The 25th vote does not;\n- withdraw sets WITHDRAWN, and without a COUNTED vote raises SEVoteNotFoundError;\n- voting again after a withdrawal is accepted.\nIn test_request_status_services.py, check that RequestStatusServices(IntakeConfig(records_dir=..., sanitiser_catalog_path=...), RequestsConfig(statuses_path=..., notices_path=..., votes_path=...)) exposes the pinned attributes, of the pinned types, on the configured paths. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): 1. erp_devops.service.votes.vote_service.VoteService\n   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None\n   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)\n   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.\n   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.\n   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.\n   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).\n\n2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).\n   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None\n   Attributes:\n   - statuses: RequestStatusRepository(Path(requests.statuses_path))\n   - notices: RequestNoticeRepository(Path(requests.notices_path))\n   - votes: VoteRepository(Path(requests.votes_path))\n   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)\n   - intake_records: RequestRepository(intake.records_dir)\n   - notice_service: RequestNoticeService(notices)\n   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)\n   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)\n   - logger\n   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)\n\nUsed from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.",
    "done_when": "`uv run ruff check backend/devops/tests/service/votes backend/devops/tests/service/request_status/test_request_status_services.py` passes, and `uv run --package devops pytest backend/devops/tests/service/votes/vote_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/request_status/test_request_status_services.py` fail only with ImportError on the pinned modules.",
    "interface": "1. erp_devops.service.votes.vote_service.VoteService\n   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None\n   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)\n   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.\n   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.\n   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.\n   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).\n\n2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).\n   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None\n   Attributes:\n   - statuses: RequestStatusRepository(Path(requests.statuses_path))\n   - notices: RequestNoticeRepository(Path(requests.notices_path))\n   - votes: VoteRepository(Path(requests.votes_path))\n   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)\n   - intake_records: RequestRepository(intake.records_dir)\n   - notice_service: RequestNoticeService(notices)\n   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)\n   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)\n   - logger\n   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)\n\nUsed from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Tests: the request status and public requests routes",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/request_status/conftest.py",
      "backend/devops/tests/api/v1/request_status/test_request_status_router.py",
      "backend/devops/tests/api/v1/request_status/test_github_issue_events.py",
      "backend/devops/tests/api/v1/votes/conftest.py",
      "backend/devops/tests/api/v1/votes/test_public_requests_router.py"
    ],
    "brief": "Write the failing tests, before the code, for the HTTP API of ticket T1.26 (backend/devops). Requests and their status are reached through the API within roles, per the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).\n\nSpecifications: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only. UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md). UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md). BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md). BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).\n\nBuild the real application with erp_devops.api.app_factory.AppFactory(DevopsConfig(...)).build() and fastapi.testclient.TestClient. Point the intake records_dir, the store paths and the requests paths (statuses_path, notices_path, votes_path) at tmp_path, the way backend/devops/tests/api/v1/budgets/ and tests/api/v1/intake/requests/conftest.py do. Seed intake records with RequestRepository and IntakeRecord (builders in backend/devops/tests/storage/request/request/helpers.py). Drive the statuses through POST /v1/github/issue-events with the maintainer role.\n\nCover:\n- a wrong or missing role answers 403 on every route;\n- a missing company header answers 403;\n- an event body with an unknown key, or a decline with no reason, answers 422 problem+json;\n- an ignored event answers changed false;\n- GET /v1/request-statuses lists only the caller's company, and no item holds company or reporter;\n- reading another company's request answers 404;\n- planned shows the release, and declined shows the reason;\n- notices are IN_APP only, with ai_disclosed true;\n- the feature-factory offer answers custom true;\n- the public list has no company or reporter name anywhere in the body;\n- a second vote answers 409, the vote answer never names the company, and DELETE withdraws;\n- with a 25 threshold, the 26th vote moves the request to studied.\nDo not edit backend/devops/tests/api/test_openapi.py or openapi_before.json: the api implementer regenerates the snapshot. Follow AGENT.md, \"Tests\".\n\nInterface (the tests and the code meet on it): 1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\" and COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\" (the header naming the caller's company). HEADER stays \"X-SimpleERP-Role\". MAINTAINER = \"maintainer\" and OWNER = \"owner\" are unchanged.\n\n2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter\n   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)\n   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None\n   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail \"SECompanyMissing\", when it is missing or empty.\n   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {\"request\": int, \"status\": str, \"release\": Optional[str], \"reason\": Optional[str], \"title\": str, \"custom\": bool, \"changed_at\": ISO str}. It never holds company or reporter.\n   @property router -> APIRouter, tags [\"Request status\"]:\n     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {\"changed\": bool, \"item\": item or null}\n     GET /v1/request-statuses (READERS, company header) -> 200 {\"items\": [item, ...]}, for the caller's company only, newest first\n     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's\n     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {\"items\": [RequestNotice.model_dump(mode=\"json\"), ...], \"offset\": int, \"limit\": int}, the caller's company's IN_APP notices; 422 for a bad page\n     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {\"reason\": str} -> 200 item (custom true, status declined); 404 when the request has no status\n\n3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter\n   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None\n   @property router -> APIRouter, tags [\"Public requests\"]:\n     GET /v1/public-requests (VOTERS) -> 200 {\"items\": [PublicRequest.model_dump(mode=\"json\"), ...]}\n     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {\"request\": int, \"state\": \"counted\", \"cast_at\": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public\n     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {\"request\": int, \"state\": \"withdrawn\", \"cast_at\": ISO str}; 404 when the company has no counted vote\n\n4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.\n\n5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {\"name\": \"Request status\", ...} and {\"name\": \"Public requests\", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).",
    "done_when": "`uv run ruff check backend/devops/tests/api/v1/request_status backend/devops/tests/api/v1/votes` passes, and `uv run --package devops pytest backend/devops/tests/api/v1/request_status -n 2` and `uv run --package devops pytest backend/devops/tests/api/v1/votes -n 2` fail on the routes not existing yet (404 or ImportError on the pinned modules), and on nothing else.",
    "interface": "1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\" and COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\" (the header naming the caller's company). HEADER stays \"X-SimpleERP-Role\". MAINTAINER = \"maintainer\" and OWNER = \"owner\" are unchanged.\n\n2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter\n   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)\n   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None\n   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail \"SECompanyMissing\", when it is missing or empty.\n   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {\"request\": int, \"status\": str, \"release\": Optional[str], \"reason\": Optional[str], \"title\": str, \"custom\": bool, \"changed_at\": ISO str}. It never holds company or reporter.\n   @property router -> APIRouter, tags [\"Request status\"]:\n     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {\"changed\": bool, \"item\": item or null}\n     GET /v1/request-statuses (READERS, company header) -> 200 {\"items\": [item, ...]}, for the caller's company only, newest first\n     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's\n     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {\"items\": [RequestNotice.model_dump(mode=\"json\"), ...], \"offset\": int, \"limit\": int}, the caller's company's IN_APP notices; 422 for a bad page\n     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {\"reason\": str} -> 200 item (custom true, status declined); 404 when the request has no status\n\n3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter\n   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None\n   @property router -> APIRouter, tags [\"Public requests\"]:\n     GET /v1/public-requests (VOTERS) -> 200 {\"items\": [PublicRequest.model_dump(mode=\"json\"), ...]}\n     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {\"request\": int, \"state\": \"counted\", \"cast_at\": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public\n     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {\"request\": int, \"state\": \"withdrawn\", \"cast_at\": ISO str}; 404 when the company has no counted vote\n\n4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.\n\n5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {\"name\": \"Request status\", ...} and {\"name\": \"Public requests\", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Models: RequestStatus reason rules, RequestStatusChange, GithubIssueEvent and the GitHub enums",
    "agent": "implementer",
    "depends_on": [
      "K01"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/requests/request_status.py",
      "backend/devops/src/erp_devops/models/requests/request_status_change.py",
      "backend/devops/src/erp_devops/models/requests/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/requests/exceptions/request_status_exceptions.py",
      "backend/devops/src/erp_devops/models/requests/exceptions/request_status_change_exceptions.py",
      "backend/devops/src/erp_devops/models/github/enums.py",
      "backend/devops/src/erp_devops/models/github/issues/github_issue_event.py",
      "backend/devops/src/erp_devops/models/github/issues/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py"
    ],
    "brief": "Implement the request-status models of ticket T1.26 in the closed service backend/devops (its own models/ package, erp_devops.models), exactly on the interface below, so that the tests of task K01 pass.\n\nSpecifications applied: E-F25-09 Request status (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md), BR-F25-10 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md) and docs/technical/architecture/repository-layout.md.\n\nFollow AGENT.md:\n- \"Pydantic models\": Field(description), validate_<field> mode=\"before\" without @classmethod, None becomes the default, bool refused, strings stripped.\n- \"Exceptions\": grouped files opened by their base, re-exported with a sorted __all__.\n- \"Messages\": \"Invalid <field>: {value!r}.\" then \"Must be ...\".\n- Google docstrings listing every attribute. Models never log.\n- No `|` unions.\nFollow the existing request_status.py as the model of shape. models/requests/ goes from 3 to 4 Python files, and models/github/issues/ from 3 to 4: both stay within the limit of 5. GithubIssueEvent keeps action and state_reason as raw str: the enums are used by the service to match them.\n\nInterface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.\n\n1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]\n   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500\n   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)\n   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.\n   model_validator(mode=\"after\"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.\n   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.\n\n2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra=\"forbid\": one recorded change of a request's status, with whose request it is.\n   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)\n   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).\n   model_validator(mode=\"after\"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.\n   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.\n\n3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):\n   GithubIssueAction(StrEnum) @unique: CLOSED = \"closed\", MILESTONED = \"milestoned\", OPENED = \"opened\", UNLABELED = \"unlabeled\"\n   GithubStateReason(StrEnum) @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not_planned\"\n\n4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra=\"forbid\": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.\n   ClassVar NUMBER_MIN: int = 1\n   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)\n   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.\n   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/requests -n 2` and `uv run --package devops pytest backend/devops/tests/models/github -n 2` pass, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` report nothing on the changed files. `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused.\n\n1. erp_devops.models.requests.request_status.RequestStatus(BaseModel)  [existing, changed]\n   ClassVars: RELEASE_PATTERN (unchanged), REQUEST_MIN: int = 1, REASON_LENGTH_MAX: int = 500\n   Fields: request: int; status: RequestState (erp_devops.models.requests.enums, unchanged: RECEIVED, STUDIED, PLANNED, SHIPPED, DECLINED); release: Optional[str] = None; reason: Optional[str] = None (new: why a declined request is not done, stripped, 1..REASON_LENGTH_MAX characters)\n   validate_reason raises SERequestStatusInvalidReason for a non-str, an empty string after strip, or more than REASON_LENGTH_MAX characters. None stays None.\n   model_validator(mode=\"after\"), in this order: SHIPPED without release -> SERequestStatusShippedWithoutRelease (existing); PLANNED without release -> SERequestStatusPlannedWithoutRelease; DECLINED without reason -> SERequestStatusDeclinedWithoutReason.\n   erp_devops.models.requests.exceptions (sorted __all__) re-exports, from request_status_exceptions.py, all subclasses of SEInvalidRequestStatusException: the existing SERequestStatusInvalidRelease, SERequestStatusInvalidRequest, SERequestStatusInvalidStatus, SERequestStatusShippedWithoutRelease, and the new SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidReason, SERequestStatusPlannedWithoutRelease.\n\n2. erp_devops.models.requests.request_status_change.RequestStatusChange(BaseModel), frozen=True, extra=\"forbid\": one recorded change of a request's status, with whose request it is.\n   Fields: status: RequestStatus; company: str (stripped, non-empty); reporter: str (stripped, non-empty); title: str (stripped, non-empty; the issue title, already sanitised at intake); changed_at: datetime (timezone-aware, an ISO string accepted, a naive datetime refused); custom: bool = False (declined as a need of one customer, offered the feature factory, BR-F25-10)\n   Validators: validate_status -> SERequestStatusChangeInvalidStatus (neither a RequestStatus nor a mapping); validate_company -> SERequestStatusChangeInvalidCompany; validate_reporter -> SERequestStatusChangeInvalidReporter; validate_title -> SERequestStatusChangeInvalidTitle; validate_changed_at -> SERequestStatusChangeInvalidChangedAt; validate_custom -> SERequestStatusChangeInvalidCustom (not a bool).\n   model_validator(mode=\"after\"): custom True while status.status is not DECLINED -> SERequestStatusChangeCustomNotDeclined.\n   Exceptions live in erp_devops/models/requests/exceptions/request_status_change_exceptions.py. The file opens with SEInvalidRequestStatusChangeException(Exception), and the others subclass it, sorted by name: SERequestStatusChangeCustomNotDeclined, SERequestStatusChangeInvalidChangedAt, SERequestStatusChangeInvalidCompany, SERequestStatusChangeInvalidCustom, SERequestStatusChangeInvalidReporter, SERequestStatusChangeInvalidStatus, SERequestStatusChangeInvalidTitle. They are re-exported by erp_devops.models.requests.exceptions.\n\n3. erp_devops.models.github.enums (existing file; two enums added; the file stays sorted by class name):\n   GithubIssueAction(StrEnum) @unique: CLOSED = \"closed\", MILESTONED = \"milestoned\", OPENED = \"opened\", UNLABELED = \"unlabeled\"\n   GithubStateReason(StrEnum) @unique: COMPLETED = \"completed\", NOT_PLANNED = \"not_planned\"\n\n4. erp_devops.models.github.issues.github_issue_event.GithubIssueEvent(BaseModel), frozen=True, extra=\"forbid\": one GitHub issues event, as the relay of GitHub's issues webhook forwards it.\n   ClassVar NUMBER_MIN: int = 1\n   Fields: action: str (stripped, non-empty; any action is accepted, and an unknown one changes nothing later); number: int (>= NUMBER_MIN, bool refused); title: str (stripped, non-empty); label: Optional[str] = None (the label added or removed); milestone: Optional[str] = None (the milestone title); state_reason: Optional[str] = None; reason: Optional[str] = None (the reason the maintainer gives when declining)\n   For the optional strings, None stays None, and a non-str or an empty string after strip is refused. Otherwise the value is stripped.\n   Exceptions live in erp_devops/models/github/issues/exceptions/github_issue_event_exceptions.py. The file opens with SEInvalidGithubIssueEventException(Exception), then, sorted: SEGithubIssueEventInvalidAction, SEGithubIssueEventInvalidLabel, SEGithubIssueEventInvalidMilestone, SEGithubIssueEventInvalidNumber, SEGithubIssueEventInvalidReason, SEGithubIssueEventInvalidStateReason, SEGithubIssueEventInvalidTitle. They are re-exported by erp_devops.models.github.issues.exceptions beside the existing SEGithubIssueDraft* names.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Configuration: RequestsConfig, DevopsConfig.requests and the requests section of conf/app.yaml",
    "agent": "implementer",
    "depends_on": [
      "K03"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/config/requests/__init__.py",
      "backend/devops/src/erp_devops/models/config/requests/requests_config.py",
      "backend/devops/src/erp_devops/models/config/requests/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/config/requests/exceptions/requests_config_exceptions.py",
      "backend/devops/src/erp_devops/models/devops_configs/devops_config.py",
      "backend/devops/src/erp_devops/models/config/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/devops_configs/exceptions/devops_config_exceptions.py",
      "backend/devops/conf/app.yaml"
    ],
    "brief": "Implement the configuration of the request statuses, notices, votes and status webhook of ticket T1.26 (backend/devops), exactly on the interface below, so that the tests of task K03 pass.\n\nSpecifications applied: BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): the vote threshold is configurable and is 25. The integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md): the \"request status changed\" webhook. E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md).\n\nShape RequestsConfig like erp_devops/models/config/budgets/budgets_config.py. Add DevopsConfig.requests with its validator, like validate_store, and add SEDevopsConfigInvalidRequests to devops_config_exceptions.py and its __init__ re-export. Write the requests section into backend/devops/conf/app.yaml with every default written out (AGENT.md \"Layout\"). Follow AGENT.md: \"Pydantic models\", \"Exceptions\", \"Messages\", \"Naming\" (units in names: webhook_timeout_s).\n\nInterface (the tests and the code meet on it): 1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra=\"forbid\", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.\n   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)\n   Fields and defaults: statuses_path: str = \"data/request_statuses.jsonl\"; notices_path: str = \"data/request_notices.jsonl\"; votes_path: str = \"data/votes.jsonl\"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)\n   Each field has Field(description=...) and a validate_<field> (mode=\"before\"). None becomes the default. Paths are stripped and must not be empty.\n   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.\n2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.\n3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/config -n 2` and `uv run --package devops pytest backend/devops/tests/conf -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "1. erp_devops.models.config.requests.requests_config.RequestsConfig(BaseModel), extra=\"forbid\", validate_default=True: how the request statuses, notices and votes are kept and how the status webhook is sent.\n   ClassVars: VOTE_THRESHOLD_MIN: int = 1; WEBHOOK_TIMEOUT_S_MIN: float = 0.0 (exclusive bound)\n   Fields and defaults: statuses_path: str = \"data/request_statuses.jsonl\"; notices_path: str = \"data/request_notices.jsonl\"; votes_path: str = \"data/votes.jsonl\"; vote_threshold: int = 25 (a declined request with more COUNTED votes than this is studied again; >= VOTE_THRESHOLD_MIN, bool refused); webhook_urls: List[str] = [] (each stripped, starting with http:// or https://); webhook_timeout_s: float = 10.0 (> WEBHOOK_TIMEOUT_S_MIN; int accepted, bool refused)\n   Each field has Field(description=...) and a validate_<field> (mode=\"before\"). None becomes the default. Paths are stripped and must not be empty.\n   Exceptions live in erp_devops/models/config/requests/exceptions/requests_config_exceptions.py: SEInvalidRequestsConfigException(Exception) first, then, sorted: SERequestsConfigInvalidNoticesPath, SERequestsConfigInvalidStatusesPath, SERequestsConfigInvalidVoteThreshold, SERequestsConfigInvalidVotesPath, SERequestsConfigInvalidWebhookTimeoutS, SERequestsConfigInvalidWebhookUrls. They are re-exported by erp_devops.models.config.requests.exceptions.\n2. erp_devops.models.config.devops_config.DevopsConfig gains requests: RequestsConfig = Field(default_factory=RequestsConfig, description=...) with validate_requests: None becomes the default; a mapping or a RequestsConfig is kept; anything else raises SEDevopsConfigInvalidRequests. That class subclasses the base of erp_devops/models/config/exceptions/devops_config_exceptions.py and is re-exported by erp_devops.models.config.exceptions.\n3. backend/devops/conf/app.yaml gains a top-level `requests:` section writing out every default above, so DevopsConfig.model_validate(file) == DevopsConfig() and the file's keys are exactly DevopsConfig.model_fields.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "Models: RequestNotice, Vote, PublicRequest and their enums",
    "agent": "implementer",
    "depends_on": [
      "K02",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/models/notices/__init__.py",
      "backend/devops/src/erp_devops/models/notices/enums.py",
      "backend/devops/src/erp_devops/models/notices/request_notice.py",
      "backend/devops/src/erp_devops/models/notices/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/notices/exceptions/request_notice_exceptions.py",
      "backend/devops/src/erp_devops/models/votes/__init__.py",
      "backend/devops/src/erp_devops/models/votes/enums.py",
      "backend/devops/src/erp_devops/models/votes/vote.py",
      "backend/devops/src/erp_devops/models/votes/public_request.py",
      "backend/devops/src/erp_devops/models/votes/exceptions/__init__.py",
      "backend/devops/src/erp_devops/models/votes/exceptions/vote_exceptions.py",
      "backend/devops/src/erp_devops/models/votes/exceptions/public_request_exceptions.py"
    ],
    "brief": "Implement the notice and vote models of ticket T1.26 in backend/devops (erp_devops.models.notices and erp_devops.models.votes, both new packages), exactly on the interface below, so that the tests of task K02 pass. RequestNotice uses RequestStatus, from task K09.\n\nSpecifications applied: the notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md), BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), BR-F25-01, the AI disclosed (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), E-F25-14 Vote (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md), BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md).\n\nFollow AGENT.md: \"Pydantic models\", \"Exceptions\", \"Data and enums\" (StrEnum @unique, members under Attributes:, enums.py sorted) and \"Messages\". Models never log. Shape the files like erp_devops/models/requests/request_status.py and its exceptions.\n\nInterface (the tests and the code meet on it): Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).\n\n1. erp_devops.models.notices.enums (new, sorted by class name):\n   NoticeChannel(StrEnum) @unique: EMAIL = \"email\", IN_APP = \"in_app\"\n   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = \"feature_factory_offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status_changed\", STUDIED_AGAIN = \"studied_again\"\n\n2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra=\"forbid\": one notice to a customer about a request.\n   ClassVar REQUEST_MIN: int = 1\n   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime\n   model_validator(mode=\"after\"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.\n   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.\n\n3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\"\n\n4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra=\"forbid\": a hosted company's vote on a public request (E-F25-14).\n   ClassVar REQUEST_MIN: int = 1\n   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime\n   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.\n\n5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra=\"forbid\": one declined request as the public list shows it, anonymised (BR-F25-17).\n   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0\n   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)\n   It has no company, reporter or person field, and extra=\"forbid\" refuses them.\n   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.\n   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/models/notices -n 2` and `uv run --package devops pytest backend/devops/tests/models/votes -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean on the new files, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Package erp_devops (backend/devops/src/erp_devops). Pydantic v2 models with extra=\"forbid\". Every field has Field(description=...) and a validate_<field> (mode=\"before\") raising its own exception. None becomes the default. bool is refused where a number is expected. Strings are stripped and an empty one is refused. A datetime must be timezone-aware (an ISO string is accepted, a naive value refused).\n\n1. erp_devops.models.notices.enums (new, sorted by class name):\n   NoticeChannel(StrEnum) @unique: EMAIL = \"email\", IN_APP = \"in_app\"\n   NoticeKind(StrEnum) @unique: FEATURE_FACTORY_OFFER = \"feature_factory_offer\", SHIPPED = \"shipped\", STATUS_CHANGED = \"status_changed\", STUDIED_AGAIN = \"studied_again\"\n\n2. erp_devops.models.notices.request_notice.RequestNotice(BaseModel), frozen=True, extra=\"forbid\": one notice to a customer about a request.\n   ClassVar REQUEST_MIN: int = 1\n   Fields: notice_id: str (stripped, non-empty); request: int (>= REQUEST_MIN, bool refused); company: str (the company told); recipient: Optional[str] = None (the reporter told; None when a voting company is told as a whole); kind: NoticeKind; channel: NoticeChannel; status: RequestStatus (erp_devops.models.requests.request_status.RequestStatus: where the request now stands, in plain words); ai_disclosed: bool = True (the notice says it comes from SimpleERP's AI agents, BR-F25-01); feature_factory_link: Optional[str] = None (the link to F19, None until F19 exists); raised_at: datetime\n   model_validator(mode=\"after\"): ai_disclosed False -> SERequestNoticeNotDisclosed; status.request != request -> SERequestNoticeRequestMismatch.\n   Exceptions live in erp_devops/models/notices/exceptions/request_notice_exceptions.py. The file opens with SEInvalidRequestNoticeException(Exception), then, sorted: SERequestNoticeInvalidAiDisclosed, SERequestNoticeInvalidChannel, SERequestNoticeInvalidCompany, SERequestNoticeInvalidFeatureFactoryLink, SERequestNoticeInvalidKind, SERequestNoticeInvalidNoticeId, SERequestNoticeInvalidRaisedAt, SERequestNoticeInvalidRecipient, SERequestNoticeInvalidRequest, SERequestNoticeInvalidStatus, SERequestNoticeNotDisclosed, SERequestNoticeRequestMismatch. They are re-exported by erp_devops.models.notices.exceptions.\n\n3. erp_devops.models.votes.enums: VoteState(StrEnum) @unique: COUNTED = \"counted\", WITHDRAWN = \"withdrawn\"\n\n4. erp_devops.models.votes.vote.Vote(BaseModel), frozen=True, extra=\"forbid\": a hosted company's vote on a public request (E-F25-14).\n   ClassVar REQUEST_MIN: int = 1\n   Fields: request: int (>= REQUEST_MIN, bool refused); company: str (stripped, non-empty, never shown publicly); state: VoteState = VoteState.COUNTED; cast_at: datetime\n   Exceptions live in erp_devops/models/votes/exceptions/vote_exceptions.py: SEInvalidVoteException(Exception) first, then SEVoteInvalidCastAt, SEVoteInvalidCompany, SEVoteInvalidRequest, SEVoteInvalidState.\n\n5. erp_devops.models.votes.public_request.PublicRequest(BaseModel), frozen=True, extra=\"forbid\": one declined request as the public list shows it, anonymised (BR-F25-17).\n   ClassVars REQUEST_MIN: int = 1, VOTES_MIN: int = 0\n   Fields: request: int; title: str (stripped, non-empty); reason: str (stripped, non-empty); votes: int (>= VOTES_MIN, bool refused); custom: bool = False (the request was offered the feature factory)\n   It has no company, reporter or person field, and extra=\"forbid\" refuses them.\n   Exceptions live in erp_devops/models/votes/exceptions/public_request_exceptions.py: SEInvalidPublicRequestException(Exception) first, then SEPublicRequestInvalidCustom, SEPublicRequestInvalidReason, SEPublicRequestInvalidRequest, SEPublicRequestInvalidTitle, SEPublicRequestInvalidVotes.\n   erp_devops.models.votes.exceptions re-exports both files' classes through a sorted __all__.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Storage: RequestStatusRepository",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request_status/__init__.py",
      "backend/devops/src/erp_devops/storage/request_status/request_status_repository.py",
      "backend/devops/src/erp_devops/storage/request_status/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/request_status/exceptions/request_status_storage_errors.py"
    ],
    "brief": "Implement RequestStatusRepository, the append-only store of the request status changes (E-F25-09: every change kept, docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md). This is ticket T1.26 in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/request_status/ (task K04) pass.\n\nCopy the shape of erp_devops/storage/budgets/budget_notice_repository.py and its storage errors: JsonLinesRepository, _parse with the RecordUnreadable error, asyncio.to_thread, unsupported operations through the base's helper, and never logging a line's content (the changes hold the company and the reporter). Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\", \"Exceptions\" (family SE<Domain>Error in <domain>_errors.py, the cause kept), docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): All three repositories of this ticket subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\n\nerp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])\n   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.\n   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.\n   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.\n   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].\n   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.\n   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).\nModels: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom); erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request_status -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "All three repositories of this ticket subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread, like BudgetNoticeRepository. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\n\nerp_devops.storage.request_status.request_status_repository.RequestStatusRepository(JsonLinesRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, Tuple[int, int]])\n   async create(self, payload: RequestStatusChange) -> RequestStatusChange: appends one line and returns payload.\n   async read(self, key: int) -> Optional[RequestStatusChange]: the last change appended for request number key, or None.\n   async update(self, key: int, change: NoPayload) -> RequestStatusChange: raises SEOperationNotSupportedError.\n   async delete(self, key: int) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: Tuple[int, int]) -> List[RequestStatusChange]: query is (offset, limit). Gives the last change of every request, newest changed_at first (ties: the later appended first), sliced [offset:offset+limit].\n   async history(self, request: int) -> List[RequestStatusChange]: every change of one request, in appended order.\n   Errors in erp_devops.storage.request_status.exceptions (file request_status_storage_errors.py): SERequestStatusStorageError(Exception), SERequestStatusRecordUnreadableError(SERequestStatusStorageError).\nModels: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus, company, reporter, title, changed_at, custom); erp_devops.models.base.no_payload.NoPayload.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Storage: StatusWebhookRepository sends the request status changed webhook",
    "agent": "implementer",
    "depends_on": [
      "K05",
      "K09"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/webhooks/__init__.py",
      "backend/devops/src/erp_devops/storage/webhooks/status_webhook_repository.py",
      "backend/devops/src/erp_devops/storage/webhooks/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/webhooks/exceptions/webhook_errors.py"
    ],
    "brief": "Implement the sender of the \"request status changed\" webhook of the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md), for ticket T1.26 acceptance 10, in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/webhooks/ (task K05) pass. Data: E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md).\n\nUse httpx.AsyncClient, as erp_devops/storage/user_ticket/user_ticket_repository.py does: httpx is already a dependency of the devops package. Do not touch pyproject.toml or uv.lock.\n- **The body never holds the company, the reporter or the title**: a subscriber learns the request number and its status only.\n- Try every URL. Log each failure at WARNING with the URL index and the error type name. Then log at ERROR and raise SEWebhookDeliveryError once, from the last error.\n- Never log the body.\nLayout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\", \"Exceptions\", \"Messages\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])\n  EVENT: ClassVar[str] = \"request.status_changed\"\n  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None\n  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {\"event\": EVENT, \"request\": payload.status.request, \"status\": payload.status.status value, \"release\": Optional[str], \"reason\": Optional[str], \"custom\": bool, \"changed_at\": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.\n  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.\n  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/webhooks -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.storage.webhooks.status_webhook_repository.StatusWebhookRepository(erp_devops.entities.base_repository.BaseRepository[RequestStatusChange, int, RequestStatusChange, NoPayload, NoPayload])\n  EVENT: ClassVar[str] = \"request.status_changed\"\n  def __init__(self, urls: List[str], timeout_s: float, logger: Optional[Logger] = None) -> None\n  async def create(self, payload: RequestStatusChange) -> RequestStatusChange: POSTs, with httpx.AsyncClient and timeout timeout_s, the JSON body {\"event\": EVENT, \"request\": payload.status.request, \"status\": payload.status.status value, \"release\": Optional[str], \"reason\": Optional[str], \"custom\": bool, \"changed_at\": ISO 8601 string} to every URL, in order. The body never holds company, reporter or title. With no URL nothing is sent and payload is returned. Every URL is tried. When any URL answers outside 2xx or does not answer, SEWebhookDeliveryError is raised after the last URL (logged at ERROR, without the body). Otherwise payload is returned.\n  async def read(self, key: int) -> Optional[RequestStatusChange]; async def update(self, key: int, change: NoPayload) -> RequestStatusChange; async def delete(self, key: int) -> None; async def list(self, query: NoPayload) -> List[RequestStatusChange]: all raise erp_devops.models.exceptions.SEOperationNotSupportedError.\n  Errors in erp_devops.storage.webhooks.exceptions (file webhook_errors.py): SEWebhookError(Exception), SEWebhookDeliveryError(SEWebhookError).\nModels used: erp_devops.models.requests.request_status_change.RequestStatusChange (status: RequestStatus(request, status, release, reason), company, reporter, title, changed_at, custom), erp_devops.models.base.no_payload.NoPayload.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Storage: RequestNoticeRepository and VoteRepository",
    "agent": "implementer",
    "depends_on": [
      "K04",
      "K10"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/notices/__init__.py",
      "backend/devops/src/erp_devops/storage/notices/request_notice_repository.py",
      "backend/devops/src/erp_devops/storage/notices/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/notices/exceptions/request_notice_storage_errors.py",
      "backend/devops/src/erp_devops/storage/votes/__init__.py",
      "backend/devops/src/erp_devops/storage/votes/vote_repository.py",
      "backend/devops/src/erp_devops/storage/votes/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/votes/exceptions/vote_storage_errors.py"
    ],
    "brief": "Implement RequestNoticeRepository and VoteRepository, the append-only stores of the notices to the customers and of the votes (E-F25-14, one line per change, docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md). This is ticket T1.26 in backend/devops, on the interface below. Make the tests of backend/devops/tests/storage/notices/ and backend/devops/tests/storage/votes/ (task K04) pass. The notifications page: docs/specs/02-functional/f25-devops-agents/notifications.md.\n\nCopy the shape of erp_devops/storage/budgets/budget_notice_repository.py: JsonLinesRepository, _parse with the RecordUnreadable error, asyncio.to_thread, and unsupported operations through the base's helper. Never log a line's content, a company or a reporter; log counts and request numbers only. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\" (ERROR just before raising), \"Exceptions\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): Both subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\n\n1. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])\n   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.\n   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.\n   async update / delete: raise SEOperationNotSupportedError.\n   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.\n   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).\n\n2. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])\n   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).\n   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.\n   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.\n   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.\n   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).\nModels: erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/notices -n 2` and `uv run --package devops pytest backend/devops/tests/storage/votes -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "Both subclass the existing erp_devops.storage.json_lines.json_lines_repository.JsonLinesRepository[RecordT, KeyT, CreateT, ChangeT, QueryT]: constructor (path: Path, logger: Optional[Logger] = None), and the blocking helpers _append(line) and _read_lines() called through asyncio.to_thread. An unsupported update or delete raises erp_devops.models.exceptions.SEOperationNotSupportedError. A stored line that does not validate raises the repository's *RecordUnreadableError. A missing file reads as no record. A line's content is never logged.\n\n1. erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository(JsonLinesRepository[RequestNotice, str, RequestNotice, NoPayload, Tuple[str, int, int]])\n   async create(self, payload: RequestNotice) -> RequestNotice: appends one line.\n   async read(self, key: str) -> Optional[RequestNotice]: the notice whose notice_id is key.\n   async update / delete: raise SEOperationNotSupportedError.\n   async list(self, query: Tuple[str, int, int]) -> List[RequestNotice]: query is (company, offset, limit). Gives the notices of that company only, every channel, newest raised_at first, sliced.\n   Errors in erp_devops.storage.notices.exceptions (file request_notice_storage_errors.py): SERequestNoticeStorageError(Exception), SERequestNoticeRecordUnreadableError(SERequestNoticeStorageError).\n\n2. erp_devops.storage.votes.vote_repository.VoteRepository(JsonLinesRepository[Vote, Tuple[int, str], Vote, Vote, int])\n   async create(self, payload: Vote) -> Vote: appends one line, with no duplicate check (the service decides).\n   async read(self, key: Tuple[int, str]) -> Optional[Vote]: the last line of (request, company), or None.\n   async update(self, key: Tuple[int, str], change: Vote) -> Vote: appends change as the new state of that pair (a withdrawal). Raises SEVoteStorageMismatchError when (change.request, change.company) != key.\n   async delete(self, key: Tuple[int, str]) -> None: raises SEOperationNotSupportedError.\n   async list(self, query: int) -> List[Vote]: the last vote of each company on request number query, any state, in the order the companies first voted.\n   Errors in erp_devops.storage.votes.exceptions (file vote_storage_errors.py): SEVoteStorageError(Exception), SEVoteRecordUnreadableError(SEVoteStorageError), SEVoteStorageMismatchError(SEVoteStorageError).\nModels: erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.votes.vote.Vote (request, company, state: VoteState, cast_at), erp_devops.models.base.no_payload.NoPayload.",
    "wave": 4
  },
  {
    "id": "K15",
    "title": "Service: RequestNoticeService tells the reporter and the voters, in the app and by email",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K13"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/notices/__init__.py",
      "backend/devops/src/erp_devops/service/notices/request_notice_service.py",
      "backend/devops/src/erp_devops/service/notices/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/notices/exceptions/request_notice_errors.py"
    ],
    "brief": "Implement RequestNoticeService (ticket T1.26, backend/devops) on the interface below, so that backend/devops/tests/service/notices/test_request_notice_service.py (task K06) passes.\n\nSpecifications:\n- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md): the reporter is told at each change, by in-app and email.\n- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md): plain words.\n- BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md): the AI disclosed, so every notice has ai_disclosed=True.\n- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md): voters told too.\n- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): voters told when studied again or shipped.\nThe EMAIL notices are stored for the platform's mail relay to deliver. No SMTP is sent from this service (an assumption of the plan). Never log a company, a reporter or a notice's content: log counts, kinds and request numbers. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\", \"Exceptions\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): erp_devops.service.notices.request_notice_service.RequestNoticeService\n   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200\n   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None\n   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).\n   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.\n   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset < 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].\n   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).\nUsed: erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository (create, list((company, offset, limit))), erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.notices.enums.NoticeChannel and NoticeKind, erp_devops.models.requests.request_status_change.RequestStatusChange.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/notices -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.service.notices.request_notice_service.RequestNoticeService\n   LIMIT_MIN: ClassVar[int] = 1; LIMIT_MAX: ClassVar[int] = 200\n   def __init__(self, notices: RequestNoticeRepository, logger: Optional[Logger] = None) -> None\n   async def notify_reporter(self, change: RequestStatusChange, kind: NoticeKind) -> List[RequestNotice]: stores and returns two notices, channel IN_APP then EMAIL, each with company=change.company, recipient=change.reporter, request=change.status.request, status=change.status, kind=kind, ai_disclosed=True, feature_factory_link=None, raised_at=now (UTC) and its own notice_id (uuid4 hex).\n   async def notify_voters(self, change: RequestStatusChange, companies: List[str], kind: NoticeKind) -> List[RequestNotice]: for each distinct company, in order, skipping change.company (already told as the reporter's), stores an IN_APP and an EMAIL notice with recipient None. Returns them, or [] when no company is left.\n   async def list(self, company: str, offset: int, limit: int) -> List[RequestNotice]: the IN_APP notices of that company only, newest first. Raises SERequestNoticeInvalidPageError when offset < 0 or limit is outside [LIMIT_MIN, LIMIT_MAX].\n   Errors in erp_devops.service.notices.exceptions (file request_notice_errors.py): SERequestNoticeError(Exception), SERequestNoticeInvalidPageError(SERequestNoticeError).\nUsed: erp_devops.storage.notices.request_notice_repository.RequestNoticeRepository (create, list((company, offset, limit))), erp_devops.models.notices.request_notice.RequestNotice, erp_devops.models.notices.enums.NoticeChannel and NoticeKind, erp_devops.models.requests.request_status_change.RequestStatusChange.",
    "wave": 5
  },
  {
    "id": "K16",
    "title": "Service: RequestStatusService computes the status from GitHub events, tells the customer and sends the webhook",
    "agent": "implementer",
    "depends_on": [
      "K06",
      "K12",
      "K13",
      "K14",
      "K15"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request_status/__init__.py",
      "backend/devops/src/erp_devops/service/request_status/request_status_service.py",
      "backend/devops/src/erp_devops/service/request_status/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/request_status/exceptions/request_status_errors.py"
    ],
    "brief": "Implement RequestStatusService (ticket T1.26, backend/devops) on the interface below, so that the tests of backend/devops/tests/service/request_status/request_status_service/ (task K06) pass. They cover acceptance criteria 1 to 5, 9 and 10 of docs/tickets/T1.26/TICKET.md.\n\nSpecifications:\n- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md).\n- UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): own company only, so another company's request answers the same error as an unknown one.\n- UC-F25-15 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md).\n- UC-F25-16 and BR-F25-10 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md, docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md): declined with custom=True, offered without an F19 link until F19 exists.\n- BR-F25-09 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md).\n- The notifications page (docs/specs/02-functional/f25-devops-agents/notifications.md) and the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).\n- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md), D432 (docs/specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md).\nUse match/case on GithubIssueAction and GithubStateReason (AGENT.md \"Data and enums\"). **A security request (submission.security) is never matched** (BR-F25-12). Never log a company, a reporter, a title or a reason: log request numbers, statuses and counts. A webhook failure is a WARNING and does not undo the change. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\", \"Exceptions\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): erp_devops.service.request_status.request_status_service.RequestStatusService\n   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)\n   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None\n   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)\n   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:\n     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):\n        - \"opened\" -> RECEIVED;\n        - \"unlabeled\" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value (\"needs-maintainer-approval\") -> STUDIED;\n        - \"milestoned\" with a milestone -> PLANNED, release = milestone;\n        - \"closed\" with state_reason \"completed\" and a milestone -> SHIPPED, release = milestone;\n        - \"closed\" with state_reason \"not_planned\" -> DECLINED, reason = event.reason.\n        Any other event returns None, and nothing is stored or sent.\n     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.\n     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.\n     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.\n     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.\n   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.\n   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.\n   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).\n   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.\n   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.\n   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).\n\nUsed from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestNoticeService (notify_reporter, notify_voters), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, Vote and VoteState as pinned in their tasks.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request_status/request_status_service -n 2` passes, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "erp_devops.service.request_status.request_status_service.RequestStatusService\n   LIMIT: ClassVar[int] = 1_000_000 (the most changes read at once)\n   def __init__(self, statuses: RequestStatusRepository, requests: RequestRepository, notices: RequestNoticeService, votes: VoteRepository, webhooks: StatusWebhookRepository, logger: Optional[Logger] = None) -> None\n   (RequestRepository is the existing erp_devops.storage.request.request_repository.RequestRepository(records_dir: Path, logger=None). Its list(IntakeRecordQuery(recently_changed_first=False)) gives every IntakeRecord: submission.request.company, submission.request.reporter, submission.security, ticket_number, feature_number.)\n   async def record_event(self, event: GithubIssueEvent) -> Optional[RequestStatusChange]:\n     a. The status, matched through GithubIssueAction and GithubStateReason (erp_devops.models.github.enums):\n        - \"opened\" -> RECEIVED;\n        - \"unlabeled\" with label == UserLabel.NEEDS_MAINTAINER_APPROVAL.value (\"needs-maintainer-approval\") -> STUDIED;\n        - \"milestoned\" with a milestone -> PLANNED, release = milestone;\n        - \"closed\" with state_reason \"completed\" and a milestone -> SHIPPED, release = milestone;\n        - \"closed\" with state_reason \"not_planned\" -> DECLINED, reason = event.reason.\n        Any other event returns None, and nothing is stored or sent.\n     b. The request: the IntakeRecord whose ticket_number or feature_number equals event.number and whose submission.security is False. With none, it returns None, stores nothing, and logs at INFO.\n     c. The same status, release and reason as the request's last change returns None, so no second notice is sent.\n     d. Otherwise it stores RequestStatusChange(status=RequestStatus(request=event.number, status, release, reason), company=record.submission.request.company, reporter=record.submission.request.reporter, title=event.title, changed_at=now UTC, custom=False). It notifies the reporter with NoticeKind.SHIPPED when shipped, else NoticeKind.STATUS_CHANGED. When shipped, it also calls notify_voters with the companies of the request's COUNTED votes and NoticeKind.SHIPPED. Then it calls webhooks.create(change), catching SEWebhookDeliveryError and logging it at WARNING: the change stays. It returns the change.\n     It raises the model exceptions of RequestStatus (SERequestStatusDeclinedWithoutReason, SERequestStatusInvalidRelease, SERequestStatusInvalidReason) when the milestone is no release or a decline has no reason, and nothing is stored then.\n   async def study_again(self, request: int) -> RequestStatusChange: from the request's last change, records STUDIED (release and reason None, custom False, same company, reporter and title, changed_at now). It notifies the reporter, and the COUNTED voters, with NoticeKind.STUDIED_AGAIN, then sends the webhook as above. Raises SERequestStatusUnknownRequestError when the request has no change.\n   async def offer_feature_factory(self, request: int, reason: str) -> RequestStatusChange: from the last change, records DECLINED with that reason and custom=True. It notifies the reporter with NoticeKind.FEATURE_FACTORY_OFFER, then sends the webhook. Raises SERequestStatusUnknownRequestError when the request has no change, and SERequestStatusInvalidReason for an empty reason.\n   async def read(self, company: str, request: int) -> RequestStatusChange: the last change of the request when it belongs to company. Raises SERequestStatusUnknownRequestError when there is none or it belongs to another company (the same error, so another company's request is never revealed).\n   async def list_of_company(self, company: str) -> List[RequestStatusChange]: the last change of each request of that company only, newest first.\n   async def declined(self) -> List[RequestStatusChange]: the last change of every request whose status is DECLINED, newest first.\n   Errors in erp_devops.service.request_status.exceptions (file request_status_errors.py): SERequestStatusError(Exception), SERequestStatusUnknownRequestError(SERequestStatusError).\n\nUsed from earlier tasks: RequestStatusRepository, RequestNoticeRepository and VoteRepository (erp_devops.storage.request_status|notices|votes...), StatusWebhookRepository(urls, timeout_s) and SEWebhookDeliveryError (erp_devops.storage.webhooks...), RequestNoticeService (notify_reporter, notify_voters), RequestStatus, RequestStatusChange, GithubIssueEvent, NoticeKind, Vote and VoteState as pinned in their tasks.",
    "wave": 6
  },
  {
    "id": "K17",
    "title": "Service: VoteService (public anonymised list, one vote per company, studied again past the threshold) and the RequestStatusServices assembler",
    "agent": "implementer",
    "depends_on": [
      "K07",
      "K16",
      "K11"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/votes/__init__.py",
      "backend/devops/src/erp_devops/service/votes/vote_service.py",
      "backend/devops/src/erp_devops/service/votes/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/votes/exceptions/vote_errors.py",
      "backend/devops/src/erp_devops/service/request_status/request_status_services.py"
    ],
    "brief": "Implement VoteService and the assembler RequestStatusServices (ticket T1.26, backend/devops) on the interface below, so that the tests of backend/devops/tests/service/votes/vote_service/ and backend/devops/tests/service/request_status/test_request_status_services.py (task K07) pass. They cover acceptance criteria 6, 7 and 8 of docs/tickets/T1.26/TICKET.md.\n\nSpecifications:\n- BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md): public, never a company or person name, studied again when it passes the threshold.\n- UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): one vote per company, a second one refused, withdraw.\n- E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md) and D482 (docs/specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md).\nAnonymise as erp_devops.service.request.request_service.RequestService._replace does: known values first, longest first, any case, then the SanitiserCatalog patterns, each replaced by catalog.replacement. Do not change request_service.py. Shape RequestStatusServices like erp_devops/service/budgets/budget_services.py: it builds the repositories, so that api never imports storage. Never log a company or a title. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Logging\", \"Exceptions\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): 1. erp_devops.service.votes.vote_service.VoteService\n   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None\n   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)\n   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.\n   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.\n   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.\n   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).\n\n2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).\n   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None\n   Attributes:\n   - statuses: RequestStatusRepository(Path(requests.statuses_path))\n   - notices: RequestNoticeRepository(Path(requests.notices_path))\n   - votes: VoteRepository(Path(requests.votes_path))\n   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)\n   - intake_records: RequestRepository(intake.records_dir)\n   - notice_service: RequestNoticeService(notices)\n   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)\n   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)\n   - logger\n   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)\n\nUsed from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/votes/vote_service -n 2` and `uv run --package devops pytest backend/devops/tests/service/request_status -n 2` pass, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "1. erp_devops.service.votes.vote_service.VoteService\n   def __init__(self, votes: VoteRepository, statuses: RequestStatusService, sanitiser: SanitiserCatalog, threshold: int, logger: Optional[Logger] = None) -> None\n   (SanitiserCatalog is the existing erp_devops.models.sanitising.sanitiser_catalog.SanitiserCatalog, with .patterns: List[str] and .replacement: str, loaded by SanitiserCatalog.load(path).)\n   async def public_requests(self) -> List[PublicRequest]: one PublicRequest per change of statuses.declined(), newest first. In title and reason, the change's company and reporter (any case, longest first), then every sanitiser pattern, are replaced by sanitiser.replacement. votes is the number of the request's COUNTED votes, and custom is change.custom. No company or person name is ever in the result.\n   async def cast(self, request: int, company: str) -> Vote: stores and returns Vote(request, company, state=COUNTED, cast_at=now UTC). Raises SEVoteRequestNotPublicError when the request's last change is not DECLINED (or there is none), and SEVoteDuplicateError when the company's last vote on it is COUNTED. After storing, when the request's COUNTED votes are more than threshold, it calls statuses.study_again(request). The request then leaves the public list, so this happens once.\n   async def withdraw(self, request: int, company: str) -> Vote: stores the company's vote as WITHDRAWN through votes.update((request, company), ...) and returns it. Raises SEVoteNotFoundError when the company has no COUNTED vote on it.\n   Errors in erp_devops.service.votes.exceptions (file vote_errors.py): SEVoteError(Exception), SEVoteDuplicateError(SEVoteError), SEVoteNotFoundError(SEVoteError), SEVoteRequestNotPublicError(SEVoteError).\n\n2. erp_devops.service.request_status.request_status_services.RequestStatusServices: assembles the repositories and services of the request statuses, so that api never imports storage (like erp_devops.service.budgets.budget_services.BudgetServices).\n   def __init__(self, intake: IntakeConfig, requests: RequestsConfig, logger: Optional[Logger] = None) -> None\n   Attributes:\n   - statuses: RequestStatusRepository(Path(requests.statuses_path))\n   - notices: RequestNoticeRepository(Path(requests.notices_path))\n   - votes: VoteRepository(Path(requests.votes_path))\n   - webhooks: StatusWebhookRepository(requests.webhook_urls, requests.webhook_timeout_s)\n   - intake_records: RequestRepository(intake.records_dir)\n   - notice_service: RequestNoticeService(notices)\n   - status_service: RequestStatusService(statuses, intake_records, notice_service, votes, webhooks)\n   - vote_service: VoteService(votes, status_service, SanitiserCatalog.load(intake.sanitiser_catalog_path), requests.vote_threshold)\n   - logger\n   (IntakeConfig: existing erp_devops.models.config.intake.intake_config.IntakeConfig. RequestsConfig: erp_devops.models.config.requests.requests_config.RequestsConfig with statuses_path, notices_path, votes_path, vote_threshold, webhook_urls, webhook_timeout_s.)\n\nUsed from earlier tasks: RequestStatusService (record_event, study_again, offer_feature_factory, read, list_of_company, declined), RequestNoticeService, the three repositories, StatusWebhookRepository, PublicRequest, Vote, VoteState and NoticeKind, as pinned in their tasks.",
    "wave": 7
  },
  {
    "id": "K18",
    "title": "API: the request status and public requests routers, roles, problems and wiring",
    "agent": "implementer",
    "depends_on": [
      "K08",
      "K17"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/role_guard.py",
      "backend/devops/src/erp_devops/api/v1/request_status/__init__.py",
      "backend/devops/src/erp_devops/api/v1/request_status/request_status_router.py",
      "backend/devops/src/erp_devops/api/v1/votes/__init__.py",
      "backend/devops/src/erp_devops/api/v1/votes/public_requests_router.py",
      "backend/devops/src/erp_devops/api/exception_handlers/operation_problem_handler.py",
      "backend/devops/src/erp_devops/api/app_factory.py",
      "backend/devops/tests/api/openapi_before.json"
    ],
    "brief": "Implement the HTTP API of ticket T1.26 in backend/devops on the interface below, so that the tests of backend/devops/tests/api/v1/request_status/ and backend/devops/tests/api/v1/votes/ (task K08) pass and the existing api tests keep passing. Requests and their status are reached through the API within roles, per the integrations page (docs/specs/02-functional/f25-devops-agents/integrations.md).\n\nSpecifications: UC-F25-14 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md): owner and administrator, own company. UC-F25-16 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md): the maintainer offers. UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md): owners and administrators of hosted companies. BR-F25-17 (docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md).\n\nWrite the routers as classes, like erp_devops/api/v1/budgets/budgets_router.py, so that api/dependencies.py is not touched. The api/ folder is at 4 of 5 Python files: add no file to it. Rules:\n- Routers hold no business rules.\n- A route never answers a company or a reporter, except the caller's own notices.\n- The company comes from RoleGuard.COMPANY_HEADER.\nWire RequestStatusServices in AppFactory.build with the intake copy whose sanitiser path is already located. Add the two tags. Extend OperationProblemHandler.ANSWERS and INVALID_REQUESTS. Regenerate backend/devops/tests/api/openapi_before.json from AppFactory(DevopsConfig()).build().openapi(), written with json.dumps(..., indent=2, sort_keys=True) as test_openapi.py checks. Do not edit test_openapi.py. Layout: D438 (docs/specs/06-decisions/technical/d438-repository-layout.md). Follow AGENT.md: \"Layout\" (api imports service, never storage), \"Logging\", docstrings, and async after sync in each banner section.\n\nInterface (the tests and the code meet on it): 1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\" and COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\" (the header naming the caller's company). HEADER stays \"X-SimpleERP-Role\". MAINTAINER = \"maintainer\" and OWNER = \"owner\" are unchanged.\n\n2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter\n   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)\n   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None\n   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail \"SECompanyMissing\", when it is missing or empty.\n   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {\"request\": int, \"status\": str, \"release\": Optional[str], \"reason\": Optional[str], \"title\": str, \"custom\": bool, \"changed_at\": ISO str}. It never holds company or reporter.\n   @property router -> APIRouter, tags [\"Request status\"]:\n     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {\"changed\": bool, \"item\": item or null}\n     GET /v1/request-statuses (READERS, company header) -> 200 {\"items\": [item, ...]}, for the caller's company only, newest first\n     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's\n     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {\"items\": [RequestNotice.model_dump(mode=\"json\"), ...], \"offset\": int, \"limit\": int}, the caller's company's IN_APP notices; 422 for a bad page\n     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {\"reason\": str} -> 200 item (custom true, status declined); 404 when the request has no status\n\n3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter\n   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None\n   @property router -> APIRouter, tags [\"Public requests\"]:\n     GET /v1/public-requests (VOTERS) -> 200 {\"items\": [PublicRequest.model_dump(mode=\"json\"), ...]}\n     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {\"request\": int, \"state\": \"counted\", \"cast_at\": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public\n     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {\"request\": int, \"state\": \"withdrawn\", \"cast_at\": ISO str}; 404 when the company has no counted vote\n\n4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.\n\n5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {\"name\": \"Request status\", ...} and {\"name\": \"Public requests\", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/api -n 2` passes, including tests/api/test_openapi.py, test_app_factory.py and the new request_status and votes folders. `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` are clean, and `uv run pytest tests/conventions -n 2` passes.",
    "interface": "1. erp_devops.api.role_guard.RoleGuard (existing) gains ADMINISTRATOR: ClassVar[str] = \"administrator\" and COMPANY_HEADER: ClassVar[str] = \"X-SimpleERP-Company\" (the header naming the caller's company). HEADER stays \"X-SimpleERP-Role\". MAINTAINER = \"maintainer\" and OWNER = \"owner\" are unchanged.\n\n2. erp_devops.api.v1.request_status.request_status_router.RequestStatusRouter\n   READERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR); WRITERS: ClassVar[Tuple[str, ...]] = (RoleGuard.MAINTAINER,)\n   def __init__(self, statuses: RequestStatusService, notices: RequestNoticeService, logger: Optional[Logger] = None) -> None\n   def company_of(self, request: Request) -> str: the stripped X-SimpleERP-Company header. Raises HTTPException 403, detail \"SECompanyMissing\", when it is missing or empty.\n   def item_of(self, change: RequestStatusChange) -> Dict[str, JsonValue]: {\"request\": int, \"status\": str, \"release\": Optional[str], \"reason\": Optional[str], \"title\": str, \"custom\": bool, \"changed_at\": ISO str}. It never holds company or reporter.\n   @property router -> APIRouter, tags [\"Request status\"]:\n     POST /v1/github/issue-events (WRITERS), body GithubIssueEvent -> 200 {\"changed\": bool, \"item\": item or null}\n     GET /v1/request-statuses (READERS, company header) -> 200 {\"items\": [item, ...]}, for the caller's company only, newest first\n     GET /v1/request-statuses/{request_id} (READERS, company header; request_id int >= 1) -> 200 item; 404 problem+json when unknown or another company's\n     GET /v1/request-notices?offset=0&limit=50 (READERS, company header) -> 200 {\"items\": [RequestNotice.model_dump(mode=\"json\"), ...], \"offset\": int, \"limit\": int}, the caller's company's IN_APP notices; 422 for a bad page\n     POST /v1/requests/{request_id}/feature-factory-offer (WRITERS), body {\"reason\": str} -> 200 item (custom true, status declined); 404 when the request has no status\n\n3. erp_devops.api.v1.votes.public_requests_router.PublicRequestsRouter\n   VOTERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)\n   def __init__(self, votes: VoteService, logger: Optional[Logger] = None) -> None\n   @property router -> APIRouter, tags [\"Public requests\"]:\n     GET /v1/public-requests (VOTERS) -> 200 {\"items\": [PublicRequest.model_dump(mode=\"json\"), ...]}\n     POST /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 201 {\"request\": int, \"state\": \"counted\", \"cast_at\": ISO str}, never the company; 409 for a second vote of the company; 404 when the request is not public\n     DELETE /v1/public-requests/{request_id}/votes (VOTERS, company header) -> 200 {\"request\": int, \"state\": \"withdrawn\", \"cast_at\": ISO str}; 404 when the company has no counted vote\n\n4. erp_devops.api.exception_handlers.operation_problem_handler.OperationProblemHandler: ANSWERS adds (ProblemHandler.REQUEST_CODE, status) for SEVoteDuplicateError 409, SEVoteNotFoundError 404, SEVoteRequestNotPublicError 404, SERequestStatusUnknownRequestError 404 and SERequestNoticeInvalidPageError 422. INVALID_REQUESTS adds SEInvalidGithubIssueEventException and SEInvalidRequestStatusException, answered 422 problem+json.\n\n5. erp_devops.api.app_factory.AppFactory.build() builds erp_devops.service.request_status.request_status_services.RequestStatusServices(intake, self.config.requests, self.logger), using the intake copy with the located catalogue paths. It includes RequestStatusRouter(services.status_service, services.notice_service, logger).router and PublicRequestsRouter(services.vote_service, logger).router. TAGS gains {\"name\": \"Request status\", ...} and {\"name\": \"Public requests\", ...}. DevopsConfig.requests is the RequestsConfig pinned in the configuration task (statuses_path, notices_path, votes_path, vote_threshold = 25, webhook_urls, webhook_timeout_s).",
    "wave": 8
  },
  {
    "id": "K19",
    "title": "README: backend/devops explains request status, notices, votes and the webhook",
    "agent": "doc-writer",
    "depends_on": [
      "K18"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/devops/.graphify/graph.svg"
    ],
    "brief": "Update backend/devops/README.md for ticket T1.26, in the shape of the root README.md (the readme skill in .claude/skills/readme/, TKT-29).\n\nSpecifications to explain, with their IDs:\n- E-F25-09 (docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)\n- E-F25-14 (docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)\n- UC-F25-14, UC-F25-15, UC-F25-16, UC-F25-24 (docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/)\n- BR-F25-09, BR-F25-10, BR-F25-17, BR-F25-01 (docs/specs/02-functional/f25-devops-agents/business-rules/)\n- the notifications and integrations pages (docs/specs/02-functional/f25-devops-agents/notifications.md, integrations.md)\n- FL-F25-05 (docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)\n- D432 and D482 (docs/specs/06-decisions/f25-devops-agents/)\n\nWhat to do:\n- In 💼 Business logic, add how the customer is told in plain words, the feature-factory offer, and the anonymised public votes with their threshold.\n- In ⚙️ How it works, add the step-by-step mechanism, each step linked to its file: GithubIssueEvent -> RequestStatusService.record_event -> RequestStatusRepository -> RequestNoticeService (in-app and email) -> StatusWebhookRepository, and VoteService -> study_again. Extend the Mermaid diagram.\n- In 📁 Structure, add the new folders: models/notices, models/votes, models/config/requests, storage/request_status|notices|votes|webhooks, service/notices|request_status|votes, api/v1/request_status|votes.\n- In Configuration, add the requests section of conf/app.yaml.\n- In Usage, add the new routes and their roles.\nRedraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops`. Do not edit backend/README.md, a container README that `ticket_tree.py integrate` redraws. Do not change docs/specs/. British English, no em dashes.",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` prints nothing.",
    "interface": "",
    "wave": 9
  }
]
```

</details>
