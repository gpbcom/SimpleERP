# T1.17: Feature study

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.17](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-17) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team turns an approved ticket into a verified draft pull request; features and bugs are prepared end to end
- **Epic:** [E1.4 Feature requests](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the study workflow, the spec branch and pull request step, and the spec checks on the existing spec ID resolver (T1.17, T1.18, T1.19)

## What it delivers

- The study job on a USER-FEATURE-REQUEST, in `.github`: the agents read the specs and the code the request touches and write the study note, citing each page and file, as [UC-F25-05](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md) and [E-F25-04](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md) say.
- A need already met by a setting or a plugin is told to the customer and the request closes, as error E1 of [FL-F25-02](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md#errors).
- The job runs through the agent workflow of T1.04 on the isolated runners, with Bash limited to the check commands, as [D437](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md) puts the agents in GitHub Actions workflows running the Claude Code GitHub Action.
- The run is recorded by the agent run record of T1.12.

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md)
- [📝 UC-F25-05 Study the code and the specs for a feature](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md)
- [📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md)
- [🗃️ E-F25-04 Study note](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md)
- [📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the agent team, one active run per repository and a 30-minute timeout, which the study job runs inside (the page marks the design Proposed, not built yet).

## Screens touched

- ➖ No screen: the study job is a workflow of `.github` and changes no front end; [S-F25-05 Study](../../specs/02-functional/f25-devops-agents/screens/02-feature-requests/s-f25-05-study.md) is built by T1.32 in `frontend/devops`.

## Budgets touched

- The ticket touches no budget: the roadmap row and the pages above give it no measure.

## Acceptance criteria

1. **Given** a USER-FEATURE-REQUEST, **when** the study job answers it, **then** the study note exists first and cites the pages and files it read; no answer goes out before it. ([📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md), [📝 UC-F25-05 Study the code and the specs for a feature](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md))
2. **Given** a request that a setting or a plugin already meets, **when** the study finds it, **then** the customer is told and the request closes. ([📝 UC-F25-05 Study the code and the specs for a feature](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md), [🔀 FL-F25-02 Feature requests](../../specs/02-functional/f25-devops-agents/flows/fl-f25-02-feature-requests.md))
3. **Given** a finished study, **when** it is done, **then** the summary is saved as the study note with the request, the specs read, the code read and the summary. ([🗃️ E-F25-04 Study note](../../specs/02-functional/f25-devops-agents/data/e-f25-04-study-note.md), [📝 UC-F25-05 Study the code and the specs for a feature](../../specs/02-functional/f25-devops-agents/use-cases/02-feature-requests/uc-f25-05-study-the-code-and-the-specs-for-a-feature.md))
4. **Given** the study job runs, **when** it uses Bash, **then** only the check commands are allowed. ([📜 D437 DevOps agents live in the CI](../../specs/06-decisions/f25-devops-agents/d437-devops-agents-in-the-ci.md))
5. **Given** a run of the study job, **when** it ends, **then** it is recorded by the agent run record of T1.12. ([📏 BR-F25-06 Specs and code studied first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-06-specs-and-code-studied-first.md))

## Out of scope

- The spec branch, the spec pull request and the SPECS feature, see [T1.18](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-18).
- The spec checks on an agent's pull request, see [T1.19](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-19).
- The study screen S-F25-05, see [T1.32](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The agent workflow and the run record this job uses, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04) and [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).

## Assumptions

- Criterion 5 reads the roadmap's "the run is recorded by T1.12" together with [BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) (agents metered and audited): that rule is not named by the row, so it is not linked as delivered.
- The specifications do not say how the job is started or where the study note is kept: the row says only "the study job on a USER-FEATURE-REQUEST". The plan takes the label event of T1.16's triage job as the model, and records the choice for review.
- The use case's error flow "unknown area" (2e) has no stated result; the conservative option is that the job stops, saves no summary and tells the maintainer.
