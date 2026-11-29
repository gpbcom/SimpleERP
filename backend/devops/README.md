<p align="center">
  <h1 align="center">🛠️ backend/devops</h1>
</p>

<p align="center">
  <img alt="Python 3.13" src="https://img.shields.io/badge/python-3.13-3776AB?logo=python&logoColor=white">
  <img alt="FastAPI" src="https://img.shields.io/badge/API-FastAPI-009688?logo=fastapi&logoColor=white">
  <img alt="Pydantic" src="https://img.shields.io/badge/models-Pydantic%202-E92063">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: pytest" src="https://img.shields.io/badge/tests-pytest-0A9EDC?logo=pytest&logoColor=white">
  <img alt="Licence proprietary, closed hosted edition" src="https://img.shields.io/badge/licence-proprietary%20(closed%20hosted%20edition)-red">
</p>

<p align="center">
  <b>devops</b> is the <b>closed DevOps service</b> of the hosted edition of SimpleERP: the service that takes a
  customer's <b>bug or feature request</b>, turns it into one <b>GitHub ticket</b> for the maintainers, and tells the
  customer what happens to it. Its <b>intake API</b> is closed to the outside only as far as its deployment makes it so,
  since the service itself checks no caller. Its <b>models</b> are the contract of that flow, and it copies and links
  <b>no AGPL code</b>, so that the open-source core stays free.
</p>

> [!NOTE]
> **Status:** the skeleton, the request models, the closed intake API (`POST /v1/intake/requests`) and the read API of the
> lists and reads under `GET /v1/intake/` are in place, with the sanitiser, the screenshot masker, the route selector,
> the retrier, the record repository, the GitHub App client, the secret reader, and the triage of a request (severity,
> priority from reach, target times, time left and lateness) with its triage targets in `conf/app.yaml`. The screens that
> send a request come with T1.09, duplicates and the proposal workflow with T1.16, the board with T1.24, the vulnerability
> case with T1.28, and the status follow-up with T1.26, all in phase P1
> ([roadmap](../../docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md)). The agent run record comes with
> T1.12. The triage has no API or storage yet: the HTTP routes and the repository of the triage come later.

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

The service is one of the micro-services of the [back end](../README.md), staged beside the
[platform](../platform/README.md) service. It is a regular FastAPI application,
built and served like it: one uv package, one multi-stage
[`Dockerfile`](Dockerfile), one application factory that uvicorn serves. It imports
[`erp_models`](../models/README.md) only, and no library of [`backend/shared/`](../shared/README.md) and no other
service, so that its code stays closed and its licence stays its own.

Its intake API receives a customer's request from SimpleERP. Who can reach it depends on where the service is deployed, not on the service itself: the code has no caller check, so the hosted edition's network must keep it to SimpleERP. It
never answers a request with more than the receipt of the submission: the reference and the status a customer sees.

It is staged in this repository under `backend/devops` because the ticket graph names it there. Its code is
the closed hosted service of [D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and it
belongs in a separate private repository, outside this one, as the
[repository layout](../../docs/technical/architecture/repository-layout.md) states. It is laid out as
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) asks.

**Layout revised ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** T1.37 has
moved this service to `backend/devops/`, as the layout after the mega-trends decision asks. T1.38 has given its models one
`enums.py` per model folder and grouped exceptions, `exceptions/<model>_exceptions.py` in the models and
`exceptions/<domain>_errors.py` in each layer. T1.40 is still to come: it makes its `service/` and `storage/` eight
services and four repositories on its own copies of the bases. It keeps its own models, because it may not link AGPL code
(D388). Each ticket updates this README and its graph.

| Delivers | Specification |
| --- | --- |
| The bug or feature request a customer sends | [E-F25-01](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md) |
| The link between a customer feature and its ticket | [E-F25-02](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) |
| The ticket that gathers duplicate requests | [E-F25-03](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md) |
| What the customer is told about the progress | [E-F25-09](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) |
| A reported vulnerability, with its deadlines | [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md) |
| The intake of a bug report, a feature request and the use cases behind them | [UC-F25-01](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) |
| The flow of the intake | [FL-F25-01](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md) |
| The triage of a USER ticket: severity, priority and target times | [UC-F25-21](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), [E-F25-11](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md) |
| The rules of the triage and of the approval before a request is ready | [BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [BR-F25-07](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md) |
| Open-core boundary of the hosted edition | [D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) |
| Supply-chain controls and licence checks | [D415](../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md) |

## 💼 Business logic

The service enforces the rules that keep customer requests honest, the maintainers' tickets clean and the personal data
of customers out of GitHub.

- **One request, one ticket.** Each customer request becomes one GitHub feature of the USER family with exactly one
  ticket, labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`
  ([BR-F25-02](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md),
  [D433](../../docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md),
  [E-F25-02](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)). A company needs it so
  that a maintainer finds one place per request, and a customer's request is never lost between two tickets.
- **Every request has a severity and a priority.** A maintainer confirms a severity (critical, high, normal or low) from
  the effect of the request, and the priority comes from its reach: the companies, then the users, then the votes, read
  in that order, so that the widest reach comes first and a full tie keeps the lowest ticket number
  ([BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md),
  [UC-F25-21](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)).
  A company needs it so that the requests that touch the most customers are handled first, in order and not by
  whoever shouts loudest.
- **Each severity has its target times.** A critical request is acknowledged within 4 hours and resolved within 2 days,
  a high one within 1 day and 10 days, a normal one within 5 days and in the next release, and a low one in the next
  release. A company may change each of them in configuration. Each target is counted in whole hours from the moment
  of the triage, and a request names exactly one resolution: a number of hours, or the next release
  ([BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md),
  [E-F25-11](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)). A company needs it so that
  a customer knows when a request will be looked at and when it will be fixed.
- **A triage is late, and the maintainers are told.** The time left before each target is counted from the clock. A
  triage whose target has passed is marked late and flagged to the maintainers, and it stays late. A request is
  acknowledged only while it is triaged and on time, and it is resolved once it is acknowledged or late
  ([BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md),
  [UC-F25-21](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)).
- **The agents only propose, the maintainer decides.** A triage is the maintainer's confirmed triage: the agents may
  suggest a severity, but no triage is recorded without the maintainer's approval
  ([BR-F25-07](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)).
  The proposal workflow comes with T1.16.
- **Duplicates are merged, not filed twice.** A request that matches an open USER ticket is linked to it as one more
  reporter, so that three companies reporting the same bug make one ticket with three reporters
  ([BR-F25-03](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md),
  [E-F25-03](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)). Triage of duplicates
  comes with T1.16.
- **A security report is never read back.** The read API lists a security report as private, with no text, no issue
  and no advisory link, so that a list or a read endpoint never returns what the advisory keeps private
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)).
- **The customer is told in plain words.** The customer follows the request in the app as received, studied, planned,
  shipped or declined, with the reason when it is declined
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md),
  [E-F25-09](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)). The status follow-up
  comes with T1.26.
- **Security reports stay private.** A report that may be a vulnerability goes to a private advisory and never to a
  public issue, so that no exploit is published before a fix exists. The deadlines of the CRA apply, and the model
  refuses a case disclosed without a fix or with deadlines but no exploitation
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)). The vulnerability
  case comes with T1.28.
- **Health data is out of reach.** A report from a company of a health sector, or one that would need a certified model
  path, is never sent to GitHub or to an agent: it goes to a person, with no agent in the loop
  ([BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
  Health is checked first, so that no health data leaves for GitHub, even when the report is also a security one.
- **Summaries are sanitised and screenshots masked.** Before a summary leaves the service, the personal data and the
  amounts in it are removed, and the masked regions of a screenshot are blacked out, so that a ticket on GitHub
  holds no customer's data (BR-F25-13, and the intake use case [UC-F25-01](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)).
- **Retries before an error.** A call to GitHub that does not answer is retried with a growing wait before the customer
  sees an error ([BR-F3-32](../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)),
  and a submission that was half filed resumes where it stopped rather than being filed twice.
- **The open core stays open.** No AGPL source of SimpleERP is copied or linked into this service, so the hosted
  edition can sell its services without changing the licence of the core
  ([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md),
  [D415](../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md)). The closed service keeps its own
  models package in the shape of [D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md):
  its enums in `enums.py` and its `SE` exceptions grouped beside them, so that it never depends on the core's models.
  The boundary test of [`tests/boundary/`](tests/boundary/) fails on a copied file, and CI runs it.

The other model of the flow (the agents' run record) comes with its ticket in phase P1.

## ⚙️ How it works

```mermaid
flowchart TD
    SUB["POST /v1/intake/requests: IntakeSubmission"] --> SVC["IntakeService.submit()"]
    SVC --> LOAD{"Record already saved?"}
    LOAD -- "filed" --> RCPT["IntakeReceipt"]
    LOAD -- "new or to resume" --> OPEN["Mask the screenshot, choose the route, save the record"]
    OPEN --> ROUTE{"IntakeRoute"}
    ROUTE -- "person" --> PERSON["Left to a person, no agent"]
    ROUTE -- "private_advisory" --> ADV["Private GitHub advisory"]
    ROUTE -- "public_issue" --> ISS["USER feature and its USER ticket, labelled"]
    PERSON --> RCPT
    ADV --> RCPT
    ISS --> RCPT
```

1. **Start.** uvicorn calls [`AppFactory.create()`](src/erp_devops/api/app_factory.py), a class method that takes no
   argument. The factory is the only place that reads the working folder's `conf/` files.
2. **Logging.** [`LoggingService`](src/erp_devops/service/logs/logging_service.py) creates the log folders and applies
   [`conf/logger.yaml`](conf/logger.yaml) with `dictConfig`, so the rest of the start is logged.
3. **Configuration.** [`ConfigService`](src/erp_devops/service/config/config_service.py) asks
   [`ConfigFileRepository`](src/erp_devops/storage/config/config_file_repository.py) for the YAML of
   [`conf/app.yaml`](conf/app.yaml), then validates it into a
   [`DevopsConfig`](src/erp_devops/models/config/devops_config.py). An invalid file raises before any application exists,
   so uvicorn exits and never listens.
4. **Application.** [`AppFactory.build()`](src/erp_devops/api/app_factory.py) creates the FastAPI application, titled
   `SimpleERP devops`, with [`AppLifespan`](src/erp_devops/api/app_lifespan.py) as its lifespan. It builds the
   services once and stores them on `app.state`, where the `get_*` providers of
   [`api/dependencies.py`](src/erp_devops/api/dependencies.py) hand them to the endpoints through `Depends`. It
   includes the routers of [`api/v1/`](src/erp_devops/api/v1/), one module per resource, each with its own `/v1`
   prefix and tag: [`health.py`](src/erp_devops/api/v1/health.py) and, in [`intake/`](src/erp_devops/api/v1/intake/),
   [`requests.py`](src/erp_devops/api/v1/intake/requests.py), [`user_features.py`](src/erp_devops/api/v1/intake/user_features.py)
   and [`user_tickets.py`](src/erp_devops/api/v1/intake/user_tickets.py). An endpoint makes one call to the service and
   lets an `SE` error propagate: the [`read problem handler`](src/erp_devops/api/exception_handlers/read_problem_handler.py),
   registered once, turns each one into its problem answer.
5. **Health.** `GET /v1/health` calls [`HealthService.check()`](src/erp_devops/service/health/health_service.py) and
   answers a [`ServiceHealth`](src/erp_devops/models/health/service_health.py) model.
6. **Intake.** `POST /v1/intake/requests` hands the [`IntakeSubmission`](src/erp_devops/models/intake/intake_submission.py) to
   [`IntakeService.submit()`](src/erp_devops/service/intake/intake_service.py), which:
   1. loads the record of the submission from the [`IntakeRecordRepository`](src/erp_devops/storage/intake/intake_record_repository.py)
      and returns its receipt at once when it is already filed;
   2. otherwise masks the screenshot with the [`ScreenshotMasker`](src/erp_devops/service/screenshots/screenshot_masker.py),
      chooses the route with the [`RouteSelector`](src/erp_devops/service/routing/route_selector.py) (health first, then
      a security report, then a security term of the [`security_terms.yaml`](conf/catalogs/security_terms.yaml) catalogue)
      and saves the new [`IntakeRecord`](src/erp_devops/models/intake/intake_record.py);
   3. for `person`, marks the record filed and leaves it to a person;
   4. for `private_advisory`, files a [`GithubAdvisoryDraft`](src/erp_devops/models/github/advisories/github_advisory_draft.py)
      through the [`GithubAppClient`](src/erp_devops/storage/github/github_app_client.py);
   5. for `public_issue`, opens the USER feature and its one ticket, labelled with a
      [`UserLabel`](src/erp_devops/models/github/enums.py), with a
      [`GithubIssueDraft`](src/erp_devops/models/github/issues/github_issue_draft.py), whose summary the
      [`SummarySanitiser`](src/erp_devops/service/sanitising/summary_sanitiser.py) has cleaned against
      [`sanitiser_patterns.yaml`](conf/catalogs/sanitiser_patterns.yaml);
   6. every call to GitHub goes through the [`CallRetrier`](src/erp_devops/service/retries/call_retrier.py), and a
      record left half filed is saved, so that the next submission resumes it.
7. **Credentials.** The GitHub App key is read by the [`SecretFileReader`](src/erp_devops/storage/secrets/secret_file_reader.py)
   from the secret store, and never from the configuration or the logs.

8. **Read API.** Four routers under `/v1/intake/` answer the lists and reads that the screens of the customer and the
   maintainers show. They sit in [`api/v1/intake/`](src/erp_devops/api/v1/intake/) and call the readers of
   [`service/reads/`](src/erp_devops/service/reads/):

   | Route | Answers | Reader |
   | --- | --- | --- |
   | `GET /v1/intake/requests` | A [`ListPage`](src/erp_devops/models/reads/list_page.py) of [`RequestItem`](src/erp_devops/models/reads/items/request_item.py) rows, filtered by company, kind and state | [`RequestReader`](src/erp_devops/service/reads/request_reader.py) |
   | `GET /v1/intake/requests/{reference}` | One `RequestItem`, or a not-found problem | `RequestReader` |
   | `GET /v1/intake/user-features` | A `ListPage` of [`UserFeatureItem`](src/erp_devops/models/reads/items/user_feature_item.py) rows | [`IssueReader`](src/erp_devops/service/reads/issue_reader.py) |
   | `GET /v1/intake/user-tickets` | A `ListPage` of [`UserTicketItem`](src/erp_devops/models/reads/items/user_ticket_item.py) rows, filtered by state | `IssueReader` |
   | `GET /v1/intake/user-tickets/draft` | The next [`TicketDraft`](src/erp_devops/models/reads/tickets/ticket_draft.py) to file | `RequestReader` |
   | `GET /v1/intake/user-tickets/{issue}` | One [`UserTicketDetail`](src/erp_devops/models/reads/tickets/user_ticket_detail.py), with its triage | `IssueReader` |

   - **Paging.** The list routes take `cursor`, `limit` (1 to 50, the default 50) and `view`, bound with their
     filters as one query model of [`models/reads/filters/`](src/erp_devops/models/reads/filters/)
     (`Annotated[RequestFilter, Query()]`), which ignores an unknown parameter and keeps each text as it is sent. The view is one of
     `all`, `needs-attention` or `recently-changed`, the first named by the list being the default. The
     [`ListPager`](src/erp_devops/service/reads/list_pager.py) cuts the rows, and the `next_cursor` it returns is an
     opaque base64 offset that only this service decodes. A page also carries `total` and the `facets`, the counts of
     each value of the filter fields, so a screen can show them without a second call.
   - **Refusals.** A view the list does not name, a limit out of range and a cursor the service did not give are
     refused with their `SE` errors, answered by the [`read_problem_handler`](src/erp_devops/api/exception_handlers/read_problem_handler.py).
   - **Ticket labels.** The state and the triage of a USER ticket are read from its GitHub labels by the
     [`TicketLabelReader`](src/erp_devops/service/reads/ticket_label_reader.py), never stored a second time.
   - **Not read back.** A security report is listed as private, with no text and no issue, and never gets a draft
     (BR-F25-12, see Business logic).

### Triage

The triage follows a request from the maintainer's confirmed severity to its resolution. It is a model and a service
with no endpoint and no storage yet: the API and the repository of the triage come later.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Triaged: triage(ticket, severity, priority)
    Triaged --> Acknowledged: acknowledge() while on time
    Triaged --> Late: check() after acknowledge_by
    Acknowledged --> Resolved: resolve()
    Late --> Resolved: resolve()
    Late --> Late: check() stays late
    Resolved --> [*]
```

```mermaid
flowchart LR
    SEV["Severity"] --> TGT["TriageTargetsConfig: target_for()"]
    TGT --> TRI["TriageService.triage(), targets counted from now"]
    PRI["TriagePrioritiser.rank(), by reach"] --> TRI
    TRI --> LEFT["time_left(): seconds to each target"]
    LEFT --> CHK["check(): late once a target still applying has passed"]
    CHK --> FLAG["flag_late(): flagged to the maintainers"]
```

1. **Priority.** [`TriagePrioritiser.rank()`](src/erp_devops/service/priority/triage_prioritiser.py) takes the
   [`Reach`](src/erp_devops/models/reach/reach.py) of each ticket, the companies, users and votes it affects, and sorts
   them in that order, widest first. The ticket number breaks a full tie, and the result is a priority from 1 upwards.
2. **Severity and target.** The maintainer confirms the [`Severity`](src/erp_devops/models/triage/enums.py).
   [`TriageService.target_for()`](src/erp_devops/service/triage/triage_service.py) returns the
   [`TriageTarget`](src/erp_devops/models/config/triage_targets/triage_target.py) of that severity, read from the
   `triage_targets` section of [`conf/app.yaml`](conf/app.yaml) through
   [`TriageTargetsConfig`](src/erp_devops/models/config/triage_targets/triage_targets_config.py).
3. **Triage.** [`TriageService.triage()`](src/erp_devops/service/triage/triage_service.py) counts the target times in
   whole hours from the time the [`Clock`](src/erp_devops/service/clock/clock.py) gives, and builds a
   [`Triage`](src/erp_devops/models/triage/triage.py) at the stage `triaged` and the state `on_time`. The
   [`SystemClock`](src/erp_devops/service/clock/system_clock.py) reads the time in UTC; tests substitute a fixed clock.
4. **Time left.** [`TriageService.time_left()`](src/erp_devops/service/triage/triage_service.py) returns a
   [`TriageTimeLeft`](src/erp_devops/models/triage/triage_time_left.py) with the seconds left to each target that still
   applies. A negative value means the target has passed, and a resolved triage has no time left.
5. **Lateness.** [`TriageService.check()`](src/erp_devops/service/triage/triage_service.py) marks the triage `late`
   when a target that still applies has passed, and a late triage stays late. `flag_late()` keeps the late ones, in the
   order given, to flag them to the maintainers.
6. **Transitions.** `acknowledge()` moves a triaged request that is on time to `acknowledged`, and `resolve()` moves an
   acknowledged or late request to `resolved`. Any other move raises an `SE` transition error. Each step returns a new
   triage that the [`Triage`](src/erp_devops/models/triage/triage.py) model validates again, so a triage is never
   changed in place.

The enums of the triage are [`TriageStage`](src/erp_devops/models/triage/enums.py) (`triaged`,
`acknowledged`, `resolved`) and [`TriageState`](src/erp_devops/models/triage/enums.py) (`on_time`, `late`), both in the
triage's [`enums.py`](src/erp_devops/models/triage/enums.py).

The models are plain Pydantic classes, each in its own file under [`src/erp_devops/models/`](src/erp_devops/models/).
Each model folder keeps its enums in one `enums.py` and its `SE` exceptions in `exceptions/<model>_exceptions.py`, such as
[`triage_exceptions.py`](src/erp_devops/models/triage/exceptions/triage_exceptions.py). They only load and validate, and
never log.

## 🕸️ Code graph

![graphify graph of backend/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the `GithubAppClient`, the
`IntakeService`, the `IssueReader` and `RequestReader` readers, and the intake and read models. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/devops
```

## 📁 Structure

```text
devops/
├── Dockerfile                  # Multi-stage image of the service, built from the repository root
├── pyproject.toml              # The uv package, with the third-party dependencies only
├── conf/                       # app.yaml (the `intake`, `github` and `triage_targets` sections), logger.yaml and the catalogues
│   └── catalogs/               # error_codes, sanitiser_patterns and security_terms
├── src/erp_devops/
│   ├── api/                    # The FastAPI application
│   │   ├── app_factory.py      # AppFactory: create(), served by uvicorn, and build()
│   │   ├── app_lifespan.py     # AppLifespan, which logs the start and the stop
│   │   ├── dependencies.py     # The get_* providers, which read the services from app.state
│   │   ├── exception_handlers/ # ProblemHandler and ReadProblemHandler, SE errors in problem+json
│   │   └── v1/                 # health.py, the routers of version 1, one module per resource
│   │       └── intake/         # requests.py, user_features.py and user_tickets.py
│   ├── models/                 # The Pydantic models, their enums.py and their SE exceptions, grouped per folder
│   │   ├── reads/              # ListPage, the query filters, the read items and details
│   │   │   ├── enums.py        # The views and states of the reads
│   │   │   ├── exceptions/     # list_page_exceptions.py, read_issue_exceptions.py
│   │   │   ├── filters/        # The query filters, with their exceptions/
│   │   │   ├── items/          # RequestItem, UserFeatureItem, UserTicketItem, with their exceptions/
│   │   │   └── tickets/        # TicketDraft, UserTicketDetail, with their exceptions/
│   │   ├── config/             # DevopsConfig, IntakeConfig, GithubAppConfig and the triage targets
│   │   │   ├── exceptions/     # devops_config_exceptions.py
│   │   │   ├── intake/         # IntakeConfig and GithubAppConfig, with their exceptions/
│   │   │   └── triage_targets/ # TriageTargetsConfig, one TriageTarget per severity, with their exceptions/
│   │   ├── github/             # UserFeature, UserTicket, issues and advisories: enums.py (labels), exceptions/
│   │   ├── health/             # ServiceHealth and its state: enums.py, exceptions/
│   │   ├── intake/             # IntakeSubmission, IntakeRecord, IntakeReceipt, IntakeRoute: enums.py, exceptions/
│   │   │   └── screenshots/    # MaskedScreenshot and MaskRegion, with their exceptions/
│   │   ├── requests/           # BugOrFeatureRequest, RequestStatus: enums.py, exceptions/
│   │   ├── reach/              # Reach: the companies, users and votes a USER ticket affects, exceptions/
│   │   ├── routing/            # SecurityTermCatalog, with exceptions/
│   │   ├── sanitising/         # SanitiserCatalog and the YAML catalogue reader, with exceptions/
│   │   ├── triage/             # Triage, TriageTimeLeft: enums.py (severity, stage, state), exceptions/
│   │   └── vulnerabilities/    # VulnerabilityCase: enums.py (its severity), exceptions/
│   ├── service/                # The business rules, each layer's SE errors in exceptions/<domain>_errors.py
│   │   ├── reads/              # ListPager, RequestReader, IssueReader and TicketLabelReader, read_errors.py
│   │   ├── clock/              # Clock, the source of the time, and SystemClock
│   │   ├── config/             # ConfigService, devops_config_errors.py
│   │   ├── health/             # HealthService
│   │   ├── intake/             # IntakeService, the flow of a submission, intake_errors.py
│   │   ├── logs/               # LoggingService, logging_errors.py
│   │   ├── priority/           # TriagePrioritiser, the rank of each ticket from its reach
│   │   ├── retries/            # CallRetrier, the waits before an error
│   │   ├── routing/            # RouteSelector, the route of a submission
│   │   ├── sanitising/         # SummarySanitiser
│   │   ├── screenshots/        # ScreenshotMasker, screenshot_errors.py
│   │   └── triage/             # TriageService, the severity, the time left, lateness and transitions, triage_errors.py
│   └── storage/                # Reading and writing data, each layer's SE errors in exceptions/
│       ├── config/             # ConfigFileRepository, config_storage_errors.py
│       ├── github/             # GithubAppClient, the calls to GitHub, github_errors.py
│       ├── intake/             # IntakeRecordRepository, intake_record_storage_errors.py
│       └── secrets/            # SecretFileReader, the secret store, secret_errors.py
└── tests/                      # Mirrors src/erp_devops/, and boundary/ checks the open-core boundary
```

## 🚀 Usage

From the folder of the service, uvicorn serves its application factory:

```bash
cd backend/devops
uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The image is built from the repository root, as every service's is:

```bash
docker build -f backend/devops/Dockerfile -t simpleerp-devops .
```

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) writes out the `intake` section (the settings of the intake), the `github` section (the GitHub App's connection) and the
`triage_targets` section (the target times of each severity), with every default written out. The host and the port are
uvicorn's options, never the service's. The settings of the intake are modelled: [`IntakeConfig`](src/erp_devops/models/config/intake/intake_config.py)
holds the health sectors and the HDS certification of the model path, and
[`GithubAppConfig`](src/erp_devops/models/config/intake/github_app_config.py) the GitHub App's connection. Logging is set in [`conf/logger.yaml`](conf/logger.yaml): a
coloured console and a coloured rotating file in `logs/`. Secrets, such as the GitHub App key, come from a secret store
and never from this file.

The `triage_targets` section of [`conf/app.yaml`](conf/app.yaml) sets the target times of each severity (BR-F25-14).
Each level has `acknowledge_within_h` (hours, or `null` for no target), `resolve_within_h` (hours, or `null`) and
`resolve_at_next_release`. A level names exactly one resolution: when `resolve_within_h` is given, the default of
`resolve_at_next_release` is `false`, and otherwise `true`. A level with both or neither is refused, and so is an
acknowledgement later than its resolution.

| Severity | `acknowledge_within_h` | `resolve_within_h` | `resolve_at_next_release` |
| --- | --- | --- | --- |
| `critical` | 4 | 48 (2 days) | `false` |
| `high` | 24 | 240 (10 days) | `false` |
| `normal` | 120 (5 days) | `null` | `true` |
| `low` | `null` | `null` | `true` |

The three catalogues of [`conf/catalogs/`](conf/catalogs/) are data, not code:

- [`sanitiser_patterns.yaml`](conf/catalogs/sanitiser_patterns.yaml): the regular expressions removed from a summary
  before it leaves the service (BR-F25-13);
- [`security_terms.yaml`](conf/catalogs/security_terms.yaml): the lower-case terms that make a report a possible
  vulnerability, kept private (BR-F25-12);
- [`error_codes.yaml`](conf/catalogs/error_codes.yaml): the codes of the errors the API answers with, `DEVOPS-INTAKE-01` to `DEVOPS-INTAKE-03` and `DEVOPS-REQUEST-01`, read by the problem handler (D122).

## ✅ Testing

Run the tests from the repository root, one package at a time:

```bash
uv run --package devops pytest backend/devops/tests -n 2
uv run ruff check backend/devops
uv run mypy backend/devops/src
```

The boundary test of [`tests/boundary/`](tests/boundary/) needs the open-source SimpleERP sources, given by
`ERP_AGPL_SOURCES`, or run from inside the repository.

## 📖 Related documentation

- [DevOps](../../docs/technical/operations/devops.md) design page.
- [Repository layout](../../docs/technical/architecture/repository-layout.md) design page and
  [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md).
- [D388 Hosted edition open core](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and
  [D415 Supply-chain controls](../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md).
- [Supply chain and licences](../../docs/technical/security/supply-chain-and-licences.md) design page.
- [F25 DevOps agents](../../docs/specs/02-functional/f25-devops-agents/README.md) and the
  [data pages](../../docs/specs/02-functional/f25-devops-agents/data/README.md).

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · closed hosted service, not AGPL-3.0</sub></p>
