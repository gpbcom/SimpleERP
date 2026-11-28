# T1.14: Verification and repair cycles

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.14](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-14) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.2: The agent team in the CI](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the agent team of FL-F25-08 on the harness of `.claude/`, in the CI

## What it delivers

- The test engineer runs every required check of the work contract on the candidate commit, and the read-only reviewer answers PASS or CHANGES_REQUESTED for that commit, both kept as one verification, as [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md) and [🗃️ E-F25-22](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md) set it.
- The repair of a rejected candidate by the roles that own the files, at most twice, as [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md) sets it.
- The work lives in `.claude` (the roadmap row's Where), on the harness the agent team already uses, as [🏗️ DevOps](../../technical/operations/devops.md).

## Features, use cases and business rules

- [📝 UC-F25-34: Verify the candidate commit](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)
- [📝 UC-F25-35: Repair a rejected candidate](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)
- [📏 BR-F25-27: An approval belongs to one commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)
- [📏 BR-F25-28: Two repair cycles at most, then a maintainer decides](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)
- [🗃️ E-F25-22: Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [🔀 FL-F25-08: The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the target design of the agent team (roles under a work contract, verification on one candidate commit, two repair cycles at most).

## Screens touched

- ➖ No screen: the ticket works in `.claude` and builds no front end; the verification and repair screens S-F25-34 and S-F25-35 are built by T1.34.

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** a candidate commit whose checks all pass and a PASS from the code reviewer, **when** the verification ends, **then** it is Passed for that commit and names its full identifier. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
2. **Given** a Passed verification, **when** a new commit is pushed to the branch, **then** the verification becomes Superseded and the new commit is verified again. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
3. **Given** a required check that cannot run, **when** the test engineer records it, **then** the verification is Blocked and never Passed. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
4. **Given** a verification in progress, **when** the test engineer changes a source file or weakens a test, **then** the change is refused and recorded. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
5. **Given** a front end whose tests passed only with mocks, **when** the code reviewer reads the evidence, **then** it returns CHANGES_REQUESTED with the missing full-flow test as a finding. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
6. **Given** a verification with CHANGES_REQUESTED and no cycle used, **when** the repair runs, **then** the findings go to the roles that own the files and a new candidate is verified. ([📏 BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md))
7. **Given** a run with two repair cycles used, **when** the code reviewer rejects again, **then** no third cycle starts and the blockers go to the maintainer. ([📏 BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md))
8. **Given** a worker that removes a failing assertion, **when** it hands over, **then** the handoff is refused and the finding stays open. ([📏 BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md))
9. **Given** a finding in a file no role owns, **when** the architect assigns it, **then** a contract change is asked and no worker starts before the maintainer approves it. ([📏 BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md))

## Out of scope

- The integration of the workers' commits into the candidate commit, see [T1.13](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-13).
- The draft pull request and the run checkpoints, see [T1.15](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-15).
- The verification and repair screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap row names no technical requirement; the only design page found that settles the agent team's verification is `docs/technical/operations/devops.md`, which says the target design is specified and not built yet.
- The roadmap row says the reviewer answers PASS or CHANGES_REQUESTED and a repair is "at most twice"; the cycle numbering (0 for the first candidate, then 1 or 2) is taken from E-F25-22.
- A repository may set fewer than two cycles (BR-F25-28 "Configurable"); this ticket delivers the limit of two as the maximum only.
