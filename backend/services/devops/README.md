<p align="center">
  <h1 align="center">🛠️ backend/services/devops</h1>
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
  customer what happens to it. Its <b>intake API</b> is closed to the outside only as far as its deployment makes it so, since the service itself checks no caller, its <b>models</b> are the contract of
  that flow, and it copies and links <b>no AGPL code</b>, so that the open-source core stays free.
</p>

> [!NOTE]
> **Status:** the skeleton, the request models, the closed intake API (`POST /v1/intake/requests`) and the read API of the
> lists and reads under `GET /v1/intake/` are in place, with the sanitiser, the screenshot masker, the route selector,
> the retrier, the record repository, the GitHub App client and the secret reader. The screens that send a request come
> with T1.09, the triage targets with T1.11, duplicates and
> triage with T1.16, the vulnerability case with T1.28, and the status follow-up with T1.26, all in phase P1
> ([roadmap](../../../docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md)). The agent run record comes with
> T1.12.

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

The service is one of the micro-services of [`backend/services/`](../README.md). It is a regular FastAPI application,
built and served like the [platform](../platform/README.md) service: one uv package, one multi-stage
[`Dockerfile`](Dockerfile), one application factory that uvicorn serves. It imports
[`erp_models`](../../models/README.md) only, and no library of [`backend/shared/`](../../shared/README.md) and no other
service, so that its code stays closed and its licence stays its own.

Its intake API receives a customer's request from SimpleERP. Who can reach it depends on where the service is deployed, not on the service itself: the code has no caller check, so the hosted edition's network must keep it to SimpleERP. It
never answers a request with more than the receipt of the submission: the reference and the status a customer sees.

It is staged in this repository under `backend/services/devops` because the ticket graph names it there. Its code is
the closed hosted service of [D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and it
belongs in a separate private repository, outside this one, as the
[repository layout](../../../docs/technical/architecture/repository-layout.md) states. It is laid out as
[D438](../../../docs/specs/06-decisions/technical/d438-repository-layout.md) asks.

**Layout revised ([D576](../../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** T1.37 moves this service to `backend/devops/`, T1.38 gives its models
`enums.py` and grouped exceptions, and T1.40 makes its `service/` and `storage/` eight services and four repositories
on its own copies of the bases; it keeps its own models, because it may not link AGPL code (D388). Each ticket updates
this README and its graph.

| Delivers | Specification |
| --- | --- |
| The bug or feature request a customer sends | [E-F25-01](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md) |
| The link between a customer feature and its ticket | [E-F25-02](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) |
| The ticket that gathers duplicate requests | [E-F25-03](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md) |
| What the customer is told about the progress | [E-F25-09](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) |
| A reported vulnerability, with its deadlines | [E-F25-12](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md) |
| The intake of a bug report, a feature request and the use cases behind them | [UC-F25-01](../../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](../../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [UC-F25-03](../../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) |
| The flow of the intake | [FL-F25-01](../../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md) |
| Open-core boundary of the hosted edition | [D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) |
| Supply-chain controls and licence checks | [D415](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md) |

## 💼 Business logic

The service enforces the rules that keep customer requests honest, the maintainers' tickets clean and the personal data
of customers out of GitHub.

- **One request, one ticket.** Each customer request becomes one GitHub feature of the USER family with exactly one
  ticket, labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`
  ([BR-F25-02](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md),
  [D433](../../../docs/specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md),
  [E-F25-02](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)). A company needs it so
  that a maintainer finds one place per request, and a customer's request is never lost between two tickets.
- **Duplicates are merged, not filed twice.** A request that matches an open USER ticket is linked to it as one more
  reporter, so that three companies reporting the same bug make one ticket with three reporters
  ([BR-F25-03](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md),
  [E-F25-03](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)). Triage of duplicates
  comes with T1.16.
- **A security report is never read back.** The read API lists a security report as private, with no text, no issue
  and no advisory link, so that a list or a read endpoint never returns what the advisory keeps private
  ([BR-F25-12](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)).
- **The customer is told in plain words.** The customer follows the request in the app as received, studied, planned,
  shipped or declined, with the reason when it is declined
  ([BR-F25-09](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md),
  [E-F25-09](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)). The status follow-up
  comes with T1.26.
- **Security reports stay private.** A report that may be a vulnerability goes to a private advisory and never to a
  public issue, so that no exploit is published before a fix exists. The deadlines of the CRA apply, and the model
  refuses a case disclosed without a fix or with deadlines but no exploitation
  ([BR-F25-12](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)). The vulnerability
  case comes with T1.28.
- **Health data is out of reach.** A report from a company of a health sector, or one that would need a certified model
  path, is never sent to GitHub or to an agent: it goes to a person, with no agent in the loop
  ([BR-F25-13](../../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
  Health is checked first, so that no health data leaves for GitHub, even when the report is also a security one.
- **Summaries are sanitised and screenshots masked.** Before a summary leaves the service, the personal data and the
  amounts in it are removed, and the masked regions of a screenshot are blacked out, so that a ticket on GitHub
  holds no customer's data (BR-F25-13, and the intake use case [UC-F25-01](../../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)).
- **Retries before an error.** A call to GitHub that does not answer is retried with a growing wait before the customer
  sees an error ([BR-F3-32](../../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)),
  and a submission that was half filed resumes where it stopped rather than being filed twice.
- **The open core stays open.** No AGPL source of SimpleERP is copied or linked into this service, so the hosted
  edition can sell its services without changing the licence of the core
  ([D388](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md),
  [D415](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md)). The boundary test of
  [`tests/boundary/`](tests/boundary/) fails on a copied file, and CI runs it.

The other models of the flow (the agents' run record and the triage targets) come with their tickets in phase P1.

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
      [`UserLabel`](src/erp_devops/models/github/enums/user_label.py), with a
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

The models are plain Pydantic classes, each in its own file under [`src/erp_devops/models/`](src/erp_devops/models/),
with their `SE` exceptions beside them. They only load and validate, and never log.

## 🕸️ Code graph

![graphify graph of backend/services/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the `GithubAppClient`, the
`IntakeService`, the `IssueReader` and `RequestReader` readers, and the intake and read models. The
[graph report](.graphify/GRAPH_REPORT.md) lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/services/devops
```

## 📁 Structure

```text
devops/
├── Dockerfile                  # Multi-stage image of the service, built from the repository root
├── pyproject.toml              # The uv package, with the third-party dependencies only
├── conf/                       # app.yaml (the `intake` and `github` sections), logger.yaml and the catalogues
│   └── catalogs/               # error_codes, sanitiser_patterns and security_terms
├── src/erp_devops/
│   ├── api/                    # The FastAPI application
│   │   ├── app_factory.py      # AppFactory: create(), served by uvicorn, and build()
│   │   ├── app_lifespan.py     # AppLifespan, which logs the start and the stop
│   │   ├── dependencies.py     # The get_* providers, which read the services from app.state
│   │   ├── exception_handlers/ # ProblemHandler and ReadProblemHandler, SE errors in problem+json
│   │   └── v1/                 # health.py, the routers of version 1, one module per resource
│   │       └── intake/         # requests.py, user_features.py and user_tickets.py
│   ├── models/                 # The Pydantic models and their SE exceptions
│   │   ├── reads/              # ListPage, the query filters, the read items, enums (views, states) and details
│   │   ├── config/             # DevopsConfig, IntakeConfig and GithubAppConfig
│   │   ├── github/             # UserFeature, UserTicket, issues, advisories and their labels
│   │   ├── health/             # ServiceHealth and its state
│   │   ├── intake/             # IntakeSubmission, IntakeRecord, IntakeReceipt, IntakeRoute, screenshots
│   │   ├── requests/           # BugOrFeatureRequest, RequestStatus, their enums
│   │   ├── routing/            # SecurityTermCatalog
│   │   ├── sanitising/         # SanitiserCatalog and the YAML catalogue reader
│   │   └── vulnerabilities/    # VulnerabilityCase and its severity
│   ├── service/                # The business rules
│   │   ├── reads/              # ListPager, RequestReader, IssueReader and TicketLabelReader
│   │   ├── config/             # ConfigService
│   │   ├── health/             # HealthService
│   │   ├── intake/             # IntakeService, the flow of a submission
│   │   ├── logs/               # LoggingService
│   │   ├── retries/            # CallRetrier, the waits before an error
│   │   ├── routing/            # RouteSelector, the route of a submission
│   │   ├── sanitising/         # SummarySanitiser
│   │   └── screenshots/        # ScreenshotMasker
│   └── storage/                # Reading and writing data
│       ├── config/             # ConfigFileRepository
│       ├── github/             # GithubAppClient, the calls to GitHub
│       ├── intake/             # IntakeRecordRepository
│       └── secrets/            # SecretFileReader, the secret store
└── tests/                      # Mirrors src/erp_devops/, and boundary/ checks the open-core boundary
```

## 🚀 Usage

From the folder of the service, uvicorn serves its application factory:

```bash
cd backend/services/devops
uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The image is built from the repository root, as every service's is:

```bash
docker build -f backend/services/devops/Dockerfile -t simpleerp-devops .
```

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) writes out the `intake` section (the settings of the intake) and the `github` section (the GitHub App's connection), with every default written out, and the host and the port are uvicorn's
options, never the service's. The settings of the intake are modelled: [`IntakeConfig`](src/erp_devops/models/config/intake/intake_config.py)
holds the health sectors and the HDS certification of the model path, and
[`GithubAppConfig`](src/erp_devops/models/config/intake/github_app_config.py) the GitHub App's connection. Logging is set in [`conf/logger.yaml`](conf/logger.yaml): a
coloured console and a coloured rotating file in `logs/`. Secrets, such as the GitHub App key, come from a secret store
and never from this file.

The three catalogues of [`conf/catalogs/`](conf/catalogs/) are data, not code:

- [`sanitiser_patterns.yaml`](conf/catalogs/sanitiser_patterns.yaml): the regular expressions removed from a summary
  before it leaves the service (BR-F25-13);
- [`security_terms.yaml`](conf/catalogs/security_terms.yaml): the lower-case terms that make a report a possible
  vulnerability, kept private (BR-F25-12);
- [`error_codes.yaml`](conf/catalogs/error_codes.yaml): the codes of the errors the API answers with, `DEVOPS-INTAKE-01` to `DEVOPS-INTAKE-03` and `DEVOPS-REQUEST-01`, read by the problem handler (D122).

## ✅ Testing

Run the tests from the repository root, one package at a time:

```bash
uv run --package devops pytest backend/services/devops/tests -n 2
uv run ruff check backend/services/devops
uv run mypy backend/services/devops/src
```

The boundary test of [`tests/boundary/`](tests/boundary/) needs the open-source SimpleERP sources, given by
`ERP_AGPL_SOURCES`, or run from inside the repository.

## 📖 Related documentation

- [DevOps](../../../docs/technical/operations/devops.md) design page.
- [Repository layout](../../../docs/technical/architecture/repository-layout.md) design page and
  [D438 Repository layout](../../../docs/specs/06-decisions/technical/d438-repository-layout.md).
- [D388 Hosted edition open core](../../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and
  [D415 Supply-chain controls](../../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md).
- [Supply chain and licences](../../../docs/technical/security/supply-chain-and-licences.md) design page.
- [F25 DevOps agents](../../../docs/specs/02-functional/f25-devops-agents/README.md) and the
  [data pages](../../../docs/specs/02-functional/f25-devops-agents/data/README.md).

<p align="center"><sub>Part of <a href="../../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · closed hosted service, not AGPL-3.0</sub></p>
