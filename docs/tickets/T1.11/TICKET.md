# T1.11: Triage targets

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): intake of a customer's request, its deduplication and its triage (FL-F25-01), in `backend/services/devops`, `frontend/devops` and `.github`

## What it delivers

- The triage of a USER ticket in the `devops` service (`backend/services/devops`, the closed service's repository): a severity (critical, high, normal, low) from its effect and a priority from its reach (companies, users, votes), as [E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md).
- An acknowledgement target and a resolution target per severity, read from configuration, and the time left computed from them.
- The state of a triage (on time, late): a ticket past its target is Late and flagged to the maintainers, as [BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md).

## Features, use cases and business rules

- [📝 UC-F25-21 Triage requests by severity and priority](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md): the triage of a USER ticket with its targets, the time left and the late flag.
- [📏 BR-F25-14 Triage with severity, priority and target times](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md): severity, priority, targets per severity (configurable: critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release).
- [📏 BR-F25-07 Approval before Ready](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-07-approval-before-ready.md): UC-F25-21 lists it; the maintainer confirms a proposed triage.
- [🗃️ E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md): the entity this ticket models, with its lifecycle (Triaged, Acknowledged, Late, Resolved).
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md): the ticket a triage belongs to.
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md): the closed service is laid out like this repository and coded to `AGENT.md`.
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md): the performance targets the use case's non-functional notes name.

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services (D388, D415)"; the `devops` service lives in that private repository, laid out as D438.

## Screens touched

- ➖ No screen: this ticket builds the triage in `backend/services/devops` only. The triage board [S-F25-21](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md) is built by T1.24.

## Budgets touched

- The ticket touches no budget: the roadmap row and the specifications give it no measure, the performance targets of D408 apply to the screens of T1.24.

## Acceptance criteria

1. **Given** each severity, **when** its targets are read, **then** they come from configuration, with the defaults critical 4 hours and 2 days, high 1 day and 10 days, normal 5 days and the next release. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md))
2. **Given** invoices failing for 40 companies, **when** triaged, **then** the ticket is critical with targets 4 hours and 2 days. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
3. **Given** a label typo, **when** triaged, **then** the ticket is low, for the next release. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
4. **Given** a target passed, **when** the time comes, **then** the ticket is Late and flagged to the maintainers. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
5. **Given** a fixed clock in tests, **when** the time left of a triage is computed, **then** it is the target minus the clock, the same on every run. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
6. **Given** the Triage model, **when** its tests run, **then** it has the six model tests of `AGENT.md` and ruff, mypy and pytest pass. ([🗃️ E-F25-11](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md))

## Out of scope

- The triage workflow that proposes severity and priority and the duplicates, see [T1.16](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-16).
- The triage board and duplicates screens, see [T1.24](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-24).
- The closed service skeleton and the request models, see [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06).
- The intake API and the USER ticket, see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08).
- Vulnerabilities, which follow BR-F25-15, see [T1.28](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-28).

## Assumptions

- The `devops` service is in the private repository of the closed service (phase page, "Where the code lives"), and T1.06 creates it. Whether this checkout can hold the ticket's code is settled at planning.
- The roadmap names the `devops` service but no module path inside it. The planner chooses it under `AGENT.md`.
- The formula for priority from reach and votes is not given ("from reach and votes", E-F25-11). The planner takes the most conservative option, a computed number kept in the model, and records it.
- The notifications to maintainers (a critical ticket arrives, a target is near) are listed in UC-F25-21 but not in the roadmap row. They are left out of this ticket.
- The dates of "the next release" target have no unit in hours or days. The ticket keeps it as a configured value, not a computed time.
