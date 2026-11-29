# T1.16: Triage workflow and duplicates

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.16](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-16) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: The team builds, features and bugs are prepared (the team turns an approved ticket into a verified draft pull request; features and bugs are prepared end to end)
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the intake of customers' requests as USER features with one ticket, their deduplication and their triage by severity and priority

## What it delivers

- The triage job, a workflow of `.github/` started by the label event of a USER ticket, as the roadmap row describes it.
- The comparison of the request with the open issues: a request that matches an open USER ticket is linked to it as a new voice, not filed twice, as [📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md) and [📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md) say.
- The proposal of a severity and a priority to the maintainer, written on the triage record of T1.11 ([🗃️ E-F25-11](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)); the maintainer sets it ([📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)).
- A low-effort model for the job, as [🛠️ How to build the DevOps agents](../../specs/02-functional/f25-devops-agents/build-study.md) lists for "Triage, duplicates, summaries".
- The request text fenced as data, so that it cannot change the job's rights ([📜 D417](../../specs/06-decisions/technical/d417-ai-operations-design.md), "versioned prompt templates with the policy outside the prompt").

## Features, use cases and business rules

- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-04 Deduplicate against open issues](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)
- [📝 UC-F25-21 Triage requests by severity and priority](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)
- [📏 BR-F25-03 Duplicates are merged](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)
- [📏 BR-F25-14 Triage with severity, priority and target times](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)
- [🗃️ E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [📜 D417 AI operations design](../../specs/06-decisions/technical/d417-ai-operations-design.md)
- [🛠️ How to build the DevOps agents](../../specs/02-functional/f25-devops-agents/build-study.md): "Customer text is untrusted: ... it is fenced as data, and rights, budgets and approvals are enforced outside the prompt", and triage and duplicates run on Claude Haiku 5.5 or Sonnet 5.5 at low effort.

## Technical pages it builds on

- [🏗️ AI operations](../../technical/operations/ai-operations.md): the design of versioned prompts with policy outside the prompt that D417 decides.
- [🏗️ DevOps](../../technical/operations/devops.md): the design page of the DevOps agents' workflows in `.github/`.

## Screens touched

- ➖ No screen: the ticket changes only `.github/` (a workflow); the screens of duplicates and triage, S-F25-04 and S-F25-21, are built by ticket T1.24.

## Budgets touched

- The roadmap row and the specifications give this ticket no measure of `docs/specs/05-non-functional/`; the ticket touches no budget.

## Acceptance criteria

1. **Given** a request that matches an open USER ticket, **when** the triage job runs on its label event, **then** it is linked to that ticket as a new voice and not filed twice. ([📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
2. **Given** a request that matches no open issue, **when** the job compares it, **then** it stays filed as it is. ([📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
3. **Given** the job is unsure whether a request is a duplicate, **when** it compares it, **then** it leaves the decision to the maintainer. ([📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
4. **Given** a USER ticket, **when** the job has compared it, **then** it proposes its severity and priority, writes the proposal on the triage record of T1.11, and the maintainer sets it. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
5. **Given** a request whose text tries to instruct the agent, **when** the job reads it, **then** the text is fenced as data and cannot change the job's rights. ([📜 D417](../../specs/06-decisions/technical/d417-ai-operations-design.md))
6. **Given** the triage job, **when** it runs, **then** it uses a low-effort model. ([🛠️ How to build the DevOps agents](../../specs/02-functional/f25-devops-agents/build-study.md))

## Out of scope

- The triage record and its targets, see [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11).
- The screens Duplicates and Triage board, see [T1.24](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-24).
- The intake API and the USER issues it files, see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08).
- The reusable workflow that runs the agents on the isolated runners, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).
- The run record of the job, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).

## Assumptions

- The roadmap names no technical design page for this ticket; `docs/technical/operations/devops.md` is the page of the DevOps agents' design, and its target design is marked "specified, not built yet", so the specification pages above settle the behaviour.
- The similarity threshold of a duplicate is configurable ([📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)) but no value is specified; the plan must take the most conservative one (link only a clear match, send an unsure case to the maintainer).
- The "unsure" criterion comes from the error flow of UC-F25-04 ("2e. Unsure: maintainer"), which does not say how the job hands it over; the plan must choose the most conservative way.
- No budget page of `docs/specs/05-non-functional/` is given to this ticket.
