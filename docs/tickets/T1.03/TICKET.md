# T1.03: Approval label guard

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.03](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-03) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.1 Runners, access and approval gates](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the runners' cluster, the agents' access and the approval gates, in `infra/terraform`, `infra/helm` and `.github`

## What it delivers

- The workflow, in `.github`, that runs on label and project-status events and reports and reverts any removal of `needs-maintainer-approval` and any status move made by someone who is not a maintainer, the agents' and the intake's Apps included, as [D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md) decides.
- Backlog as the only status allowed while the label is on, as [BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md) states.
- The tests of the workflow, covering both events (the label removal and the status move).

## Features, use cases and business rules

- [📜 D441: The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)
- [📜 D434: Maintainers approve agents' work](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md)
- [📜 D452: Repository maintainers apart from hosting engineers](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)
- [📏 BR-F25-07: Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📝 UC-F25-12: Approve or refuse agents' tickets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md)

## Technical pages it builds on

- [🏗️ Development process](../../technical/delivery/development-process.md): "One created by an agent carries `needs-maintainer-approval` and stays in Backlog until a maintainer removes the label", and the board columns the guard protects.

## Screens touched

- ➖ No screen: the ticket changes `.github` only, a workflow and its tests, and builds no front end.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure, apart from the one-minute restore, see the assumptions.

## Acceptance criteria

1. **Given** the label `needs-maintainer-approval` is on an agent-created ticket, **when** the agents' App removes it, **then** the workflow puts it back and posts a report. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📜 D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md))
2. **Given** the label is on a ticket, **when** someone who is not a maintainer moves its card out of Backlog, **then** the workflow moves it back to Backlog and reports it. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📜 D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md))
3. **Given** the label is on a ticket, **when** the intake's App removes it or moves the card, **then** the workflow reverts it like any other non-maintainer. ([📜 D441](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md))
4. **Given** a maintainer (U47) removes the label, **when** the workflow runs, **then** it leaves the removal alone and the card may go to Ready. ([📝 UC-F25-12](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-12-approve-or-refuse-agents-tickets.md), [📜 D452](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md))
5. **Given** the workflow's tests, **when** they run, **then** they cover both events, the label event and the project-status event.

## Out of scope

- The agents' GitHub Apps and the branch protection that requires a maintainer's review, see [T1.02](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-02).
- The workflow that runs the Claude Code Action on the isolated runners, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).
- The Approvals screen of the maintainer (S-F25-12) and the work contract's own approval, see [T1.07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-07).

## Assumptions

- The roadmap's "a label removed by the agents' App is put back within a minute" (sprint S05, what can be shown) is read as a target for the workflow's reaction time, not as a budget page.
- D441 names the harness ticket GH-23 (pull request #24) as the builder of this workflow and counts it as pending until merged; this ticket is taken as that work, and no earlier implementation is assumed.
- How the workflow tells a maintainer from another actor (a list of logins, a team) is not settled by the specifications; the most conservative option is taken: only the repository maintainers (U47) count, every App and every other actor is reverted.
