# T1.23: Revisions from maintainers' comments

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.23](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-23) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.6 Approve and govern](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): run records; revision workflow; costs and quality figures; governance screens

## What it delivers

- A workflow in `.github` where a maintainer approves or refuses an agent's ticket, or asks for changes, by a comment on its issue or pull request. Each decision is kept as an approval (ticket, maintainer, decision, reason) that names who gave it and when, as [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md) and [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md).
- A revision comment starts the agent again on the same branch, as [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md).
- A comment from anyone but a maintainer starts no revision run. A refusal declines the request with its reason.

## Features, use cases and business rules

- [📝 UC-F25-12 Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)
- [📝 UC-F25-13 Ask the agents for changes](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md)
- [🔀 FL-F25-04 Approve and govern](../../specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)
- [🗃️ E-F25-08 Approval](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📜 D434 Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): `.github/workflows/` holds "ci, stage, release, and the DevOps agents' workflows (D437)", where this ticket's workflow lives.
- Built on the label guard of T1.03 and the run record of T1.12, its prerequisites in the ticket graph.

## Screens touched

- ➖ No screen: the ticket changes only `.github`; the approval and revision screens [S-F25-12](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-12-approvals.md) and [S-F25-13](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-13-revisions.md) are built by T1.33.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure.

## Acceptance criteria

1. **Given** a maintainer's revision comment on an agent's issue or pull request, **when** it is posted, **then** a revision run starts again on the same branch. ([📝 UC-F25-13](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md))
2. **Given** a comment from anyone who is not a maintainer, **when** it is posted, **then** no revision run starts. (roadmap done-when of T1.23, [📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md))
3. **Given** a maintainer refuses an agent's ticket, **when** the refusal is recorded, **then** the request is declined with its reason and stays public as a vote. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
4. **Given** a maintainer approves or refuses, **when** the decision is kept, **then** the [🗃️ E-F25-08](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md) approval names who gave it and when. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md))
5. **Given** an agent has revised its pull request, **when** the revision run ends, **then** the checks run and the pull request is left for the maintainer, never merged by an agent. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-13](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md))
6. **Given** the revision cannot be made, **when** the agent is stuck, **then** the matter goes to the maintainer. ([📝 UC-F25-13](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-13-ask-the-agents-for-changes.md))

## Out of scope

- The approval and revision screens, see [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-33).
- The agents' costs and quality figures, see [T1.25](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-25).
- The run record, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).
- The public vote list on declined requests, see [E1.7](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics).

## Assumptions

- The specifications do not say how a maintainer is recognised in a comment; the most conservative option is taken: only the repository maintainers (U47) of [D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md) count, and any other author starts nothing.
- [E-F25-08](../../specs/02-functional/f25-devops-agents/data/e-f25-08-approval.md) lists the fields ticket, maintainer, decision and reason only; the time of the decision is taken from the comment's own date, since the roadmap asks that each approval name who gave it and when.
- Criteria 5 and 6 come from the generic acceptance criteria of UC-F25-13 ("revised", "checks passed", "stuck goes to the maintainer"), read as in the use case's main and error flows.
- The roadmap names no budget for this ticket and the specifications' performance notes apply to screens, which this ticket builds none of.
