# T1.05: Agent roles for the CI

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-05) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground. Sprint goal: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature.
- **Epic:** [E1.2 The agent team in the CI](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the team of [FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md), built on the harness of `.claude/`.

## What it delivers

- The six roles of D567 (architect, backend engineer, frontend engineer, test engineer, code reviewer, release engineer) as agent roles of [E-F25-20](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md), mapped on the agents of `.claude/agents/`: planner as architect, implementer, frontend-implementer, test-writer and verifier as test engineer, reviewer read only, integrator as release engineer; each with its tools.
- A CI mode of the harness that the workflow of T1.04 starts, as [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) puts the agents in the CI on the Claude Code harness, reading `CLAUDE.md` and `.claude/`.
- The [permissions](../../specs/02-functional/f25-devops-agents/permissions.md) of each role: the code reviewer reads only, no role merges, deploys, sets Ready or removes the approval label.
- No second set of agents is added (roadmap done-when, CS-1).

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-08: The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📝 UC-F25-31: Build in isolated worktrees](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md): each role holds only the tools its record lists, and the Code Reviewer's tools write no file.
- [🗃️ E-F25-20: Agent role](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [📏 BR-F25-05: Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D437: DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D435: The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): "DevOps agents as a team": an approved ticket is built by agent roles (architect, back end, front end, tests, read-only reviewer, release).
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md): the pipeline in which the agents' workflow runs.

## Screens touched

- ➖ No screen: the roles are files of `.claude/` and the harness, with no `frontend/` change; the screens of the roles are built by other tickets of the roadmap.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications give it a measure.

## Acceptance criteria

1. **Given** the Code Reviewer role, **when** a maintainer reads its record, **then** its tools are listed and none of them writes a file or commits, and a write it attempts is refused. ([📝 UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md), [🗃️ E-F25-20](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md))
2. **Given** any of the six roles, **when** it runs in the CI, **then** it cannot run `merge`, set Ready or remove the approval label. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md))
3. **Given** the six roles of D567, **when** the roles are listed, **then** each maps on an agent of `.claude/agents/` and no second set of agents exists. ([📜 D567](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md))
4. **Given** the CI mode of the harness, **when** the harness tests run, **then** they pass. ([📜 D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md))

## Out of scope

- The reusable workflow that starts the CI mode on the isolated runners, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).
- The work contract and its approval, see [T1.07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-07).
- Worker worktrees and committed handoffs, see [T1.10](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-10).
- The agent team screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The roadmap row cites "CS-1" without a page that defines it in `docs/specs/`; it is read as the roadmap's own wording for "no second set of agents", and the criterion is kept as written there.
- The roles are kept as a file in the repository's agent settings, as [E-F25-20](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md) says ("Import and export"); the exact file and format are left to the plan.
- The roadmap row says the roles' tools narrow the agents' GitHub App rights and never widen them, taken from E-F25-20; no other limit (turns, time, budget) is delivered beyond what that page lists.
