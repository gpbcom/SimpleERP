# T1.09: Intake screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S05](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s05), 15 to 26 Feb 2027: the agents run in the isolated cluster, nothing passes without a maintainer, and a request becomes a USER feature
- **Epic:** [E1.3 Intake and triage](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): intake and triage of customers' requests, from the screens to the triage targets (`backend/services/devops`, `frontend/devops`, `.github`)

## What it delivers

- The screens S-F25-01 Report a bug, S-F25-02 Request a feature and S-F25-03 USER ticket, and the lists S-F25-L01 Bug or feature requests, S-F25-L02 USER features and S-F25-L03 USER tickets, in `frontend/devops`, in every state the screens list (normal, empty, loading, error, read-only, offline), as the [roadmap row T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09) says.
- The masking of the screenshot before it is sent, as [UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md) says ("Add a masked screenshot if needed").
- Playwright tests for each screen and state, against the specification images ([D120](../../specs/06-decisions/ux/d120-png-mockups.md)).
- The read API of the intake service in `backend/services/devops` that the lists and the USER ticket screen call: the lists of [E-F25-01](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md), [E-F25-02](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md) and [E-F25-03](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md) paged by cursor, one request, the next draft and one USER ticket, with a security report kept private ([BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)). Added on 2026-11-28 by the person's decision, because T1.08 built only the intake's `POST`; its contract is in `PLAN.md` (tasks K18 to K20).

## Features, use cases and business rules

- [🔀 FL-F25-01 Intake](../../specs/02-functional/f25-devops-agents/flows/fl-f25-01-intake.md)
- [📝 UC-F25-01 Report a bug from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md)
- [📝 UC-F25-02 Request a feature from SimpleERP](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md)
- [📝 UC-F25-03 Open the USER feature with its ticket](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md)
- [📏 BR-F25-02 One USER feature, one ticket](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-12 Security reports stay private](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md)
- [🗃️ E-F25-01 Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗃️ E-F25-02 USER feature](../../specs/02-functional/f25-devops-agents/data/e-f25-02-user-feature.md)
- [🗃️ E-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/data/e-f25-03-user-ticket.md)
- [📜 D120 PNG mockups of every flow step](../../specs/06-decisions/ux/d120-png-mockups.md)
- [📜 D408 Performance targets and resource profiles](../../specs/06-decisions/technical/d408-performance-and-profiles.md)

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the closed hosted services, among them the DevOps console, sit outside this repository, laid out like it, as the roadmap's P1 page says for `frontend/devops`.
- [🏗️ DevOps](../../technical/operations/devops.md): the design page of the DevOps agents the intake screens belong to.

## Screens touched

- [🖥️ S-F25-01 Report a bug](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-01-report-a-bug.md)
- [🖥️ S-F25-02 Request a feature](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-02-request-a-feature.md)
- [🖥️ S-F25-03 USER ticket](../../specs/02-functional/f25-devops-agents/screens/01-intake/s-f25-03-user-ticket.md)
- [🗂️ S-F25-L01 Bug or feature requests](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l01-bug-or-feature-requests.md)
- [🗂️ S-F25-L02 USER features](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l02-user-features.md)
- [🗂️ S-F25-L03 USER tickets](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l03-user-tickets.md)

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#requirement): lists are paged on the server and the first page of each list shows within 1 second, the target of D408 listed above.

## Acceptance criteria

1. **Given** the screens and lists above, **when** each is opened in each state it lists (normal, empty, loading, error, read-only, offline), **then** Playwright tests cover it against its specification images. ([D120](../../specs/06-decisions/ux/d120-png-mockups.md))
2. **Given** a bug, **when** it is sent from S-F25-01, **then** it is received. ([📝 UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md))
3. **Given** a security issue, **when** it is sent, **then** it is private. ([📝 UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md), [📏 BR-F25-12](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-12-security-reports-stay-private.md))
4. **Given** a screenshot, **when** it is added, **then** it is masked before sending. ([📝 UC-F25-01](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-01-report-a-bug-from-simpleerp.md))
5. **Given** a need, **when** it is sent from S-F25-02, **then** it is received. ([📝 UC-F25-02](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-02-request-a-feature-from-simpleerp.md), [📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md))
6. **Given** a bug, **when** it is filed, **then** one USER feature and one ticket are shown on S-F25-03. ([📝 UC-F25-03](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [📏 BR-F25-02](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-02-one-user-feature-one-ticket.md))
7. **Given** a list of requests, USER features or USER tickets, **when** it is opened, **then** its first page shows within 1 second. ([📝 UC-F25-03](../../specs/02-functional/f25-devops-agents/use-cases/01-intake/uc-f25-03-open-the-user-feature-with-its-ticket.md), [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md))

## Out of scope

- The intake API that files a request and the sanitised USER issues (the `POST`), see [T1.08](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-08).
- The models of the requests, see [T1.06](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-06).
- The triage targets, see [T1.11](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-11).
- The duplicate and triage screens, see [T1.24](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s06).

## Assumptions

- `frontend/devops` is the folder of the closed service's private repository, as the P1 page says; this ticket's code may therefore not live in this repository, and the first plan must settle where it is written.
- Criterion 7 applies to the three lists, as the roadmap row states; the budget is the 1 second of D408 for the first page.
- Criteria 2 to 6 are taken from the acceptance criteria of UC-F25-01, UC-F25-02 and UC-F25-03 as the roadmap row says they pass "on the screens"; the intake API behind them is T1.08's.
- The page `docs/technical/operations/devops.md` is linked on the roadmap's design list; its content was not re-read for this ticket.
