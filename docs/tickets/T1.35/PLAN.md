# T1.35: Customer request screens, plan

**Plan:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [FL-F25-05](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [repository layout](../../technical/architecture/repository-layout.md)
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
- [D120](../../specs/06-decisions/ux/d120-png-mockups.md)
- [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🖥️ S-F25-14 My requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md)
- [🖥️ S-F25-15 Shipped](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md)
- [🖥️ S-F25-16 Custom offer](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md)
- [🖥️ S-F25-20 Requests assistant](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md)
- [🖥️ S-F25-24 Public requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md)
- [🗂️ S-F25-L09 Request status](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md)
- [🗂️ S-F25-L14 Votes](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md)
- [⚡ Performance](../../specs/05-non-functional/performance.md#measures)
<!-- /ticket:specs -->

## Summary

T1.35 builds the five customer screens of FL-F25-05 (S-F25-14 My requests, S-F25-15 Shipped, S-F25-16 Custom offer, S-F25-20 Requests assistant, S-F25-24 Public requests) and the two lists S-F25-L09 Request status and S-F25-L14 Votes. The work goes in the `frontend/devops` app, on the scaffold that prerequisite T1.09 delivers. The plan has 27 tasks in 7 waves.

Wave 1 has 8 test-writer tasks. K01 to K06 write the Playwright tests in `frontend/devops/e2e/`: one per screen and one for the two lists, covering every state of each screen page and its HTML mock-ups (TKT-21). K07 writes Vitest tests for the plain-words statuses (BR-F25-09) and for the anonymised public row (BR-F25-17). K08 writes Vitest tests for the API clients and the Pinia stores.

The implementation follows in layers:

- **Wave 2:** the request types, plain-words rules and status badge (K09), and the en/fr catalogues (K10).
- **Wave 3:** four API clients: requests, votes, offer and assistant (K11 to K14).
- **Wave 4:** four stores (K15 to K18).
- **Wave 5:** seven views, one task per screen or list (K19 to K25).
- **Wave 6:** routes and the menu (K26).
- **Wave 7:** the doc-writer updates the READMEs of `frontend/devops` and `frontend` and redraws their graphs (K27, TKT-29).

No wave runs more than 8 agents. Within a wave no file belongs to two tasks, and every implementation task depends on its tests.

**Open question for the person before approval:** where the code goes. The P1 page and the repository layout page put `frontend/devops` in a separate private repository. The harness can only write in this checkout, so the plan puts the files under `frontend/devops/` here. At plan approval the person should confirm that this closed code may be built here, or redirect it.

## Assumptions

- The roadmap names frontend/devops, a folder of the private repository of the closed service, not of this one; the plan must settle where the files go.
- The use cases' acceptance criteria are terse; TICKET.md restates them without adding facts.
- BR-F25-09 lists a 'studied' status that S-F25-14's entity states (Planned, Received, Shipped) do not show; screens follow the screen pages and mock-ups.
- Open questions in docs/specs/07-questions and 09-waiting were not searched.
- The links were not run through check_ticket.py (no shell available to this agent); emojis in link text were copied from page titles and D120, D408 and design page paths were checked to exist, but docs/technical/operations/devops.md and architecture/repository-layout.md are cited without reading their quoted text beyond the roadmap's own quotation.
- Where the code goes: the P1 page and docs/technical/architecture/repository-layout.md place `frontend/devops` in a separate private repository of the closed service (D388, D415), and TICKET.md leaves the choice to the plan. The harness can only write in this checkout, so every file is planned under `frontend/devops/` here, laid out like this repository (D438). At plan approval the person should confirm that this closed code may be built here, or say where it goes instead. Nothing is pushed before the code review of TKT-18.
- The app `frontend/devops` (package.json, Vite, router `src/router/routes.ts`, menu `src/navigation/items.ts`, catalogues `src/locales/{en,fr}.json`, `e2e/playwright.config.ts`, `e2e/fixtures/test.ts`, Dockerfile and its `compose.e2e.yaml` service) exists from prerequisite T1.09 and mirrors `frontend/backoffice`. If T1.09 used other names, the workers follow T1.09's names and report the difference. They do not create a parallel scaffold.
- The aggregated-list building blocks (C-03 data table, C-15 facet panel, C-16 KPI strip, C-09 chart) come from T1.09's lists S-F25-L01 to L03. K24 and K25 reuse them unchanged and report blocked (TKT-19) if they are missing.
- The devops v1 API behind the screens (request status, comments, shipped notices, ratings, votes, custom offer, requests assistant) is T1.26's and T1.27's. Tests and clients take its paths from that service's routers or OpenAPI. A missing path is reported as blocked, never invented.
- The Playwright tests run against the real app image of `compose.e2e.yaml`. They stub the devops API answers with `page.route` to reach the data and system states (empty, loading, error, offline, entity states), as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` does.
- S-F25-16 says 'the feature-factory offer with its price', but F19's priced offer is left for P11. The screen shows the price only when the API returns one, and otherwise says the priced offer comes with the feature factory.
- The status 'studied' of BR-F25-09 is not among E-F25-09's lifecycle states (Planned, Received, Shipped, Declined). It is shown in plain words when the API returns it, for example after the vote threshold of BR-F25-17. The screens otherwise follow their screen pages and mock-ups.
- Telling voters and the reporter that a request shipped (the notifications of UC-F25-15) is T1.26's. On screen, the Shipped notice shows to whoever the API returns it for.
- The vote threshold (25, configurable by BR-F25-17) and the one-vote-per-company rule are enforced by the service. The front end shows the refusal of a second vote and the studied-again status.
- The S-F25-L14 Votes list may show a Company column to roles allowed to see it, as its page says. The anonymity of BR-F25-17 applies to the public list S-F25-24 and is enforced by `toPublicRequest`.
- Wave 1 is kept at 8 test-writer tasks to respect the limit of 8 agents running at once (TKT-4). That is why the API client and store tests share one task (K08), and the two lists share one Playwright task (K06).
- The relayed user request ('/issue-plan P1') is addressed to the coordinator. It asks nothing of this planner beyond planning T1.35, and nothing was changed for it (TKT-19).

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08) | 8 of 8 |
| 2 | [K09](#k09), [K10](#k10) | 2 of 2 |
| 3 | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14) | 4 of 4 |
| 4 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) | 4 of 4 |
| 5 | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) | 7 of 7 |
| 6 | [K26](#k26) | 1 of 1 |
| 7 | [K27](#k27) | 1 of 1 |

| Wave | Task | Agent | Depends on | Unblocks |
| --- | --- | --- | --- | --- |
| 1 | [K01](#k01) Playwright tests of S-F25-14 My requests | 🧪 test-writer | none | [K10](#k10), [K19](#k19) |
| 1 | [K02](#k02) Playwright tests of S-F25-15 Shipped | 🧪 test-writer | none | [K10](#k10), [K20](#k20) |
| 1 | [K03](#k03) Playwright tests of S-F25-16 Custom offer | 🧪 test-writer | none | [K10](#k10), [K21](#k21) |
| 1 | [K04](#k04) Playwright tests of S-F25-20 Requests assistant | 🧪 test-writer | none | [K10](#k10), [K22](#k22) |
| 1 | [K05](#k05) Playwright tests of S-F25-24 Public requests | 🧪 test-writer | none | [K10](#k10), [K23](#k23) |
| 1 | [K06](#k06) Playwright tests of the lists S-F25-L09 Request status and S-F25-L14 Votes | 🧪 test-writer | none | [K10](#k10), [K24](#k24), [K25](#k25) |
| 1 | [K07](#k07) Vitest tests of the plain-words status, the public row and the status badge | 🧪 test-writer | none | [K09](#k09), [K10](#k10) |
| 1 | [K08](#k08) Vitest tests of the tell-the-customer API clients and stores | 🧪 test-writer | none | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) |
| 2 | [K09](#k09) Request types, plain-words status, public row and status badge | 🖥️ frontend-implementer | [K07](#k07) | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K19](#k19), [K20](#k20), [K22](#k22), [K23](#k23), [K24](#k24) |
| 2 | [K10](#k10) English and French texts of the customer screens and lists | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |
| 3 | [K11](#k11) Requests API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K15](#k15) |
| 3 | [K12](#k12) Votes API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K16](#k16) |
| 3 | [K13](#k13) Custom offer API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K17](#k17) |
| 3 | [K14](#k14) Requests assistant API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K18](#k18) |
| 4 | [K15](#k15) Requests store | 🖥️ frontend-implementer | [K08](#k08), [K11](#k11) | [K19](#k19), [K20](#k20), [K24](#k24) |
| 4 | [K16](#k16) Votes store | 🖥️ frontend-implementer | [K08](#k08), [K12](#k12) | [K22](#k22), [K23](#k23), [K25](#k25) |
| 4 | [K17](#k17) Custom offer store | 🖥️ frontend-implementer | [K08](#k08), [K13](#k13) | [K21](#k21) |
| 4 | [K18](#k18) Requests assistant store | 🖥️ frontend-implementer | [K08](#k08), [K14](#k14) | [K22](#k22) |
| 5 | [K19](#k19) S-F25-14 My requests view | 🖥️ frontend-implementer | [K01](#k01), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |
| 5 | [K20](#k20) S-F25-15 Shipped view | 🖥️ frontend-implementer | [K02](#k02), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |
| 5 | [K21](#k21) S-F25-16 Custom offer view | 🖥️ frontend-implementer | [K03](#k03), [K10](#k10), [K17](#k17) | [K26](#k26) |
| 5 | [K22](#k22) S-F25-20 Requests assistant view | 🖥️ frontend-implementer | [K04](#k04), [K09](#k09), [K10](#k10), [K16](#k16), [K18](#k18) | [K26](#k26) |
| 5 | [K23](#k23) S-F25-24 Public requests view | 🖥️ frontend-implementer | [K05](#k05), [K09](#k09), [K10](#k10), [K16](#k16) | [K26](#k26) |
| 5 | [K24](#k24) S-F25-L09 Request status list view | 🖥️ frontend-implementer | [K06](#k06), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |
| 5 | [K25](#k25) S-F25-L14 Votes list view | 🖥️ frontend-implementer | [K06](#k06), [K10](#k10), [K16](#k16) | [K26](#k26) |
| 6 | [K26](#k26) Routes and menu entries of the customer screens | 🖥️ frontend-implementer | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27) |
| 7 | [K27](#k27) READMEs of frontend/devops and frontend | 📝 doc-writer | [K26](#k26) | none |

## Dependency graph

```mermaid
flowchart LR
  subgraph W1["Wave 1"]
    direction TB
    K01["K01 · 🧪 test-writer<br/>Playwright tests of S-F25-14 My requests"]:::test_writer
    K02["K02 · 🧪 test-writer<br/>Playwright tests of S-F25-15 Shipped"]:::test_writer
    K03["K03 · 🧪 test-writer<br/>Playwright tests of S-F25-16 Custom offer"]:::test_writer
    K04["K04 · 🧪 test-writer<br/>Playwright tests of S-F25-20 Requests assistant"]:::test_writer
    K05["K05 · 🧪 test-writer<br/>Playwright tests of S-F25-24 Public requests"]:::test_writer
    K06["K06 · 🧪 test-writer<br/>Playwright tests of the lists S-F25-L09 Request status and S-F25-L14 Votes"]:::test_writer
    K07["K07 · 🧪 test-writer<br/>Vitest tests of the plain-words status, the public row and the status badge"]:::test_writer
    K08["K08 · 🧪 test-writer<br/>Vitest tests of the tell-the-customer API clients and stores"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🖥️ frontend-implementer<br/>Request types, plain-words status, public row and status badge"]:::frontend_implementer
    K10["K10 · 🖥️ frontend-implementer<br/>English and French texts of the customer screens and lists"]:::frontend_implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🖥️ frontend-implementer<br/>Requests API client"]:::frontend_implementer
    K12["K12 · 🖥️ frontend-implementer<br/>Votes API client"]:::frontend_implementer
    K13["K13 · 🖥️ frontend-implementer<br/>Custom offer API client"]:::frontend_implementer
    K14["K14 · 🖥️ frontend-implementer<br/>Requests assistant API client"]:::frontend_implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🖥️ frontend-implementer<br/>Requests store"]:::frontend_implementer
    K16["K16 · 🖥️ frontend-implementer<br/>Votes store"]:::frontend_implementer
    K17["K17 · 🖥️ frontend-implementer<br/>Custom offer store"]:::frontend_implementer
    K18["K18 · 🖥️ frontend-implementer<br/>Requests assistant store"]:::frontend_implementer
  end
  subgraph W5["Wave 5"]
    direction TB
    K19["K19 · 🖥️ frontend-implementer<br/>S-F25-14 My requests view"]:::frontend_implementer
    K20["K20 · 🖥️ frontend-implementer<br/>S-F25-15 Shipped view"]:::frontend_implementer
    K21["K21 · 🖥️ frontend-implementer<br/>S-F25-16 Custom offer view"]:::frontend_implementer
    K22["K22 · 🖥️ frontend-implementer<br/>S-F25-20 Requests assistant view"]:::frontend_implementer
    K23["K23 · 🖥️ frontend-implementer<br/>S-F25-24 Public requests view"]:::frontend_implementer
    K24["K24 · 🖥️ frontend-implementer<br/>S-F25-L09 Request status list view"]:::frontend_implementer
    K25["K25 · 🖥️ frontend-implementer<br/>S-F25-L14 Votes list view"]:::frontend_implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K26["K26 · 🖥️ frontend-implementer<br/>Routes and menu entries of the customer screens"]:::frontend_implementer
  end
  subgraph W7["Wave 7"]
    direction TB
    K27["K27 · 📝 doc-writer<br/>READMEs of frontend/devops and frontend"]:::doc_writer
  end
  K07 --> K09
  K01 --> K10
  K02 --> K10
  K03 --> K10
  K04 --> K10
  K05 --> K10
  K06 --> K10
  K07 --> K10
  K08 --> K11
  K09 --> K11
  K08 --> K12
  K09 --> K12
  K08 --> K13
  K09 --> K13
  K08 --> K14
  K09 --> K14
  K08 --> K15
  K11 --> K15
  K08 --> K16
  K12 --> K16
  K08 --> K17
  K13 --> K17
  K08 --> K18
  K14 --> K18
  K01 --> K19
  K09 --> K19
  K10 --> K19
  K15 --> K19
  K02 --> K20
  K09 --> K20
  K10 --> K20
  K15 --> K20
  K03 --> K21
  K10 --> K21
  K17 --> K21
  K04 --> K22
  K09 --> K22
  K10 --> K22
  K16 --> K22
  K18 --> K22
  K05 --> K23
  K09 --> K23
  K10 --> K23
  K16 --> K23
  K06 --> K24
  K09 --> K24
  K10 --> K24
  K15 --> K24
  K06 --> K25
  K10 --> K25
  K16 --> K25
  K19 --> K26
  K20 --> K26
  K21 --> K26
  K22 --> K26
  K23 --> K26
  K24 --> K26
  K25 --> K26
  K26 --> K27
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef test_writer fill:#fff4d6,stroke:#b8860b,color:#3d2e00
```

## Tasks

### <a id="k01"></a>K01: Playwright tests of S-F25-14 My requests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K19](#k19) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/my-requests.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/my-requests.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the screen S-F25-14 My requests in `frontend/devops/e2e/tell-the-customer/my-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21). Import `test` and `expect` from `../fixtures/test` (the app scaffold of T1.09, which mirrors `frontend/backoffice/e2e/fixtures/test.ts`). Read the visible texts from the app's catalogues `frontend/devops/src/locales/{en,fr}.json`, the way `frontend/backoffice/e2e/errors/refused-call.e2e.ts` reads its texts, so the tests run in the four projects (light/dark, en/fr). Stub the devops API answers inside this file with `page.route` for the data and the system states. Take the endpoint paths from the v1 routers and OpenAPI of the devops service delivered by T1.26. If a path does not exist, report it as blocked (TKT-19) instead of inventing it.

States to cover, from the screen page and its mock-ups:
- **Normal:** my requests with plain-words statuses: received, studied, planned, shipped, or declined with the reason.
- **Entity states:** E-F25-09 Planned, Received and Shipped, and E-F25-01 Active, for U13 and U07.
- **Planned:** the release is shown.
- **Declined:** the reason and the vote are shown.
- **Comment:** a comment sent is added.
- **Empty:** "No request yet".
- **Loading:** the frame and titles at once with placeholder rows, and the data within 1 second (D408).
- **Error:** the D122 error pattern, with what was typed kept on screen.
- **Read-only:** own company only.
- **Offline:** phone viewport and `context.setOffline(true)`. The statuses stay readable, a banner says the connection is lost and the actions are disabled.

A test fails if a company or person name other than the user's own shows. Name tests as sentences.

Specifications:
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-{empty,loading,read-only}-desktop.html, s-f25-14-my-requests-offline-phone.html, and states/u13-owner/ and states/u07-administrator/s-f25-14-my-requests-e-f25-*.html
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k02"></a>K02: Playwright tests of S-F25-15 Shipped

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/shipped.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the screen S-F25-15 Shipped in `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21). Import `test` and `expect` from `../fixtures/test`, and read the texts from `frontend/devops/src/locales/{en,fr}.json` as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` does. Stub the devops API (T1.26 v1 paths) with `page.route` inside this file. If a path is missing, report it as blocked (TKT-19).

States:
- **Normal:** the shipped notice with its release, shown to the reporter and to a voter (UC-F25-15 2a).
- **Rating:** the user tries the feature and rates it, and the rating call is sent and confirmed.
- **Entity states:** E-F25-09 Planned, Received and Shipped for U13.
- **Empty:** never empty. The screen opens from a shipped request.
- **Loading:** placeholder rows, then the data within 1 second (D408).
- **Error:** the D122 pattern.
- **Read-only:** always read-only, apart from the rating.
- **Offline:** phone. Notices already received stay readable, with a banner and nothing queued.

Specifications:
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-{empty,loading,read-only}-desktop.html, s-f25-15-shipped-offline-phone.html, states/u13-owner/s-f25-15-shipped-e-f25-09-*.html
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k03"></a>K03: Playwright tests of S-F25-16 Custom offer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/custom-offer.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the screen S-F25-16 Custom offer in `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).

States:
- **Normal:** a custom need detected shows the feature-factory offer. The price shows only when the API returns one. Otherwise the screen says the priced offer comes with the feature factory (F19, P11), as the P1 page says that P1 records the offer.
- **Accepted:** the owner accepts, and the choice is sent as going to F19.
- **Declined:** the owner declines, and the request is shown as becoming a public vote (UC-F25-24).
- **Entity states:** E-F25-01 Active for U13 and U47.
- **Empty:** never empty.
- **Loading:** placeholders, then the data within 1 second (D408).
- **Error:** the D122 pattern.
- **Read-only:** only the owner chooses. U47 sees no accept or decline action.
- **Offline:** phone. A banner shows, every action is disabled and nothing is queued.

Specifications:
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-{empty,loading,read-only}-desktop.html, s-f25-16-custom-offer-offline-phone.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-custom-offer-e-f25-01-*.html
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k04"></a>K04: Playwright tests of S-F25-20 Requests assistant

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/requests-assistant.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the screen S-F25-20 Requests assistant in `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub with `page.route` the answers of the requests-assistant endpoint the devops service exposes (T1.26 and T1.27 v1 paths). If a path is missing, report it as blocked (TKT-19).

States:
- **Normal:** asking about a request of my company tells its status in plain words.
- **Refused:** asking about another company's request is refused with the D122 pattern.
- **Vote:** a vote cast from the conversation is counted.
- **Comment:** a comment from the conversation is added.
- **Entity states:** E-F25-09 Planned, Received and Shipped, E-F25-14 Counted and Withdrawn, and E-F25-01 Active, for U13 and U07.
- **Empty:** example questions.
- **Loading:** placeholders, then the data within 1 second (D408).
- **Error:** the D122 pattern, with the typed question kept.
- **Read-only:** own company only.
- **Offline:** phone. The assistant says it is offline, the question is queued, and once the network is back it is answered with a notification (D182).

Specifications:
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-{empty,loading,read-only}-desktop.html, s-f25-20-requests-assistant-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-20-requests-assistant-e-f25-*.html
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k05"></a>K05: Playwright tests of S-F25-24 Public requests

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K23](#k23) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/public-requests.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the screen S-F25-24 Public requests in `frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).

States:
- **Normal:** declined requests with their reason and vote count, in the columns Request, Status and reason, and Votes.
- **Anonymised:** no company or person name appears anywhere on the page, even when the stubbed answer carries one. Assert on the page text with a stub that includes a company and a person field (BR-F25-17).
- **Vote and withdraw:** the row actions, and the vote count changes.
- **Studied again:** a request whose answer returns the studied status after passing the threshold (26 votes, threshold 25) reads "studied" in plain words.
- **Entity states:** E-F25-09 Planned, Received, Declined and Shipped, and E-F25-14 Counted and Withdrawn, for U13 and U07.
- **Empty:** "No declined request".
- **Loading:** placeholders, then the first page within 1 second (D408).
- **Error:** a second vote of the same company is refused, shown with the D122 pattern.
- **Read-only:** employees read only, with no Vote or Withdraw.
- **Offline:** phone. The list stays visible and voting is disabled, with a banner.

Specifications:
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-{empty,loading,read-only}-desktop.html, s-f25-24-public-requests-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-24-public-requests-e-f25-*.html
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k06"></a>K06: Playwright tests of the lists S-F25-L09 Request status and S-F25-L14 Votes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/lists/request-status.e2e.ts`
- `frontend/devops/e2e/lists/votes.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on both files, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/lists/request-status.e2e.ts e2e/lists/votes.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of the two aggregated lists, one file each: `frontend/devops/e2e/lists/request-status.e2e.ts` (S-F25-L09) and `frontend/devops/e2e/lists/votes.e2e.ts` (S-F25-L14). They run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).

For each list, one test per state of its page: Loading (KPI strip, facets and table as placeholders), Listed, Filtered, No result ("Nothing matches these filters" with Clear filters), Empty, Selected (the bulk bar) and Error (the query failed, with Retry). Add one test on the phone viewport: the table scrolls sideways and the facets become a drawer.

What the lists show:
- **L09:** the columns Request and Status, the status as a plain-words badge (BR-F25-09), the facets State and Status (Planned, Received, Shipped, Declined), the KPI count, and Open going to S-F25-14.
- **L14:** the columns Request, State (Counted, Withdrawn), Company and Date, the facets State, Request and Company, the KPI count and new this month, the saved views All, Open: Counted and Recently changed, Open going to S-F25-12, and U47 seeing only their own records.

Performance test (D408): the first page of each list shows within 1 second, measured from navigation to the first row visible.

Specifications:
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html and lists/s-f25-l14-votes-*.html
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- Performance: docs/specs/05-non-functional/performance.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

### <a id="k07"></a>K07: Vitest tests of the plain-words status, the public row and the status badge

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K09](#k09), [K10](#k10) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/requests/plainStatus.spec.ts`
- `frontend/devops/tests/requests/publicRequest.spec.ts`
- `frontend/devops/tests/components/requests/RequestStatusBadge.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the three files, and `pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` fails only because the modules under test do not exist yet.

**Brief:**

Write Vitest tests in `frontend/devops/tests/`, on the pattern of `frontend/backoffice/tests/`. The modules they test come in K09.

1. `tests/requests/plainStatus.spec.ts` tests `plainStatus(status, reason?)` of `src/requests/plainStatus.ts`. It returns the catalogue key and parameters of the plain words of BR-F25-09: `requests.status.received`, `requests.status.studied`, `requests.status.planned` (with the release), `requests.status.shipped` (with the release), and `requests.status.declined` with the reason. A declined status without a reason is refused (it throws). Use `it.each` over the cases.
2. `tests/requests/publicRequest.spec.ts` tests `toPublicRequest(raw)` of `src/requests/publicRequest.ts`. It keeps only the request title, the status, the reason and the vote count, and drops every other field, such as a company, a person, an email or a reporter, whatever the server sent (BR-F25-17: never a company or person name).
3. `tests/components/requests/RequestStatusBadge.spec.ts` mounts `src/components/requests/RequestStatusBadge.vue` with the app's helpers (as `frontend/backoffice/tests/helpers/mountComponent.ts`). The badge shows the state as text, not by colour alone (the screen pages, Accessibility), in en and fr.

Specifications:
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md

### <a id="k08"></a>K08: Vitest tests of the tell-the-customer API clients and stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/standInTellTheCustomer.ts`
- `frontend/devops/tests/api/requestsClient.test.ts`
- `frontend/devops/tests/api/votesClient.test.ts`
- `frontend/devops/tests/api/offerClient.test.ts`
- `frontend/devops/tests/api/assistantClient.test.ts`
- `frontend/devops/tests/stores/requests.spec.ts`
- `frontend/devops/tests/stores/votes.spec.ts`
- `frontend/devops/tests/stores/offer.spec.ts`
- `frontend/devops/tests/stores/assistant.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the nine files, and `pnpm --filter ./frontend/devops exec vitest run tests/api tests/stores` fails only on the client and store modules that do not exist yet.

**Brief:**

Write Vitest tests for the data access of the five screens. Use no mocks: write `tests/api/standInTellTheCustomer.ts`, a real local HTTP server on the pattern of `frontend/backoffice/tests/api/platform/standInPlatform.ts`. It answers the v1 paths of the devops service delivered by T1.26 and T1.27 (read them from its routers or OpenAPI, and report blocked under TKT-19 if one is missing), and returns a D122 problem on demand.

API clients (built in K11 to K14):
- `requestsClient.test.ts` (`src/api/requestsClient.ts`): list my requests (first page of 50), read one request with its release or reason, add a comment, read a shipped notice, send a rating, and list the request status for S-F25-L09 with filters.
- `votesClient.test.ts` (`src/api/votesClient.ts`): list the public declined requests, vote, withdraw, a second vote refused (409 or the D122 code the service returns), and list the votes for S-F25-L14.
- `offerClient.test.ts` (`src/api/offerClient.ts`): read the custom offer, accept (to F19), decline.
- `assistantClient.test.ts` (`src/api/assistantClient.ts`): ask a question, get the answer, and another company's request refused.

Pinia stores (built in K15 to K18):
- `tests/stores/requests.spec.ts`: loading, loaded, empty and error states, the last loaded statuses kept when offline, and the comment added on success.
- `tests/stores/votes.spec.ts`: the vote count updated, a refused second vote kept as an error, and no company or person name kept in the public rows.
- `tests/stores/offer.spec.ts`: the choice recorded, and actions refused while offline.
- `tests/stores/assistant.spec.ts`: a question asked offline is queued and sent when the network is back, then notified (D182), and a typed question is kept on error.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- DevOps: docs/technical/operations/devops.md

### <a id="k09"></a>K09: Request types, plain-words status, public row and status badge

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K07](#k07) | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K19](#k19), [K20](#k20), [K22](#k22), [K23](#k23), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/requests/requestTypes.ts`
- `frontend/devops/src/requests/plainStatus.ts`
- `frontend/devops/src/requests/publicRequest.ts`
- `frontend/devops/src/components/requests/RequestStatusBadge.vue`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.

**Brief:**

Write the request rules of the customer screens in `frontend/devops`, until the tests of K07 pass.

- `src/requests/requestTypes.ts`: the TypeScript types of a request status (`received`, `studied`, `planned`, `shipped`, `declined`, with the release and the reason), of a vote (Counted, Withdrawn), of a public request row (title, status, reason, votes) and of a custom offer. Take the field names of E-F25-09 and E-F25-14 from the devops API of T1.26.
- `src/requests/plainStatus.ts`: returns the catalogue key and parameters for each status, in plain words (BR-F25-09). Declined needs its reason. Use the keys `requests.status.*` named in K07.
- `src/requests/publicRequest.ts`: `toPublicRequest` keeps only title, status, reason and votes, so that no company or person name ever reaches the public list (BR-F25-17).
- `src/components/requests/RequestStatusBadge.vue`: the badge that shows the state as text with the design tokens of `@simpleerp/tokens` (D407), from `plainStatus`.

Vue 3 with TypeScript, the `@simpleerp` packages only. Do not touch the locales (K10 owns them).

Specifications:
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md

### <a id="k10"></a>K10: English and French texts of the customer screens and lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/locales/en.json`
- `frontend/devops/src/locales/fr.json`

**Done when:** Both files parse as JSON with the same keys, every key that the e2e and Vitest files of K01 to K07 read is present, and `pnpm --filter ./frontend/devops run lint` passes.

**Brief:**

Add to `frontend/devops/src/locales/en.json` and `fr.json` every text the five screens and two lists show, so that the Playwright tests K01 to K06 and the Vitest tests K07 find them. Keep the keys the app already has.

Namespaces:
- `requests.status.*`: the plain words of BR-F25-09. Received, studied, planned with the release, shipped with the release, and declined with the reason.
- `tellCustomer.myRequests.*`, including the empty text "No request yet".
- `tellCustomer.shipped.*`, including the rating.
- `tellCustomer.customOffer.*`: the offer, accept and decline, and the line saying the priced offer comes with the feature factory (F19).
- `tellCustomer.assistant.*`: the example questions, the offline message and the queued question.
- `tellCustomer.publicRequests.*`: "No declined request", Vote, Withdraw, and the second vote refused.
- `lists.requestStatus.*` and `lists.votes.*`: columns, facets, KPIs, saved views, "Nothing matches these filters", Clear filters and Retry.
- `nav.requestStatus`, `nav.votes`, `nav.myRequests`, `nav.publicRequests` and `nav.requestsAssistant`, for the DevOps agents menu.

Write plain British English and plain French, with no em dash. Each key exists in both catalogues; the app's catalogue test, if T1.09 has one, must pass. The wording follows the screen pages and the HTML mock-ups.

Specifications:
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/

### <a id="k11"></a>K11: Requests API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/requestsClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/requestsClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write `frontend/devops/src/api/requestsClient.ts` on `@simpleerp/api-client` (`createApiClient` and its D122 problem errors), with the types of `src/requests/requestTypes.ts`. It covers:
- my requests, first page of 50, of the user's own company only;
- one request with its triage target, its release when planned, or its reason when declined;
- adding a comment (UC-F25-14);
- reading a shipped notice and sending a rating (UC-F25-15);
- the request status list with filters and facets (S-F25-L09).

Use the v1 paths of the devops service (T1.26). If a path is missing, report it as blocked (TKT-19). Retry a call that does not answer once before raising (BR-F3-32, as the use cases' error flows say).

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- DevOps: docs/technical/operations/devops.md

### <a id="k12"></a>K12: Votes API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/votesClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/votesClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write `frontend/devops/src/api/votesClient.ts` on `@simpleerp/api-client`. It covers:
- the public list of declined requests, mapped through `toPublicRequest` of `src/requests/publicRequest.ts` so that no company or person name is kept (BR-F25-17);
- vote and withdraw (UC-F25-24);
- the refusal of a second vote of the same company, raised as the D122 problem error;
- the votes list with filters, facets and saved views (S-F25-L14).

Use the v1 paths of the devops service (T1.26), and report blocked (TKT-19) if one is missing. Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md

### <a id="k13"></a>K13: Custom offer API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/offerClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/offerClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write `frontend/devops/src/api/offerClient.ts` on `@simpleerp/api-client`. It covers:
- reading the feature-factory offer of a custom need, whose price is optional, since F19's priced offer comes in P11;
- accepting, which sends the request to F19;
- declining, which leaves the request public as a vote (UC-F25-16, BR-F25-10, BR-F25-17).

Use the v1 paths of the devops service (T1.26), and report blocked (TKT-19) if one is missing. Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md

### <a id="k14"></a>K14: Requests assistant API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/assistantClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/assistantClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write `frontend/devops/src/api/assistantClient.ts` on `@simpleerp/api-client`. It asks the assistant about my requests and returns its answer: the status in plain words, a vote counted, or a comment added. A question about another company's request is refused, raised as the D122 problem error (UC-F25-20).

Use the requests-assistant path the devops service exposes (T1.26 and T1.27). The MCP and A2A tools themselves are T1.27's and are out of scope. If the path is missing, report it as blocked (TKT-19). Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md

### <a id="k15"></a>K15: Requests store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K11](#k11) | [K19](#k19), [K20](#k20), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/requests.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/requests.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the Pinia store `frontend/devops/src/stores/requests.ts` on `src/api/requestsClient.ts`. My requests, the shipped notice and the request status list read from it. It holds:
- the states loading, loaded, empty and error;
- the first page of 50 and the filters;
- the last loaded statuses kept readable offline, with nothing queued (D38, as S-F25-14 and S-F25-15 say);
- the comment added on success, with the typed text kept on error;
- the rating sent.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md

### <a id="k16"></a>K16: Votes store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K12](#k12) | [K22](#k22), [K23](#k23), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/votes.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/votes.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the Pinia store `frontend/devops/src/stores/votes.ts` on `src/api/votesClient.ts`. Public requests, the votes list and the assistant's votes read from it. It holds:
- the public declined requests, with no company or person name (BR-F25-17);
- vote and withdraw, with the count updated;
- a refused second vote kept as the screen's error (UC-F25-24 3e);
- the votes list's filters and saved views;
- the list last loaded kept visible offline, with voting disabled until the network is back.

Specifications:
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md

### <a id="k17"></a>K17: Custom offer store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K13](#k13) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/offer.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/offer.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the Pinia store `frontend/devops/src/stores/offer.ts` on `src/api/offerClient.ts`. It holds the offer and its states, and the owner's choice: accept to F19, or decline to a public vote. Every action is refused while offline and nothing is queued, since S-F25-16 is online only.

Specifications:
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md

### <a id="k18"></a>K18: Requests assistant store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K14](#k14) | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/assistant.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/assistant.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the Pinia store `frontend/devops/src/stores/assistant.ts` on `src/api/assistantClient.ts`. It holds:
- the conversation, and the example questions when it is empty;
- the answer;
- the refusal for another company's request;
- the typed question kept on error;
- offline, the question queued, then sent when the network is back, with a notification (D182, as S-F25-20 says).

Specifications:
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md

### <a id="k19"></a>K19: S-F25-14 My requests view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K01](#k01), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. Once K26 adds the route, `e2e/tell-the-customer/my-requests.e2e.ts` passes against the images of `compose.e2e.yaml`, checked by the verifier.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue` from its screen page and its HTML mock-ups, on the stores `src/stores/requests.ts` and `src/stores/votes.ts` (the vote of a declined request, UC-F25-14 2a), the badge `src/components/requests/RequestStatusBadge.vue` and the components of `@simpleerp/ui`: C-03 data table, C-02 form field for the comment, C-10 empty state, and ErrorBanner for D122.

The view shows:
- every state of the page: normal, empty "No request yet", loading (placeholders within 1 second, D408), error, read-only (own company only), and offline (a banner, statuses readable, actions disabled);
- the planned release, the declined reason with the vote, the triage target, and the comment.

Controls are labelled, and states show as text. Do not touch the routes (K26) or the locales (K10).

Specifications:
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-*.html and states/u13-owner/, states/u07-administrator/s-f25-14-*.html
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k20"></a>K20: S-F25-15 Shipped view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K02](#k02), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/ShippedView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/shipped.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/ShippedView.vue` from its screen page and mock-ups, on `src/stores/requests.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.

The view shows:
- the shipped notice with its release, to the reporter and to voters;
- try it, then rate, with the rating saved;
- every state: normal, loading (placeholders within 1 second, D408), error (D122), read-only apart from the rating, and offline (notices received stay readable, with a banner).

Do not touch the routes or the locales.

Specifications:
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-*.html and states/u13-owner/s-f25-15-*.html
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k21"></a>K21: S-F25-16 Custom offer view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K03](#k03), [K10](#k10), [K17](#k17) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/custom-offer.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue` from its screen page and mock-ups, on `src/stores/offer.ts`.

The view shows:
- the feature-factory offer of a custom need. The price shows when the API gives one; otherwise a line says the priced offer comes with the feature factory (F19, P11).
- accept (to F19) and decline (stays public as a vote), offered to the owner only, while U47 reads;
- every state: normal, loading within 1 second (D408), error (D122), read-only, and offline (a banner, every action disabled, nothing queued).

Do not touch the routes or the locales.

Specifications:
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-*.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-*.html
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

### <a id="k22"></a>K22: S-F25-20 Requests assistant view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K04](#k04), [K09](#k09), [K10](#k10), [K16](#k16), [K18](#k18) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/requests-assistant.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue` from its screen page and mock-ups, on `src/stores/assistant.ts`, `src/stores/votes.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.

The view shows:
- the conversation about my requests, with statuses in plain words, votes counted and comments;
- another company's request refused (D122);
- every state: empty (example questions), loading within 1 second (D408), error (the question kept), read-only (own company only), and offline (the assistant says it is offline, the question is queued and is answered with a notification when the network is back, D182).

Do not touch the routes or the locales.

Specifications:
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-*.html, states/u13-owner/ and states/u07-administrator/s-f25-20-*.html
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

### <a id="k23"></a>K23: S-F25-24 Public requests view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K05](#k05), [K09](#k09), [K10](#k10), [K16](#k16) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/public-requests.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue` from its screen page and mock-ups, on `src/stores/votes.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.

The view shows:
- the columns Request, Status and reason, and Votes, with no company or person name ever rendered (BR-F25-17);
- the row actions Vote and Withdraw for owners and administrators, and read-only for employees;
- a second vote refused, shown as the error;
- a request studied again after the threshold, in plain words;
- every state: empty "No declined request", loading within 1 second (D408), and offline (the list stays visible, voting disabled, a banner).

Do not touch the routes or the locales.

Specifications:
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-24-*.html
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

### <a id="k24"></a>K24: S-F25-L09 Request status list view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K06](#k06), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/RequestStatusListView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/request-status.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/lists/RequestStatusListView.vue`, the aggregated list S-F25-L09, on `src/stores/requests.ts` and the badge `src/components/requests/RequestStatusBadge.vue`. Reuse the aggregated-list building blocks the app already has from T1.09's lists S-F25-L01 to L03 (C-03 data table, C-15 facet panel, C-16 KPI strip, C-09 chart) without changing them. If they are missing, report it as blocked (TKT-19) instead of copying them.

The list shows:
- the columns Request and Status;
- the facets State and Status;
- the KPI count, and the chart of count by state;
- the saved views All and Recently changed;
- the bulk bar, and Open going to S-F25-14;
- the states Loading, Listed (first 50), Filtered, No result, Empty, Selected and Error with Retry;
- on the phone, the table scrolls sideways and the facets become a drawer;
- the first page within 1 second (D408).

Specifications:
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- Performance: docs/specs/05-non-functional/performance.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k25"></a>K25: S-F25-L14 Votes list view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K06](#k06), [K10](#k10), [K16](#k16) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/VotesListView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/votes.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/lists/VotesListView.vue`, the aggregated list S-F25-L14, on `src/stores/votes.ts`. Reuse T1.09's aggregated-list building blocks without changing them, and report blocked (TKT-19) if they are missing.

The list shows:
- the columns Request, State (Counted, Withdrawn), Company and Date;
- the facets State, Request and Company;
- the KPIs count and new this month;
- the saved views All, Open: Counted and Recently changed;
- the date editable in its cell unless the state locks it;
- Open going to S-F25-12, and U47 seeing only their own records;
- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry, with the phone layout;
- the first page within 1 second (D408).

This list is not the public list. It may show a company to the users whose roles allow it (S-F25-L14 Personas).

Specifications:
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l14-votes-*.html
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- Performance: docs/specs/05-non-functional/performance.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

### <a id="k26"></a>K26: Routes and menu entries of the customer screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 6 | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass, and every Playwright file of K01 to K06 passes against the images of `compose.e2e.yaml` (`pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/tell-the-customer e2e/lists`).

**Brief:**

Add, in `frontend/devops/src/router/routes.ts`, lazily imported routes with their `titleKey`:
- `/requests/mine` to MyRequestsView;
- `/requests/:id/shipped` to ShippedView;
- `/requests/:id/offer` to CustomOfferView;
- `/requests/assistant` to RequestsAssistantView;
- `/requests/public` to PublicRequestsView;
- `/lists/request-status` to RequestStatusListView;
- `/lists/votes` to VotesListView.

In `src/navigation/items.ts`, add the DevOps agents menu entries My requests, Public requests, Requests assistant, Request status and Votes (D495, as the lists' Entry points say), with the `nav.*` keys of K10. Keep T1.09's entries and routes. If T1.09 already set other route paths for this app, follow its pattern and use the paths the Playwright tests K01 to K06 open.

Specifications:
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md

### <a id="k27"></a>K27: READMEs of frontend/devops and frontend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/graph.svg`
- `frontend/devops/.graphify/GRAPH_REPORT.md`
- `frontend/README.md`
- `frontend/.graphify/graph.svg`
- `frontend/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.

**Brief:**

Update `frontend/devops/README.md` with the `readme` skill (`.claude/skills/readme/`) and its template (TKT-29). Keep its shape: header, status callout, table of contents, Overview, Business logic, How it works, Code graph and Structure.

- **Overview** adds the five customer screens and the two lists of FL-F25-05.
- **Business logic** adds statuses in plain words (BR-F25-09), the public declined list with no company or person name and its votes, one per company, studied again past the threshold (BR-F25-17), and custom needs offered to the feature factory (BR-F25-10).
- **How it works** adds the path from view to store to API client to the devops v1 API, each step linked to its file, with a Mermaid diagram.
- **Structure** adds the new folders: `src/requests`, `src/api`, `src/stores`, `src/views/tell-the-customer`, `src/views/lists`, `src/components/requests`, `e2e/tell-the-customer` and `e2e/lists`.
- **Testing** names the Playwright and Vitest files.

Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops`. Then update `frontend/README.md`, the folder above, so that its tree and prose mention the customer screens of `frontend/devops`, and redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend`.

Invent nothing (TKT-8). The priced offer comes with F19 in P11, and the API behind the screens is T1.26's. Write plain British English, with no em dash.

Specifications:
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- Repository layout: docs/technical/architecture/repository-layout.md
- DevOps: docs/technical/operations/devops.md
- D438: docs/specs/06-decisions/technical/d438-repository-layout.md

<!-- /plan:graph -->

## Task graph

<details>
<summary>🤖 Task graph as read by <code>/ticket-run</code> (json)</summary>

```json
[
  {
    "id": "K01",
    "title": "Playwright tests of S-F25-14 My requests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/tell-the-customer/my-requests.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-14 My requests in `frontend/devops/e2e/tell-the-customer/my-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21). Import `test` and `expect` from `../fixtures/test` (the app scaffold of T1.09, which mirrors `frontend/backoffice/e2e/fixtures/test.ts`). Read the visible texts from the app's catalogues `frontend/devops/src/locales/{en,fr}.json`, the way `frontend/backoffice/e2e/errors/refused-call.e2e.ts` reads its texts, so the tests run in the four projects (light/dark, en/fr). Stub the devops API answers inside this file with `page.route` for the data and the system states. Take the endpoint paths from the v1 routers and OpenAPI of the devops service delivered by T1.26. If a path does not exist, report it as blocked (TKT-19) instead of inventing it.\n\nStates to cover, from the screen page and its mock-ups:\n- **Normal:** my requests with plain-words statuses: received, studied, planned, shipped, or declined with the reason.\n- **Entity states:** E-F25-09 Planned, Received and Shipped, and E-F25-01 Active, for U13 and U07.\n- **Planned:** the release is shown.\n- **Declined:** the reason and the vote are shown.\n- **Comment:** a comment sent is added.\n- **Empty:** \"No request yet\".\n- **Loading:** the frame and titles at once with placeholder rows, and the data within 1 second (D408).\n- **Error:** the D122 error pattern, with what was typed kept on screen.\n- **Read-only:** own company only.\n- **Offline:** phone viewport and `context.setOffline(true)`. The statuses stay readable, a banner says the connection is lost and the actions are disabled.\n\nA test fails if a company or person name other than the user's own shows. Name tests as sentences.\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-{empty,loading,read-only}-desktop.html, s-f25-14-my-requests-offline-phone.html, and states/u13-owner/ and states/u07-administrator/s-f25-14-my-requests-e-f25-*.html\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/my-requests.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K02",
    "title": "Playwright tests of S-F25-15 Shipped",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/tell-the-customer/shipped.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-15 Shipped in `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21). Import `test` and `expect` from `../fixtures/test`, and read the texts from `frontend/devops/src/locales/{en,fr}.json` as `frontend/backoffice/e2e/errors/refused-call.e2e.ts` does. Stub the devops API (T1.26 v1 paths) with `page.route` inside this file. If a path is missing, report it as blocked (TKT-19).\n\nStates:\n- **Normal:** the shipped notice with its release, shown to the reporter and to a voter (UC-F25-15 2a).\n- **Rating:** the user tries the feature and rates it, and the rating call is sent and confirmed.\n- **Entity states:** E-F25-09 Planned, Received and Shipped for U13.\n- **Empty:** never empty. The screen opens from a shipped request.\n- **Loading:** placeholder rows, then the data within 1 second (D408).\n- **Error:** the D122 pattern.\n- **Read-only:** always read-only, apart from the rating.\n- **Offline:** phone. Notices already received stay readable, with a banner and nothing queued.\n\nSpecifications:\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-{empty,loading,read-only}-desktop.html, s-f25-15-shipped-offline-phone.html, states/u13-owner/s-f25-15-shipped-e-f25-09-*.html\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/shipped.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K03",
    "title": "Playwright tests of S-F25-16 Custom offer",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-16 Custom offer in `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).\n\nStates:\n- **Normal:** a custom need detected shows the feature-factory offer. The price shows only when the API returns one. Otherwise the screen says the priced offer comes with the feature factory (F19, P11), as the P1 page says that P1 records the offer.\n- **Accepted:** the owner accepts, and the choice is sent as going to F19.\n- **Declined:** the owner declines, and the request is shown as becoming a public vote (UC-F25-24).\n- **Entity states:** E-F25-01 Active for U13 and U47.\n- **Empty:** never empty.\n- **Loading:** placeholders, then the data within 1 second (D408).\n- **Error:** the D122 pattern.\n- **Read-only:** only the owner chooses. U47 sees no accept or decline action.\n- **Offline:** phone. A banner shows, every action is disabled and nothing is queued.\n\nSpecifications:\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-{empty,loading,read-only}-desktop.html, s-f25-16-custom-offer-offline-phone.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-custom-offer-e-f25-01-*.html\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/custom-offer.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K04",
    "title": "Playwright tests of S-F25-20 Requests assistant",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-20 Requests assistant in `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub with `page.route` the answers of the requests-assistant endpoint the devops service exposes (T1.26 and T1.27 v1 paths). If a path is missing, report it as blocked (TKT-19).\n\nStates:\n- **Normal:** asking about a request of my company tells its status in plain words.\n- **Refused:** asking about another company's request is refused with the D122 pattern.\n- **Vote:** a vote cast from the conversation is counted.\n- **Comment:** a comment from the conversation is added.\n- **Entity states:** E-F25-09 Planned, Received and Shipped, E-F25-14 Counted and Withdrawn, and E-F25-01 Active, for U13 and U07.\n- **Empty:** example questions.\n- **Loading:** placeholders, then the data within 1 second (D408).\n- **Error:** the D122 pattern, with the typed question kept.\n- **Read-only:** own company only.\n- **Offline:** phone. The assistant says it is offline, the question is queued, and once the network is back it is answered with a notification (D182).\n\nSpecifications:\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-{empty,loading,read-only}-desktop.html, s-f25-20-requests-assistant-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-20-requests-assistant-e-f25-*.html\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/requests-assistant.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K05",
    "title": "Playwright tests of S-F25-24 Public requests",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the screen S-F25-24 Public requests in `frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).\n\nStates:\n- **Normal:** declined requests with their reason and vote count, in the columns Request, Status and reason, and Votes.\n- **Anonymised:** no company or person name appears anywhere on the page, even when the stubbed answer carries one. Assert on the page text with a stub that includes a company and a person field (BR-F25-17).\n- **Vote and withdraw:** the row actions, and the vote count changes.\n- **Studied again:** a request whose answer returns the studied status after passing the threshold (26 votes, threshold 25) reads \"studied\" in plain words.\n- **Entity states:** E-F25-09 Planned, Received, Declined and Shipped, and E-F25-14 Counted and Withdrawn, for U13 and U07.\n- **Empty:** \"No declined request\".\n- **Loading:** placeholders, then the first page within 1 second (D408).\n- **Error:** a second vote of the same company is refused, shown with the D122 pattern.\n- **Read-only:** employees read only, with no Vote or Withdraw.\n- **Offline:** phone. The list stays visible and voting is disabled, with a banner.\n\nSpecifications:\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-{empty,loading,read-only}-desktop.html, s-f25-24-public-requests-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-24-public-requests-e-f25-*.html\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/public-requests.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K06",
    "title": "Playwright tests of the lists S-F25-L09 Request status and S-F25-L14 Votes",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/e2e/lists/request-status.e2e.ts",
      "frontend/devops/e2e/lists/votes.e2e.ts"
    ],
    "brief": "Write the Playwright tests of the two aggregated lists, one file each: `frontend/devops/e2e/lists/request-status.e2e.ts` (S-F25-L09) and `frontend/devops/e2e/lists/votes.e2e.ts` (S-F25-L14). They run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).\n\nFor each list, one test per state of its page: Loading (KPI strip, facets and table as placeholders), Listed, Filtered, No result (\"Nothing matches these filters\" with Clear filters), Empty, Selected (the bulk bar) and Error (the query failed, with Retry). Add one test on the phone viewport: the table scrolls sideways and the facets become a drawer.\n\nWhat the lists show:\n- **L09:** the columns Request and Status, the status as a plain-words badge (BR-F25-09), the facets State and Status (Planned, Received, Shipped, Declined), the KPI count, and Open going to S-F25-14.\n- **L14:** the columns Request, State (Counted, Withdrawn), Company and Date, the facets State, Request and Company, the KPI count and new this month, the saved views All, Open: Counted and Recently changed, Open going to S-F25-12, and U47 seeing only their own records.\n\nPerformance test (D408): the first page of each list shows within 1 second, measured from navigation to the first row visible.\n\nSpecifications:\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html and lists/s-f25-l14-votes-*.html\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on both files, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/lists/request-status.e2e.ts e2e/lists/votes.e2e.ts` lists one test per state above.",
    "wave": 1
  },
  {
    "id": "K07",
    "title": "Vitest tests of the plain-words status, the public row and the status badge",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/requests/plainStatus.spec.ts",
      "frontend/devops/tests/requests/publicRequest.spec.ts",
      "frontend/devops/tests/components/requests/RequestStatusBadge.spec.ts"
    ],
    "brief": "Write Vitest tests in `frontend/devops/tests/`, on the pattern of `frontend/backoffice/tests/`. The modules they test come in K09.\n\n1. `tests/requests/plainStatus.spec.ts` tests `plainStatus(status, reason?)` of `src/requests/plainStatus.ts`. It returns the catalogue key and parameters of the plain words of BR-F25-09: `requests.status.received`, `requests.status.studied`, `requests.status.planned` (with the release), `requests.status.shipped` (with the release), and `requests.status.declined` with the reason. A declined status without a reason is refused (it throws). Use `it.each` over the cases.\n2. `tests/requests/publicRequest.spec.ts` tests `toPublicRequest(raw)` of `src/requests/publicRequest.ts`. It keeps only the request title, the status, the reason and the vote count, and drops every other field, such as a company, a person, an email or a reporter, whatever the server sent (BR-F25-17: never a company or person name).\n3. `tests/components/requests/RequestStatusBadge.spec.ts` mounts `src/components/requests/RequestStatusBadge.vue` with the app's helpers (as `frontend/backoffice/tests/helpers/mountComponent.ts`). The badge shows the state as text, not by colour alone (the screen pages, Accessibility), in en and fr.\n\nSpecifications:\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the three files, and `pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` fails only because the modules under test do not exist yet.",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Vitest tests of the tell-the-customer API clients and stores",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/standInTellTheCustomer.ts",
      "frontend/devops/tests/api/requestsClient.test.ts",
      "frontend/devops/tests/api/votesClient.test.ts",
      "frontend/devops/tests/api/offerClient.test.ts",
      "frontend/devops/tests/api/assistantClient.test.ts",
      "frontend/devops/tests/stores/requests.spec.ts",
      "frontend/devops/tests/stores/votes.spec.ts",
      "frontend/devops/tests/stores/offer.spec.ts",
      "frontend/devops/tests/stores/assistant.spec.ts"
    ],
    "brief": "Write Vitest tests for the data access of the five screens. Use no mocks: write `tests/api/standInTellTheCustomer.ts`, a real local HTTP server on the pattern of `frontend/backoffice/tests/api/platform/standInPlatform.ts`. It answers the v1 paths of the devops service delivered by T1.26 and T1.27 (read them from its routers or OpenAPI, and report blocked under TKT-19 if one is missing), and returns a D122 problem on demand.\n\nAPI clients (built in K11 to K14):\n- `requestsClient.test.ts` (`src/api/requestsClient.ts`): list my requests (first page of 50), read one request with its release or reason, add a comment, read a shipped notice, send a rating, and list the request status for S-F25-L09 with filters.\n- `votesClient.test.ts` (`src/api/votesClient.ts`): list the public declined requests, vote, withdraw, a second vote refused (409 or the D122 code the service returns), and list the votes for S-F25-L14.\n- `offerClient.test.ts` (`src/api/offerClient.ts`): read the custom offer, accept (to F19), decline.\n- `assistantClient.test.ts` (`src/api/assistantClient.ts`): ask a question, get the answer, and another company's request refused.\n\nPinia stores (built in K15 to K18):\n- `tests/stores/requests.spec.ts`: loading, loaded, empty and error states, the last loaded statuses kept when offline, and the comment added on success.\n- `tests/stores/votes.spec.ts`: the vote count updated, a refused second vote kept as an error, and no company or person name kept in the public rows.\n- `tests/stores/offer.spec.ts`: the choice recorded, and actions refused while offline.\n- `tests/stores/assistant.spec.ts`: a question asked offline is queued and sent when the network is back, then notified (D182), and a typed question is kept on error.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- DevOps: docs/technical/operations/devops.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the nine files, and `pnpm --filter ./frontend/devops exec vitest run tests/api tests/stores` fails only on the client and store modules that do not exist yet.",
    "wave": 1
  },
  {
    "id": "K09",
    "title": "Request types, plain-words status, public row and status badge",
    "agent": "frontend-implementer",
    "depends_on": [
      "K07"
    ],
    "files": [
      "frontend/devops/src/requests/requestTypes.ts",
      "frontend/devops/src/requests/plainStatus.ts",
      "frontend/devops/src/requests/publicRequest.ts",
      "frontend/devops/src/components/requests/RequestStatusBadge.vue"
    ],
    "brief": "Write the request rules of the customer screens in `frontend/devops`, until the tests of K07 pass.\n\n- `src/requests/requestTypes.ts`: the TypeScript types of a request status (`received`, `studied`, `planned`, `shipped`, `declined`, with the release and the reason), of a vote (Counted, Withdrawn), of a public request row (title, status, reason, votes) and of a custom offer. Take the field names of E-F25-09 and E-F25-14 from the devops API of T1.26.\n- `src/requests/plainStatus.ts`: returns the catalogue key and parameters for each status, in plain words (BR-F25-09). Declined needs its reason. Use the keys `requests.status.*` named in K07.\n- `src/requests/publicRequest.ts`: `toPublicRequest` keeps only title, status, reason and votes, so that no company or person name ever reaches the public list (BR-F25-17).\n- `src/components/requests/RequestStatusBadge.vue`: the badge that shows the state as text with the design tokens of `@simpleerp/tokens` (D407), from `plainStatus`.\n\nVue 3 with TypeScript, the `@simpleerp` packages only. Do not touch the locales (K10 owns them).\n\nSpecifications:\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "wave": 2
  },
  {
    "id": "K10",
    "title": "English and French texts of the customer screens and lists",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K02",
      "K03",
      "K04",
      "K05",
      "K06",
      "K07"
    ],
    "files": [
      "frontend/devops/src/locales/en.json",
      "frontend/devops/src/locales/fr.json"
    ],
    "brief": "Add to `frontend/devops/src/locales/en.json` and `fr.json` every text the five screens and two lists show, so that the Playwright tests K01 to K06 and the Vitest tests K07 find them. Keep the keys the app already has.\n\nNamespaces:\n- `requests.status.*`: the plain words of BR-F25-09. Received, studied, planned with the release, shipped with the release, and declined with the reason.\n- `tellCustomer.myRequests.*`, including the empty text \"No request yet\".\n- `tellCustomer.shipped.*`, including the rating.\n- `tellCustomer.customOffer.*`: the offer, accept and decline, and the line saying the priced offer comes with the feature factory (F19).\n- `tellCustomer.assistant.*`: the example questions, the offline message and the queued question.\n- `tellCustomer.publicRequests.*`: \"No declined request\", Vote, Withdraw, and the second vote refused.\n- `lists.requestStatus.*` and `lists.votes.*`: columns, facets, KPIs, saved views, \"Nothing matches these filters\", Clear filters and Retry.\n- `nav.requestStatus`, `nav.votes`, `nav.myRequests`, `nav.publicRequests` and `nav.requestsAssistant`, for the DevOps agents menu.\n\nWrite plain British English and plain French, with no em dash. Each key exists in both catalogues; the app's catalogue test, if T1.09 has one, must pass. The wording follows the screen pages and the HTML mock-ups.\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/",
    "done_when": "Both files parse as JSON with the same keys, every key that the e2e and Vitest files of K01 to K07 read is present, and `pnpm --filter ./frontend/devops run lint` passes.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Requests API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/requestsClient.ts"
    ],
    "brief": "Write `frontend/devops/src/api/requestsClient.ts` on `@simpleerp/api-client` (`createApiClient` and its D122 problem errors), with the types of `src/requests/requestTypes.ts`. It covers:\n- my requests, first page of 50, of the user's own company only;\n- one request with its triage target, its release when planned, or its reason when declined;\n- adding a comment (UC-F25-14);\n- reading a shipped notice and sending a rating (UC-F25-15);\n- the request status list with filters and facets (S-F25-L09).\n\nUse the v1 paths of the devops service (T1.26). If a path is missing, report it as blocked (TKT-19). Retry a call that does not answer once before raising (BR-F3-32, as the use cases' error flows say).\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- DevOps: docs/technical/operations/devops.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/requestsClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Votes API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/votesClient.ts"
    ],
    "brief": "Write `frontend/devops/src/api/votesClient.ts` on `@simpleerp/api-client`. It covers:\n- the public list of declined requests, mapped through `toPublicRequest` of `src/requests/publicRequest.ts` so that no company or person name is kept (BR-F25-17);\n- vote and withdraw (UC-F25-24);\n- the refusal of a second vote of the same company, raised as the D122 problem error;\n- the votes list with filters, facets and saved views (S-F25-L14).\n\nUse the v1 paths of the devops service (T1.26), and report blocked (TKT-19) if one is missing. Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/votesClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Custom offer API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/offerClient.ts"
    ],
    "brief": "Write `frontend/devops/src/api/offerClient.ts` on `@simpleerp/api-client`. It covers:\n- reading the feature-factory offer of a custom need, whose price is optional, since F19's priced offer comes in P11;\n- accepting, which sends the request to F19;\n- declining, which leaves the request public as a vote (UC-F25-16, BR-F25-10, BR-F25-17).\n\nUse the v1 paths of the devops service (T1.26), and report blocked (TKT-19) if one is missing. Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/offerClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Requests assistant API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/assistantClient.ts"
    ],
    "brief": "Write `frontend/devops/src/api/assistantClient.ts` on `@simpleerp/api-client`. It asks the assistant about my requests and returns its answer: the status in plain words, a vote counted, or a comment added. A question about another company's request is refused, raised as the D122 problem error (UC-F25-20).\n\nUse the requests-assistant path the devops service exposes (T1.26 and T1.27). The MCP and A2A tools themselves are T1.27's and are out of scope. If the path is missing, report it as blocked (TKT-19). Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/assistantClient.test.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Requests store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K11"
    ],
    "files": [
      "frontend/devops/src/stores/requests.ts"
    ],
    "brief": "Write the Pinia store `frontend/devops/src/stores/requests.ts` on `src/api/requestsClient.ts`. My requests, the shipped notice and the request status list read from it. It holds:\n- the states loading, loaded, empty and error;\n- the first page of 50 and the filters;\n- the last loaded statuses kept readable offline, with nothing queued (D38, as S-F25-14 and S-F25-15 say);\n- the comment added on success, with the typed text kept on error;\n- the rating sent.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/requests.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Votes store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K12"
    ],
    "files": [
      "frontend/devops/src/stores/votes.ts"
    ],
    "brief": "Write the Pinia store `frontend/devops/src/stores/votes.ts` on `src/api/votesClient.ts`. Public requests, the votes list and the assistant's votes read from it. It holds:\n- the public declined requests, with no company or person name (BR-F25-17);\n- vote and withdraw, with the count updated;\n- a refused second vote kept as the screen's error (UC-F25-24 3e);\n- the votes list's filters and saved views;\n- the list last loaded kept visible offline, with voting disabled until the network is back.\n\nSpecifications:\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/votes.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Custom offer store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K13"
    ],
    "files": [
      "frontend/devops/src/stores/offer.ts"
    ],
    "brief": "Write the Pinia store `frontend/devops/src/stores/offer.ts` on `src/api/offerClient.ts`. It holds the offer and its states, and the owner's choice: accept to F19, or decline to a public vote. Every action is refused while offline and nothing is queued, since S-F25-16 is online only.\n\nSpecifications:\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/offer.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 4
  },
  {
    "id": "K18",
    "title": "Requests assistant store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K14"
    ],
    "files": [
      "frontend/devops/src/stores/assistant.ts"
    ],
    "brief": "Write the Pinia store `frontend/devops/src/stores/assistant.ts` on `src/api/assistantClient.ts`. It holds:\n- the conversation, and the example questions when it is empty;\n- the answer;\n- the refusal for another company's request;\n- the typed question kept on error;\n- offline, the question queued, then sent when the network is back, with a notification (D182, as S-F25-20 says).\n\nSpecifications:\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/assistant.spec.ts` passes, and lint and typecheck of `./frontend/devops` pass.",
    "wave": 4
  },
  {
    "id": "K19",
    "title": "S-F25-14 My requests view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K01",
      "K09",
      "K10",
      "K15"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/MyRequestsView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue` from its screen page and its HTML mock-ups, on the stores `src/stores/requests.ts` and `src/stores/votes.ts` (the vote of a declined request, UC-F25-14 2a), the badge `src/components/requests/RequestStatusBadge.vue` and the components of `@simpleerp/ui`: C-03 data table, C-02 form field for the comment, C-10 empty state, and ErrorBanner for D122.\n\nThe view shows:\n- every state of the page: normal, empty \"No request yet\", loading (placeholders within 1 second, D408), error, read-only (own company only), and offline (a banner, statuses readable, actions disabled);\n- the planned release, the declined reason with the vote, the triage target, and the comment.\n\nControls are labelled, and states show as text. Do not touch the routes (K26) or the locales (K10).\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-*.html and states/u13-owner/, states/u07-administrator/s-f25-14-*.html\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. Once K26 adds the route, `e2e/tell-the-customer/my-requests.e2e.ts` passes against the images of `compose.e2e.yaml`, checked by the verifier.",
    "wave": 5
  },
  {
    "id": "K20",
    "title": "S-F25-15 Shipped view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K02",
      "K09",
      "K10",
      "K15"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/ShippedView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/ShippedView.vue` from its screen page and mock-ups, on `src/stores/requests.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.\n\nThe view shows:\n- the shipped notice with its release, to the reporter and to voters;\n- try it, then rate, with the rating saved;\n- every state: normal, loading (placeholders within 1 second, D408), error (D122), read-only apart from the rating, and offline (notices received stay readable, with a banner).\n\nDo not touch the routes or the locales.\n\nSpecifications:\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-*.html and states/u13-owner/s-f25-15-*.html\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/shipped.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K21",
    "title": "S-F25-16 Custom offer view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K03",
      "K10",
      "K17"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/CustomOfferView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue` from its screen page and mock-ups, on `src/stores/offer.ts`.\n\nThe view shows:\n- the feature-factory offer of a custom need. The price shows when the API gives one; otherwise a line says the priced offer comes with the feature factory (F19, P11).\n- accept (to F19) and decline (stays public as a vote), offered to the owner only, while U47 reads;\n- every state: normal, loading within 1 second (D408), error (D122), read-only, and offline (a banner, every action disabled, nothing queued).\n\nDo not touch the routes or the locales.\n\nSpecifications:\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-*.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-*.html\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/custom-offer.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K22",
    "title": "S-F25-20 Requests assistant view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K04",
      "K09",
      "K10",
      "K16",
      "K18"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue` from its screen page and mock-ups, on `src/stores/assistant.ts`, `src/stores/votes.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.\n\nThe view shows:\n- the conversation about my requests, with statuses in plain words, votes counted and comments;\n- another company's request refused (D122);\n- every state: empty (example questions), loading within 1 second (D408), error (the question kept), read-only (own company only), and offline (the assistant says it is offline, the question is queued and is answered with a notification when the network is back, D182).\n\nDo not touch the routes or the locales.\n\nSpecifications:\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-*.html, states/u13-owner/ and states/u07-administrator/s-f25-20-*.html\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/requests-assistant.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K23",
    "title": "S-F25-24 Public requests view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K05",
      "K09",
      "K10",
      "K16"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue` from its screen page and mock-ups, on `src/stores/votes.ts` and the badge `src/components/requests/RequestStatusBadge.vue`.\n\nThe view shows:\n- the columns Request, Status and reason, and Votes, with no company or person name ever rendered (BR-F25-17);\n- the row actions Vote and Withdraw for owners and administrators, and read-only for employees;\n- a second vote refused, shown as the error;\n- a request studied again after the threshold, in plain words;\n- every state: empty \"No declined request\", loading within 1 second (D408), and offline (the list stays visible, voting disabled, a banner).\n\nDo not touch the routes or the locales.\n\nSpecifications:\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-24-*.html\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/public-requests.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K24",
    "title": "S-F25-L09 Request status list view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K09",
      "K10",
      "K15"
    ],
    "files": [
      "frontend/devops/src/views/lists/RequestStatusListView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/lists/RequestStatusListView.vue`, the aggregated list S-F25-L09, on `src/stores/requests.ts` and the badge `src/components/requests/RequestStatusBadge.vue`. Reuse the aggregated-list building blocks the app already has from T1.09's lists S-F25-L01 to L03 (C-03 data table, C-15 facet panel, C-16 KPI strip, C-09 chart) without changing them. If they are missing, report it as blocked (TKT-19) instead of copying them.\n\nThe list shows:\n- the columns Request and Status;\n- the facets State and Status;\n- the KPI count, and the chart of count by state;\n- the saved views All and Recently changed;\n- the bulk bar, and Open going to S-F25-14;\n- the states Loading, Listed (first 50), Filtered, No result, Empty, Selected and Error with Retry;\n- on the phone, the table scrolls sideways and the facets become a drawer;\n- the first page within 1 second (D408).\n\nSpecifications:\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/request-status.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K25",
    "title": "S-F25-L14 Votes list view",
    "agent": "frontend-implementer",
    "depends_on": [
      "K06",
      "K10",
      "K16"
    ],
    "files": [
      "frontend/devops/src/views/lists/VotesListView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/lists/VotesListView.vue`, the aggregated list S-F25-L14, on `src/stores/votes.ts`. Reuse T1.09's aggregated-list building blocks without changing them, and report blocked (TKT-19) if they are missing.\n\nThe list shows:\n- the columns Request, State (Counted, Withdrawn), Company and Date;\n- the facets State, Request and Company;\n- the KPIs count and new this month;\n- the saved views All, Open: Counted and Recently changed;\n- the date editable in its cell unless the state locks it;\n- Open going to S-F25-12, and U47 seeing only their own records;\n- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry, with the phone layout;\n- the first page within 1 second (D408).\n\nThis list is not the public list. It may show a company to the users whose roles allow it (S-F25-L14 Personas).\n\nSpecifications:\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l14-votes-*.html\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/votes.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "wave": 5
  },
  {
    "id": "K26",
    "title": "Routes and menu entries of the customer screens",
    "agent": "frontend-implementer",
    "depends_on": [
      "K19",
      "K20",
      "K21",
      "K22",
      "K23",
      "K24",
      "K25"
    ],
    "files": [
      "frontend/devops/src/router/routes.ts",
      "frontend/devops/src/navigation/items.ts"
    ],
    "brief": "Add, in `frontend/devops/src/router/routes.ts`, lazily imported routes with their `titleKey`:\n- `/requests/mine` to MyRequestsView;\n- `/requests/:id/shipped` to ShippedView;\n- `/requests/:id/offer` to CustomOfferView;\n- `/requests/assistant` to RequestsAssistantView;\n- `/requests/public` to PublicRequestsView;\n- `/lists/request-status` to RequestStatusListView;\n- `/lists/votes` to VotesListView.\n\nIn `src/navigation/items.ts`, add the DevOps agents menu entries My requests, Public requests, Requests assistant, Request status and Votes (D495, as the lists' Entry points say), with the `nav.*` keys of K10. Keep T1.09's entries and routes. If T1.09 already set other route paths for this app, follow its pattern and use the paths the Playwright tests K01 to K06 open.\n\nSpecifications:\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass, and every Playwright file of K01 to K06 passes against the images of `compose.e2e.yaml` (`pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/tell-the-customer e2e/lists`).",
    "wave": 6
  },
  {
    "id": "K27",
    "title": "READMEs of frontend/devops and frontend",
    "agent": "doc-writer",
    "depends_on": [
      "K26"
    ],
    "files": [
      "frontend/devops/README.md",
      "frontend/devops/.graphify/graph.svg",
      "frontend/devops/.graphify/GRAPH_REPORT.md",
      "frontend/README.md",
      "frontend/.graphify/graph.svg",
      "frontend/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `frontend/devops/README.md` with the `readme` skill (`.claude/skills/readme/`) and its template (TKT-29). Keep its shape: header, status callout, table of contents, Overview, Business logic, How it works, Code graph and Structure.\n\n- **Overview** adds the five customer screens and the two lists of FL-F25-05.\n- **Business logic** adds statuses in plain words (BR-F25-09), the public declined list with no company or person name and its votes, one per company, studied again past the threshold (BR-F25-17), and custom needs offered to the feature factory (BR-F25-10).\n- **How it works** adds the path from view to store to API client to the devops v1 API, each step linked to its file, with a Mermaid diagram.\n- **Structure** adds the new folders: `src/requests`, `src/api`, `src/stores`, `src/views/tell-the-customer`, `src/views/lists`, `src/components/requests`, `e2e/tell-the-customer` and `e2e/lists`.\n- **Testing** names the Playwright and Vitest files.\n\nRedraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops`. Then update `frontend/README.md`, the folder above, so that its tree and prose mention the customer screens of `frontend/devops`, and redraw its graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend`.\n\nInvent nothing (TKT-8). The priced offer comes with F19 in P11, and the API behind the screens is T1.26's. Write plain British English, with no em dash.\n\nSpecifications:\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- Repository layout: docs/technical/architecture/repository-layout.md\n- DevOps: docs/technical/operations/devops.md\n- D438: docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder frontend` print nothing.",
    "wave": 7
  }
]
```

</details>
