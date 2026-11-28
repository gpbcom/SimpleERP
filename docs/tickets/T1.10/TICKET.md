# T1.10: Worker worktrees and committed handoffs

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.10](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-10) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature.
- **Epic:** [E1.2](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): The agent team in the CI, on the harness of `.claude/` (`.claude`, `.github`).

## What it delivers

- Each implementation role in its own worktree and branch, created from the contract's recorded starting commit, as [UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md) describes.
- The structured worker handoff (role, worktree, branch, starting commit, commits in order, files changed, each check with its command and exit code, blockers), as [E-F25-21](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md) and [UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md) define it.
- The handoff check against the branch, the recorded check runs and the contract, built on `ticket_tree.py start` and `handoff` (roadmap row), as [DevOps](../../technical/operations/devops.md) describes the agent team.

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔁 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📝 UC-F25-31 Build in isolated worktrees](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [📝 UC-F25-32 Hand over a worker's result](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)
- [📏 BR-F25-24 One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-25 A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-22 A contract gives each role its own files](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [🗃️ E-F25-21 Worker handoff](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the DevOps agents as a team build an approved ticket in worktrees from one starting commit (decision D567, listed above).
- [🏗️ Development process](../../technical/delivery/development-process.md): today's harness runs every worker in its own worktree and hands its changes off uncommitted (TKT-5), which this ticket extends to committed handoffs.

## Screens touched

- ➖ No screen: the ticket changes only `.claude`; the screens [S-F25-31](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md) and [S-F25-32](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md) are built by T1.34.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications of T1.10 give it a measure.

## Acceptance criteria

1. **Given** an approved contract with three roles that have tasks, **when** the workers start, **then** each has its own worktree and branch from the same recorded starting commit, and no two roles share a worktree or a branch. ([📏 BR-F25-24](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [📝 UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md))
2. **Given** a worker, **when** it tries to write a file its role does not own, **then** the write is refused and recorded as a blocker. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md))
3. **Given** a handoff that lists 2 commits while its branch holds 3 after the starting commit, **when** it is checked, **then** it is refused and the missing commit is named. ([📏 BR-F25-25](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))
4. **Given** a handoff with a required check that has no exit code, **when** it is checked, **then** it is refused. ([📏 BR-F25-25](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))
5. **Given** a handoff whose commits change a file another role owns, **when** it is checked, **then** it is refused and the file and its owner are named. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))
6. **Given** a handoff whose starting commit differs from the contract's, **when** it is checked, **then** it is refused and nothing of it is integrated. ([📏 BR-F25-24](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))
7. **Given** a complete handoff with every required check at exit code 0, **when** it is checked, **then** it is Accepted. ([📏 BR-F25-25](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))

## Out of scope

- The work contract and its approval, see [T1.07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-07).
- Integration of the accepted commits in dependency order, see [T1.13](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-13).
- Verification of the candidate commit and repair cycles, see [T1.14](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-14).
- The agent workers and worker handoff screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap row names no budget, so the ticket touches none.
- Criterion 2 and the fix-test-first check of [BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md) are taken only as far as the roadmap row says (file ownership refused); the failing-test-before-fix check is left to the tickets of FL-F25-03.
- The handoff is stored as a file of the run's evidence, as E-F25-21 says it is exported; the specifications settle no format, so the choice is left to the plan.
