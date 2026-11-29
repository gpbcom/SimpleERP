# T1.19: Spec checks on agents' pull requests

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.19](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-19) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.4 Feature requests](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the study workflow, the spec branch and pull request step, and the spec checks on the existing spec ID resolver (area `.github`)

## What it delivers

- The check run on an agent's spec pull request, in `.github`, kept as a spec check report ([E-F25-13](../../specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md)): new statements without a source or the "Proposed" marker, contradictions with decided decisions, and the findings of the project's spec checks (the spec ID resolver of `.claude/skills/ticket/scripts/spec_ids.py`, links, templates), as the roadmap row of [T1.19](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-19) states.
- The loop back to the agent: a failed check returns the list to the agent, which revises until the checks pass, before any maintainer is asked ([FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md) E2).
- The checks reuse the existing resolver rather than a second one (roadmap row).

## Features, use cases and business rules

- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md): error E2, the spec checks find an unsourced statement or a contradiction, the pull request goes back to the agent with the list and the maintainers are not asked yet.
- [📝 UC-F25-23 Check an agent's spec pull request](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md): the use case this ticket delivers.
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md): every new statement cites its source or carries the "Proposed" marker, nothing contradicts a decided decision, and the project's spec checks print nothing.
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md): listed by the use case as a rule it applies.
- [🗃️ E-F25-13 Spec check report](../../specs/02-functional/f25-devops-agents/data/e-f25-13-spec-check-report.md): the report kept for each check run (pull request, unsourced, contradictions, tool checks, result).
- [🗃️ E-F25-05 Agent pull request](../../specs/02-functional/f25-devops-agents/data/e-f25-05-agent-pull-request.md): the pull request that is checked, opened by T1.18.
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md): the agents' workflows are in `.github`.
- [📜 D482 F25 DevOps agents (hosted edition): gaps and improvements](../../specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md): agents may invent facts, which the check guards against.

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the DevOps agents as a team, whose spec pull requests are checked before a maintainer reads them.
- [🏗️ CI/CD and stages](../../technical/delivery/ci-cd-and-stages.md): the pipeline the check workflow of `.github` joins.

## Screens touched

- ➖ No screen: the ticket changes `.github` only, and the screen S-F25-23 Spec checks of the console belongs to the front-end ticket of sprint S07.

## Budgets touched

- The ticket touches no budget: the roadmap row gives it no measure and the check builds no screen.

## Acceptance criteria

1. **Given** a spec pull request with an unsourced statement or a contradiction, **when** it is checked, **then** the check fails and the pull request goes back to the agent before any maintainer is asked. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
2. **Given** a new threshold of "48 hours" with no source and no "Proposed" marker, **when** it is checked, **then** the statement is listed. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
3. **Given** a statement such as "seats per user" that contradicts D443, **when** it is checked, **then** the contradiction is listed with the decision. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
4. **Given** a broken link in the spec pull request, **when** it is checked, **then** the link check lists it. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
5. **Given** an unsourced value that the agent marks with the "Proposed" marker, **when** it is checked again, **then** it passes. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
6. **Given** a clean spec pull request, **when** every check has passed, **then** the report result is passed and the maintainer is asked to review. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))
7. **Given** the project's spec ID resolver, **when** the spec checks run, **then** they reuse it rather than a second resolver. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-23](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-23-check-an-agents-spec-pull-request.md))

## Out of scope

- The study job and its note, see [T1.17](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-17).
- The spec branch, the pull request step and the SPECS feature, see [T1.18](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-18).
- The Spec checks screen of the console, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- Revisions from maintainers' comments, see [T1.23](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-23).

## Assumptions

- The roadmap row names no budget and no screen, so the ticket touches neither.
- The page of the Spec checks screen S-F25-23 is listed by the use case, but the roadmap row builds no screen in `.github`, so it is not linked here.
- Where the check is implemented, beyond "`.github`" and the existing resolver `.claude/skills/ticket/scripts/spec_ids.py`, is for the plan to decide.
- How the statements without a source and the contradictions are found (the use case says "an AI checker finds statements; the tool checks are deterministic") is left to the plan.
