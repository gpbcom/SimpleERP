# T1.27: Requests through MCP and A2A

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.27](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-27) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: Maintainers govern the agents, customers are told, and the factory builds a P2 ticket
- **Epic:** [E1.7 Tell the customer](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): customers follow their requests in plain words, are offered the feature factory for a custom need and vote on declined requests (`backend/devops`, `frontend/devops`)

## What it delivers

- Every F25 action as an MCP tool, within the caller's roles, as [MCP](../../technical/interfaces/mcp.md#target-design-specified-in-gh-2-not-built-yet) and [Integrations](../../specs/02-functional/f25-devops-agents/integrations.md#mcp-tools) describe it, in `backend/devops`.
- The agents as A2A agents of the hosted edition, as [A2A](../../technical/interfaces/a2a.md#target-design-specified-in-gh-2-not-built-yet) and [D412](../../specs/06-decisions/technical/d412-a2a-agents.md) describe it.
- The tools that let the AI assistant report a request, explain its status, offer the feature factory and take a vote ([UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)).
- Tests of the tools against the service.

## Features, use cases and business rules

- [📝 UC-F25-20: Ask the AI assistant about my requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
- [📝 UC-F25-14: Follow my request's status](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [📝 UC-F25-16: Offer the feature factory for a custom need](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [📝 UC-F25-24: Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F3-34: All capabilities via the AI assistant](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
- [📏 BR-F25-09: The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-10: Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [📏 BR-F25-17: Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [🗄️ E-F25-01: Bug or feature request](../../specs/02-functional/f25-devops-agents/data/e-f25-01-bug-or-feature-request.md)
- [🗄️ E-F25-09: Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗄️ E-F25-14: Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [🔀 FL-F25-05: Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📜 D412: A2A agents](../../specs/06-decisions/technical/d412-a2a-agents.md)
- [📜 D411: MCP server and client](../../specs/06-decisions/technical/d411-mcp-server-and-client.md)

## Technical pages it builds on

- [🏗️ MCP](../../technical/interfaces/mcp.md#target-design-specified-in-gh-2-not-built-yet): read tools run directly, write tools ask the user's confirmation, every call is audited with its caller.
- [🏗️ A2A](../../technical/interfaces/a2a.md#target-design-specified-in-gh-2-not-built-yet): tasks run with the caller's OAuth token and rights, and no agent acts across companies.

## Screens touched

- ➖ No screen: the roadmap row puts this ticket in `backend/devops` only; the customer request screens, including [S-F25-20](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md), are built by T1.35.

## Budgets touched

- The ticket touches no budget: neither the roadmap row nor the specifications it builds on give it a measure.

## Acceptance criteria

1. **Given** a caller without the role a tool needs, **when** the caller calls that tool, **then** the tool refuses. ([📏 BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), [📝 UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md))
2. **Given** a tool that changes something, **when** the AI assistant calls it, **then** the user confirms the change before it is made. ([📏 BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md), [📝 UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md))
3. **Given** a request of the caller's company, **when** the status is asked, **then** the status is returned. ([📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [📝 UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md))
4. **Given** the request of another company, **when** its status is asked, **then** the tool refuses. ([📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md), [📝 UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md))
5. **Given** a declined request, **when** the user votes through the assistant, **then** the vote is counted. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md))
6. **Given** a need useful to one customer, **when** the assistant offers the feature factory, **then** the offer goes through a tool within the caller's roles. ([📏 BR-F25-10](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md), [📝 UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md))
7. **Given** the agents of the hosted edition, **when** an outside caller reaches them as A2A agents, **then** they run with the caller's rights ([📜 D412](../../specs/06-decisions/technical/d412-a2a-agents.md)).
8. **Given** the tools, **when** their tests run, **then** they pass against the service.

## Out of scope

- The AI assistant that uses the tools, built in F3 (P3): the roadmap says the assistant uses them "once it exists".
- The request status, its notifications and the votes themselves, see [T1.26](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26).
- The customer request screens, see [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-35).
- The link of the feature-factory offer to F19, which comes once F19 exists (P11).

## Assumptions

- Acceptance criteria 3 to 6 are derived from the use case's own criteria and the roadmap's "Done when", not from a measure the specifications give.
- Criterion 7 takes "the same tools and rules for every agent" of D412 as the rule the A2A agents follow.
- T1.26 is assumed to provide the status, offer and vote services that the tools call, as the ticket graph orders it.
- No budget is listed, because none is named for this ticket.
