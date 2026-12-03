# T1.33: Governance screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-33) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: govern, tell, and build a P2 ticket
- **Epic:** [E1.6 Approve and govern](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): approve and govern the agents' work, with run records, the revision workflow, costs and quality figures, and the governance screens

## What it delivers

- The five governance screens and two lists of F25 in `frontend/devops`: Approvals, Revisions, Agent rights, Agent costs, Agent quality, and the lists Approvals and Agent runs, as the roadmap row of [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-33) states.
- Only a maintainer sees Approve; the rights screen is the hosting engineer's and the quality screen the maintainer's, as the [🔑 Permissions](../../specs/02-functional/f25-devops-agents/permissions.md) matrix sets.
- A Playwright test for each screen, in `frontend/devops/e2e/`, against the real images (TKT-21).
- The front end sits in `frontend/devops`, which the roadmap places in the private repository of the closed hosted services, laid out like this one, as [🏗️ Repository layout](../../technical/architecture/repository-layout.md) says: "Outside this repository: the closed hosted services".

## Features, use cases and business rules

- [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md)
- [📝 UC-F25-17 Control the agents' rights and audit](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)
- [📝 UC-F25-18 Follow the agents' costs and budgets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)
- [📝 UC-F25-19 Measure the quality of the agents' work](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [🗃️ E-F25-13 Spec check report](../../specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md)
- [🗃️ E-F25-14 Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the closed hosted services, `frontend/devops` among them, live outside this repository and are laid out like it.

## Screens touched

- [🖥️ S-F25-12 Approvals](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md)
- [🖥️ S-F25-13 Revisions](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md)
- [🖥️ S-F25-17 Agent rights](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md)
- [🖥️ S-F25-18 Agent costs](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md)
- [🖥️ S-F25-19 Agent quality](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md)
- [🗂️ S-F25-L08 Approvals](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l08-approvals.md)
- [🗂️ S-F25-L10 Agent runs](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l10-agent-runs.md)

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): 95 % of screens within 1 second, and lists paged on the server with the first page within 1 second, as each use case's non-functional notes say.

## Acceptance criteria

1. **Given** Playwright tests, **when** they run against the real images, **then** each of the five screens and two lists of this ticket is covered. (roadmap row of [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-33))
2. **Given** a user who is not a maintainer, **when** the Approvals screen opens, **then** Approve is not shown, and a hosting engineer reads it only. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
3. **Given** the hosting engineer and the maintainer, **when** each opens the rights screen and the quality screen, **then** the rights screen is the hosting engineer's and the quality screen the maintainer's, as the permissions matrix sets. ([📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))
4. **Given** a ticket approved, **when** the maintainer is done, **then** it is Ready. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
5. **Given** a ticket refused, **when** the maintainer is done, **then** it becomes a public vote. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
6. **Given** spec checks failing, **when** the maintainer reviews, **then** the ticket waits. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
7. **Given** a comment on an agent pull request, **when** it is sent, **then** the agent revises and the checks pass, and an agent that cannot revise hands over to the maintainer. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-13](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md))
8. **Given** rights removed, **when** saved, **then** they are applied; **given** a merge right asked, **when** saved, **then** it is refused; **given** the audit, **when** opened, **then** all reads show. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
9. **Given** 214.00 EUR spent, **when** the costs are read, **then** they show per kind; **given** a budget set, **then** warnings show; **given** the stop reached, **then** it stops. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-18](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md))
10. **Given** 71 % approved first time, **when** read, **then** it is shown with the spec checks pass rate, and few runs say so. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))
11. **Given** any of these screens, **when** it loads, **then** its states of the screen page (normal, empty, loading, error, read-only, offline) show as specified. ([🖥️ S-F25-12](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md))

## Out of scope

- The data and services behind the screens (run records, revision workflow, costs and quality figures), see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), [T1.23](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06) and [T1.25](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-25).
- The feature and bug work screens, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-32).
- The customer's request screens, see [T1.26](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26).

## Assumptions

- The roadmap graph gives T1.09, T1.23 and T1.25 as prerequisites; the ticket row names no other, so the services behind the screens are taken as built by them.
- `frontend/devops` is taken as the folder of the private repository of the closed hosted services, as the P1 page says, so its tooling follows the layout of this repository.
- The acceptance criteria of the use cases are terse; they are written as given, with no behaviour added.
- The entities' lifecycles in the screen pages are not restated here.
