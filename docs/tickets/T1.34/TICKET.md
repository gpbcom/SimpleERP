# T1.34: Agent team screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-34) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: govern, tell, and build a P2 ticket
- **Epic:** [E1.9 Work screens of the console](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the maintainers' and hosting engineers' screens of FL-F25-02, FL-F25-03 and FL-F25-08, in `frontend/devops`, one screen per task, each with its Playwright test, against the specification images

## What it delivers

- The nine screens of the agent team building a ticket, from the work contract to the run resume, and the five lists that go with them, in `frontend/devops`, read from the checkpoints of T1.15 and the records of T1.12, as the roadmap row states and as [🔀 FL-F25-08](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md) draws them.
- The verification screen names the exact commit its PASS holds for, as [📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md) states.
- The run resume screen is the hosting engineer's, as the roadmap row states.
- A Playwright test for each screen, in `frontend/devops/e2e/`, against the specification images ([📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md)).

## Features, use cases and business rules

- [🔀 FL-F25-08: The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📝 UC-F25-29: Write the work contract of a ticket](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md)
- [📝 UC-F25-30: Approve the work contract](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md)
- [📝 UC-F25-31: Build in isolated worktrees](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md)
- [📝 UC-F25-32: Hand over a worker's result](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md)
- [📝 UC-F25-33: Integrate the workers' commits](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md)
- [📝 UC-F25-34: Verify the candidate commit](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md)
- [📝 UC-F25-35: Repair a rejected candidate](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md)
- [📝 UC-F25-36: Open the draft pull request with its evidence](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md)
- [📝 UC-F25-37: Resume an interrupted run](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md)
- [📏 BR-F25-22: A contract gives each role its own files](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md)
- [📏 BR-F25-23: No worker starts before the contract is approved](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md)
- [📏 BR-F25-24: One role, one worktree, one starting commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md)
- [📏 BR-F25-25: A handoff without its commits and checks is refused](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md)
- [📏 BR-F25-26: A conflict goes back to the architect, never guessed](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md)
- [📏 BR-F25-27: An approval belongs to one commit](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md)
- [📏 BR-F25-28: Two repair cycles at most, then a maintainer decides](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md)
- [📏 BR-F25-29: A draft pull request carries its evidence and screenshots](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md)
- [📏 BR-F25-30: One active run per repository, resumed from its checkpoint](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md)
- [🗃️ E-F25-19: Work contract](../../specs/02-functional/f25-devops-agents/data/e-f25-19-work-contract.md)
- [🗃️ E-F25-20: Agent role](../../specs/02-functional/f25-devops-agents/data/e-f25-20-agent-role.md)
- [🗃️ E-F25-21: Worker handoff](../../specs/02-functional/f25-devops-agents/data/e-f25-21-worker-handoff.md)
- [🗃️ E-F25-22: Verification](../../specs/02-functional/f25-devops-agents/data/e-f25-22-verification.md)
- [🗃️ E-F25-23: Run checkpoint](../../specs/02-functional/f25-devops-agents/data/e-f25-23-run-checkpoint.md)
- [📜 D567: The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D120: PNG mockups of every flow step](../../specs/06-decisions/ux/d120-png-mockups.md)
- [📜 D407: Front end](../../specs/06-decisions/technical/d407-front-end.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): "an approved ticket is built by agent roles (architect, back end, front end, tests, read-only reviewer, release) under a work contract the maintainer approves, in worktrees from one starting commit, verified on one candidate commit and delivered as a draft pull request"; the screens show that run.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the front ends sit under `frontend/`, and their Playwright tests run against the real images of `compose.e2e.yaml`.

## Screens touched

- [🖥️ S-F25-29: Work contract](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-29-work-contract.md)
- [🖥️ S-F25-30: Contract approval](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-30-contract-approval.md)
- [🖥️ S-F25-31: Agent workers](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-31-agent-workers.md)
- [🖥️ S-F25-32: Worker handoff](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-32-worker-handoff.md)
- [🖥️ S-F25-33: Integration](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-33-integration.md)
- [🖥️ S-F25-34: Candidate verification](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-34-candidate-verification.md)
- [🖥️ S-F25-35: Repair cycles](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-35-repair-cycles.md)
- [🖥️ S-F25-36: Draft pull request](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-36-draft-pull-request.md)
- [🖥️ S-F25-37: Run resume](../../specs/02-functional/f25-devops-agents/screens/08-team-builds-a-ticket/s-f25-37-run-resume.md)
- [🗂️ S-F25-L19: Work contracts](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l19-work-contracts.md)
- [🗂️ S-F25-L20: Agent roles](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l20-agent-roles.md)
- [🗂️ S-F25-L21: Worker handoffs](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l21-worker-handoffs.md)
- [🗂️ S-F25-L22: Verifications](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l22-verifications.md)
- [🗂️ S-F25-L23: Run checkpoints](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l23-run-checkpoints.md)

## Budgets touched

- The roadmap row and the specifications give this ticket no budget of `docs/specs/05-non-functional/`.

## Acceptance criteria

1. **Given** the screens listed above, **when** Playwright runs against the specification images, **then** each screen has a test that passes. (Done when of [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-34), [📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md))
2. **Given** a passed verification, **when** a maintainer opens the candidate verification screen, **then** it names the exact commit its PASS holds for. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
3. **Given** a run to resume, **when** the run resume screen is opened, **then** it is the hosting engineer's screen. (Done when of [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-34), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))
4. **Given** a contract where one file is owned by two roles, **when** a maintainer opens the work contract, **then** the overlap is flagged with the file and both roles. ([📏 BR-F25-22](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-22-a-contract-gives-each-role-its-own-files.md), [📝 UC-F25-29](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-29-write-the-work-contract-of-a-ticket.md))
5. **Given** a proposed contract with an overlap, **when** the maintainer approves it, **then** the approval is refused and the overlap is shown. ([📏 BR-F25-23](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-23-no-worker-starts-before-the-contract-is-approved.md), [📝 UC-F25-30](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-30-approve-the-work-contract.md))
6. **Given** an approved contract with three roles that have tasks, **when** the workers start, **then** each has its own worktree and branch from the same recorded starting commit. ([📏 BR-F25-24](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-24-one-role-one-worktree-one-starting-commit.md), [📝 UC-F25-31](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-31-build-in-isolated-worktrees.md))
7. **Given** a handoff that lists 2 commits while its branch holds 3 after the starting commit, **when** it is checked, **then** it is refused and the missing commit is named. ([📏 BR-F25-25](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-25-a-handoff-without-its-commits-and-checks-is-refused.md), [📝 UC-F25-32](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-32-hand-over-a-workers-result.md))
8. **Given** a commit that conflicts, **when** the Release Engineer applies it, **then** the pick is aborted, no file is edited to resolve it, and the conflict goes to the Architect. ([📏 BR-F25-26](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-26-a-conflict-goes-back-to-the-architect-never-guessed.md), [📝 UC-F25-33](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-33-integrate-the-workers-commits.md))
9. **Given** a Passed verification, **when** a new commit is pushed to the branch, **then** the verification becomes Superseded and the new commit is verified again. ([📏 BR-F25-27](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-27-an-approval-belongs-to-one-commit.md), [📝 UC-F25-34](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-34-verify-the-candidate-commit.md))
10. **Given** a run with two repair cycles used, **when** the code reviewer rejects again, **then** no third cycle starts and the blockers go to the maintainer. ([📏 BR-F25-28](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-28-two-repair-cycles-at-most-then-a-maintainer-decides.md), [📝 UC-F25-35](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-35-repair-a-rejected-candidate.md))
11. **Given** a FRONTEND ticket, **when** its draft pull request is opened, **then** the body shows the screenshots of its specification. ([📏 BR-F25-29](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-29-a-draft-pull-request-carries-its-evidence-and-screenshots.md), [📝 UC-F25-36](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-36-open-the-draft-pull-request-with-its-evidence.md))
12. **Given** a run interrupted after the integration, **when** the hosting engineer reruns it, **then** it resumes at the verification and no commit is lost. ([📏 BR-F25-30](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-30-one-active-run-per-repository-resumed-from-its-checkpoint.md), [📝 UC-F25-37](../../specs/02-functional/f25-devops-agents/use-cases/08-team-builds-a-ticket/uc-f25-37-resume-an-interrupted-run.md))

## Out of scope

- The checkpoints and the run records the screens read, see [T1.15](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06) and [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05).
- The feature and bug work screens, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The governance screens, see [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The customer request screens, see [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).

## Assumptions

- The ticket graph gives T1.34 the prerequisites T1.09, T1.12 and T1.15; the screens read their data through them, and the ticket builds no back-end code.
- Each screen is desktop only, as its screen page states; no phone layout is built.
- The Playwright tests are written one file per screen in `frontend/devops/e2e/`; the roadmap names the folder `frontend/devops` and no finer layout.
