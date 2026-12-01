# T1.12: Agent run record and audit

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 February 2027: the factory's ground. Goal: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature.
- **Epic:** [E1.6 Approve and govern](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): run records, the revision workflow, costs and quality figures, and the governance screens.

## What it delivers

- The [E-F25-10](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) agent run of every workflow: what it read, what it wrote, its turns, tokens and cost, sent by the workflow to the closed service and kept in the audit, as [UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md) and [BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md) say.
- The rights the hosting engineer controls over the agents ([UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md), [D452](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)).
- All of it in the `devops` service of the closed hosted service (area `backend/devops`), coded to `AGENT.md` and laid out as [D438](../../specs/06-decisions/technical/d438-repository-layout.md).

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [📝 UC-F25-17 Control the agents' rights and audit](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md)
- [📏 BR-F25-11 Agents are metered and audited](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md)
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-05 Agents never merge or deploy](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md)
- [🗃️ E-F25-10 Agent run](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md)
- [📜 D452 Repository maintainers apart from hosting engineers](../../specs/06-decisions/ux/d452-repository-maintainer-and-hosting-engineer.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the closed hosted services live outside this repository, laid out like it.
- [🏗️ DevOps](../../technical/operations/devops.md): the design of the DevOps agents as a team, whose runs T1.12 records.

## Screens touched

- ➖ No screen: the run record is a back-end service in `backend/devops`; the agent rights screen [S-F25-17](../../specs/02-functional/f25-devops-agents/screens/04-approve-and-govern/s-f25-17-agent-rights.md) is built by the governance screens ticket T1.33.

## Budgets touched

- [🗄️ Data retention](../../specs/05-non-functional/data-retention.md#measures): the agent run is kept for the period of its kind in the retention schedule, and deletion counts what it deleted in the audit trail, never the content.

## Acceptance criteria

1. **Given** a run of the agent workflow of T1.04, **when** it ends, **then** it leaves one record with its reads, writes, turns, tokens and cost. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
2. **Given** a run that tries to read another customer's copy, **when** it asks, **then** the read is refused and recorded. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
3. **Given** a run record, **when** it is stored, **then** it holds no customer data. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
4. **Given** a right removed by a maintainer or the hosting engineer, **when** it is saved, **then** it is applied. ([📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
5. **Given** a merge right asked for the agents, **when** it is asked, **then** it is refused. ([📏 BR-F25-05](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-05-agents-never-merge-or-deploy.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))
6. **Given** the audit, **when** it is opened, **then** it shows all the reads. ([📏 BR-F25-11](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-11-agents-metered-and-audited.md), [📝 UC-F25-17](../../specs/02-functional/f25-devops-agents/use-cases/04-approve-and-govern/uc-f25-17-control-the-agents-rights-and-audit.md))

## Out of scope

- The agent rights screen and the other governance screens, see [T1.33](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- Costs, budgets and quality figures built on the records, see [T1.25](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07).
- The agent workflow that sends the records, see [T1.04](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-04).
- The service skeleton and its models, see [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06).

## Assumptions

- The roadmap row names the area `backend/devops`, which the phase page places in the private repository of the closed service; the ticket is planned for that service's layout of D438 and `AGENT.md`.
- [E-F25-10](../../specs/02-functional/f25-devops-agents/data/e-f25-10-agent-run.md) lists only "request, reads, writes, cost"; turns and tokens come from the roadmap row, and the exact fields are left to the plan.
- The specifications give no field list for the rights the hosting engineer controls; the plan takes the rights named in UC-F25-17 (remove, revoke, refuse a merge right) and nothing more.
- UC-F25-17 and BR-F25-11 give only short statements and criteria; the criteria above restate them and the roadmap's "done when" without adding facts.
