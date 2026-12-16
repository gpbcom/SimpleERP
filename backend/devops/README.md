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
  since the service itself checks no caller. Its <b>models</b> come from <b>erp_models</b>, the one shared models library
  of the open product, and it copies and links <b>no AGPL code</b> beyond that, so that the open-source core stays free.
</p>

> [!NOTE]
> **Status:** the services of the entities (requests and their triage, USER tickets with their draft, USER features,
> budgets with run admission, agent runs and rights, audit, masked copies, costs and quality, health, configuration and
> logs) are in place, one service and one repository per entity, on devops's own bases (T1.40, D578). The intake API
> (`POST /v1/intake/requests`), its read API under `/v1/intake/`, the health check, the agent routes, the cost, budget
> and quality routes and the masked copies with their MCP server are in place. The triage has no route or repository
> yet. The request statuses, the in-app notices, the notices written to the email outbox and the votes of declined requests
> are in place (T1.26). Nothing sends the email notices or the webhooks yet: both are written to outbox files. The
> screens that send a request come with T1.09, duplicates and the proposal workflow with T1.16, the board with
> T1.24, all in phase P1. The vulnerability case (T1.28) is in place: its routes, its deadline alerts and its records,
> with the EU reporting platform not called (see [Vulnerability cases](#vulnerability-cases)). The customer's follow-up
> (comments, the rating of a shipped feature, the choice on the feature-factory offer) and the views of the votes are in
> place too (T1.35), the factory itself with P11 (see [Customer follow-up](#customer-follow-up-ratings-and-the-factory-offer))
> ([roadmap](../../docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md)). The bug job that reproduces a bug on a
> copy comes with T1.21, the sources of hosted companies come later, and the country-specific lists with T11. The
> workflow step that sends the records comes with T1.04 and T1.23. The platform's cost management comes with P3.
>
> The records are in the `devops` PostgreSQL database, and the migrations that create its tables run at startup
> (T1.53, [D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)). See [Database](#database).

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
[platform](../platform/README.md) service. It is a regular FastAPI application, built and served like it: one uv
package, one multi-stage [`Dockerfile`](Dockerfile), one application factory that uvicorn serves. It imports
[`erp_models`](../models/README.md) only, and no library of [`backend/shared/`](../shared/README.md) and no other
service, so that its code stays closed and its licence stays its own.

Its intake API receives a customer's request from SimpleERP. Who can reach it depends on where the service is deployed,
not on the service itself: the intake, run, right, audit and copy routes check no caller, so the hosted edition's network
must keep them to SimpleERP. Only the cost, budget and quality routes check a caller's role, named in the
`X-SimpleERP-Role` header ([D452](../../docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)).
It never answers a request with more than the receipt of the submission: the reference and the status a customer sees.

**Typed contracts ([D590](../../docs/specs/06-decisions/technical/d590-no-json-dictionaries-in-public-signatures.md)).**
Every endpoint takes a typed request body, whose model in [`erp_models`](../models/README.md) holds its own checks. A
body that a model refuses is answered `422` with the problem `DEVOPS-REQUEST-01`, which names the fields at fault on
every route and never the values sent, so that a customer's text is not echoed back. The MCP servers, the A2A card,
the tool runner, the configuration and company-source repositories and `LogService` take and return models of
`erp_models` too, and no public signature of the service carries a JSON dictionary.

**Typed identifiers ([D591](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)).**
A request, a company, a record and a user are named by the opaque identifiers of `erp_models`: `RequestId`,
`CompanyId`, `RecordId` and `UserId`, never a plain text. The providers of
[`api/dependencies.py`](src/erp_devops/api/dependencies.py) that build them are `get_company`, `get_run_id`,
`get_reference` and `get_voter`, and each refuses an identifier that its model refuses.

**Request context and logs ([D589](../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md)).**
Every HTTP request carries an `X-Request-ID`, and each line the service logs for it names that identifier, so one
request can be followed from its first line to its last in `logs/devops.jsonl`. The steps are in
[Request context and logs](#request-context-and-logs), under How it works.

**Data in PostgreSQL ([D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md)).**
Every record of the service is in one PostgreSQL database, `devops`, reached through SQLAlchemy with the `psycopg`
driver ([`pyproject.toml`](pyproject.toml)). Nothing is kept in a file: the database gives the records their
transactions, their indexes and their constraints, so that the service can run more than one copy. The schema is
described in the [Database](#database) section, and it is checked by the tests of the repositories.

It is staged in this repository under `backend/devops` because the ticket graph names it there. Its code is the closed
hosted service of [D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and it belongs in a
separate private repository, outside this one, as the
[repository layout](../../docs/technical/architecture/repository-layout.md) states. It is laid out as
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) asks.

**Layout ([D581](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md),
revising [D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)).** The package `erp_devops` holds
only four folders: [`api/`](src/erp_devops/api/), [`service/`](src/erp_devops/service/),
[`storage/`](src/erp_devops/storage/) and [`utils/`](src/erp_devops/utils/). Its tables and migrations are in the
[common storage library](../shared/common-storage-lib/), which the storage layer imports, and its models are no longer in the package: they
are in [`erp_models`](../models/README.md), defined once, by kind, for every package that imports them. The service
keeps its own copies of the bases of its layers, as [D578](../../docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
asks, so that each service is built the same way. A `<Entity>Service` sits on the `BaseService` of
[`service/bases/`](src/erp_devops/service/bases/), a `<Entity>Repository` on the `BaseRepository` of
[`storage/bases/`](src/erp_devops/storage/bases/), and the shared entity operations are in
[`utils/entities/`](src/erp_devops/utils/entities/). Each ticket updates this README and its graph.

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
| The record of each agent run, with its reads, writes, turns, tokens and cost | [E-F25-10](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) |
| The control of the agents' rights and their audit | [UC-F25-17](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), [D452](../../docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md) |
| The agents' access: read-only on production, never merge or deploy | [D435](../../docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md), [BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [BR-F25-05](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md) |
| Every agent run metered and audited | [BR-F25-11](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) |
| The costs, the budgets and the quality of the agents | [UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md), [UC-F25-19](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), [D398](../../docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md) |
| The masked copy a bug is reproduced on, read by the agents of a run | [D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md), [UC-F25-08](../../docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md) |
| The country pack that picks the masking of a copy | [BR-F25-01](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md) |
| A health-data company is never copied | [BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md) |
| Every read of a copy is audited, and writes are refused | [REQ-T09-07](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md) |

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
  A company needs it so that the requests that touch the most customers are handled first, in order and not by whoever
  shouts loudest.
- **Each severity has its target times.** A critical request is acknowledged within 4 hours and resolved within 2 days,
  a high one within 1 day and 10 days, a normal one within 5 days and in the next release, and a low one in the next
  release. A company may change each of them in configuration. Each target is counted in whole hours from the moment of
  the triage, and a request names exactly one resolution: a number of hours, or the next release
  ([BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md),
  [E-F25-11](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)). A company needs it so that a
  customer knows when a request will be looked at and when it will be fixed.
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
  [E-F25-03](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)). Triage of duplicates comes
  with T1.16.
- **A security report is never read back.** The read API lists a security report as private, with no text, no issue
  and no advisory link, so that a list or a read endpoint never returns what the advisory keeps private
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)).
- **The customer is told in plain words.** The customer follows the request in the app as received, studied, planned,
  shipped or declined, with the reason when it is declined
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md),
  [E-F25-09](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)). The status follow-up
  comes with T1.26.
- **The customer may comment on its own request.** An owner or an administrator of a company reads and adds comments
  on the requests of that company only, and a comment holds from 1 to 2000 characters once stripped, so that the
  maintainers read a short, bounded text with its author and its time
  ([UC-F25-14](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md),
  [BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
- **The owner rates a shipped feature, from 1 to 5.** The owner of a company rates a request the company reported, once
  it is shipped. A rating is an integer from 1 to 5, a request that is not shipped is refused, and the last rating of a
  company wins ([UC-F25-15](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md),
  [BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
  A company needs it so that the maintainers learn whether a shipped feature met the need.
- **The owner decides on the feature-factory offer.** A need specific to one company is offered as a feature-factory
  feature with its price ([BR-F25-10](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md),
  [UC-F25-16](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)).
  The owner accepts or declines it, and the choice is recorded once per offer. In phase P1 the choice changes no
  status: the request stays public as a vote, as [BR-F25-17](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
  requires, and the feature factory itself (F19) comes in phase P11.
- **Every agent run is recorded and metered.** Each run leaves one record with the repository, the request it served, the
  turns, the input and output tokens and the cost in US dollars, and the reads and writes it made
  ([E-F25-10](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md),
  [BR-F25-11](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)).
  A run is recorded once: a second record of the same run identifier is refused. Its request's budget is then evaluated,
  as [costs, budgets and quality](#costs-budgets-and-quality) explain.
- **Costs are counted per run, per request and per kind of work.** A run's cost is recorded in US dollars and counted as
  euros one for one, since no exchange rate is specified yet. Each run is rounded to two decimals once, and every total is
  the sum of the rounded runs, so the total, the lines per kind and the runs of a request always agree. The kind of work
  of a run is its workflow ([UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md),
  [E-F25-10](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)). A company needs it to know what
  the agents cost on each request.
- **A request has a money budget that warns, then stops ([D398](../../docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)).**
  A maintainer or the hosting engineer sets it in euros, and each change is kept as a new version with the role that set
  it. The request is warned at each threshold set in configuration, 80 per cent by default, and reached at 100 per cent.
  A request without a budget is always within it. The exception that D398 allows for legal duties is not in this service
  yet.
- **The maintainers are told once of each warning and of each budget reached.** A notice is stored once per request, budget
  amount, kind and threshold, so a run recorded again raises nothing new, a budget the maintainers raise gets its own
  notices, and each new notice is written to the log at `WARNING`. The code stores and logs the notice and sends it through
  no other channel yet ([notifications](../../docs/specs/02-functional/f25-devops-agents/notifications.md)).
- **The next run of a request is stopped at its budget.** Run admission decides the next run only: a run in progress and
  the recorded runs are never touched. Raising the budget allows the request again, since the decision is read from the
  latest budget ([UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)).
- **Turn limits are set per kind of run.** Each kind of work has its own turn limit, or else the default one, and a missing
  limit means no limit. The admission answer states the limit of the kind. This service does not count the turns of a run
  in progress.
- **Quality is measured on the runs of a period, overall and per kind**
  ([UC-F25-19](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md),
  [BR-F25-16](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)).
  The figures are the approval rate, the time to triage and the time to ship (medians, in hours), the repair cycles and the
  rework (means per ticket), the first-pass verification and the spec check pass rate. A period or a kind with fewer runs
  than the minimum is reported with the message `Not enough runs`, and a figure is reliable only when its own sample
  reaches that minimum. A request none of whose runs carries its request time is left out.
- **Every read, write and rights change is audited.** Each read and each write of a run, and each change of an agent's
  right, is appended to the audit trail with its decision, so that a maintainer can trace what an agent did
  ([BR-F25-11](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md),
  [UC-F25-17](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)).
- **The agents read production only through a masked copy of their own customer.** A read of another customer's masked
  copy is refused and recorded as refused, and a masked copy is read only while the masked-copy right is in force
  ([BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)).
- **The agents never merge, deploy, set ready or remove the approval label.** These four rights can never be granted,
  and the service refuses each grant of them ([BR-F25-05](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md),
  [D435](../../docs/specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)).
- **The maintainer and the hosting engineer control the rights.** A right is granted or revoked at once, by the repository
  maintainer (U47) or the hosting engineer (U48), and each change is audited
  ([UC-F25-17](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md),
  [D452](../../docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)).
- **Records hold references, never customer data.** A run stores the customer as a reference, never the customer's data.
- **Security reports stay private.** A report that may be a vulnerability goes to a private advisory and never to a public
  issue, so that no exploit is published before a fix exists. The deadlines of the CRA apply, and the model refuses a case
  disclosed without a fix or with deadlines but no exploitation
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)). The vulnerability
  case is described under [Vulnerability cases](#vulnerability-cases).
- **Health data is out of reach.** A report from a company of a health sector, or one that would need a certified model
  path, is never sent to GitHub or to an agent: it goes to a person, with no agent in the loop
  ([BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
  Health is checked first, so that no health data leaves for GitHub, even when the report is also a security one.
- **Summaries are sanitised and screenshots masked.** Before a summary leaves the service, the personal data and the
  amounts in it are removed, and the masked regions of a screenshot are blacked out, so that a ticket on GitHub holds no
  customer's data (BR-F25-13, and the intake use case [UC-F25-01](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)).
- **Retries before an error.** A call to GitHub that does not answer is retried with a growing wait before the customer
  sees an error ([BR-F3-32](../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-32-retry-before-an-error.md)),
  and a submission that was half filed resumes where it stopped rather than being filed twice.
- **Agents read a masked copy, never production.** An agent of a run reads only the copy of one reporting company, made
  for that run, never the live namespace of the company ([D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md),
  [BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)).
  The copy is masked by the rules of the company's country: personal data, secrets and matching text are replaced, so
  that a bug is reproduced without the customer's data ([BR-F25-01](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)).
  A company in a health sector is never copied: its record is held for a person
  ([BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
  Writes are refused, and every read is audited ([REQ-T09-07](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)).
  This serves the reproduction of a bug in [UC-F25-08](../../docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).
- **The open core stays open.** No AGPL source of SimpleERP is copied or linked into this service beyond `erp_models`, so
  the hosted edition can sell its services without changing the licence of the core
  ([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md),
  [D415](../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md)). The boundary test of
  [`tests/boundary/`](tests/boundary/) fails on a copied file, and CI runs it.

### Request statuses, notices and votes

A customer is told in plain words what happens to a request, in the app and in an email notice written to the notices
outbox file (nothing sends the email yet), and the AI that writes the notice is always named (BR-F25-09). When a need
is specific to one company, the feature factory is offered to that company rather than a change to the common product
(BR-F25-10). A declined request is not hidden: it stays public, and the
companies that need it can vote for it, so that the maintainers see the demand (BR-F25-17). The mechanism is in
[Request statuses, notices and votes](#request-statuses-notices-and-votes), under How it works.

## ⚙️ How it works

Every entity has one service, in [`service/<entity>/`](src/erp_devops/service/), and one repository, in
[`storage/<entity>/`](src/erp_devops/storage/). The services of the entities are:

| Entity | Service | Repository | Operations answered |
| --- | --- | --- | --- |
| Request, with its triage | [`RequestService`](src/erp_devops/service/request/request.py) | [`RequestRepository`](src/erp_devops/storage/request/request.py) | `create`, `get`, `list`, and the triage's `rank`, `check`, `flag_late`, `acknowledge` and `resolve` |
| Request status, with its notices and webhooks | [`RequestStatusService`](src/erp_devops/service/request/status.py) | [`RequestStatusRepository`](src/erp_devops/storage/request/status.py) | `create`, `get`, `list`, `record`, `get_own`, `list_notices`, `offer_factory`, `study_again` and `update` |
| Request vote | [`RequestVoteService`](src/erp_devops/service/request/vote.py) | [`RequestVoteRepository`](src/erp_devops/storage/request/vote.py) | `create`, `get`, `list`, `update` and `delete` |
| USER ticket, with its draft | [`UserTicketService`](src/erp_devops/service/github/user/ticket/ticket.py) | [`UserTicketRepository`](src/erp_devops/storage/github/user/ticket/ticket.py) | `create`, `get`, `list`, and `draft()` |
| USER feature | [`UserFeatureService`](src/erp_devops/service/github/user/feature.py) | the USER ticket and request repositories | `create`, `get`, `list` |
| Vulnerability | none (its case comes with T1.28) | [`VulnerabilityRepository`](src/erp_devops/storage/github/vulnerability/vulnerability.py) | `create` |
| Budget, with run admission | [`BudgetService`](src/erp_devops/service/spend/budget.py) | [`BudgetRepository`](src/erp_devops/storage/spend/budget.py) | `create`, `set_budget`, `status`, `evaluate` and `admit` |
| Agent run and rights | [`DevOpsAgentService`](src/erp_devops/service/agent/devops_agent.py) | [`DevOpsAgentRepository`](src/erp_devops/storage/agent/devops_agent.py) | `create`, `get`, `list`, and `authorise` |
| Copy | [`CopyService`](src/erp_devops/service/copy/copy.py) | [`CopyRepository`](src/erp_devops/storage/copy/copy.py) | `create`, `get`, and the read of a copy |
| Cost and quality | [`CostService`](src/erp_devops/service/spend/cost.py), [`QualityService`](src/erp_devops/service/agent/quality.py) | the runs of the agents | `create`, `get`, `list` |
| Audit | [`AuditService`](src/erp_devops/service/platform/audit.py) | [`AuditRepository`](src/erp_devops/storage/platform/audit.py) | `create`, `list` |
| Health | [`HealthService`](src/erp_devops/service/platform/health.py) | none | `create` |
| Configuration | [`ConfigurationService`](src/erp_devops/service/platform/configuration.py) | [`ConfigurationRepository`](src/erp_devops/storage/platform/configuration.py) | `create` |
| Log | [`LogService`](src/erp_devops/service/platform/log.py) | none | `create` at start, then `get` |

The five operations of the bases are `create`, `get`, `update`, `delete` and `list` on a service, and `create`, `read`,
`update`, `delete` and `list` on a repository ([D602](../../docs/specs/06-decisions/technical/d602-repositories-have-five-operations-only.md)).
Every repository has only these five operations, and a repository's other records are options of those operations rather
than extra operations. Each operation takes its options as typed keyword arguments: the `RepositoryOptions` `TypedDict` of
[`storage/bases/internals/options.py`](src/erp_devops/storage/bases/internals/options.py) is the base, and each operation
with options has its own `TypedDict` in `internals/<entity>/<operation>.py`, such as
[`BudgetReadOptions`](src/erp_devops/storage/spend/internals/budget/read.py). The `record` enum of `internals/enums.py` names
the kinds of result, and the repository's `read` or `list` sends each kind, by a `match` on `record`, to a private helper of
the repository class itself. No operation takes a dictionary of options. The services keep their
named commands on top of these operations, as [D578](../../docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md)
asks. An entity that has no meaning for an operation does not implement it: the
base answers it with `_unsupported()`, an `SEOperationNotSupportedError` that the
[`OperationProblemHandler`](src/erp_devops/api/exception_handlers/operation.py) answers as a `405`
problem. A single resource has no key, so it is read with `get(None)`, as the health check, the configuration, the
ticket draft and the logs do.

The bases are devops's own, and are not the `erp_entities` library of [`backend/shared/`](../shared/README.md):

- [`EntityOperations`](src/erp_devops/utils/entities/operations.py) is their abstract parent: it declares `create`,
  `update`, `delete` and `list` and the single `_unsupported()` helper that every unsupported operation raises, so that
  the classes of the layer that share a public name share a base class (D576);
- [`BaseService`](src/erp_devops/service/bases/base.py) and [`BaseRepository`](src/erp_devops/storage/bases/base.py)
  subclass it and add the fifth operation, `get` and `read`;
- [`PagedService`](src/erp_devops/service/bases/paged.py) subclasses `BaseService` and holds, once, the page size bounds
  and the opaque cursor (`_check_limit`, `_encode`, `_offset_of`) of the user feature, user ticket, request, request status
  and request vote services, and `PagedService._page` builds their page;
- `PagedService` also holds the list helpers: `_view_of` picks the read view, `_facets` counts the facets of the rows and
  `_filtered_page` builds the filtered page of a list;
- [`UserIssueService`](src/erp_devops/service/bases/user_issue.py) is the base of the user feature and user ticket
  services, and holds their GitHub reads once;
- [`AuditingService`](src/erp_devops/service/bases/auditing.py) is the base of the services that audit what they do, with
  the one audit entry builder;
- [`Clock`](src/erp_devops/utils/clock/clock.py) is the one source of the current time of the request services: the clock
  they are given, or the system time in UTC;
- the empty payload of an operation that takes none is `NoPayload` in `erp_models`, and the error of the 405 is
  `SEOperationNotSupportedError`, with [`OperationProblemHandler`](src/erp_devops/api/exception_handlers/operation.py)
  as its handler.

They are copied, not linked, because the closed service may not link or copy AGPL code (D388). The boundary test checks
that no file of this service matches a file of the open core.

```mermaid
flowchart TD
    SUB["POST /v1/intake/requests: IntakeSubmission"] --> API["submit(): one call to RequestService.create()"]
    API --> LOAD{"Record already filed?"}
    LOAD -- "yes" --> RCPT["IntakeReceipt: reference and status"]
    LOAD -- "no, or to resume" --> OPEN["_open(): mask the screenshot, choose the route, store the record"]
    OPEN --> ROUTE{"IntakeRoute"}
    ROUTE -- "person" --> PERSON["Filed, left to a person, no agent"]
    ROUTE -- "private-advisory" --> ADV["VulnerabilityRepository.create()"]
    ROUTE -- "public-issue" --> ISS["USER feature, USER ticket and their link, through UserTicketRepository"]
    PERSON --> RCPT
    ADV --> RCPT
    ISS --> RCPT
```

1. **Start.** uvicorn calls [`AppFactory.create()`](src/erp_devops/api/app.py), a class method that takes no
   argument. The factory is the only place that reads the working folder's `conf/` files: it configures the logs from
   [`conf/logger.yaml`](conf/logger.yaml) with [`LogService`](src/erp_devops/service/platform/log.py), and loads
   [`conf/app.yaml`](conf/app.yaml) through the [`ConfigurationService`](src/erp_devops/service/platform/configuration.py).
   An invalid file raises before any application exists, so uvicorn exits and never listens.
2. **Application.** [`AppFactory.build()`](src/erp_devops/api/app.py) creates the FastAPI application, titled
   `SimpleERP devops`, with [`AppLifespan`](src/erp_devops/api/lifespan.py) as its lifespan. It builds the services
   once, through the factories of [`service/factories/`](src/erp_devops/service/factories/), and stores them on `app.state`,
   where the `get_*` providers of [`api/dependencies.py`](src/erp_devops/api/dependencies.py) hand them to the endpoints
   through `Depends`. The same module holds `get_company`, which reads the `X-SimpleERP-Company` header for the request
   status and request vote routers and refuses a missing or blank one with 403. It registers the problem handlers of [`api/exception_handlers/`](src/erp_devops/api/exception_handlers/)
   and includes the routers of [`api/v1/`](src/erp_devops/api/v1/), one module-level `APIRouter` per resource, each at the
   path of its service (D586).
3. **Async routers.** Every endpoint is an `async def` that makes one `await` on its service and holds no rule. Each
   router is a module-level `APIRouter` whose endpoints take their services from the `Depends` providers of
   [`api/dependencies.py`](src/erp_devops/api/dependencies.py). The routers are [`audit`](src/erp_devops/api/v1/platform/audit.py)
   and [`health`](src/erp_devops/api/v1/platform/health.py) of `platform/`, [`budget`](src/erp_devops/api/v1/spend/budget.py)
   and [`cost`](src/erp_devops/api/v1/spend/cost.py) of `spend/`, [`devops_agent`](src/erp_devops/api/v1/agent/devops_agent.py)
   and [`quality`](src/erp_devops/api/v1/agent/quality.py) of `agent/`, [`copy`](src/erp_devops/api/v1/copy/copy.py), the request
   routers of [`api/v1/request/`](src/erp_devops/api/v1/request/) ([`request.py`](src/erp_devops/api/v1/request/request.py),
   [`status.py`](src/erp_devops/api/v1/request/status.py) and [`vote.py`](src/erp_devops/api/v1/request/vote.py)),
   [`feature.py`](src/erp_devops/api/v1/github/user/feature.py), [`ticket.py`](src/erp_devops/api/v1/github/user/ticket/ticket.py)
   and [`vulnerability_case.py`](src/erp_devops/api/v1/github/vulnerability_case.py). Each router has one kebab-case tag
   (D586), among `audit`, `agent-runs`, `agent-rights`, `quality`, `health`, `intake-requests`, `vulnerability-cases`,
   `request-votes`, `user-features`, `user-tickets`, `request-statuses`, `costs`, `budgets` and `copies`. An `SE` error propagates out of the endpoint: the
   [`ProblemHandler`](src/erp_devops/api/exception_handlers/problem.py) and the
   [`ReadProblemHandler`](src/erp_devops/api/exception_handlers/read.py), extended by the
   `OperationProblemHandler`, turn each one into its problem answer.
4. **Health.** `GET /v1/health` calls [`HealthService.create()`](src/erp_devops/service/platform/health.py) and answers a
   `HealthStatus` model from `erp_models`, the one `platform` answers too.
5. **Request to receipt.** `POST /v1/intake/requests` ([`request.py`](src/erp_devops/api/v1/request/request.py)) takes an
   `IntakeSubmission` and calls [`RequestService.create()`](src/erp_devops/service/request/request.py), which answers the
   `RequestItem` of the submission. The endpoint keeps only its `reference` and its `status`, and answers them as an
   `IntakeReceipt` with `201 Created`. `RequestService.create()`:
   1. loads the record of the submission from the [`RequestRepository`](src/erp_devops/storage/request/request.py) and
      returns its item at once when it is already filed;
   2. otherwise, in `_open()`, masks the screenshot with `_mask()`, chooses the route with the security terms of the
      [`security-terms.yaml`](conf/catalogs/security-terms.yaml) catalogue (health first, then a security report) and
      saves the new `IntakeRecord`;
   3. for `person`, marks the record filed and leaves it to a person;
   4. for `private-advisory`, `_file_advisory()` files a `GithubAdvisoryDraft` through the
      [`VulnerabilityRepository`](src/erp_devops/storage/github/vulnerability/vulnerability.py);
   5. for `public-issue`, `_file_issues()` runs `_file_feature()`, `_file_ticket()` and `_file_link()`: the USER feature,
      then its one USER ticket, labelled with its `UserLabel`, with a `GithubIssueDraft` whose summary `_sanitise()` has
      cleaned against [`sanitiser-patterns.yaml`](conf/catalogs/sanitiser-patterns.yaml), and then the link between them.
      Each step stores the record again, so a record left half filed resumes at the step it stopped;
   6. every call to GitHub goes through `_call()`, which `_retry()` wraps: a call that does not answer is retried with a
      growing wait, and a refusal is never retried.
6. **Triage.** The triage is part of the request service. `rank()` takes the `Reach` of each ticket (the companies, users
   and votes it affects) and sorts them, widest first, with the ticket number breaking a full tie. `acknowledge()` and
   `resolve()` move a triage through its stages, and `check()` marks it `late` once a target that still applies has
   passed, while `flag_late()` keeps the late ones to flag to the maintainers. Each step returns a new `Triage`, so a
   triage is never changed in place. The target times come from the `triage_targets` section of
   [`conf/app.yaml`](conf/app.yaml). The triage has no route or repository yet.
7. **Credentials.** The GitHub App key is read from the secret store by the
   [`UserTicketRepository`](src/erp_devops/storage/github/user/ticket/ticket.py) and the
   [`VulnerabilityRepository`](src/erp_devops/storage/github/vulnerability/vulnerability.py), and never from the configuration or
   the logs.
8. **Read API.** The routers under `/v1/intake/` answer the lists and reads that the screens of the customer and the
   maintainers show:

   | Route | Answers | Service |
   | --- | --- | --- |
   | `GET /v1/intake/requests` | A `ListPage` of `RequestItem` rows, filtered by company, kind and state | `RequestService.list()` |
   | `GET /v1/intake/requests/{reference}` | One `RequestItem`, or a not-found problem | `RequestService.get()` |
   | `GET /v1/intake/user-features` | A `ListPage` of `UserFeatureItem` rows | `UserFeatureService.list()` |
   | `GET /v1/intake/user-tickets` | A `ListPage` of `UserTicketItem` rows, filtered by state | `UserTicketService.list()` |
   | `GET /v1/intake/user-tickets/draft` | The next `TicketDraft` to file | `UserTicketService.draft()` |
   | `GET /v1/intake/user-tickets/{issue}` | One `UserTicketDetail`, with its triage | `UserTicketService.get()` |

   - **Paging.** The list routes take `cursor`, `limit` (1 to 50, the default 50) and `view`, bound with their filters as one
     query model of [`erp_models`](../models/src/erp_models/), which ignores an unknown parameter and keeps each text as it is
     sent. The view is one of `all`, `needs-attention` or `recently-changed`, the first named by the list being the default.
     Each list service cuts its own rows with its cursor helpers, and the `next_cursor` it returns is an opaque base64 offset
     that only this service decodes. A page also carries `total` and the `facets`, the counts of each value of the filter
     fields, so a screen can show them without a second call.
   - **Refusals.** A view the list does not name, a limit out of range and a cursor the service did not give are refused
     with their `SE` errors, answered by the [`ReadProblemHandler`](src/erp_devops/api/exception_handlers/read.py).
   - **Ticket labels.** The state and the triage of a USER ticket are read from its GitHub labels by the `UserTicketService`,
     never stored a second time.
   - **Not read back.** A security report is listed as private, with no text and no issue, and never gets a draft
     (BR-F25-12, see Business logic).

### Agent runs, rights and audit

The agent layer keeps three append-only tables of the `devops` schema: the runs, the rights and the audit trail. Its
services are the `DevOpsAgentService`, which records the runs and decides their reads and rights, and the
`AuditService`. Both audit through the [`AuditingService`](src/erp_devops/service/bases/auditing.py) base, and their
repositories are on `BaseRepository`. The application factory stores them on `app.state`, and their routers are mounted
under `/v1` beside the intake routers. Nothing here calls GitHub: the sending of the runs comes later.

```mermaid
flowchart LR
    RUN["POST /v1/agent-runs"] --> RS["DevOpsAgentService.create()"]
    RS --> RR["DevOpsAgentRepository.create()"]
    RS --> AU1["AuditingService: run, each read and write"]
    READ["POST /v1/agent-runs/reads"] --> AZ["DevOpsAgentService.authorise()"]
    AZ --> DEC["decide the read: repository, specifications, masked copy"]
    AZ --> AU2["AuditingService: read, allowed or refused"]
    AU1 --> AUR["AuditRepository.create()"]
    AU2 --> AUR
    AUR --> DB[("devops: agent_run, agent_right, audit_entry")]
    RR --> DB
```

1. **Building.** [`AppFactory.build()`](src/erp_devops/api/app.py) builds the
   [`AuditService`](src/erp_devops/service/platform/audit.py) and the `DevOpsAgentService` on the database that the
   [`DatabaseJob`](src/erp_devops/service/jobs/database_job.py) opened. Each service takes it as an optional parameter,
   so that `api` never imports `storage`.
2. **Tables.** Each repository ([`DevOpsAgentRepository`](src/erp_devops/storage/agent/devops_agent.py) and
   [`AuditRepository`](src/erp_devops/storage/platform/audit.py)) reads and writes its tables through the pooled
   connection of the service user, in one transaction per operation. The service user may add and read the runs and the
   audit trail, and it has no right to change or delete a row of the audit trail, as [D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md) and the [Database](#database) section set out.
   Their tables are described in the [Database](#database) section.
3. **Record a run.** `POST /v1/agent-runs` takes an `AgentRun` and answers `201 Created`. `DevOpsAgentService.create()`
   refuses a second record of the same run identifier, stores the run, then writes one audit entry for the run, then one
   per read and per write, in that order, and counts the refused ones.
4. **Ask for a read.** `POST /v1/agent-runs/reads` takes a `ReadRequest` and calls `DevOpsAgentService.authorise()`, which
   decides it and records it whatever the decision. The decision allows the repository and the specifications, and for a
   masked copy it refuses a customer other than the run's own, and any read while the masked-copy right is not in force.
   The answer is the `AuditEntry` with its decision.
5. **Read the runs.** `GET /v1/agent-runs?request=` lists the runs of one request in recorded order, and
   `GET /v1/agent-runs/{run_id}` gives one run, or a not-found problem.
6. **Change a right.** `POST /v1/agent-rights` takes a `RightChange`, and the service refuses MERGE, DEPLOY, SET_READY and
   REMOVE_APPROVAL_LABEL. It saves the change as an `AgentRight` and audits it. `GET /v1/agent-rights?repository=` lists the
   last saved right of each permission of one repository, which is the one in force.
7. **Query the audit.** `GET /v1/audit` answers one `AuditPage` of the trail, oldest first, filtered by the kind, the request,
   the run identifier and the moment given in an `AuditQuery`, through `AuditService.list()`.

### Masked copies

A run gets its copy in six steps, then reads it through five tools. The copy is built from the company's source in the
`source` schema, which the service only reads, and the agent reaches the copy only through the MCP server of this service. The code of the copies is in
[`service/copy/`](src/erp_devops/service/copy/), [`service/jobs/`](src/erp_devops/service/jobs/),
[`service/copy/`](src/erp_devops/service/copy/), [`service/platform/utils/`](src/erp_devops/service/platform/utils/),
[`storage/copy/`](src/erp_devops/storage/copy/) and
[`api/ai/mcp/`](src/erp_devops/api/ai/mcp/).

```mermaid
flowchart LR
    Agent["Agent of a run"] -->|"POST /v1/copies"| Router["copy router"]
    Router --> Service["CopyService"]
    Service --> Factory["CopyRefreshJobFactory"]
    Factory --> Job["CopyRefreshJob"]
    Job --> Source["CompanySourceRepository.read<br/>read only"]
    Job --> Guard{"HealthDataGuard"}
    Guard -->|"health sector, not certified"| Held["Record held-for-person"]
    Guard -->|"allowed"| Masker["Masker.mask"]
    Masker --> Copies["CopyRepository.create<br/>one row per run"]
    Agent -->|"GET /v1/copies/{run_id}/mcp-config"| Config["McpConfig"]
    Agent -->|"MCP tools at /mcp"| Server["CopyMcpServer"]
    Server --> Read["CopyService: read"]
    Read --> Audit["CopyRepository.append_read"]
    Read --> Remask["Masker.mask_value"]
```

1. **The refresh request.** `POST /v1/copies` carries the run and the company. The router validates the body with its
   refresh model inside the endpoint, so an invalid body is a `422` and never a `500`. [`CopyService`](src/erp_devops/service/copy/copy.py)
   then builds a [`CopyRefreshJobFactory`](src/erp_devops/service/factories/copy_refresh_job.py) for it.
2. **The profile and the health-data check.** The job reads the company's profile from the
   [`CompanySourceRepository`](src/erp_devops/storage/copy/company_source.py), which reads one JSON document per company
   from the `source.company_source` table, and never writes to it. [`HealthDataGuard.allows`](src/erp_devops/service/platform/utils/guard.py) refuses a company
   whose sectors are unknown, and a company with a health sector while the path is not certified (`hds_certified_path`). A
   refused company gets a `held-for-person` record, and its snapshot is never read
   ([`CopyRefreshJob`](src/erp_devops/service/jobs/copy_refresh_job.py)). Before any of this, the job reads the run's existing
   copy: **a run stays bound to the company of its first copy** (BR-F25-04, D442), so a refresh that names another company
   saves nothing, keeps the old copy and answers `409` with the field `company_id`. A refresh of the same run for the same
   company replaces the copy.
3. **The source snapshot.** For an allowed company, the source repository reads its records, logs and events. Nothing is
   written back to the source.
4. **The masking.** [`Masker.mask`](src/erp_devops/service/copy/masker.py) applies the rules of the company's country from
   the `MaskingCatalog` of `erp_models`: the personal-data and secret fields, matched by lower-case name, and the text
   patterns (e-mail addresses, international phone numbers, IBANs and bearer tokens), each replaced by `[masked]`
   ([`conf/catalogs/masking.yaml`](conf/catalogs/masking.yaml)). A country without its own entry uses `default`, until the
   country packs bring theirs (BR-F25-01). The result is a `ready` copy, saved by
   [`CopyRepository.create`](src/erp_devops/storage/copy/copy.py) under the run.
5. **The mcp-config.** `GET /v1/copies/{run_id}/mcp-config` answers `409` until the copy is `ready`. Then it gives the file
   that `claude --mcp-config` reads: one HTTP MCP server named `simpleerp-copy`, at the base address of the request followed
   by `mcp/`, with the header `X-SimpleERP-Run` set to the run.
6. **The five MCP tools.** [`CopyMcpServer`](src/erp_devops/api/ai/mcp/copy.py) is mounted at `/mcp` by the
   [application factory](src/erp_devops/api/app.py). Its tools are `copy_status`, `copy_logs`, `copy_events`,
   `copy_metrics` and `copy_browse`, each marked read-only. The run comes from the header, never from the arguments, and a
   tool that is not one of them is sent to the read service to be refused. Every read, served or refused, is appended by
   `CopyRepository.append_read` with no value read, and a served answer is masked again with the country's rules before it
   leaves.

The refresh is a job of the closed service's own lifecycle: [`CopyRefreshJob`](src/erp_devops/service/jobs/copy_refresh_job.py)
is an `AsyncRunnable`, created by a `RunnableFactory`, and the application's lifespan runs the MCP session manager
([`AppLifespan`](src/erp_devops/api/lifespan.py)). See [Lifecycle](#lifecycle).

### Costs, budgets and quality

The costs, the budgets and the quality figures all read the run records of the `devops.agent_run` table. The budget
versions and the notices are kept in their own tables of the `devops` schema, and every amount is a `Decimal`, never a
float.

```mermaid
flowchart LR
    RUNS[("devops.agent_run")] --> CS["CostService: run cost, request costs, page"]
    CS --> BS["BudgetService.status(): spend, share, state"]
    POSTRUN["POST /v1/agent-runs"] --> EV["BudgetService.evaluate(): notices, once each"]
    BS --> EV
    EV --> NOT[("devops.budget_notice")]
    PUT["PUT /v1/requests/{id}/budget"] --> VER[("devops.request_budget_history, a new version")]
    VER --> BS
    ADM["GET /v1/requests/{id}/run-admission"] --> AS["BudgetService.admit(): allowed or stopped"]
    AS --> BS
    RUNS --> QS["QualityService: evaluation cases, figures"]
```

1. **Building.** The services are built, from the `budgets` and `quality` sections, over the database: the
   [`CostService`](src/erp_devops/service/spend/cost.py), the [`BudgetService`](src/erp_devops/service/spend/budget.py) and
   the [`QualityService`](src/erp_devops/service/agent/quality.py). The application factory stores them on `app.state`, so
   the `api` layer never imports storage.
2. **Cost of a run.** `CostService` makes a `RunCost` of each run: its cost in US dollars, multiplied by `EUR_PER_USD` (one),
   and rounded to two decimals with `ROUND_HALF_UP`.
3. **Cost of a request.** `request_costs()` makes a `RequestCosts`: the total of its rounded runs, one `KindCost` per kind of
   work with its number of runs and its amount, and each run. `GET /v1/costs/requests/{request_id}` answers it, and a
   request without a run has a total of zero. `GET /v1/costs/requests` pages the requests, the most recently run first, so
   that only the requests of the page are built in full.
4. **Budget.** `PUT /v1/requests/{request_id}/budget` takes the amount in euros, and `BudgetService.set_budget()` appends a
   `RequestBudget` version with the role and the time of the change. The latest version is the one in force.
   `GET /v1/requests/{request_id}/budget` answers `status()`.
5. **Where a request stands.** `status()` divides the spend by the budget, as a share of 100 to two decimals. The state is
   `reached` at 100 per cent or more, `warned` when a threshold of `warning_thresholds_pct` is reached, and `within`
   otherwise. A request with no budget is `within`.
6. **Notices.** `POST /v1/agent-runs` calls `evaluate()` once the run is stored. `evaluate()` raises a `BudgetNotice` for each
   threshold crossed and one for the budget reached. Each notice is stored through the
   [`BudgetRepository`](src/erp_devops/storage/spend/budget.py), which keeps a notice for a request, kind and threshold only
   once, and logs each new one at `WARNING`. A failure of the evaluation is logged and never undoes the recorded run.
   `GET /v1/budget-notices` pages the notices, newest first.
7. **Run admission.** `GET /v1/requests/{request_id}/run-admission?kind=` calls `BudgetService.admit()`, which answers
   `stopped` when the state is `reached` and `allowed` otherwise, in a `RunAdmission`. The turn limit of the kind is its own
   entry of `turn_limits`, else `default_turn_limit`, else none.
8. **Quality.** `GET /v1/quality?from=&to=` ([`quality.py`](src/erp_devops/api/v1/agent/quality.py)) calls
   `QualityService.create()`. It keeps the runs that started from `from`, included, to `to`, excluded, groups them by
   repository and request, and gives each request one evaluation case. The
   [`KpiCalculator`](src/erp_devops/service/agent/kpi_calculator.py) then computes one figure per KPI, overall and per
   kind of work, in a quality report.

### Vulnerability cases

A report that may be a vulnerability is handled as a case of the Cyber Resilience Act (CRA), from the private advisory
on GitHub to the public disclosure ([UC-F25-22](../../docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md),
[FL-F25-06](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md)). The service is
[`VulnerabilityCaseService`](src/erp_devops/service/github/vulnerability_case.py), which keeps the case in its own
versions and calls GitHub for the advisory before it changes the case. The maintainers take each step, in this order:

```mermaid
stateDiagram-v2
  [*] --> Reported: report, private advisory filed
  Reported --> Confirmed: confirmation
  Reported --> Closed: closure, reporter told
  Confirmed --> Fixed: fix released, reporter told
  Fixed --> Disclosed: disclosure, advisory published
  Closed --> [*]
  Disclosed --> [*]
```

- **Report.** The maintainer records the advisory, the severity and whether the flaw is actively exploited. The case
  starts as *reported*.
- **Confirm or close.** A confirmed case is dated, and an exploited one has its exploitation dated too. A case that is
  not a vulnerability is closed: its advisory is closed on GitHub, and the reporter is told. A closed case is never
  changed again.
- **Fix.** The fix is recorded with its release, its time and the failing test written first
  ([BR-F25-08](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)). The
  reporter is told.
- **Disclose.** A case with no fix is refused, so that no flaw is published before its fix
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)).
  A fixed case has its advisory published on GitHub, and the reporter is told.

Every change appends one version with its time and its author, and a case is never deleted. The author is the role of
the caller, read from the role header and never from the body.

#### Reporting deadlines

[BR-F25-15](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)
sets four deadlines. The service computes each one from the dates of the case:

| Deadline | Due | Met when |
| --- | --- | --- |
| Early warning | 24 hours after the exploitation is known | the report is recorded as sent |
| Notification | 72 hours after the exploitation is known | the report is recorded as sent |
| Final report | 14 days after the fix is released, for an exploited case | the report is recorded as sent |
| Disclosure | 90 days after the confirmation (`disclosure_delay_days`) | the case is disclosed |

The early warning, the notification and the final report are reports to the EU single reporting platform. **The EU
platform is not called**: a report is recorded as sent, with its date, once a maintainer has sent it by hand, and it
is refused when it is not due or was already sent. A case that is not exploited has no report to send.

#### Routes and rights

[`router`](src/erp_devops/api/v1/github/vulnerability_case.py) of the vulnerability cases serves the ten routes under
`/v1/vulnerability-cases`. The role is read from the `X-SimpleERP-Role` header by the
[role guard](src/erp_devops/api/middlewares/role.py).

| Route | Who may call it | Does |
| --- | --- | --- |
| `POST /v1/vulnerability-cases` | maintainer | Reports one case, with 201 |
| `GET /v1/vulnerability-cases` | maintainer, hosting engineer | Pages the cases, filtered by view, state, severity, exploitation or advisory |
| `GET /v1/vulnerability-cases/{advisory}` | maintainer, hosting engineer | Gives one case |
| `GET /v1/vulnerability-cases/{advisory}/history` | maintainer, hosting engineer | Gives every version of one case |
| `PATCH /v1/vulnerability-cases/{advisory}` | maintainer | Changes the severity or the exploitation |
| `POST /v1/vulnerability-cases/{advisory}/confirmation` | maintainer | Confirms a reported case |
| `POST /v1/vulnerability-cases/{advisory}/closure` | maintainer | Closes a reported case that is not a vulnerability |
| `POST /v1/vulnerability-cases/{advisory}/reports/{deadline}` | maintainer | Records one CRA report as sent |
| `POST /v1/vulnerability-cases/{advisory}/fix` | maintainer | Records the fix of a confirmed case |
| `POST /v1/vulnerability-cases/{advisory}/disclosure` | maintainer | Discloses a fixed case and publishes its advisory |

A body that names its author (`changed_by`) is refused with 422. The hosting engineer reads the cases to deploy the
fix, and changes none of them.

#### Deadline alerts

[`VulnerabilityDeadlineAlertJob`](src/erp_devops/service/jobs/vulnerability_deadline_alert_job.py) runs beside the
application. [`AppLifespan`](src/erp_devops/api/lifespan.py) initialises it at the start and closes it at the stop, and
[`api/app.py`](src/erp_devops/api/app.py) builds it with `VulnerabilityDeadlineAlertJobFactory`. Every
`alert_interval_s` seconds it records, for each confirmed, fixed or disclosed case, a notice to the maintainers for each
deadline not yet met whose alert window has started, that is `alert_before_h` hours before the due time. A deadline
already alerted is not alerted again. A failed pass logs a warning, and the next pass runs.

```mermaid
sequenceDiagram
  participant J as Deadline alert job
  participant S as VulnerabilityCaseService
  participant R as Case and notice tables
  loop every alert_interval_s
    J->>S: alert_deadlines()
    S->>R: read the cases and the notices
    S->>R: record one notice per new deadline alert
    S-->>J: the new notices
  end
```

The notices are rows of the `devops` schema, and nothing sends them yet.

#### GitHub advisory

The private advisory of a case is filed on GitHub when the case is reported, and moved by the service: it is **closed**
when the case is closed, and **published** when the case is disclosed. Each GitHub call is tried twice when GitHub does
not answer, and a refusal is never tried again. A call that still fails leaves the case unchanged, and the route
answers with the advisory error.

### Assistant tools and the A2A agent

The in-app assistant and other agents reach the actions of this service through two doors on the same application: an
MCP server at `/assistant/mcp` and an A2A agent at `/a2a`. Both answer from one catalogue, and both go through one
[`ToolRunner`](src/erp_devops/api/ai/tool/runner.py), so the rights of a call are decided in one place (BR-F3-34,
[D411](../../docs/specs/06-decisions/technical/d411-mcp-server-and-client.md),
[D412](../../docs/specs/06-decisions/technical/d412-a2a-agents.md)).

```mermaid
flowchart LR
    MCP["MCP client at /assistant/mcp"] --> AMS["AssistantMcpServer, a McpServer"]
    A2A["A2A client at /a2a"] --> AA["A2aAgent, a MountedApp"]
    AMS --> RUN["ToolRunner.invoke()"]
    AA --> RUN
    CAT["conf/catalogs/assistant-tools.yaml"] --> RUN
    OAS["OpenAPI document of the application"] --> RUN
    RUN --> ROLE{"Role of the caller allowed?"}
    ROLE -- "no" --> REF["refused"]
    ROLE -- "yes, read tool" --> API["HTTP call in process, through the same endpoint"]
    ROLE -- "yes, write tool, not confirmed" --> CONF["confirmation needed"]
    ROLE -- "yes, write tool, confirmed" --> API
    API --> OUT["AssistantToolOutcome"]
```

1. **One catalogue.** [`conf/catalogs/assistant-tools.yaml`](conf/catalogs/assistant-tools.yaml) lists each action of the
   service as a tool: its name, its `method` and `path`, the `roles` that may call it and its `effect`. The operations
   left out, such as the health check, are listed under `excluded`. The catalogue is read as an `AssistantToolCatalog`
   from `erp_models`, so that the tools of a role are known before any call.
2. **Generated from OpenAPI.** The description and the input schema of each tool are built from the OpenAPI document of
   the application (`/openapi.json`), by [`ToolRunner`](src/erp_devops/api/ai/tool/runner.py): the path and
   query parameters, and the JSON body, with its component schemas copied under `$defs`. A tool therefore cannot drift
   from the endpoint it calls.
3. **Within the caller's roles.** [`AssistantMcpServer`](src/erp_devops/api/ai/mcp/assistant.py)
   lists to a caller only the tools its role may call. The role is read from the `X-SimpleERP-Role` header and the
   company from `X-SimpleERP-Company`, never from a tool's arguments. The same two headers are sent on the in-process
   call, so the endpoints' own role guards and company checks still apply.
4. **Read tools run directly.** A tool whose `effect` is `read` is served at once.
5. **Write tools are confirmed.** A `write` or `irreversible` tool answers `confirmation-needed`, with the text of what it
   will do, until the caller confirms it, with `confirmed` set on the call or the `confirmed` argument. The MCP server
   marks each tool with `readOnlyHint` and `destructiveHint` from its effect. Nothing is written before the confirmation.
6. **Outcomes.** A call ends as `served`, `confirmation-needed`, `refused` (unknown tool or role, `401`, `403` or `404`),
   `invalid` (`400`, `409` or `422`) or `failed`. The MCP server returns the first two as content and raises a tool error
   for the others. The A2A agent maps them to task states: `completed`, `input-required`, `rejected` or `failed`.
7. **MCP server.** [`AssistantMcpServer`](src/erp_devops/api/ai/mcp/assistant.py) is a
   stateless Streamable HTTP server, built on the `McpServer` base of
   [`api/ai/mcp/`](src/erp_devops/api/ai/mcp/). Its `call_tool` is the one method the base requires,
   and its session manager runs in the application's lifespan.
8. **A2A agent.** [`A2aAgent`](src/erp_devops/api/ai/a2a/agent.py) is a Starlette application on the `MountedApp`
   base of [`api/ai/bases/`](src/erp_devops/api/ai/bases/). Its agent card is served at
   `/a2a/.well-known/agent-card.json`, and its one JSON-RPC method, `message/send`, reads the skill and the arguments from
   the first data part of the message. The task runs with the caller's role and company headers, and the same
   confirmation applies: a write that is not confirmed answers `input-required`.
9. **Mounting.** [`AppFactory.build()`](src/erp_devops/api/app.py) mounts the copy server at `/mcp`, the assistant server at
   `/assistant/mcp` and the A2A agent at `/a2a`, and the [`AppLifespan`](src/erp_devops/api/lifespan.py) enters the
   lifespan of each mounted application. A `MountedApp` returns its application from `asgi_app()` and may override
   `lifespan()`. Its `McpServer` subclass answers each tool through `call_tool()`.

The rule that every capability is reachable from the assistant is
[BR-F3-34](../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md),
and the use case of a customer asking about their requests is
[UC-F25-20](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md).
The design of both doors is in [MCP](../../docs/technical/interfaces/mcp.md) and [A2A](../../docs/technical/interfaces/a2a.md).

### Request context and logs

Each HTTP request is bound to a request context, and each line the service logs carries it. The context and the
JSON formatter are written in this package, and not in the shared logging library, because the closed service links
no AGPL library but `erp_models` (D388).

```mermaid
flowchart LR
    caller[Caller or assistant tool] -->|X-Request-ID| MW[RequestContextMiddleware]
    MW --> CTX[(LogContext: company, request, feature, endpoint)]
    MW --> APP[Route, service and repository]
    APP --> LOG[logger, INFO per case]
    CTX --> F[LogContextFilter]
    F --> FMT[JsonLinesFormatter]
    FMT --> JL[(logs/devops.jsonl)]
    F --> CON[console and logs/devops.log]
```

1. **Request identifier.** [`RequestContextMiddleware`](src/erp_devops/api/middlewares/context.py)
   keeps the `X-Request-ID` of the caller when it matches the accepted pattern, and otherwise makes a new one. A
   refused header is never logged.
2. **Company, feature and endpoint.** The same middleware reads the `X-SimpleERP-Company` header, and finds the
   route of the request to name its feature (its first tag) and its endpoint.
   [`LogContext`](src/erp_devops/utils/log_context/context.py) binds the four tags to the task that answers, in a
   `ContextVar`, so two requests running at once never see each other's tags.
3. **The answer.** The application receives a copy of the request whose only `X-Request-ID` is the bound
   identifier, and the response carries the same header. The tool runner of the assistant
   ([`runner.py`](src/erp_devops/api/ai/tool/runner.py)) sends the bound identifier in the
   `X-Request-ID` header of each call it makes in-process, so the lines of a tool call share the request of the
   chat turn that asked for it.
4. **Every line.** [`LogContextFilter`](src/erp_devops/utils/log_context/filter.py) puts `service`,
   `company`, `request`, `feature` and `endpoint` on each record, and
   [`JsonLinesFormatter`](src/erp_devops/utils/json_lines_formatter/formatter.py) writes the time, the level,
   the logger, the message, those five fields and any exception, as one JSON line.
5. **The files.** [`conf/logger.yaml`](conf/logger.yaml) writes the JSON lines to `logs/devops.jsonl`, beside the
   coloured console and `logs/devops.log`. Both files rotate at 5 MB and keep five backups.
6. **Following one request.** Every entry point logs a `Start` line at `INFO` before it does its work, and every case
   a service decides logs at `INFO` (D589). To follow a request, filter the file on its identifier:

   ```bash
   jq 'select(.request == "<request id>")' logs/devops.jsonl
   ```

   A line outside a request has `-` in its `company`, `request`, `feature` and `endpoint` fields.

### Database

Every record of the service is in one PostgreSQL database, `devops`, and nothing is kept in a file: the database gives
the records their transactions, their constraints and their indexes ([D593](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md),
on [D409](../../docs/specs/06-decisions/technical/d409-storage-choices.md)). The tables are described in
[the DevOps database](../../docs/specs/03-technical/data-model/devops-database.md) page, which the code is checked against
([D596](../../docs/specs/06-decisions/technical/d596-one-data-model-enforced-by-the-repositories.md)).

The database has two schemas and three users:

| Schema | Holds | Service user (`devops-service`) | Loader user (`devops-loader`) |
| --- | --- | --- | --- |
| `devops` | What the service writes: the requests, the tickets, the runs, the budgets, the copies and the audit trail | The rights given with each table, from read to delete | None |
| `source` | The data of the hosted companies, from which the masked copies are made | Read | Read, add, change and delete |

The owner (`devops-owner`) creates the schemas and the tables, runs the migrations and deletes what a retention ends, and
no other code uses it. The history and audit tables give the service no right to change a row.

```mermaid
flowchart LR
    Start["uvicorn starts AppFactory.create()"] --> Job["DatabaseJob.initialize()"]
    Job -->|"owner connection"| Mig["Migrator of common-storage-lib: alembic revisions, one transaction"]
    Mig --> Own[("devops and source schemas")]
    Job -->|"then, once the owner's connection is closed"| Pool["Database: pooled connection of devops-service"]
    Pool --> Services["services and repositories of the request"]
    Services --> Own
```

1. **Configuration.** The `database` section of [`conf/app.yaml`](conf/app.yaml) names the database (`devops`) and its
   host. The other settings, the port, the three users, the keys of their passwords and the pool, are in
   [`conf/databases.yaml`](../shared/common-storage-lib/conf/databases.yaml) of the common storage library, which the image
   copies beside `conf/app.yaml`. The deployment overrides the host and the name with the `ERP__DATABASE__<FIELD>`
   environment variables, as the Compose profile does (see [Configuration](#configuration)).
2. **Migrations at startup.** [`DatabaseJob`](src/erp_devops/service/jobs/database_job.py) is the first job of the
   [lifespan](src/erp_devops/api/lifespan.py). It connects as the owner, reads the owner's password from the secret store,
   and runs the revisions of the library's [`migrations/devops/`](../shared/common-storage-lib/src/common_storage_lib/migrations/devops/)
   through its [`Migrator`](../shared/common-storage-lib/src/common_storage_lib/database/migrator.py), with Alembic run from
   the code: there is no `env.py` and no command line. The revisions create the two schemas, the tables, their indexes and
   the rights of the two users. An advisory lock lets one migration run at a time, and the migrations commit together, once
   they all apply.
3. **The service pool.** Once the owner's connection is closed, the job opens the pool of the service user
   ([`Database`](src/erp_devops/storage/bases/database.py)), which reads the service password without its line break and
   keeps it in no field. The open transaction of each task is kept in a `ContextVar`, so two tasks never share a
   connection. A connection that cannot be reached or does not answer raises
   [`SEDatabaseNotAnsweringError`](../shared/common-storage-lib/src/common_storage_lib/database/exceptions/database_errors.py),
   and a refused statement raises `SEDatabaseRefusedError`, both logged before they are raised.
4. **Tables.** The SQLAlchemy tables of both schemas are in the common storage library, under
   [`tables/devops/`](../shared/common-storage-lib/src/common_storage_lib/tables/devops/). The repositories of this service
   read and write them through the library, and no table is declared in `erp_devops`. The service's data never goes to a
   file ([D601](../../docs/specs/06-decisions/technical/d601-common-storage-lib-and-no-json-in-postgresql.md)).
5. **Testing.** The tests start their own PostgreSQL, as described in [Testing](#testing).

### Lifecycle

The runnables of the closed service are in [`service/runnables/`](src/erp_devops/service/runnables/), apart from the AGPL
`erp_lifecycle`, so that no AGPL code is linked into this service (D388). They are three parts:

- [`Runnable`](src/erp_devops/service/runnables/runnable.py), a synchronous job with `initialize`, `run` and `close`, and
  `execute` that calls the three and closes whatever happens, on the [`BaseRunnable`](src/erp_devops/service/runnables/base_runnable.py);
- [`AsyncRunnable`](src/erp_devops/service/runnables/async_runnable.py), the same three steps as coroutines;
- [`RunnableFactory`](src/erp_devops/service/factories/runnable.py), the abstract factory whose `create()` builds a
  runnable, with its concrete factories in [`service/factories/`](src/erp_devops/service/factories/). The jobs are in
  [`service/jobs/`](src/erp_devops/service/jobs/).

Their inputs go to the constructor and their results are read from attributes afterwards.

### Request status, notice and vote flow

The status of a request is computed from the events GitHub sends about it: an issue opened, a label, a milestone, a close and a release published.
[`RequestStatusService.record`](src/erp_devops/service/request/status.py) reads each event, moves the request to the
status it implies, and checks the move against the allowed transitions of the service (`TRANSITIONS`). Every change is
written as a new status record, so the history of a request stays in the file.

```mermaid
flowchart LR
    GH[GitHub event] --> REC[record_event, maintainers only]
    REC --> SVC[RequestStatusService.record]
    SVC --> ST[(request statuses)]
    SVC --> NT[(notices: app and email, AI disclosed)]
    SVC --> WH[(webhook outbox: status changed)]
    ST --> READ[statuses and notices of the company]
    VOTE[votes on declined requests] --> VS[RequestVoteService]
    VS --> ST
```

1. **Statuses.** [`RequestStatusService.record`](src/erp_devops/service/request/status.py) maps each event to a status
   (E-F25-09), and ignores the events it does not map:
   - an issue opened gives `RECEIVED`;
   - a label equal to the configured studied label gives `STUDIED`;
   - a release milestone gives `PLANNED`, with the release it names;
   - an issue closed as not planned, with a reason, gives `DECLINED`; without a reason, it is refused;
   - a published release ships every request planned for that release, which gives `SHIPPED`.

   A declined request stays public, and its votes are counted per company (BR-F25-17). Each change is checked against
   the allowed transitions (`TRANSITIONS`), and is written as a new status record, so the history of a request stays in
   the file.
2. **Notices.** Each status change writes one notice per reporter and per channel, the in-app notice and the email, each
   with the plain words of [`conf/catalogs/request-notices.yaml`](conf/catalogs/request-notices.yaml). The email is written
   to the notices outbox file (`notices_path`) and nothing sends it yet. Every notice says
   that an AI wrote it, as the catalogue's `ai_disclosure` text does (BR-F25-09, UC-F25-14, UC-F25-15).
3. **Webhook outbox.** Each status change writes one "request status changed" webhook per reporting company, to the
   file set by `webhooks_path`, so that another service can relay it through the outbox (integrations page, Webhooks).
4. **Feature factory.** A need that is specific to one company is declined with a factory offer (BR-F25-10,
   UC-F25-16). The offer writes a declined status change, then one offer notice per reporter and per channel. The
   request is not built here.
5. **Votes.** The declined requests are listed publicly, anonymised. A company votes on a request through
   [`RequestVoteService`](src/erp_devops/service/request/vote.py). When the counted votes pass `vote_threshold` (25 by default),
   a declined request, already public, is studied again: the vote that passes it calls
   `RequestStatusService.study_again`, and its reporters and voters are told (BR-F25-17, E-F25-14, UC-F25-24).

The rules that the routes apply to these records are in [Usage](#-usage).

### Customer follow-up, ratings and the factory offer

The customer's side of a request is served by the routes of the request statuses and of the votes. A company reads and
acts on its own requests only: each service call first checks that the company reported the request
(`_owned`), and a request of another company is answered as not found.

```mermaid
flowchart LR
    APP[Customer app] -->|GET statuses, S-F25-L09| ST_LIST[statuses page]
    APP -->|GET and POST comments| CMT[comments]
    APP -->|PUT rating, owner| RAT[rating]
    APP -->|GET factory offer| OFR[factory offer]
    APP -->|POST factory offer choice, owner| CHO[offer choice]
    APP -->|GET votes, S-F25-L14| VOTES[votes page]
    AI[AI assistant tools] --> CMT
    AI --> RAT
    AI --> OFR
    AI --> CHO
    AI --> VOTES
    ST_LIST & CMT & RAT & OFR & CHO & VOTES --> SVC[RequestStatusService and RequestVoteService]
    SVC --> REPO[(status, comment, rating, offer choice and vote records)]
```

1. **Statuses page.** [`statuses`](src/erp_devops/api/v1/request/status.py) pages the requests of the company with their
   status for owners and administrators. It takes a cursor, a limit, a saved view (`view`), a state and a status
   (`status`), which are the views and the filters of the list of [S-F25-L09](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md).
   The facets of that screen are counted on the rows it shows.
2. **Comments.** [`list_comments`](src/erp_devops/service/request/status.py) and
   [`add_comment`](src/erp_devops/service/request/status.py) read and keep a company's comments on one of its requests,
   oldest first. A posting is checked by [`CommentPosting`](../models/src/erp_models/schema/requests/request/request/comment_posting.py)
   (UC-F25-14).
3. **Rating.** [`rate`](src/erp_devops/service/request/status.py) keeps the owner's rating of a shipped request, from 1
   to 5 (UC-F25-15). It reads the last status first and refuses a request that is not shipped. The route is
   [`rate`](src/erp_devops/api/v1/request/status.py) with the owner's role only.
4. **Factory offer.** [`get_factory_offer`](src/erp_devops/service/request/status.py) gives the newest offer notice of the
   company with its choice, and [`choose_factory_offer`](src/erp_devops/service/request/status.py) records the owner's
   choice once (UC-F25-16, BR-F25-10). The choice changes no status and writes no link to the feature factory, which
   comes in P11.
5. **Votes page.** [`RequestVoteService.list_company`](src/erp_devops/service/request/vote.py) pages the votes of the
   company for [S-F25-L14](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md). Its views
   are `all`, `open-counted` (the counted votes) and `recently-changed`, and its filters are the state, the request and
   the company. The public list of declined requests stays in [`vote.py`](src/erp_devops/api/v1/request/vote.py).
6. **Assistant tools.** Six tools of [`assistant-tools.yaml`](conf/catalogs/assistant-tools.yaml) reach these routes, so
   the assistant can do what the screens do (BR-F3-34): `request-comment-list`, `request-comment-add`,
   `request-rating-give`, `request-factory-offer-get`, `request-factory-offer-choose` and `request-vote-company-list`.
   Each is limited to the roles of its route, and a write is confirmed by the person first.

The records of this flow are shared with the other services: their models are in
[`backend/models`](../models/README.md), with [`RequestComment`](../models/src/erp_models/records/request/comment.py),
[`RequestRating`](../models/src/erp_models/records/request/rating.py) and
[`RequestOfferChoice`](../models/src/erp_models/records/request/offer/choice.py).

## 🕸️ Code graph

![graphify graph of backend/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left out:
each node is a module, a class, a function or a method, each colour a community of code that works together, and a dashed
edge a link graphify inferred rather than read. Its most connected nodes are the `RequestService`, the `BudgetService`,
the `Masker`, the `DevOpsAgentService` and the `UserTicketRepository`. The [graph report](.graphify/GRAPH_REPORT.md)
lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/devops
```

## 📁 Structure

The `api/` layer groups its files by kind of class, as [D600](../../docs/specs/06-decisions/technical/d600-one-layout-for-the-api-layer.md) decides: middlewares, exception handlers, error handlers and the `ai/` agents and tools, beside `app.py`, `dependencies.py`, `lifespan.py` and `v1/`.

```text
devops/
├── Dockerfile                        # Multi-stage image of the service, built from the repository root
├── pyproject.toml                    # The uv package, with the third-party dependencies and erp-models
├── conf/                             # app.yaml (the database name and host, intake, github, triage_targets, copies, budgets, quality, request_status and vulnerability_cases sections), logger.yaml; the database's other settings are in the common storage library's conf/databases.yaml
│   └── catalogs/                     # assistant-tools, error-codes, masking, request-notices, sanitiser-patterns and security-terms
├── src/erp_devops/
│   ├── api/                          # The FastAPI application: routers, dependencies and handlers, no business rule
│   │   ├── app.py                    # AppFactory: create(), served by uvicorn, and build()
│   │   ├── lifespan.py               # AppLifespan: starts and stops the runnables and the MCP session manager
│   │   ├── dependencies.py           # The get_* providers, which read the services from app.state, and get_company
│   │   ├── exception_handlers/       # The handlers that turn a known SE error into its problem+json answer
│   │   │   ├── problem.py            # ProblemHandler: the generic SE errors as problem+json
│   │   │   ├── read.py               # ReadProblemHandler: the read errors of the lists and the reads
│   │   │   ├── run.py                # RunProblemHandler: the errors of a run of an agent
│   │   │   └── operation.py          # OperationProblemHandler: an unsupported operation, answered as a 405
│   │   ├── error_handlers/           # context.py: RequestContextErrorHandler, the handler of an unexpected failure
│   │   ├── middlewares/              # What runs before an endpoint
│   │   │   ├── context.py            # RequestContextMiddleware: the X-Request-ID, company, feature and endpoint of each request
│   │   │   └── role.py               # RoleGuard: the role check of the cost, budget and quality routes (X-SimpleERP-Role)
│   │   ├── ai/                       # The agents and the tools that other agents and assistants call
│   │   │   ├── a2a/agent.py          # A2aAgent: the agent card and the message/send method at /a2a
│   │   │   ├── bases/mounted_app.py  # MountedApp, the base of the applications mounted on the service
│   │   │   ├── mcp/server.py         # McpServer, the base of the MCP servers: call_tool
│   │   │   ├── mcp/assistant.py      # AssistantMcpServer: every catalogued action as an MCP tool at /assistant/mcp
│   │   │   ├── mcp/copy.py           # CopyMcpServer, the five read-only tools of a copy
│   │   │   └── tool/runner.py        # ToolRunner: one call of a tool, within the caller's roles, through the application
│   │   └── v1/                       # The routers of version 1, one folder per service path (D586), each module an APIRouter
│   │       ├── agent/                # devops_agent.py: the runs, the reads and the rights of the agents; quality.py: GET /v1/quality
│   │       ├── copy/                 # copy.py: POST /v1/copies, its summary and its mcp-config
│   │       ├── github/               # vulnerability_case.py: the vulnerability cases; user/feature.py and user/ticket/ticket.py: the USER features and tickets
│   │       ├── platform/             # audit.py: GET /v1/audit; health.py: GET /v1/health
│   │       ├── request/              # request.py: the bug or feature requests and their triage; status.py: the statuses, the notices, the comments, the rating and the factory offer; vote.py: the public declined list and the votes of a company
│   │       └── spend/                # budget.py: the budgets, run admission and the notices; cost.py: GET /v1/costs/requests and /v1/costs/requests/{request_id}
│   ├── service/                      # The business rules, one folder per entity or domain, each with its SE errors in exceptions/
│   │   ├── bases/                    # BaseService, PagedService (with its list helpers), UserIssueService and AuditingService: the bases of the services
│   │   ├── agent/                    # DevOpsAgentService, EvaluationSetBuilder, KpiCalculator and Quality
│   │   ├── copy/                     # CopyService and Masker: the masked copies and their reads
│   │   ├── exceptions/               # read_errors.py: the read errors shared by the services
│   │   ├── factories/                # RunnableFactory (abstract) and CopyRefreshJobFactory (concrete)
│   │   ├── github/user/              # UserFeatureService and UserTicketService, with the ticket in ticket/
│   │   ├── jobs/                     # CopyRefreshJob: the company-bound refresh of a copy; DatabaseJob: the migrations, then the pool; the deadline alert job
│   │   ├── platform/                 # AuditService, ConfigurationService, HealthService and LogService, with their exceptions/; utils/guard.py: HealthDataGuard, which refuses the copy of a health-data company that is not certified
│   │   ├── request/                  # RequestService, with its triage and its intake and screenshot errors, RequestStatusService and RequestVoteService
│   │   ├── runnables/                # Runnable, AsyncRunnable and BaseRunnable: initialize, run, close
│   │   └── spend/                    # BudgetService and CostService, with their exceptions/
│   ├── storage/                      # Reading and writing data, one folder per domain, each with its SE errors in exceptions/
│   │   ├── bases/                    # BaseRepository, SqlRepository and Database: the bases of the repositories and the pooled PostgreSQL connection; internals/options.py: RepositoryOptions, the typed options
│   │   ├── agent/                    # DevOpsAgentRepository: one record per run, and the rights
│   │   ├── copy/                     # CopyRepository and CompanySourceRepository: the masked copies and the source of each company
│   │   ├── exceptions/               # github_errors.py and secret_errors.py: the families several entities share
│   │   ├── github/                   # VulnerabilityRepository, and the user ticket calls to GitHub in user/ticket/
│   │   ├── platform/                 # AuditRepository and ConfigurationRepository, with their exceptions/
│   │   ├── request/                  # RequestRepository, the intake records, RequestStatusRepository and RequestVoteRepository; internals/ holds the option TypedDicts and the enums of each entity (request/, status/, vote/)
│   │   └── spend/                    # BudgetRepository, with its notice and request errors; internals/budget/ holds the option TypedDicts of its list and read operations
│   └── utils/                        # Shared helpers of the layers, with no business rule
│       ├── clock/                    # clock.py: Clock, the given clock or the system time in UTC
│       ├── json_lines_formatter/     # JsonLinesFormatter: one record as one JSON line of logs/devops.jsonl
│       ├── log_context/              # LogContext and LogContextFilter: the tags of the request being answered
│       └── entities/                 # operations.py: create, update, delete, list and _unsupported()
└── tests/                            # Mirrors src/erp_devops/, and boundary/ checks the open-core boundary
```

## 🚀 Usage

From the folder of the service, uvicorn serves its application factory:

```bash
cd backend/devops
uv run --package devops uvicorn --factory erp_devops.api.app:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

Every endpoint returns a Pydantic model of [`erp_models`](../models/README.md), or a list of one, as
[D587](../../docs/specs/06-decisions/technical/d587-endpoints-return-pydantic-models.md) requires: no endpoint returns a
dictionary, a `JsonValue` or a `JSONResponse`. Each response schema is therefore typed in the OpenAPI document that the
application serves at `/openapi.json`. A route that answers with no body, such as the withdrawal of a vote, returns
`204 No Content` and nothing else. A route whose status depends on the outcome sets it on an injected response, and lists
that other status with its model in its decorator's `responses=`: `POST /v1/agent-runs/reads` answers `200` with its
audit entry when the read is allowed, and sets `403` on that same response when it is refused. The problem answers, such
as `404` and `409`, come from the exception handlers, as `application/problem+json`.

The agent routes answer under `/v1`:

| Route | Does |
| --- | --- |
| `POST /v1/agent-runs` | Records one agent run, `201 Created` |
| `GET /v1/agent-runs?request=` | Lists the runs of one request |
| `GET /v1/agent-runs/{run_id}` | Gives one run |
| `POST /v1/agent-runs/reads` | Asks for a read, decides it and audits it: `200` when allowed, `403` when refused, with the audit entry |
| `POST /v1/agent-rights` | Grants or revokes one right of the agents |
| `GET /v1/agent-rights?repository=` | Lists the rights in force on one repository |
| `GET /v1/audit` | Gives one page of the audit trail |

The request statuses and the votes answer under `/v1/request-statuses` and `/v1/request-votes`. These routes read the
company from the `X-SimpleERP-Company` header, which a missing or blank value refuses with `403`: the read routes of the
statuses (`GET /v1/request-statuses`, `GET /v1/request-statuses/{request_id}` and `GET /v1/request-statuses/notices`)
and the three vote routes. The two maintainer routes, `POST /v1/request-statuses/github-events` and
`POST /v1/request-statuses/{request_id}/factory-offer`, take no company. The roles are named in
the `X-SimpleERP-Role` header: the maintainer records the events and offers the factory, an owner or an administrator
reads the statuses and the notices, and the votes are open to the owner and the administrator.

| Route | Does |
| --- | --- |
| `POST /v1/request-statuses/github-events` | Records one GitHub event on a request (maintainer) |
| `GET /v1/request-statuses/notices` | Pages the in-app notices of the company (owner, administrator) |
| `GET /v1/request-statuses` | Pages the requests of the company with their status (owner, administrator) |
| `GET /v1/request-statuses/{request_id}` | Gives the status of one request of the company (owner, administrator) |
| `POST /v1/request-statuses/{request_id}/factory-offer` | Declines a need of one company and offers the feature factory, `201 Created` (maintainer) |
| `GET /v1/request-votes/public` | Pages the declined requests that stay public as votes (owner, administrator) |
| `POST /v1/request-votes` | Votes on a declined request, `201 Created` (owner, administrator) |
| `DELETE /v1/request-votes/{request_id}` | Withdraws the vote of the company on a declined request, `204 No Content` with no body (owner, administrator) |

The masked copies answer under `/v1/copies`, and the MCP server of the copies is mounted at `/mcp`:

| Route | Does |
| --- | --- |
| `POST /v1/copies` | Refreshes the copy of one company for one run: `200` with its summary, `404` when the company has no source, `409` when the run is bound to another company, `422` for an invalid body, `502` when the copy cannot be made |
| `GET /v1/copies/{run_id}` | Gives the summary of the copy of a run, or `404` |
| `GET /v1/copies/{run_id}/mcp-config` | Gives the file `claude --mcp-config` reads, or `409` while the copy is not ready |
| `mcp/` under the base address | The MCP endpoint of the copies, with the header `X-SimpleERP-Run` and the five read tools |

To give an agent its copy, save the configuration and start the agent with it:

```bash
curl http://localhost:8000/v1/copies/<run_id>/mcp-config > mcp.json
claude --mcp-config mcp.json
```

The costs, the budgets and the quality figures answer under their own routes. The caller names its role in the
`X-SimpleERP-Role` header: the maintainer, the hosting engineer or an owner. An owner only reads the costs and the budgets,
a caller of any other role is refused with `403`, and the quality figures are the maintainer's alone.

| Route | Does |
| --- | --- |
| `GET /v1/costs/requests?page=&size=` | Pages the costs of the requests, the most recently run first |
| `GET /v1/costs/requests/{request_id}` | Gives the costs of one request: its total, its lines per kind of work and its runs |
| `PUT /v1/requests/{request_id}/budget` | Sets the budget of a request in euros, as a new version |
| `GET /v1/requests/{request_id}/budget` | Gives where a request stands against its budget |
| `GET /v1/requests/{request_id}/run-admission?kind=` | Decides whether the next run of a kind of work may start |
| `GET /v1/budget-notices?page=&size=` | Pages the notices to the maintainers, newest first |
| `GET /v1/quality?from=&to=` | Gives the quality figures of a period, `from` included and `to` excluded |

The image is built from the repository root, as every service's is:

```bash
docker build -f backend/devops/Dockerfile -t simpleerp-devops .
```

The service runs with its database in the one Compose file, [`infra/compose/compose.yaml`](../../infra/compose/compose.yaml),
under the `devops` profile. The profile starts `devops-database`, a PostgreSQL 18 container with its three users created
by [`create-users.sh`](../../infra/helm/charts/devops/files/create-users.sh), and then `devops`, which waits for the database
to be healthy, runs the migrations and serves the API on the loopback address. The password files are created first, as
[`infra/compose/README.md`](../../infra/compose/README.md) says:

```bash
ERP_IMAGE_TAG=<commit sha> docker compose -f infra/compose/compose.yaml --profile devops up -d --wait
curl http://127.0.0.1:8002/v1/health
```

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) writes out the `database` section (the name and host of the PostgreSQL database), the `intake` section (the settings of the intake), the `github` section (the
GitHub App's connection) and the `triage_targets` section (the target times of each severity), with every default written
out. The host and the port are uvicorn's options, never the service's. The settings are modelled in `erp_models`: the
intake's health sectors and the HDS certification of the model path, and the GitHub App's connection. Logging is set in
[`conf/logger.yaml`](conf/logger.yaml): a coloured console and a coloured rotating file in `logs/`. Secrets, such as the
GitHub App key and the database passwords, come from a secret store and never from this file.

The `database` section holds `name` (`devops`) and `host` (`null`, which the deployment sets). The rest of the database
is in [`conf/databases.yaml`](../shared/common-storage-lib/conf/databases.yaml) of the common storage library, under its
`devops` entry and its `common` settings: the port, the three user names (`devops-owner`, `devops-service` and
`devops-loader`), the keys of the password entries (`database/owner-password` and `database/service-password`), and the
pool. Each field of the section is overridden by an environment variable `ERP__DATABASE__<FIELD>`, in upper case, as
`ERP__DATABASE__HOST` and `ERP__DATABASE__NAME` set by the Compose profile. The password entries are never values: a key
names a file of the secret store, read at the start.

The `request_status` section sets the vote threshold (`vote_threshold`, 25 by default), the `studied_label` that marks a
request studied, and `notice_catalog_path`, which points at [`conf/catalogs/request-notices.yaml`](conf/catalogs/request-notices.yaml), whose texts are the plain words of the
notices and whose `ai_disclosure` is the sentence that says an AI wrote them. The statuses, the notices, the webhooks and the votes are rows of the `devops` schema, not files.

**Logging.** The service logs to the coloured console, to `logs/devops.log` and, as one JSON line per record, to
`logs/devops.jsonl`. The two files rotate at 5 MB and keep five backups each. The root level is `DEBUG`, so every level is written by default, and `asyncio` is kept at `WARNING`. The levels
mean:

| Level | What it holds |
| --- | --- |
| `DEBUG` | Decisions and small steps, such as a query sent or a route chosen |
| `INFO` | What was actually done: each entry point starts with a `Start` line, each case leaves one line, and the start and the stop of the service are logged |
| `WARNING` | A degraded result the service recovers from, such as a budget notice stored and logged |
| `ERROR` | A failure, written just before it is raised |

Each request leaves its `Start` line from its endpoint, and every line carries the request identifier (see
[Request context and logs](#request-context-and-logs)). No secret is logged: where an error might quote one, the log
names only its type. The GitHub App key and the other secrets never reach a line of the log.

The `triage_targets` section of [`conf/app.yaml`](conf/app.yaml) sets the target times of each severity (BR-F25-14). Each
level has `acknowledge_within_h` (hours, or `null` for no target), `resolve_within_h` (hours, or `null`) and
`resolve_at_next_release`. A level names exactly one resolution: when `resolve_within_h` is given, the default of
`resolve_at_next_release` is `false`, and otherwise `true`. A level with both or neither is refused, and so is an
acknowledgement later than its resolution.

| Severity | `acknowledge_within_h` | `resolve_within_h` | `resolve_at_next_release` |
| --- | --- | --- | --- |
| `critical` | 4 | 48 (2 days) | `false` |
| `high` | 24 | 240 (10 days) | `false` |
| `normal` | 120 (5 days) | `null` | `true` |
| `low` | `null` | `null` | `true` |

The `budgets` section of [`conf/app.yaml`](conf/app.yaml) sets how the budgets warn and stop (D398):

- `warning_thresholds_pct` (`[80]` by default): the percentages of a budget at which a warning is raised. It is a non-empty,
  strictly ascending list of whole numbers above 0 and below 100, since 100 is the stop and is never listed;
- `turn_limits` (`{}` by default): the turn limit of each kind of run, a name mapped to a whole number of at least 1;
- `default_turn_limit` (`null` by default): the turn limit of a kind with none of its own, a whole number of at least 1, or
  `null` for no limit.

The `quality` section of [`conf/app.yaml`](conf/app.yaml) sets `min_runs` (`10` by default), the number of runs below which
a quality figure is not reliable. It is a whole number of at least 1.

The `vulnerability_cases` section of [`conf/app.yaml`](conf/app.yaml) holds the vulnerability case's settings. Each version
of a case and each notice to the reporter is a row of the `devops` schema:

- `disclosure_delay_days` (`90`), the days from the confirmation to the disclosure deadline;
- `alert_before_h` (`12`), the hours before a due time at which its alert starts;
- `alert_interval_s` (`300`), the seconds between two passes of the deadline alert job.

The `copies` section of [`conf/app.yaml`](conf/app.yaml) gives the rules of the masked copies. A company's source is read
from the `source.company_source` table, and each run's copy and every read of it are rows of the `devops` schema:

- `masking_catalog_path` (`conf/catalogs/masking.yaml`), the masking rules;
- `health_data_sectors` (`SC09` by default), the sector codes that hold health data, and `hds_certified_path` (`false`),
  whether the path that makes the copy is certified for health data hosting. With `false`, a company in a health sector is
  held for a person.

The three catalogues of [`conf/catalogs/`](conf/catalogs/) are data, not code:

- [`sanitiser-patterns.yaml`](conf/catalogs/sanitiser-patterns.yaml): the regular expressions removed from a summary before
  it leaves the service (BR-F25-13);
- [`security-terms.yaml`](conf/catalogs/security-terms.yaml): the lower-case terms that make a report a possible
  vulnerability, kept private (BR-F25-12);
- [`masking.yaml`](conf/catalogs/masking.yaml): the fields and the text patterns masked in a copy, by country; `default`
  until the country packs bring their own (BR-F25-01, BR-F25-04). Its country-specific lists come with T11;
- [`error-codes.yaml`](conf/catalogs/error-codes.yaml): the codes of the errors the API answers with, read by the problem
  handlers (D122).

## ✅ Testing

Run the tests from the repository root, one package at a time. The tests mirror the layers: `tests/service/<entity>/`
covers the services of the entities, `tests/storage/<entity>/` the repositories, and `tests/api/` the application, its
handlers and its routers. `tests/boundary/` checks the open-core boundary.

```bash
uv run --package devops pytest backend/devops/tests -n 2
uv run ruff check backend/devops
uv run mypy backend/devops/src
```

The boundary test of [`tests/boundary/`](tests/boundary/) needs the open-source SimpleERP sources, given by
`ERP_AGPL_SOURCES`, or run from inside the repository.

**The tests start their own PostgreSQL.** The tests of the repositories need a real database, not a mock
([`tests/support/postgres/`](tests/support/postgres/)). [`PostgresServer`](tests/support/postgres/postgres_server.py)
starts a throw-away container of the PostgreSQL image that the Compose file pins, with Docker, on a published port of the
loopback address, with its data in memory. It creates the three users with generated passwords and migrates one template
database with the same [`Migrator`](../shared/common-storage-lib/src/common_storage_lib/database/migrator.py) as the service. Each test then copies
that template into a database of its own, so that tests do not share rows, and the container stops when the run ends.
Docker must therefore be running on the machine that runs the tests.

## 📖 Related documentation

- [DevOps](../../docs/technical/operations/devops.md) design page.
- [Repository layout](../../docs/technical/architecture/repository-layout.md) design page and
  [D438 Repository layout](../../docs/specs/06-decisions/technical/d438-repository-layout.md).
- [D581 A service package holds only its layers and utils](../../docs/specs/06-decisions/technical/d581-a-service-package-holds-only-its-layers-and-utils.md)
  and [D578 Every service and repository built like devops](../../docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md).
- [D388 Hosted edition open core](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md) and
  [D415 Supply-chain controls](../../docs/specs/06-decisions/technical/d415-supply-chain-controls.md).
- [Supply chain and licences](../../docs/technical/security/supply-chain-and-licences.md) design page.
- [F25 DevOps agents](../../docs/specs/02-functional/f25-devops-agents/README.md) and the
  [data pages](../../docs/specs/02-functional/f25-devops-agents/data/README.md).
- [UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md) and [UC-F25-19](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), the costs, budgets and quality pages of [F25 DevOps agents](../../docs/specs/02-functional/f25-devops-agents/README.md).
- [BR-F3-34 every capability is reachable from the assistant](../../docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
  and [UC-F25-20 ask the assistant about my requests](../../docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md).
- [D411 MCP server and client](../../docs/specs/06-decisions/technical/d411-mcp-server-and-client.md) and
  [D412 A2A agents](../../docs/specs/06-decisions/technical/d412-a2a-agents.md), with the [MCP](../../docs/technical/interfaces/mcp.md)
  and [A2A](../../docs/technical/interfaces/a2a.md) interface pages.
- [D589 Logs trace every entry and case](../../docs/specs/06-decisions/technical/d589-logs-trace-every-entry-and-case.md),
  [D591 Identifiers are typed, never plain text](../../docs/specs/06-decisions/technical/d591-identifiers-are-typed-never-plain-text.md)
  and [D593 Data in PostgreSQL, never in files](../../docs/specs/06-decisions/technical/d593-data-in-postgresql-never-in-files.md).
- [BR-F25-17 Declined requests stay public as votes](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md).
- [T1.40 ticket](../../docs/tickets/T1.40/TICKET.md), which moved the layers to one service and one repository per entity.

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · closed hosted service, not AGPL-3.0</sub></p>
