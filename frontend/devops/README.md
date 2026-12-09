<p align="center">
  <h1 align="center">🛠️ DevOps console</h1>
</p>

<p align="center">
  <img alt="Vue 3" src="https://img.shields.io/badge/front%20end-Vue%203-42B883?logo=vuedotjs&logoColor=white">
  <img alt="TypeScript" src="https://img.shields.io/badge/lang-TypeScript-3178C6?logo=typescript&logoColor=white">
  <img alt="Vite" src="https://img.shields.io/badge/build-Vite-646CFF?logo=vite&logoColor=white">
  <img alt="Pinia" src="https://img.shields.io/badge/state-Pinia-FFD859">
  <img alt="nginx" src="https://img.shields.io/badge/serve-nginx-009639?logo=nginx&logoColor=white">
  <img alt="Docker" src="https://img.shields.io/badge/image-Docker-2496ED?logo=docker&logoColor=white">
  <img alt="Tests: Vitest and Playwright" src="https://img.shields.io/badge/tests-Vitest%20%2B%20Playwright-6E9F18?logo=vitest&logoColor=white">
  <img alt="Licence UNLICENSED" src="https://img.shields.io/badge/licence-UNLICENSED-lightgrey">
</p>

<p align="center">
  <b>frontend/devops</b> is the <b>DevOps console</b>: the web app where a <b>customer</b> reports a <b>bug</b>, asks for
  a <b>feature</b>, and follows the <b>tickets</b> the team opened from them. It is a <b>Vue 3</b> single-page app, built
  by <b>Vite</b> and served by <b>nginx</b> from its own image, which reaches the DevOps service through <b>`/v1`</b>.
</p>

> [!NOTE]
> **Status:** the three intake screens (report a bug, request a feature, follow a ticket), the three aggregated lists
> (bug or feature requests, user features, user tickets) and, with ticket `T1.24`, the Duplicates screen, the Triage
> board and the Triages list are built, with their tests, their image and their French and English messages. With
> ticket `T1.34`, the agent-team screens (the work contract, its approval, the workers, the worker handoffs, the
> integration, the verification, the repair cycles, the draft pull request, the run resume, and five lists) are built
> with their Playwright tests. They are meant to read and act through the agent-team endpoints of the DevOps service,
> which are a pending service contract with no ticket yet: the DevOps service serves none of them today. The
> `GET /v1/me` call that gives the signed-in person's roles also returns a 404, so the roles come back empty, the seven
> agent-team navigation items are hidden, and a route reached anyway is refused to `home?notAllowed=1`; a screen that
> is reached regardless shows the error state of D122, not the empty state. With ticket `T1.32`, the work screens (the
> study, the spec pull request, the spec checks, the specs feature, the reproduction, the root cause, the fix pull request,
> the product ticket, and six lists of the agents' records) are built, read-only, with their tests. With ticket `T1.33`, the governance screens (the approvals, the revisions, the agent rights, the agent costs, the agent quality, and the approvals and agent runs lists) are built with their clients and routes, and the customer screens come with ticket `T1.35`. This console is the front end of the **closed hosted service**: it is self-contained and meant for the
> private repository (see [Overview](#-overview)). With ticket `T1.28`, the vulnerability case and the vulnerability cases
> list are built with their messages in English and French and their Playwright tests, and only the maintainer and the
> hosting engineer may open them.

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

The console is the screen side of the intake flow of the DevOps agents. A customer does not see the rest of SimpleERP's
back office: they see this app, which sends what they report to the DevOps service and shows them the state of what
they sent. The flow itself is [FL-F25-01](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md).

The console is a piece of the **closed hosted service**, not of the open-source edition
([D388](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)). Its operating side is described in
[DevOps](../../docs/technical/operations/devops.md). It sits in `frontend/devops/` because the repository layout
([D438](../../docs/specs/06-decisions/technical/d438-repository-layout.md), see
[repository layout](../../docs/technical/architecture/repository-layout.md)) gives every front end its own folder and
its own image. It is **self-contained**: it imports nothing from the other apps and holds its own tokens, messages and
components, so that it can live in the private repository on its own.

It delivers these specification pages:

| Delivers | Specification |
| --- | --- |
| Reporting a bug from SimpleERP | [UC-F25-01](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) |
| Requesting a feature from SimpleERP | [UC-F25-02](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md) |
| Opening the user feature with its ticket | [UC-F25-03](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md) |
| The screens of the intake and of the lists | [S-F25-01](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md), [S-F25-02](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md), [S-F25-03](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md), [S-F25-L01](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md), [S-F25-L02](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md), [S-F25-L03](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md) |
| The Duplicates screen, the Triage board and the Triages list | [S-F25-04](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md), [S-F25-21](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md), [S-F25-L11](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md) |
| The duplicate match and the triage | [UC-F25-04](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md), [UC-F25-21](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md), [E-F25-11](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md) |
| The agent team's detail screens | [S-F25-29](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md), [S-F25-30](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md), [S-F25-31](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md), [S-F25-32](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md), [S-F25-33](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md), [S-F25-34](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md), [S-F25-35](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md), [S-F25-36](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md), [S-F25-37](../../docs/specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md) |
| The agent team's lists | [S-F25-L19](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md), [S-F25-L20](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md), [S-F25-L21](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md), [S-F25-L22](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md), [S-F25-L23](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md) |
| The work screens of the agents' records | [S-F25-05](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-05-study.md), [S-F25-06](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-06-spec-pull-request.md), [S-F25-07](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-07-specs-feature.md), [S-F25-23](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-23-spec-checks.md), [S-F25-08](../../docs/specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-08-reproduce.md), [S-F25-09](../../docs/specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-09-root-cause.md), [S-F25-10](../../docs/specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md), [S-F25-11](../../docs/specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-11-product-ticket.md) |
| The work lists | [S-F25-L04](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l04-study-notes.md), [S-F25-L05](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l05-agent-pull-requests.md), [S-F25-L06](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l06-agent-tickets.md), [S-F25-L07](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l07-reproductions.md), [S-F25-L13](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l13-spec-check-reports.md), [S-F25-L15](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l15-specs-features.md) |
| The governance screens | [S-F25-12](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md), [S-F25-13](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md), [S-F25-17](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md), [S-F25-18](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md), [S-F25-19](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md), [S-F25-L08](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md) and [S-F25-L10](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md) |
| The team builds a ticket | [FL-F25-08](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), [UC-F25-29](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md) to [UC-F25-37](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) |
| The vulnerability case and the vulnerability cases list | [S-F25-22](../../docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md), [S-F25-L12](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md) |
| Handling a reported vulnerability under the CRA | [UC-F25-22](../../docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md), [FL-F25-06](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md) |
| The response budget of the screens | [D408](../../docs/specs/06-decisions/technical/d408-performance-and-profiles.md), the first page of each screen within 1 second |

### The tell-the-customer screens

The customer follows what they sent from five screens of the flow
[FL-F25-05](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md): **My requests**
([S-F25-14](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md)),
**Shipped** ([S-F25-15](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md)),
**Custom offer** ([S-F25-16](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md)),
**Requests assistant** ([S-F25-20](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md))
and **Public requests** ([S-F25-24](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md)).
Two lists of the same flow show the aggregated views: **Request status**
([S-F25-L09](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md)) and **Votes**
([S-F25-L14](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md)).

## 💼 Business logic

The console enforces no rule of its own: the DevOps service decides what a report becomes. What the console guarantees is
what the customer sees and what leaves their browser. The rules it serves are:

- **The screenshot is masked before it leaves the browser.** A customer can hide the parts of a screen that hold their
  data. The masking runs in the browser, and the image is re-encoded, so no metadata of the original file is sent. A
  company needs this so that a bug report never carries customer data out of the company by accident.
- **Security reports stay private.** A report that describes a vulnerability is not shown as a public request. The
  console sends it on the private path of the service
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)).
- **"Received" in plain words.** After a report is sent, the customer reads what happened in words they know, not in a
  status code or an internal state
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
- **One USER feature, one ticket.** A request of a customer becomes one feature with one ticket, so that the team
  tracks each request once and the customer follows that one item
  ([BR-F25-02](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)).
- **Duplicates are merged.** A request that matches an open USER ticket is linked to it as a new voice, never filed
  twice: three companies reporting the same bug make one ticket with three reporters. An unsure match is not linked on
  a guess, and the maintainer decides ([BR-F25-03](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md),
  [UC-F25-04](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)).
  The Duplicates screen ([S-F25-04](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md))
  shows the candidates and lets the maintainer link the request or file it as a new ticket. A linked request is never
  filed again, and a call made while offline is refused, never queued.
- **Every ticket has a severity, a priority and targets.** Each USER ticket carries a severity, a priority, and an
  acknowledge and a resolve target with the time left. A ticket past its target is flagged **Late**, and the triage
  board counts the Late and Critical tickets first
  ([BR-F25-14](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md),
  [UC-F25-21](../../docs/specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md),
  [E-F25-11](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)). The console computes none of
  this: the DevOps service computes the targets and the Late state (ticket `T1.11`), and the agents propose the triage
  (ticket `T1.16`). The Triage board ([S-F25-21](../../docs/specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md))
  and the Triages list ([S-F25-L11](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md))
  show what the service answers, and the maintainer confirms a triage or changes its severity.

## 💼 Tell-the-customer business logic

The customer's side of the flow shows three rules that the DevOps service decides and the console displays.

- **Statuses in plain words.** A request reads as **received**, **studied**, **planned**, **shipped** or **declined**,
  with the reason for a decline and the release for a plan or a shipment, never as an internal state
  ([BR-F25-09](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)).
  The console maps each status to its message key in [`plainStatus.ts`](src/requests/plainStatus.ts), and refuses a
  declined status that has no reason.
- **The public declined list shows no name.** A request declined as not planned, or offered to the feature factory,
  stays in a public list with **no company and no person name**. Each company casts one vote on it, and a request
  passing the vote threshold is studied again by the agents
  ([BR-F25-17](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)).
- **A custom need goes to the factory.** A request useful to one customer only is offered as a feature-factory feature,
  with its price, instead of a product change
  ([BR-F25-10](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)).
  In phase `P1`, the custom offer screen records the owner's choice with **no price**; the price and the feature factory
  (F19) come in phase `P11`.

## 💼 Work screens business logic

The work screens show the maintainer and the hosting engineer what the agents studied, proposed, reproduced and fixed. They
only read: the console has no write method for a work record, and every action on a pull request or a ticket is taken
on GitHub by a person. The rules they serve are:

- **Agents never merge or deploy.** A pull request an agent opened stays open until a maintainer merges it on GitHub. The
  screens show its state and never offer a merge
  ([BR-F25-05](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)).
- **Production is read only.** The console reads the records of production and never writes to them
  ([BR-F25-04](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)).
- **Specifications and code are studied first.** The study screen shows the notes an agent recorded before it proposed a
  change ([BR-F25-06](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md),
  [S-F25-05](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-05-study.md)).
- **Approval comes before Ready.** While the approval label is on, a pull request or a ticket shows the board status Backlog, and the API's status once a
  maintainer removes the label on GitHub
  ([BR-F25-07](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)).
- **A fix starts from a failing test.** The fix screen shows the reproduction that failed before the fix, so that the
  maintainer sees the test first ([BR-F25-08](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md),
  [S-F25-10](../../docs/specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md)).
- **Spec pull requests are checked first.** The spec checks report what the checks found before a specification change
  is reviewed ([BR-F25-16](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md),
  [S-F25-23](../../docs/specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-23-spec-checks.md)).
- **Logs are masked and health data is out of reach.** The screens show the logs with their secrets masked, and no health
  data ([BR-F25-13](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
- **An agent ticket waits in Backlog.** A ticket an agent wrote carries `needs-maintainer-approval` and stays in Backlog
  until a maintainer removes the label on GitHub, so the list shows it as waiting, never as started.

The screens' design is in [FL-F25-02](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
(feature requests), [FL-F25-03](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md) (bugs), and the
architecture of the team is decided in [D567](../../docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md),
with [D437](../../docs/specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) for the agents in the CI.

## 💼 Agent team business logic

The agent team screens are for the maintainer (U47) and the hosting engineer (U48), not for customers. They show the work
the agents do on a ticket, and the maintainer decides at each gate. The architecture is decided in
[D567](../../docs/specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md). The rules they serve are:

- **A contract gives each role its own files.** The work contract is written per role, and approved before any worker
  starts ([BR-F25-22](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md),
  [BR-F25-23](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md),
  [UC-F25-29](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md),
  [UC-F25-30](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md)).
- **One role, one worktree, one starting commit** ([BR-F25-24](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md),
  [UC-F25-31](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)).
- **A handoff without its commits and checks is refused** ([BR-F25-25](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md),
  [UC-F25-32](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)).
- **A conflict goes back to the architect, never guessed** ([BR-F25-26](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md),
  [UC-F25-33](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)).
- **An approval belongs to one commit** ([BR-F25-27](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md),
  [UC-F25-34](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)).
- **Two repair cycles at most, then a maintainer decides** ([BR-F25-28](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md),
  [UC-F25-35](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)).
- **A draft pull request carries its evidence and screenshots** ([BR-F25-29](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md),
  [UC-F25-36](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)).
- **One active run per repository, resumed from its checkpoint** ([BR-F25-30](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md),
  [UC-F25-37](../../docs/specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)).

The flow of a ticket through these gates is [FL-F25-08](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md).

## 💼 Governance business logic

The governance screens are for the maintainer (U47), the hosting engineer (U48) and, for the revisions, the owner (U13), who reads them without commenting.
They approve what the agents propose, comment on their revisions, set what each agent may do, and watch what they cost
and how well they work. Every action is taken on the screen and checked again by the DevOps service. The rules they serve
are:

- **Approval comes before Ready.** The approvals screen lists the tickets waiting for an approval, and a maintainer
  approves or refuses each one. The console never removes the approval label itself: it stays on GitHub, under the
  maintainer's hand ([BR-F25-07](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md),
  [S-F25-12](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md)).
- **Agents never merge or deploy.** The revisions screen lets the maintainer comment on an agent's pull request, shows it
  read-only to the owner, and offers no merge or deploy action
  ([BR-F25-05](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md),
  [S-F25-13](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md)).
- **Agents are metered and audited.** The agent costs screen shows what each request spent and the budget set on it, and
  the budget notices flag the requests that near their limit. The agent rights screen shows the rights of each agent per
  repository, with their audit trail
  ([BR-F25-11](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md),
  [S-F25-17](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md),
  [S-F25-18](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)).
- **Agents' spec pull requests are checked first.** The agent quality screen reports, over a period, how the agents' work
  fared, so that the maintainer judges the agents on their record
  ([BR-F25-16](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md),
  [S-F25-19](../../docs/specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)).
- **Declined requests stay public as votes.** A declined request stays visible as a vote and is not removed from the
  record ([BR-F25-17](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)).

The approvals list ([S-F25-L08](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md))
and the agent runs list ([S-F25-L10](../../docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md))
give the same records as the detail screens, with their facets and their actions only as the roles allow.

## 💼 Vulnerability business logic

The vulnerability screens are for the maintainer (U47) and the hosting engineer (U48). They show one private vulnerability
with its deadlines under the Cyber Resilience Act, and the list of every case. The console's route guard admits only these
two roles. The hosting engineer reads a case and deploys its fix, so every action is disabled for them. The rules they
serve are:

- **Exploited flaws are reported on their deadlines.** When a flaw is actively exploited, the early warning is due 24 hours
  after the flaw is confirmed, and the notification 72 hours after. The case shows each deadline as sent or due, and a
  deadline near or passed is shown in red with its text
  ([BR-F25-15](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md),
  [UC-F25-22](../../docs/specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)).
- **Security reports stay private.** A case is never a public request. The Publish advisory action is disabled until the fix
  is released, and it says that it comes after the fix
  ([BR-F25-12](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md),
  [S-F25-22](../../docs/specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md)).
- **A fix starts from a failing test.** The case records the release that fixes it, and the fix is written with its test
  first ([BR-F25-08](../../docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)).
- **A closed case is final.** A case closed as not a vulnerability, or disclosed, has no next state, and the history shows
  how it got there ([E-F25-12](../../docs/specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)).
- **Offline, nothing is sent.** Advisories are online only. When the connection is lost, the case stays on screen, every
  action is disabled and nothing is queued.

## ⚙️ How it works

The app is a Vue 3 application that a few modules assemble. A route opens a view, the view calls the intake client,
and the client sends or reads through the DevOps service. The screenshot passes through the masker before it is sent.

```mermaid
flowchart TD
    MAIN["main.ts"] --> APP["createDevopsApp"]
    APP --> I18N["i18n plugin"]
    APP --> ROUTER["router"]
    APP --> PINIA["Pinia"]
    ROUTER --> ROUTES["routes.ts"]
    ROUTES --> LISTS["list views"]
    ROUTES --> INTAKE["intake views"]
    INTAKE --> MASK["ScreenshotMasker and maskScreenshot"]
    INTAKE --> STORES["Pinia stores"]
    LISTS --> STORES
    STORES --> CLIENT["intakeClient, duplicatesClient, triagesClient"]
    INTAKE --> STATES["components/shared/ and format/"]
    LISTS --> STATES
    CLIENT -->|"/v1 through nginx"| SERVICE[["DevOps service"]]
```

1. **The shell and the language.** [`src/main.ts`](src/main.ts) imports the tokens' stylesheet and calls
   [`createDevopsApp()`](src/app/createDevopsApp.ts), which installs Pinia, the router and the i18n plugin, then mounts
   [`App.vue`](src/App.vue). The app shell, [`AppShell.vue`](src/shell/AppShell.vue), reads its items from
   [`navigation/items.ts`](src/navigation/items.ts). The messages are in English and French
   ([`createDevopsI18n.ts`](src/i18n/createDevopsI18n.ts), catalogues under [`src/locales/`](src/locales/)), and the
   fallback is English.
2. **The intake client and its retries.** [`intakeClient.ts`](src/api/intake/intakeClient.ts) is the one place that calls
   the service. It sends each report as JSON, with the screenshot in base64. It retries a call that the gateway refuses
   with a 502, 503 or 504 (`RETRIED_STATUSES`), after a pause of `retryDelayMs`, and turns any other failure into an
   [`IntakeError`](src/api/intake/intakeError.ts) with the service's problem. The shapes of the calls are in
   [`intakeTypes.ts`](src/api/intake/intakeTypes.ts).
3. **The masking.** [`maskScreenshot.ts`](src/screenshot/maskScreenshot.ts) draws the image on a canvas, hands its pixels
   to [`maskPixels.ts`](src/screenshot/maskPixels.ts), which blacks out the chosen areas, and writes a new PNG. The
   re-encoding drops every metadata block of the original file.
4. **The composables.** Three composables hold the state that several views share:
   [`usePagedList.ts`](src/lists/usePagedList.ts) pages a list, [`useLoadProgress.ts`](src/network/useLoadProgress.ts)
   tells a view that a call is still running, and [`useOnline.ts`](src/network/useOnline.ts) tells it that the browser has
   no network, so that [`OfflineBanner.vue`](src/components/shared/OfflineBanner.vue) can show it.
5. **The stores.** Each screen with its own state has a Pinia store in its own folder of [`src/stores/`](src/stores/): the
   [`duplicates.ts`](src/stores/duplicates/duplicates.ts) store of the Duplicates screen, the
   [`triageBoard.ts`](src/stores/triageBoard/triageBoard.ts) store of the Triage board and the
   [`triageList.ts`](src/stores/triageList/triageList.ts) store of the Triages list. A store calls its client, keeps the
   candidates or rows already shown when a call fails, and refuses calls made while offline.
6. **The clients.** [`duplicatesClient.ts`](src/api/duplicates/duplicatesClient.ts) and
   [`triagesClient.ts`](src/api/triages/triagesClient.ts) call `/v1/requests/{id}/duplicates` and `/v1/triages` of the
   service, typed by [`duplicatesTypes.ts`](src/api/duplicates/duplicatesTypes.ts) and
   [`triagesTypes.ts`](src/api/triages/triagesTypes.ts).
7. **The formats.** [`formatTarget.ts`](src/format/formatTarget.ts) writes a target as `HH:mm` on the day of now and as
   its date otherwise, and [`formatTimeLeft.ts`](src/format/formatTimeLeft.ts) writes the time left. Both take the clock
   as an argument, so that they read no global time.
8. **The states.** [`src/components/shared/`](src/components/shared/) holds the shared loading, placeholder and offline
   pieces, each named once: [`LoadProgress.vue`](src/components/shared/LoadProgress.vue),
   [`PlaceholderRows.vue`](src/components/shared/PlaceholderRows.vue) and
   [`OfflineBanner.vue`](src/components/shared/OfflineBanner.vue). The state badge of the work screens and the agent team
   is [`StateBadge.vue`](src/components/shared/StateBadge.vue), the same component for both.
   [`useConnection.ts`](src/composables/connection/useConnection.ts) tells them whether the browser is online.
9. **The views.** The intake views ([`ReportBugView.vue`](src/views/reportBug/ReportBugView.vue),
   [`RequestFeatureView.vue`](src/views/requestFeature/RequestFeatureView.vue), [`UserTicketView.vue`](src/views/userTicket/UserTicketView.vue))
   use the masker of [`ScreenshotMasker.vue`](src/views/reportBug/ScreenshotMasker.vue) and the form fields of
   [`FormField.vue`](src/components/shared/FormField.vue). The list views
   ([`BugOrFeatureRequestsView.vue`](src/views/bugOrFeatureRequests/BugOrFeatureRequestsView.vue),
   [`UserFeaturesView.vue`](src/views/userFeatures/UserFeaturesView.vue), [`UserTicketsView.vue`](src/views/userTickets/UserTicketsView.vue))
   share [`AggregatedList.vue`](src/views/shared/AggregatedList.vue) and [`DataTable.vue`](src/components/shared/DataTable.vue).
   A failed call shows [`ErrorMessage.vue`](src/components/shared/ErrorMessage.vue), and an empty list shows
   [`EmptyState.vue`](src/components/shared/EmptyState.vue).
10. **The routes.** [`routes.ts`](src/router/routes.ts) joins three route sets: the lists
    ([`listRoutes.ts`](src/views/lists/listRoutes.ts), at `/requests`, `/user-features` and `/user-tickets`), the intake
    routes ([`intakeRoutes.ts`](src/views/intake/intakeRoutes.ts)) and the ticket routes
    ([`userTicketRoutes.ts`](src/views/userTicket/userTicketRoutes.ts)). The views load lazily. `/` goes to `/requests`.
11. **The image and nginx.** The [`Dockerfile`](Dockerfile) builds the app in a Node stage, with the repository root as
   context, then copies the `dist/` folder into an unprivileged nginx image. [`nginx.conf`](nginx.conf) serves the assets
   with a long cache, `index.html` without one, and proxies `/v1/` to the DevOps service at `ERP_DEVOPS_URL`. Any other
   path falls back to `index.html`, so that the routes work on a reload.

### The tell-the-customer screens

Each screen follows one chain, from its view to the DevOps service. The Requests assistant adds one agent call.

```mermaid
flowchart LR
  V[View] --> S[Pinia store]
  S --> C[API client]
  C -->|REST /v1| D[DevOps service]
  S --> A[Assistant client]
  A -->|POST /a2a/| D
```

1. **The view.** The five screens are in [`src/views/tell-the-customer/`](src/views/tell-the-customer/):
   [`MyRequestsView.vue`](src/views/tell-the-customer/MyRequestsView.vue),
   [`ShippedView.vue`](src/views/tell-the-customer/ShippedView.vue),
   [`CustomOfferView.vue`](src/views/tell-the-customer/CustomOfferView.vue),
   [`RequestsAssistantView.vue`](src/views/tell-the-customer/RequestsAssistantView.vue) and
   [`PublicRequestsView.vue`](src/views/tell-the-customer/PublicRequestsView.vue). The two lists are
   [`RequestStatusListView.vue`](src/views/lists/RequestStatusListView.vue) and
   [`VotesListView.vue`](src/views/lists/VotesListView.vue). [`routes.ts`](src/router/routes.ts) routes them at
   `/my-requests`, `/shipped/:request`, `/custom-offer/:request`, `/requests-assistant`, `/public-requests`,
   `/request-status` and `/votes`. A status is shown by the [`RequestStatusBadge.vue`](src/components/requests/RequestStatusBadge.vue)
   component.
2. **The store.** One Pinia store per concern holds the state of the screen:
   [`requestStatus.ts`](src/stores/requestStatus/requestStatus.ts) for the statuses,
   [`requestVote.ts`](src/stores/requestVote/requestVote.ts) for the votes,
   [`factoryOffer.ts`](src/stores/factoryOffer/factoryOffer.ts) for the custom offer, and
   [`requestsAssistant.ts`](src/stores/requestsAssistant/requestsAssistant.ts) for the assistant.
3. **The API client.** Each store calls a client of [`src/api/`](src/api/).
   [`requestStatusClient.ts`](src/api/requestStatus/requestStatusClient.ts) reads `GET /v1/request-statuses` and one
   request. [`requestVoteClient.ts`](src/api/requestVote/requestVoteClient.ts) reads `GET /v1/request-votes/public` and
   `GET /v1/request-votes`, casts a vote with `POST /v1/request-votes` and withdraws it with
   `DELETE /v1/request-votes/{request}`. [`factoryOfferClient.ts`](src/api/factoryOffer/factoryOfferClient.ts) reads the
   offer of `/v1/request-statuses/{request}/factory-offer`. Each client retries once on a network failure or a 5xx, and
   never on a 4xx.
4. **The DevOps service.** The `/v1` paths are served by the DevOps service, which the image's [`nginx.conf`](nginx.conf)
   reaches (step 11 of the image, above).

The Requests assistant ([S-F25-20](../../docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md))
sends no free text. [`requestsAssistantClient.ts`](src/api/requestsAssistant/requestsAssistantClient.ts) posts a
JSON-RPC `message/send` to the A2A agent at `POST /a2a/` ([D412](../../docs/specs/06-decisions/technical/d412-a2a-agents.md)),
with one structured skill call as the data part of the message: the skill, its arguments and whether the customer has
confirmed it. The skills, typed in [`requestsAssistantTypes.ts`](src/api/requestsAssistant/requestsAssistantTypes.ts),
are `request-status-list`, `request-status-get`, `request-comment-list`, `request-comment-add`, `request-vote-list`,
`request-vote-cast` and `request-vote-withdraw`. The task answers `completed`, `input-required` (a confirmation is
needed), `rejected` or `failed`, and its outcome is shown in the chat.

### The governance screens

```mermaid
flowchart LR
    Route["router/routes.ts"] --> Guard["router/requireRole.ts"]
    Guard --> View["views/approval/, views/agentRun/, views/agentPullRequest/"]
    View --> Client["api/approval/, api/agentRun/, api/agentPullRequest/"]
    Client --> Service["DevOps service /v1"]
    View --> Locales["locales/approval/, locales/agentRun/, locales/agentPullRequest/"]
```

The governance screens follow the same path as the work screens, with the role guard in front of them.

19. **The routes and the role guard.** [`routes.ts`](src/router/routes.ts) declares one route per governance screen:
    `/approvals/review` (S-F25-12) for the maintainer and the hosting engineer, `/revisions` (S-F25-13) for the maintainer
    and the owner, `/agent-rights` (S-F25-17) for the hosting engineer and the maintainer, `/agent-costs` (S-F25-18) for the
    hosting engineer, the maintainer and the owner, `/agent-quality` (S-F25-19) for the maintainer, and the lists
    `/approvals` (S-F25-L08) for the maintainer and `/agent-runs` (S-F25-L10) for the maintainer and the hosting engineer.
    [`requireRole.ts`](src/router/requireRole.ts) lets a route through only to a user who holds one of those roles.
20. **The clients.** Each screen calls the DevOps service through its own client, one folder per kind of call:
    [`approvalClient.ts`](src/api/approval/approvalClient.ts) reads the waiting approvals and posts an approve or a refuse
    to `/v1/approvals/{ticketId}/`; [`revisionClient.ts`](src/api/agentPullRequest/revisionClient.ts) reads `/v1/revisions`
    and posts a comment; [`agentRightClient.ts`](src/api/agentRun/agentRightClient.ts) reads and changes `/v1/agent-rights`
    and reads `/v1/audit`; [`agentCostClient.ts`](src/api/agentRun/agentCostClient.ts) reads `/v1/costs/requests`, the budget
    of a request (`GET` and `PUT` on `/v1/requests/{id}/budget`) and `/v1/budget-notices`; and
    [`agentQualityClient.ts`](src/api/agentRun/agentQualityClient.ts) reads `/v1/quality` for a period. Their wire types sit
    beside each client.
21. **The views.** [`src/views/approval/`](src/views/approval/) holds the approvals, the approvals list and the agent quality
    screens, [`src/views/agentRun/`](src/views/agentRun/) the agent rights, the agent costs and the agent runs list, and
    [`src/views/agentPullRequest/`](src/views/agentPullRequest/) the revisions screen. Each screen is one `*View.vue`, and
    the agent rights view also has its [`AgentRightsEditor.vue`](src/views/agentRun/AgentRightsEditor.vue) component.
22. **The messages.** [`src/locales/approval/`](src/locales/approval/), [`src/locales/agentRun/`](src/locales/agentRun/)
    and [`src/locales/agentPullRequest/`](src/locales/agentPullRequest/) hold one French and one English catalogue per
    governance screen, so that no label is written in a component.

### The agent team screens

```mermaid
flowchart LR
    Route["router/routes.ts"] --> Guard["router/requireRole.ts"]
    Guard --> Roles["stores/currentRoles/currentRoles.ts"]
    Guard --> View["views/agentTeam/*/*View.vue"]
    View --> Shared["views/agentTeam/shared/"]
    View --> Client["api/agentTeam/"]
    Client --> Service["DevOps service /v1"]
    View --> Locales["locales/agentTeam/"]
```

The agent team screens follow the path of the intake screens, with one more step: the role guard.

12. **The routes and the role guard.** [`routes.ts`](src/router/routes.ts) declares one route per agent-team screen, with
    the roles it is shown to in `meta.roles`. The maintainer sees the detail screens and most lists; the workers and the
    agent roles are also open to the hosting engineer; the run resume to the hosting engineer and the owner; the draft
    pull request to the owner. [`requireRole.ts`](src/router/requireRole.ts) lets a route through only to a user who
    holds one of those roles.
13. **The roles store.** [`currentRoles.ts`](src/stores/currentRoles/currentRoles.ts) holds the roles of the signed-in
    user, which [`fetchCurrentRoles.ts`](src/api/session/fetchCurrentRoles.ts) reads from the session, so that the guard
    and the screens agree.
14. **The client.** [`src/api/agentTeam/`](src/api/agentTeam/) holds the calls to the DevOps service.
    [`agentTeamClient.ts`](src/api/agentTeam/agentTeamClient.ts) reads the screens,
    [`agentTeamActions.ts`](src/api/agentTeam/agentTeamActions.ts) posts the maintainer's decisions (approve or revise a
    contract, stop, rerun or abandon a run, clear a blocker, send a verification to repair, follow or question a draft),
    and [`agentTeamTypes.ts`](src/api/agentTeam/agentTeamTypes.ts) gives the wire types.
15. **The screen state and the shared components.** [`src/views/agentTeam/shared/`](src/views/agentTeam/shared/) holds
    what every screen uses: [`useScreenState.ts`](src/views/agentTeam/shared/useScreenState.ts) for the loading, empty
    and error states, the shared list of [`list/`](src/views/agentTeam/shared/list/), the commit identifier and the
    offline and desktop-only notices.
16. **The fourteen views.** Each screen is a `*View.vue` in a folder of its own under
    [`src/views/agentTeam/`](src/views/agentTeam/), with its composables, types and components beside it. The detail
    screens are the work contract, the contract approval, the workers, the worker handoff, the integration, the candidate
    verification, the repair cycles, the draft pull request and the run resume. The lists are the work contracts, the agent
    roles, the worker handoffs, the verifications and the run checkpoints.
17. **The messages.** [`src/locales/agentTeam/`](src/locales/agentTeam/) holds one French and one English catalogue per
    screen, so that no label is written in a component.
18. **The Playwright tests.** [`e2e/agent-team/`](e2e/agent-team/) holds one folder per screen, with its data and its
    test, and [`support/`](e2e/agent-team/support/) the shared helpers. They run against the real images of
    [`compose.e2e.yaml`](../../compose.e2e.yaml), as [D120](../../docs/specs/06-decisions/ux/d120-png-mockups.md) requires,
    never a development server.

### The work screens

```mermaid
flowchart LR
    Route["router/routes.ts"] --> View["views/work/*"]
    View --> List["work/WorkListView.vue"]
    View --> Frame["work/WorkScreenFrame.vue"]
    List --> Frame
    Frame --> Client["api/work/workClient.ts"]
    Client --> Service["DevOps service /v1"]
    Frame --> Locales["locales/"]
```

The work screens read the agents' records and never write them. Each one follows the same path, from the route to the
service, with one read-only client.

19. **The routes and the menu.** [`routes.ts`](src/router/routes.ts) declares one route per work screen, under
    `/study-notes`, `/agent-pull-requests`, `/agent-tickets`, `/reproductions`, `/spec-check-reports` and `/specs-features`
    for the lists, and under `/study-notes/:id`, `/agent-pull-requests/:id` and their fix, and the other detail paths, for
    the detail screens. The items of the shell's menu are in [`navigation/`](src/navigation/), each with its label key. The
    work items and routes carry no role in their metadata.
20. **The read-only client.** [`workClient.ts`](src/api/work/workClient.ts) has three methods: `getRecord` reads one
    record, `getRootCause` reads the root cause of a reproduction, and `list` reads one page with its facets. It sends only
    `GET`, retries once on a network failure or a 5xx, answers `null` on a 404 and rejects any other failure with the typed
    error of `toApiError`. Its wire types are in [`workTypes.ts`](src/api/work/workTypes.ts): the study note, the agent pull
    request, the spec check report, the agent ticket, the reproduction and the root cause.
21. **The screen frame.** [`WorkScreenFrame.vue`](src/work/WorkScreenFrame.vue) loads the record through its `load` prop and
    sets `data-screen-state` to one of six values: offline, error, loading, empty, read-only or normal. It shows the offline
    banner while the console is offline, and a lock with its read-only message only when the record is read only
    (`record.readOnly`), so that the maintainer sees at once that nothing can be changed here. The same
    [`StateBadge.vue`](src/components/shared/StateBadge.vue) shows the state of a record. [`useOnline.ts`](src/network/useOnline.ts)
    gives the online state.
22. **The shared list view.** [`WorkListView.vue`](src/work/WorkListView.vue) is the list of every work list. It takes its
    columns, its facets and its key figures as props, reads one page through the client, and opens a row with the route
    its `openRoute` gives. [`boardStatus.ts`](src/work/boardStatus.ts) gives the board status to show, Backlog while the
    approval label is on (BR-F25-07), and [`MaskedText.vue`](src/work/MaskedText.vue) shows masked text, as the
    reproduction screen does.
23. **The views.** [`src/views/work/featureRequests/`](src/views/work/featureRequests/) holds the study, the spec pull
    request, the spec checks and the specs feature; [`src/views/work/bugs/`](src/views/work/bugs/) holds the reproduction,
    the root cause, the fix pull request and the product ticket; and [`src/views/work/lists/`](src/views/work/lists/) holds
    the six lists. Each view is one screen built on these components.
24. **The messages and the tests.** The labels come from the message catalogues of [`src/locales/`](src/locales/). The unit
    tests are in [`tests/work/`](tests/work/), and the Playwright tests of each screen are in
    [`e2e/work/`](e2e/work/), one folder per feature or bug, run against the real image of
    [`compose.e2e.yaml`](../../compose.e2e.yaml).

### The vulnerability screens

```mermaid
flowchart TD
    Routes["router/routes.ts: /vulnerability-cases and /vulnerability-cases/:advisory"] --> Guard["router/requireRole.ts"]
    Guard --> ListView["views/vulnerabilityCases/VulnerabilityCasesListView.vue"]
    Guard --> CaseView["views/vulnerabilityCase/VulnerabilityCaseView.vue"]
    ListView --> ListStore["stores/vulnerabilityCaseList/"]
    CaseView --> CaseStore["stores/vulnerabilityCase/"]
    ListStore --> Client["api/vulnerabilityCases/vulnerabilityCasesClient.ts"]
    CaseStore --> Client
    Client --> Service["DevOps service /v1/vulnerability-cases"]
```

The vulnerability screens read and change the cases of the DevOps service through one client. The list and the case each
have their own store, and each view is built from its own components.

25. **The routes and the role guard.** [`routes.ts`](src/router/routes.ts) declares two routes: `/vulnerability-cases` for
    the list, and `/vulnerability-cases/:advisory` for one case, found by its advisory. Both carry the roles `maintainer` and
    `hosting-engineer`, and [`requireRole.ts`](src/router/requireRole.ts) sends anyone else to `home?notAllowed=1`.
26. **The client and the stores.** [`src/api/vulnerabilityCases/`](src/api/vulnerabilityCases/) is the one client of the
    vulnerability cases. It reads a page of cases and one case with its history, and it opens, changes, confirms and closes
    a case, sends the report of a deadline and records the fix. [`vulnerabilityCaseList`](src/stores/vulnerabilityCaseList/vulnerabilityCaseList.ts)
    holds the list's filters, facets and selection, and [`vulnerabilityCase`](src/stores/vulnerabilityCase/vulnerabilityCase.ts)
    holds one case and its status: idle, loading, ready, missing or error.
27. **The views and components.** [`VulnerabilityCasesListView.vue`](src/views/vulnerabilityCases/VulnerabilityCasesListView.vue)
    draws the list with the KPI strip, the table, the facets and the bulk bar of
    [`src/components/vulnerabilityCaseList/`](src/components/vulnerabilityCaseList/).
    [`VulnerabilityCaseView.vue`](src/views/vulnerabilityCase/VulnerabilityCaseView.vue) draws one case with the header,
    the deadline rows, the timeline and the actions of [`src/components/vulnerabilityCase/`](src/components/vulnerabilityCase/).
28. **The messages and the tests.** The labels are in [`src/locales/vulnerabilityCases/`](src/locales/vulnerabilityCases/)
    and [`src/locales/vulnerabilityCase/`](src/locales/vulnerabilityCase/), in English and French. The Playwright tests are
    in [`e2e/vulnerability/`](e2e/vulnerability/), one file per screen, and they answer the case API with stand-ins from
    [`e2e/fixtures/vulnerabilityCasesApi.ts`](e2e/fixtures/vulnerabilityCasesApi.ts).

## 🕸️ Code graph

![graphify graph of frontend/devops](.graphify/graph.svg)

The graph is drawn by [graphify](https://github.com/safishamsi/graphify) from the code of this folder, its tests left
out: each node is a module, a class, a function or a method, each colour a community of code that works together, and a
dashed edge a link graphify inferred rather than read. The [graph report](.graphify/GRAPH_REPORT.md) lists its
communities and its most connected nodes.

```bash
python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops
```

## 📁 Structure

```text
devops/
├── e2e/                    # Playwright tests of the intake, list, duplicates, triage, agent-team and work screens
│   ├── work/               # One folder per work feature, bug and list
│   ├── agent-team/         # One folder per agent-team screen, with its data and test, and support/
│   └── vulnerability/      # The Playwright tests of the vulnerability case and of the cases list
├── src/
│   ├── api/                # The calls to the DevOps service, one folder per kind of call
│   │   ├── agentPullRequest/ # The revisions client and its wire types
│   │   ├── agentRun/       # The rights, costs and quality clients and their wire types
│   │   ├── approval/       # The approvals client and its wire types
│   │   ├── agentTeam/      # The agent-team client, its actions and its wire types
│   │   ├── duplicates/     # duplicatesClient and the wire types of the duplicates
│   │   ├── intake/         # intakeClient, its IntakeError and its wire types
│   │   ├── session/        # fetchCurrentRoles, the roles of the signed-in user
│   │   ├── triages/        # triagesClient and the wire types of the triages
│   │   ├── vulnerabilityCases/ # vulnerabilityCasesClient, the one client of the vulnerability cases, and its wire types
│   │   └── work/           # workClient, the read-only client of the agents' records, and its wire types
│   ├── app/                # createDevopsApp, which assembles the app
│   ├── components/
│   │   ├── duplicates/     # DuplicateRow, a row of the Duplicates screen
│   │   ├── shared/         # The shared components: tables, forms, messages, badges, charts, loading and offline states
│   │   ├── triage/         # The triage board's row, badges and severity select
│   │   ├── triageList/     # The triages list's table, facets, KPI strip and bulk bar
│   │   ├── vulnerabilityCase/ # The case's header, deadline rows, timeline and actions
│   │   └── vulnerabilityCaseList/ # The cases list's table, facets, KPI strip and bulk bar
│   ├── composables/
│   │   └── connection/     # useConnection, the online state of the console
│   ├── format/             # formatTarget and formatTimeLeft, the times of the triage
│   ├── i18n/               # The i18n plugin
│   ├── locales/            # The English and French messages, one folder per group of screens
│   │   ├── agentPullRequest/ # The revisions catalogues, in English and French
│   │   ├── agentRun/       # The agent rights, costs and runs catalogues, in English and French
│   │   ├── agentTeam/      # The agent-team catalogues, one per screen, in English and French
│   │   ├── approval/       # The governance catalogues, one per screen, in English and French
│   │   ├── vulnerabilityCase/ # The catalogue of the vulnerability case, in English and French
│   │   └── vulnerabilityCases/ # The catalogue of the vulnerability cases list, in English and French
│   ├── lists/              # usePagedList, the paging of a list
│   ├── navigation/         # The items of the shell's navigation
│   ├── network/            # Load progress and the online state
│   ├── router/             # The router, its routes and the role guard requireRole.ts
│   ├── screenshot/         # The masking of a screenshot
│   ├── shell/              # AppShell, the frame of every page
│   ├── work/               # WorkScreenFrame, WorkListView and the state helpers of the work screens
│   ├── stores/             # The Pinia stores, one folder each: currentRoles, duplicates, triageBoard, triageList, vulnerabilityCase and vulnerabilityCaseList
│   ├── styles/             # The tokens' stylesheet
│   └── views/
│       ├── agentPullRequest/ # RevisionsView, the revisions of the agents' pull requests
│       ├── agentRun/       # The agent rights, costs and runs views
│       ├── approval/       # The approvals, approvals list and agent quality views
│       ├── agentTeam/      # The fourteen agent-team views, with their shared screen state
│       │   ├── shared/     # useScreenState, the shared list, the commit identifier and the notices
│       │   └── ...         # One folder per screen: its types, composables and components
│       ├── bugOrFeatureRequests/ # The aggregated list of bug or feature requests
│       ├── duplicates/     # The Duplicates screen
│       ├── intake/         # intakeRoutes, the routes of the intake
│       ├── lists/          # listRoutes, the routes of the aggregated lists
│       ├── reportBug/      # ReportBugView and the screenshot masker
│       ├── requestFeature/ # RequestFeatureView
│       ├── shared/         # AggregatedList, the table of the aggregated lists
│       ├── triageBoard/    # The triage board
│       ├── triages/        # The triages list
│       ├── userFeatures/   # The user features list
│       ├── userTicket/     # UserTicketView and its routes
│       ├── userTickets/    # The user tickets list
│       ├── vulnerabilityCase/ # VulnerabilityCaseView, the vulnerability case screen
│       ├── vulnerabilityCases/ # VulnerabilityCasesListView, the vulnerability cases list
│       └── work/           # The work views: bugs, featureRequests and lists of the agents' records
├── tests/                  # Vitest unit tests: stores, clients, formats, states and stand-in servers
│   └── work/               # The tests of the work frame, the list view, the badges and the masked text
├── Dockerfile              # The image: a Node build, then nginx
├── nginx.conf              # Serves the app and proxies /v1/ to the service
├── index.html              # The page that mounts the app
├── package.json            # The package @simpleerp/devops
└── vite.config.ts          # The Vite build and the Vitest settings
```

The tell-the-customer part of the tree is in the same folders, one sub-folder per entity:

```text
frontend/devops/
├── src/
│   ├── requests/                  # plainStatus.ts, publicRequest.ts and requestTypes.ts: the plain words and the public list
│   ├── api/                       # requestStatus, requestVote, factoryOffer and requestsAssistant clients and types
│   ├── stores/                    # requestStatus, requestVote, factoryOffer and requestsAssistant Pinia stores
│   ├── locales/                   # requestStatus, requestVote, factoryOffer and requestsAssistant messages, in fr and en
│   ├── views/
│   │   ├── tell-the-customer/     # MyRequests, Shipped, CustomOffer, RequestsAssistant and PublicRequests views
│   │   └── lists/                 # RequestStatusListView, VotesListView and listRoutes.ts
│   └── components/requests/       # RequestStatusBadge.vue, the status badge
└── e2e/
    ├── tell-the-customer/         # Playwright tests of the five customer screens
    └── lists/                     # Playwright tests of the request status and votes lists
```

## 🚀 Usage

Run every command from the root of the repository, with pnpm (Node 22):

```bash
pnpm install --frozen-lockfile
pnpm --filter ./frontend/devops run dev
pnpm --filter ./frontend/devops run lint
pnpm --filter ./frontend/devops run typecheck
pnpm --filter ./frontend/devops run build
```

## 🔧 Configuration

| Setting | Where | Default | What it does |
| --- | --- | --- | --- |
| `ERP_DEVOPS_URL` | The image, read by nginx | `http://devops:8000` | The address of the DevOps service that `/v1/` is proxied to |
| `ERP_DEVOPS_PORT` | `compose.e2e.yaml` | `8081` | The host port the console is published on |
| `ERP_E2E_BASE_URL` | Playwright | `http://localhost:8081` | The address of the console the end-to-end tests open |

## ✅ Testing

Unit tests use Vitest in jsdom: the masking of pixels, the clients against a stand-in server, the stores of the
Duplicates and triage screens, the formats of the times, the states and the online composable, the paging of lists and
the catalogues of messages.

```bash
pnpm --filter ./frontend/devops run test
```

The tell-the-customer screens are tested by the clients of [`tests/api/`](tests/api/) (`requestStatus`, `requestVote`,
`factoryOffer` and `requestsAssistant`), by the stores of [`tests/stores/`](tests/stores/), by the status mapping in
[`plainStatus.spec.ts`](tests/requests/plainStatus.spec.ts) and by the badge in [`tests/components/requests/`](tests/components/requests/).
Their Playwright tests are in [`e2e/tell-the-customer/`](e2e/tell-the-customer/), one file per screen, and the two lists
in [`e2e/lists/`](e2e/lists/). They answer the API with stand-ins, as the vulnerability tests do.

```bash
pnpm --filter ./frontend/devops exec playwright test e2e/tell-the-customer e2e/lists
```

The vulnerability screens have their Playwright tests in [`e2e/vulnerability/`](e2e/vulnerability/), one file for the
cases list and one for the case. They answer the case API with stand-ins, so they test the console against the contract
of ticket `T1.28` rather than against a running service.

```bash
pnpm --filter ./frontend/devops exec playwright test e2e/vulnerability
```

The work screens have their own unit tests in [`tests/work/`](tests/work/) and Playwright tests in
[`e2e/work/`](e2e/work/), which open each work screen against the real image.

The end-to-end tests are Playwright tests in [`e2e/`](e2e/). They open the three intake screens, the three lists, the
Duplicates screen, the Triage board and the Triages list, in light and dark mode, and check them with axe. They run against the real image started by
[`compose.e2e.yaml`](../../compose.e2e.yaml), never a development server. Point them at the running image with
`ERP_E2E_BASE_URL`:

```bash
ERP_E2E_BASE_URL=http://localhost:8081 pnpm --filter ./frontend/devops exec playwright test
```

## 📖 Related documentation

- [FL-F25-01 Intake](../../docs/specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md) and the
  [DevOps agents feature](../../docs/specs/02-functional/f25-devops-agents/README.md)
- [D388 Hosted edition, open core](../../docs/specs/06-decisions/vision/d388-hosted-edition-open-core.md)
- [DevOps design page](../../docs/technical/operations/devops.md)
- [Front end design](../../docs/technical/architecture/frontend.md) and the [front ends folder](../README.md)

<p align="center"><sub>Part of <a href="../../README.md">SimpleERP</a>, the open-source, self-hosted, AI-native ERP · the closed hosted service's console</sub></p>
