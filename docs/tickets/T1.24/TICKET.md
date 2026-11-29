# T1.24: Intake and triage screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.24](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-24) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06), 1 to 12 March 2027: the team builds, features and bugs are prepared
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the intake flow, its triage and its screens, in `backend/devops`, `frontend/devops` and `.github`

## What it delivers

- The screen [S-F25-04](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md) Duplicates, in `frontend/devops`: the candidate duplicates of a request with their similarity, in the states its page lists (normal, empty, loading, error, read-only, offline).
- The screen [S-F25-21](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md) Triage board, in `frontend/devops`: USER tickets by priority with severity, targets and time left, a late ticket flagged, in the states its page lists.
- The list [S-F25-L11](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md) Triages, the aggregated list of triages that opens the triage board.
- Playwright tests of both screens in every state against their images, in `frontend/devops/e2e/` (TKT-21).
- The front end is built in the private repository of the closed hosted service, laid out as this one: `frontend/devops` names a folder of that repository, as [the repository layout](../../technical/architecture/repository-layout.md) says "Outside this repository: the closed hosted services (D388, D415)".

## Features, use cases and business rules

- [🤖 F25 DevOps agents (hosted edition)](../../specs/02-functional/f25-devops-agents/README.md)
- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-04 Deduplicate against open issues](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md)
- [📝 UC-F25-21 Triage requests by severity and priority](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md)
- [📏 BR-F25-03 Duplicates are merged](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md)
- [📏 BR-F25-14 Triage with severity, priority and target times](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [🗃️ E-F25-11 Triage](../../specs/02-functional/f25-devops-agents/data/e-f25-11-triage.md)
- [📜 D120 PNG mockups of every flow step](../../specs/06-decisions/ux/d120-png-mockups.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services (D388, D415)", which holds `frontend/devops`.
- [🏗️ Supply chain and licences](../../technical/security/supply-chain-and-licences.md): the closed hosted services live in separate private repositories and copy no AGPL code (D388).

## Screens touched

- [🖥️ S-F25-04 Duplicates](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-04-duplicates.md)
- [🖥️ S-F25-21 Triage board](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-21-triage-board.md)
- [🗂️ S-F25-L11 Triages](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l11-triages.md)

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): 95 % of screens within 1 second, and lists paged on the server with the first page within 1 second.

## Acceptance criteria

1. **Given** a request similar to an open USER ticket, **when** the agents find it, **then** the Duplicates screen shows the candidate with its similarity and the request is linked as a voice, not filed twice. ([📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
2. **Given** no similar open ticket, **when** the agents search, **then** the Duplicates screen shows "No duplicate" and the request is filed. ([📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
3. **Given** the agents are unsure whether a request is a duplicate, **when** it is found, **then** the maintainer decides. ([📏 BR-F25-03](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-03-duplicates-merged.md), [📝 UC-F25-04](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-04-deduplicate-against-open-issues.md))
4. **Given** invoices failing for 40 companies, **when** triaged, **then** the Triage board shows it critical with targets of 4 hours and 2 days. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
5. **Given** a label typo, **when** triaged, **then** the Triage board shows it low, for the next release. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
6. **Given** a ticket past its target, **when** the time comes, **then** the Triage board flags it Late. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
7. **Given** a maintainer on the Triage board, **when** they confirm a triage or change a severity, **then** the targets are set or recomputed. ([📏 BR-F25-14](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-14-triage-with-severity-priority-and-target-times.md), [📝 UC-F25-21](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-21-triage-requests-by-severity-and-priority.md))
8. **Given** each of the two screens, **when** it is in each state (normal, empty, loading, error, read-only, offline), **then** a Playwright test in `frontend/devops/e2e/` matches it against its images and mock-ups. ([📜 D120](../../specs/06-decisions/ux/d120-png-mockups.md))
9. **Given** the first page of the triage list or board, **when** it loads, **then** it shows within 1 second. ([📜 D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md))

## Out of scope

- The intake screens S-F25-01 to S-F25-03 and their lists, see [T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09).
- The triage targets and their computation in the service, see [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11).
- The triage workflow and the duplicate search by the agents, see [T1.16](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-16).

## Assumptions

- The ticket graph gives T1.24 the prerequisites T1.09 and T1.16 in the area `frontend/devops`. The row says nothing of its API, so the screens are assumed to read what T1.11 and T1.16 produce.
- The roadmap row lists the list S-F25-L11 as part of the ticket; its page names no mock-up states, so only S-F25-04 and S-F25-21 are assumed to have Playwright state tests, and S-F25-L11 is tested on its listed states.
- The row says `frontend/devops` is a folder of the private repository of the closed service; this repository holds no such folder yet, so where the code lands is for the planner to settle.
