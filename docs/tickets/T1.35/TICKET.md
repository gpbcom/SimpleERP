# T1.35: Customer request screens

**Status:** ✅ Done

## Roadmap

- **Ticket:** [T1.35](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-35) in [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Phase:** [🛣️ P1: DevOps agents](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)
- **Sprint:** [S07](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#s07), 15 to 26 March 2027: govern, tell, and build a P2 ticket
- **Epic:** [E1.7 Tell the customer](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#epics): the status of a request from GitHub events, its notifications, the feature-factory offer, the assistant's tools and the votes on declined requests, with the customer screens, in `backend/devops` and `frontend/devops` (T1.35 also adds the back-end paths its screens need, in `backend/devops` and `backend/models`)

## What it delivers

- The five customer screens of [FL-F25-05](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md) in `frontend/devops`: My requests, Shipped, Custom offer, Requests assistant and Public requests, in every state their screen pages list, built on the HTML mock-ups of `docs/specs/04-ux/mockups/src/` (D120).
- The two lists of those screens: Request status and Votes.
- Request statuses in plain words, and a public list of declined requests that shows no company or person name.
- Playwright tests of each screen in every state, in `frontend/devops/e2e/`, against the real images started by `compose.e2e.yaml` (TKT-21).
- The closed code lives in a separate private repository laid out like this one, where `frontend/devops` names a folder, as [repository layout](../../technical/architecture/repository-layout.md) says.
- The devops v1 paths the screens need and T1.26 did not serve, in `backend/devops` with their models in `backend/models` (`erp_models`), each one an assistant tool too ([BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)):
  - a comment on one's own request, `GET` and `POST /v1/request-statuses/{request_id}/comments` ([UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md));
  - the rating of a shipped feature, `PUT /v1/request-statuses/{request_id}/rating` ([UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md));
  - the owner's reading of the feature-factory offer and its one choice, `GET /v1/request-statuses/{request_id}/factory-offer` and `POST .../factory-offer/choice` ([UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), [BR-F25-10](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)), the choice recorded and linked to F19 once it exists, as the [P1 roadmap](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#scope) says;
  - the company's own votes, `GET /v1/request-votes` ([S-F25-L14](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md), [E-F25-14](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md));
  - the views, filters and facets of `GET /v1/request-statuses` ([S-F25-L09](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md), [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)).
- The Requests assistant on T1.27's A2A agent, with structured skills ([UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md), [T1.27](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-27)).

## Features, use cases and business rules

- [🔀 FL-F25-05 Tell the customer](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [📝 UC-F25-14 Follow my request's status](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [📝 UC-F25-15 Be told when it ships](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)
- [📝 UC-F25-16 Offer the feature factory for a custom need](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [📝 UC-F25-20 Ask the AI assistant about my requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
- [📝 UC-F25-24 Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [📏 BR-F25-10 Custom needs go to the feature factory](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [🗃️ E-F25-09 Request status](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [🗃️ E-F25-14 Vote](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [D120](../../specs/06-decisions/ux/d120-png-mockups.md): the screens are built against the specification images.
- [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md): screens within 1 second.

## Technical pages it builds on

- [🏗️ Repository layout](../../technical/architecture/repository-layout.md): "Outside this repository: the closed hosted services", whose `frontend/devops` this ticket changes.
- [🏗️ DevOps](../../technical/operations/devops.md): the design page of the DevOps agents of F25.

## Screens touched

- [🖥️ S-F25-14 My requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md)
- [🖥️ S-F25-15 Shipped](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md)
- [🖥️ S-F25-16 Custom offer](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md)
- [🖥️ S-F25-20 Requests assistant](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md)
- [🖥️ S-F25-24 Public requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md)
- [🗂️ S-F25-L09 Request status](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md)
- [🗂️ S-F25-L14 Votes](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md)

## Budgets touched

- [⚡ Performance](../../specs/05-non-functional/performance.md#measures): 95 % of screens within 1 second, and the first page of a list within 1 second (D408).

## Acceptance criteria

1. **Given** each of the five screens and two lists, **when** the Playwright tests run in every state the screen page lists, **then** each state matches its screen page and mock-ups. (T1.35 done when, [🖥️ S-F25-14](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md))
2. **Given** a request, **when** its status is shown, **then** it reads in plain words (received, studied, planned, shipped, or declined with the reason). ([📏 BR-F25-09](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md))
3. **Given** the public list of declined requests, **when** it is shown, **then** no company or person name appears. ([📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md), [📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md))
4. **Given** a planned request, **when** it is read, **then** its release is shown. **Given** a declined one, **when** it is read, **then** its reason and vote are shown. **Given** a comment, **when** it is sent, **then** it is added. ([📝 UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md))
5. **Given** a shipped request, **when** it is released, **then** the reporter is told. **Given** voters, **when** it ships, **then** they are told. **Given** a feature tried, **when** it is rated, **then** the rating is saved. ([📝 UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md))
6. **Given** a custom need, **when** it is detected, **then** the feature factory is offered. **Given** the offer accepted, **when** chosen, **then** it goes to F19. **Given** it declined, **when** declined, **then** it becomes a public vote. ([📝 UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md), [📏 BR-F25-10](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md))
7. **Given** a request of my company, **when** I ask the assistant, **then** its status is told. **Given** another company's request, **when** asked, **then** it is refused. **Given** a vote, **when** asked, **then** it is counted. ([📝 UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md))
8. **Given** a second vote of the same company, **when** cast, **then** it is refused. **Given** 26 votes with a threshold of 25, **when** reached, **then** the request is studied again. ([📝 UC-F25-24](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md), [📏 BR-F25-17](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md))
9. **Given** a list, **when** its first page loads, **then** it shows within 1 second. ([⚡ Performance](../../specs/05-non-functional/performance.md#measures))

## Out of scope

- The request status, notifications, votes and factory offer that T1.26 serves ([T1.26](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-26)), but for the paths listed under What it delivers.
- The assistant's MCP and A2A tools, see [T1.27](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-27).
- The intake screens, see [T1.09](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md#t1-09).
- The feature factory's priced offer (F19), left for P11.
- Understanding free-text questions, which comes with the AI assistant (F3, P3), which uses T1.27's tools once it exists ([P1 roadmap](../../specs/00-vision/roadmap/phases/02-p1-devops-agents.md)).

## Assumptions

- The roadmap names `frontend/devops`, a folder of the private repository of the closed service, and not a folder of this one. The ticket is planned as written, and the plan must settle where its files go.
- The screen pages say "Acceptance criteria" only through the use cases, which are terse. The criteria above restate them without adding facts.
- The status "studied" of BR-F25-09 is absent from the entity states shown on S-F25-14 (Planned, Received, Shipped). Screens follow the screen pages and mock-ups.
- No open question of `docs/specs/07-questions/` or `docs/specs/09-waiting/` was checked beyond the pages above.
- Comments (UC-F25-14 step 4, AC3 "added") have no entity or fields in the specs (E-F25-09 lists only request, status and release). They are kept by devops, visible only to the reporting company, and never posted to the public GitHub issue (BR-F25-12, BR-F25-17 forbid showing the company). The text is capped at 2000 characters (`CommentPosting.TEXT_MAX`), a bound no spec sets.
- The rating (UC-F25-15 step 4, AC3 "saved") has no scale or entity in the specs. It is an integer from 1 to 5 (`RATING_MIN` and `RATING_MAX`), given by the owner role (UC-F25-15 Permissions: Owner) of a company that reported the request, only once the request is shipped. A later rating replaces the earlier one. A voting company sees the shipped notice but no Rate action.
- Accepting the feature-factory offer (UC-F25-16 3a, AC2 "goes to F19") cannot reach F19 in P1. The roadmap says "P1 records the offer and links it once F19 exists" (02-p1-devops-agents.md, Scope). So accept only records the owner's choice (`RequestOfferChoice`), `factory_link` stays null, and the request's status does not change.
- Declining the offer (UC-F25-16 3e, AC3 "becomes a public vote") changes nothing but the recorded choice. T1.26's `offer_factory` already declines the request, and BR-F25-17 says a request "offered to the feature factory" stays in the public list, so it is already a public vote. An accepted offer also stays public, since BR-F25-17 makes no exception.
- The owner chooses once, and a second choice is refused (409). The use case does not say whether a choice can change, and once is the most conservative reading of "Customer chooses".
- S-F25-16 says "the feature-factory offer with its price" and BR-F25-10 says "with its price", but F19's priced offer is P11. The offer has no price field, and the screen says the feature factory gives its price when it exists.
- On S-F25-16, U47 (maintainer) is the one who makes the offer, on T1.26's `POST .../factory-offer`, and the owner (U13) reads and chooses. The maintainer has no read path to another company's offer, because every read of the request statuses is keyed by the company header (T1.26). Administrators read the offer and do not choose (S-F25-16 Read-only: "the owner chooses").
- S-F25-20 needs no free-text path in P1. The AI assistant that understands questions (F3) is P3 and "uses T1.27's tools once it exists" (roadmap, later phases), and T1.27 delivers the tools "so that the AI assistant reports, explains a status, offers the feature factory and takes a vote". So the screen calls T1.27's A2A agent (`POST /a2a/`, D412) with the skills of its catalogue, chosen through the example questions with a request number. It keeps T1.27's confirmation before a write (CR-FR-057). T1.27's `a2a_agent.py` is not changed.
- S-F25-L09 lists two facets, State and Status, with the same four values. Each row of `GET /v1/request-statuses` carries `state` equal to `status`, and both filters filter on the status. The view `all` keeps T1.26's order (the most recently changed records first), and `recently-changed` sorts by the last change.
- S-F25-L14's rows the user may see are "the records their roles' record rules allow (T2)", and T2 does not exist yet. Owners and administrators see only their own company's vote lines, the last line per request. The maintainer casts no vote, so U47 has no row in P1. "New this month" counts by the vote line's date in UTC. The date is not editable inline, because no use case changes a vote's date.
- Every new operation is also an MCP tool and an A2A skill, because `tests/api/tool_runner/test_tool_runner_catalog.py` (T1.27) wants every operation to be exactly one tool (BR-F3-34). Their roles are the routes' roles.
- The new records are kept as T1.26 keeps its notices, webhooks and votes: append-only JSON-lines files of the request-status repository, configured in `RequestStatusConfig` and written out in `conf/app.yaml`. No new entity folder is made, since they are records of the request status (E-F25-09), as the notices are (D578, one service and repository per entity).
- The front-end clients and stores sit in entity folders (`src/api/<entity>/`, `src/stores/<entity>/`), and the texts in `src/locales/<entity>/<name>.<lang>.json`, as D580 and the app already require. The approved plan's `src/api/requestsClient.ts`, `src/stores/requests.ts` and `src/locales/{en,fr}.json` would break the D580 conventions test. The routes are the ones the integrated Playwright tests open.
- Shared files with open tickets: `backend/devops/tests/api/openapi-before.json`, `backend/devops/conf/app.yaml`, `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`, `backend/devops/README.md`, `backend/models/README.md` and their `.graphify/` folders are also in the plans of T1.29, T1.30 and T1.31. Under the start rule (TKT-16), T1.35 and those tickets run one after the other, and whichever runs second regenerates `openapi-before.json`. `backend/models/importers.yaml` and the container READMEs belong to no task (`ticket_tree.py integrate`).
