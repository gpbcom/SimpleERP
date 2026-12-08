# T1.28: Vulnerability case under the CRA

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.28](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-28) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: govern, tell, and build a P2 ticket
- **Epic:** [E1.8 Vulnerabilities, roadmap, beta and credits](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the vulnerability case, the public roadmap and module changelog, the beta programme and the report credits

## What it delivers

- The vulnerability case from the private advisory, in `backend/devops`: assessment, a fix with a failing test first, an early warning within 24 hours, a notification within 72 hours and a final report within 14 days through the EU single reporting platform when actively exploited, coordinated disclosure once fixed or after 90 days, as [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md) and [📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md) state.
- The case's model and lifecycle (Reported, Confirmed, Closed, Fixed, Disclosed), with its computed deadlines, as [🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md).
- An alert to the maintainers before each deadline, and the closing of the advisory when a report is not a vulnerability, as [🔀 FL-F25-06](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md) E1 and E2 state.
- The screen [🖥️ S-F25-22](../../specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md) and the list [🗂️ S-F25-L12](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md), in `frontend/devops`, with a Playwright test.

## Features, use cases and business rules

- [📝 UC-F25-22 Handle a reported vulnerability under the CRA](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md)
- [🔀 FL-F25-06 Vulnerability handling](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md)
- [📏 BR-F25-15 Vulnerabilities handled under the CRA](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [📏 BR-F25-08 Fixes start with a failing test](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md)
- [🗃️ E-F25-12 Vulnerability case](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md)
- [📜 D438 Repository layout](../../specs/06-decisions/technical/d438-repository-layout.md)
- [📜 D388 Hosted edition: closed services around the open core](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md)

## Technical pages it builds on

- [🏗️ Security](../../technical/security/security.md): the page says the product follows the Cyber Resilience Act, the duties this ticket's case carries out.

## Screens touched

- [🖥️ S-F25-22 Vulnerability case](../../specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md)
- [🗂️ S-F25-L12 Vulnerability cases](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md)

## Budgets touched

- [⏱️ Performance](../../specs/05-non-functional/performance.md): 95 % of screens within 1 second, lists paged on the server with the first page within 1 second, reports within 5 seconds or in the background.
- [🔒 Security](../../specs/05-non-functional/security.md): a case is seen by maintainers and hosting engineers only and never appears in a public issue.

## Acceptance criteria

1. **Given** a case never appears in a public issue, **when** a possible vulnerability is reported, **then** it stays in the private advisory and no public USER issue is created. ([📏 BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md), [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md))
2. **Given** an exploited flaw confirmed on 2026-11-12 09:00, **when** handled, **then** the early warning is due by 2026-11-13 09:00 and the notification by 2026-11-15 09:00. ([📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md))
3. **Given** a fix released on 2026-11-14, **when** released, **then** the final report is due by 2026-11-28. ([📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md))
4. **Given** a public disclosure before the fix, **when** tried, **then** it is refused. ([📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md))
5. **Given** a report that is not a vulnerability, **when** closed, **then** the advisory is closed and the reporter is told. ([🔀 FL-F25-06](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md) E1, [📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md))
6. **Given** a reporting deadline is near, **when** the clock runs, **then** the maintainers are alerted before it. ([📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md), [🔀 FL-F25-06](../../specs/02-functional/f25-devops-agents/flows/fl-f25-06-vulnerability-handling.md) E2)
7. **Given** a flaw that is not actively exploited, **when** handled, **then** it is fixed by severity with no EU report. ([📝 UC-F25-22](../../specs/02-functional/f25-devops-agents/use-cases/06-vulnerability-handling/uc-f25-22-handle-a-reported-vulnerability-under-the-cra.md), alternative flow 2a)
8. **Given** a confirmed vulnerability, **when** it is fixed, **then** the fix starts with a failing test. ([📏 BR-F25-08](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-08-fixes-test-first.md), [📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md))
9. **Given** the case screen and the list, **when** Playwright runs against the real images, **then** each covers its states (normal, empty, loading, error, read-only, offline) as its screen page lists them. ([🖥️ S-F25-22](../../specs/02-functional/f25-devops-agents/screens/06-vulnerability-handling/s-f25-22-vulnerability-case.md), [🗂️ S-F25-L12](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l12-vulnerability-cases.md))
10. **Given** the model of the case, **when** its tests run, **then** it has the six model tests of `AGENT.md`, and ruff, mypy and pytest pass. ([📜 D438](../../specs/06-decisions/technical/d438-repository-layout.md), [🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md))

## Out of scope

- The intake of the report, its private advisory and the model skeleton, see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08) and [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06).
- The report credit, earned once the advisory is disclosed, see [T1.31](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-31).
- The fix pull request, tests first, see [T1.22](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-22).

## Assumptions

- The roadmap row says "through the EU single reporting platform" and no specification gives its interface: the early warning, the notification and the final report are recorded and dated on the case, and the call to the platform is not built here (open point, to confirm with the person).
- The 90-day disclosure delay is configurable ([📏 BR-F25-15](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-15-vulnerabilities-handled-under-the-cra.md)); how long before a deadline the maintainers are alerted is not stated, so it is taken from configuration with no value fixed here.
- The retention of the case (10 years) is under lawyer review before launch ([🗃️ E-F25-12](../../specs/02-functional/f25-devops-agents/data/e-f25-12-vulnerability-case.md), D574): it is treated as provisional.
- The code lives in the private repository of the closed service, laid out like this one ([📜 D388](../../specs/06-decisions/vision/d388-hosted-edition-open-core.md), roadmap phase page).
