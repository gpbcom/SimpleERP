# T1.06: Closed service skeleton and request models

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: The agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the closed intake service files a sanitised USER feature with one ticket, and the agents triage it

## What it delivers

- The private repository of the closed service, laid out as [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md) and coded to `AGENT.md`, as [Repository layout](../../technical/architecture/repository-layout.md): the closed hosted services live outside this repository.
- The `devops` service (`backend/services/devops` of that private repository), with its lifecycle and its configuration.
- The models of [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) and [🗃️ E-F25-12 Vulnerability case](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md).
- A CI check that no AGPL source of SimpleERP is copied into the closed service, as [Supply chain and licences](../../technical/security/supply-chain-and-licences.md#target-design-specified-in-gh-2-not-built-yet): "CI checks that no AGPL source is copied into them".

## Features, use cases and business rules

- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md): the layout the private repository follows.
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md): the closed service reaches SimpleERP only through its public API and MCP.
- [📜 D415 Supply chain controls](../../specs/06-decisions/technical/d415-supply-chain-controls.md): the supply chain controls that the boundary check belongs to.
- [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗃️ E-F25-12 Vulnerability case](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services (D388, D415)".
- [🏗️ Supply chain and licences](../../technical/security/supply-chain-and-licences.md#target-design-specified-in-gh-2-not-built-yet): the open-core boundary, with CI checking that no AGPL source is copied into the closed repositories.

## Screens touched

- ➖ No screen: a Python service skeleton and its models in `backend/services/devops`, with no front end (the intake screens belong to ticket T1.09).

## Budgets touched

- The ticket touches no budget.

## Acceptance criteria

1. **Given** each model of E-F25-01, E-F25-02, E-F25-03, E-F25-09 and E-F25-12, **when** its tests run, **then** it has its six model tests (defaults, full valid construction, `None` becomes the default, bad values rejected, unknown keys rejected, round trip) of `AGENT.md`, "Tests". ([🗃️ E-F25-01](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [🗃️ E-F25-02](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md), [🗃️ E-F25-03](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md), [🗃️ E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md), [🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md))
2. **Given** a file copied from SimpleERP's AGPL sources, **when** the boundary check runs on the closed service, **then** it fails. ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md), [📜 D415](../../specs/06-decisions/technical/d415-supply-chain-controls.md))
3. **Given** the service as written, **when** the boundary check runs, **then** it passes. ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md), [📜 D415](../../specs/06-decisions/technical/d415-supply-chain-controls.md))
4. **Given** the service's CI, **when** it runs, **then** ruff, mypy and pytest pass. ([📜 D438](../../specs/06-decisions/technical/d438-repository-layout.md))

## Out of scope

- The intake API and the GitHub App client, see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08).
- The intake screens, see [T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09).
- Triage targets, see [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11).
- The agent run record, see [T1.12](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-12).

## Assumptions

- The phase page says the closed code lives in a separate private repository and the ticket graph names its folder `backend/services/devops`; the work is built in that repository's layout, and its tooling and CI hosting are not settled by the specifications.
- The entity pages give few fields (E-F25-01: company, reporter, kind, text), so each model carries only the fields its page lists; none is invented.
- The boundary check's method (for example comparing files against SimpleERP sources) is not specified; the planner picks the most conservative one, and it must fail on a copied SimpleERP file.
- The roadmap row carries anchors by ticket (`#t1-06`) and sprint (`#s05`); the epic link uses the table anchor `#epics`.
