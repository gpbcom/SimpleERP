# T1.08: Intake API and sanitised USER issues

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): FL-F25-01 and its use cases UC-F25-01 to UC-F25-04 and UC-F25-21, in `backend/services/devops`, `frontend/devops` and `.github`

## What it delivers

- The intake API of the closed `devops` service (folder `backend/services/devops`): it takes a bug report and a feature request from the hosted SimpleERP, with a masked screenshot, as [🏗️ DevOps](../../technical/operations/devops.md) and [🏗️ Repository layout](../../technical/architecture/repository-layout.md) place the closed hosted services.
- One USER feature with exactly one ticket, labelled `USER-FEATURE-REQUEST` or `USER-REPORTED-BUG`, filed through the intake GitHub App with a sanitised summary and linked to the reporter ([D433](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md)).
- The status "received" given back to the reporting customer, in plain words.
- A possible vulnerability sent to a private security advisory and never to a public issue.
- A report from a company holding health data sent to a person, with no agent run on its data.
- A send that fails retried, with the typed text kept.

## Features, use cases and business rules

- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-01 Report a bug from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)
- [📝 UC-F25-02 Request a feature from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md)
- [📝 UC-F25-03 Open the USER feature with its ticket](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md)
- [📏 BR-F25-02 One USER feature, one ticket](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [📜 D433 The USER family and its labels](../../specs/06-decisions/f25-devops-agents/d433-user-family-and-labels.md): a USER feature holds exactly one ticket, with exactly one of the two component labels.
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md): the closed service reaches SimpleERP only through its public API.
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the target design of the DevOps agents and the hosted operations the intake belongs to.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services", where the `devops` service lives.
- [🏗️ Development process](../../technical/delivery/development-process.md): the USER issue labels `USER-FEATURE-REQUEST` and `USER-REPORTED-BUG`.

## Screens touched

- ➖ No screen: the ticket builds the intake API of `backend/services/devops` and touches no front end. The screens [S-F25-01](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md) and [S-F25-02](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md) are built by ticket T1.09.

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): the use cases state 95 % of screens within 1 second, and reports within 5 seconds or in the background.
- [🔒 Security](../../specs/05-non-functional/security.md): a possible vulnerability never becomes a public issue.
- [🔒 Privacy and GDPR](../../specs/05-non-functional/privacy-gdpr.md): the ticket holds no name, amount or company data.

## Acceptance criteria

1. **Given** a bug report sent from the hosted SimpleERP, **when** the intake API receives it, **then** it becomes one USER feature with one ticket labelled `USER-REPORTED-BUG`, holding no name, amount or company data, and the status "received" is returned. ([BR-F25-02](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-03](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md))
2. **Given** a feature request sent from the hosted SimpleERP, **when** the intake API receives it, **then** it becomes one USER feature with one ticket labelled `USER-FEATURE-REQUEST`, linked to the reporter, and the status "received" is returned. ([BR-F25-02](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md), [UC-F25-02](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md))
3. **Given** a report with a screenshot, **when** it is sent, **then** the screenshot is masked. ([UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md))
4. **Given** a report that may be a vulnerability in SimpleERP, **when** it is filed, **then** it goes to a private security advisory and no public issue is created. ([BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [UC-F25-03](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md))
5. **Given** a report from a company holding health data, **when** it is received, **then** it goes to a person and no agent runs on its data. ([BR-F25-13](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md))
6. **Given** a send that fails, **when** the intake API calls a service that does not answer, **then** the call is retried and what was typed is kept. ([UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [UC-F25-02](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md))

## Out of scope

- The intake screens, see [T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09).
- The request and USER feature models and the service skeleton, see [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06).
- Triage targets, see [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11).
- Deduplication and the triage workflow, see [T1.16](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-16).
- Handling a vulnerability case under the CRA, see [T1.28](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-28).

## Assumptions

- The ticket builds on the models and the service skeleton of T1.06; it adds none of its own beyond what the intake API needs.
- The roadmap row names no performance measure for the API; the 5-second report target and D408's targets of the use cases are kept as the budget.
- The service lives in the private repository of the closed service; the ticket graph names its folder `backend/services/devops`.
- The design pages of `docs/technical/` describe the intake only through the DevOps page and the layout; the specification pages above settle the behaviour.
