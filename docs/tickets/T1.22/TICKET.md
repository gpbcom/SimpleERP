# T1.22: Fix pull request, tests first

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.22](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-22) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.5 Bugs on a masked copy](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the bug flow of F25 on a masked copy, from reproduction to a tests-first fix and its PRODUCT ticket, in `backend/devops`, `infra/helm` and `.github`

## What it delivers

- The fix job: a test that reproduces the bug, committed and seen failing, then the fix on a branch, opened as a pull request by a workflow step, as a workflow of `.github/workflows/`, the place the layout gives "the DevOps agents' workflows" ([🏗️ Repository layout](../../technical/architecture/repository-layout.md)).
- The PRODUCT ticket created with `needs-maintainer-approval` and linked to the USER feature, so that it stays in Backlog until a maintainer approves it.
- The red run on the tests-only commit, recorded before the fix commit.
- The agents' work stays inside the agent team's limits (a draft pull request that a maintainer merges), as [🏗️ DevOps](../../technical/operations/devops.md).

## Features, use cases and business rules

- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [📝 UC-F25-10 Propose the fix as a pull request, tests first](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md)
- [📝 UC-F25-11 Create the PRODUCT ticket](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md)
- [🗃️ E-F25-06 Agent ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-06-agent-ticket.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)
- [📜 D441 The approval label reported and reverted](../../specs/06-decisions/f25-devops-agents/d441-approval-label-reported-and-reverted.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): `.github/workflows/` holds "ci, stage, release, and the DevOps agents' workflows (D437)", where the fix job lives.
- [🏗️ DevOps](../../technical/operations/devops.md): the agents deliver a draft pull request for a maintainer, with two repair cycles at most and checkpoints on GitHub.

## Screens touched

- ➖ No screen: the ticket changes `.github` only, and the fix pull request and PRODUCT ticket screens ([S-F25-10](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md), [S-F25-11](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-11-product-ticket.md)) are built by the console tickets of the roadmap.

## Budgets touched

- The ticket touches no budget: the roadmap row and the specifications it builds on give it no measure.

## Acceptance criteria

1. **Given** a bug whose cause is found, **when** the fix job runs, **then** a test that reproduces it is committed and seen failing (red run recorded) before the fix commit. ([📏 BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md), [📝 UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md))
2. **Given** a red test, **when** the fix is applied, **then** the test is green and the pull request is opened by a workflow step for review. ([📝 UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md))
3. **Given** the new test passes before the fix, **when** it runs, **then** the job stops: the bug is not reproduced and no fix is proposed. ([📏 BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md), [📝 UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md))
4. **Given** a fix ready, **when** the pull request is opened, **then** it waits for review and no agent merges it. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md))
5. **Given** a fix, **when** it is ticketed, **then** the PRODUCT ticket is linked to the USER feature. ([📝 UC-F25-11](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md))
6. **Given** the PRODUCT ticket is created, **when** it carries `needs-maintainer-approval`, **then** it stays in Backlog until a maintainer approves it. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-11](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md))

## Out of scope

- The masked copy and its MCP server, see [T1.20](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-20).
- Bug reproduction and root cause, see [T1.21](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-21).
- Revisions from maintainers' comments, see [T1.23](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-23).
- The screens of the bug flow, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-32).

## Assumptions

- The roadmap row names no budget and no screen, so none is listed.
- The vulnerability fix variant ([UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)) belongs to the vulnerability ticket (T1.28), not here.
- The pull request is opened as a normal pull request without the `automerge` label, since BR-F25-05 gives merging to maintainers only.
