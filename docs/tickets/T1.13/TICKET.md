# T1.13: Integration in dependency order

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.13](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-13) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared (goal: the team turns an approved ticket into a verified draft pull request; features and bugs are prepared end to end)
- **Epic:** [E1.2 The agent team in the CI](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the agent roles, work contract, handoffs, integration, verification and draft pull request of FL-F25-08, on the harness of `.claude/`, with no second set of agents

## What it delivers

- The release engineer creates the integration branch from the contract's recorded starting commit and applies the accepted handoffs' commits in the contract's dependency order, as [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) describes (main flow steps 1 to 3).
- A pick that does not apply is aborted, the integration stops, and the conflict, with its files, roles and commits, goes back to the architect, as [BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md) states; the release engineer never edits a file, chooses a side or merges.
- A clean integration records its head as the one candidate commit for verification (UC-F25-33 main flow steps 4 and 5); the changed contract of a conflict needs a new approval ([BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)).
- It is built on `ticket_tree.py integrate` (roadmap row), in `.claude`.
- Tests cover both paths: a clean integration and a conflicting pick.

## Features, use cases and business rules

- [📝 UC-F25-33 Integrate the workers' commits](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md): the use case this ticket delivers.
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md): the flow it belongs to.
- [📏 BR-F25-26 A conflict goes back to the architect, never guessed](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md)
- [📏 BR-F25-23 No worker starts before the contract is approved](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)
- [📏 BR-F25-25 A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md): the precondition, every handoff Accepted.
- [📏 BR-F25-24 One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md): the integration branch starts from the starting commit.
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-11 Agents metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [🗃️ E-F25-21 Worker handoff](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [🗃️ E-F25-19 Work contract](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)
- [🗃️ E-F25-20 Agent role](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the "DevOps agents as a team" paragraph, where an approved ticket is built by agent roles under a work contract, in worktrees from one starting commit and verified on one candidate commit.

## Screens touched

- ➖ No screen: the ticket changes `.claude` only and builds no front end; the integration screen [S-F25-33](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md) belongs to the console of the closed service, built by T1.34.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure of `docs/specs/05-non-functional/`.

## Acceptance criteria

1. **Given** a clean integration, **when** the release engineer integrates, **then** it gives one candidate commit. (roadmap "done when", [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md))
2. **Given** a conflicting pick, **when** the release engineer applies it, **then** the run stops with nothing edited or merged by the release engineer, and the changed contract needs a new approval. ([BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md))
3. **Given** tests of the integration, **when** they run, **then** they cover both the clean path and the conflicting path. (roadmap "done when")
4. **Given** three accepted handoffs where T0 comes before T1 and T1 before T3, **when** the release engineer integrates, **then** their commits are applied in that order on a branch created from the starting commit. ([UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) criterion 1, [BR-F25-24](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md))
5. **Given** a commit that conflicts, **when** the release engineer applies it, **then** the pick is aborted, no file is edited to resolve it, and the conflict goes to the architect. ([BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) criterion 2)
6. **Given** a conflict that leads the architect to change the contract, **when** the new version is proposed, **then** no worker resumes before a maintainer approves it. ([BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) criterion 3)
7. **Given** a clean integration with every required check at exit code 0, **when** the last commit is applied, **then** the head is recorded as the candidate commit. ([UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) criterion 4)
8. **Given** an integration that has ended, **when** the maintainer opens the base branch, **then** it is unchanged: nothing was merged or deployed. ([BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md) criterion 5)

## Out of scope

- Verification of the candidate commit and the repair cycles, see [T1.14](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-14).
- The draft pull request and the run checkpoints (resume of an interrupted run), see [T1.15](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-15).
- The worktrees and the committed handoffs this ticket applies, see [T1.10](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-10); the work contract and its approval, see [T1.07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-07).
- The integration screen S-F25-33, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap row says "built on `ticket_tree.py integrate`" and no specification names the script's files; the ticket extends the harness in `.claude` and adds no second set of agents (T1.05, CS-1).
- Running the required checks once on the integration branch (UC-F25-33 step 4) and recording the candidate commit are taken as part of this ticket, since the use case places them in the integration; the verification itself is T1.14.
- Waiting on the maintainer's re-approval of a changed contract is the approval of T1.07; this ticket only puts the conflict back to the architect and stops.
