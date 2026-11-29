# T1.15: Draft pull request and run checkpoints

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.15](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-15) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 Mar 2027: the team builds, features and bugs are prepared.
- **Epic:** [E1.2](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): The agent team in the CI, on the harness of `.claude/` (`.github`, `.claude`).

## What it delivers

- After a PASS, a workflow step that opens a DRAFT pull request whose head is the verified commit. Its body carries the issue, the changes, the acceptance results, the verified commit, the commands with exit codes and evidence, the known limits and, for a FRONTEND ticket, the specification's screenshots, as [UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md) describes. The body is kept outside every tracked file.
- A run checkpoint after each stage, kept on GitHub apart from the code, from which a rerun resumes without losing a commit or opening a second pull request, as [E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) and [UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md) define it.

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📝 UC-F25-36 Open the draft pull request with its evidence](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)
- [📝 UC-F25-37 Resume an interrupted run](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)
- [📏 BR-F25-29 A draft pull request carries its evidence and screenshots](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-30 One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [🗃️ E-F25-23 Run checkpoint](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)
- [🗃️ E-F25-22 Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the agent team delivers a draft pull request, with one active run per repository, a 30-minute timeout and checkpoints on GitHub so a rerun resumes (decision D567, linked above).

## Screens touched

- ➖ No screen: the ticket changes only `.github` and `.claude`; the screens [S-F25-36](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md) and [S-F25-37](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md) are built by ticket T1.34.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications of T1.15 give it a measure.

## Acceptance criteria

1. **Given** a Passed verification and a branch head equal to its commit, **when** the workflow step opens the draft, **then** the pull request is a draft whose head is the verified commit and whose body has the issue, the changes, the acceptance results, the verified commit, the commands with exit codes and evidence, and the known limits. ([📏 BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
2. **Given** a branch head that differs from the verified commit, **when** the draft is to be opened, **then** no pull request is opened or updated. ([📏 BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
3. **Given** a branch with an open pull request, **when** a new verified commit is ready, **then** the same pull request is updated and no second one exists. ([📏 BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
4. **Given** a FRONTEND ticket, **when** its draft pull request is opened, **then** the body shows the screenshots of its specification, and a FRONTEND ticket without them is refused. ([📏 BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
5. **Given** a draft pull request, **when** an agent tries to mark it ready, approve it or merge it, **then** it is refused, the pull request never carries the `automerge` label and only a maintainer merges it. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
6. **Given** a run, **when** each stage ends, **then** a checkpoint is saved on GitHub apart from every tracked file, never in a commit of the branch it describes. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))
7. **Given** a run killed after the integration, **when** it is rerun, **then** it resumes at the verification from its checkpoint, no commit is lost and no second pull request is opened. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))
8. **Given** a checkpoint naming draft pull request 57, **when** the resumed run ends, **then** pull request 57 is updated and no second one exists. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))
9. **Given** a recorded commit missing from its branch, **when** the run is rerun, **then** it does not resume and the missing commit is named. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))

## Out of scope

- Verification of the candidate commit and repair cycles, see [T1.14](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-14).
- Integration of the accepted commits, see [T1.13](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-13).
- The run record and audit of the agent runs, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).
- The draft pull request and run resume screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-34).

## Assumptions

- The roadmap row names no budget, so the ticket touches none.
- The roadmap row says the checkpoint is kept on GitHub, while [E-F25-23](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md) says it is stored by the DevOps agents' service, and its queue is marked "to check when building". The ticket keeps the checkpoint on GitHub as the roadmap says, and builds no queue beyond the one active run per repository.
- The specifications settle no storage format for the checkpoint or the pull request body, so the choice is left to the plan.
