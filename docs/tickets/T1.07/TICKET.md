# T1.07: Work contract and its approval

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-07) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.2 The agent team in the CI](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the team of agent roles that turns an approved ticket into a verified draft pull request, on the harness of `.claude/`

## What it delivers

- The architect writes the work contract of an approved ticket from its task graph: acceptance criteria and the check of each, shared API and data contracts, each file owned by one role, tasks and their order, required checks, and the evidence each handoff carries, as [E-F25-19](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md) and [UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md).
- The contract is posted on the ticket, and a maintainer approves, revises or refuses it; an approval holds for one version, as [UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md).
- The contract check that refuses a file owned by two roles and a file the ticket changes that no role owns, as [BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md).
- The gate that keeps every worker from starting before the approval, and puts the contract back to Draft on any change after it, as [BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md).
- It works in `.claude` and `.github` only, and builds on the agents of T1.05 and the workflow of T1.04 (its prerequisites in the ticket graph).

## Features, use cases and business rules

- [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md): Write the work contract of a ticket
- [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md): Approve the work contract
- [📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md): A contract gives each role its own files
- [📏 BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md): No worker starts before the contract is approved
- [📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md): Approval before Ready; the contract adds to the ticket's approval and never replaces it
- [🗃️ E-F25-19](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md): Work contract
- [🔀 FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md): The agent team builds an approved ticket
- [📜 D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md): The agent team: roles, contract, worktrees, one-commit verification
- [📜 D434](../../specs/06-decisions/f25-devops-agents/d434-maintainer-approval-label.md): Maintainers approve agents' work

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): "an approved ticket is built by agent roles (architect, back end, front end, tests, read-only reviewer, release) under a work contract the maintainer approves, in worktrees from one starting commit".

## Screens touched

- ➖ No screen: the ticket changes `.claude` and `.github` only; the work contract and approval screens (S-F25-29, S-F25-30) belong to the console of T1.34.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** a contract with a file owned by two roles, **when** the contract check runs, **then** the overlap is flagged with the file and both roles, and the contract cannot be approved. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
2. **Given** a file the ticket changes that no role owns, or an acceptance criterion with no task or no check, **when** the contract check runs, **then** it is listed as a gap on the contract. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
3. **Given** a ticket that still carries the approval label, **when** a maintainer starts the agent team on it, **then** the start is refused and no contract is written. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
4. **Given** a bug ticket, **when** the architect writes its contract, **then** the first task is the test engineer's failing test and every fix task depends on it. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
5. **Given** a proposed contract, **when** a maintainer opens it, **then** it shows the starting commit and one owner for each file the study note names. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
6. **Given** a proposed contract with an overlap, **when** the maintainer approves it, **then** the approval is refused and the overlap is shown. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))
7. **Given** a proposed contract, **when** an agent role or a user who is not a maintainer tries to approve it, **then** it is refused and the attempt is audited. ([📏 BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))
8. **Given** a Proposed contract, **when** no maintainer has approved it, **then** no worker starts and no worker commit is made. ([📏 BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))
9. **Given** an approved contract, **when** the architect changes it, **then** it goes back to Draft and no worker starts a new task until a maintainer approves the new version. ([📏 BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))
10. **Given** a ticket whose approval label was put back, **when** the maintainer approves its contract, **then** the approval is refused and the run stops; the contract adds to the ticket's approval and never replaces it. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))

## Out of scope

- The worktrees, the starting commit of each worker and the committed handoffs, see [T1.10](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-10).
- Integration of the workers' commits in dependency order, see [T1.13](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-13).
- The work contract and contract approval screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics).
- The agent roles and the workflow on the isolated runners, see [T1.05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-05) and [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).

## Assumptions

- The roadmap row names no design page; [DevOps](../../technical/operations/devops.md) is linked because it describes the agent team under a maintainer-approved work contract. It marks the team design as Proposed.
- The acceptance criteria are the roadmap's "done when" plus the criteria of UC-F25-29 and UC-F25-30 that the contract check, the approval gate and the architect's contract cover in `.claude` and `.github`; the screen-bound parts of those use cases (S-F25-29, S-F25-30) are left to T1.34.
- The start-refusal when the approval label is on (criterion 3) is enforced in the workflow of `.github`, since BR-F25-23 says the approval is enforced by the tooling and not by the agents' instructions.
