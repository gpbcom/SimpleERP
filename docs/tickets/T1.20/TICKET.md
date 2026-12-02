# T1.20: Masked copy and its MCP server

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.20](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-20) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.5 Bugs on a masked copy](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): masking and refresh job, MCP server and its tools, reproduction workflow, tests-first fix workflow (T1.20 delivers the first two)

## What it delivers

- A masked copy of the reporting customer's company, refreshed for a run inside the isolated cluster, in `backend/devops` and `infra/helm`, as [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md): "production is read only from a masked copy of the reporting customer's company, never from the live namespace".
- The read-only MCP server given to the job (`--mcp-config`), exposing the copy's status, logs, events, metrics and a browser on it, as [🛠️ How to build the DevOps agents](../../specs/02-functional/f25-devops-agents/build-study.md): "a custom MCP server (`--mcp-config`) exposing status, logs, events and metrics of a masked copy of the reporting customer's company, and a browser on that copy (D442)".
- The exclusion of a company holding health data, whose request goes to a person ([📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)).
- Tests that run on a seeded company of the laptop profile, until hosted companies exist (roadmap row).

## Features, use cases and business rules

- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): "F25 reads only a masked copy of the customer's company, from its isolated cluster (D442)".
- [📜 D442 The DevOps agents' runners in an isolated cluster](../../specs/06-decisions/f25-devops-agents/d442-devops-runners-isolated-cluster.md)
- [📜 D435 The agents' access and limits](../../specs/06-decisions/f25-devops-agents/d435-agents-access-and-limits.md): the reason of BR-F25-04, BR-F25-13 and BR-F25-01.
- [📏 BR-F25-04 Read-only on production](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md)
- [📏 BR-F25-13 Health data out of the agents' reach](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [📝 UC-F25-08 Reproduce a bug on the managed SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md): the use case the copy and its MCP server serve (its workflow is T1.21).
- [🗃️ E-F25-07 Reproduction](../../specs/02-functional/f25-devops-agents/data/e-f25-07-reproduction.md)

## Technical pages it builds on

- [📌 REQ-T09-07 Read-only namespace access](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md): an agent's write is refused and every read is audited.
- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the closed hosted services live outside this repository; `backend/devops` and `infra/helm` of the roadmap row name the folders of that private repository, laid out like this one.

## Screens touched

- ➖ No screen: the ticket builds a service, a refresh job and a Helm chart; the screens of the bug work are in T1.32.

## Budgets touched

- The roadmap row and the specifications give the ticket no measure of `docs/specs/05-non-functional/`.

## Acceptance criteria

1. **Given** a bug run in the isolated cluster, **when** the job reads production through the MCP server, **then** it reads only the masked copy, never the live namespace. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
2. **Given** the copy, **when** logs and data are read, **then** personal data and secrets are masked. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
3. **Given** an agent tries a write, **when** it calls the MCP server, **then** it is refused; **given** a read, **then** it is audited. ([📌 REQ-T09-07](../../specs/03-technical/t09-install-backups-and-updates/requirements/req-t09-07-read-only-namespace-access.md))
4. **Given** a request that needs another customer's copy or logs, **when** the job asks, **then** it is refused. ([📏 BR-F25-04](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-04-read-only-on-production.md))
5. **Given** a company holding health data, **when** a bug is reported, **then** no copy is made and the request goes to a person. ([📏 BR-F25-13](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-13-health-data-out-of-reach.md), [📝 UC-F25-08](../../specs/02-functional/f25-devops-agents/use-cases/03-bugs/uc-f25-08-reproduce-a-bug-on-the-managed-simpleerp.md))
6. **Given** personal data on the copy, **when** the agents read it, **then** it follows the country pack. ([📏 BR-F25-01](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md))
7. **Given** no hosted company yet, **when** the tests run, **then** they run on a seeded company of the laptop profile.
8. **Given** the storage layer of the masked copy in `backend/devops`, **when** it is read, **then** one class, `CopyRepository` in `storage/copy/copy_repository.py`, built on the devops `BaseRepository`, holds the live-source reads, the masked copies and the record of every read, and `storage/copies/` with its three repositories is gone, every caller and test updated. ([📜 D578 Every service and repository built like devops's](../../specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md))

## Out of scope

- The bug job, its reproduction and the root cause, see [T1.21](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-21).
- The fix pull request, tests first, see [T1.22](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-22).
- The beta programme's sandbox copy, which reuses this masking, see [T1.30](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-30).
- The isolated runners' cluster, see [T1.01](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-01).

## Assumptions

- The roadmap names no non-functional page for this ticket, so it touches no budget.
- Health data is detected from the company's record (SC09) as BR-F25-13 states; how the service knows it is not specified, and the most conservative option is taken: a company not known to be free of health data is not copied.
- Masking rules are not specified field by field; the plan takes the most conservative option, masking every personal-data field and every secret.
- The audit of reads is kept by the service's records; the specifications give no format, so none is invented here.
