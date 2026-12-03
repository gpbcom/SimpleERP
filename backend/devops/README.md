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
> **Status:** the eight services, one per entity (requests, USER tickets, USER features, ticket drafts, triage, health,
> configuration and logs), and their four repositories (requests, USER tickets, vulnerabilities and configuration) are in
> place, on devops's own copies of the service and repository bases (T1.40). The intake API (`POST /v1/intake/requests`),
> the read API under `/v1/intake/`, the health check and the triage service are in place too. The triage has no route or
> repository yet. The screens that send a request come with T1.09, duplicates and the proposal workflow with T1.16, the
> board with T1.24, the vulnerability case with T1.28, and the status follow-up with T1.26, all in phase P1
> ([roadmap](../../docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md)). The agent run records, the agents' rights
> and the audit trail are in place too (T1.12): their routes are `/v1/agent-runs`, `/v1/agent-rights` and `/v1/audit`, and
> they keep their files as set by the `store` section. The masked copy of a reporting company and its MCP server are in
> place too (T1.20, see [masked copies](#masked-copies)). The bug job that reproduces a bug on that copy comes with
> T1.21, the sources of hosted companies come later, and the country-specific lists with T11. The workflow step that
> sends the records comes with T1.04 and
> T1.23. The costs, budgets, turn limits and quality figures are in place (T1.25): their screens come with T1.33, and
> the platform's cost management with P3.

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

Its intake API receives a customer's request from SimpleERP. Who can reach it depends on where the service is deployed,
not on the service itself: the intake, run, right, audit and copy routes check no caller, so the hosted edition's network must keep them to
SimpleERP. Only the cost, budget and quality routes check a caller's role, named in the `X-SimpleERP-Role` header
([D452](../../docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)). It
never answers a request with more than the receipt of the submission: the reference and the status a customer sees.

It is staged in this repository under `backend/devops` because the ticket graph names it there. Its code is
the closed hosted service of [D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md), and it
belongs in a separate private repository, outside this one, as the
[repository layout](../../docs/technical/architecture/repository-layout.md) states. It is laid out as
[D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md) asks.

**Layout ([D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md)).** The service is
moved to `backend/devops/`, and its layers follow the layout after the mega-trends decision: one
[`service/`](src/erp_devops/service/) and one [`storage/`](src/erp_devops/storage/) folder per entity, with a
`<Entity>Service` on `BaseService` and a `<Entity>Repository` on `BaseRepository`. Its models keep one `enums.py` per
model folder and grouped exceptions, `exceptions/<model>_exceptions.py` in the models and `exceptions/<domain>_errors.py`
in each layer. The service keeps its own copies of the bases and of the other shared pieces, because it may not link
AGPL code (D388). Each ticket updates this README and its graph.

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
- **Every agent run is recorded and metered.** Each run leaves one record with the repository, the request it served, the
  turns, the input and output tokens and the cost in US dollars, and the reads and writes it made
  ([E-F25-10](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md),
  [BR-F25-11](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)).
  A run is recorded once: a second record of the same run identifier is refused. Its request's budget is then
  evaluated, as [costs, budgets and quality](#costs-budgets-and-quality) explain.
- **Costs are counted per run, per request and per kind of work.** A run's cost is recorded in US dollars and counted
  as euros one for one, since no exchange rate is specified yet. Each run is rounded to two decimals once, and every
  total is the sum of the rounded runs, so the total, the lines per kind and the runs of a request always agree. The kind
  of work of a run is its workflow ([UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md),
  [E-F25-10](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)). A company needs it to know
  what the agents cost on each request.
- **A request has a money budget that warns, then stops ([D398](../../docs/specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)).**
  A maintainer or the hosting engineer sets it in euros, and each change is kept as a new version with the role that set
  it. The request is warned at each threshold set in configuration, 80 per cent by default, and reached at 100 per cent.
  A request without a budget is always within it. The exception that D398 allows for legal duties is not in this service
  yet.
- **The maintainers are told once of each warning and of each budget reached.** A notice is stored once per request, budget
  amount, kind and threshold, so a run recorded again raises nothing new, a budget the maintainers raise gets its own
  notices, and each new notice is written to the log at `WARNING`. The
  code stores and logs the notice and sends it through no other channel yet
  ([notifications](../../docs/specs/02-functional/f25-devops-agents/notifications.md)).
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
- **The maintainer and the hosting engineer control the rights.** A right is granted or revoked at once, by the
  repository maintainer (U47) or the hosting engineer (U48), and each change is audited
  ([UC-F25-17](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md),
  [D452](../../docs/specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)).
- **Records hold references, never customer data.** A run stores the customer as a reference, never the customer's data.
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
  bases and its own models package in the shape of [D576](../../docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md):
  its enums in `enums.py` and its `SE` exceptions grouped beside them, so that it never depends on the core's models.
  The boundary test of [`tests/boundary/`](tests/boundary/) fails on a copied file, and CI runs it.

- **Agents read a masked copy, never production.** An agent of a run reads only the copy of one reporting company, made
  for that run, never the live namespace of the company ([D442](../../docs/specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md),
  [BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)).
  The copy is masked by the rules of the company's country: personal data, secrets and matching text are replaced, so
  that a bug is reproduced without the customer's data ([BR-F25-01](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)).
  A company in a health sector is never copied: its record is held for a person
  ([BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
  Writes are refused, and every read is audited ([REQ-T09-07](../../docs/specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md)).
  This serves the reproduction of a bug in [UC-F25-08](../../docs/specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md).

## ⚙️ How it works

Every entity has one service, in [`service/<entity>/`](src/erp_devops/service/), and one repository, in
[`storage/<entity>/`](src/erp_devops/storage/). The services of the eight entities are:

| Entity | Service | Repository | Operations answered |
| --- | --- | --- | --- |
| Request | [`RequestService`](src/erp_devops/service/request/request.py) | [`RequestRepository`](src/erp_devops/storage/request/request.py) | `create`, `get`, `list` |
| USER ticket | [`UserTicketService`](src/erp_devops/service/user_ticket/user_ticket.py) | [`UserTicketRepository`](src/erp_devops/storage/user_ticket/user_ticket.py) | `create`, `get`, `list` |
| USER feature | [`UserFeatureService`](src/erp_devops/service/user_feature/user_feature.py) | the USER ticket and request repositories | `get`, `list` |
| Ticket draft | [`TicketDraftService`](src/erp_devops/service/ticket_draft/ticket_draft.py) | the request repository | `get` |
| Triage | [`TriageService`](src/erp_devops/service/triage/triage.py) | none yet | `create` |
| Vulnerability | none (its case comes with T1.28) | [`VulnerabilityRepository`](src/erp_devops/storage/vulnerability/vulnerability.py) | `create`, `read`, `list` |
| Health | [`HealthService`](src/erp_devops/service/health/health.py) | none | `get` |
| Configuration | [`ConfigurationService`](src/erp_devops/service/configuration/configuration.py) | [`ConfigurationRepository`](src/erp_devops/storage/configuration/configuration.py) | `get` |
| Log | [`LogService`](src/erp_devops/service/log/log.py) | none | `configure` at start, then `get` |

The five operations of the bases are `create`, `get`, `update`, `delete` and `list` on a service, and `create`, `read`,
`update`, `delete` and `list` on a repository. An entity that has no meaning for an operation does not implement it: the
base answers it with `_unsupported()`, an `SEOperationNotSupportedError` that the
[`OperationProblemHandler`](src/erp_devops/api/exception_handlers/operation_problem_handler.py) answers as a
`405` problem. A single resource has no key, so it is read with `get(None)`, as the health check, the configuration, the
ticket draft and the logs do.

The bases are devops's own, and are not the `erp_entities` library of [`backend/shared/`](../shared/README.md):

- [`EntityOperations`](src/erp_devops/entities/entity_operations.py) is their abstract parent: it declares `create`,
  `update`, `delete` and `list` and the single `_unsupported()` helper that every unsupported operation raises, so
  that the classes of the layer that share a public name share a base class (D576);
- [`BaseService`](src/erp_devops/entities/services/base.py) and [`BaseRepository`](src/erp_devops/entities/repositories/base.py)
  subclass it and add the fifth operation, `get` and `read`;
- [`NoPayload`](src/erp_devops/models/no_payloads/no_payload.py) is the empty payload of an operation that takes none;
- [`SEOperationNotSupportedError`](src/erp_devops/models/operations/exceptions/operation_errors.py) is the error of the 405, and
  [`OperationProblemHandler`](src/erp_devops/api/exception_handlers/operation_problem_handler.py) its handler.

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
    ROUTE -- "private_advisory" --> ADV["VulnerabilityRepository.create()"]
    ROUTE -- "public_issue" --> ISS["USER feature, USER ticket and their link, through UserTicketRepository"]
    PERSON --> RCPT
    ADV --> RCPT
    ISS --> RCPT
```

1. **Start.** uvicorn calls [`AppFactory.create()`](src/erp_devops/api/app_factory.py), a class method that takes no
   argument. The factory is the only place that reads the working folder's `conf/` files: it configures the logs from
   [`conf/logger.yaml`](conf/logger.yaml) with [`LogService`](src/erp_devops/service/log/log.py), creates the
   log folders, and loads [`conf/app.yaml`](conf/app.yaml) into a
   [`DevopsConfig`](src/erp_devops/models/devops_configs/devops_config.py) through the
   [`ConfigurationService`](src/erp_devops/service/configuration/configuration.py). An invalid file raises before
   any application exists, so uvicorn exits and never listens.
2. **Application.** [`AppFactory.build()`](src/erp_devops/api/app_factory.py) creates the FastAPI application, titled
   `SimpleERP devops`, with [`AppLifespan`](src/erp_devops/api/app_lifespan.py) as its lifespan. It builds the services
   once and stores them on `app.state`, where the `get_*` providers of
   [`api/dependencies.py`](src/erp_devops/api/dependencies.py) hand them to the endpoints through `Depends`. It registers
   the problem handlers of [`api/exception_handlers/`](src/erp_devops/api/exception_handlers/) and includes the routers of
   [`api/v1/`](src/erp_devops/api/v1/), one module per resource, each with its own `/v1` prefix and tag.
3. **Async routers.** Every endpoint is an `async def` that makes one `await` on its service and holds no rule. The
   routers are [`health.py`](src/erp_devops/api/v1/health.py) and,
   [`requests.py`](src/erp_devops/api/v1/requests/requests.py), [`user_features.py`](src/erp_devops/api/v1/user_features/user_features.py)
   and [`user_tickets.py`](src/erp_devops/api/v1/user_tickets/user_tickets.py). An `SE` error propagates out of the endpoint:
   the [`ProblemHandler`](src/erp_devops/api/exception_handlers/problem_handler.py) and the
   [`ReadProblemHandler`](src/erp_devops/api/exception_handlers/read_problem_handler.py), extended by the
   `OperationProblemHandler`, turn each one into its problem answer.
4. **Health.** `GET /v1/health` calls [`HealthService.get(None)`](src/erp_devops/service/health/health.py) and
   answers a [`ServiceHealth`](src/erp_devops/models/service_health/service_health.py) model.
5. **Request to receipt.** `POST /v1/intake/requests` ([`requests.py`](src/erp_devops/api/v1/requests/requests.py)) takes
   an [`IntakeSubmission`](src/erp_devops/models/intake/intake_submission.py) and calls
   [`RequestService.create()`](src/erp_devops/service/request/request.py), which answers the `RequestItem` of the
   submission. The endpoint keeps only its `reference` and its `status`, and answers them as an
   [`IntakeReceipt`](src/erp_devops/models/intake/intake_receipt.py) with `201 Created`. `RequestService.create()`:
   1. loads the record of the submission from the [`RequestRepository`](src/erp_devops/storage/request/request.py)
      and returns its item at once when it is already filed;
   2. otherwise, in `_open()`, masks the screenshot with `_mask()`, chooses the route with the security
      terms of the [`security_terms.yaml`](conf/catalogs/security_terms.yaml) catalogue (health first, then a security
      report) and saves the new [`IntakeRecord`](src/erp_devops/models/intake/intake_record.py);
   3. for `person`, marks the record filed and leaves it to a person;
   4. for `private_advisory`, `_file_advisory()` files a
      [`GithubAdvisoryDraft`](src/erp_devops/models/github/advisories/github_advisory_draft.py) through the
      [`VulnerabilityRepository`](src/erp_devops/storage/vulnerability/vulnerability.py);
   5. for `public_issue`, `_file_issues()` runs `_file_feature()`, `_file_ticket()` and `_file_link()`: the USER feature,
      then its one USER ticket, labelled with a [`UserLabel`](src/erp_devops/models/github/enums.py), with a
      [`GithubIssueDraft`](src/erp_devops/models/github/issues/github_issue_draft.py) whose summary `_sanitise()` has
      cleaned against [`sanitiser_patterns.yaml`](conf/catalogs/sanitiser_patterns.yaml), and then the link between
      them. Each step stores the record again, so a record left half filed resumes at the step it stopped;
   6. every call to GitHub goes through `_call()`, which `_retry()` wraps: a call that does not answer is retried with a
      growing wait, and a refusal is never retried.
6. **Credentials.** The GitHub App key is read from the secret store by the
   [`UserTicketRepository`](src/erp_devops/storage/user_ticket/user_ticket.py) and the
   [`VulnerabilityRepository`](src/erp_devops/storage/vulnerability/vulnerability.py), and never from the
   configuration or the logs.
7. **Read API.** Four routers under `/v1/intake/` answer the lists and reads that the screens of the customer and the
   maintainers show:

   | Route | Answers | Service |
   | --- | --- | --- |
   | `GET /v1/intake/requests` | A [`ListPage`](src/erp_devops/models/list_pages/list_page.py) of [`RequestItem`](src/erp_devops/models/request_items/request_item.py) rows, filtered by company, kind and state | `RequestService.list()` |
   | `GET /v1/intake/requests/{reference}` | One `RequestItem`, or a not-found problem | `RequestService.get()` |
   | `GET /v1/intake/user-features` | A `ListPage` of [`UserFeatureItem`](src/erp_devops/models/user_feature_items/user_feature_item.py) rows | `UserFeatureService.list()` |
   | `GET /v1/intake/user-tickets` | A `ListPage` of [`UserTicketItem`](src/erp_devops/models/user_ticket_items/user_ticket_item.py) rows, filtered by state | `UserTicketService.list()` |
   | `GET /v1/intake/user-tickets/draft` | The next [`TicketDraft`](src/erp_devops/models/ticket_drafts/ticket_draft.py) to file | `TicketDraftService.get(None)` |
   | `GET /v1/intake/user-tickets/{issue}` | One [`UserTicketDetail`](src/erp_devops/models/user_ticket_details/user_ticket_detail.py), with its triage | `UserTicketService.get()` |

   - **Paging.** The list routes take `cursor`, `limit` (1 to 50, the default 50) and `view`, bound with their filters as
     one query model of [`models/request_filters/`](src/erp_devops/models/request_filters/) (`Annotated[RequestFilter, Query()]`),
     which ignores an unknown parameter and keeps each text as it is sent. The view is one of `all`, `needs-attention` or
     `recently-changed`, the first named by the list being the default. Each list service cuts its own rows with its
     cursor helpers, and the `next_cursor` it returns is an opaque base64 offset that only this service decodes. A page
     also carries `total` and the `facets`, the counts of each value of the filter fields, so a screen can show them
     without a second call.
   - **Refusals.** A view the list does not name, a limit out of range and a cursor the service did not give are refused
     with their `SE` errors, answered by the [`read_problem_handler`](src/erp_devops/api/exception_handlers/read_problem_handler.py).
   - **Ticket labels.** The state and the triage of a USER ticket are read from its GitHub labels by the
     `UserTicketService`, never stored a second time.
   - **Not read back.** A security report is listed as private, with no text and no issue, and never gets a draft
     (BR-F25-12, see Business logic).

### Triage

The triage follows a request from the maintainer's confirmed severity to its resolution. It is a service, with its
model and its commands, and no route or storage yet: the API and the repository of the triage come later.

```mermaid
stateDiagram-v2
    direction LR
    [*] --> Triaged: create(triage_creation)
    Triaged --> Acknowledged: acknowledge() while on time
    Triaged --> Late: check() after acknowledge_by
    Acknowledged --> Resolved: resolve()
    Late --> Resolved: resolve()
    Late --> Late: check() stays late
    Resolved --> [*]
```

```mermaid
flowchart LR
    SEV["Severity"] --> TGT["_target_for(): the target of the severity"]
    TGT --> CRE["TriageService.create(), targets counted from now"]
    RNK["rank(), by reach"] --> CRE
    CRE --> LEFT["_time_left(): seconds to each target"]
    LEFT --> CHK["check(): late once a target still applying has passed"]
    CHK --> FLAG["flag_late(): the late triages, to the maintainers"]
```

1. **Priority.** [`TriageService.rank()`](src/erp_devops/service/triage/triage.py) takes the
   [`Reach`](src/erp_devops/models/reach/reach.py) of each ticket, the companies, users and votes it affects, and sorts
   them in that order, widest first. The ticket number breaks a full tie, and the result is a priority from 1 upwards.
2. **Severity and target.** The maintainer confirms the [`Severity`](src/erp_devops/models/triage/enums.py) in a
   [`TriageCreation`](src/erp_devops/models/triage/triage_creation.py). `_target_for()` returns the
   [`TriageTarget`](src/erp_devops/models/triage_targets/triage_target.py) of that severity, read from the
   `triage_targets` section of [`conf/app.yaml`](conf/app.yaml) through
   [`TriageTargetsConfig`](src/erp_devops/models/triage_targets_configs/triage_targets_config.py).
3. **Create.** `TriageService.create()` counts the target times in whole hours from the current time, and builds a
   [`Triage`](src/erp_devops/models/triage/triage.py) at the stage `triaged` and the state `on_time`. The time is read
   from UTC, and a test substitutes its own time.
4. **Time left.** `_time_left()` returns a [`TriageTimeLeft`](src/erp_devops/models/triage/triage_time_left.py) with the
   seconds left to each target that still applies. A negative value means the target has passed, and a resolved triage
   has no time left.
5. **Lateness.** `check()` marks the triage `late` when a target that still applies has passed, and a late triage stays
   late. `flag_late()` keeps the late ones, in the order given, to flag them to the maintainers.
6. **Transitions.** `acknowledge()` moves a triaged request that is on time to `acknowledged`, and `resolve()` moves an
   acknowledged or late request to `resolved`. Any other move raises an `SE` transition error. Each step returns a new
   triage that the [`Triage`](src/erp_devops/models/triage/triage.py) model validates again, so a triage is never
   changed in place.

The enums of the triage are [`TriageStage`](src/erp_devops/models/triage/enums.py) (`triaged`, `acknowledged`,
`resolved`) and [`TriageState`](src/erp_devops/models/triage/enums.py) (`on_time`, `late`), both in the triage's
[`enums.py`](src/erp_devops/models/triage/enums.py).

The models are plain Pydantic classes, each in its own file under [`src/erp_devops/models/`](src/erp_devops/models/).
Each model folder keeps its enums in one `enums.py` and its `SE` exceptions in `exceptions/<model>_exceptions.py`, such as
[`triage_exceptions.py`](src/erp_devops/models/triage/exceptions/triage_exceptions.py). They only load and validate, and
never log.

### Agent runs, rights and audit

The agent layer keeps three append-only files, one JSON line per record: the runs, the rights and the audit trail. Its
three services are an `AgentRunService`, an `AgentRightsService` and an `AuditService`, each on the `BaseService` of
[`entities/`](src/erp_devops/entities/services/base.py) (the `AuditService` through the
[`AuditingService`](src/erp_devops/entities/services/auditing.py) base, which holds the one audit entry builder), and their repositories are on `BaseRepository`. The application
factory stores them on `app.state`, and its routers are mounted under `/v1` beside the intake routers. Nothing here
calls GitHub: the sending of the runs comes later.

```mermaid
flowchart LR
    RUN["POST /v1/agent-runs"] --> RS["AgentRunService.create()"]
    RS --> RR["AgentRunRepository.create()"]
    RS --> AU1["AgentRunService audit helper: run, each read and write"]
    READ["POST /v1/agent-runs/reads"] --> AZ["AgentRunService.authorise()"]
    AZ --> DEC["decide_read(): repository, specifications, masked copy"]
    AZ --> AU2["AgentRunService audit helper: read, allowed or refused"]
    RIGHT["POST /v1/agent-rights"] --> RSV["AgentRightsService.create()"]
    RSV --> RRP["AgentRightRepository.create()"]
    RSV --> AU3["AgentRightsService audit helper: rights change"]
    AU1 --> AUR["AuditRepository.create()"]
    AU2 --> AUR
    AU3 --> AUR
    AUR --> FILES[("runs, rights and audit .jsonl")]
    RR --> FILES
    RRP --> FILES
```

1. **Building.** [`AppFactory.build()`](src/erp_devops/api/app_factory.py) builds the
   [`AuditService`](src/erp_devops/service/audit/audit.py), the
   [`AgentRightsService`](src/erp_devops/service/devops_agent_rights/devops_agent_rights.py) and the
   [`AgentRunService`](src/erp_devops/service/devops_agent_run/devops_agent_run.py), each with the `store` section of the
   configuration, like the intake services take theirs. Each service builds, by default, the repositories it needs on the
   store's paths, and takes them as optional parameters named after the entity, so that `api` never imports `storage`. The
   run and rights services subclass [`AuditingService`](src/erp_devops/entities/services/auditing.py), which holds their
   `audit` repository and the single `_record()` helper that writes an audit entry with its identifier and its time.
2. **Files.** Each repository ([`AgentRunRepository`](src/erp_devops/storage/devops_agent_run/devops_agent_run.py),
   [`AgentRightRepository`](src/erp_devops/storage/devops_agent_right/devops_agent_right.py) and
   [`AuditRepository`](src/erp_devops/storage/audit/audit.py)) owns one file and subclasses
   [`JsonLinesRepository`](src/erp_devops/storage/json_lines/json_lines.py), which holds the path and the single
   copy of the private sync helpers `_append()` and `_read_lines()`: they add one line at the end of the file, creating its folders, and read every non-empty
   line back in the order written, in UTF-8, refusing a line that holds a line break, through `asyncio.to_thread`. Nothing is rewritten or deleted. Their errors
   are the family of [`json_lines_file_errors.py`](src/erp_devops/storage/json_lines/exceptions/json_lines_file_errors.py).
3. **Record a run.** `POST /v1/agent-runs` ([`agent_run_router.py`](src/erp_devops/api/v1/devops_agent_runs/devops_agent_run_router.py))
   takes an [`AgentRun`](src/erp_devops/models/devops_agent_runs/devops_agent_run.py) and answers `201 Created`. `AgentRunService.create()`
   refuses a second record of the same run identifier, stores the run, then `_audit_run()` writes one audit entry for the
   run, then one per read and per write, in that order, and counts the refused ones.
4. **Ask for a read.** `POST /v1/agent-runs/reads` takes a [`ReadRequest`](src/erp_devops/models/reads/read.py) and
   calls `AgentRunService.authorise()`, which decides it and records it whatever the decision. `decide_read()` allows the
   repository and the specifications, and for a masked copy it refuses a customer other than the run's own, and any
   read while the masked-copy right is not in force. The answer is the
   [`AuditEntry`](src/erp_devops/models/audit/audit_entry.py) with its decision.
5. **Read the runs.** `GET /v1/agent-runs?request=` lists the runs of one request in recorded order, and
   `GET /v1/agent-runs/{run_id}` gives one run, or a not-found problem.
6. **Change a right.** `POST /v1/agent-rights` takes a [`RightChange`](src/erp_devops/models/rights/right_change.py) and
   `AgentRightsService.create()` refuses MERGE, DEPLOY, SET_READY and REMOVE_APPROVAL_LABEL. It saves the change as an
   [`AgentRight`](src/erp_devops/models/devops_agent_rights/devops_agent_right.py) in the
   [`AgentRightRepository`](src/erp_devops/storage/devops_agent_right/devops_agent_right.py) and audits it.
   `GET /v1/agent-rights?repository=` lists the last saved right of each permission of one repository, which is the one
   in force.
7. **Query the audit.** `GET /v1/audit` answers one [`AuditPage`](src/erp_devops/models/audit/audit_page.py) of the
   trail, oldest first, filtered by the kind, the request, the run identifier and the moment given in an
   [`AuditQuery`](src/erp_devops/models/audit/audit_query.py), through `AuditService.list()`.

The enums are in their folders' `enums.py`: [`AgentPermission`](src/erp_devops/models/rights/enums.py) and
[`RightAction`](src/erp_devops/models/rights/enums.py), [`ReadTarget`](src/erp_devops/models/devops_agent_runs/enums.py) and
[`WriteKind`](src/erp_devops/models/devops_agent_runs/enums.py), and the audit's enums.

### Masked copies

A run gets its copy in five steps, then reads it through five tools. The copy is built from the company's source file,
never written to, and the agent reaches it only through the MCP server of this service. The code of the copies is in
[`service/assemblies/`](src/erp_devops/service/assemblies/), [`service/jobs/`](src/erp_devops/service/jobs/),
[`service/masker/`](src/erp_devops/service/masker/),
[`service/health_data_guard/`](src/erp_devops/service/health_data_guard/), [`api/v1/copies/`](src/erp_devops/api/v1/copies/) and
[`api/mcp/`](src/erp_devops/api/copy_mcp_servers/).

```mermaid
flowchart LR
    Agent["Agent of a run"] -->|"POST /v1/copies"| Router["CopiesRouter"]
    Router --> Factory["CopyRefreshJobFactory"]
    Factory --> Job["CopyRefreshJob"]
    Job --> Source["CopyRepository.profile and snapshot<br/>read only"]
    Job --> Guard{"HealthDataGuard"}
    Guard -->|"health sector, not certified"| Held["Record held_for_person"]
    Guard -->|"allowed"| Masker["Masker.mask"]
    Masker --> Copies["CopyRepository.create<br/>one file per run"]
    Agent -->|"GET /v1/copies/{run_id}/mcp-config"| Config["McpConfig"]
    Agent -->|"MCP tools at /mcp"| Server["CopyMcpServer"]
    Server --> Read["CopyReadService.read"]
    Read --> Audit["CopyRepository.append_read"]
    Read --> Remask["Masker.mask_value"]
```

1. **The refresh request.** `POST /v1/copies` carries the run and the company. [`CopiesRouter.refresh`](src/erp_devops/api/v1/copies/copy_router.py)
   validates it with [`RefreshRequest`](src/erp_devops/models/refresh/refresh.py) inside the endpoint, so an
   invalid body is a `422` and never a `500`. [`CopyServices.refresh_factory`](src/erp_devops/service/assemblies/copy_services.py)
   then builds a [`CopyRefreshJobFactory`](src/erp_devops/service/factories/copy_refresh_job_factory.py) for it.
2. **The profile and the health-data check.** The job reads the company's profile with
   [`CopyRepository.profile`](src/erp_devops/storage/copy/copy.py), which reads one JSON
   file per company from `source_dir`. [`HealthDataGuard.allows`](src/erp_devops/service/health_data_guard/health_data_guard.py)
   refuses a company whose sectors are unknown, and a company with a health sector while the path is not certified
   (`hds_certified_path`). A refused company gets a `held_for_person` record, and its snapshot is never read
   ([`CopyRefreshJob`](src/erp_devops/service/jobs/copy_refresh_job.py)). Before any of this, the job reads the
   run's existing copy: **a run stays bound to the company of its first copy** (BR-F25-04, D442), so a refresh that
   names another company saves nothing, keeps the old copy and answers `409` with the field `company_id`. A refresh of
   the same run for the same company replaces the copy.
3. **The source snapshot.** For an allowed company, `CopyRepository.snapshot` reads its records, logs and events.
   Nothing is written back to the source.
4. **The masking.** [`Masker.mask`](src/erp_devops/service/masker/masker.py) applies the rules of the company's country
   from [`MaskingCatalog`](src/erp_devops/models/masking/masking_catalog.py): the personal-data and secret fields, matched
   by lower-case name, and the text patterns (e-mail addresses, international phone numbers, IBANs and bearer tokens),
   each replaced by `[masked]` ([`conf/catalogs/masking.yaml`](conf/catalogs/masking.yaml)). A country without its own
   entry uses `default`, until the country packs bring theirs (BR-F25-01). The result is a `ready` copy, saved by
   [`CopyRepository.create`](src/erp_devops/storage/copy/copy.py) under the run.
5. **The mcp-config.** `GET /v1/copies/{run_id}/mcp-config` answers `409` until the copy is `ready`. Then it gives the
   file that `claude --mcp-config` reads: one HTTP MCP server named `simpleerp-copy`, at the base address of the request
   followed by `mcp/`, with the header `X-SimpleERP-Run` set to the run
   ([`McpConfig`](src/erp_devops/models/mcp_configs/mcp_config.py), [`McpServerEntry`](src/erp_devops/models/mcp_server_entries/mcp_server_entry.py)).
6. **The five MCP tools.** [`CopyMcpServer`](src/erp_devops/api/copy_mcp_servers/copy_mcp_server.py) is mounted at `/mcp` by the
   [application factory](src/erp_devops/api/app_factory.py). Its tools are `copy_status`, `copy_logs`, `copy_events`,
   `copy_metrics` and `copy_browse`, each marked read-only. The run comes from the header, never from the arguments, and
   a tool that is not one of them is sent to the read service to be refused.
7. **The read audit.** [`CopyReadService.read`](src/erp_devops/service/copy_read/copy_read.py) refuses a read when
   the run has no copy, the copy is not `ready`, the company is not the one of the run, or the page is unknown. Every
   read, served or refused, is appended by [`CopyRepository.append_read`](src/erp_devops/storage/copy/copy.py)
   with no value read. A served answer is masked again with the country's rules before it leaves.

The refresh is a job of the closed service's own lifecycle: [`CopyRefreshJob`](src/erp_devops/service/jobs/copy_refresh_job.py)
is an `AsyncRunnable`, created by a `RunnableFactory`, and the application's lifespan runs the MCP session manager
([`AppLifespan`](src/erp_devops/api/app_lifespan.py)). See [Lifecycle](#lifecycle).

### Costs, budgets and quality

The costs, the budgets and the quality figures all read the run records of the runs file of the [`store`](conf/app.yaml).
The budget versions and the notices are kept beside it, in `budgets.jsonl` and `budget_notices.jsonl`, and every amount is
a `Decimal`, never a float.

```mermaid
flowchart LR
    RUNS[("agent_runs.jsonl")] --> CS["CostService: run_cost(), request_costs(), page()"]
    CS --> BS["BudgetService.status(): spend, share, state"]
    POSTRUN["POST /v1/agent-runs"] --> EV["BudgetService.evaluate(): notices, once each"]
    BS --> EV
    EV --> NOT[("budget_notices.jsonl")]
    PUT["PUT /v1/requests/{id}/budget"] --> VER[("budgets.jsonl, a new version")]
    VER --> BS
    ADM["GET /v1/requests/{id}/run-admission"] --> AS["AdmissionService.admit(): allowed or stopped"]
    AS --> BS
    RUNS --> QS["QualityService.report(): evaluation cases, figures"]
```

1. **Building.** [`BudgetServices`](src/erp_devops/service/assemblies/budget_services.py) builds, from the `store` and the
   `budgets` and `quality` sections, the repositories on the runs file's folder, then the
   [`CostService`](src/erp_devops/service/cost/cost.py), the
   [`BudgetService`](src/erp_devops/service/budget/budget.py), the
   [`AdmissionService`](src/erp_devops/service/run_admission/run_admission.py) and the
   [`QualityService`](src/erp_devops/service/quality/quality.py). The application factory stores them on
   `app.state`, so the `api` layer never imports storage.
2. **Cost of a run.** `CostService._to_run_cost()` makes a [`RunCost`](src/erp_devops/models/run_costs/run_cost.py) of each
   run: its cost in US dollars, multiplied by `EUR_PER_USD` (one), and rounded to two decimals with `ROUND_HALF_UP`.
   `run_cost()` answers one run by its identifier.
3. **Cost of a request.** `request_costs()` and `_build()` make a [`RequestCosts`](src/erp_devops/models/request_costs/request_costs.py):
   the total of its rounded runs, one [`KindCost`](src/erp_devops/models/kind_costs/kind_cost.py) per kind of work with its
   number of runs and its amount, and each run. `GET /v1/costs/requests/{request_id}` answers it, and a request without a
   run has a total of zero. `page()` cuts the requests of [`GET /v1/costs/requests`](src/erp_devops/api/v1/costs/costs_router.py),
   the most recently run first, so that only the requests of the page are built in full.
4. **Budget.** `PUT /v1/requests/{request_id}/budget` takes the amount in euros, and `BudgetService.set_budget()` appends a
   [`RequestBudget`](src/erp_devops/models/request_budgets/request_budget.py) version with the role and the time of the change. The
   latest version is the one in force. `GET /v1/requests/{request_id}/budget` answers `status()`.
5. **Where a request stands.** `_status_of()` divides the spend by the budget, as a share of 100 to two decimals. The state is
   `reached` at 100 per cent or more, `warned` when a threshold of `warning_thresholds_pct` is reached, and `within`
   otherwise, as a [`BudgetStatus`](src/erp_devops/models/budgets/budget_status.py). A request with no budget is `within`.
6. **Notices.** `POST /v1/agent-runs` calls `evaluate()` once the run is stored. `evaluate()` raises a
   [`BudgetNotice`](src/erp_devops/models/budgets/budget_notice.py) for each threshold crossed and one for the budget reached.
   `_notify()` stores it through the [`BudgetNoticeRepository`](src/erp_devops/storage/budget_notice/budget_notice.py),
   which keeps a notice for a request, kind and threshold only once, and logs each new one at `WARNING`. A failure of the
   evaluation is logged and never undoes the recorded run. `GET /v1/budget-notices` pages the notices, newest first.
7. **Run admission.** `GET /v1/requests/{request_id}/run-admission?kind=` calls `AdmissionService.admit()`, which answers
   `stopped` when the state is `reached` and `allowed` otherwise, in a [`RunAdmission`](src/erp_devops/models/run_admissions/run_admission.py).
   The turn limit of the kind is its own entry of `turn_limits`, else `default_turn_limit`, else none.
8. **Quality.** `GET /v1/quality?from=&to=` ([`quality_router.py`](src/erp_devops/api/v1/quality/quality_router.py)) calls
   `QualityService.report()`. It keeps the runs that started from `from`, included, to `to`, excluded. The
   [`EvaluationSetBuilder`](src/erp_devops/service/evaluation_set_builder/evaluation_set_builder.py) groups them by repository and request,
   in order of start, and gives each request one [`EvaluationCase`](src/erp_devops/models/evaluation_cases/evaluation_case.py): the first
   run that states each date or flag gives it. The [`KpiCalculator`](src/erp_devops/service/kpi_calculator/kpi_calculator.py) then
   computes one [`KpiFigure`](src/erp_devops/models/kpi_figures/kpi_figure.py) per [`KpiName`](src/erp_devops/models/quality/enums.py),
   overall and per kind of work, in a [`QualityReport`](src/erp_devops/models/quality/quality_report.py).

### Lifecycle

[`erp_devops/lifecycle/`](src/erp_devops/lifecycle/) holds the closed service's own lifecycle, apart from the AGPL
`erp_lifecycle`, so that no AGPL code is linked into this service (D388). It has three parts:

- [`Runnable`](src/erp_devops/lifecycle/runnables/runnable.py), a synchronous job with `initialize`, `run` and `close`,
  and `execute` that calls the three and closes whatever happens;
- [`AsyncRunnable`](src/erp_devops/lifecycle/runnables/async_runnable.py), the same three steps as coroutines;
- [`RunnableFactory`](src/erp_devops/lifecycle/factories/runnable_factory.py), the abstract factory whose `create()`
  builds a runnable. The concrete factories are in `service/factories/`.

Their inputs go to the constructor and their results are read from attributes afterwards.

## 🕸️ Code graph

![graphify graph of backend/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together,
and a dashed edge a link graphify inferred rather than read. Its most connected nodes are the `RequestService`, the
`BudgetNotice` model, the `Masker`, the `AgentRunService` and the `UserTicketRepository`. The [graph report](.graphify/GRAPH_REPORT.md)
lists its communities.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder backend/devops
```

## 📁 Structure

```text
devops/
├── Dockerfile                  # Multi-stage image of the service, built from the repository root
├── pyproject.toml              # The uv package, with the third-party dependencies only
├── conf/                       # app.yaml (the `intake`, `github`, `triage_targets`, `store`, `copies`, `budgets` and `quality` sections), logger.yaml and the catalogues
│   └── catalogs/               # error_codes, masking, sanitiser_patterns and security_terms
├── src/erp_devops/
│   ├── api/                    # The FastAPI application
│   │   ├── app_factory.py      # AppFactory: create(), served by uvicorn, and build()
│   │   ├── app_lifespan.py     # AppLifespan, which logs the start and the stop
│   │   ├── dependencies.py     # The get_* providers, which read the services from app.state
│   │   ├── exception_handlers/ # ProblemHandler, ReadProblemHandler and OperationProblemHandler, SE errors in problem+json
│   │   ├── mcp/                # copy_mcp_server.py: CopyMcpServer, the five read-only tools of a copy
│   │   └── v1/                 # health.py, the routers of version 1, one module per resource
│   │       ├── audit/          # audit_router.py: GET /v1/audit
│   │       ├── budgets/        # budgets_router.py: the budgets, run admission and the notices
│   │       ├── copies/         # copies_router.py: POST /v1/copies, GET /v1/copies/{run_id} and its mcp-config
│   │       ├── costs/          # costs_router.py: GET /v1/costs/requests and /v1/costs/requests/{request_id}
│   │       ├── devops_agent_rights/ # devops_agent_rights_router.py: the rights of the agents
│   │       ├── devops_agent_runs/ # devops_agent_run_router.py: the runs and the reads of the agents
│   │       ├── quality/        # quality_router.py: GET /v1/quality
│   │       ├── requests/       # requests.py: the bug or feature requests
│   │       ├── user_features/  # user_features.py: the USER features
│   │       └── user_tickets/   # user_tickets.py: the USER tickets
│   ├── entities/               # The bases of the services and repositories, shared by every entity
│   │   ├── entity_operations.py # EntityOperations: create, update, delete, list and _unsupported()
│   │   ├── repositories/base.py # BaseRepository: EntityOperations plus read
│   │   └── services/           # base.py (BaseService: EntityOperations plus get) and auditing.py (AuditingService)
│   ├── lifecycle/              # The closed service's own Runnable, AsyncRunnable and RunnableFactory, apart from erp_lifecycle (D388)
│   │   ├── factories/          # runnable_factory.py: RunnableFactory, the abstract factory of a runnable
│   │   └── runnables/          # runnable.py (Runnable) and async_runnable.py (AsyncRunnable)
│   ├── models/                 # The Pydantic models, their enums.py and their SE exceptions, grouped per folder
│   │   ├── assemblies/         # BudgetServices and CopyServices: build the services over their repositories, so that api never imports storage
│   │   ├── audit/              # AuditEntry, AuditQuery, AuditPage: enums.py (kinds, decisions), exceptions/
│   │   ├── no_payloads/        # NoPayload, the empty payload of an operation
│   │   ├── budgets/            # BudgetStatus, RequestBudget, BudgetNotice, RunAdmission: enums.py (states, decisions), exceptions/
│   │   ├── run_costs/          # RunCost, with exceptions/
│   │   ├── kind_costs/         # KindCost, with exceptions/
│   │   ├── request_costs/      # RequestCosts, with exceptions/
│   │   ├── request_costs_pages/ # RequestCostsPage, with exceptions/
│   │   ├── quality/            # EvaluationCase, KindQuality, KpiFigure and QualityReport: enums.py (KpiName), exceptions/
│   │   ├── reads/              # ListPage, the query filters, the read items and details
│   │   ├── budgets_configs/    # BudgetsConfig, with exceptions/
│   │   ├── copies_configs/     # CopiesConfig, with exceptions/
│   │   ├── devops_configs/     # DevopsConfig, with exceptions/
│   │   ├── github_app_configs/ # GithubAppConfig, with exceptions/
│   │   ├── intake_configs/     # IntakeConfig, with exceptions/
│   │   ├── quality_configs/    # QualityConfig, with exceptions/
│   │   ├── triage_targets/     # TriageTarget: the triage targets, with exceptions/
│   │   └── triage_targets_configs/ # TriageTargetsConfig, with exceptions/
│   │   ├── github/             # UserFeature, UserTicket, issues and advisories: enums.py (labels), exceptions/
│   │   ├── health/             # ServiceHealth and its state: enums.py, exceptions/
│   │   ├── intake/             # IntakeSubmission, IntakeRecord, IntakeReceipt, IntakeRoute: enums.py, exceptions/
│   │   │   └── screenshots/    # MaskedScreenshot and MaskRegion, with their exceptions/
│   │   ├── reach/              # Reach: the companies, users and votes a USER ticket affects, exceptions/
│   │   ├── requests/           # BugOrFeatureRequest, RequestStatus: enums.py, exceptions/
│   │   ├── rights/             # AgentRight, RightChange: enums.py (permissions, actions), exceptions/
│   │   ├── routing/            # SecurityTermCatalog, with exceptions/
│   │   ├── runs/               # AgentRun, AgentRead, AgentWrite, ReadRequest: enums.py (read targets, write kinds), exceptions/
│   │   ├── sanitising/         # SanitiserCatalog and the YAML catalogue reader, with exceptions/
│   │   ├── store/              # StoreConfig, the three files of the agent layer, with exceptions/
│   │   ├── triage/             # Triage, TriageCreation, TriageTimeLeft: enums.py (severity, stage, state), exceptions/
│   │   └── vulnerabilities/    # VulnerabilityCase: enums.py (its severity), exceptions/
│   ├── service/                # The business rules, one folder per entity, each with its SE errors in exceptions/
│   │   ├── audit/              # AuditService: records and queries the audit trail, AuditingService: the base that audits
│   │   ├── budget/             # BudgetService: the budget of a company and its thresholds
│   │   ├── configuration/      # ConfigurationService, devops_config_errors.py
│   │   ├── copy/               # The SE errors of the copies, exceptions/
│   │   ├── copy_read/          # CopyReadService: refuses a read of a masked copy that the rules forbid
│   │   ├── cost/               # CostService: the cost of a run, of a request and of its pages
│   │   ├── devops_agent_rights/ # DevopsAgentRightsService: grants and revokes the rights, refuses the four forbidden ones
│   │   ├── devops_agent_run/   # DevopsAgentRunService: records a run, decides its reads and writes, and audits them
│   │   ├── evaluation_set_builder/ # EvaluationSetBuilder: groups the runs of a period into evaluation cases
│   │   ├── factories/          # CopyRefreshJobFactory: the concrete factory of the refresh job
│   │   ├── health/             # HealthService
│   │   ├── health_data_guard/  # HealthDataGuard: refuses the copy of a health-data company that is not certified
│   │   ├── jobs/               # CopyRefreshJob: the company-bound refresh of a copy
│   │   ├── kpi_calculator/     # KpiCalculator: computes the KPI figures of the evaluation cases
│   │   ├── log/                # LogService, logging_errors.py
│   │   ├── masker/             # Masker: masks a company's snapshot before an agent reads it
│   │   ├── quality/            # QualityService: the quality figures of the runs
│   │   ├── request/            # RequestService, the flow of a submission, intake_errors.py and screenshot_errors.py
│   │   ├── run_admission/      # RunAdmission: the decision of one run against its budget
│   │   ├── ticket_draft/       # TicketDraftService, the next ticket to file
│   │   ├── triage/             # TriageService, the severity, the time left, lateness and transitions, triage_errors.py
│   │   ├── user_feature/       # UserFeatureService, the features and their reads
│   │   └── user_ticket/        # UserTicketService, the tickets, their labels and their reads
│   └── storage/                # Reading and writing data, one folder per entity, each with its SE errors in exceptions/
│       ├── audit/              # AuditRepository, the append-only trail, with exceptions/
│       ├── budget_notice/      # BudgetNoticeRepository, with exceptions/
│       ├── budgets/            # RequestBudgetRepository, with exceptions/
│       ├── configuration/      # ConfigurationRepository, config_storage_errors.py
│       ├── copy/               # CopyRepository: the masked copies, the live data and the record of reads, with exceptions/
│       ├── devops_agent_right/ # DevopsAgentRightRepository, the history of the rights, with exceptions/
│       ├── devops_agent_run/   # DevopsAgentRunRepository, one record per run, with exceptions/
│       ├── exceptions/         # The error families several entities share: GitHub, secrets and JSON-lines files
│       ├── json_lines/         # JsonLinesRepository: the one base of the repositories that keep a JSON-lines file
│       ├── request/            # RequestRepository, intake_record_errors.py
│       ├── request_budget/     # RequestBudgetRepository, with exceptions/
│       ├── user_ticket/        # UserTicketRepository, the calls to GitHub for the tickets and their features
│       └── vulnerability/      # VulnerabilityRepository, the private advisories of GitHub
└── tests/                      # Mirrors src/erp_devops/, and boundary/ checks the open-core boundary
```

## 🚀 Usage

From the folder of the service, uvicorn serves its application factory:

```bash
cd backend/devops
uv run --package devops uvicorn --factory erp_devops.api.app_factory:AppFactory.create --port 8000
curl http://localhost:8000/v1/health
```

The agent routes answer under `/v1`:

| Route | Does |
| --- | --- |
| `POST /v1/agent-runs` | Records one agent run, `201 Created` |
| `GET /v1/agent-runs?request=` | Lists the runs of one request |
| `GET /v1/agent-runs/{run_id}` | Gives one run |
| `POST /v1/agent-runs/reads` | Asks for a read, decides it and audits it |
| `POST /v1/agent-rights` | Grants or revokes one right of the agents |
| `GET /v1/agent-rights?repository=` | Lists the rights in force on one repository |
| `GET /v1/audit` | Gives one page of the audit trail |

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

## 🔧 Configuration

[`conf/app.yaml`](conf/app.yaml) writes out the `intake` section (the settings of the intake), the `github` section (the
GitHub App's connection) and the `triage_targets` section (the target times of each severity), with every default written
out. The host and the port are uvicorn's options, never the service's. The settings of the intake are modelled:
[`IntakeConfig`](src/erp_devops/models/intake_configs/intake_config.py) holds the health sectors and the HDS certification
of the model path, and [`GithubAppConfig`](src/erp_devops/models/github_app_configs/github_app_config.py) the GitHub App's
connection. Logging is set in [`conf/logger.yaml`](conf/logger.yaml): a coloured console and a coloured rotating file in
`logs/`. Secrets, such as the GitHub App key, come from a secret store and never from this file.

**Logging.** The service logs to the coloured console and to `logs/devops.log`, which rotates at 5 MB and keeps five
backups. The root level is `DEBUG`, so every level is written by default, and `asyncio` is kept at `WARNING`. The levels
mean:

| Level | What it holds |
| --- | --- |
| `DEBUG` | Decisions and small steps, such as a file read or a route chosen |
| `INFO` | What was actually done: each endpoint leaves one line when it answers or records, and the start and the stop of the service |
| `WARNING` | A degraded result the service recovers from, such as a budget notice stored and logged |
| `ERROR` | A failure, written just before it is raised |

Each request leaves one `INFO` line from its endpoint, and no secret is logged: where an error might quote one, the log
names only its type. The GitHub App key and the other secrets never reach a line of the log.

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

The `budgets` section of [`conf/app.yaml`](conf/app.yaml) sets how the budgets warn and stop (D398):

- `warning_thresholds_pct` (`[80]` by default): the percentages of a budget at which a warning is raised. It is a non-empty,
  strictly ascending list of whole numbers above 0 and below 100, since 100 is the stop and is never listed;
- `turn_limits` (`{}` by default): the turn limit of each kind of run, a name mapped to a whole number of at least 1;
- `default_turn_limit` (`null` by default): the turn limit of a kind with none of its own, a whole number of at least 1, or
  `null` for no limit.

The `quality` section of [`conf/app.yaml`](conf/app.yaml) sets `min_runs` (`10` by default), the number of runs below which
a quality figure is not reliable. It is a whole number of at least 1
([`QualityConfig`](src/erp_devops/models/quality_configs/quality_config.py),
[`BudgetsConfig`](src/erp_devops/models/budgets_configs/budgets_config.py)).

The `store` section of [`conf/app.yaml`](conf/app.yaml) gives the three files of the agent layer: `runs_path` (the agent
runs, `data/agent_runs.jsonl`), `rights_path` (the rights of the agents, `data/agent_rights.jsonl`) and `audit_path` (the
audit trail, `data/audit.jsonl`). [`StoreConfig`](src/erp_devops/models/store/store_config.py) refuses a path that is
empty, and three paths that are not all distinct.

The `copies` section of [`conf/app.yaml`](conf/app.yaml) gives the folders and the rules of the masked copies:

- `source_dir` (`data/sources`), where each company's source is one JSON file, `<company_id>.json`, read and never written;
- `copies_dir` (`data/copies`), where each run's copy is saved;
- `audit_path` (`data/audit/copy_reads.jsonl`), where every read of a copy is appended;
- `masking_catalog_path` (`conf/catalogs/masking.yaml`), the masking rules;
- `health_data_sectors` (`SC09` by default), the sector codes that hold health data, and `hds_certified_path` (`false`),
  whether the path that makes the copy is certified for health data hosting. With `false`, a company in a health sector
  is held for a person.

The three catalogues of [`conf/catalogs/`](conf/catalogs/) are data, not code:

- [`sanitiser_patterns.yaml`](conf/catalogs/sanitiser_patterns.yaml): the regular expressions removed from a summary
  before it leaves the service (BR-F25-13);
- [`security_terms.yaml`](conf/catalogs/security_terms.yaml): the lower-case terms that make a report a possible
  vulnerability, kept private (BR-F25-12);
- [`masking.yaml`](conf/catalogs/masking.yaml): the fields and the text patterns masked in a copy, by country; `default`
  until the country packs bring their own (BR-F25-01, BR-F25-04). Its country-specific lists come with T11;
- [`error_codes.yaml`](conf/catalogs/error_codes.yaml): the codes of the errors the API answers with, `DEVOPS-INTAKE-01` to
  `DEVOPS-INTAKE-03` and `DEVOPS-REQUEST-01`, read by the problem handlers (D122).

## ✅ Testing

Run the tests from the repository root, one package at a time. The tests mirror the layers: `tests/entities/` covers the
three bases, `tests/service/<entity>/` the services of the entities, `tests/storage/<entity>/` the repositories of the
request, USER ticket, vulnerability and configuration entities, and `tests/api/` the application, its handlers and its
routers.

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
- [Repository layout](../../docs/technical/architecture/repository-layout.md) design page, for the layers of the service.
- [UC-F25-18](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md) and [UC-F25-19](../../docs/specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md), the costs, budgets and quality pages of [F25 DevOps agents](../../docs/specs/02-functional/f25-devops-agents/README.md).
- [T1.40 ticket](../../docs/tickets/T1.40/TICKET.md), which moved the layers to one service and one repository per entity.

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · closed hosted service, not AGPL-3.0</sub></p>
