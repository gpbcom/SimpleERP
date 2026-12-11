# T1.26: Request status, notifications and votes

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.26](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.7 Tell the customer](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the customer follows a request in plain words, is offered the feature factory for a custom need, and votes on declined requests (status from GitHub events; notifications; votes; MCP tools; customer screens)

## What it delivers

All of it in `backend/devops`.

- The [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md) request status computed from GitHub events, in plain words: received, studied, planned, shipped, declined with the reason ([UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)).
- Notifications of each status change to the reporter, in the app and by email, and the notice that the request shipped ([UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)), as the [notifications](../../specs/02-functional/f25-devops-agents/notifications.md) page lists them.
- The offer of the feature factory for a custom need ([UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)), linked to F19 once it exists.
- Declined requests public and anonymised, with the [E-F25-14](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md) votes ([UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)).
- The "request status changed" webhook of the [integrations](../../specs/02-functional/f25-devops-agents/integrations.md) page.

## Features, use cases and business rules

- [🔀 FL-F25-05 Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📝 UC-F25-14 Follow my request's status](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [📝 UC-F25-15 Be told when it ships](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)
- [📝 UC-F25-16 Offer the feature factory for a custom need](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [📝 UC-F25-24 Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10 Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📏 BR-F25-01 Agents follow the country pack](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗃️ E-F25-14 Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [D432 DevOps agents coverage](../../specs/06-decisions/f25-devops-agents/d432-devops-agents-coverage.md): the decision behind BR-F25-09 and BR-F25-10.
- [D482 F25 gaps and improvements](../../specs/06-decisions/f25-devops-agents/d482-f25-gaps-and-improvements.md): the decision behind BR-F25-17 (customers see what others asked and weigh in).

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): the service lives in `backend/devops`, in the layers of `AGENT.md`.
- [🏗️ DevOps](../../technical/operations/devops.md): the design page of the project's DevOps.

## Screens touched

- ➖ No screen: this ticket builds the back end of `backend/devops` only; the customer screens of the epic (S-F25-14 My requests, S-F25-15 Shipped, S-F25-16 Custom offer, S-F25-24 Public requests) are built by ticket T1.35, see Out of scope.

## Budgets touched

- The roadmap row and the specifications give this ticket no budget of its own beyond the general [⚡ Performance](../../specs/05-non-functional/performance.md#requirement) targets (API calls: 95 % within 300 ms).

## Acceptance criteria

1. **Given** a status change of a request (received, studied, planned, shipped, declined), **when** GitHub reports it, **then** the reporter is notified in the app and by email in plain words, and the AI is disclosed as such. ([📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [📏 BR-F25-01](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-01-agents-follow-the-country-pack.md), [📝 UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md))
2. **Given** a request declined, **when** its status is read, **then** the reason shows. ([📝 UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md))
3. **Given** a request planned, **when** its status is read, **then** the release shows. ([📝 UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md))
4. **Given** a request shipped, **when** it is released, **then** the owner is told, and the voters too. ([📝 UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md))
5. **Given** a request useful to one customer only, **when** it is detected, **then** the feature-factory offer is made, linked to F19 once it exists. ([📏 BR-F25-10](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), [📝 UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md))
6. **Given** a declined request, **when** it is listed, **then** no company or person name shows. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md))
7. **Given** a second vote of the same company on a request, **when** it is cast, **then** it is refused. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md))
8. **Given** 26 votes with a threshold of 25, **when** reached, **then** the request is studied again. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md))
9. **Given** a customer, **when** it lists requests, **then** it sees only its own requests. ([📝 UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md))
10. **Given** a status change, **when** it is recorded, **then** the "request status changed" webhook is sent. ([🔗 Integrations](../../specs/02-functional/f25-devops-agents/integrations.md))

## Out of scope

- The customer screens S-F25-14, S-F25-15, S-F25-16 and S-F25-24, see [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-35).
- The MCP tools and A2A agents for requests ([UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)), see [T1.27](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-27).
- The F19 feature factory itself: the offer is linked to it once it exists.

## Assumptions

- The vote threshold is 25, as [BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md) states; it is configurable, and no other value is set here.
- Until F19 exists, the offer of the feature factory is made without a link to it, as the roadmap row says.
- The "studied" status is listed in the roadmap row and the notifications page but not in the E-F25-09 lifecycle (Planned, Received, Shipped, Declined); the ticket delivers the statuses of the roadmap row.
- The design pages of `docs/technical/` do not yet describe the DevOps service itself (they are "Today" and "Target design" pages); the ticket follows the functional specifications for its behaviour.
