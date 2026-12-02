# T1.25: Costs, budgets and quality

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.25](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-25) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.6 Approve and govern](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): Run records; revision workflow; costs and quality figures; governance screens

## What it delivers

- The agents' costs per run and per request, with the request's money budget, warned then stopped, and the turn limits, in `backend/devops` of the private repository, as [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-25) states ("Where: `backend/devops`").
- The quality measures: the evaluation set from past requests, approval rate, rework, time to triage and to ship, and repair cycles and first-pass verification, as the KPIs of [📈 Reports](../../specs/02-functional/f25-devops-agents/reports.md).
- Maintainers told when an agent budget is reached, as [🔔 Notifications](../../specs/02-functional/f25-devops-agents/notifications.md) lists ("Agent budget reached | maintainers | at once").

## Features, use cases and business rules

- [📜 D398 Budgets warn, then stop](../../specs/06-decisions/f22-unified-cost-management/d398-budgets-warn-then-stop.md)
- [📝 UC-F25-18 Follow the agents' costs and budgets](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md)
- [📝 UC-F25-19 Measure the quality of the agents' work](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📏 BR-F25-16 Agents' spec pull requests checked first](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [🔀 FL-F25-04 Approve and govern](../../specs/02-functional/f25-devops-agents/flows/fl-f25-04-approve-and-govern.md)

## Technical pages it builds on

- [🏗️ DevOps](../../technical/operations/devops.md): the agent team and the run records the costs and quality figures are computed from.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the DevOps agents' workflows and the layout of the service.

## Screens touched

- ➖ No screen: the screens [🖥️ S-F25-18 Agent costs](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-18-agent-costs.md) and [🖥️ S-F25-19 Agent quality](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-19-agent-quality.md) are built by T1.33 (Governance screens); this ticket delivers the back-end figures only, in `backend/devops`.

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md): UC-F25-18 and UC-F25-19 state D408's targets: lists paged on the server, the first page within 1 second; reports within 5 seconds or in the background.

## Acceptance criteria

1. **Given** a request whose agent runs cost 214.00 EUR, **when** the costs are read, **then** they are shown per kind. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-18](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md))
2. **Given** a budget is set, **when** the cost reaches the warning threshold, **then** a warning is raised and the maintainers are told. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-18](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md))
3. **Given** a request is over its budget, **when** its next run would start, **then** it is stopped. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-18](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-18-follow-the-agents-costs-and-budgets.md))
4. **Given** 71 % of tickets approved first time, **when** the quality is read, **then** that share is shown. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))
5. **Given** spec checks, **when** they are counted, **then** the pass rate is given. ([📏 BR-F25-16](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-16-agents-spec-pull-requests-checked-first.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))
6. **Given** few runs, **when** the quality is read, **then** the figures say so. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))
7. **Given** the run records of T1.12, **when** the tests compute the KPIs of the reports page, **then** every KPI (approval rate, time to triage, time to ship, repair cycles, first-pass verification) is computed from them. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-19](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-19-measure-the-quality-of-the-agents-work.md))

## Out of scope

- The screens of agent costs and quality, see [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- Cost management of the whole platform, which takes over the budgets of T1.25 in P3, see [P1 dependencies](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#dependencies).
- The run records, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05).

## Assumptions

- The roadmap names no per-request budget amount or warning threshold: they are configurable (BR-F25-11, "Configurable: Budgets") and the warning thresholds follow D398 ("warnings at set thresholds").
- The turn limits have no value in the specifications: they are configurable too, none is invented here.
- The screens S-F25-18 and S-F25-19 belong to T1.33, so this ticket lists no screen.
