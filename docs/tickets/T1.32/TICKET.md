# T1.32: Feature and bug work screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-32) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.9 Work screens of the console](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the maintainers' and hosting engineers' screens of FL-F25-02, FL-F25-03 and FL-F25-08, in `frontend/devops`, one screen per task, each with its Playwright test, against the specification images

## What it delivers

- The feature-request work screens S-F25-05 Study, S-F25-06 Spec pull request, S-F25-07 SPECS feature and S-F25-23 Spec checks, in `frontend/devops`, as [🏗️ Repository layout](../../technical/architecture/repository-layout.md).
- The bug work screens S-F25-08 Reproduce, S-F25-09 Root cause, S-F25-10 Fix pull request and S-F25-11 PRODUCT ticket.
- The lists S-F25-L04 Study notes, S-F25-L05 Agent pull requests, S-F25-L06 Agent tickets, S-F25-L07 Reproductions, S-F25-L13 Spec check reports and S-F25-L15 SPECS features.
- Playwright tests that cover each screen in every state against its images ([📜 D120 PNG mockups of every flow step](../../specs/06-decisions/ux/d120-png-mockups.md)).

## Features, use cases and business rules

- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
- [🔀 FL-F25-03 Bugs](../../specs/02-functional/f25-devops-agents/flows/fl-f25-03-bugs.md)
- [🔀 FL-F25-08 The agent team builds an approved ticket](../../specs/02-functional/f25-devops-agents/flows/fl-f25-08-team-builds-a-ticket.md)
- [📝 UC-F25-05 Study the code and the specs for a feature](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)
- [📝 UC-F25-06 Draft the spec changes as a pull request](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md)
- [📝 UC-F25-07 Create the SPECS feature and its tickets](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md)
- [📝 UC-F25-23 Check an agent's spec pull request](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md)
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md)
- [📝 UC-F25-09 Find the cause in the code](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md)
- [📝 UC-F25-10 Propose the fix as a pull request, tests first](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md)
- [📝 UC-F25-11 Create the PRODUCT ticket](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)
- [📜 D567 The agent team: roles, contract, worktrees, one-commit verification](../../specs/06-decisions/f25-devops-agents/d567-the-agent-team-roles-contract-worktrees-one-commit-verification.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services (D388, D415)", so `frontend/devops` names a folder of the private repository of the hosted services.

## Screens touched

- [🖥️ S-F25-05 Study](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-05-study.md)
- [🖥️ S-F25-06 Spec pull request](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-06-spec-pull-request.md)
- [🖥️ S-F25-07 SPECS feature](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-07-specs-feature.md)
- [🖥️ S-F25-23 Spec checks](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-23-spec-checks.md)
- [🖥️ S-F25-08 Reproduce](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-08-reproduce.md)
- [🖥️ S-F25-09 Root cause](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-09-root-cause.md)
- [🖥️ S-F25-10 Fix pull request](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-10-fix-pull-request.md)
- [🖥️ S-F25-11 PRODUCT ticket](../../specs/02-functional/f25-devops-agents/screens/03-bugs/s-f25-11-product-ticket.md)
- [🗂️ S-F25-L04 Study notes](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l04-study-notes.md)
- [🗂️ S-F25-L05 Agent pull requests](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l05-agent-pull-requests.md)
- [🗂️ S-F25-L06 Agent tickets](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l06-agent-tickets.md)
- [🗂️ S-F25-L07 Reproductions](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l07-reproductions.md)
- [🗂️ S-F25-L13 Spec check reports](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l13-spec-check-reports.md)
- [🗂️ S-F25-L15 SPECS features](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l15-specs-features.md)

## Budgets touched

- The roadmap row and the specifications it links give this ticket no budget of `docs/specs/05-non-functional/`.

## Acceptance criteria

1. **Given** each of the screens and lists above, **when** the Playwright tests of `frontend/devops/e2e/` run against the images, **then** each screen passes in every state against its images. ([📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md))
2. **Given** a request, **when** it is studied on the Study screen, **then** the pages are cited; **given** a possible duplicate or conflict, **when** found, **then** the maintainer is told; **given** a summary, **when** done, **then** it is saved. ([📏 BR-F25-06](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), [📝 UC-F25-05](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md))
3. **Given** edits, **when** pushed, **then** a pull request is shown; **given** checks fail, **when** run, **then** the work goes back; **given** they pass, **when** run, **then** it goes to review. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-06](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-06-draft-the-spec-changes-as-a-pull-request.md))
4. **Given** a SPECS feature created, **when** done, **then** it is labelled; **given** it is in Backlog with the label on, **when** viewed, **then** it is not Ready; **given** the label removed by a maintainer, **when** viewed, **then** it is Ready. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-07](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-07-create-the-specs-feature-and-its-tickets.md))
5. **Given** a statement such as "48 hours" with no source, a contradiction with D443 or a broken link, **when** the spec checks are shown, **then** each is listed; **given** all checks passed, **when** done, **then** the maintainer is asked. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
6. **Given** logs, **when** read on the Reproduce screen, **then** they are masked; **given** a bug reproduced, **when** done, **then** its steps are shown; **given** health data found, **when** shown, **then** it is excluded. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📏 BR-F25-13](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
7. **Given** a trace, **when** done, **then** the cause is shown; **given** an unknown cause, **when** found, **then** the maintainer is told; **given** it is located, **when** done, **then** it is linked. ([📏 BR-F25-06](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), [📝 UC-F25-09](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-09-find-the-cause-in-the-code.md))
8. **Given** a red test, **when** fixed, **then** it is green; **given** a pull request, **when** opened, **then** it goes to review; **given** a test that passes first, **when** run, **then** the run stops. ([📏 BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md), [📝 UC-F25-10](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-10-propose-the-fix-as-a-pull-request-tests-first.md))
9. **Given** a fix, **when** ticketed, **then** the PRODUCT ticket is linked; **given** the label, **when** on, **then** it is in Backlog; **given** triage done, **when** shown, **then** it has its targets. ([📏 BR-F25-07](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md), [📝 UC-F25-11](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-11-create-the-product-ticket.md))

## Out of scope

- The governance screens, see [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The agent team screens, see [T1.34](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The customer request screens, see [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The intake and triage screens, see [T1.24](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06).

## Assumptions

- `frontend/devops` belongs to the private repository of the hosted services, as the P1 page says; this ticket's code location follows the roadmap row and is not settled further here.
- The epic row has no anchor in the phase page, so the epic link points to the phase's epics section.
- The acceptance criteria 2 to 9 restate the use cases' Given/when/then lines on the screens; their wording is expanded from the terse specification lines.
- No page of `docs/specs/05-non-functional/` is named by the roadmap row for this ticket, so no budget is claimed.
