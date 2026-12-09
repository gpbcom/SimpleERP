# T1.35: Customer request screens, plan

**Plan:** 🟢 Approved

**Push:** 🟢 Approved

<!-- ticket:specs -->
## 📚 Specifications

The specification and design pages of [TICKET.md](TICKET.md), copied by `python3 .claude/scripts/tickets/ticket_refs.py sync`.

- [FL-F25-05](../../specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md)
- [repository layout](../../technical/architecture/repository-layout.md)
- [BR-F3-34](../../specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md)
- [UC-F25-14](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md)
- [UC-F25-15](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md)
- [UC-F25-16](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md)
- [BR-F25-10](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md)
- [S-F25-L14](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md)
- [E-F25-14](../../specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md)
- [S-F25-L09](../../specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md)
- [E-F25-09](../../specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md)
- [UC-F25-20](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md)
- [📝 UC-F25-24 Vote on declined requests](../../specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md)
- [📏 BR-F25-09 The customer is told in plain words](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md)
- [📏 BR-F25-17 Declined requests stay public as votes](../../specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md)
- [D120](../../specs/06-decisions/ux/d120-png-mockups.md)
- [D408](../../specs/06-decisions/technical/d408-performance-and-profiles.md)
- [🏗️ DevOps](../../technical/operations/devops.md)
- [🖥️ S-F25-14 My requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md)
- [🖥️ S-F25-15 Shipped](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md)
- [🖥️ S-F25-16 Custom offer](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md)
- [🖥️ S-F25-20 Requests assistant](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md)
- [🖥️ S-F25-24 Public requests](../../specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md)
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

**Plan change of 2026-12-09 (TKT-19):** The approved graph stays as it is for K01, K05, K06 and K07. The missing back-end paths are added by ten new tasks in `backend/devops` and `backend/models`, built like T1.26's request-status and vote endpoints. Four test-writers run in wave 1, next to the re-pinned K02, K03, K04 and K08, so 8 agents run at once. They test the erp_models models (K28), the storage layer (K29), the service layer (K30), and the api layer with the tool catalogue (K31). Three implementer layers follow, one wave each: models (K32, K33), storage (K34) and service (K35, with conf/app.yaml). The api task (K36) carries `assistant-tools.yaml`, `run_problem.py` and `openapi-before.json`, and a doc-writer (K37) closes the back end. The new paths, all on the request-status entity's existing classes (no new entity folder):
- comments: GET and POST /v1/request-statuses/{request_id}/comments (UC-F25-14);
- rating: PUT /v1/request-statuses/{request_id}/rating (UC-F25-15);
- the feature-factory offer: GET /v1/request-statuses/{request_id}/factory-offer and its choice, POST .../factory-offer/choice (UC-F25-16);
- the company's own votes: GET /v1/request-votes, with views, filters, facets and new_this_month (S-F25-L14);
- view, state and status filters and facets on GET /v1/request-statuses (S-F25-L09).
These answer exactly the contracts the integrated K01 and K06 already stub. The test catalogue rule (every operation is one tool) makes each new route an MCP tool and A2A skill too. The Requests assistant needs no new free-text path, because the assistant that understands questions (F3) is P3 and the roadmap says it uses T1.27's tools once it exists. In P1, S-F25-20 calls T1.27's existing A2A agent at POST /a2a/ with structured skills (status, list, vote, withdraw, comment), with the confirmation T1.27 already asks for writes. T1.27's a2a_agent.py is not edited. Accepting the offer in P1 only records the owner's choice: the roadmap says P1 records the offer and links it once F19 exists (P11). Declining also records it: T1.26's offer already declined the request, which BR-F25-17 keeps public as a vote. No price is shown, because F19's priced offer is P11. The front-end tasks K08 to K27 are re-pinned to these real paths, and to the D580 layout the app already uses: `src/api/<entity>/`, `src/stores/<entity>/`, the catalogues `src/locales/<entity>/<name>.<lang>.json`, and the routes the integrated Playwright tests open. Consequence under TKT-16: the back-end tasks share files that the open tickets T1.29, T1.30 and T1.31 also list (openapi-before.json, conf/app.yaml, run_problem.py, backend/devops/README.md and backend/models/README.md with their graphs). So T1.35 and those tickets run one after the other, and whichever runs second must regenerate openapi-before.json. A side note: T1.29 to T1.31 add routes without adding them to `assistant-tools.yaml`, which `test_tool_runner_catalog.py` (T1.27) will refuse. Their plans need that file too.

**Plan change of 2026-12-09 (D585 and TKT-19, second):** K36 now converts `api/v1/request/status.py` and `api/v1/request/vote.py` into standard FastAPI endpoints (module-level `APIRouter`, decorated `async def` endpoints, `Depends` providers in `api/dependencies.py`), as D585 and the owner chose, with the HTTP contract unchanged; T1.48 converts the other routers. K38 is added: it gives `test_reads.py`, which blocked K35, its `state` key.

**Plan change of 2026-12-09 (TKT-19, third):** K39 is added: it gives `tests/api/test_app.py` its count of 49 routes and `test_assistant_mcp_server_tools_list.py` the three new read tools, which blocked K36.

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
- K09's interface is plainStatus(status, detail), as the integrated test frontend/devops/tests/requests/plainStatus.spec.ts calls it, not plainStatus(status, reason?, release?).
- Risk the verifier checks: the integrated frontend/devops/e2e/lists/votes.e2e.ts follows Open to /approvals, whose route has meta.roles ['maintainer'], and the test stubs no GET /v1/me. requireRole may redirect to /?notAllowed=1. K26 leaves /approvals unchanged.
- The role tuples (READERS, OFFERERS, RECORDERS, VOTERS, RATERS, CHOOSERS) are written inline in each decorator, from RoleGuard's existing ClassVars. `api/role_guard.py` is not changed: no T1.35 task owns it, and adding route-specific roles there would put each router's knowledge into the shared guard. A later ticket that converts the five other routers may give them a common home.
- Bodies are taken as `Dict[str, JsonValue]` and validated in the endpoint with `model_validate`, as `devops_agent.record_run` does. RunProblemHandler already answers `ValidationError` and the model `SEInvalid*` exceptions with a 422 problem, so the behaviour K31's tests expect is kept. A typed model parameter is not used: a model's SE exception raised inside FastAPI's own body validation is not a path the current handlers are known to cover.
- The vote body check of the old `_casting_of` (exactly the key `request_id`, an int that is not a bool, else `SEVoteCastingInvalidRequest` with an ERROR log) is kept inline in `cast`. That keeps today's answers to bad bodies, since AGENT.md allows no helper function in a router module.
- The operationIds are kept: each function has the old method's name. The status read is `get_status`, declared with `name="status"`, because a module-level `status` would hide `fastapi.status`. For the same reason the `status` query filter is the parameter `status_filter`, aliased to `status`.
- The route order is kept, with the fixed paths (`/github-events`, `/notices`, `/public`) before `/{request_id}`, so that they are never read as a request number. The summaries are kept word for word, because `test_tool_runner_schema.py` pins 'Give the status of one request of the company.' as the tool description.
- The OpenAPI descriptions of the eight existing operations change, because their docstrings gain the `\f` line. `openapi-before.json` is regenerated, so `test_openapi.py` passes, and the tool descriptions come from the summaries, which do not change.
- Within T1.35, only K36 owns `api/app.py` and `api/dependencies.py`: K35 owns the service files and `conf/app.yaml`, and no other task names them. The open tickets T1.29, T1.30 and T1.31 also list `api/app.py` (and T1.30 `api/dependencies.py`), with `openapi-before.json` and `run_problem.py`. Under the start rule (TKT-16), they run one after the other with T1.35, and whichever runs second regenerates the snapshot.
- `api/v1/resource.py` and the five other ResourceRouters (budget, copy, cost, quality, vulnerability_case) are left as they are, as the owner chose. A later ticket converts them, or moves the ones that cannot be converted to `api/v1/routers/`.
- K38: The second TKT-19 stop of 2026-12-09 (K35 blocked by test_reads.py, which no task owned) is closed by K38, a test-writer task that only adds `state` to the two expected rows; the rows' other keys are unchanged.
- K39: The third TKT-19 stop of 2026-12-09 (K36 blocked by test_app.py and test_assistant_mcp_server_tools_list.py, which no task owned) is closed by K39, a test-writer task that only changes the route count to 49 and adds the three new read tools; nothing else in those files changes.

<!-- plan:graph -->

> [!NOTE]
> Generated from the json block at the end of this page by `python3 .claude/scripts/tickets/plan.py render`.
> To change a task, edit the json block, then render again: never edit this view by hand.

## Waves

| Wave | Tasks | Agents running at once |
| --- | --- | --- |
| 1 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07), [K08](#k08), [K28](#k28), [K29](#k29), [K30](#k30), [K31](#k31), [K38](#k38), [K39](#k39) | 8 of 14 |
| 2 | [K09](#k09), [K10](#k10), [K32](#k32), [K33](#k33) | 4 of 4 |
| 3 | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K34](#k34) | 5 of 5 |
| 4 | [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18), [K35](#k35) | 5 of 5 |
| 5 | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25), [K36](#k36) | 8 of 8 |
| 6 | [K26](#k26), [K37](#k37) | 2 of 2 |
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
| 1 | [K28](#k28) Tests of the erp_models models of comments, ratings, the offer choice, the factory offer and the company votes | 🧪 test-writer | none | [K32](#k32), [K33](#k33) |
| 1 | [K29](#k29) Tests of the storage of comments, ratings, offer choices and the company's vote lines | 🧪 test-writer | none | [K34](#k34) |
| 1 | [K30](#k30) Tests of the service rules of comments, ratings, the offer choice and the request and vote lists | 🧪 test-writer | none | [K35](#k35) |
| 1 | [K31](#k31) Tests of the new request-status and vote endpoints and of their assistant tools | 🧪 test-writer | none | [K36](#k36) |
| 1 | [K38](#k38) Test of the customer's request list with the state of each row | 🧪 test-writer | none | [K35](#k35) |
| 1 | [K39](#k39) Tests of the route count and the read tools of the assistant | 🧪 test-writer | none | [K36](#k36) |
| 2 | [K09](#k09) Request types, plain-words status, public row and status badge | 🖥️ frontend-implementer | [K07](#k07) | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K19](#k19), [K20](#k20), [K22](#k22), [K23](#k23), [K24](#k24) |
| 2 | [K10](#k10) English and French texts of the customer screens and lists | 🖥️ frontend-implementer | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |
| 2 | [K32](#k32) erp_models: comment, rating, the request-status query and the status configuration | 🐍 implementer | [K28](#k28) | [K34](#k34) |
| 2 | [K33](#k33) erp_models: offer choice, factory offer, company vote query and page, the Open: Counted view | 🐍 implementer | [K28](#k28) | [K34](#k34) |
| 3 | [K11](#k11) Request status API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K15](#k15) |
| 3 | [K12](#k12) Request vote API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K16](#k16) |
| 3 | [K13](#k13) Factory offer API client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K17](#k17) |
| 3 | [K14](#k14) Requests assistant A2A client | 🖥️ frontend-implementer | [K08](#k08), [K09](#k09) | [K18](#k18) |
| 3 | [K34](#k34) Storage of comments, ratings and offer choices, and the company's vote lines | 🐍 implementer | [K29](#k29), [K32](#k32), [K33](#k33) | [K35](#k35) |
| 4 | [K15](#k15) Request status store | 🖥️ frontend-implementer | [K08](#k08), [K11](#k11) | [K19](#k19), [K20](#k20), [K24](#k24) |
| 4 | [K16](#k16) Request vote store | 🖥️ frontend-implementer | [K08](#k08), [K12](#k12) | [K19](#k19), [K23](#k23), [K25](#k25) |
| 4 | [K17](#k17) Factory offer store | 🖥️ frontend-implementer | [K08](#k08), [K13](#k13) | [K21](#k21) |
| 4 | [K18](#k18) Requests assistant store | 🖥️ frontend-implementer | [K08](#k08), [K14](#k14) | [K22](#k22) |
| 4 | [K35](#k35) Service rules of comments, ratings, the offer choice and the request and vote lists | 🐍 implementer | [K30](#k30), [K34](#k34), [K38](#k38) | [K36](#k36) |
| 5 | [K19](#k19) S-F25-14 My requests view | 🖥️ frontend-implementer | [K01](#k01), [K09](#k09), [K10](#k10), [K15](#k15), [K16](#k16) | [K26](#k26) |
| 5 | [K20](#k20) S-F25-15 Shipped view | 🖥️ frontend-implementer | [K02](#k02), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |
| 5 | [K21](#k21) S-F25-16 Custom offer view | 🖥️ frontend-implementer | [K03](#k03), [K10](#k10), [K17](#k17) | [K26](#k26) |
| 5 | [K22](#k22) S-F25-20 Requests assistant view | 🖥️ frontend-implementer | [K04](#k04), [K09](#k09), [K10](#k10), [K18](#k18) | [K26](#k26) |
| 5 | [K23](#k23) S-F25-24 Public requests view | 🖥️ frontend-implementer | [K05](#k05), [K09](#k09), [K10](#k10), [K16](#k16) | [K26](#k26) |
| 5 | [K24](#k24) S-F25-L09 Request status list view | 🖥️ frontend-implementer | [K06](#k06), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |
| 5 | [K25](#k25) S-F25-L14 Votes list view | 🖥️ frontend-implementer | [K06](#k06), [K10](#k10), [K16](#k16) | [K26](#k26) |
| 5 | [K36](#k36) Request status and vote endpoints as standard FastAPI routers, with the new routes and their assistant tools | 🐍 implementer | [K31](#k31), [K35](#k35), [K39](#k39) | [K37](#k37) |
| 6 | [K26](#k26) Routes and menu entries of the customer screens | 🖥️ frontend-implementer | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27) |
| 6 | [K37](#k37) READMEs of backend/devops and backend/models | 📝 doc-writer | [K36](#k36) | none |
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
    K28["K28 · 🧪 test-writer<br/>Tests of the erp_models models of comments, ratings, the offer choice, the factory offer and the company votes"]:::test_writer
    K29["K29 · 🧪 test-writer<br/>Tests of the storage of comments, ratings, offer choices and the company's vote lines"]:::test_writer
    K30["K30 · 🧪 test-writer<br/>Tests of the service rules of comments, ratings, the offer choice and the request and vote lists"]:::test_writer
    K31["K31 · 🧪 test-writer<br/>Tests of the new request-status and vote endpoints and of their assistant tools"]:::test_writer
    K38["K38 · 🧪 test-writer<br/>Test of the customer's request list with the state of each row"]:::test_writer
    K39["K39 · 🧪 test-writer<br/>Tests of the route count and the read tools of the assistant"]:::test_writer
  end
  subgraph W2["Wave 2"]
    direction TB
    K09["K09 · 🖥️ frontend-implementer<br/>Request types, plain-words status, public row and status badge"]:::frontend_implementer
    K10["K10 · 🖥️ frontend-implementer<br/>English and French texts of the customer screens and lists"]:::frontend_implementer
    K32["K32 · 🐍 implementer<br/>erp_models: comment, rating, the request-status query and the status configuration"]:::implementer
    K33["K33 · 🐍 implementer<br/>erp_models: offer choice, factory offer, company vote query and page, the Open: Counted view"]:::implementer
  end
  subgraph W3["Wave 3"]
    direction TB
    K11["K11 · 🖥️ frontend-implementer<br/>Request status API client"]:::frontend_implementer
    K12["K12 · 🖥️ frontend-implementer<br/>Request vote API client"]:::frontend_implementer
    K13["K13 · 🖥️ frontend-implementer<br/>Factory offer API client"]:::frontend_implementer
    K14["K14 · 🖥️ frontend-implementer<br/>Requests assistant A2A client"]:::frontend_implementer
    K34["K34 · 🐍 implementer<br/>Storage of comments, ratings and offer choices, and the company's vote lines"]:::implementer
  end
  subgraph W4["Wave 4"]
    direction TB
    K15["K15 · 🖥️ frontend-implementer<br/>Request status store"]:::frontend_implementer
    K16["K16 · 🖥️ frontend-implementer<br/>Request vote store"]:::frontend_implementer
    K17["K17 · 🖥️ frontend-implementer<br/>Factory offer store"]:::frontend_implementer
    K18["K18 · 🖥️ frontend-implementer<br/>Requests assistant store"]:::frontend_implementer
    K35["K35 · 🐍 implementer<br/>Service rules of comments, ratings, the offer choice and the request and vote lists"]:::implementer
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
    K36["K36 · 🐍 implementer<br/>Request status and vote endpoints as standard FastAPI routers, with the new routes and their assistant tools"]:::implementer
  end
  subgraph W6["Wave 6"]
    direction TB
    K26["K26 · 🖥️ frontend-implementer<br/>Routes and menu entries of the customer screens"]:::frontend_implementer
    K37["K37 · 📝 doc-writer<br/>READMEs of backend/devops and backend/models"]:::doc_writer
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
  K28 --> K32
  K28 --> K33
  K08 --> K11
  K09 --> K11
  K08 --> K12
  K09 --> K12
  K08 --> K13
  K09 --> K13
  K08 --> K14
  K09 --> K14
  K29 --> K34
  K32 --> K34
  K33 --> K34
  K08 --> K15
  K11 --> K15
  K08 --> K16
  K12 --> K16
  K08 --> K17
  K13 --> K17
  K08 --> K18
  K14 --> K18
  K30 --> K35
  K34 --> K35
  K38 --> K35
  K01 --> K19
  K09 --> K19
  K10 --> K19
  K15 --> K19
  K16 --> K19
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
  K31 --> K36
  K35 --> K36
  K39 --> K36
  K19 --> K26
  K20 --> K26
  K21 --> K26
  K22 --> K26
  K23 --> K26
  K24 --> K26
  K25 --> K26
  K36 --> K37
  K26 --> K27
  classDef doc_writer fill:#e5e7eb,stroke:#4b5563,color:#111827
  classDef frontend_implementer fill:#e0f2f1,stroke:#0f766e,color:#053b36
  classDef implementer fill:#dbeafe,stroke:#1d4ed8,color:#0b1f4d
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

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:
- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};
- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.
Hooks:
- h1 t('myRequests.title'), shown at once.
- One element per request with data-reference=&lt;reference>, holding:
  - the status label as its own element, exact text t('myRequests.status.&lt;status>');
  - exact t('myRequests.active') when request is null;
  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;
  - button t('myRequests.vote') when declined;
  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.
- After a send that succeeds, the row shows the text that was sent: the answer body is not read.
- Button t('myRequests.refresh') reloads the list.
- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).
- Always shows the text t('myRequests.readOnly').
- Empty: t('myRequests.empty.title').
- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.
- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.
- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.
- No other company or person name is rendered, and the page passes axe.

### <a id="k02"></a>K02: Playwright tests of S-F25-15 Shipped

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K20](#k20) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/shipped.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of S-F25-15 Shipped in `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`, one test per state. They run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21).

Set up the file as the integrated K01 file `e2e/tell-the-customer/my-requests.e2e.ts` does:
- import `test` and `expect` from `../fixtures/test`;
- read the texts with `textOf` of `../fixtures/texts` (catalogues `src/locales/<entity>/<name>.<lang>.json`) under `shipped.*`;
- stub the roles as `e2e/tell-the-customer/public-requests.e2e.ts` does (GET /v1/me {roles}).

The screen's route is `/shipped/:request`. Stub these devops v1 paths with `page.route`:
- **Notices:** `GET /v1/request-statuses/notices` answers a ListPage `{items, next_cursor, total, facets}` of notices. Each notice is `{request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at}` (T1.26).
  - The screen shows the newest notice of kind `shipped` for `:request`, with its release, its text and the AI disclosure.
  - A reporter's notice has `reporter` set, and a voter's has `reporter` null (UC-F25-15 2a).
- **Rating (UC-F25-15 step 4, AC3):** `PUT /v1/request-statuses/{request}/rating` with body `{"rating": n}`, n from 1 to 5. It answers 200 `{request, company, rating, rated_at}`, or a 404 problem.
  - The Rate action shows only on a reporter's notice to the owner role.
  - A voter or an administrator sees no Rate action.

States:
- **Normal:** the shipped notice with its release, for the reporter and for a voter.
- **Rating:** the owner rates 1 to 5, the PUT is sent with that body, and the rating shows as saved.
- **Entity states:** E-F25-09 Planned, Received and Shipped for U13, the status badge read from the notice's `status`.
- **Empty:** never empty, since the screen opens from a shipped request.
- **Loading:** placeholder rows, then the data within 1 second (D408).
- **Error:** the D122 pattern on a problem answer.
- **Read-only:** always read-only, apart from the rating.
- **Offline:** phone viewport and `context.setOffline(true)`. Notices already received stay readable, a banner shows, and the rating is disabled with nothing queued.

Specifications:
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-{empty,loading,read-only}-desktop.html, s-f25-15-shipped-offline-phone.html, states/u13-owner/s-f25-15-shipped-e-f25-09-*.html
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:
- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};
- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;
- roles from useCurrentRolesStore (GET /v1/me {roles}).
Hooks:
- h1 t('shipped.title').
- The newest notice of kind 'shipped' for :request, in an element with data-notice=&lt;request>, showing:
  - its text, and t('shipped.release',{release});
  - t('shipped.aiDisclosed') when ai_disclosed;
  - the status label exact t('shipped.status.&lt;status>').
- Rating, only for the owner role on a notice whose reporter is set:
  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');
  - t('shipped.rating.saved') after a 200.
  - A voter's notice (reporter null) or an administrator shows no radiogroup.
- Read-only: the text t('shipped.readOnly').
- No shipped notice for :request: t('shipped.notFound').
- Loading: data-placeholder-row elements, then the notice within 1 s.
- Error: role=alert with the problem code and a button.
- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.

### <a id="k03"></a>K03: Playwright tests of S-F25-16 Custom offer

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/custom-offer.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of S-F25-16 Custom offer in `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`, one test per state, against the real images of `compose.e2e.yaml` (TKT-21). Set up the file as K01's `e2e/tell-the-customer/my-requests.e2e.ts`: `../fixtures/test`, `textOf` under `customOffer.*`, and the roles stubbed as `public-requests.e2e.ts` does (GET /v1/me {roles}).

The screen's route is `/custom-offer/:request`. Stub these devops v1 paths with `page.route`:
- **Offer:** `GET /v1/request-statuses/{request}/factory-offer` (owner, administrator) answers 200 `{request, text, offered_at, factory_link, choice, chosen_at}`, `choice` null before a choice, or a 404 problem.
- **Choice:** `POST /v1/request-statuses/{request}/factory-offer/choice` (owner) with body `{"choice": "accepted" | "declined"}`. It answers 201 with the offer carrying the choice, or a 409 problem when already chosen.
- **Making the offer (U47):** `POST /v1/request-statuses/{request}/factory-offer` (maintainer) answers 201 with the list of notices written, or a 409 problem when several companies need the request (BR-F25-10).

States:
- **Normal, U13:** the offer text with the AI disclosure. No price shows: F19's priced offer comes in P11, and a line says the feature factory gives its price when it exists.
- **Accepted (UC-F25-16 3a, AC2):** the owner accepts. The POST is sent with `accepted`, and the screen says the choice is recorded for the feature factory (F19).
- **Declined (3e, AC3):** the owner declines. The POST is sent with `declined`, and the screen says the request stays public as a vote, with a link to `/public-requests` (UC-F25-24, BR-F25-17).
- **Second choice:** refused, shown with the D122 pattern (409).
- **Entity states:** E-F25-01 Active for U13 and U47.
- **U47:** the maintainer sees the Offer the feature factory action, which sends the POST factory-offer, and sees no Accept or Decline.
- **Read-only:** an administrator reads the offer with no Accept or Decline. Only the owner chooses.
- **Empty:** never empty.
- **Loading:** placeholders, then the data within 1 second (D408).
- **Error:** the D122 pattern.
- **Offline:** phone. A banner shows, every action is disabled and nothing is queued.

Specifications:
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-{empty,loading,read-only}-desktop.html, s-f25-16-custom-offer-offline-phone.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-custom-offer-e-f25-01-*.html
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:
- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;
- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;
- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.
Roles come from useCurrentRolesStore (GET /v1/me {roles}).
Hooks:
- h1 t('customOffer.title').
- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').
- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').
  - After accepted: t('customOffer.accepted').
  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.
- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.
- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.
- A 404 on the read: t('customOffer.none').
- Loading: data-placeholder-row elements.
- Error, a 409 included: role=alert with the problem code and a button.
- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.

### <a id="k04"></a>K04: Playwright tests of S-F25-20 Requests assistant

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K10](#k10), [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/requests-assistant.e2e.ts` lists one test per state above.

**Brief:**

Write the Playwright tests of S-F25-20 Requests assistant in `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`, one test per state, against the real images of `compose.e2e.yaml` (TKT-21). Set up the file as K01's file: `../fixtures/test`, `textOf` under `requestsAssistant.*`, and the roles stubbed as `public-requests.e2e.ts` does.

The screen's route is `/requests-assistant`. In P1 the screen talks to T1.27's A2A agent: there is no free-text path, since the AI assistant that understands questions (F3) is P3. The user picks one of the example questions, each one skill, and gives a request number when the skill needs one.

The skills and their arguments:
- `request-status-list` and `request-vote-list`, no argument;
- `request-status-get`, `request-comment-list` and `request-vote-withdraw`, `{request_id}`;
- `request-comment-add`, `{request_id, body: {text}}`;
- `request-vote-cast`, `{body: {request_id}}`.

Stub `POST /a2a/` with `page.route`:
- **Request:** JSON-RPC 2.0 `{jsonrpc: "2.0", id, method: "message/send", params: {message: {kind: "message", role: "user", messageId, contextId?, parts: [{kind: "data", data: {skill, arguments, confirmed}}]}}}`, with the role and company headers the app sends.
- **Answer:** `{jsonrpc: "2.0", id, result: {kind: "task", id, contextId, status: {state, message: {parts: [{kind: "text", text}]}}, artifacts: [{parts: [{kind: "data", data: {tool, status, message, http_status, content}}]}]}}`.
  - `state` is `completed`, `input-required` (a write waiting for confirmation), `rejected` (refused, or another company's request) or `failed`.
- Assert each sent body's skill, arguments and `confirmed`.

States:
- **Normal:** asking the status of a request of my company tells it in plain words from the answer's `content` (BR-F25-09).
- **Refused (UC-F25-20 2e, AC2):** another company's request answers `rejected`, shown with the D122 pattern.
- **Vote (3a, AC3):**
  - `request-vote-cast` first answers `input-required`;
  - the user confirms, and the same call is resent with `confirmed: true`;
  - the `completed` answer shows the vote counted.
- **Comment:** `request-comment-add`, confirmed in the same way, shows the comment added.
- **Entity states:** E-F25-09 Planned, Received and Shipped, E-F25-14 Counted and Withdrawn, and E-F25-01 Active, for U13 and U07.
- **Empty:** the example questions.
- **Loading:** placeholders, then the answer within 1 second (D408).
- **Error:** a `failed` answer or a JSON-RPC error shows the D122 pattern, with the typed question kept.
- **Read-only:** own company only.
- **Offline:** phone. The assistant says it is offline and the question is queued. Once the network is back, the queued call is sent and answered with a notification (D182).

Specifications:
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-{empty,loading,read-only}-desktop.html, s-f25-20-requests-assistant-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-20-requests-assistant-e-f25-*.html
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:
- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};
- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.
Hooks:
- h1 t('requestsAssistant.title').
- Empty: one button per example, named t('requestsAssistant.examples.&lt;key>'):
  - statusOne: request-status-get;
  - statusAll: request-status-list;
  - votes: request-vote-list;
  - vote: request-vote-cast;
  - withdraw: request-vote-withdraw;
  - comment: request-comment-add.
- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').
- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.
- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.
- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.
- Loading: data-placeholder-row.
- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).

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

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:
- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};
- POST /v1/request-votes {request_id}: 201, or a 409 problem;
- DELETE /v1/request-votes/{request}: 204.
- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.
- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.
Roles come from useCurrentRolesStore (GET /v1/me).
Hooks:
- h1 t('publicRequests.title').
- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').
- One row per request: its title, the status exact t('publicRequests.status.&lt;status>'), the reason and the count.
- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.
- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.
- Employee: role=status t('publicRequests.readOnly'), and no buttons.
- Empty: t('publicRequests.empty'), and no data row.
- Error: role=alert with the problem title, detail and code, and a button.
- Offline: role=status t('connection.lost'), the list kept, voting disabled.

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

Interface (the tests and the code meet on it): S-F25-L09: frontend/devops/src/views/lists/RequestStatusListView.vue, default export. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, ErrorMessage) the way views/shared/AggregatedList.vue does, without AggregatedList itself. Data: GET /v1/request-statuses?limit=50[&cursor&view&state&status] answers {items:[{reference, request, state, status}], next_cursor, total, facets:{state, status}}. Hooks:
- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');
- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '&lt;t(requestStatus.status.&lt;v>)> &lt;count>';
- both regions and the table are aria-busy='true' while loading;
- columnheaders t('requestStatus.column.request'|'status');
- each row has a checkbox, the exact t('requestStatus.status.&lt;status>'), and a link named from t('lists.open') to /my-requests;
- empty: t('requestStatus.empty').

S-F25-L14: src/views/lists/VotesListView.vue. Route /votes, name 'votes'. Data: GET /v1/request-votes?limit=50[&cursor&view&state&request&company] answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked. Hooks:
- the KPI strip also shows new_this_month and t('votes.kpi.newThisMonth');
- groups t('votes.facet.*'), and the state label t('votes.state.&lt;v>');
- columnheaders t('votes.column.request'|'state'|'company'|'date');
- Open goes to /approvals;
- the view t('votes.view.openCounted') sends open-counted;
- empty: t('votes.empty').

Both lists:
- role=status t('lists.resultCount',{shown,total});
- a chip t('lists.removeFilter',{filter}), and t('lists.noResult') with t('lists.clearFilters');
- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');
- role=alert with t('lists.retry');
- a 'View: &lt;label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');
- the first request has no cursor;
- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape.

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

Interface (the tests and the code meet on it): frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record&lt;string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record&lt;string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).

### <a id="k08"></a>K08: Vitest tests of the tell-the-customer API clients and stores

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K11](#k11), [K12](#k12), [K13](#k13), [K14](#k14), [K15](#k15), [K16](#k16), [K17](#k17), [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/tests/api/shared/standInRequests.ts`
- `frontend/devops/tests/api/requestStatus/requestStatusClient.test.ts`
- `frontend/devops/tests/api/requestVote/requestVoteClient.test.ts`
- `frontend/devops/tests/api/factoryOffer/factoryOfferClient.test.ts`
- `frontend/devops/tests/api/requestsAssistant/requestsAssistantClient.test.ts`
- `frontend/devops/tests/stores/requestStatus/requestStatus.spec.ts`
- `frontend/devops/tests/stores/requestVote/requestVote.spec.ts`
- `frontend/devops/tests/stores/factoryOffer/factoryOffer.spec.ts`
- `frontend/devops/tests/stores/requestsAssistant/requestsAssistant.spec.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint` passes on the nine files, and `pnpm --filter ./frontend/devops exec vitest run tests/api/requestStatus tests/api/requestVote tests/api/factoryOffer tests/api/requestsAssistant tests/stores/requestStatus tests/stores/requestVote tests/stores/factoryOffer tests/stores/requestsAssistant` fails only on the client and store modules of the interface that do not exist yet.

**Brief:**

Write the Vitest tests of the data access of the five screens and two lists, before the code (TKT-4). Pin the modules of the interface.

Use no mocks. Write `tests/api/shared/standInRequests.ts`, a real local HTTP server on the pattern of `tests/api/shared/standInDevops.ts`. It answers the devops paths of the interface (T1.26, the paths T1.35 adds, and T1.27's `POST /a2a/`) and returns a D122 problem on demand.

API clients (built in K11 to K14):
- **requestStatus:** the statuses list (first page of 50, with `view`, `state` and `status`), one status, the notices, the comments listed and added, and the rating sent. Snake-case wire fields are mapped to camelCase.
- **requestVote:**
  - the public list goes through `toPublicRequest`, so no company or person is kept;
  - vote, withdraw, and a second vote refused with the 409 problem error;
  - the company's votes with views, filters, facets and `newThisMonth`.
- **factoryOffer:** the offer read, the choice sent, the 409 of a second choice, and the maintainer's offer.
- **requestsAssistant:**
  - the JSON-RPC body built from the call;
  - the answer's state, text and outcome read back;
  - `rejected` for another company's request, and a JSON-RPC error rejecting.
- **Retries:** every client retries once on a network failure or a 5xx, never on a 4xx.

Pinia stores (built in K15 to K18):
- **requestStatus:**
  - the phases loading, loaded, empty and error, and the last page kept on error and offline;
  - a comment added on success, with the draft kept on error;
  - the rating saved, and writes refused offline.
- **requestVote:** the vote count updated, a refused second vote kept as the error, no company or person in the public rows, and the votes page with `newThisMonth`.
- **factoryOffer:** the choice recorded once, and every action refused offline.
- **requestsAssistant:**
  - a write waits for confirmation, then is resent with `confirmed: true`;
  - a question asked offline is queued, then sent by `flush` once online;
  - the typed draft is kept on error.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k28"></a>K28: Tests of the erp_models models of comments, ratings, the offer choice, the factory offer and the company votes

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K32](#k32), [K33](#k33) |

**Files** (only this task may change them in its wave):

- `backend/models/tests/records/request/comment/test_comment.py`
- `backend/models/tests/records/request/rating/test_rating.py`
- `backend/models/tests/records/request/offer_choice/test_offer_choice.py`
- `backend/models/tests/records/request/offer_choice/test_enums.py`
- `backend/models/tests/schema/requests/request/comment_posting/test_comment_posting.py`
- `backend/models/tests/schema/requests/request/rating_giving/test_rating_giving.py`
- `backend/models/tests/schema/requests/request/offer_choosing/test_offer_choosing.py`
- `backend/models/tests/schema/requests/request/status_query/test_status_query.py`
- `backend/models/tests/schema/requests/request/vote_query/test_vote_query.py`
- `backend/models/tests/schema/responses/request/factory_offer/test_factory_offer.py`
- `backend/models/tests/schema/responses/request/vote_page/test_vote_page.py`
- `backend/models/tests/schema/requests/github/read/test_enums.py`
- `backend/models/tests/configuration/request/status_config/test_status_config.py`

**Done when:** `uv run --all-packages pytest --collect-only -q` on the thirteen files fails only on imports of the models of the interface not written yet; `uv run ruff check backend/models/tests` passes on them.

**Brief:**

Write the pytest tests of the erp_models models that the new devops paths of T1.35 need, before the code (TKT-4). Follow `AGENT.md`, Tests: each new model gets one `Test<Model>` class with the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys` and `test_round_trip`. Each `enums.py` gets a `test_enums.py` with one `TestEnums` class. Use `pytest.raises` on the precise exception of the interface, `pytest.mark.parametrize` for the cases of one behaviour, no mocks and no docstrings. Write the new files and extend the three existing ones: `test_status_query.py` (the new `view`, `state` and `status` fields and `filters`), `read/test_enums.py` (`ReadView.OPEN_COUNTED`) and `test_status_config.py` (the three new paths, their defaults and their distinctness). Model each new class on the existing tests of `RequestVote` (`backend/models/tests/records/request/vote/test_vote.py`) and `RequestFilter` (`backend/models/tests/schema/requests/request/filter/test_filter.py`).

What the models hold:
- a customer's comment on its request (UC-F25-14 step 4, AC3);
- its rating of a shipped feature, 1 to 5 (UC-F25-15 step 4, AC3);
- its choice on the feature-factory offer, accepted or declined (UC-F25-16 step 3);
- the offer as the owner reads it, with no price: F19's priced offer is P11;
- the query and the page of the company's own votes (S-F25-L14, E-F25-14).

The bounds 2000 characters and 1 to 5 are assumptions of this plan (TKT-8). Test them through the `ClassVar`s, never through literals.

Done means the files load (`uv run --all-packages pytest --collect-only -q <files>`). The only expected failure is the import of the models not written yet, which you report.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md

Interface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:
- `extra="forbid"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);
- a `Field(description=...)` per field, and one `@field_validator(mode="before")` per field raising its own exception;
- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;
- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.

K32 (comment, rating, status query, status config):
1. `records/request/comment/comment.py`: `class RequestComment`.
   - `TEXT_MAX: ClassVar[int] = 2000`.
   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.
   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.
2. `records/request/rating/rating.py`: `class RequestRating`.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.
   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.
   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.
3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.
   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).
   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.
4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.
   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.
5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.
   - Keeps `company`, `cursor` and `limit`.
   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).
   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.
   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.
6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.
   - Gains `comments_path: str = "data/request-comments.jsonl"`, `ratings_path: str = "data/request-ratings.jsonl"` and `offer_choices_path: str = "data/request-offer-choices.jsonl"`.
   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.
   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.

K33 (offer choice, factory offer, company votes):
7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = "accepted"`, `DECLINED = "declined"`.
8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.
   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.
   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.
9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.
   - Field `choice: OfferChoice`.
   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.
10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.
    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.
    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).
    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.
    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.
11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.
    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.
    - A `@model_validator(mode="after")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.
    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.
12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).
    - Adds `new_this_month: int` (>= 0).
    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.
    - Its `items` are the rows `{"request": int, "state": "counted" | "withdrawn", "company": str, "date": "YYYY-MM-DD"}`.
13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = "open-counted"`.

### <a id="k29"></a>K29: Tests of the storage of comments, ratings, offer choices and the company's vote lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/storage/request/status/conftest.py`
- `backend/devops/tests/storage/request/status/test_customer_records.py`
- `backend/devops/tests/storage/request/vote/test_company_lines.py`

**Done when:** `uv run --all-packages pytest --collect-only -q` on the three files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/storage/request` passes.

**Brief:**

Write the pytest tests of the storage layer of `backend/devops` for the new records of T1.35, before the code (TKT-4). They are on `RequestStatusRepository` (`storage/request/status.py`), which already keeps the statuses, notices and webhooks of E-F25-09, and on `RequestVoteRepository` (`storage/request/vote.py`, E-F25-14).

Test these behaviours:
- **Comments:** a comment is appended, and only that company's comments on that request are listed, oldest first.
- **Ratings:** the last rating of a company on a request is the one read.
- **Offer choices:** the first choice line of a company on a request is the one read.
- **Defaults:** a path left `None` is the file of its `ClassVar` name beside `statuses_path`.
- **Unreadable lines:** a line that does not validate raises the new `SERequest*RecordUnreadableError` of the interface.
- **Vote lines:** `list_lines` gives the last line, counted or withdrawn, of one company on each request, and nothing of another company.

Extend `tests/storage/request/status/conftest.py` with a repository built with the three new paths in `tmp_path`, keeping its existing fixture.

Follow `AGENT.md`, Tests: one `Test<Subject>` class per file, tests named as sentences, real files under `tmp_path` and no mocks. The folder `tests/storage/request/status/` holds 4 test files: add only `test_customer_records.py` there.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md
- Design: docs/technical/architecture/service-and-repository-layers.md

Interface (the tests and the code meet on it): `backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):
- `COMMENTS_FILE: ClassVar[str] = "request-comments.jsonl"`, `RATINGS_FILE: ClassVar[str] = "request-ratings.jsonl"`, `OFFER_CHOICES_FILE: ClassVar[str] = "request-offer-choices.jsonl"`.
- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).
- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.
- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.
- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.
- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.
- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.
- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.
- Raises:
  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.
  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.

`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:
- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.

Models: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).

### <a id="k30"></a>K30: Tests of the service rules of comments, ratings, the offer choice and the request and vote lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K35](#k35) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/status/conftest.py`
- `backend/devops/tests/service/request/status/customer/conftest.py`
- `backend/devops/tests/service/request/status/customer/test_comments.py`
- `backend/devops/tests/service/request/status/customer/test_ratings.py`
- `backend/devops/tests/service/request/status/customer/test_factory_offer_choice.py`
- `backend/devops/tests/service/request/status/customer/test_list_views_and_filters.py`
- `backend/devops/tests/service/request/vote/company/test_company_list.py`
- `backend/devops/tests/service/request/vote/company/test_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q` on the seven files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/service/request` passes.

**Brief:**

Write the pytest tests of the service rules of T1.35 in `backend/devops`, before the code (TKT-4).

`RequestStatusService` (`service/request/status.py`):
- **Comment (UC-F25-14 AC3):** a comment on a request the company reported is added and listed. Another company's request is refused with `SEReadNotFoundError`, as `get_own` refuses it.
- **Rating (UC-F25-15 AC3):** a rating of a shipped request is saved, and a later one replaces it. A request that is not shipped is refused with `SERequestStatusNotShippedError`, and another company's with `SEReadNotFoundError`.
- **Offer (UC-F25-16):** the offer reads back from the company's factory-offer notice, with no price and `factory_link` None. Accepted and declined are each recorded once, and a second choice is refused with `SERequestStatusOfferChoiceMadeError`. Neither choice changes the request's status, which stays declined and so in the public list (BR-F25-17). A request without an offer is refused with `SEReadNotFoundError`.
- **Request list (S-F25-L09):** the views `all` and `recently-changed` and the filters `state` and `status`. Each row carries `state` equal to `status`, and the facets `state` and `status` count the filtered rows. An unknown view raises `SEReadInvalidViewError`.

`RequestVoteService.list_company` (`service/request/vote.py`, S-F25-L14):
- only the caller's company lines, counted and withdrawn, as rows `{request, state, company, date}`;
- the views `all`, `open-counted` and `recently-changed`, and the filters `state`, `request` and `company`, compared as text;
- the facets, and `new_this_month` from the service's clock.

Set up the tests:
- Seed through the existing helpers of `tests/service/request/status/seeding/` and `tests/service/request/vote/support/`, and through `offer_factory` for the offer.
- Give the services a fixed clock.
- Extend `tests/service/request/status/conftest.py` so that its repository gets the three new paths in `tmp_path`.

The folders `tests/service/request/status/` and `tests/service/request/vote/` already hold 5 test files each, so the new tests go in the sub-folders `customer/` and `company/` (AGENT.md, at most five files). One `Test<Subject>` class per file, tests named as sentences, no mocks.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md

Interface (the tests and the code meet on it): `backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):
- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = ("state", "status")`.
- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.
- `async def list(self, query: RequestStatusQuery) -> ListPage`:
  - the company's requests, each row a `RequestStatusItem.model_dump(mode="json")` plus `"state"` equal to `"status"`;
  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;
  - `query.filters` compared as text, and the facets counted on the filtered rows;
  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.
- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.
- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.
- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.
- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:
  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;
  - plus the company's `RequestOfferChoice` when made;
  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.
- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:
  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;
  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;
  - changes no status and writes no F19 link in P1.
- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.

`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:
- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = ("state", "request", "company")`.
- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:
  - the rows of `votes.list_lines(query.company)` as `{"request": int, "state": str, "company": str, "date": "YYYY-MM-DD"}`, the date being `voted_at`'s date in UTC;
  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;
  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);
  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.

Models from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).

### <a id="k31"></a>K31: Tests of the new request-status and vote endpoints and of their assistant tools

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/v1/request/status/conftest.py`
- `backend/devops/tests/api/v1/request/status/customer/conftest.py`
- `backend/devops/tests/api/v1/request/status/customer/test_comments.py`
- `backend/devops/tests/api/v1/request/status/customer/test_rating.py`
- `backend/devops/tests/api/v1/request/status/customer/test_factory_offer_choice.py`
- `backend/devops/tests/api/v1/request/status/customer/test_list_filters.py`
- `backend/devops/tests/api/v1/request/vote/conftest.py`
- `backend/devops/tests/api/v1/request/vote/test_company_votes.py`
- `backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py`
- `backend/devops/tests/api/v1/request/status/opener.py`

**Done when:** `uv run --all-packages pytest --collect-only -q` on the nine files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/api` passes.

**Brief:**

Write the pytest tests of the api layer of T1.35 in `backend/devops`, before the code (TKT-4). Model them on `tests/api/v1/request/status/test_reads.py`, `test_factory_offer.py` and `tests/api/v1/request/vote/test_votes.py`. Use the same application, role and company headers, and the same D122 problem bodies.

Test each route of the interface:
- **Roles:** the roles it lets in and refuses (403).
- **Answers:** its status code and body.
- **Errors:**
  - 404 for another company's request (UC-F25-20 2e: refused);
  - 409 for a rating of a request that is not shipped, and for a second offer choice;
  - 422 for a bad body, view or cursor.
- **Comment (UC-F25-14 AC3):** a comment sent is added and listed.
- **Rating (UC-F25-15 AC3):** a rating is saved.
- **Offer (UC-F25-16):** the offer reads with `choice` None and no price. `accepted` and `declined` are recorded, and declined leaves the request in `GET /v1/request-votes/public` (AC3, BR-F25-17).
- **Request list (S-F25-L09):** `GET /v1/request-statuses` with `view`, `state` and `status` returns rows carrying `state` and the facets `state` and `status`.
- **Company votes (S-F25-L14):** `GET /v1/request-votes` returns only the caller company's lines, with `new_this_month` and the views `all`, `open-counted` and `recently-changed`.

In `tests/api/tool_runner/test_tool_runner_catalog.py`, add the six new tools of the interface to `PINNED`. Keep `EXCLUDED` as it is: every new operation must be exactly one tool (BR-F3-34, T1.27).

Adjust the two conftests only as the new configuration paths need, keeping their fixtures. The folder `tests/api/v1/request/status/` already holds 4 Python files, so the new status tests go in `customer/`. One `Test<Subject>` class per file, tests named as sentences, no mocks.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Roadmap (T1.26, T1.27, F19 in P11): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md

Interface (the tests and the code meet on it): `backend/devops/src/erp_devops/api/v1/request/status.py`, `class RequestStatusRouter` (PREFIX `/v1/request-statuses`; `READERS` = owner, administrator; `OFFERERS` = maintainer, as today):
- `RATERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`, `CHOOSERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`.
- `router` serves ten routes, the five existing ones unchanged but for `GET /v1/request-statuses`:
  - `GET /v1/request-statuses` (READERS): query `cursor`, `limit` (1 to 50, default 50), `view` (`all`, `recently-changed`), `state`, `status`. Answers 200 `ListPage`: rows carrying `state`, facets `state` and `status`; 422 problem on a bad view or cursor.
  - `GET /v1/request-statuses/{request_id}/comments` (READERS): 200, a JSON list of `RequestComment`; 404 problem when the company did not report the request.
  - `POST /v1/request-statuses/{request_id}/comments` (READERS): body `CommentPosting` `{"text": str}`. Answers 201 `RequestComment`; 404; 422 problem on a bad body.
  - `PUT /v1/request-statuses/{request_id}/rating` (RATERS): body `RatingGiving` `{"rating": 1..5}`. Answers 200 `RequestRating`; 404; 409 problem when not shipped; 422.
  - `GET /v1/request-statuses/{request_id}/factory-offer` (READERS): 200 `FactoryOffer`; 404.
  - `POST /v1/request-statuses/{request_id}/factory-offer/choice` (CHOOSERS): body `OfferChoosing` `{"choice": "accepted" | "declined"}`. Answers 201 `FactoryOffer` with the choice; 404; 409 problem when already chosen; 422.
- Endpoints:
  - `async def statuses(self, company, cursor, limit, view: Optional[str], state: Optional[str], status: Optional[str]) -> ListPage`;
  - `async def list_comments(self, company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1)]) -> List[Dict[str, JsonValue]]`;
  - `async def add_comment(self, company, request_id, payload: CommentPosting) -> JSONResponse`;
  - `async def rate(self, company, request_id, payload: RatingGiving) -> RequestRating`;
  - `async def factory_offer(self, company, request_id) -> FactoryOffer`;
  - `async def choose_factory_offer(self, company, request_id, payload: OfferChoosing) -> JSONResponse`.

`backend/devops/src/erp_devops/api/v1/request/vote.py`, `class RequestVoteRouter`:
- `GET /v1/request-votes` (VOTERS): query `cursor`, `limit`, `view` (`all`, `open-counted`, `recently-changed`), `state`, `request`, `company`. Answers 200 `RequestVotePage`, the caller company's lines only.
- `async def company_votes(self, company: Annotated[str, Depends(get_company)], cursor, limit, view: Optional[str], state: Optional[str], request: Optional[str], voter: Annotated[Optional[str], Query(alias="company")] = None) -> RequestVotePage`.

`backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`:
- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`.
- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base of `RequestStatusQuery`'s exceptions join `INVALID_REQUESTS` (422).

`backend/devops/conf/catalogs/assistant-tools.yaml` gains six tools (excluded unchanged):
| name | method | path | roles | effect |
| --- | --- | --- | --- | --- |
| `request-comment-list` | GET | `/v1/request-statuses/{request_id}/comments` | owner, administrator | read |
| `request-comment-add` | POST | `/v1/request-statuses/{request_id}/comments` | owner, administrator | write |
| `request-rating-give` | PUT | `/v1/request-statuses/{request_id}/rating` | owner | write |
| `request-factory-offer-get` | GET | `/v1/request-statuses/{request_id}/factory-offer` | owner, administrator | read |
| `request-factory-offer-choose` | POST | `/v1/request-statuses/{request_id}/factory-offer/choice` | owner | write |
| `request-vote-company-list` | GET | `/v1/request-votes` | owner, administrator | read |

`backend/devops/tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and a two-space indent.

### <a id="k38"></a>K38: Test of the customer's request list with the state of each row

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K35](#k35) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/service/request/status/test_reads.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/service/request/status/test_reads.py` collects; `uv run ruff check backend/devops/tests/service/request/status/test_reads.py` passes; the two expected rows carry `state`.

**Brief:**

Update `backend/devops/tests/service/request/status/test_reads.py` (T1.26) to T1.35's request rows, before K35 changes the service (TKT-4). `test_a_customer_lists_only_its_own_requests_with_their_last_status` expects rows without a `state` key, but each row of the customer's request list now carries `state` equal to `status` (S-F25-L09, K35's interface). Add `"state": "planned"` to the first expected row and `"state": "received"` to the second, and change nothing else: every other test of the file keeps its expectations.

Interface (the tests and the code meet on it): Each row of `RequestStatusService`'s customer request list carries `state`, equal to its `status` (K35).

### <a id="k39"></a>K39: Tests of the route count and the read tools of the assistant

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🧪 test-writer | 1 | none | [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/tests/api/test_app.py`
- `backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py`

**Done when:** `uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app.py backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` collects; `uv run ruff check backend/devops/tests/api/test_app.py backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` passes; the count is 49 and `READ_TOOLS` holds the three new names.

**Brief:**

Update two tests (T1.26) to T1.35's endpoints, before K36 adds them (TKT-4). In `backend/devops/tests/api/test_app.py`, `test_every_endpoint_function_is_a_coroutine_function` asserts `len(routes) == 43`: the application now has 49 endpoint routes, the 43 old ones plus K36's six (the comments GET and POST, the rating PUT, the factory-offer GET, the factory-offer choice POST and the company votes GET), so assert 49. In `backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py`, add `"request-comment-list"`, `"request-factory-offer-get"` and `"request-vote-company-list"` to `READ_TOOLS`, the three tools `conf/catalogs/assistant-tools.yaml` defines with the effect read (K36). Change nothing else.

Interface (the tests and the code meet on it): The devops application serves 49 endpoint routes, and the assistant's read tools add `request-comment-list`, `request-factory-offer-get` and `request-vote-company-list` (K36).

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
- **`src/requests/requestTypes.ts`:** the shared types of the interface. The API clients K11 to K14 import them.
- **`src/requests/plainStatus.ts`:** returns the catalogue key and parameters of each status in plain words (BR-F25-09), under `requests.status.*` as K07 names them. Declined needs its reason.
- **`src/requests/publicRequest.ts`:** `toPublicRequest` keeps only the title, status, reason and vote count, so that no company or person name reaches the public list (BR-F25-17). The fields come from `GET /v1/request-votes/public` (T1.26) and K05's stub.
- **`src/components/requests/RequestStatusBadge.vue`:** the state as text, with the tokens of `@simpleerp/tokens` (D407), from `plainStatus`.

Vue 3 with TypeScript, the `@simpleerp` packages only. Do not touch the locales: K10 owns them.

Specifications:
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md

Interface (the tests and the code meet on it): frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record&lt;string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record&lt;string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).

### <a id="k10"></a>K10: English and French texts of the customer screens and lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 2 | [K01](#k01), [K02](#k02), [K03](#k03), [K04](#k04), [K05](#k05), [K06](#k06), [K07](#k07) | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/locales/requestStatus/requestStatus.en.json`
- `frontend/devops/src/locales/requestStatus/requestStatus.fr.json`
- `frontend/devops/src/locales/requestVote/requestVote.en.json`
- `frontend/devops/src/locales/requestVote/requestVote.fr.json`
- `frontend/devops/src/locales/factoryOffer/factoryOffer.en.json`
- `frontend/devops/src/locales/factoryOffer/factoryOffer.fr.json`
- `frontend/devops/src/locales/requestsAssistant/requestsAssistant.en.json`
- `frontend/devops/src/locales/requestsAssistant/requestsAssistant.fr.json`

**Done when:** The eight files parse as JSON, each pair with the same keys, every key read by the e2e and Vitest files of K01 to K07 resolves through `e2e/fixtures/texts.ts`, and `pnpm --filter ./frontend/devops run lint` passes.

**Brief:**

Write the en and fr catalogues of the five screens and two lists. Use the app's per-entity catalogue layout `src/locales/<entity>/<name>.<lang>.json` (D580), merged as the loader of `e2e/fixtures/texts.ts` and the existing catalogues (`src/locales/triages/triages.en.json`) show. Every key the Playwright files K01 to K06 and the Vitest files K07 read must resolve:
- **`requestStatus/`:** `requests.status.*` (K07: received, studied, planned with the release, shipped with the release, declined with the reason, BR-F25-09), `myRequests.*` (K01), `shipped.*` (K02: the notice, the AI disclosure, the rating 1 to 5) and `requestStatus.*` (K06, S-F25-L09);
- **`requestVote/`:** `publicRequests.*` (K05) and `votes.*` (K06, S-F25-L14, `view.openCounted` included);
- **`factoryOffer/`:** `customOffer.*` (K03).
  - It includes the line saying the feature factory gives its price when it exists (F19, P11).
  - It includes the accepted line (the choice recorded for the feature factory) and the declined line (the request stays public as a vote).
- **`requestsAssistant/`:** `requestsAssistant.*` (K04): the example questions under `requestsAssistant.examples.*`, the confirmation, the offline message, the queued question and its notification.
- **The `nav.*` keys** of the menu entries of K26, in the file of their entity.

The shared `lists.*` and `connection.*` keys already live in `src/locales/lists/` and `src/locales/shared/`. If one that a test reads is missing, report it blocked (TKT-19) rather than edit those files. Each key exists in both languages. Write plain British English and plain French, with no em dash, following the screen pages and mock-ups.

Specifications:
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/

Every view renders the status label with its own screen's key as an exact-text element: myRequests.status.*, publicRequests.status.*, requestStatus.status.* and votes.state.*. It does not use RequestStatusBadge (requests.status.* with its params) there, since the tests match `{ exact: true }`. K10 must write every key named in these interfaces. Read the interfaces of K19 to K26 with `python3 .claude/scripts/tickets/plan.py task --ticket T1.35 --id <task>` and write every key they name, in en and fr.

### <a id="k32"></a>K32: erp_models: comment, rating, the request-status query and the status configuration

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K28](#k28) | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/records/request/comment/__init__.py`
- `backend/models/src/erp_models/records/request/comment/comment.py`
- `backend/models/src/erp_models/records/request/comment/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/comment/exceptions/request_comment_exceptions.py`
- `backend/models/src/erp_models/records/request/rating/__init__.py`
- `backend/models/src/erp_models/records/request/rating/rating.py`
- `backend/models/src/erp_models/records/request/rating/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/rating/exceptions/request_rating_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/comment_posting/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/comment_posting/comment_posting.py`
- `backend/models/src/erp_models/schema/requests/request/comment_posting/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/comment_posting/exceptions/comment_posting_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/rating_giving/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/rating_giving/rating_giving.py`
- `backend/models/src/erp_models/schema/requests/request/rating_giving/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/rating_giving/exceptions/rating_giving_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/status_query.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py`
- `backend/models/src/erp_models/configuration/request/status_config/status_config.py`
- `backend/models/src/erp_models/configuration/request/status_config/exceptions/__init__.py`
- `backend/models/src/erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/records/request/comment backend/models/tests/records/request/rating backend/models/tests/schema/requests/request/comment_posting backend/models/tests/schema/requests/request/rating_giving backend/models/tests/schema/requests/request/status_query backend/models/tests/configuration/request/status_config -n 2` passes, with ruff check and mypy of `backend/models/src`.

**Brief:**

Write the K32 part of the interface in `erp_models`, until the tests K28 wrote for it pass:
- `RequestComment` and `RequestRating` (records);
- `CommentPosting` and `RatingGiving` (request bodies);
- the new fields of `RequestStatusQuery` and of `RequestStatusConfig`.

The models carry the comment of UC-F25-14, the rating of UC-F25-15 and the filters of S-F25-L09. Follow `AGENT.md`, Pydantic models, Exceptions, Docstrings, Typing and File shape (one class per file, exceptions grouped, at most five Python files per folder, D582 domain folders).

The bounds (2000 characters, 1 to 5) are `ClassVar`s, assumptions of this plan (TKT-8). Never log in `models`. Do not edit `backend/models/importers.yaml`: `ticket_tree.py integrate` redraws it.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md
- D584: docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md

Interface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:
- `extra="forbid"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);
- a `Field(description=...)` per field, and one `@field_validator(mode="before")` per field raising its own exception;
- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;
- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.

K32 (comment, rating, status query, status config):
1. `records/request/comment/comment.py`: `class RequestComment`.
   - `TEXT_MAX: ClassVar[int] = 2000`.
   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.
   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.
2. `records/request/rating/rating.py`: `class RequestRating`.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.
   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.
   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.
3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.
   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).
   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.
4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.
   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.
5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.
   - Keeps `company`, `cursor` and `limit`.
   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).
   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.
   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.
6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.
   - Gains `comments_path: str = "data/request-comments.jsonl"`, `ratings_path: str = "data/request-ratings.jsonl"` and `offer_choices_path: str = "data/request-offer-choices.jsonl"`.
   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.
   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.

K33 (offer choice, factory offer, company votes):
7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = "accepted"`, `DECLINED = "declined"`.
8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.
   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.
   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.
9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.
   - Field `choice: OfferChoice`.
   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.
10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.
    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.
    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).
    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.
    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.
11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.
    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.
    - A `@model_validator(mode="after")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.
    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.
12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).
    - Adds `new_this_month: int` (>= 0).
    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.
    - Its `items` are the rows `{"request": int, "state": "counted" | "withdrawn", "company": str, "date": "YYYY-MM-DD"}`.
13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = "open-counted"`.

### <a id="k33"></a>K33: erp_models: offer choice, factory offer, company vote query and page, the Open: Counted view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 2 | [K28](#k28) | [K34](#k34) |

**Files** (only this task may change them in its wave):

- `backend/models/src/erp_models/records/request/offer_choice/__init__.py`
- `backend/models/src/erp_models/records/request/offer_choice/enums.py`
- `backend/models/src/erp_models/records/request/offer_choice/offer_choice.py`
- `backend/models/src/erp_models/records/request/offer_choice/exceptions/__init__.py`
- `backend/models/src/erp_models/records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/offer_choosing/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/offer_choosing/offer_choosing.py`
- `backend/models/src/erp_models/schema/requests/request/offer_choosing/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/offer_choosing/exceptions/offer_choosing_exceptions.py`
- `backend/models/src/erp_models/schema/requests/request/vote_query/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/vote_query/vote_query.py`
- `backend/models/src/erp_models/schema/requests/request/vote_query/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/requests/request/vote_query/exceptions/request_vote_query_exceptions.py`
- `backend/models/src/erp_models/schema/responses/request/factory_offer/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/factory_offer/factory_offer.py`
- `backend/models/src/erp_models/schema/responses/request/factory_offer/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/factory_offer/exceptions/factory_offer_exceptions.py`
- `backend/models/src/erp_models/schema/responses/request/vote_page/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/vote_page/vote_page.py`
- `backend/models/src/erp_models/schema/responses/request/vote_page/exceptions/__init__.py`
- `backend/models/src/erp_models/schema/responses/request/vote_page/exceptions/request_vote_page_exceptions.py`
- `backend/models/src/erp_models/schema/requests/github/read/enums.py`

**Done when:** `uv run --package erp-models pytest backend/models/tests/records/request/offer_choice backend/models/tests/schema/requests/request/offer_choosing backend/models/tests/schema/requests/request/vote_query backend/models/tests/schema/responses/request/factory_offer backend/models/tests/schema/responses/request/vote_page backend/models/tests/schema/requests/github/read -n 2` passes, with ruff check and mypy of `backend/models/src`.

**Brief:**

Write the K33 part of the interface in `erp_models`, until the tests K28 wrote for it pass:
- `OfferChoice` and `RequestOfferChoice`, the owner's choice on the feature-factory offer (UC-F25-16 step 3, BR-F25-10);
- `OfferChoosing`, its body;
- `FactoryOffer`, the offer as the owner reads it;
- `RequestVoteQuery` and `RequestVotePage`, the list of the company's votes (S-F25-L14, E-F25-14);
- `ReadView.OPEN_COUNTED`, the saved view Open: Counted.

`FactoryOffer` holds no price: F19's priced offer is P11, and `factory_link` stays None until F19 exists (roadmap, Scope). Follow `AGENT.md`, Pydantic models, Exceptions, Docstrings, Typing and File shape. Never log in `models`. Do not edit `backend/models/importers.yaml`.

Specifications:
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md
- D583: docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md

Interface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:
- `extra="forbid"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);
- a `Field(description=...)` per field, and one `@field_validator(mode="before")` per field raising its own exception;
- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;
- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.

K32 (comment, rating, status query, status config):
1. `records/request/comment/comment.py`: `class RequestComment`.
   - `TEXT_MAX: ClassVar[int] = 2000`.
   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.
   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.
2. `records/request/rating/rating.py`: `class RequestRating`.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.
   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.
   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.
3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.
   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).
   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.
4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.
   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.
   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.
5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.
   - Keeps `company`, `cursor` and `limit`.
   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).
   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.
   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.
6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.
   - Gains `comments_path: str = "data/request-comments.jsonl"`, `ratings_path: str = "data/request-ratings.jsonl"` and `offer_choices_path: str = "data/request-offer-choices.jsonl"`.
   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.
   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.

K33 (offer choice, factory offer, company votes):
7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = "accepted"`, `DECLINED = "declined"`.
8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.
   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.
   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.
9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.
   - Field `choice: OfferChoice`.
   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.
10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.
    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.
    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).
    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.
    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.
11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.
    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.
    - A `@model_validator(mode="after")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.
    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.
12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).
    - Adds `new_this_month: int` (>= 0).
    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.
    - Its `items` are the rows `{"request": int, "state": "counted" | "withdrawn", "company": str, "date": "YYYY-MM-DD"}`.
13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = "open-counted"`.

### <a id="k11"></a>K11: Request status API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K15](#k15) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/requestStatus/requestStatusTypes.ts`
- `frontend/devops/src/api/requestStatus/requestStatusClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/requestStatus` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K11 part of the interface, `src/api/requestStatus/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/requestStatus/requestStatusClient.test.ts` (K08) passes.

The paths:
- T1.26's `GET /v1/request-statuses`, `GET /v1/request-statuses/{request}` and `GET /v1/request-statuses/notices`;
- the paths T1.35 adds (K36): the view and filters of the list, the comments (UC-F25-14) and the rating (UC-F25-15).

No company or person name is shown on these screens, so the client types keep none. Retry once on no answer (BR-F3-32), as the use cases' error flows say.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k12"></a>K12: Request vote API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K16](#k16) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/requestVote/requestVoteTypes.ts`
- `frontend/devops/src/api/requestVote/requestVoteClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/requestVote` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K12 part of the interface, `src/api/requestVote/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/requestVote/requestVoteClient.test.ts` (K08) passes.

The paths:
- T1.26's `GET /v1/request-votes/public`, `POST /v1/request-votes` and `DELETE /v1/request-votes/{request}` (UC-F25-24);
- `GET /v1/request-votes`, the company's own votes that T1.35 adds (K36) for S-F25-L14.

Every public row goes through `toPublicRequest`, so that no company or person name is kept (BR-F25-17). A second vote of the same company rejects with the 409 problem error (UC-F25-24 3e). Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md

K12 and K16: the integrated K05 test needs each public row to keep `request` and `voted` beside toPublicRequest(raw). It also needs the list read again after a vote or a withdrawal, so that the server's count and its 'studied' status show (the threshold is configurable, BR-F25-17). Read PublicRequestPage.items as `Array<PublicRequest & { request: number; voted: boolean }>`.

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k13"></a>K13: Factory offer API client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K17](#k17) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/factoryOffer/factoryOfferTypes.ts`
- `frontend/devops/src/api/factoryOffer/factoryOfferClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/factoryOffer` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K13 part of the interface, `src/api/factoryOffer/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/factoryOffer/factoryOfferClient.test.ts` (K08) passes.

The paths:
- the owner reads the offer and chooses once, on `GET /v1/request-statuses/{request}/factory-offer` and `POST .../factory-offer/choice`, which T1.35 adds (K36);
- the maintainer makes the offer on T1.26's `POST /v1/request-statuses/{request}/factory-offer` (UC-F25-16, BR-F25-10).

The offer carries no price: F19's priced offer is P11, and `factoryLink` stays null until F19 exists. Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k14"></a>K14: Requests assistant A2A client

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 3 | [K08](#k08), [K09](#k09) | [K18](#k18) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/api/requestsAssistant/requestsAssistantTypes.ts`
- `frontend/devops/src/api/requestsAssistant/requestsAssistantClient.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/api/requestsAssistant` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K14 part of the interface, `src/api/requestsAssistant/`, until `tests/api/requestsAssistant/requestsAssistantClient.test.ts` (K08) passes.

The client sends one structured skill call to T1.27's A2A agent:
- `POST /a2a/`, JSON-RPC 2.0 `message/send`, with a data part `{skill, arguments, confirmed}` and the role and company headers the app's devops clients send;
- it reads back the task's state, its text and the `AssistantToolOutcome` artifact.

There is no free-text path in P1: the AI assistant that understands questions (F3) is P3, and uses T1.27's tools once it exists (roadmap). The skills are the tools of `backend/devops/conf/catalogs/assistant-tools.yaml` (BR-F3-34, D412).
- A write first answers `input-required`, and the user's confirmation resends it with `confirmed: true` (CR-FR-057, T1.27).
- Another company's request answers `rejected` (UC-F25-20 2e).
- A JSON-RPC `error` rejects.
- Retry once on no answer (BR-F3-32).

Specifications:
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k34"></a>K34: Storage of comments, ratings and offer choices, and the company's vote lines

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 3 | [K29](#k29), [K32](#k32), [K33](#k33) | [K35](#k35) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/storage/request/status.py`
- `backend/devops/src/erp_devops/storage/request/vote.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/storage/request/exceptions/request_status_storage_errors.py`

**Done when:** `uv run --package devops pytest backend/devops/tests/storage/request -n 2` passes, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass.

**Brief:**

Extend the storage layer of `backend/devops` as the interface says, until K29's tests and the existing storage tests pass.
- `RequestStatusRepository` gets the append-only JSON-lines files of the customer's comments (UC-F25-14), ratings (UC-F25-15) and offer choices (UC-F25-16), beside its notices and webhooks.
- `RequestVoteRepository` gives a company's last vote lines (S-F25-L14).

Stay inside the one repository per entity of D578: these are the request status's own records, as the notices are, and no new entity folder is made. The new constructor paths are optional, so every existing caller keeps working.

Follow `AGENT.md`:
- the blocking file work through `asyncio.to_thread`;
- the sync helpers before the async ones in each banner section;
- Google docstrings with the `Notes:` of the repository updated;
- the logs: no company and no text, only request numbers and counts;
- `ERROR` before each raise, and the cause kept.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md
- Design: docs/technical/architecture/service-and-repository-layers.md

Interface (the tests and the code meet on it): `backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):
- `COMMENTS_FILE: ClassVar[str] = "request-comments.jsonl"`, `RATINGS_FILE: ClassVar[str] = "request-ratings.jsonl"`, `OFFER_CHOICES_FILE: ClassVar[str] = "request-offer-choices.jsonl"`.
- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).
- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.
- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.
- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.
- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.
- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.
- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.
- Raises:
  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.
  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.

`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:
- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.

Models: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).

### <a id="k15"></a>K15: Request status store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K11](#k11) | [K19](#k19), [K20](#k20), [K24](#k24) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/requestStatus/requestStatus.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/requestStatus` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K15 store of the interface, `src/stores/requestStatus/requestStatus.ts`, on `src/api/requestStatus/requestStatusClient.ts`, until `tests/stores/requestStatus/requestStatus.spec.ts` (K08) passes. My requests, Shipped and the Request status list read from it.

It holds:
- the phases loading, loaded, empty and error;
- the first page of 50, with the view and filters;
- the notices, the comments and their drafts (UC-F25-14), and the rating (UC-F25-15).

Offline, the last loaded page stays readable, writes are refused and nothing is queued (D38, as S-F25-14 and S-F25-15 say).

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md

K15: the integrated K01 test answers the comment POST with `{comment}`, not a RequestComment. sendComment must append the text it sent, rather than reading the text from the answer.

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k16"></a>K16: Request vote store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K12](#k12) | [K19](#k19), [K23](#k23), [K25](#k25) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/requestVote/requestVote.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/requestVote` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K16 store of the interface, `src/stores/requestVote/requestVote.ts`, on `src/api/requestVote/requestVoteClient.ts`, until `tests/stores/requestVote/requestVote.spec.ts` (K08) passes. My requests (the vote of a declined request), Public requests and the Votes list read from it.

It holds:
- the public declined requests, with no company or person name (BR-F25-17);
- vote and withdraw, with the count updated;
- a refused second vote kept as the screen's error (UC-F25-24 3e);
- the company's votes page with its view, filters and `newThisMonth` (S-F25-L14).

Offline, the list stays visible and voting is refused, with nothing queued.

Specifications:
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md

K12 and K16: the integrated K05 test needs each public row to keep `request` and `voted` beside toPublicRequest(raw). It also needs the list read again after a vote or a withdrawal, so that the server's count and its 'studied' status show (the threshold is configurable, BR-F25-17). Read PublicRequestPage.items as `Array<PublicRequest & { request: number; voted: boolean }>`.

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k17"></a>K17: Factory offer store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K13](#k13) | [K21](#k21) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/factoryOffer/factoryOffer.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/factoryOffer` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K17 store of the interface, `src/stores/factoryOffer/factoryOffer.ts`, on `src/api/factoryOffer/factoryOfferClient.ts`, until `tests/stores/factoryOffer/factoryOffer.spec.ts` (K08) passes.

It holds:
- the offer and its phases;
- the owner's one choice: accepted, which is recorded for the feature factory (F19, P11), or declined, after which the request stays public as a vote (UC-F25-16, BR-F25-17);
- the maintainer's `makeOffer`.

Every action is refused while offline and nothing is queued, since S-F25-16 is online only.

Specifications:
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k18"></a>K18: Requests assistant store

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 4 | [K08](#k08), [K14](#k14) | [K22](#k22) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/stores/requestsAssistant/requestsAssistant.ts`

**Done when:** `pnpm --filter ./frontend/devops exec vitest run tests/stores/requestsAssistant` passes, and lint and typecheck of `./frontend/devops` pass.

**Brief:**

Write the K18 store of the interface, `src/stores/requestsAssistant/requestsAssistant.ts`, on `src/api/requestsAssistant/requestsAssistantClient.ts`, until `tests/stores/requestsAssistant/requestsAssistant.spec.ts` (K08) passes.

It holds:
- **The conversation:** the example questions when it is empty, each one skill of T1.27's catalogue, with a request number when needed.
- **Answers:** told in plain words from the outcome's content (BR-F25-09), and the refusal for another company's request (UC-F25-20 2e).
- **Confirmation:** a write waits for the user's confirmation, then is resent with `confirmed: true` (T1.27).
- **Errors:** the typed draft is kept on error.
- **Offline:** the call is queued, then sent by `flush` when the network is back, for the view's notification (D182, as S-F25-20 says).

Free text is not interpreted in P1: the AI assistant (F3) comes in P3.

Specifications:
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md

Interface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:
- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;
- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;
- wire snake_case is mapped to camelCase.
`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).

K11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:
- Types:
  - `RequestStatusView = 'all' | 'recently-changed'`;
  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;
  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);
  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;
  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;
  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;
  - `RequestComment { request: number; text: string; createdAt: string }`;
  - `RequestRating { request: number; rating: number; ratedAt: string }`.
- `interface RequestStatusClient`:
  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);
  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});
  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);
  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);
  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);
  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).
- `createRequestStatusClient`.

K12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:
- Types:
  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;
  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;
  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;
  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;
  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;
  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.
- `interface RequestVoteClient`:
  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);
  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);
  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);
  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).
- `createRequestVoteClient`.

K13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:
- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.
- `interface FactoryOfferClient`:
  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);
  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);
  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).
- `createFactoryOfferClient`.

K14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:
- Types:
  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;
  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;
  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;
  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;
  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;
  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;
  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.
- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.
  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.
  - It rejects on a JSON-RPC `error` answer.
- `createRequestsAssistantClient`.

Stores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.
- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').
  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.
  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.
- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').
  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.
  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.
- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').
  - State: `phase`, `offer: FactoryOffer | null`, `error`.
  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.
- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').
  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.
  - Actions:
    - `useClient(client: RequestsAssistantClient)`;
    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;
    - `confirm()`: resends `pending` with `confirmed: true`;
    - `cancel()`;
    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).

### <a id="k35"></a>K35: Service rules of comments, ratings, the offer choice and the request and vote lists

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 4 | [K30](#k30), [K34](#k34), [K38](#k38) | [K36](#k36) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/service/request/status.py`
- `backend/devops/src/erp_devops/service/request/vote.py`
- `backend/devops/src/erp_devops/service/request/exceptions/__init__.py`
- `backend/devops/src/erp_devops/service/request/exceptions/request_status_errors.py`
- `backend/devops/conf/app.yaml`

**Done when:** `uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request -n 2` passes, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass.

**Brief:**

Extend `RequestStatusService` and `RequestVoteService` of `backend/devops` as the interface says, until K30's tests and the existing service tests pass.

The rules:
- **Comment and status (UC-F25-14):** a company comments on and reads only the requests it reported, the same check as `get_own`. Another company's is `SEReadNotFoundError`, which is also UC-F25-20 2e, refused.
- **Rating (UC-F25-15):** only a shipped request is rated, and the last rating wins.
- **Offer (UC-F25-16, BR-F25-10):** the owner reads the offer that `offer_factory` already wrote as a notice, and chooses once.
  - **Accepting writes no F19 link and changes no status:** F19 is P11, and P1 only records the choice (roadmap, Scope).
  - Declining changes no status either: the offer already declined the request, and BR-F25-17 keeps it public as a vote.
- **Request list (S-F25-L09):** the views and filters of the interface. Each row carries `state` equal to `status`, since the page lists the same four values in both facets.
- **Company votes (S-F25-L14):** the caller company's vote lines only, with `new_this_month` from the service's clock.

In `backend/devops/conf/app.yaml`, write out the three new defaults under `request_status` (`comments_path`, `ratings_path`, `offer_choices_path`), as every default is (AGENT.md, Layout).

Follow `AGENT.md`:
- Logging: `INFO` for what was done and `ERROR` before each raise, never a company or a text;
- Exceptions, Docstrings with `Notes:` updated, and the async ordering.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Roadmap: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md

Interface (the tests and the code meet on it): `backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):
- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = ("state", "status")`.
- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.
- `async def list(self, query: RequestStatusQuery) -> ListPage`:
  - the company's requests, each row a `RequestStatusItem.model_dump(mode="json")` plus `"state"` equal to `"status"`;
  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;
  - `query.filters` compared as text, and the facets counted on the filtered rows;
  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.
- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.
- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.
- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.
- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:
  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;
  - plus the company's `RequestOfferChoice` when made;
  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.
- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:
  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;
  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;
  - changes no status and writes no F19 link in P1.
- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.

`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:
- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = ("state", "request", "company")`.
- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:
  - the rows of `votes.list_lines(query.company)` as `{"request": int, "state": str, "company": str, "date": "YYYY-MM-DD"}`, the date being `voted_at`'s date in UTC;
  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;
  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);
  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.

Models from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).

**Plan change of 2026-12-09 (TKT-19, second):** `backend/devops/tests/service/request/status/test_reads.py` (T1.26) expected the customer's request rows without `state`; K38 updates it so each row carries `state` equal to `status`, as this brief and S-F25-L09 require. Do not edit that file.

### <a id="k19"></a>K19: S-F25-14 My requests view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K01](#k01), [K09](#k09), [K10](#k10), [K15](#k15), [K16](#k16) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. Once K26 adds the route, `e2e/tell-the-customer/my-requests.e2e.ts` passes against the images of `compose.e2e.yaml`, checked by the verifier.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue` from its screen page and mock-ups, until K01's `e2e/tell-the-customer/my-requests.e2e.ts` passes once routed at `/my-requests` (K26).

Build it on:
- `useRequestStatusStore` (`src/stores/requestStatus/requestStatus.ts`): the list of `GET /v1/request-statuses`, and the comments of `GET/POST /v1/request-statuses/{request}/comments`, with the draft kept on error;
- `useRequestVoteStore` (`src/stores/requestVote/requestVote.ts`) for the vote of a declined request (UC-F25-14 2a);
- `RequestStatusBadge.vue`, and the shared components `DataTable`, `FormField`, `EmptyState`, `ErrorMessage`, `OfflineBanner` and `PlaceholderRows` of `src/components/shared/`.

The view shows:
- the planned release, the declined reason and vote, the triage target, and the comment added;
- every state: normal, empty "No request yet", loading within 1 second (D408), error (D122), read-only (own company only) and offline (a banner, statuses readable, actions disabled).

The texts are K10's keys `myRequests.*`. Do not touch the routes or the locales.

Specifications:
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-14-*.html
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

PlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:
- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};
- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.
Hooks:
- h1 t('myRequests.title'), shown at once.
- One element per request with data-reference=&lt;reference>, holding:
  - the status label as its own element, exact text t('myRequests.status.&lt;status>');
  - exact t('myRequests.active') when request is null;
  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;
  - button t('myRequests.vote') when declined;
  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.
- After a send that succeeds, the row shows the text that was sent: the answer body is not read.
- Button t('myRequests.refresh') reloads the list.
- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).
- Always shows the text t('myRequests.readOnly').
- Empty: t('myRequests.empty.title').
- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.
- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.
- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.
- No other company or person name is rendered, and the page passes axe.

### <a id="k20"></a>K20: S-F25-15 Shipped view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K02](#k02), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/ShippedView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/shipped.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/ShippedView.vue` from its screen page and mock-ups, for the route `/shipped/:request`, until K02's `e2e/tell-the-customer/shipped.e2e.ts` passes once routed (K26).

Build it on `useRequestStatusStore`:
- `loadNotices`: the newest notice of kind `shipped` for the request, with its release, text and AI disclosure, for the reporter and for a voter (UC-F25-15 2a);
- `rate`: `PUT /v1/request-statuses/{request}/rating`, 1 to 5. It is offered only to the owner on a reporter's notice (`reporter` set), and hidden for a voter.

Also use the badge `RequestStatusBadge.vue`.

Show every state: normal, loading within 1 second (D408), error (D122), read-only apart from the rating, and offline (the notices stay readable, with a banner, and the rating is disabled). The texts are `shipped.*`. Do not touch the routes or the locales.

Specifications:
- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-*.html and states/u13-owner/s-f25-15-*.html
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

PlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:
- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};
- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;
- roles from useCurrentRolesStore (GET /v1/me {roles}).
Hooks:
- h1 t('shipped.title').
- The newest notice of kind 'shipped' for :request, in an element with data-notice=&lt;request>, showing:
  - its text, and t('shipped.release',{release});
  - t('shipped.aiDisclosed') when ai_disclosed;
  - the status label exact t('shipped.status.&lt;status>').
- Rating, only for the owner role on a notice whose reporter is set:
  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');
  - t('shipped.rating.saved') after a 200.
  - A voter's notice (reporter null) or an administrator shows no radiogroup.
- Read-only: the text t('shipped.readOnly').
- No shipped notice for :request: t('shipped.notFound').
- Loading: data-placeholder-row elements, then the notice within 1 s.
- Error: role=alert with the problem code and a button.
- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.

### <a id="k21"></a>K21: S-F25-16 Custom offer view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K03](#k03), [K10](#k10), [K17](#k17) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/custom-offer.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue` from its screen page and mock-ups, for the route `/custom-offer/:request`, until K03's `e2e/tell-the-customer/custom-offer.e2e.ts` passes once routed (K26).

Build it on `useFactoryOfferStore` and the roles of `src/stores/currentRoles/currentRoles.ts`:
- **Owner:** reads the offer (`GET .../factory-offer`) and chooses Accept or Decline once (`POST .../factory-offer/choice`).
  - After accepting, the screen says the choice is recorded for the feature factory (F19).
  - After declining, it says the request stays public as a vote, with a link to `/public-requests` (BR-F25-17).
- **Administrator:** reads the offer only.
- **Maintainer (U47):** has the Offer the feature factory action (`POST .../factory-offer`) and no Accept or Decline.

No price shows: F19's priced offer is P11, and a line says the feature factory gives its price when it exists. Show every state: normal, loading within 1 second (D408), error (D122, the 409 of a second choice included), read-only, and offline (a banner, every action disabled, nothing queued). The texts are `customOffer.*`. Do not touch the routes or the locales.

Specifications:
- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-*.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-*.html
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

PlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:
- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;
- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;
- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.
Roles come from useCurrentRolesStore (GET /v1/me {roles}).
Hooks:
- h1 t('customOffer.title').
- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').
- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').
  - After accepted: t('customOffer.accepted').
  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.
- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.
- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.
- A 404 on the read: t('customOffer.none').
- Loading: data-placeholder-row elements.
- Error, a 409 included: role=alert with the problem code and a button.
- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.

### <a id="k22"></a>K22: S-F25-20 Requests assistant view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K04](#k04), [K09](#k09), [K10](#k10), [K18](#k18) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/requests-assistant.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue` from its screen page and mock-ups, for the route `/requests-assistant`, until K04's `e2e/tell-the-customer/requests-assistant.e2e.ts` passes once routed (K26).

Build it on `useRequestsAssistantStore`, which talks to T1.27's A2A agent `POST /a2a/` with structured skills, and on the badge `RequestStatusBadge.vue`.
- **Asking:** the example questions, each one skill, and a request number field when the skill needs one. Free text is not interpreted in P1, since the assistant (F3) is P3.
- **Answers:** statuses in plain words from the outcome.
- **Writes:** a vote or a comment asks for the user's confirmation, then is resent confirmed.
- **Refusal:** another company's request is refused (D122).
- **States:** empty (the example questions), loading within 1 second (D408), error (the question kept), read-only (own company only), and offline. Offline, the assistant says it is offline and the question is queued; once the network is back, `flush` sends it and a notification shows (D182).

The texts are `requestsAssistant.*`. Do not touch the routes or the locales.

Specifications:
- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-*.html, states/u13-owner/ and states/u07-administrator/s-f25-20-*.html
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

PlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:
- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};
- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.
Hooks:
- h1 t('requestsAssistant.title').
- Empty: one button per example, named t('requestsAssistant.examples.&lt;key>'):
  - statusOne: request-status-get;
  - statusAll: request-status-list;
  - votes: request-vote-list;
  - vote: request-vote-cast;
  - withdraw: request-vote-withdraw;
  - comment: request-comment-add.
- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').
- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.
- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.
- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.
- Loading: data-placeholder-row.
- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).

### <a id="k23"></a>K23: S-F25-24 Public requests view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K05](#k05), [K09](#k09), [K10](#k10), [K16](#k16) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/public-requests.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue` from its screen page and mock-ups, for the route `/public-requests`, until K05's `e2e/tell-the-customer/public-requests.e2e.ts` passes once routed (K26).

Build it on `useRequestVoteStore` (`GET /v1/request-votes/public`, `POST /v1/request-votes`, `DELETE /v1/request-votes/{request}`), the roles of `src/stores/currentRoles/currentRoles.ts` and the badge `RequestStatusBadge.vue`.

The view shows:
- the columns Request, Status and reason, and Votes, with no company or person name ever rendered (BR-F25-17);
- Vote and Withdraw for owners and administrators, and read-only for employees;
- a second vote refused, shown as the error (D122);
- a request studied again past the threshold, in plain words;
- every state: empty "No declined request", loading within 1 second (D408), and offline (the list stays visible, voting disabled, a banner).

The texts are `publicRequests.*`. Do not touch the routes or the locales.

Specifications:
- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-24-*.html
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- D120: docs/specs/06-decisions/ux/d120-png-mockups.md

Interface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:
- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};
- POST /v1/request-votes {request_id}: 201, or a 409 problem;
- DELETE /v1/request-votes/{request}: 204.
- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.
- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.
Roles come from useCurrentRolesStore (GET /v1/me).
Hooks:
- h1 t('publicRequests.title').
- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').
- One row per request: its title, the status exact t('publicRequests.status.&lt;status>'), the reason and the count.
- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.
- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.
- Employee: role=status t('publicRequests.readOnly'), and no buttons.
- Empty: t('publicRequests.empty'), and no data row.
- Error: role=alert with the problem title, detail and code, and a button.
- Offline: role=status t('connection.lost'), the list kept, voting disabled.

### <a id="k24"></a>K24: S-F25-L09 Request status list view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K06](#k06), [K09](#k09), [K10](#k10), [K15](#k15) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/RequestStatusListView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/request-status.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/lists/RequestStatusListView.vue`, the aggregated list S-F25-L09, for the route `/request-status`, until K06's `e2e/lists/request-status.e2e.ts` passes once routed (K26).

Build it on `useRequestStatusStore`, the badge `RequestStatusBadge.vue`, and the shared aggregated-list components of `src/components/shared/` (`DataTable`, `FacetPanel`, `KpiStrip`, `CountChart`), unchanged. The list reads `GET /v1/request-statuses` with `cursor`, `limit` 50, `view` (`all`, `recently-changed`) and the filters `state` and `status`. It shows the server's `total` and `facets`; the facets are not computed in the browser.

The list shows:
- the columns Request and Status, and the facets State and Status;
- the KPI count and the chart of count by state;
- the saved views All and Recently changed;
- the bulk bar, and Open going to `/my-requests`;
- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry;
- on the phone, the table scrolls sideways and the facets become a drawer;
- the first page within 1 second (D408).

The texts are `requestStatus.*` and `lists.*`.

Specifications:
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html
- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md
- Performance: docs/specs/05-non-functional/performance.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

Interface (the tests and the code meet on it): frontend/devops/src/views/lists/RequestStatusListView.vue, default export, no props. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, CountChart, ErrorMessage) the way views/shared/AggregatedList.vue does. AggregatedList itself is neither used nor changed: it reads lists.&lt;id>.* keys.
Data: useRequestStatusStore.load sends GET /v1/request-statuses?limit=50[&cursor][&view][&state][&status], which answers {items:[{reference, request, state, status, ...}], next_cursor, total, facets:{state, status}}. The first request has limit=50 and no cursor.
Hooks:
- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');
- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '&lt;t(requestStatus.status.&lt;v>)> &lt;count>';
- both regions and the table are aria-busy='true' while loading;
- columnheaders t('requestStatus.column.request'|'status');
- each row has a checkbox, the exact t('requestStatus.status.&lt;status>'), and a link whose name starts with t('lists.open'), to /my-requests;
- role=status t('lists.resultCount',{shown,total});
- a checked facet sends its parameter and shows a chip t('lists.removeFilter',{filter});
- t('lists.noResult') with t('lists.clearFilters'), and empty t('requestStatus.empty');
- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');
- role=alert with t('lists.retry');
- a 'View: &lt;label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');
- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape, which refocuses the button.

### <a id="k25"></a>K25: S-F25-L14 Votes list view

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 5 | [K06](#k06), [K10](#k10), [K16](#k16) | [K26](#k26) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/views/lists/VotesListView.vue`

**Done when:** Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/votes.e2e.ts` passes against the images of `compose.e2e.yaml`.

**Brief:**

Build `frontend/devops/src/views/lists/VotesListView.vue`, the aggregated list S-F25-L14, for the route `/votes`, until K06's `e2e/lists/votes.e2e.ts` passes once routed (K26).

Build it on `useRequestVoteStore` and the shared aggregated-list components, unchanged. The list reads `GET /v1/request-votes` with `cursor`, `limit` 50, `view` (`all`, `open-counted`, `recently-changed`) and the filters `state`, `request` and `company`. The server answers only the caller company's votes, with `facets`, `total` and `new_this_month`.

The list shows:
- the columns Request, State (Counted, Withdrawn), Company and Date;
- the facets State, Request and Company;
- the KPIs count and new this month, from the server;
- the saved views All, Open: Counted and Recently changed;
- Open going to `/approvals`;
- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry, with the phone layout;
- the first page within 1 second (D408).

No inline edit of the date in P1: no use case changes a vote's date, and the API has no such path. This list is not the public one, and shows the user's own company only.

Specifications:
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l14-votes-*.html
- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md
- Performance: docs/specs/05-non-functional/performance.md
- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md

Interface (the tests and the code meet on it): frontend/devops/src/views/lists/VotesListView.vue, default export, no props. Route /votes, name 'votes'. It is built like RequestStatusListView, from src/components/shared.
Data: useRequestVoteStore.loadVotes sends GET /v1/request-votes?limit=50[&cursor][&view][&state][&request][&company], which answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked.
Hooks:
- region t('lists.kpi'), with the total, t('votes.kpi.count'), new_this_month and t('votes.kpi.newThisMonth');
- region t('lists.facets'), with the groups t('votes.facet.state'|'request'|'company') and checkboxes named '&lt;label> &lt;count>': the state label is t('votes.state.&lt;v>'), and request and company are shown as sent;
- the KPI strip, the facets and the table are aria-busy='true' while loading;
- columnheaders t('votes.column.request'|'state'|'company'|'date');
- each row has a checkbox, t('votes.state.&lt;state>'), and a link whose name starts with t('lists.open'), to /approvals;
- a 'View: &lt;label>' button opening the menuitems t('lists.view.all'), t('votes.view.openCounted') and t('lists.view.recently-changed'), which send all, open-counted and recently-changed;
- role=status t('lists.resultCount'), a chip t('lists.removeFilter'), and t('lists.noResult') with t('lists.clearFilters');
- empty t('votes.empty');
- region t('lists.bulk') with t('lists.selected') and t('lists.clearSelection');
- role=alert with t('lists.retry');
- on the phone, t('lists.scrollHint') and the 'Facets' drawer.

### <a id="k36"></a>K36: Request status and vote endpoints as standard FastAPI routers, with the new routes and their assistant tools

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🐍 implementer | 5 | [K31](#k31), [K35](#k35), [K39](#k39) | [K37](#k37) |

**Files** (only this task may change them in its wave):

- `backend/devops/src/erp_devops/api/v1/request/status.py`
- `backend/devops/src/erp_devops/api/v1/request/vote.py`
- `backend/devops/src/erp_devops/api/app.py`
- `backend/devops/src/erp_devops/api/dependencies.py`
- `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`
- `backend/devops/conf/catalogs/assistant-tools.yaml`
- `backend/devops/tests/api/openapi-before.json`

**Done when:** `uv run --package devops pytest backend/devops/tests -n 2` passes, `tests/api/test_app.py`, `tests/api/test_openapi.py`, `tests/api/tool_runner/` and `tests/api/assistant_mcp_server/` included. `uv run pytest tests/conventions -n 2`, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `grep -n 'class \|ResourceRouter' backend/devops/src/erp_devops/api/v1/request/status.py backend/devops/src/erp_devops/api/v1/request/vote.py` prints nothing.

**Brief:**

Convert `RequestStatusRouter` (`api/v1/request/status.py`) and `RequestVoteRouter` (`api/v1/request/vote.py`) of `backend/devops` into standard FastAPI routers. Add the new routes of T1.35 the same way, until K31's tests and every test of `backend/devops/tests/api` pass unchanged. The owner's rule of 2026-12-09 decides the shape.
- Every endpoint follows `api/v1/devops_agent/devops_agent.py`: a module-level `router = APIRouter(prefix=..., tags=[...])` and module-level decorated `async def` endpoints.
- Each endpoint takes its service through a `Depends(get_<x>)` provider of `api/dependencies.py`, and its logger through `Depends(get_logger)`. The provider reads the service that `AppFactory` stored on `app.state`.
- A router module holds only `router` and its endpoints, with no class, constant or helper function (AGENT.md, File shape).

Do not touch the other five `ResourceRouter`s (budget, copy, cost, quality, vulnerability_case), `api/v1/resource.py` or `api/role_guard.py`: a later ticket converts them.

What stays exactly as today:
- every path, method, role, status code, body and problem, every summary and tag, and the route order;
- the operationIds, which come from the function names.

The routes:
- **New (K31's interface):** the comments (UC-F25-14), the owner's rating (UC-F25-15), the offer read and the owner's one choice (UC-F25-16), the view and filters of the request list (S-F25-L09), and the company's own votes (S-F25-L14).
- **No business rule:** each endpoint validates its body with the `erp_models` model, calls the service, and logs at `INFO` what it did, never the company or a text.

The other files:
- **`app.py`:** store `request_status_service` and `request_vote_service` on `app.state`, the vote service built on the status service as today. Include `status.router` and `vote.router`. Replace the `Notes:` bullet that says the two services are passed to their routers.
- **`dependencies.py`:** add `get_request_status_service` and `get_request_vote_service`, written like `get_devops_agent_service`.
- **`run_problem.py`:** map the two new service errors to 409 and the new model exceptions to 422.
- **`assistant-tools.yaml`:** add the six tools (BR-F3-34, T1.27), with `excluded` unchanged.
- **`openapi-before.json`:** regenerate it from `AppFactory(DevOpsConfig()).build().openapi()`, with `json.dumps(..., indent=2, sort_keys=True)`.

Every endpoint's docstring is its OpenAPI description, a `\f` line, then its Google sections (AGENT.md).

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md
- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md
- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
- D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- Roadmap (T1.26, T1.27): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md

Interface (the tests and the code meet on it): Shape: like `api/v1/devops_agent/devops_agent.py`. Each module holds only `router` and its decorated `async def` endpoints. Each endpoint takes `company: Annotated[str, Depends(get_company)]` where it reads the company, `service` (status) or `votes` (vote) through `Depends(get_request_status_service)` or `Depends(get_request_vote_service)`, and `logger: Annotated[Logger, Depends(get_logger)]`. Roles are written inline in each decorator, `dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))]` and so on, from RoleGuard's existing ClassVars. JSON bodies are `Annotated[Dict[str, JsonValue], Body(description=...)]`, validated in the endpoint with `<Model>.model_validate(payload)`: a `ValidationError` or a model `SEInvalid*` exception is answered 422 by `RunProblemHandler`.

`api/v1/request/status.py`: `router = APIRouter(prefix="/v1/request-statuses", tags=["Request statuses"])`. Its routes, in this order (function name, summary, roles, answers):
1. POST `/github-events`, `record_event`, 'Record one GitHub event on a request.', maintainer. 200, the list of changes.
2. GET `/notices`, `notices`, 'Page the in-app notices of the company.', owner and administrator. Query `cursor` and `limit` (1 to 50, default 50). Answers a ListPage.
3. GET `""`, `statuses`, 'Page the requests of the company with their status.', owner and administrator.
   - Query: `cursor`, `limit`, `view`, `state`, and `status_filter: Annotated[Optional[str], Query(alias="status")] = None`.
   - It calls `RequestStatusQuery(company, cursor, limit, view, state, status)`, then `service.list`.
   - Answers a ListPage, or a 422 problem.
4. GET `/{request_id}`, `async def get_status` declared with `name="status"`, 'Give the status of one request of the company.', owner and administrator. Answers RequestStatusItem, or a 404 problem.
5. POST `/{request_id}/factory-offer`, `offer_factory`, 'Decline a need of one company and offer the feature factory.', maintainer. Answers 201 with the list of notices, or a 409 problem.
6. GET `/{request_id}/factory-offer`, `factory_offer`, 'Give the feature-factory offer made to the company on one request.', owner and administrator. Answers 200 FactoryOffer, or a 404 problem.
7. POST `/{request_id}/factory-offer/choice`, `choose_factory_offer`, 'Accept or decline the feature-factory offer.', owner.
   - Body: OfferChoosing `{"choice": "accepted"|"declined"}`.
   - Answers 201 FactoryOffer, or a 404, 409 or 422 problem.
8. GET `/{request_id}/comments`, `list_comments`, 'List the comments of the company on one of its requests.', owner and administrator. Answers 200, a list of RequestComment, or a 404 problem.
9. POST `/{request_id}/comments`, `add_comment`, 'Comment on one request of the company.', owner and administrator.
   - Body: CommentPosting `{"text"}`.
   - Answers 201 RequestComment, or a 404 or 422 problem.
10. PUT `/{request_id}/rating`, `rate`, 'Rate a shipped feature the company asked for.', owner.
    - Body: RatingGiving `{"rating": 1..5}`.
    - Answers 200 RequestRating, or a 404, 409 (not shipped) or 422 problem.

`request_id` is `Annotated[int, Path(ge=1, description="The request number.")]`.

`api/v1/request/vote.py`: `router = APIRouter(prefix="/v1/request-votes", tags=["Request votes"])`. Every route is for owner and administrator.
1. GET `""`, `company_votes`, 'Page the votes of the company.'
   - Query: `cursor`, `limit` (1 to 50), `view` (all, open-counted, recently-changed), `state`, `request`, and `voter: Annotated[Optional[str], Query(alias="company")] = None`.
   - It calls `RequestVoteQuery`, then `votes.list_company`.
   - Answers 200 RequestVotePage, the caller company's lines only, or a 422 problem.
2. GET `/public`, `public`, 'Page the declined requests that stay public as votes.' Answers a ListPage.
3. POST `""`, `cast`, 'Vote on a declined request.'
   - The body is checked inline as today: exactly the key `request_id`, an int that is not a bool. Otherwise it logs at ERROR and raises `SEVoteCastingInvalidRequest`, answered 422.
   - Then `VoteCasting(request, company)`.
   - Answers 201 `{request_id, state, voted_at}`, or a 409 problem.
4. DELETE `/{request_id}`, `withdraw`, 'Withdraw the vote of the company on a declined request.' Answers 204, or a 404 problem.

`api/dependencies.py` adds:
- `def get_request_status_service(request: Request) -> RequestStatusService`, reading `request.app.state.request_status_service`;
- `def get_request_vote_service(request: Request) -> RequestVoteService`, reading `request.app.state.request_vote_service`.
Both are written like `get_devops_agent_service`, with a DEBUG log.

`api/app.py`, `AppFactory`:
- `application.state.request_status_service = RequestStatusService(request_status, intake)`;
- `application.state.request_vote_service = RequestVoteService(request_status, intake, statuses=<that status service>)`;
- it includes `status_router` and `vote_router` (`from erp_devops.api.v1.request.status import router as status_router`, and the same for vote);
- its Notes say the two services are stored on `app.state` like the others.

`api/exception_handlers/run_problem.py`:
- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`;
- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base exception of `RequestStatusQuery` join `INVALID_REQUESTS` (422).

`conf/catalogs/assistant-tools.yaml` adds six tools (name, method, path, roles, effect), with `excluded` unchanged:
- request-comment-list: GET /v1/request-statuses/{request_id}/comments, owner and administrator, read;
- request-comment-add: POST /v1/request-statuses/{request_id}/comments, owner and administrator, write;
- request-rating-give: PUT /v1/request-statuses/{request_id}/rating, owner, write;
- request-factory-offer-get: GET /v1/request-statuses/{request_id}/factory-offer, owner and administrator, read;
- request-factory-offer-choose: POST /v1/request-statuses/{request_id}/factory-offer/choice, owner, write;
- request-vote-company-list: GET /v1/request-votes, owner and administrator, read.

`tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and an indent of 2.

**Plan change of 2026-12-09 (TKT-19, third):** `backend/devops/tests/api/test_app.py` counted 43 endpoint routes and `backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` listed the old read tools only; K39 updates both to the six new routes and the three new read tools. Do not edit those files.

### <a id="k26"></a>K26: Routes and menu entries of the customer screens

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 🖥️ frontend-implementer | 6 | [K19](#k19), [K20](#k20), [K21](#k21), [K22](#k22), [K23](#k23), [K24](#k24), [K25](#k25) | [K27](#k27) |

**Files** (only this task may change them in its wave):

- `frontend/devops/src/router/routes.ts`
- `frontend/devops/src/navigation/items.ts`

**Done when:** `pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass, and every Playwright file of K01 to K06 passes against the images of `compose.e2e.yaml` (`pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/tell-the-customer e2e/lists`).

**Brief:**

Add these lazily imported routes to `frontend/devops/src/router/routes.ts`, with their `titleKey` and the role guard of `src/router/requireRole.ts` as the other devops routes use it. The paths are the ones the Playwright tests K01 to K06 open:
- `/my-requests` to MyRequestsView;
- `/shipped/:request` to ShippedView;
- `/custom-offer/:request` to CustomOfferView;
- `/requests-assistant` to RequestsAssistantView;
- `/public-requests` to PublicRequestsView;
- `/request-status` to RequestStatusListView;
- `/votes` to VotesListView.

In `src/navigation/items.ts`, add the DevOps agents menu entries My requests, Public requests, Requests assistant, Request status and Votes (D495, as the lists' Entry points say), with K10's `nav.*` keys. Keep T1.09's entries and routes.

Specifications:
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md

Interface (the tests and the code meet on it): frontend/devops/src/router/routes.ts: add these lazily imported RouteRecordRaw entries to the exported routes array (keep the others).
- {path:'/my-requests', name:'my-requests', component:()=>import('@/views/tell-the-customer/MyRequestsView.vue'), meta:{titleKey:'myRequests.title'}}
- {path:'/shipped/:request', name:'shipped', component:()=>import('@/views/tell-the-customer/ShippedView.vue'), meta:{titleKey:'shipped.title'}}
- {path:'/custom-offer/:request', name:'custom-offer', component:()=>import('@/views/tell-the-customer/CustomOfferView.vue'), meta:{titleKey:'customOffer.title'}}
- {path:'/requests-assistant', name:'requests-assistant', component:()=>import('@/views/tell-the-customer/RequestsAssistantView.vue'), meta:{titleKey:'requestsAssistant.title'}}
- {path:'/public-requests', name:'public-requests', component:()=>import('@/views/tell-the-customer/PublicRequestsView.vue'), meta:{titleKey:'publicRequests.title'}}
- {path:'/request-status', name:'request-status', component:()=>import('@/views/lists/RequestStatusListView.vue'), meta:{titleKey:'requestStatus.title'}}
- {path:'/votes', name:'votes', component:()=>import('@/views/lists/VotesListView.vue'), meta:{titleKey:'votes.title'}}
They carry no meta.roles: the integrated Playwright tests stub no GET /v1/me, and the server refuses by company and role.

src/navigation/items.ts: append these NavigationItem entries ({id, labelKey, to, icon}, icons from lucide-vue-next):
- {id:'my-requests', labelKey:'nav.myRequests', to:'/my-requests', icon:Inbox}
- {id:'public-requests', labelKey:'nav.publicRequests', to:'/public-requests', icon:ThumbsUp}
- {id:'requests-assistant', labelKey:'nav.requestsAssistant', to:'/requests-assistant', icon:Bot}
- {id:'request-status', labelKey:'nav.requestStatus', to:'/request-status', icon:ListChecks}
- {id:'votes', labelKey:'nav.votes', to:'/votes', icon:Vote}

### <a id="k37"></a>K37: READMEs of backend/devops and backend/models

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 6 | [K36](#k36) | none |

**Files** (only this task may change them in its wave):

- `backend/devops/README.md`
- `backend/devops/.graphify/graph.svg`
- `backend/devops/.graphify/GRAPH_REPORT.md`
- `backend/models/README.md`
- `backend/models/.graphify/graph.svg`
- `backend/models/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/models` print nothing.

**Brief:**

Update `backend/devops/README.md` and `backend/models/README.md` with the `readme` skill (`.claude/skills/readme/`, TKT-29). Keep their shape.

In `backend/devops/README.md`:
- **Business logic:** the customer's comment on its own request (UC-F25-14), the rating of a shipped feature (UC-F25-15), and the owner's choice on the feature-factory offer (UC-F25-16, BR-F25-10). Say that P1 records the choice and changes no status: the request already stays public as a vote (BR-F25-17), and F19 comes in P11.
- **How it works:** the new routes of the request statuses and votes, with the views, filters and facets of S-F25-L09 and S-F25-L14, and their six assistant tools (BR-F3-34). Each step links to its file.
- **Structure:** the new files, if they are listed there.

In `backend/models/README.md`, add the new models (`RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestVoteQuery`, `FactoryOffer`, `RequestVotePage`, `ReadView.OPEN_COUNTED`) where it lists its kinds.

Redraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend/models`. `backend` is a container folder and `backend/models/importers.yaml` belongs to no task: `ticket_tree.py integrate` redraws them. Invent nothing (TKT-8). Write plain British English, with no em dash.

Specifications:
- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md
- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md
- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md
- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md
- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md
- DevOps: docs/technical/operations/devops.md
- D438: docs/specs/06-decisions/technical/d438-repository-layout.md

### <a id="k27"></a>K27: READMEs of frontend/devops and frontend

| Agent | Wave | Depends on | Unblocks |
| --- | --- | --- | --- |
| 📝 doc-writer | 7 | [K26](#k26) | none |

**Files** (only this task may change them in its wave):

- `frontend/devops/README.md`
- `frontend/devops/.graphify/graph.svg`
- `frontend/devops/.graphify/GRAPH_REPORT.md`

**Done when:** `python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` prints nothing.

**Brief:**

Update `frontend/devops/README.md` with the `readme` skill (`.claude/skills/readme/`, TKT-29), keeping its shape.
- **Overview:** the five customer screens and two lists of FL-F25-05.
- **Business logic:**
  - statuses in plain words (BR-F25-09);
  - the public declined list with no company or person name, one vote per company, and studied again past the threshold (BR-F25-17);
  - the custom offer: in P1 the owner's choice is recorded with no price, and F19 comes in P11 (BR-F25-10).
- **How it works:** view, then store, then API client, then the devops v1 paths, and for the Requests assistant T1.27's A2A agent `POST /a2a/` with structured skills. Each step links to its file, with a Mermaid diagram.
- **Structure:** `src/requests`, `src/api/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/stores/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/locales/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/views/tell-the-customer`, `src/views/lists`, `src/components/requests`, `e2e/tell-the-customer` and `e2e/lists`.
- **Testing:** names the Playwright and Vitest files.

Redraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops`. `frontend` is a container folder, which `ticket_tree.py integrate` redraws: do not edit it. Invent nothing (TKT-8). Write plain British English, with no em dash.

Specifications:
- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md
- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md
- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md
- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md
- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md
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
    "brief": "Write the Playwright tests of the screen S-F25-14 My requests in `frontend/devops/e2e/tell-the-customer/my-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21). Import `test` and `expect` from `../fixtures/test` (the app scaffold of T1.09, which mirrors `frontend/backoffice/e2e/fixtures/test.ts`). Read the visible texts from the app's catalogues `frontend/devops/src/locales/{en,fr}.json`, the way `frontend/backoffice/e2e/errors/refused-call.e2e.ts` reads its texts, so the tests run in the four projects (light/dark, en/fr). Stub the devops API answers inside this file with `page.route` for the data and the system states. Take the endpoint paths from the v1 routers and OpenAPI of the devops service delivered by T1.26. If a path does not exist, report it as blocked (TKT-19) instead of inventing it.\n\nStates to cover, from the screen page and its mock-ups:\n- **Normal:** my requests with plain-words statuses: received, studied, planned, shipped, or declined with the reason.\n- **Entity states:** E-F25-09 Planned, Received and Shipped, and E-F25-01 Active, for U13 and U07.\n- **Planned:** the release is shown.\n- **Declined:** the reason and the vote are shown.\n- **Comment:** a comment sent is added.\n- **Empty:** \"No request yet\".\n- **Loading:** the frame and titles at once with placeholder rows, and the data within 1 second (D408).\n- **Error:** the D122 error pattern, with what was typed kept on screen.\n- **Read-only:** own company only.\n- **Offline:** phone viewport and `context.setOffline(true)`. The statuses stay readable, a banner says the connection is lost and the actions are disabled.\n\nA test fails if a company or person name other than the user's own shows. Name tests as sentences.\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-{empty,loading,read-only}-desktop.html, s-f25-14-my-requests-offline-phone.html, and states/u13-owner/ and states/u07-administrator/s-f25-14-my-requests-e-f25-*.html\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:\n- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};\n- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.\nHooks:\n- h1 t('myRequests.title'), shown at once.\n- One element per request with data-reference=<reference>, holding:\n  - the status label as its own element, exact text t('myRequests.status.<status>');\n  - exact t('myRequests.active') when request is null;\n  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;\n  - button t('myRequests.vote') when declined;\n  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.\n- After a send that succeeds, the row shows the text that was sent: the answer body is not read.\n- Button t('myRequests.refresh') reloads the list.\n- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).\n- Always shows the text t('myRequests.readOnly').\n- Empty: t('myRequests.empty.title').\n- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.\n- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.\n- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.\n- No other company or person name is rendered, and the page passes axe.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/my-requests.e2e.ts` lists one test per state above.",
    "interface": "frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:\n- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};\n- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.\nHooks:\n- h1 t('myRequests.title'), shown at once.\n- One element per request with data-reference=<reference>, holding:\n  - the status label as its own element, exact text t('myRequests.status.<status>');\n  - exact t('myRequests.active') when request is null;\n  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;\n  - button t('myRequests.vote') when declined;\n  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.\n- After a send that succeeds, the row shows the text that was sent: the answer body is not read.\n- Button t('myRequests.refresh') reloads the list.\n- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).\n- Always shows the text t('myRequests.readOnly').\n- Empty: t('myRequests.empty.title').\n- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.\n- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.\n- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.\n- No other company or person name is rendered, and the page passes axe.",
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
    "brief": "Write the Playwright tests of S-F25-15 Shipped in `frontend/devops/e2e/tell-the-customer/shipped.e2e.ts`, one test per state. They run against the real images of `compose.e2e.yaml` (AGENT.md, TKT-21).\n\nSet up the file as the integrated K01 file `e2e/tell-the-customer/my-requests.e2e.ts` does:\n- import `test` and `expect` from `../fixtures/test`;\n- read the texts with `textOf` of `../fixtures/texts` (catalogues `src/locales/<entity>/<name>.<lang>.json`) under `shipped.*`;\n- stub the roles as `e2e/tell-the-customer/public-requests.e2e.ts` does (GET /v1/me {roles}).\n\nThe screen's route is `/shipped/:request`. Stub these devops v1 paths with `page.route`:\n- **Notices:** `GET /v1/request-statuses/notices` answers a ListPage `{items, next_cursor, total, facets}` of notices. Each notice is `{request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at}` (T1.26).\n  - The screen shows the newest notice of kind `shipped` for `:request`, with its release, its text and the AI disclosure.\n  - A reporter's notice has `reporter` set, and a voter's has `reporter` null (UC-F25-15 2a).\n- **Rating (UC-F25-15 step 4, AC3):** `PUT /v1/request-statuses/{request}/rating` with body `{\"rating\": n}`, n from 1 to 5. It answers 200 `{request, company, rating, rated_at}`, or a 404 problem.\n  - The Rate action shows only on a reporter's notice to the owner role.\n  - A voter or an administrator sees no Rate action.\n\nStates:\n- **Normal:** the shipped notice with its release, for the reporter and for a voter.\n- **Rating:** the owner rates 1 to 5, the PUT is sent with that body, and the rating shows as saved.\n- **Entity states:** E-F25-09 Planned, Received and Shipped for U13, the status badge read from the notice's `status`.\n- **Empty:** never empty, since the screen opens from a shipped request.\n- **Loading:** placeholder rows, then the data within 1 second (D408).\n- **Error:** the D122 pattern on a problem answer.\n- **Read-only:** always read-only, apart from the rating.\n- **Offline:** phone viewport and `context.setOffline(true)`. Notices already received stay readable, a banner shows, and the rating is disabled with nothing queued.\n\nSpecifications:\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-{empty,loading,read-only}-desktop.html, s-f25-15-shipped-offline-phone.html, states/u13-owner/s-f25-15-shipped-e-f25-09-*.html\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:\n- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};\n- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;\n- roles from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('shipped.title').\n- The newest notice of kind 'shipped' for :request, in an element with data-notice=<request>, showing:\n  - its text, and t('shipped.release',{release});\n  - t('shipped.aiDisclosed') when ai_disclosed;\n  - the status label exact t('shipped.status.<status>').\n- Rating, only for the owner role on a notice whose reporter is set:\n  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');\n  - t('shipped.rating.saved') after a 200.\n  - A voter's notice (reporter null) or an administrator shows no radiogroup.\n- Read-only: the text t('shipped.readOnly').\n- No shipped notice for :request: t('shipped.notFound').\n- Loading: data-placeholder-row elements, then the notice within 1 s.\n- Error: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/shipped.e2e.ts` lists one test per state above.",
    "interface": "frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:\n- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};\n- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;\n- roles from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('shipped.title').\n- The newest notice of kind 'shipped' for :request, in an element with data-notice=<request>, showing:\n  - its text, and t('shipped.release',{release});\n  - t('shipped.aiDisclosed') when ai_disclosed;\n  - the status label exact t('shipped.status.<status>').\n- Rating, only for the owner role on a notice whose reporter is set:\n  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');\n  - t('shipped.rating.saved') after a 200.\n  - A voter's notice (reporter null) or an administrator shows no radiogroup.\n- Read-only: the text t('shipped.readOnly').\n- No shipped notice for :request: t('shipped.notFound').\n- Loading: data-placeholder-row elements, then the notice within 1 s.\n- Error: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.",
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
    "brief": "Write the Playwright tests of S-F25-16 Custom offer in `frontend/devops/e2e/tell-the-customer/custom-offer.e2e.ts`, one test per state, against the real images of `compose.e2e.yaml` (TKT-21). Set up the file as K01's `e2e/tell-the-customer/my-requests.e2e.ts`: `../fixtures/test`, `textOf` under `customOffer.*`, and the roles stubbed as `public-requests.e2e.ts` does (GET /v1/me {roles}).\n\nThe screen's route is `/custom-offer/:request`. Stub these devops v1 paths with `page.route`:\n- **Offer:** `GET /v1/request-statuses/{request}/factory-offer` (owner, administrator) answers 200 `{request, text, offered_at, factory_link, choice, chosen_at}`, `choice` null before a choice, or a 404 problem.\n- **Choice:** `POST /v1/request-statuses/{request}/factory-offer/choice` (owner) with body `{\"choice\": \"accepted\" | \"declined\"}`. It answers 201 with the offer carrying the choice, or a 409 problem when already chosen.\n- **Making the offer (U47):** `POST /v1/request-statuses/{request}/factory-offer` (maintainer) answers 201 with the list of notices written, or a 409 problem when several companies need the request (BR-F25-10).\n\nStates:\n- **Normal, U13:** the offer text with the AI disclosure. No price shows: F19's priced offer comes in P11, and a line says the feature factory gives its price when it exists.\n- **Accepted (UC-F25-16 3a, AC2):** the owner accepts. The POST is sent with `accepted`, and the screen says the choice is recorded for the feature factory (F19).\n- **Declined (3e, AC3):** the owner declines. The POST is sent with `declined`, and the screen says the request stays public as a vote, with a link to `/public-requests` (UC-F25-24, BR-F25-17).\n- **Second choice:** refused, shown with the D122 pattern (409).\n- **Entity states:** E-F25-01 Active for U13 and U47.\n- **U47:** the maintainer sees the Offer the feature factory action, which sends the POST factory-offer, and sees no Accept or Decline.\n- **Read-only:** an administrator reads the offer with no Accept or Decline. Only the owner chooses.\n- **Empty:** never empty.\n- **Loading:** placeholders, then the data within 1 second (D408).\n- **Error:** the D122 pattern.\n- **Offline:** phone. A banner shows, every action is disabled and nothing is queued.\n\nSpecifications:\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-{empty,loading,read-only}-desktop.html, s-f25-16-custom-offer-offline-phone.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-custom-offer-e-f25-01-*.html\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:\n- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;\n- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;\n- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.\nRoles come from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('customOffer.title').\n- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').\n- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').\n  - After accepted: t('customOffer.accepted').\n  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.\n- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.\n- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.\n- A 404 on the read: t('customOffer.none').\n- Loading: data-placeholder-row elements.\n- Error, a 409 included: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/custom-offer.e2e.ts` lists one test per state above.",
    "interface": "frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:\n- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;\n- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;\n- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.\nRoles come from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('customOffer.title').\n- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').\n- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').\n  - After accepted: t('customOffer.accepted').\n  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.\n- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.\n- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.\n- A 404 on the read: t('customOffer.none').\n- Loading: data-placeholder-row elements.\n- Error, a 409 included: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.",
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
    "brief": "Write the Playwright tests of S-F25-20 Requests assistant in `frontend/devops/e2e/tell-the-customer/requests-assistant.e2e.ts`, one test per state, against the real images of `compose.e2e.yaml` (TKT-21). Set up the file as K01's file: `../fixtures/test`, `textOf` under `requestsAssistant.*`, and the roles stubbed as `public-requests.e2e.ts` does.\n\nThe screen's route is `/requests-assistant`. In P1 the screen talks to T1.27's A2A agent: there is no free-text path, since the AI assistant that understands questions (F3) is P3. The user picks one of the example questions, each one skill, and gives a request number when the skill needs one.\n\nThe skills and their arguments:\n- `request-status-list` and `request-vote-list`, no argument;\n- `request-status-get`, `request-comment-list` and `request-vote-withdraw`, `{request_id}`;\n- `request-comment-add`, `{request_id, body: {text}}`;\n- `request-vote-cast`, `{body: {request_id}}`.\n\nStub `POST /a2a/` with `page.route`:\n- **Request:** JSON-RPC 2.0 `{jsonrpc: \"2.0\", id, method: \"message/send\", params: {message: {kind: \"message\", role: \"user\", messageId, contextId?, parts: [{kind: \"data\", data: {skill, arguments, confirmed}}]}}}`, with the role and company headers the app sends.\n- **Answer:** `{jsonrpc: \"2.0\", id, result: {kind: \"task\", id, contextId, status: {state, message: {parts: [{kind: \"text\", text}]}}, artifacts: [{parts: [{kind: \"data\", data: {tool, status, message, http_status, content}}]}]}}`.\n  - `state` is `completed`, `input-required` (a write waiting for confirmation), `rejected` (refused, or another company's request) or `failed`.\n- Assert each sent body's skill, arguments and `confirmed`.\n\nStates:\n- **Normal:** asking the status of a request of my company tells it in plain words from the answer's `content` (BR-F25-09).\n- **Refused (UC-F25-20 2e, AC2):** another company's request answers `rejected`, shown with the D122 pattern.\n- **Vote (3a, AC3):**\n  - `request-vote-cast` first answers `input-required`;\n  - the user confirms, and the same call is resent with `confirmed: true`;\n  - the `completed` answer shows the vote counted.\n- **Comment:** `request-comment-add`, confirmed in the same way, shows the comment added.\n- **Entity states:** E-F25-09 Planned, Received and Shipped, E-F25-14 Counted and Withdrawn, and E-F25-01 Active, for U13 and U07.\n- **Empty:** the example questions.\n- **Loading:** placeholders, then the answer within 1 second (D408).\n- **Error:** a `failed` answer or a JSON-RPC error shows the D122 pattern, with the typed question kept.\n- **Read-only:** own company only.\n- **Offline:** phone. The assistant says it is offline and the question is queued. Once the network is back, the queued call is sent and answered with a notification (D182).\n\nSpecifications:\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-{empty,loading,read-only}-desktop.html, s-f25-20-requests-assistant-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-20-requests-assistant-e-f25-*.html\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:\n- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};\n- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.\nHooks:\n- h1 t('requestsAssistant.title').\n- Empty: one button per example, named t('requestsAssistant.examples.<key>'):\n  - statusOne: request-status-get;\n  - statusAll: request-status-list;\n  - votes: request-vote-list;\n  - vote: request-vote-cast;\n  - withdraw: request-vote-withdraw;\n  - comment: request-comment-add.\n- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').\n- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.\n- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.\n- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.\n- Loading: data-placeholder-row.\n- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/requests-assistant.e2e.ts` lists one test per state above.",
    "interface": "frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:\n- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};\n- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.\nHooks:\n- h1 t('requestsAssistant.title').\n- Empty: one button per example, named t('requestsAssistant.examples.<key>'):\n  - statusOne: request-status-get;\n  - statusAll: request-status-list;\n  - votes: request-vote-list;\n  - vote: request-vote-cast;\n  - withdraw: request-vote-withdraw;\n  - comment: request-comment-add.\n- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').\n- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.\n- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.\n- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.\n- Loading: data-placeholder-row.\n- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).",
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
    "brief": "Write the Playwright tests of the screen S-F25-24 Public requests in `frontend/devops/e2e/tell-the-customer/public-requests.e2e.ts`. Use one test per state, run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).\n\nStates:\n- **Normal:** declined requests with their reason and vote count, in the columns Request, Status and reason, and Votes.\n- **Anonymised:** no company or person name appears anywhere on the page, even when the stubbed answer carries one. Assert on the page text with a stub that includes a company and a person field (BR-F25-17).\n- **Vote and withdraw:** the row actions, and the vote count changes.\n- **Studied again:** a request whose answer returns the studied status after passing the threshold (26 votes, threshold 25) reads \"studied\" in plain words.\n- **Entity states:** E-F25-09 Planned, Received, Declined and Shipped, and E-F25-14 Counted and Withdrawn, for U13 and U07.\n- **Empty:** \"No declined request\".\n- **Loading:** placeholders, then the first page within 1 second (D408).\n- **Error:** a second vote of the same company is refused, shown with the D122 pattern.\n- **Read-only:** employees read only, with no Vote or Withdraw.\n- **Offline:** phone. The list stays visible and voting is disabled, with a banner.\n\nSpecifications:\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-{empty,loading,read-only}-desktop.html, s-f25-24-public-requests-offline-phone.html, states/u13-owner/ and states/u07-administrator/s-f25-24-public-requests-e-f25-*.html\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:\n- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};\n- POST /v1/request-votes {request_id}: 201, or a 409 problem;\n- DELETE /v1/request-votes/{request}: 204.\n- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.\n- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.\nRoles come from useCurrentRolesStore (GET /v1/me).\nHooks:\n- h1 t('publicRequests.title').\n- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').\n- One row per request: its title, the status exact t('publicRequests.status.<status>'), the reason and the count.\n- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.\n- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.\n- Employee: role=status t('publicRequests.readOnly'), and no buttons.\n- Empty: t('publicRequests.empty'), and no data row.\n- Error: role=alert with the problem title, detail and code, and a button.\n- Offline: role=status t('connection.lost'), the list kept, voting disabled.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the file, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/tell-the-customer/public-requests.e2e.ts` lists one test per state above.",
    "interface": "frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:\n- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};\n- POST /v1/request-votes {request_id}: 201, or a 409 problem;\n- DELETE /v1/request-votes/{request}: 204.\n- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.\n- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.\nRoles come from useCurrentRolesStore (GET /v1/me).\nHooks:\n- h1 t('publicRequests.title').\n- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').\n- One row per request: its title, the status exact t('publicRequests.status.<status>'), the reason and the count.\n- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.\n- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.\n- Employee: role=status t('publicRequests.readOnly'), and no buttons.\n- Empty: t('publicRequests.empty'), and no data row.\n- Error: role=alert with the problem title, detail and code, and a button.\n- Offline: role=status t('connection.lost'), the list kept, voting disabled.",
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
    "brief": "Write the Playwright tests of the two aggregated lists, one file each: `frontend/devops/e2e/lists/request-status.e2e.ts` (S-F25-L09) and `frontend/devops/e2e/lists/votes.e2e.ts` (S-F25-L14). They run against the real images of `compose.e2e.yaml` (TKT-21). Import from `../fixtures/test`, read the texts from `frontend/devops/src/locales/{en,fr}.json`, and stub the devops API (T1.26 v1 paths) with `page.route`. If a path is missing, report it as blocked (TKT-19).\n\nFor each list, one test per state of its page: Loading (KPI strip, facets and table as placeholders), Listed, Filtered, No result (\"Nothing matches these filters\" with Clear filters), Empty, Selected (the bulk bar) and Error (the query failed, with Retry). Add one test on the phone viewport: the table scrolls sideways and the facets become a drawer.\n\nWhat the lists show:\n- **L09:** the columns Request and Status, the status as a plain-words badge (BR-F25-09), the facets State and Status (Planned, Received, Shipped, Declined), the KPI count, and Open going to S-F25-14.\n- **L14:** the columns Request, State (Counted, Withdrawn), Company and Date, the facets State, Request and Company, the KPI count and new this month, the saved views All, Open: Counted and Recently changed, Open going to S-F25-12, and U47 seeing only their own records.\n\nPerformance test (D408): the first page of each list shows within 1 second, measured from navigation to the first row visible.\n\nSpecifications:\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html and lists/s-f25-l14-votes-*.html\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n\nInterface (the tests and the code meet on it): S-F25-L09: frontend/devops/src/views/lists/RequestStatusListView.vue, default export. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, ErrorMessage) the way views/shared/AggregatedList.vue does, without AggregatedList itself. Data: GET /v1/request-statuses?limit=50[&cursor&view&state&status] answers {items:[{reference, request, state, status}], next_cursor, total, facets:{state, status}}. Hooks:\n- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');\n- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '<t(requestStatus.status.<v>)> <count>';\n- both regions and the table are aria-busy='true' while loading;\n- columnheaders t('requestStatus.column.request'|'status');\n- each row has a checkbox, the exact t('requestStatus.status.<status>'), and a link named from t('lists.open') to /my-requests;\n- empty: t('requestStatus.empty').\n\nS-F25-L14: src/views/lists/VotesListView.vue. Route /votes, name 'votes'. Data: GET /v1/request-votes?limit=50[&cursor&view&state&request&company] answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked. Hooks:\n- the KPI strip also shows new_this_month and t('votes.kpi.newThisMonth');\n- groups t('votes.facet.*'), and the state label t('votes.state.<v>');\n- columnheaders t('votes.column.request'|'state'|'company'|'date');\n- Open goes to /approvals;\n- the view t('votes.view.openCounted') sends open-counted;\n- empty: t('votes.empty').\n\nBoth lists:\n- role=status t('lists.resultCount',{shown,total});\n- a chip t('lists.removeFilter',{filter}), and t('lists.noResult') with t('lists.clearFilters');\n- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- a 'View: <label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');\n- the first request has no cursor;\n- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape.",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on both files, and `pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts --list e2e/lists/request-status.e2e.ts e2e/lists/votes.e2e.ts` lists one test per state above.",
    "interface": "S-F25-L09: frontend/devops/src/views/lists/RequestStatusListView.vue, default export. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, ErrorMessage) the way views/shared/AggregatedList.vue does, without AggregatedList itself. Data: GET /v1/request-statuses?limit=50[&cursor&view&state&status] answers {items:[{reference, request, state, status}], next_cursor, total, facets:{state, status}}. Hooks:\n- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');\n- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '<t(requestStatus.status.<v>)> <count>';\n- both regions and the table are aria-busy='true' while loading;\n- columnheaders t('requestStatus.column.request'|'status');\n- each row has a checkbox, the exact t('requestStatus.status.<status>'), and a link named from t('lists.open') to /my-requests;\n- empty: t('requestStatus.empty').\n\nS-F25-L14: src/views/lists/VotesListView.vue. Route /votes, name 'votes'. Data: GET /v1/request-votes?limit=50[&cursor&view&state&request&company] answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked. Hooks:\n- the KPI strip also shows new_this_month and t('votes.kpi.newThisMonth');\n- groups t('votes.facet.*'), and the state label t('votes.state.<v>');\n- columnheaders t('votes.column.request'|'state'|'company'|'date');\n- Open goes to /approvals;\n- the view t('votes.view.openCounted') sends open-counted;\n- empty: t('votes.empty').\n\nBoth lists:\n- role=status t('lists.resultCount',{shown,total});\n- a chip t('lists.removeFilter',{filter}), and t('lists.noResult') with t('lists.clearFilters');\n- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- a 'View: <label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');\n- the first request has no cursor;\n- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape.",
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
    "brief": "Write Vitest tests in `frontend/devops/tests/`, on the pattern of `frontend/backoffice/tests/`. The modules they test come in K09.\n\n1. `tests/requests/plainStatus.spec.ts` tests `plainStatus(status, reason?)` of `src/requests/plainStatus.ts`. It returns the catalogue key and parameters of the plain words of BR-F25-09: `requests.status.received`, `requests.status.studied`, `requests.status.planned` (with the release), `requests.status.shipped` (with the release), and `requests.status.declined` with the reason. A declined status without a reason is refused (it throws). Use `it.each` over the cases.\n2. `tests/requests/publicRequest.spec.ts` tests `toPublicRequest(raw)` of `src/requests/publicRequest.ts`. It keeps only the request title, the status, the reason and the vote count, and drops every other field, such as a company, a person, an email or a reporter, whatever the server sent (BR-F25-17: never a company or person name).\n3. `tests/components/requests/RequestStatusBadge.spec.ts` mounts `src/components/requests/RequestStatusBadge.vue` with the app's helpers (as `frontend/backoffice/tests/helpers/mountComponent.ts`). The badge shows the state as text, not by colour alone (the screen pages, Accessibility), in en and fr.\n\nSpecifications:\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record<string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record<string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the three files, and `pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` fails only because the modules under test do not exist yet.",
    "interface": "frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record<string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record<string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).",
    "wave": 1
  },
  {
    "id": "K08",
    "title": "Vitest tests of the tell-the-customer API clients and stores",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "frontend/devops/tests/api/shared/standInRequests.ts",
      "frontend/devops/tests/api/requestStatus/requestStatusClient.test.ts",
      "frontend/devops/tests/api/requestVote/requestVoteClient.test.ts",
      "frontend/devops/tests/api/factoryOffer/factoryOfferClient.test.ts",
      "frontend/devops/tests/api/requestsAssistant/requestsAssistantClient.test.ts",
      "frontend/devops/tests/stores/requestStatus/requestStatus.spec.ts",
      "frontend/devops/tests/stores/requestVote/requestVote.spec.ts",
      "frontend/devops/tests/stores/factoryOffer/factoryOffer.spec.ts",
      "frontend/devops/tests/stores/requestsAssistant/requestsAssistant.spec.ts"
    ],
    "brief": "Write the Vitest tests of the data access of the five screens and two lists, before the code (TKT-4). Pin the modules of the interface.\n\nUse no mocks. Write `tests/api/shared/standInRequests.ts`, a real local HTTP server on the pattern of `tests/api/shared/standInDevops.ts`. It answers the devops paths of the interface (T1.26, the paths T1.35 adds, and T1.27's `POST /a2a/`) and returns a D122 problem on demand.\n\nAPI clients (built in K11 to K14):\n- **requestStatus:** the statuses list (first page of 50, with `view`, `state` and `status`), one status, the notices, the comments listed and added, and the rating sent. Snake-case wire fields are mapped to camelCase.\n- **requestVote:**\n  - the public list goes through `toPublicRequest`, so no company or person is kept;\n  - vote, withdraw, and a second vote refused with the 409 problem error;\n  - the company's votes with views, filters, facets and `newThisMonth`.\n- **factoryOffer:** the offer read, the choice sent, the 409 of a second choice, and the maintainer's offer.\n- **requestsAssistant:**\n  - the JSON-RPC body built from the call;\n  - the answer's state, text and outcome read back;\n  - `rejected` for another company's request, and a JSON-RPC error rejecting.\n- **Retries:** every client retries once on a network failure or a 5xx, never on a 4xx.\n\nPinia stores (built in K15 to K18):\n- **requestStatus:**\n  - the phases loading, loaded, empty and error, and the last page kept on error and offline;\n  - a comment added on success, with the draft kept on error;\n  - the rating saved, and writes refused offline.\n- **requestVote:** the vote count updated, a refused second vote kept as the error, no company or person in the public rows, and the votes page with `newThisMonth`.\n- **factoryOffer:** the choice recorded once, and every action refused offline.\n- **requestsAssistant:**\n  - a write waits for confirmation, then is resent with `confirmed: true`;\n  - a question asked offline is queued, then sent by `flush` once online;\n  - the typed draft is kept on error.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops run lint` passes on the nine files, and `pnpm --filter ./frontend/devops exec vitest run tests/api/requestStatus tests/api/requestVote tests/api/factoryOffer tests/api/requestsAssistant tests/stores/requestStatus tests/stores/requestVote tests/stores/factoryOffer tests/stores/requestsAssistant` fails only on the client and store modules of the interface that do not exist yet.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 1
  },
  {
    "id": "K28",
    "title": "Tests of the erp_models models of comments, ratings, the offer choice, the factory offer and the company votes",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/models/tests/records/request/comment/test_comment.py",
      "backend/models/tests/records/request/rating/test_rating.py",
      "backend/models/tests/records/request/offer_choice/test_offer_choice.py",
      "backend/models/tests/records/request/offer_choice/test_enums.py",
      "backend/models/tests/schema/requests/request/comment_posting/test_comment_posting.py",
      "backend/models/tests/schema/requests/request/rating_giving/test_rating_giving.py",
      "backend/models/tests/schema/requests/request/offer_choosing/test_offer_choosing.py",
      "backend/models/tests/schema/requests/request/status_query/test_status_query.py",
      "backend/models/tests/schema/requests/request/vote_query/test_vote_query.py",
      "backend/models/tests/schema/responses/request/factory_offer/test_factory_offer.py",
      "backend/models/tests/schema/responses/request/vote_page/test_vote_page.py",
      "backend/models/tests/schema/requests/github/read/test_enums.py",
      "backend/models/tests/configuration/request/status_config/test_status_config.py"
    ],
    "brief": "Write the pytest tests of the erp_models models that the new devops paths of T1.35 need, before the code (TKT-4). Follow `AGENT.md`, Tests: each new model gets one `Test<Model>` class with the six tests `test_defaults`, `test_full_valid_construction`, `test_none_becomes_the_default`, `test_rejects_bad_values`, `test_rejects_unknown_keys` and `test_round_trip`. Each `enums.py` gets a `test_enums.py` with one `TestEnums` class. Use `pytest.raises` on the precise exception of the interface, `pytest.mark.parametrize` for the cases of one behaviour, no mocks and no docstrings. Write the new files and extend the three existing ones: `test_status_query.py` (the new `view`, `state` and `status` fields and `filters`), `read/test_enums.py` (`ReadView.OPEN_COUNTED`) and `test_status_config.py` (the three new paths, their defaults and their distinctness). Model each new class on the existing tests of `RequestVote` (`backend/models/tests/records/request/vote/test_vote.py`) and `RequestFilter` (`backend/models/tests/schema/requests/request/filter/test_filter.py`).\n\nWhat the models hold:\n- a customer's comment on its request (UC-F25-14 step 4, AC3);\n- its rating of a shipped feature, 1 to 5 (UC-F25-15 step 4, AC3);\n- its choice on the feature-factory offer, accepted or declined (UC-F25-16 step 3);\n- the offer as the owner reads it, with no price: F19's priced offer is P11;\n- the query and the page of the company's own votes (S-F25-L14, E-F25-14).\n\nThe bounds 2000 characters and 1 to 5 are assumptions of this plan (TKT-8). Test them through the `ClassVar`s, never through literals.\n\nDone means the files load (`uv run --all-packages pytest --collect-only -q <files>`). The only expected failure is the import of the models not written yet, which you report.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md\n\nInterface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "done_when": "`uv run --all-packages pytest --collect-only -q` on the thirteen files fails only on imports of the models of the interface not written yet; `uv run ruff check backend/models/tests` passes on them.",
    "interface": "Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "wave": 1
  },
  {
    "id": "K29",
    "title": "Tests of the storage of comments, ratings, offer choices and the company's vote lines",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/storage/request/status/conftest.py",
      "backend/devops/tests/storage/request/status/test_customer_records.py",
      "backend/devops/tests/storage/request/vote/test_company_lines.py"
    ],
    "brief": "Write the pytest tests of the storage layer of `backend/devops` for the new records of T1.35, before the code (TKT-4). They are on `RequestStatusRepository` (`storage/request/status.py`), which already keeps the statuses, notices and webhooks of E-F25-09, and on `RequestVoteRepository` (`storage/request/vote.py`, E-F25-14).\n\nTest these behaviours:\n- **Comments:** a comment is appended, and only that company's comments on that request are listed, oldest first.\n- **Ratings:** the last rating of a company on a request is the one read.\n- **Offer choices:** the first choice line of a company on a request is the one read.\n- **Defaults:** a path left `None` is the file of its `ClassVar` name beside `statuses_path`.\n- **Unreadable lines:** a line that does not validate raises the new `SERequest*RecordUnreadableError` of the interface.\n- **Vote lines:** `list_lines` gives the last line, counted or withdrawn, of one company on each request, and nothing of another company.\n\nExtend `tests/storage/request/status/conftest.py` with a repository built with the three new paths in `tmp_path`, keeping its existing fixture.\n\nFollow `AGENT.md`, Tests: one `Test<Subject>` class per file, tests named as sentences, real files under `tmp_path` and no mocks. The folder `tests/storage/request/status/` holds 4 test files: add only `test_customer_records.py` there.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md\n- Design: docs/technical/architecture/service-and-repository-layers.md\n\nInterface (the tests and the code meet on it): `backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):\n- `COMMENTS_FILE: ClassVar[str] = \"request-comments.jsonl\"`, `RATINGS_FILE: ClassVar[str] = \"request-ratings.jsonl\"`, `OFFER_CHOICES_FILE: ClassVar[str] = \"request-offer-choices.jsonl\"`.\n- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).\n- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.\n- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.\n- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.\n- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.\n- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.\n- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.\n- Raises:\n  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.\n  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.\n\n`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:\n- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.\n\nModels: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).",
    "done_when": "`uv run --all-packages pytest --collect-only -q` on the three files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/storage/request` passes.",
    "interface": "`backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):\n- `COMMENTS_FILE: ClassVar[str] = \"request-comments.jsonl\"`, `RATINGS_FILE: ClassVar[str] = \"request-ratings.jsonl\"`, `OFFER_CHOICES_FILE: ClassVar[str] = \"request-offer-choices.jsonl\"`.\n- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).\n- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.\n- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.\n- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.\n- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.\n- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.\n- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.\n- Raises:\n  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.\n  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.\n\n`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:\n- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.\n\nModels: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).",
    "wave": 1
  },
  {
    "id": "K30",
    "title": "Tests of the service rules of comments, ratings, the offer choice and the request and vote lists",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/status/conftest.py",
      "backend/devops/tests/service/request/status/customer/conftest.py",
      "backend/devops/tests/service/request/status/customer/test_comments.py",
      "backend/devops/tests/service/request/status/customer/test_ratings.py",
      "backend/devops/tests/service/request/status/customer/test_factory_offer_choice.py",
      "backend/devops/tests/service/request/status/customer/test_list_views_and_filters.py",
      "backend/devops/tests/service/request/vote/company/test_company_list.py",
      "backend/devops/tests/service/request/vote/company/test_list.py"
    ],
    "brief": "Write the pytest tests of the service rules of T1.35 in `backend/devops`, before the code (TKT-4).\n\n`RequestStatusService` (`service/request/status.py`):\n- **Comment (UC-F25-14 AC3):** a comment on a request the company reported is added and listed. Another company's request is refused with `SEReadNotFoundError`, as `get_own` refuses it.\n- **Rating (UC-F25-15 AC3):** a rating of a shipped request is saved, and a later one replaces it. A request that is not shipped is refused with `SERequestStatusNotShippedError`, and another company's with `SEReadNotFoundError`.\n- **Offer (UC-F25-16):** the offer reads back from the company's factory-offer notice, with no price and `factory_link` None. Accepted and declined are each recorded once, and a second choice is refused with `SERequestStatusOfferChoiceMadeError`. Neither choice changes the request's status, which stays declined and so in the public list (BR-F25-17). A request without an offer is refused with `SEReadNotFoundError`.\n- **Request list (S-F25-L09):** the views `all` and `recently-changed` and the filters `state` and `status`. Each row carries `state` equal to `status`, and the facets `state` and `status` count the filtered rows. An unknown view raises `SEReadInvalidViewError`.\n\n`RequestVoteService.list_company` (`service/request/vote.py`, S-F25-L14):\n- only the caller's company lines, counted and withdrawn, as rows `{request, state, company, date}`;\n- the views `all`, `open-counted` and `recently-changed`, and the filters `state`, `request` and `company`, compared as text;\n- the facets, and `new_this_month` from the service's clock.\n\nSet up the tests:\n- Seed through the existing helpers of `tests/service/request/status/seeding/` and `tests/service/request/vote/support/`, and through `offer_factory` for the offer.\n- Give the services a fixed clock.\n- Extend `tests/service/request/status/conftest.py` so that its repository gets the three new paths in `tmp_path`.\n\nThe folders `tests/service/request/status/` and `tests/service/request/vote/` already hold 5 test files each, so the new tests go in the sub-folders `customer/` and `company/` (AGENT.md, at most five files). One `Test<Subject>` class per file, tests named as sentences, no mocks.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md\n\nInterface (the tests and the code meet on it): `backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"status\")`.\n- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.\n- `async def list(self, query: RequestStatusQuery) -> ListPage`:\n  - the company's requests, each row a `RequestStatusItem.model_dump(mode=\"json\")` plus `\"state\"` equal to `\"status\"`;\n  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;\n  - `query.filters` compared as text, and the facets counted on the filtered rows;\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.\n- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.\n- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.\n- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:\n  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;\n  - plus the company's `RequestOfferChoice` when made;\n  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.\n- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:\n  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;\n  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;\n  - changes no status and writes no F19 link in P1.\n- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.\n\n`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"request\", \"company\")`.\n- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:\n  - the rows of `votes.list_lines(query.company)` as `{\"request\": int, \"state\": str, \"company\": str, \"date\": \"YYYY-MM-DD\"}`, the date being `voted_at`'s date in UTC;\n  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;\n  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n\nModels from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).",
    "done_when": "`uv run --all-packages pytest --collect-only -q` on the seven files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/service/request` passes.",
    "interface": "`backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"status\")`.\n- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.\n- `async def list(self, query: RequestStatusQuery) -> ListPage`:\n  - the company's requests, each row a `RequestStatusItem.model_dump(mode=\"json\")` plus `\"state\"` equal to `\"status\"`;\n  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;\n  - `query.filters` compared as text, and the facets counted on the filtered rows;\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.\n- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.\n- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.\n- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:\n  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;\n  - plus the company's `RequestOfferChoice` when made;\n  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.\n- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:\n  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;\n  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;\n  - changes no status and writes no F19 link in P1.\n- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.\n\n`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"request\", \"company\")`.\n- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:\n  - the rows of `votes.list_lines(query.company)` as `{\"request\": int, \"state\": str, \"company\": str, \"date\": \"YYYY-MM-DD\"}`, the date being `voted_at`'s date in UTC;\n  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;\n  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n\nModels from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).",
    "wave": 1
  },
  {
    "id": "K31",
    "title": "Tests of the new request-status and vote endpoints and of their assistant tools",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/v1/request/status/conftest.py",
      "backend/devops/tests/api/v1/request/status/customer/conftest.py",
      "backend/devops/tests/api/v1/request/status/customer/test_comments.py",
      "backend/devops/tests/api/v1/request/status/customer/test_rating.py",
      "backend/devops/tests/api/v1/request/status/customer/test_factory_offer_choice.py",
      "backend/devops/tests/api/v1/request/status/customer/test_list_filters.py",
      "backend/devops/tests/api/v1/request/vote/conftest.py",
      "backend/devops/tests/api/v1/request/vote/test_company_votes.py",
      "backend/devops/tests/api/tool_runner/test_tool_runner_catalog.py",
      "backend/devops/tests/api/v1/request/status/opener.py"
    ],
    "brief": "Write the pytest tests of the api layer of T1.35 in `backend/devops`, before the code (TKT-4). Model them on `tests/api/v1/request/status/test_reads.py`, `test_factory_offer.py` and `tests/api/v1/request/vote/test_votes.py`. Use the same application, role and company headers, and the same D122 problem bodies.\n\nTest each route of the interface:\n- **Roles:** the roles it lets in and refuses (403).\n- **Answers:** its status code and body.\n- **Errors:**\n  - 404 for another company's request (UC-F25-20 2e: refused);\n  - 409 for a rating of a request that is not shipped, and for a second offer choice;\n  - 422 for a bad body, view or cursor.\n- **Comment (UC-F25-14 AC3):** a comment sent is added and listed.\n- **Rating (UC-F25-15 AC3):** a rating is saved.\n- **Offer (UC-F25-16):** the offer reads with `choice` None and no price. `accepted` and `declined` are recorded, and declined leaves the request in `GET /v1/request-votes/public` (AC3, BR-F25-17).\n- **Request list (S-F25-L09):** `GET /v1/request-statuses` with `view`, `state` and `status` returns rows carrying `state` and the facets `state` and `status`.\n- **Company votes (S-F25-L14):** `GET /v1/request-votes` returns only the caller company's lines, with `new_this_month` and the views `all`, `open-counted` and `recently-changed`.\n\nIn `tests/api/tool_runner/test_tool_runner_catalog.py`, add the six new tools of the interface to `PINNED`. Keep `EXCLUDED` as it is: every new operation must be exactly one tool (BR-F3-34, T1.27).\n\nAdjust the two conftests only as the new configuration paths need, keeping their fixtures. The folder `tests/api/v1/request/status/` already holds 4 Python files, so the new status tests go in `customer/`. One `Test<Subject>` class per file, tests named as sentences, no mocks.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Roadmap (T1.26, T1.27, F19 in P11): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n\nInterface (the tests and the code meet on it): `backend/devops/src/erp_devops/api/v1/request/status.py`, `class RequestStatusRouter` (PREFIX `/v1/request-statuses`; `READERS` = owner, administrator; `OFFERERS` = maintainer, as today):\n- `RATERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`, `CHOOSERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`.\n- `router` serves ten routes, the five existing ones unchanged but for `GET /v1/request-statuses`:\n  - `GET /v1/request-statuses` (READERS): query `cursor`, `limit` (1 to 50, default 50), `view` (`all`, `recently-changed`), `state`, `status`. Answers 200 `ListPage`: rows carrying `state`, facets `state` and `status`; 422 problem on a bad view or cursor.\n  - `GET /v1/request-statuses/{request_id}/comments` (READERS): 200, a JSON list of `RequestComment`; 404 problem when the company did not report the request.\n  - `POST /v1/request-statuses/{request_id}/comments` (READERS): body `CommentPosting` `{\"text\": str}`. Answers 201 `RequestComment`; 404; 422 problem on a bad body.\n  - `PUT /v1/request-statuses/{request_id}/rating` (RATERS): body `RatingGiving` `{\"rating\": 1..5}`. Answers 200 `RequestRating`; 404; 409 problem when not shipped; 422.\n  - `GET /v1/request-statuses/{request_id}/factory-offer` (READERS): 200 `FactoryOffer`; 404.\n  - `POST /v1/request-statuses/{request_id}/factory-offer/choice` (CHOOSERS): body `OfferChoosing` `{\"choice\": \"accepted\" | \"declined\"}`. Answers 201 `FactoryOffer` with the choice; 404; 409 problem when already chosen; 422.\n- Endpoints:\n  - `async def statuses(self, company, cursor, limit, view: Optional[str], state: Optional[str], status: Optional[str]) -> ListPage`;\n  - `async def list_comments(self, company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1)]) -> List[Dict[str, JsonValue]]`;\n  - `async def add_comment(self, company, request_id, payload: CommentPosting) -> JSONResponse`;\n  - `async def rate(self, company, request_id, payload: RatingGiving) -> RequestRating`;\n  - `async def factory_offer(self, company, request_id) -> FactoryOffer`;\n  - `async def choose_factory_offer(self, company, request_id, payload: OfferChoosing) -> JSONResponse`.\n\n`backend/devops/src/erp_devops/api/v1/request/vote.py`, `class RequestVoteRouter`:\n- `GET /v1/request-votes` (VOTERS): query `cursor`, `limit`, `view` (`all`, `open-counted`, `recently-changed`), `state`, `request`, `company`. Answers 200 `RequestVotePage`, the caller company's lines only.\n- `async def company_votes(self, company: Annotated[str, Depends(get_company)], cursor, limit, view: Optional[str], state: Optional[str], request: Optional[str], voter: Annotated[Optional[str], Query(alias=\"company\")] = None) -> RequestVotePage`.\n\n`backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`:\n- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`.\n- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base of `RequestStatusQuery`'s exceptions join `INVALID_REQUESTS` (422).\n\n`backend/devops/conf/catalogs/assistant-tools.yaml` gains six tools (excluded unchanged):\n| name | method | path | roles | effect |\n| --- | --- | --- | --- | --- |\n| `request-comment-list` | GET | `/v1/request-statuses/{request_id}/comments` | owner, administrator | read |\n| `request-comment-add` | POST | `/v1/request-statuses/{request_id}/comments` | owner, administrator | write |\n| `request-rating-give` | PUT | `/v1/request-statuses/{request_id}/rating` | owner | write |\n| `request-factory-offer-get` | GET | `/v1/request-statuses/{request_id}/factory-offer` | owner, administrator | read |\n| `request-factory-offer-choose` | POST | `/v1/request-statuses/{request_id}/factory-offer/choice` | owner | write |\n| `request-vote-company-list` | GET | `/v1/request-votes` | owner, administrator | read |\n\n`backend/devops/tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and a two-space indent.",
    "done_when": "`uv run --all-packages pytest --collect-only -q` on the nine files fails only on imports or names of the interface not written yet; `uv run ruff check backend/devops/tests/api` passes.",
    "interface": "`backend/devops/src/erp_devops/api/v1/request/status.py`, `class RequestStatusRouter` (PREFIX `/v1/request-statuses`; `READERS` = owner, administrator; `OFFERERS` = maintainer, as today):\n- `RATERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`, `CHOOSERS: ClassVar[Tuple[str, ...]] = (RoleGuard.OWNER,)`.\n- `router` serves ten routes, the five existing ones unchanged but for `GET /v1/request-statuses`:\n  - `GET /v1/request-statuses` (READERS): query `cursor`, `limit` (1 to 50, default 50), `view` (`all`, `recently-changed`), `state`, `status`. Answers 200 `ListPage`: rows carrying `state`, facets `state` and `status`; 422 problem on a bad view or cursor.\n  - `GET /v1/request-statuses/{request_id}/comments` (READERS): 200, a JSON list of `RequestComment`; 404 problem when the company did not report the request.\n  - `POST /v1/request-statuses/{request_id}/comments` (READERS): body `CommentPosting` `{\"text\": str}`. Answers 201 `RequestComment`; 404; 422 problem on a bad body.\n  - `PUT /v1/request-statuses/{request_id}/rating` (RATERS): body `RatingGiving` `{\"rating\": 1..5}`. Answers 200 `RequestRating`; 404; 409 problem when not shipped; 422.\n  - `GET /v1/request-statuses/{request_id}/factory-offer` (READERS): 200 `FactoryOffer`; 404.\n  - `POST /v1/request-statuses/{request_id}/factory-offer/choice` (CHOOSERS): body `OfferChoosing` `{\"choice\": \"accepted\" | \"declined\"}`. Answers 201 `FactoryOffer` with the choice; 404; 409 problem when already chosen; 422.\n- Endpoints:\n  - `async def statuses(self, company, cursor, limit, view: Optional[str], state: Optional[str], status: Optional[str]) -> ListPage`;\n  - `async def list_comments(self, company: Annotated[str, Depends(get_company)], request_id: Annotated[int, Path(ge=1)]) -> List[Dict[str, JsonValue]]`;\n  - `async def add_comment(self, company, request_id, payload: CommentPosting) -> JSONResponse`;\n  - `async def rate(self, company, request_id, payload: RatingGiving) -> RequestRating`;\n  - `async def factory_offer(self, company, request_id) -> FactoryOffer`;\n  - `async def choose_factory_offer(self, company, request_id, payload: OfferChoosing) -> JSONResponse`.\n\n`backend/devops/src/erp_devops/api/v1/request/vote.py`, `class RequestVoteRouter`:\n- `GET /v1/request-votes` (VOTERS): query `cursor`, `limit`, `view` (`all`, `open-counted`, `recently-changed`), `state`, `request`, `company`. Answers 200 `RequestVotePage`, the caller company's lines only.\n- `async def company_votes(self, company: Annotated[str, Depends(get_company)], cursor, limit, view: Optional[str], state: Optional[str], request: Optional[str], voter: Annotated[Optional[str], Query(alias=\"company\")] = None) -> RequestVotePage`.\n\n`backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`:\n- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`.\n- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base of `RequestStatusQuery`'s exceptions join `INVALID_REQUESTS` (422).\n\n`backend/devops/conf/catalogs/assistant-tools.yaml` gains six tools (excluded unchanged):\n| name | method | path | roles | effect |\n| --- | --- | --- | --- | --- |\n| `request-comment-list` | GET | `/v1/request-statuses/{request_id}/comments` | owner, administrator | read |\n| `request-comment-add` | POST | `/v1/request-statuses/{request_id}/comments` | owner, administrator | write |\n| `request-rating-give` | PUT | `/v1/request-statuses/{request_id}/rating` | owner | write |\n| `request-factory-offer-get` | GET | `/v1/request-statuses/{request_id}/factory-offer` | owner, administrator | read |\n| `request-factory-offer-choose` | POST | `/v1/request-statuses/{request_id}/factory-offer/choice` | owner | write |\n| `request-vote-company-list` | GET | `/v1/request-votes` | owner, administrator | read |\n\n`backend/devops/tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and a two-space indent.",
    "wave": 1
  },
  {
    "id": "K38",
    "title": "Test of the customer's request list with the state of each row",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/service/request/status/test_reads.py"
    ],
    "brief": "Update `backend/devops/tests/service/request/status/test_reads.py` (T1.26) to T1.35's request rows, before K35 changes the service (TKT-4). `test_a_customer_lists_only_its_own_requests_with_their_last_status` expects rows without a `state` key, but each row of the customer's request list now carries `state` equal to `status` (S-F25-L09, K35's interface). Add `\"state\": \"planned\"` to the first expected row and `\"state\": \"received\"` to the second, and change nothing else: every other test of the file keeps its expectations.\n\nInterface (the tests and the code meet on it): Each row of `RequestStatusService`'s customer request list carries `state`, equal to its `status` (K35).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/service/request/status/test_reads.py` collects; `uv run ruff check backend/devops/tests/service/request/status/test_reads.py` passes; the two expected rows carry `state`.",
    "interface": "Each row of `RequestStatusService`'s customer request list carries `state`, equal to its `status` (K35).",
    "wave": 1
  },
  {
    "id": "K39",
    "title": "Tests of the route count and the read tools of the assistant",
    "agent": "test-writer",
    "depends_on": [],
    "files": [
      "backend/devops/tests/api/test_app.py",
      "backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py"
    ],
    "brief": "Update two tests (T1.26) to T1.35's endpoints, before K36 adds them (TKT-4). In `backend/devops/tests/api/test_app.py`, `test_every_endpoint_function_is_a_coroutine_function` asserts `len(routes) == 43`: the application now has 49 endpoint routes, the 43 old ones plus K36's six (the comments GET and POST, the rating PUT, the factory-offer GET, the factory-offer choice POST and the company votes GET), so assert 49. In `backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py`, add `\"request-comment-list\"`, `\"request-factory-offer-get\"` and `\"request-vote-company-list\"` to `READ_TOOLS`, the three tools `conf/catalogs/assistant-tools.yaml` defines with the effect read (K36). Change nothing else.\n\nInterface (the tests and the code meet on it): The devops application serves 49 endpoint routes, and the assistant's read tools add `request-comment-list`, `request-factory-offer-get` and `request-vote-company-list` (K36).",
    "done_when": "`uv run --all-packages pytest --collect-only -q backend/devops/tests/api/test_app.py backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` collects; `uv run ruff check backend/devops/tests/api/test_app.py backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` passes; the count is 49 and `READ_TOOLS` holds the three new names.",
    "interface": "The devops application serves 49 endpoint routes, and the assistant's read tools add `request-comment-list`, `request-factory-offer-get` and `request-vote-company-list` (K36).",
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
    "brief": "Write the request rules of the customer screens in `frontend/devops`, until the tests of K07 pass.\n- **`src/requests/requestTypes.ts`:** the shared types of the interface. The API clients K11 to K14 import them.\n- **`src/requests/plainStatus.ts`:** returns the catalogue key and parameters of each status in plain words (BR-F25-09), under `requests.status.*` as K07 names them. Declined needs its reason.\n- **`src/requests/publicRequest.ts`:** `toPublicRequest` keeps only the title, status, reason and vote count, so that no company or person name reaches the public list (BR-F25-17). The fields come from `GET /v1/request-votes/public` (T1.26) and K05's stub.\n- **`src/components/requests/RequestStatusBadge.vue`:** the state as text, with the tokens of `@simpleerp/tokens` (D407), from `plainStatus`.\n\nVue 3 with TypeScript, the `@simpleerp` packages only. Do not touch the locales: K10 owns them.\n\nSpecifications:\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record<string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record<string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/requests tests/components/requests` passes, and `pnpm --filter ./frontend/devops run lint` and `pnpm --filter ./frontend/devops run typecheck` pass.",
    "interface": "frontend/devops/src/requests/requestTypes.ts: export type RequestState = 'received'|'studied'|'planned'|'shipped'|'declined'; export type VoteState = 'counted'|'withdrawn'; export interface PublicRequest { title: string; status: RequestState; reason: string|null; votes: number }. src/requests/plainStatus.ts: export function plainStatus(status: string, detail?: string|null): { key: string; params: Record<string, string> }. key is `requests.status.${status}`; detail is the release for planned and shipped (params {release: detail}, or {} with no detail), the reason for declined (params {reason: detail}); received and studied give {}. It throws an Error for declined with a missing or blank reason. src/requests/publicRequest.ts: export function toPublicRequest(raw: Record<string, unknown>): PublicRequest, an object with exactly the keys title, status, reason and votes, every other field (company, person, email, reporter, company_id...) dropped. src/components/requests/RequestStatusBadge.vue: default export, props { status: RequestState; release?: string|null; reason?: string|null }. It renders the text of plainStatus's key and params through the app i18n (createDevopsI18n(locale) of src/i18n/createDevopsI18n.ts, installed as a plugin): it contains the release of planned and shipped and the reason of declined, reads differently in en and fr, and never shows a raw catalogue key (requests.status.* of K10).",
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
      "frontend/devops/src/locales/requestStatus/requestStatus.en.json",
      "frontend/devops/src/locales/requestStatus/requestStatus.fr.json",
      "frontend/devops/src/locales/requestVote/requestVote.en.json",
      "frontend/devops/src/locales/requestVote/requestVote.fr.json",
      "frontend/devops/src/locales/factoryOffer/factoryOffer.en.json",
      "frontend/devops/src/locales/factoryOffer/factoryOffer.fr.json",
      "frontend/devops/src/locales/requestsAssistant/requestsAssistant.en.json",
      "frontend/devops/src/locales/requestsAssistant/requestsAssistant.fr.json"
    ],
    "brief": "Write the en and fr catalogues of the five screens and two lists. Use the app's per-entity catalogue layout `src/locales/<entity>/<name>.<lang>.json` (D580), merged as the loader of `e2e/fixtures/texts.ts` and the existing catalogues (`src/locales/triages/triages.en.json`) show. Every key the Playwright files K01 to K06 and the Vitest files K07 read must resolve:\n- **`requestStatus/`:** `requests.status.*` (K07: received, studied, planned with the release, shipped with the release, declined with the reason, BR-F25-09), `myRequests.*` (K01), `shipped.*` (K02: the notice, the AI disclosure, the rating 1 to 5) and `requestStatus.*` (K06, S-F25-L09);\n- **`requestVote/`:** `publicRequests.*` (K05) and `votes.*` (K06, S-F25-L14, `view.openCounted` included);\n- **`factoryOffer/`:** `customOffer.*` (K03).\n  - It includes the line saying the feature factory gives its price when it exists (F19, P11).\n  - It includes the accepted line (the choice recorded for the feature factory) and the declined line (the request stays public as a vote).\n- **`requestsAssistant/`:** `requestsAssistant.*` (K04): the example questions under `requestsAssistant.examples.*`, the confirmation, the offline message, the queued question and its notification.\n- **The `nav.*` keys** of the menu entries of K26, in the file of their entity.\n\nThe shared `lists.*` and `connection.*` keys already live in `src/locales/lists/` and `src/locales/shared/`. If one that a test reads is missing, report it blocked (TKT-19) rather than edit those files. Each key exists in both languages. Write plain British English and plain French, with no em dash, following the screen pages and mock-ups.\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/\n\nEvery view renders the status label with its own screen's key as an exact-text element: myRequests.status.*, publicRequests.status.*, requestStatus.status.* and votes.state.*. It does not use RequestStatusBadge (requests.status.* with its params) there, since the tests match `{ exact: true }`. K10 must write every key named in these interfaces. Read the interfaces of K19 to K26 with `python3 .claude/scripts/tickets/plan.py task --ticket T1.35 --id <task>` and write every key they name, in en and fr.",
    "done_when": "The eight files parse as JSON, each pair with the same keys, every key read by the e2e and Vitest files of K01 to K07 resolves through `e2e/fixtures/texts.ts`, and `pnpm --filter ./frontend/devops run lint` passes.",
    "interface": "",
    "wave": 2
  },
  {
    "id": "K32",
    "title": "erp_models: comment, rating, the request-status query and the status configuration",
    "agent": "implementer",
    "depends_on": [
      "K28"
    ],
    "files": [
      "backend/models/src/erp_models/records/request/comment/__init__.py",
      "backend/models/src/erp_models/records/request/comment/comment.py",
      "backend/models/src/erp_models/records/request/comment/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/comment/exceptions/request_comment_exceptions.py",
      "backend/models/src/erp_models/records/request/rating/__init__.py",
      "backend/models/src/erp_models/records/request/rating/rating.py",
      "backend/models/src/erp_models/records/request/rating/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/rating/exceptions/request_rating_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/comment_posting/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/comment_posting/comment_posting.py",
      "backend/models/src/erp_models/schema/requests/request/comment_posting/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/comment_posting/exceptions/comment_posting_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/rating_giving/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/rating_giving/rating_giving.py",
      "backend/models/src/erp_models/schema/requests/request/rating_giving/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/rating_giving/exceptions/rating_giving_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/status_query.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/status_query/exceptions/request_status_query_exceptions.py",
      "backend/models/src/erp_models/configuration/request/status_config/status_config.py",
      "backend/models/src/erp_models/configuration/request/status_config/exceptions/__init__.py",
      "backend/models/src/erp_models/configuration/request/status_config/exceptions/request_status_config_exceptions.py"
    ],
    "brief": "Write the K32 part of the interface in `erp_models`, until the tests K28 wrote for it pass:\n- `RequestComment` and `RequestRating` (records);\n- `CommentPosting` and `RatingGiving` (request bodies);\n- the new fields of `RequestStatusQuery` and of `RequestStatusConfig`.\n\nThe models carry the comment of UC-F25-14, the rating of UC-F25-15 and the filters of S-F25-L09. Follow `AGENT.md`, Pydantic models, Exceptions, Docstrings, Typing and File shape (one class per file, exceptions grouped, at most five Python files per folder, D582 domain folders).\n\nThe bounds (2000 characters, 1 to 5) are `ClassVar`s, assumptions of this plan (TKT-8). Never log in `models`. Do not edit `backend/models/importers.yaml`: `ticket_tree.py integrate` redraws it.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md\n- D584: docs/specs/06-decisions/technical/d584-no-kind-suffix-in-file-names.md\n\nInterface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/records/request/comment backend/models/tests/records/request/rating backend/models/tests/schema/requests/request/comment_posting backend/models/tests/schema/requests/request/rating_giving backend/models/tests/schema/requests/request/status_query backend/models/tests/configuration/request/status_config -n 2` passes, with ruff check and mypy of `backend/models/src`.",
    "interface": "Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "wave": 2
  },
  {
    "id": "K33",
    "title": "erp_models: offer choice, factory offer, company vote query and page, the Open: Counted view",
    "agent": "implementer",
    "depends_on": [
      "K28"
    ],
    "files": [
      "backend/models/src/erp_models/records/request/offer_choice/__init__.py",
      "backend/models/src/erp_models/records/request/offer_choice/enums.py",
      "backend/models/src/erp_models/records/request/offer_choice/offer_choice.py",
      "backend/models/src/erp_models/records/request/offer_choice/exceptions/__init__.py",
      "backend/models/src/erp_models/records/request/offer_choice/exceptions/request_offer_choice_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/offer_choosing/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/offer_choosing/offer_choosing.py",
      "backend/models/src/erp_models/schema/requests/request/offer_choosing/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/offer_choosing/exceptions/offer_choosing_exceptions.py",
      "backend/models/src/erp_models/schema/requests/request/vote_query/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/vote_query/vote_query.py",
      "backend/models/src/erp_models/schema/requests/request/vote_query/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/requests/request/vote_query/exceptions/request_vote_query_exceptions.py",
      "backend/models/src/erp_models/schema/responses/request/factory_offer/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/factory_offer/factory_offer.py",
      "backend/models/src/erp_models/schema/responses/request/factory_offer/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/factory_offer/exceptions/factory_offer_exceptions.py",
      "backend/models/src/erp_models/schema/responses/request/vote_page/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/vote_page/vote_page.py",
      "backend/models/src/erp_models/schema/responses/request/vote_page/exceptions/__init__.py",
      "backend/models/src/erp_models/schema/responses/request/vote_page/exceptions/request_vote_page_exceptions.py",
      "backend/models/src/erp_models/schema/requests/github/read/enums.py"
    ],
    "brief": "Write the K33 part of the interface in `erp_models`, until the tests K28 wrote for it pass:\n- `OfferChoice` and `RequestOfferChoice`, the owner's choice on the feature-factory offer (UC-F25-16 step 3, BR-F25-10);\n- `OfferChoosing`, its body;\n- `FactoryOffer`, the offer as the owner reads it;\n- `RequestVoteQuery` and `RequestVotePage`, the list of the company's votes (S-F25-L14, E-F25-14);\n- `ReadView.OPEN_COUNTED`, the saved view Open: Counted.\n\n`FactoryOffer` holds no price: F19's priced offer is P11, and `factory_link` stays None until F19 exists (roadmap, Scope). Follow `AGENT.md`, Pydantic models, Exceptions, Docstrings, Typing and File shape. Never log in `models`. Do not edit `backend/models/importers.yaml`.\n\nSpecifications:\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- D582: docs/specs/06-decisions/technical/d582-folders-grouped-by-domain.md\n- D583: docs/specs/06-decisions/technical/d583-hyphens-not-underscores-in-values-and-file-names.md\n\nInterface (the tests and the code meet on it): Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "done_when": "`uv run --package erp-models pytest backend/models/tests/records/request/offer_choice backend/models/tests/schema/requests/request/offer_choosing backend/models/tests/schema/requests/request/vote_query backend/models/tests/schema/responses/request/factory_offer backend/models/tests/schema/responses/request/vote_page backend/models/tests/schema/requests/github/read -n 2` passes, with ruff check and mypy of `backend/models/src`.",
    "interface": "Package `erp_models` (`backend/models/src/erp_models/`). Every model below follows `AGENT.md`, Pydantic models:\n- `extra=\"forbid\"`, `frozen=True`, and the base class `RequestVote` uses (`records/request/vote/vote.py`);\n- a `Field(description=...)` per field, and one `@field_validator(mode=\"before\")` per field raising its own exception;\n- `bool` refused where a number is expected, strings stripped and an empty one refused, datetimes timezone-aware;\n- each `exceptions/__init__.py` re-exports its file through a sorted `__all__`, and every field exception subclasses the model's `SEInvalid<Model>Exception(Exception)`.\n\nK32 (comment, rating, status query, status config):\n1. `records/request/comment/comment.py`: `class RequestComment`.\n   - `TEXT_MAX: ClassVar[int] = 2000`.\n   - Fields: `request: int` (>= 1), `company: str`, `text: str` (1 to `TEXT_MAX` characters after strip), `created_at: datetime`.\n   - `records/request/comment/exceptions/request_comment_exceptions.py`: `SEInvalidRequestCommentException`, `SERequestCommentInvalidCompany`, `SERequestCommentInvalidCreatedAt`, `SERequestCommentInvalidRequest`, `SERequestCommentInvalidText`.\n2. `records/request/rating/rating.py`: `class RequestRating`.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`.\n   - Fields: `request: int` (>= 1), `company: str`, `rating: int` (in [RATING_MIN, RATING_MAX]), `rated_at: datetime`.\n   - `records/request/rating/exceptions/request_rating_exceptions.py`: `SEInvalidRequestRatingException`, `SERequestRatingInvalidCompany`, `SERequestRatingInvalidRatedAt`, `SERequestRatingInvalidRating`, `SERequestRatingInvalidRequest`.\n3. `schema/requests/request/comment_posting/comment_posting.py`: `class CommentPosting`, the body of POST .../comments.\n   - `TEXT_MAX: ClassVar[int] = 2000`; field `text: str` (1 to `TEXT_MAX` after strip).\n   - `exceptions/comment_posting_exceptions.py`: `SEInvalidCommentPostingException`, `SECommentPostingInvalidText`.\n4. `schema/requests/request/rating_giving/rating_giving.py`: `class RatingGiving`, the body of PUT .../rating.\n   - `RATING_MIN: ClassVar[int] = 1`, `RATING_MAX: ClassVar[int] = 5`; field `rating: int`.\n   - `exceptions/rating_giving_exceptions.py`: `SEInvalidRatingGivingException`, `SERatingGivingInvalidRating`.\n5. `schema/requests/request/status_query/status_query.py`: `RequestStatusQuery`.\n   - Keeps `company`, `cursor` and `limit`.\n   - Gains `view: Optional[str] = None`, `state: Optional[str] = None` and `status: Optional[str] = None` (a text or None, else its exception).\n   - Gains `@property filters -> Dict[str, str]`: the `state` and `status` that were sent, in that order.\n   - New in `request_status_query_exceptions.py`, under its existing base: `SERequestStatusQueryInvalidState`, `SERequestStatusQueryInvalidStatus`, `SERequestStatusQueryInvalidView`.\n6. `configuration/request/status_config/status_config.py`: `RequestStatusConfig`.\n   - Gains `comments_path: str = \"data/request-comments.jsonl\"`, `ratings_path: str = \"data/request-ratings.jsonl\"` and `offer_choices_path: str = \"data/request-offer-choices.jsonl\"`.\n   - Each is validated like `votes_path` (a `.jsonl` path), and `validate_distinct_paths` covers them.\n   - New in `request_status_config_exceptions.py`: `SERequestStatusConfigInvalidCommentsPath`, `SERequestStatusConfigInvalidOfferChoicesPath`, `SERequestStatusConfigInvalidRatingsPath`.\n\nK33 (offer choice, factory offer, company votes):\n7. `records/request/offer_choice/enums.py`: `@unique class OfferChoice(StrEnum)`: `ACCEPTED = \"accepted\"`, `DECLINED = \"declined\"`.\n8. `records/request/offer_choice/offer_choice.py`: `class RequestOfferChoice`.\n   - Fields: `request: int` (>= 1), `company: str`, `choice: OfferChoice`, `chosen_at: datetime`.\n   - `records/request/offer_choice/exceptions/request_offer_choice_exceptions.py`: `SEInvalidRequestOfferChoiceException`, `SERequestOfferChoiceInvalidChoice`, `SERequestOfferChoiceInvalidChosenAt`, `SERequestOfferChoiceInvalidCompany`, `SERequestOfferChoiceInvalidRequest`.\n9. `schema/requests/request/offer_choosing/offer_choosing.py`: `class OfferChoosing`, the body of POST .../factory-offer/choice.\n   - Field `choice: OfferChoice`.\n   - `exceptions/offer_choosing_exceptions.py`: `SEInvalidOfferChoosingException`, `SEOfferChoosingInvalidChoice`.\n10. `schema/requests/request/vote_query/vote_query.py`: `class RequestVoteQuery`.\n    - `LIMIT_MIN: ClassVar[int] = 1`, `LIMIT_MAX: ClassVar[int] = 50`.\n    - Fields: `company: str` (the caller's company, from the header), `cursor: Optional[str] = None`, `limit: int = 50` (in [LIMIT_MIN, LIMIT_MAX]), `view: Optional[str] = None`, `state: Optional[str] = None`, `request: Optional[str] = None`, `voter: Optional[str] = None` (the `company` query parameter).\n    - `@property filters -> Dict[str, str]`: the `state`, `request` and `company` (from `voter`) that were sent, in that order.\n    - `exceptions/request_vote_query_exceptions.py`: `SEInvalidRequestVoteQueryException`, `SERequestVoteQueryInvalidCompany`, `SERequestVoteQueryInvalidCursor`, `SERequestVoteQueryInvalidLimit`, `SERequestVoteQueryInvalidRequest`, `SERequestVoteQueryInvalidState`, `SERequestVoteQueryInvalidView`, `SERequestVoteQueryInvalidVoter`.\n11. `schema/responses/request/factory_offer/factory_offer.py`: `class FactoryOffer`.\n    - Fields: `request: int`, `text: str` (the offer in plain words, AI disclosed), `offered_at: datetime`, `factory_link: Optional[str] = None`, `choice: Optional[OfferChoice] = None`, `chosen_at: Optional[datetime] = None`.\n    - A `@model_validator(mode=\"after\")` refuses a `choice` without `chosen_at`, or the reverse, with `SEFactoryOfferChoiceWithoutDate`.\n    - `exceptions/factory_offer_exceptions.py`: `SEInvalidFactoryOfferException`, `SEFactoryOfferChoiceWithoutDate`, `SEFactoryOfferInvalidChoice`, `SEFactoryOfferInvalidChosenAt`, `SEFactoryOfferInvalidFactoryLink`, `SEFactoryOfferInvalidOfferedAt`, `SEFactoryOfferInvalidRequest`, `SEFactoryOfferInvalidText`.\n12. `schema/responses/request/vote_page/vote_page.py`: `class RequestVotePage(ListPage)` (`erp_models.paging.list_page.list_page.ListPage`).\n    - Adds `new_this_month: int` (>= 0).\n    - `exceptions/request_vote_page_exceptions.py`: `SEInvalidRequestVotePageException`, `SERequestVotePageInvalidNewThisMonth`.\n    - Its `items` are the rows `{\"request\": int, \"state\": \"counted\" | \"withdrawn\", \"company\": str, \"date\": \"YYYY-MM-DD\"}`.\n13. `schema/requests/github/read/enums.py`: `ReadView` gains `OPEN_COUNTED = \"open-counted\"`.",
    "wave": 2
  },
  {
    "id": "K11",
    "title": "Request status API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/requestStatus/requestStatusTypes.ts",
      "frontend/devops/src/api/requestStatus/requestStatusClient.ts"
    ],
    "brief": "Write the K11 part of the interface, `src/api/requestStatus/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/requestStatus/requestStatusClient.test.ts` (K08) passes.\n\nThe paths:\n- T1.26's `GET /v1/request-statuses`, `GET /v1/request-statuses/{request}` and `GET /v1/request-statuses/notices`;\n- the paths T1.35 adds (K36): the view and filters of the list, the comments (UC-F25-14) and the rating (UC-F25-15).\n\nNo company or person name is shown on these screens, so the client types keep none. Retry once on no answer (BR-F3-32), as the use cases' error flows say.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/requestStatus` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 3
  },
  {
    "id": "K12",
    "title": "Request vote API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/requestVote/requestVoteTypes.ts",
      "frontend/devops/src/api/requestVote/requestVoteClient.ts"
    ],
    "brief": "Write the K12 part of the interface, `src/api/requestVote/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/requestVote/requestVoteClient.test.ts` (K08) passes.\n\nThe paths:\n- T1.26's `GET /v1/request-votes/public`, `POST /v1/request-votes` and `DELETE /v1/request-votes/{request}` (UC-F25-24);\n- `GET /v1/request-votes`, the company's own votes that T1.35 adds (K36) for S-F25-L14.\n\nEvery public row goes through `toPublicRequest`, so that no company or person name is kept (BR-F25-17). A second vote of the same company rejects with the 409 problem error (UC-F25-24 3e). Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- D580: docs/specs/06-decisions/technical/d580-one-folder-per-entity.md\n\nK12 and K16: the integrated K05 test needs each public row to keep `request` and `voted` beside toPublicRequest(raw). It also needs the list read again after a vote or a withdrawal, so that the server's count and its 'studied' status show (the threshold is configurable, BR-F25-17). Read PublicRequestPage.items as `Array<PublicRequest & { request: number; voted: boolean }>`.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/requestVote` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 3
  },
  {
    "id": "K13",
    "title": "Factory offer API client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/factoryOffer/factoryOfferTypes.ts",
      "frontend/devops/src/api/factoryOffer/factoryOfferClient.ts"
    ],
    "brief": "Write the K13 part of the interface, `src/api/factoryOffer/`, on the pattern of `src/api/triages/triagesClient.ts`, until `tests/api/factoryOffer/factoryOfferClient.test.ts` (K08) passes.\n\nThe paths:\n- the owner reads the offer and chooses once, on `GET /v1/request-statuses/{request}/factory-offer` and `POST .../factory-offer/choice`, which T1.35 adds (K36);\n- the maintainer makes the offer on T1.26's `POST /v1/request-statuses/{request}/factory-offer` (UC-F25-16, BR-F25-10).\n\nThe offer carries no price: F19's priced offer is P11, and `factoryLink` stays null until F19 exists. Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/factoryOffer` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 3
  },
  {
    "id": "K14",
    "title": "Requests assistant A2A client",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K09"
    ],
    "files": [
      "frontend/devops/src/api/requestsAssistant/requestsAssistantTypes.ts",
      "frontend/devops/src/api/requestsAssistant/requestsAssistantClient.ts"
    ],
    "brief": "Write the K14 part of the interface, `src/api/requestsAssistant/`, until `tests/api/requestsAssistant/requestsAssistantClient.test.ts` (K08) passes.\n\nThe client sends one structured skill call to T1.27's A2A agent:\n- `POST /a2a/`, JSON-RPC 2.0 `message/send`, with a data part `{skill, arguments, confirmed}` and the role and company headers the app's devops clients send;\n- it reads back the task's state, its text and the `AssistantToolOutcome` artifact.\n\nThere is no free-text path in P1: the AI assistant that understands questions (F3) is P3, and uses T1.27's tools once it exists (roadmap). The skills are the tools of `backend/devops/conf/catalogs/assistant-tools.yaml` (BR-F3-34, D412).\n- A write first answers `input-required`, and the user's confirmation resends it with `confirmed: true` (CR-FR-057, T1.27).\n- Another company's request answers `rejected` (UC-F25-20 2e).\n- A JSON-RPC `error` rejects.\n- Retry once on no answer (BR-F3-32).\n\nSpecifications:\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/api/requestsAssistant` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 3
  },
  {
    "id": "K34",
    "title": "Storage of comments, ratings and offer choices, and the company's vote lines",
    "agent": "implementer",
    "depends_on": [
      "K29",
      "K32",
      "K33"
    ],
    "files": [
      "backend/devops/src/erp_devops/storage/request/status.py",
      "backend/devops/src/erp_devops/storage/request/vote.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/storage/request/exceptions/request_status_storage_errors.py"
    ],
    "brief": "Extend the storage layer of `backend/devops` as the interface says, until K29's tests and the existing storage tests pass.\n- `RequestStatusRepository` gets the append-only JSON-lines files of the customer's comments (UC-F25-14), ratings (UC-F25-15) and offer choices (UC-F25-16), beside its notices and webhooks.\n- `RequestVoteRepository` gives a company's last vote lines (S-F25-L14).\n\nStay inside the one repository per entity of D578: these are the request status's own records, as the notices are, and no new entity folder is made. The new constructor paths are optional, so every existing caller keeps working.\n\nFollow `AGENT.md`:\n- the blocking file work through `asyncio.to_thread`;\n- the sync helpers before the async ones in each banner section;\n- Google docstrings with the `Notes:` of the repository updated;\n- the logs: no company and no text, only request numbers and counts;\n- `ERROR` before each raise, and the cause kept.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md\n- Design: docs/technical/architecture/service-and-repository-layers.md\n\nInterface (the tests and the code meet on it): `backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):\n- `COMMENTS_FILE: ClassVar[str] = \"request-comments.jsonl\"`, `RATINGS_FILE: ClassVar[str] = \"request-ratings.jsonl\"`, `OFFER_CHOICES_FILE: ClassVar[str] = \"request-offer-choices.jsonl\"`.\n- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).\n- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.\n- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.\n- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.\n- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.\n- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.\n- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.\n- Raises:\n  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.\n  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.\n\n`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:\n- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.\n\nModels: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).",
    "done_when": "`uv run --package devops pytest backend/devops/tests/storage/request -n 2` passes, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass.",
    "interface": "`backend/devops/src/erp_devops/storage/request/status.py`, `class RequestStatusRepository` (same bases as today):\n- `COMMENTS_FILE: ClassVar[str] = \"request-comments.jsonl\"`, `RATINGS_FILE: ClassVar[str] = \"request-ratings.jsonl\"`, `OFFER_CHOICES_FILE: ClassVar[str] = \"request-offer-choices.jsonl\"`.\n- `def __init__(self, statuses_path: Path, notices_path: Path, webhooks_path: Path, comments_path: Optional[Path] = None, ratings_path: Optional[Path] = None, offer_choices_path: Optional[Path] = None, logger: Optional[Logger] = None) -> None`. A path left `None` is `statuses_path.with_name(<the ClassVar>)`. The attributes are `comments_path`, `ratings_path` and `offer_choices_path` (`Path`).\n- `async def create_comment(self, payload: RequestComment) -> RequestComment`: appends one line.\n- `async def list_comments(self, request: int, company: str) -> List[RequestComment]`: that company's comments on that request, oldest first, `[]` when none.\n- `async def create_rating(self, payload: RequestRating) -> RequestRating`: appends one line.\n- `async def read_rating(self, request: int, company: str) -> Optional[RequestRating]`: the last line of that company on that request.\n- `async def create_offer_choice(self, payload: RequestOfferChoice) -> RequestOfferChoice`: appends one line.\n- `async def read_offer_choice(self, request: int, company: str) -> Optional[RequestOfferChoice]`: the first line of that company on that request.\n- Raises:\n  - `SERequestCommentRecordUnreadableError`, `SERequestRatingRecordUnreadableError` and `SERequestOfferChoiceRecordUnreadableError` when a stored line does not validate. They are new subclasses of `SERequestStatusStorageError` in `storage/request/exceptions/request_status_storage_errors.py`, re-exported by `storage/request/exceptions/__init__.py`.\n  - The `SEJsonLinesFile*` errors on an unreadable or unwritable file, as the notices do.\n\n`backend/devops/src/erp_devops/storage/request/vote.py`, `class RequestVoteRepository`:\n- `async def list_lines(self, company: str) -> List[RequestVote]`: the last line, counted or withdrawn, of that company on each request, in the order those last lines were written (oldest first), `[]` when none. Raises `SERequestVoteRecordUnreadableError`.\n\nModels: `RequestComment` (`erp_models.records.request.comment.comment`), `RequestRating` (`erp_models.records.request.rating.rating`), `RequestOfferChoice` (`erp_models.records.request.offer_choice.offer_choice`), `RequestVote` (unchanged).",
    "wave": 3
  },
  {
    "id": "K15",
    "title": "Request status store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K11"
    ],
    "files": [
      "frontend/devops/src/stores/requestStatus/requestStatus.ts"
    ],
    "brief": "Write the K15 store of the interface, `src/stores/requestStatus/requestStatus.ts`, on `src/api/requestStatus/requestStatusClient.ts`, until `tests/stores/requestStatus/requestStatus.spec.ts` (K08) passes. My requests, Shipped and the Request status list read from it.\n\nIt holds:\n- the phases loading, loaded, empty and error;\n- the first page of 50, with the view and filters;\n- the notices, the comments and their drafts (UC-F25-14), and the rating (UC-F25-15).\n\nOffline, the last loaded page stays readable, writes are refused and nothing is queued (D38, as S-F25-14 and S-F25-15 say).\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n\nK15: the integrated K01 test answers the comment POST with `{comment}`, not a RequestComment. sendComment must append the text it sent, rather than reading the text from the answer.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/requestStatus` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 4
  },
  {
    "id": "K16",
    "title": "Request vote store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K12"
    ],
    "files": [
      "frontend/devops/src/stores/requestVote/requestVote.ts"
    ],
    "brief": "Write the K16 store of the interface, `src/stores/requestVote/requestVote.ts`, on `src/api/requestVote/requestVoteClient.ts`, until `tests/stores/requestVote/requestVote.spec.ts` (K08) passes. My requests (the vote of a declined request), Public requests and the Votes list read from it.\n\nIt holds:\n- the public declined requests, with no company or person name (BR-F25-17);\n- vote and withdraw, with the count updated;\n- a refused second vote kept as the screen's error (UC-F25-24 3e);\n- the company's votes page with its view, filters and `newThisMonth` (S-F25-L14).\n\nOffline, the list stays visible and voting is refused, with nothing queued.\n\nSpecifications:\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n\nK12 and K16: the integrated K05 test needs each public row to keep `request` and `voted` beside toPublicRequest(raw). It also needs the list read again after a vote or a withdrawal, so that the server's count and its 'studied' status show (the threshold is configurable, BR-F25-17). Read PublicRequestPage.items as `Array<PublicRequest & { request: number; voted: boolean }>`.\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/requestVote` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 4
  },
  {
    "id": "K17",
    "title": "Factory offer store",
    "agent": "frontend-implementer",
    "depends_on": [
      "K08",
      "K13"
    ],
    "files": [
      "frontend/devops/src/stores/factoryOffer/factoryOffer.ts"
    ],
    "brief": "Write the K17 store of the interface, `src/stores/factoryOffer/factoryOffer.ts`, on `src/api/factoryOffer/factoryOfferClient.ts`, until `tests/stores/factoryOffer/factoryOffer.spec.ts` (K08) passes.\n\nIt holds:\n- the offer and its phases;\n- the owner's one choice: accepted, which is recorded for the feature factory (F19, P11), or declined, after which the request stays public as a vote (UC-F25-16, BR-F25-17);\n- the maintainer's `makeOffer`.\n\nEvery action is refused while offline and nothing is queued, since S-F25-16 is online only.\n\nSpecifications:\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/factoryOffer` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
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
      "frontend/devops/src/stores/requestsAssistant/requestsAssistant.ts"
    ],
    "brief": "Write the K18 store of the interface, `src/stores/requestsAssistant/requestsAssistant.ts`, on `src/api/requestsAssistant/requestsAssistantClient.ts`, until `tests/stores/requestsAssistant/requestsAssistant.spec.ts` (K08) passes.\n\nIt holds:\n- **The conversation:** the example questions when it is empty, each one skill of T1.27's catalogue, with a request number when needed.\n- **Answers:** told in plain words from the outcome's content (BR-F25-09), and the refusal for another company's request (UC-F25-20 2e).\n- **Confirmation:** a write waits for the user's confirmation, then is resent with `confirmed: true` (T1.27).\n- **Errors:** the typed draft is kept on error.\n- **Offline:** the call is queued, then sent by `flush` when the network is back, for the view's notification (D182, as S-F25-20 says).\n\nFree text is not interpreted in P1: the AI assistant (F3) comes in P3.\n\nSpecifications:\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- Roadmap (T1.27, F3 in P3): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n\nInterface (the tests and the code meet on it): Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "done_when": "`pnpm --filter ./frontend/devops exec vitest run tests/stores/requestsAssistant` passes, and lint and typecheck of `./frontend/devops` pass.",
    "interface": "Front end `frontend/devops/src/` (D580: one entity folder per file). Every client follows `src/api/triages/triagesClient.ts`:\n- `create<X>Client(options: <X>ClientOptions = {}): <X>Client`, with `<X>ClientOptions = { baseUrl?: string; fetch?: typeof fetch }`;\n- it retries once on a network failure or a 5xx, never on a 4xx, then rejects with the typed error of `toApiError` of `@simpleerp/api-client`;\n- wire snake_case is mapped to camelCase.\n`RequestState` ('received' | 'studied' | 'planned' | 'shipped' | 'declined') and `VoteState` ('counted' | 'withdrawn') are imported from `src/requests/requestTypes.ts` (K09). `PublicRequest` is the return type of `toPublicRequest` of `src/requests/publicRequest.ts` (K09).\n\nK11, `src/api/requestStatus/requestStatusTypes.ts` and `requestStatusClient.ts`:\n- Types:\n  - `RequestStatusView = 'all' | 'recently-changed'`;\n  - `RequestStatusQuery { cursor?: string; limit?: number; view?: RequestStatusView; state?: RequestState; status?: RequestState }`;\n  - `RequestStatus { reference: string; request: number | null; kind: 'bug' | 'feature'; status: RequestState; state: RequestState; release: string | null; reason: string | null; changedAt: string | null }` (`state` = `status` when the API sends none);\n  - `RequestStatusPage { items: RequestStatus[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>> }`;\n  - `NoticeKind = 'factory-offer' | 'shipped' | 'status-changed' | 'studied-again'`;\n  - `RequestNotice { request: number; reporter: string | null; kind: NoticeKind; status: RequestState; release: string | null; reason: string | null; text: string; aiDisclosed: boolean; factoryLink: string | null; createdAt: string }` and `RequestNoticePage { items: RequestNotice[]; nextCursor: string | null; total: number }`;\n  - `RequestComment { request: number; text: string; createdAt: string }`;\n  - `RequestRating { request: number; rating: number; ratedAt: string }`.\n- `interface RequestStatusClient`:\n  - `listStatuses(query: RequestStatusQuery): Promise<RequestStatusPage>` (GET /v1/request-statuses, limit 50 by default);\n  - `getStatus(request: number): Promise<RequestStatus>` (GET /v1/request-statuses/{request});\n  - `listNotices(cursor?: string): Promise<RequestNoticePage>` (GET /v1/request-statuses/notices);\n  - `listComments(request: number): Promise<RequestComment[]>` (GET .../{request}/comments);\n  - `addComment(request: number, text: string): Promise<RequestComment>` (POST .../{request}/comments {text}, 201);\n  - `rate(request: number, rating: number): Promise<RequestRating>` (PUT .../{request}/rating {rating}).\n- `createRequestStatusClient`.\n\nK12, `src/api/requestVote/requestVoteTypes.ts` and `requestVoteClient.ts`:\n- Types:\n  - `RequestVoteView = 'all' | 'open-counted' | 'recently-changed'`;\n  - `RequestVoteQuery { cursor?: string; limit?: number; view?: RequestVoteView; state?: VoteState; request?: string; company?: string }`;\n  - `RequestVoteRow { request: number; state: VoteState; company: string; date: string }`;\n  - `RequestVotePage { items: RequestVoteRow[]; nextCursor: string | null; total: number; facets: Record<string, Record<string, number>>; newThisMonth: number }`;\n  - `PublicRequestPage { items: PublicRequest[]; nextCursor: string | null; total: number }`;\n  - `VoteReceipt { request: number; state: VoteState; votedAt: string }`.\n- `interface RequestVoteClient`:\n  - `listPublic(cursor?: string): Promise<PublicRequestPage>` (GET /v1/request-votes/public, each item through `toPublicRequest`);\n  - `listVotes(query: RequestVoteQuery): Promise<RequestVotePage>` (GET /v1/request-votes);\n  - `vote(request: number): Promise<VoteReceipt>` (POST /v1/request-votes {request_id}, 201; 409 problem on a second vote);\n  - `withdraw(request: number): Promise<void>` (DELETE /v1/request-votes/{request}, 204).\n- `createRequestVoteClient`.\n\nK13, `src/api/factoryOffer/factoryOfferTypes.ts` and `factoryOfferClient.ts`:\n- Types: `OfferChoice = 'accepted' | 'declined'`; `FactoryOffer { request: number; text: string; offeredAt: string; factoryLink: string | null; choice: OfferChoice | null; chosenAt: string | null }`.\n- `interface FactoryOfferClient`:\n  - `getOffer(request: number): Promise<FactoryOffer>` (GET /v1/request-statuses/{request}/factory-offer);\n  - `choose(request: number, choice: OfferChoice): Promise<FactoryOffer>` (POST .../factory-offer/choice {choice}, 201; 409 when already chosen);\n  - `makeOffer(request: number): Promise<number>` (POST /v1/request-statuses/{request}/factory-offer, maintainer, 201; resolves the number of notices written).\n- `createFactoryOfferClient`.\n\nK14, `src/api/requestsAssistant/requestsAssistantTypes.ts` and `requestsAssistantClient.ts`:\n- Types:\n  - `AssistantSkill = 'request-status-list' | 'request-status-get' | 'request-comment-list' | 'request-comment-add' | 'request-vote-list' | 'request-vote-cast' | 'request-vote-withdraw'`;\n  - `AssistantCall { skill: AssistantSkill; arguments: Record<string, unknown>; confirmed: boolean }`;\n  - `AssistantTaskState = 'completed' | 'input-required' | 'rejected' | 'failed'`;\n  - `AssistantOutcome { tool: string; status: 'served' | 'confirmation-needed' | 'refused' | 'invalid' | 'failed'; message: string; httpStatus: number | null; content: unknown }`;\n  - `AssistantAnswer { state: AssistantTaskState; text: string; outcome: AssistantOutcome; contextId: string }`;\n  - `AssistantMessage { role: 'user' | 'assistant'; text: string; state?: AssistantTaskState; outcome?: AssistantOutcome }`;\n  - `AssistantExample { key: string; skill: AssistantSkill; needsRequest: boolean }`.\n- `interface RequestsAssistantClient`: `ask(call: AssistantCall, contextId?: string): Promise<AssistantAnswer>`.\n  - It POSTs `/a2a/` with the JSON-RPC 2.0 `message/send` body whose one data part is `{skill, arguments, confirmed}`.\n  - It rejects on a JSON-RPC `error` answer.\n- `createRequestsAssistantClient`.\n\nStores (Pinia setup stores, `defineStore(id, () => {...})`). Each exposes `useClient(client)` to inject a client in tests, and otherwise builds its client with `create<X>Client()`. Writes are refused while offline (`useConnection` of `src/composables/connection/useConnection.ts`): they set `error`, send nothing and queue nothing, but for the assistant.\n- **K15, `src/stores/requestStatus/requestStatus.ts`:** `useRequestStatusStore` ('requestStatus').\n  - State: `phase: 'idle' | 'loading' | 'loaded' | 'empty' | 'error'`; `page: RequestStatusPage | null` (kept on error and offline); `error: unknown`; `notices: RequestNotice[]`; `comments: Record<number, RequestComment[]>`; `drafts: Record<number, string>`; `ratings: Record<number, number>`.\n  - Actions: `useClient(client: RequestStatusClient)`; `load(query?: RequestStatusQuery)`; `loadMore()`; `loadNotices()`; `loadComments(request: number)`; `sendComment(request: number)` (sends `drafts[request]`; on success appends and clears it, on error keeps it); `rate(request: number, rating: number)`.\n- **K16, `src/stores/requestVote/requestVote.ts`:** `useRequestVoteStore` ('requestVote').\n  - State: `publicPhase`, `publicPage: PublicRequestPage | null`, `votesPhase`, `votesPage: RequestVotePage | null`, `error`.\n  - Actions: `useClient(client: RequestVoteClient)`; `loadPublic()`; `loadVotes(query?: RequestVoteQuery)`; `vote(request: number)`; `withdraw(request: number)`. Vote and withdraw change the row's `votes` by +1 or -1 on success, and a refused second vote is kept in `error`.\n- **K17, `src/stores/factoryOffer/factoryOffer.ts`:** `useFactoryOfferStore` ('factoryOffer').\n  - State: `phase`, `offer: FactoryOffer | null`, `error`.\n  - Actions: `useClient(client: FactoryOfferClient)`; `load(request: number)`; `choose(choice: OfferChoice)`; `makeOffer(request: number)`.\n- **K18, `src/stores/requestsAssistant/requestsAssistant.ts`:** `useRequestsAssistantStore` ('requestsAssistant').\n  - State: `examples: AssistantExample[]` (keys under `requestsAssistant.examples.*`); `messages: AssistantMessage[]`; `phase: 'idle' | 'asking' | 'confirming' | 'answered' | 'queued' | 'error'`; `pending: AssistantCall | null`; `queue: AssistantCall[]`; `draft: string`; `contextId: string | null`; `error`.\n  - Actions:\n    - `useClient(client: RequestsAssistantClient)`;\n    - `ask(call: AssistantCall, text: string)`: offline, it queues the call;\n    - `confirm()`: resends `pending` with `confirmed: true`;\n    - `cancel()`;\n    - `flush(): Promise<number>`: sends the queue once online and resolves the number answered, for the view's notification (D182).",
    "wave": 4
  },
  {
    "id": "K35",
    "title": "Service rules of comments, ratings, the offer choice and the request and vote lists",
    "agent": "implementer",
    "depends_on": [
      "K30",
      "K34",
      "K38"
    ],
    "files": [
      "backend/devops/src/erp_devops/service/request/status.py",
      "backend/devops/src/erp_devops/service/request/vote.py",
      "backend/devops/src/erp_devops/service/request/exceptions/__init__.py",
      "backend/devops/src/erp_devops/service/request/exceptions/request_status_errors.py",
      "backend/devops/conf/app.yaml"
    ],
    "brief": "Extend `RequestStatusService` and `RequestVoteService` of `backend/devops` as the interface says, until K30's tests and the existing service tests pass.\n\nThe rules:\n- **Comment and status (UC-F25-14):** a company comments on and reads only the requests it reported, the same check as `get_own`. Another company's is `SEReadNotFoundError`, which is also UC-F25-20 2e, refused.\n- **Rating (UC-F25-15):** only a shipped request is rated, and the last rating wins.\n- **Offer (UC-F25-16, BR-F25-10):** the owner reads the offer that `offer_factory` already wrote as a notice, and chooses once.\n  - **Accepting writes no F19 link and changes no status:** F19 is P11, and P1 only records the choice (roadmap, Scope).\n  - Declining changes no status either: the offer already declined the request, and BR-F25-17 keeps it public as a vote.\n- **Request list (S-F25-L09):** the views and filters of the interface. Each row carries `state` equal to `status`, since the page lists the same four values in both facets.\n- **Company votes (S-F25-L14):** the caller company's vote lines only, with `new_this_month` from the service's clock.\n\nIn `backend/devops/conf/app.yaml`, write out the three new defaults under `request_status` (`comments_path`, `ratings_path`, `offer_choices_path`), as every default is (AGENT.md, Layout).\n\nFollow `AGENT.md`:\n- Logging: `INFO` for what was done and `ERROR` before each raise, never a company or a text;\n- Exceptions, Docstrings with `Notes:` updated, and the async ordering.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Roadmap: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- D578: docs/specs/06-decisions/technical/d578-every-service-and-repository-built-like-devops.md\n\nInterface (the tests and the code meet on it): `backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"status\")`.\n- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.\n- `async def list(self, query: RequestStatusQuery) -> ListPage`:\n  - the company's requests, each row a `RequestStatusItem.model_dump(mode=\"json\")` plus `\"state\"` equal to `\"status\"`;\n  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;\n  - `query.filters` compared as text, and the facets counted on the filtered rows;\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.\n- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.\n- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.\n- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:\n  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;\n  - plus the company's `RequestOfferChoice` when made;\n  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.\n- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:\n  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;\n  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;\n  - changes no status and writes no F19 link in P1.\n- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.\n\n`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"request\", \"company\")`.\n- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:\n  - the rows of `votes.list_lines(query.company)` as `{\"request\": int, \"state\": str, \"company\": str, \"date\": \"YYYY-MM-DD\"}`, the date being `voted_at`'s date in UTC;\n  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;\n  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n\nModels from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).\n\n**Plan change of 2026-12-09 (TKT-19, second):** `backend/devops/tests/service/request/status/test_reads.py` (T1.26) expected the customer's request rows without `state`; K38 updates it so each row carries `state` equal to `status`, as this brief and S-F25-L09 require. Do not edit that file.",
    "done_when": "`uv run --package devops pytest backend/devops/tests/service/request backend/devops/tests/storage/request -n 2` passes, and `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass.",
    "interface": "`backend/devops/src/erp_devops/service/request/status.py`, `class RequestStatusService` (same bases and constructor as today):\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"status\")`.\n- When it builds its own `RequestStatusRepository`, it passes `config.comments_path`, `config.ratings_path` and `config.offer_choices_path`.\n- `async def list(self, query: RequestStatusQuery) -> ListPage`:\n  - the company's requests, each row a `RequestStatusItem.model_dump(mode=\"json\")` plus `\"state\"` equal to `\"status\"`;\n  - view `all` (default) keeps today's order (the most recently changed records first), and `recently-changed` sorts by `changed_at`, newest first, rows without a change last;\n  - `query.filters` compared as text, and the facets counted on the filtered rows;\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n- `async def list_comments(self, company: str, request: int) -> List[RequestComment]`: oldest first. Raises `SEReadNotFoundError` when the company did not report the request.\n- `async def add_comment(self, company: str, request: int, posting: CommentPosting) -> RequestComment`: `created_at` is the clock's now. Raises `SEReadNotFoundError`.\n- `async def rate(self, company: str, request: int, giving: RatingGiving) -> RequestRating`: `rated_at` is now, and a later rating is appended and wins. Raises `SEReadNotFoundError`, and `SERequestStatusNotShippedError` when the request's last status is not `shipped`.\n- `async def get_factory_offer(self, company: str, request: int) -> FactoryOffer`:\n  - built from the company's newest app-channel notice of kind `factory-offer` on the request: `text`, `created_at` as `offered_at`, `factory_link`;\n  - plus the company's `RequestOfferChoice` when made;\n  - raises `SEReadNotFoundError` when there is no such notice, another company's request included.\n- `async def choose_factory_offer(self, company: str, request: int, choosing: OfferChoosing) -> FactoryOffer`:\n  - records one `RequestOfferChoice` (`chosen_at` now) and returns the offer with it;\n  - raises `SEReadNotFoundError` (no offer), and `SERequestStatusOfferChoiceMadeError` when a choice is already recorded;\n  - changes no status and writes no F19 link in P1.\n- New in `service/request/exceptions/request_status_errors.py`, subclasses of `SERequestStatusError`, exported by `service/request/exceptions/__init__.py`: `SERequestStatusNotShippedError`, `SERequestStatusOfferChoiceMadeError`.\n\n`backend/devops/src/erp_devops/service/request/vote.py`, `class RequestVoteService`:\n- `VIEWS: ClassVar[Tuple[ReadView, ...]] = (ReadView.ALL, ReadView.OPEN_COUNTED, ReadView.RECENTLY_CHANGED)`, `FACETS: ClassVar[Tuple[str, ...]] = (\"state\", \"request\", \"company\")`.\n- `async def list_company(self, query: RequestVoteQuery) -> RequestVotePage`:\n  - the rows of `votes.list_lines(query.company)` as `{\"request\": int, \"state\": str, \"company\": str, \"date\": \"YYYY-MM-DD\"}`, the date being `voted_at`'s date in UTC;\n  - view `all` (default) oldest first, `open-counted` only `counted`, and `recently-changed` newest first;\n  - `query.filters` compared as text, the facets on the filtered rows, and `new_this_month` the filtered rows whose date is in the clock's current month (UTC);\n  - raises `SEReadInvalidCursorError` and `SEReadInvalidViewError`.\n\nModels from `erp_models`: `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestStatusQuery`, `RequestVoteQuery`, `RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `FactoryOffer`, `RequestVotePage`, `ReadView` (the paths of K28's interface).",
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
      "K15",
      "K16"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/MyRequestsView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/MyRequestsView.vue` from its screen page and mock-ups, until K01's `e2e/tell-the-customer/my-requests.e2e.ts` passes once routed at `/my-requests` (K26).\n\nBuild it on:\n- `useRequestStatusStore` (`src/stores/requestStatus/requestStatus.ts`): the list of `GET /v1/request-statuses`, and the comments of `GET/POST /v1/request-statuses/{request}/comments`, with the draft kept on error;\n- `useRequestVoteStore` (`src/stores/requestVote/requestVote.ts`) for the vote of a declined request (UC-F25-14 2a);\n- `RequestStatusBadge.vue`, and the shared components `DataTable`, `FormField`, `EmptyState`, `ErrorMessage`, `OfflineBanner` and `PlaceholderRows` of `src/components/shared/`.\n\nThe view shows:\n- the planned release, the declined reason and vote, the triage target, and the comment added;\n- every state: normal, empty \"No request yet\", loading within 1 second (D408), error (D122), read-only (own company only) and offline (a banner, statuses readable, actions disabled).\n\nThe texts are K10's keys `myRequests.*`. Do not touch the routes or the locales.\n\nSpecifications:\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-14-my-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-14-*.html\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nPlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:\n- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};\n- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.\nHooks:\n- h1 t('myRequests.title'), shown at once.\n- One element per request with data-reference=<reference>, holding:\n  - the status label as its own element, exact text t('myRequests.status.<status>');\n  - exact t('myRequests.active') when request is null;\n  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;\n  - button t('myRequests.vote') when declined;\n  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.\n- After a send that succeeds, the row shows the text that was sent: the answer body is not read.\n- Button t('myRequests.refresh') reloads the list.\n- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).\n- Always shows the text t('myRequests.readOnly').\n- Empty: t('myRequests.empty.title').\n- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.\n- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.\n- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.\n- No other company or person name is rendered, and the page passes axe.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. Once K26 adds the route, `e2e/tell-the-customer/my-requests.e2e.ts` passes against the images of `compose.e2e.yaml`, checked by the verifier.",
    "interface": "frontend/devops/src/views/tell-the-customer/MyRequestsView.vue, default export, no props. Route /my-requests, name 'my-requests'. Data:\n- useRequestStatusStore: GET /v1/request-statuses ({items:[{reference, request, kind, status, release, reason, changed_at}], next_cursor, total}), and POST /v1/request-statuses/{request}/comments {text};\n- useRequestVoteStore.vote: POST /v1/request-votes {request_id}.\nHooks:\n- h1 t('myRequests.title'), shown at once.\n- One element per request with data-reference=<reference>, holding:\n  - the status label as its own element, exact text t('myRequests.status.<status>');\n  - exact t('myRequests.active') when request is null;\n  - t('myRequests.release',{release}) when planned or shipped, and the reason when declined;\n  - button t('myRequests.vote') when declined;\n  - when received, studied or planned, a textbox labelled t('myRequests.comment.label') and a button t('myRequests.comment.send'). A shipped row has no textbox.\n- After a send that succeeds, the row shows the text that was sent: the answer body is not read.\n- Button t('myRequests.refresh') reloads the list.\n- Every button, textbox and input in main is disabled when offline, or when no row takes an action (all shipped).\n- Always shows the text t('myRequests.readOnly').\n- Empty: t('myRequests.empty.title').\n- Loading: elements carrying the attribute data-placeholder-row, gone once loaded.\n- Error: role=alert (ErrorMessage) with the problem code and a button; the rows and the typed drafts are kept.\n- Offline: text t('myRequests.offline.banner'), rows kept, no request sent.\n- No other company or person name is rendered, and the page passes axe.",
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
    "brief": "Build `frontend/devops/src/views/tell-the-customer/ShippedView.vue` from its screen page and mock-ups, for the route `/shipped/:request`, until K02's `e2e/tell-the-customer/shipped.e2e.ts` passes once routed (K26).\n\nBuild it on `useRequestStatusStore`:\n- `loadNotices`: the newest notice of kind `shipped` for the request, with its release, text and AI disclosure, for the reporter and for a voter (UC-F25-15 2a);\n- `rate`: `PUT /v1/request-statuses/{request}/rating`, 1 to 5. It is offered only to the owner on a reporter's notice (`reporter` set), and hidden for a voter.\n\nAlso use the badge `RequestStatusBadge.vue`.\n\nShow every state: normal, loading within 1 second (D408), error (D122), read-only apart from the rating, and offline (the notices stay readable, with a banner, and the rating is disabled). The texts are `shipped.*`. Do not touch the routes or the locales.\n\nSpecifications:\n- S-F25-15: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-15-shipped.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-15-shipped-*.html and states/u13-owner/s-f25-15-*.html\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nPlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:\n- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};\n- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;\n- roles from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('shipped.title').\n- The newest notice of kind 'shipped' for :request, in an element with data-notice=<request>, showing:\n  - its text, and t('shipped.release',{release});\n  - t('shipped.aiDisclosed') when ai_disclosed;\n  - the status label exact t('shipped.status.<status>').\n- Rating, only for the owner role on a notice whose reporter is set:\n  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');\n  - t('shipped.rating.saved') after a 200.\n  - A voter's notice (reporter null) or an administrator shows no radiogroup.\n- Read-only: the text t('shipped.readOnly').\n- No shipped notice for :request: t('shipped.notFound').\n- Loading: data-placeholder-row elements, then the notice within 1 s.\n- Error: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/shipped.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/tell-the-customer/ShippedView.vue, default export. Route /shipped/:request, name 'shipped', the param being the request number. Data:\n- useRequestStatusStore.loadNotices: GET /v1/request-statuses/notices, a ListPage of {request, company, reporter, channel, kind, status, release, reason, text, ai_disclosed, factory_link, created_at};\n- rate: PUT /v1/request-statuses/{request}/rating {rating}, answering 200 {request, company, rating, rated_at} or a problem;\n- roles from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('shipped.title').\n- The newest notice of kind 'shipped' for :request, in an element with data-notice=<request>, showing:\n  - its text, and t('shipped.release',{release});\n  - t('shipped.aiDisclosed') when ai_disclosed;\n  - the status label exact t('shipped.status.<status>').\n- Rating, only for the owner role on a notice whose reporter is set:\n  - a radiogroup named t('shipped.rating.label') with radios named '1' to '5', and a button t('shipped.rating.save');\n  - t('shipped.rating.saved') after a 200.\n  - A voter's notice (reporter null) or an administrator shows no radiogroup.\n- Read-only: the text t('shipped.readOnly').\n- No shipped notice for :request: t('shipped.notFound').\n- Loading: data-placeholder-row elements, then the notice within 1 s.\n- Error: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), the notice kept, the rating disabled, nothing sent.",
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
    "brief": "Build `frontend/devops/src/views/tell-the-customer/CustomOfferView.vue` from its screen page and mock-ups, for the route `/custom-offer/:request`, until K03's `e2e/tell-the-customer/custom-offer.e2e.ts` passes once routed (K26).\n\nBuild it on `useFactoryOfferStore` and the roles of `src/stores/currentRoles/currentRoles.ts`:\n- **Owner:** reads the offer (`GET .../factory-offer`) and chooses Accept or Decline once (`POST .../factory-offer/choice`).\n  - After accepting, the screen says the choice is recorded for the feature factory (F19).\n  - After declining, it says the request stays public as a vote, with a link to `/public-requests` (BR-F25-17).\n- **Administrator:** reads the offer only.\n- **Maintainer (U47):** has the Offer the feature factory action (`POST .../factory-offer`) and no Accept or Decline.\n\nNo price shows: F19's priced offer is P11, and a line says the feature factory gives its price when it exists. Show every state: normal, loading within 1 second (D408), error (D122, the 409 of a second choice included), read-only, and offline (a banner, every action disabled, nothing queued). The texts are `customOffer.*`. Do not touch the routes or the locales.\n\nSpecifications:\n- S-F25-16: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-16-custom-offer.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-16-custom-offer-*.html, states/u13-owner/ and states/u47-simpleerp-maintainer/s-f25-16-*.html\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- Roadmap, F19 left for P11: docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n\nPlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:\n- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;\n- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;\n- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.\nRoles come from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('customOffer.title').\n- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').\n- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').\n  - After accepted: t('customOffer.accepted').\n  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.\n- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.\n- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.\n- A 404 on the read: t('customOffer.none').\n- Loading: data-placeholder-row elements.\n- Error, a 409 included: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/custom-offer.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/tell-the-customer/CustomOfferView.vue, default export. Route /custom-offer/:request, name 'custom-offer'. Data, through useFactoryOfferStore:\n- GET /v1/request-statuses/{request}/factory-offer answers {request, text, offered_at, factory_link, choice, chosen_at}, or a 404 problem;\n- POST .../factory-offer/choice {choice:'accepted'|'declined'} answers 201 with the offer, or a 409 problem;\n- POST /v1/request-statuses/{request}/factory-offer (maintainer) answers a 201 list, or a 409 problem.\nRoles come from useCurrentRolesStore (GET /v1/me {roles}).\nHooks:\n- h1 t('customOffer.title').\n- The offer: its text, t('customOffer.aiDisclosed'), t('customOffer.noPrice') (no price shown), and the badge exact t('customOffer.active').\n- Owner, with choice null: buttons t('customOffer.accept') and t('customOffer.decline').\n  - After accepted: t('customOffer.accepted').\n  - After declined: t('customOffer.declined') and a link t('customOffer.publicLink') to /public-requests.\n- Administrator: reads the offer, sees t('customOffer.readOnly'), and has no Accept or Decline.\n- Maintainer: button t('customOffer.makeOffer'), and no Accept or Decline.\n- A 404 on the read: t('customOffer.none').\n- Loading: data-placeholder-row elements.\n- Error, a 409 included: role=alert with the problem code and a button.\n- Offline: role=status t('connection.lost'), every button in main disabled, nothing sent.",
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
      "K18"
    ],
    "files": [
      "frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue"
    ],
    "brief": "Build `frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue` from its screen page and mock-ups, for the route `/requests-assistant`, until K04's `e2e/tell-the-customer/requests-assistant.e2e.ts` passes once routed (K26).\n\nBuild it on `useRequestsAssistantStore`, which talks to T1.27's A2A agent `POST /a2a/` with structured skills, and on the badge `RequestStatusBadge.vue`.\n- **Asking:** the example questions, each one skill, and a request number field when the skill needs one. Free text is not interpreted in P1, since the assistant (F3) is P3.\n- **Answers:** statuses in plain words from the outcome.\n- **Writes:** a vote or a comment asks for the user's confirmation, then is resent confirmed.\n- **Refusal:** another company's request is refused (D122).\n- **States:** empty (the example questions), loading within 1 second (D408), error (the question kept), read-only (own company only), and offline. Offline, the assistant says it is offline and the question is queued; once the network is back, `flush` sends it and a notification shows (D182).\n\nThe texts are `requestsAssistant.*`. Do not touch the routes or the locales.\n\nSpecifications:\n- S-F25-20: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-20-requests-assistant.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-20-requests-assistant-*.html, states/u13-owner/ and states/u07-administrator/s-f25-20-*.html\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n\nPlaceholderRows of src/components/shared has no data-placeholder-row attribute, so the views K19 to K22 put the attribute on their own placeholder elements.\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:\n- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};\n- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.\nHooks:\n- h1 t('requestsAssistant.title').\n- Empty: one button per example, named t('requestsAssistant.examples.<key>'):\n  - statusOne: request-status-get;\n  - statusAll: request-status-list;\n  - votes: request-vote-list;\n  - vote: request-vote-cast;\n  - withdraw: request-vote-withdraw;\n  - comment: request-comment-add.\n- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').\n- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.\n- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.\n- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.\n- Loading: data-placeholder-row.\n- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/requests-assistant.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/tell-the-customer/RequestsAssistantView.vue, default export. Route /requests-assistant, name 'requests-assistant'. Data: useRequestsAssistantStore, which calls POST /a2a/:\n- the request is JSON-RPC 2.0 message/send, with one data part {skill, arguments, confirmed};\n- the answer is read from result.status.state (completed|input-required|rejected|failed), result.status.message.parts[0].text and result.artifacts[0].parts[0].data {tool, status, message, http_status, content}.\nHooks:\n- h1 t('requestsAssistant.title').\n- Empty: one button per example, named t('requestsAssistant.examples.<key>'):\n  - statusOne: request-status-get;\n  - statusAll: request-status-list;\n  - votes: request-vote-list;\n  - vote: request-vote-cast;\n  - withdraw: request-vote-withdraw;\n  - comment: request-comment-add.\n- Textboxes t('requestsAssistant.request') (the request number) and t('requestsAssistant.comment'), and a button t('requestsAssistant.ask').\n- The conversation is role=log named t('requestsAssistant.conversation'), each answer showing its text.\n- input-required: buttons t('requestsAssistant.confirm') and t('requestsAssistant.cancel'). Confirm resends the call with confirmed true.\n- rejected or failed: role=alert with the outcome message and a button, and the typed values are kept.\n- Loading: data-placeholder-row.\n- Offline: role=status t('connection.lost') and the text t('requestsAssistant.queued'). On reconnect the queue is sent, and a role=status shows t('requestsAssistant.answeredOffline',{count}).",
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
    "brief": "Build `frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue` from its screen page and mock-ups, for the route `/public-requests`, until K05's `e2e/tell-the-customer/public-requests.e2e.ts` passes once routed (K26).\n\nBuild it on `useRequestVoteStore` (`GET /v1/request-votes/public`, `POST /v1/request-votes`, `DELETE /v1/request-votes/{request}`), the roles of `src/stores/currentRoles/currentRoles.ts` and the badge `RequestStatusBadge.vue`.\n\nThe view shows:\n- the columns Request, Status and reason, and Votes, with no company or person name ever rendered (BR-F25-17);\n- Vote and Withdraw for owners and administrators, and read-only for employees;\n- a second vote refused, shown as the error (D122);\n- a request studied again past the threshold, in plain words;\n- every state: empty \"No declined request\", loading within 1 second (D408), and offline (the list stays visible, voting disabled, a banner).\n\nThe texts are `publicRequests.*`. Do not touch the routes or the locales.\n\nSpecifications:\n- S-F25-24: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-24-public-requests.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/states/s-f25-24-public-requests-*.html, states/u13-owner/ and states/u07-administrator/s-f25-24-*.html\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- D120: docs/specs/06-decisions/ux/d120-png-mockups.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:\n- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};\n- POST /v1/request-votes {request_id}: 201, or a 409 problem;\n- DELETE /v1/request-votes/{request}: 204.\n- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.\n- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.\nRoles come from useCurrentRolesStore (GET /v1/me).\nHooks:\n- h1 t('publicRequests.title').\n- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').\n- One row per request: its title, the status exact t('publicRequests.status.<status>'), the reason and the count.\n- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.\n- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.\n- Employee: role=status t('publicRequests.readOnly'), and no buttons.\n- Empty: t('publicRequests.empty'), and no data row.\n- Error: role=alert with the problem title, detail and code, and a button.\n- Offline: role=status t('connection.lost'), the list kept, voting disabled.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/tell-the-customer/public-requests.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/tell-the-customer/PublicRequestsView.vue, default export. Route /public-requests, name 'public-requests'. Data, through useRequestVoteStore:\n- GET /v1/request-votes/public: items {request, title, reason, votes, voted, declined_at, status};\n- POST /v1/request-votes {request_id}: 201, or a 409 problem;\n- DELETE /v1/request-votes/{request}: 204.\n- After a vote or a withdrawal, the list is read again, so the count and the status come from the server.\n- Each row keeps request and voted beside toPublicRequest(raw). Company and person are never kept, nor rendered in the DOM.\nRoles come from useCurrentRolesStore (GET /v1/me).\nHooks:\n- h1 t('publicRequests.title').\n- A table, aria-busy='true' while loading, with columnheaders t('publicRequests.column.request'|'status'|'votes').\n- One row per request: its title, the status exact t('publicRequests.status.<status>'), the reason and the count.\n- The vote badge: t('publicRequests.vote.counted') when voted, t('publicRequests.vote.withdrawn') after a withdrawal in this session.\n- Owner and administrator: button t('publicRequests.action.vote') when not voted, t('publicRequests.action.withdraw') when voted, and none on a shipped row.\n- Employee: role=status t('publicRequests.readOnly'), and no buttons.\n- Empty: t('publicRequests.empty'), and no data row.\n- Error: role=alert with the problem title, detail and code, and a button.\n- Offline: role=status t('connection.lost'), the list kept, voting disabled.",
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
    "brief": "Build `frontend/devops/src/views/lists/RequestStatusListView.vue`, the aggregated list S-F25-L09, for the route `/request-status`, until K06's `e2e/lists/request-status.e2e.ts` passes once routed (K26).\n\nBuild it on `useRequestStatusStore`, the badge `RequestStatusBadge.vue`, and the shared aggregated-list components of `src/components/shared/` (`DataTable`, `FacetPanel`, `KpiStrip`, `CountChart`), unchanged. The list reads `GET /v1/request-statuses` with `cursor`, `limit` 50, `view` (`all`, `recently-changed`) and the filters `state` and `status`. It shows the server's `total` and `facets`; the facets are not computed in the browser.\n\nThe list shows:\n- the columns Request and Status, and the facets State and Status;\n- the KPI count and the chart of count by state;\n- the saved views All and Recently changed;\n- the bulk bar, and Open going to `/my-requests`;\n- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry;\n- on the phone, the table scrolls sideways and the facets become a drawer;\n- the first page within 1 second (D408).\n\nThe texts are `requestStatus.*` and `lists.*`.\n\nSpecifications:\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l09-request-status-*.html\n- E-F25-09: docs/specs/02-functional/f25-devops-agents/data/e-f25-09-request-status.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/lists/RequestStatusListView.vue, default export, no props. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, CountChart, ErrorMessage) the way views/shared/AggregatedList.vue does. AggregatedList itself is neither used nor changed: it reads lists.<id>.* keys.\nData: useRequestStatusStore.load sends GET /v1/request-statuses?limit=50[&cursor][&view][&state][&status], which answers {items:[{reference, request, state, status, ...}], next_cursor, total, facets:{state, status}}. The first request has limit=50 and no cursor.\nHooks:\n- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');\n- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '<t(requestStatus.status.<v>)> <count>';\n- both regions and the table are aria-busy='true' while loading;\n- columnheaders t('requestStatus.column.request'|'status');\n- each row has a checkbox, the exact t('requestStatus.status.<status>'), and a link whose name starts with t('lists.open'), to /my-requests;\n- role=status t('lists.resultCount',{shown,total});\n- a checked facet sends its parameter and shows a chip t('lists.removeFilter',{filter});\n- t('lists.noResult') with t('lists.clearFilters'), and empty t('requestStatus.empty');\n- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- a 'View: <label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');\n- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape, which refocuses the button.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/request-status.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/lists/RequestStatusListView.vue, default export, no props. Route /request-status, name 'request-status'. It composes src/components/shared (KpiStrip, FacetPanel, DataTable, CountChart, ErrorMessage) the way views/shared/AggregatedList.vue does. AggregatedList itself is neither used nor changed: it reads lists.<id>.* keys.\nData: useRequestStatusStore.load sends GET /v1/request-statuses?limit=50[&cursor][&view][&state][&status], which answers {items:[{reference, request, state, status, ...}], next_cursor, total, facets:{state, status}}. The first request has limit=50 and no cursor.\nHooks:\n- region t('lists.kpi'), with the total and t('requestStatus.kpi.count');\n- region t('lists.facets'), with the groups t('requestStatus.facet.state'|'status') and checkboxes named '<t(requestStatus.status.<v>)> <count>';\n- both regions and the table are aria-busy='true' while loading;\n- columnheaders t('requestStatus.column.request'|'status');\n- each row has a checkbox, the exact t('requestStatus.status.<status>'), and a link whose name starts with t('lists.open'), to /my-requests;\n- role=status t('lists.resultCount',{shown,total});\n- a checked facet sends its parameter and shows a chip t('lists.removeFilter',{filter});\n- t('lists.noResult') with t('lists.clearFilters'), and empty t('requestStatus.empty');\n- region t('lists.bulk') with t('lists.selected',{count}) and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- a 'View: <label>' button opening the menuitems t('lists.view.all'|'lists.view.recently-changed');\n- on the phone, t('lists.scrollHint'), and a dialog 'Facets' opened by a button and closed by Escape, which refocuses the button.",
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
    "brief": "Build `frontend/devops/src/views/lists/VotesListView.vue`, the aggregated list S-F25-L14, for the route `/votes`, until K06's `e2e/lists/votes.e2e.ts` passes once routed (K26).\n\nBuild it on `useRequestVoteStore` and the shared aggregated-list components, unchanged. The list reads `GET /v1/request-votes` with `cursor`, `limit` 50, `view` (`all`, `open-counted`, `recently-changed`) and the filters `state`, `request` and `company`. The server answers only the caller company's votes, with `facets`, `total` and `new_this_month`.\n\nThe list shows:\n- the columns Request, State (Counted, Withdrawn), Company and Date;\n- the facets State, Request and Company;\n- the KPIs count and new this month, from the server;\n- the saved views All, Open: Counted and Recently changed;\n- Open going to `/approvals`;\n- the states Loading, Listed, Filtered, No result, Empty, Selected and Error with Retry, with the phone layout;\n- the first page within 1 second (D408).\n\nNo inline edit of the date in P1: no use case changes a vote's date, and the API has no such path. This list is not the public one, and shows the user's own company only.\n\nSpecifications:\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Mock-ups: docs/specs/04-ux/mockups/src/f25-devops-agents/lists/s-f25-l14-votes-*.html\n- E-F25-14: docs/specs/02-functional/f25-devops-agents/data/e-f25-14-vote.md\n- Performance: docs/specs/05-non-functional/performance.md\n- D408: docs/specs/06-decisions/technical/d408-performance-and-profiles.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/views/lists/VotesListView.vue, default export, no props. Route /votes, name 'votes'. It is built like RequestStatusListView, from src/components/shared.\nData: useRequestVoteStore.loadVotes sends GET /v1/request-votes?limit=50[&cursor][&view][&state][&request][&company], which answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked.\nHooks:\n- region t('lists.kpi'), with the total, t('votes.kpi.count'), new_this_month and t('votes.kpi.newThisMonth');\n- region t('lists.facets'), with the groups t('votes.facet.state'|'request'|'company') and checkboxes named '<label> <count>': the state label is t('votes.state.<v>'), and request and company are shown as sent;\n- the KPI strip, the facets and the table are aria-busy='true' while loading;\n- columnheaders t('votes.column.request'|'state'|'company'|'date');\n- each row has a checkbox, t('votes.state.<state>'), and a link whose name starts with t('lists.open'), to /approvals;\n- a 'View: <label>' button opening the menuitems t('lists.view.all'), t('votes.view.openCounted') and t('lists.view.recently-changed'), which send all, open-counted and recently-changed;\n- role=status t('lists.resultCount'), a chip t('lists.removeFilter'), and t('lists.noResult') with t('lists.clearFilters');\n- empty t('votes.empty');\n- region t('lists.bulk') with t('lists.selected') and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- on the phone, t('lists.scrollHint') and the 'Facets' drawer.",
    "done_when": "Lint and typecheck of `./frontend/devops` pass. After K26, `e2e/lists/votes.e2e.ts` passes against the images of `compose.e2e.yaml`.",
    "interface": "frontend/devops/src/views/lists/VotesListView.vue, default export, no props. Route /votes, name 'votes'. It is built like RequestStatusListView, from src/components/shared.\nData: useRequestVoteStore.loadVotes sends GET /v1/request-votes?limit=50[&cursor][&view][&state][&request][&company], which answers {items:[{request, state, company, date}], next_cursor, total, new_this_month, facets:{state, request, company}}. It sends no company parameter unless one is picked.\nHooks:\n- region t('lists.kpi'), with the total, t('votes.kpi.count'), new_this_month and t('votes.kpi.newThisMonth');\n- region t('lists.facets'), with the groups t('votes.facet.state'|'request'|'company') and checkboxes named '<label> <count>': the state label is t('votes.state.<v>'), and request and company are shown as sent;\n- the KPI strip, the facets and the table are aria-busy='true' while loading;\n- columnheaders t('votes.column.request'|'state'|'company'|'date');\n- each row has a checkbox, t('votes.state.<state>'), and a link whose name starts with t('lists.open'), to /approvals;\n- a 'View: <label>' button opening the menuitems t('lists.view.all'), t('votes.view.openCounted') and t('lists.view.recently-changed'), which send all, open-counted and recently-changed;\n- role=status t('lists.resultCount'), a chip t('lists.removeFilter'), and t('lists.noResult') with t('lists.clearFilters');\n- empty t('votes.empty');\n- region t('lists.bulk') with t('lists.selected') and t('lists.clearSelection');\n- role=alert with t('lists.retry');\n- on the phone, t('lists.scrollHint') and the 'Facets' drawer.",
    "wave": 5
  },
  {
    "id": "K36",
    "title": "Request status and vote endpoints as standard FastAPI routers, with the new routes and their assistant tools",
    "agent": "implementer",
    "depends_on": [
      "K31",
      "K35",
      "K39"
    ],
    "files": [
      "backend/devops/src/erp_devops/api/v1/request/status.py",
      "backend/devops/src/erp_devops/api/v1/request/vote.py",
      "backend/devops/src/erp_devops/api/app.py",
      "backend/devops/src/erp_devops/api/dependencies.py",
      "backend/devops/src/erp_devops/api/exception_handlers/run_problem.py",
      "backend/devops/conf/catalogs/assistant-tools.yaml",
      "backend/devops/tests/api/openapi-before.json"
    ],
    "brief": "Convert `RequestStatusRouter` (`api/v1/request/status.py`) and `RequestVoteRouter` (`api/v1/request/vote.py`) of `backend/devops` into standard FastAPI routers. Add the new routes of T1.35 the same way, until K31's tests and every test of `backend/devops/tests/api` pass unchanged. The owner's rule of 2026-12-09 decides the shape.\n- Every endpoint follows `api/v1/devops_agent/devops_agent.py`: a module-level `router = APIRouter(prefix=..., tags=[...])` and module-level decorated `async def` endpoints.\n- Each endpoint takes its service through a `Depends(get_<x>)` provider of `api/dependencies.py`, and its logger through `Depends(get_logger)`. The provider reads the service that `AppFactory` stored on `app.state`.\n- A router module holds only `router` and its endpoints, with no class, constant or helper function (AGENT.md, File shape).\n\nDo not touch the other five `ResourceRouter`s (budget, copy, cost, quality, vulnerability_case), `api/v1/resource.py` or `api/role_guard.py`: a later ticket converts them.\n\nWhat stays exactly as today:\n- every path, method, role, status code, body and problem, every summary and tag, and the route order;\n- the operationIds, which come from the function names.\n\nThe routes:\n- **New (K31's interface):** the comments (UC-F25-14), the owner's rating (UC-F25-15), the offer read and the owner's one choice (UC-F25-16), the view and filters of the request list (S-F25-L09), and the company's own votes (S-F25-L14).\n- **No business rule:** each endpoint validates its body with the `erp_models` model, calls the service, and logs at `INFO` what it did, never the company or a text.\n\nThe other files:\n- **`app.py`:** store `request_status_service` and `request_vote_service` on `app.state`, the vote service built on the status service as today. Include `status.router` and `vote.router`. Replace the `Notes:` bullet that says the two services are passed to their routers.\n- **`dependencies.py`:** add `get_request_status_service` and `get_request_vote_service`, written like `get_devops_agent_service`.\n- **`run_problem.py`:** map the two new service errors to 409 and the new model exceptions to 422.\n- **`assistant-tools.yaml`:** add the six tools (BR-F3-34, T1.27), with `excluded` unchanged.\n- **`openapi-before.json`:** regenerate it from `AppFactory(DevOpsConfig()).build().openapi()`, with `json.dumps(..., indent=2, sort_keys=True)`.\n\nEvery endpoint's docstring is its OpenAPI description, a `\\f` line, then its Google sections (AGENT.md).\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- UC-F25-20: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-20-ask-the-assistant-about-my-requests.md\n- UC-F25-24: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-24-vote-on-declined-requests.md\n- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- D576: docs/specs/06-decisions/technical/d576-repository-layout-after-mega-trends.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- Roadmap (T1.26, T1.27): docs/specs/00-vision/roadmap/phases/02-p1-devops-agents.md\n\nInterface (the tests and the code meet on it): Shape: like `api/v1/devops_agent/devops_agent.py`. Each module holds only `router` and its decorated `async def` endpoints. Each endpoint takes `company: Annotated[str, Depends(get_company)]` where it reads the company, `service` (status) or `votes` (vote) through `Depends(get_request_status_service)` or `Depends(get_request_vote_service)`, and `logger: Annotated[Logger, Depends(get_logger)]`. Roles are written inline in each decorator, `dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))]` and so on, from RoleGuard's existing ClassVars. JSON bodies are `Annotated[Dict[str, JsonValue], Body(description=...)]`, validated in the endpoint with `<Model>.model_validate(payload)`: a `ValidationError` or a model `SEInvalid*` exception is answered 422 by `RunProblemHandler`.\n\n`api/v1/request/status.py`: `router = APIRouter(prefix=\"/v1/request-statuses\", tags=[\"Request statuses\"])`. Its routes, in this order (function name, summary, roles, answers):\n1. POST `/github-events`, `record_event`, 'Record one GitHub event on a request.', maintainer. 200, the list of changes.\n2. GET `/notices`, `notices`, 'Page the in-app notices of the company.', owner and administrator. Query `cursor` and `limit` (1 to 50, default 50). Answers a ListPage.\n3. GET `\"\"`, `statuses`, 'Page the requests of the company with their status.', owner and administrator.\n   - Query: `cursor`, `limit`, `view`, `state`, and `status_filter: Annotated[Optional[str], Query(alias=\"status\")] = None`.\n   - It calls `RequestStatusQuery(company, cursor, limit, view, state, status)`, then `service.list`.\n   - Answers a ListPage, or a 422 problem.\n4. GET `/{request_id}`, `async def get_status` declared with `name=\"status\"`, 'Give the status of one request of the company.', owner and administrator. Answers RequestStatusItem, or a 404 problem.\n5. POST `/{request_id}/factory-offer`, `offer_factory`, 'Decline a need of one company and offer the feature factory.', maintainer. Answers 201 with the list of notices, or a 409 problem.\n6. GET `/{request_id}/factory-offer`, `factory_offer`, 'Give the feature-factory offer made to the company on one request.', owner and administrator. Answers 200 FactoryOffer, or a 404 problem.\n7. POST `/{request_id}/factory-offer/choice`, `choose_factory_offer`, 'Accept or decline the feature-factory offer.', owner.\n   - Body: OfferChoosing `{\"choice\": \"accepted\"|\"declined\"}`.\n   - Answers 201 FactoryOffer, or a 404, 409 or 422 problem.\n8. GET `/{request_id}/comments`, `list_comments`, 'List the comments of the company on one of its requests.', owner and administrator. Answers 200, a list of RequestComment, or a 404 problem.\n9. POST `/{request_id}/comments`, `add_comment`, 'Comment on one request of the company.', owner and administrator.\n   - Body: CommentPosting `{\"text\"}`.\n   - Answers 201 RequestComment, or a 404 or 422 problem.\n10. PUT `/{request_id}/rating`, `rate`, 'Rate a shipped feature the company asked for.', owner.\n    - Body: RatingGiving `{\"rating\": 1..5}`.\n    - Answers 200 RequestRating, or a 404, 409 (not shipped) or 422 problem.\n\n`request_id` is `Annotated[int, Path(ge=1, description=\"The request number.\")]`.\n\n`api/v1/request/vote.py`: `router = APIRouter(prefix=\"/v1/request-votes\", tags=[\"Request votes\"])`. Every route is for owner and administrator.\n1. GET `\"\"`, `company_votes`, 'Page the votes of the company.'\n   - Query: `cursor`, `limit` (1 to 50), `view` (all, open-counted, recently-changed), `state`, `request`, and `voter: Annotated[Optional[str], Query(alias=\"company\")] = None`.\n   - It calls `RequestVoteQuery`, then `votes.list_company`.\n   - Answers 200 RequestVotePage, the caller company's lines only, or a 422 problem.\n2. GET `/public`, `public`, 'Page the declined requests that stay public as votes.' Answers a ListPage.\n3. POST `\"\"`, `cast`, 'Vote on a declined request.'\n   - The body is checked inline as today: exactly the key `request_id`, an int that is not a bool. Otherwise it logs at ERROR and raises `SEVoteCastingInvalidRequest`, answered 422.\n   - Then `VoteCasting(request, company)`.\n   - Answers 201 `{request_id, state, voted_at}`, or a 409 problem.\n4. DELETE `/{request_id}`, `withdraw`, 'Withdraw the vote of the company on a declined request.' Answers 204, or a 404 problem.\n\n`api/dependencies.py` adds:\n- `def get_request_status_service(request: Request) -> RequestStatusService`, reading `request.app.state.request_status_service`;\n- `def get_request_vote_service(request: Request) -> RequestVoteService`, reading `request.app.state.request_vote_service`.\nBoth are written like `get_devops_agent_service`, with a DEBUG log.\n\n`api/app.py`, `AppFactory`:\n- `application.state.request_status_service = RequestStatusService(request_status, intake)`;\n- `application.state.request_vote_service = RequestVoteService(request_status, intake, statuses=<that status service>)`;\n- it includes `status_router` and `vote_router` (`from erp_devops.api.v1.request.status import router as status_router`, and the same for vote);\n- its Notes say the two services are stored on `app.state` like the others.\n\n`api/exception_handlers/run_problem.py`:\n- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`;\n- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base exception of `RequestStatusQuery` join `INVALID_REQUESTS` (422).\n\n`conf/catalogs/assistant-tools.yaml` adds six tools (name, method, path, roles, effect), with `excluded` unchanged:\n- request-comment-list: GET /v1/request-statuses/{request_id}/comments, owner and administrator, read;\n- request-comment-add: POST /v1/request-statuses/{request_id}/comments, owner and administrator, write;\n- request-rating-give: PUT /v1/request-statuses/{request_id}/rating, owner, write;\n- request-factory-offer-get: GET /v1/request-statuses/{request_id}/factory-offer, owner and administrator, read;\n- request-factory-offer-choose: POST /v1/request-statuses/{request_id}/factory-offer/choice, owner, write;\n- request-vote-company-list: GET /v1/request-votes, owner and administrator, read.\n\n`tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and an indent of 2.\n\n**Plan change of 2026-12-09 (TKT-19, third):** `backend/devops/tests/api/test_app.py` counted 43 endpoint routes and `backend/devops/tests/api/assistant_mcp_server/test_assistant_mcp_server_tools_list.py` listed the old read tools only; K39 updates both to the six new routes and the three new read tools. Do not edit those files.",
    "done_when": "`uv run --package devops pytest backend/devops/tests -n 2` passes, `tests/api/test_app.py`, `tests/api/test_openapi.py`, `tests/api/tool_runner/` and `tests/api/assistant_mcp_server/` included. `uv run pytest tests/conventions -n 2`, `uv run ruff check backend/devops` and `uv run mypy backend/devops/src` pass. `grep -n 'class \\|ResourceRouter' backend/devops/src/erp_devops/api/v1/request/status.py backend/devops/src/erp_devops/api/v1/request/vote.py` prints nothing.",
    "interface": "Shape: like `api/v1/devops_agent/devops_agent.py`. Each module holds only `router` and its decorated `async def` endpoints. Each endpoint takes `company: Annotated[str, Depends(get_company)]` where it reads the company, `service` (status) or `votes` (vote) through `Depends(get_request_status_service)` or `Depends(get_request_vote_service)`, and `logger: Annotated[Logger, Depends(get_logger)]`. Roles are written inline in each decorator, `dependencies=[Depends(RoleGuard((RoleGuard.OWNER, RoleGuard.ADMINISTRATOR)))]` and so on, from RoleGuard's existing ClassVars. JSON bodies are `Annotated[Dict[str, JsonValue], Body(description=...)]`, validated in the endpoint with `<Model>.model_validate(payload)`: a `ValidationError` or a model `SEInvalid*` exception is answered 422 by `RunProblemHandler`.\n\n`api/v1/request/status.py`: `router = APIRouter(prefix=\"/v1/request-statuses\", tags=[\"Request statuses\"])`. Its routes, in this order (function name, summary, roles, answers):\n1. POST `/github-events`, `record_event`, 'Record one GitHub event on a request.', maintainer. 200, the list of changes.\n2. GET `/notices`, `notices`, 'Page the in-app notices of the company.', owner and administrator. Query `cursor` and `limit` (1 to 50, default 50). Answers a ListPage.\n3. GET `\"\"`, `statuses`, 'Page the requests of the company with their status.', owner and administrator.\n   - Query: `cursor`, `limit`, `view`, `state`, and `status_filter: Annotated[Optional[str], Query(alias=\"status\")] = None`.\n   - It calls `RequestStatusQuery(company, cursor, limit, view, state, status)`, then `service.list`.\n   - Answers a ListPage, or a 422 problem.\n4. GET `/{request_id}`, `async def get_status` declared with `name=\"status\"`, 'Give the status of one request of the company.', owner and administrator. Answers RequestStatusItem, or a 404 problem.\n5. POST `/{request_id}/factory-offer`, `offer_factory`, 'Decline a need of one company and offer the feature factory.', maintainer. Answers 201 with the list of notices, or a 409 problem.\n6. GET `/{request_id}/factory-offer`, `factory_offer`, 'Give the feature-factory offer made to the company on one request.', owner and administrator. Answers 200 FactoryOffer, or a 404 problem.\n7. POST `/{request_id}/factory-offer/choice`, `choose_factory_offer`, 'Accept or decline the feature-factory offer.', owner.\n   - Body: OfferChoosing `{\"choice\": \"accepted\"|\"declined\"}`.\n   - Answers 201 FactoryOffer, or a 404, 409 or 422 problem.\n8. GET `/{request_id}/comments`, `list_comments`, 'List the comments of the company on one of its requests.', owner and administrator. Answers 200, a list of RequestComment, or a 404 problem.\n9. POST `/{request_id}/comments`, `add_comment`, 'Comment on one request of the company.', owner and administrator.\n   - Body: CommentPosting `{\"text\"}`.\n   - Answers 201 RequestComment, or a 404 or 422 problem.\n10. PUT `/{request_id}/rating`, `rate`, 'Rate a shipped feature the company asked for.', owner.\n    - Body: RatingGiving `{\"rating\": 1..5}`.\n    - Answers 200 RequestRating, or a 404, 409 (not shipped) or 422 problem.\n\n`request_id` is `Annotated[int, Path(ge=1, description=\"The request number.\")]`.\n\n`api/v1/request/vote.py`: `router = APIRouter(prefix=\"/v1/request-votes\", tags=[\"Request votes\"])`. Every route is for owner and administrator.\n1. GET `\"\"`, `company_votes`, 'Page the votes of the company.'\n   - Query: `cursor`, `limit` (1 to 50), `view` (all, open-counted, recently-changed), `state`, `request`, and `voter: Annotated[Optional[str], Query(alias=\"company\")] = None`.\n   - It calls `RequestVoteQuery`, then `votes.list_company`.\n   - Answers 200 RequestVotePage, the caller company's lines only, or a 422 problem.\n2. GET `/public`, `public`, 'Page the declined requests that stay public as votes.' Answers a ListPage.\n3. POST `\"\"`, `cast`, 'Vote on a declined request.'\n   - The body is checked inline as today: exactly the key `request_id`, an int that is not a bool. Otherwise it logs at ERROR and raises `SEVoteCastingInvalidRequest`, answered 422.\n   - Then `VoteCasting(request, company)`.\n   - Answers 201 `{request_id, state, voted_at}`, or a 409 problem.\n4. DELETE `/{request_id}`, `withdraw`, 'Withdraw the vote of the company on a declined request.' Answers 204, or a 404 problem.\n\n`api/dependencies.py` adds:\n- `def get_request_status_service(request: Request) -> RequestStatusService`, reading `request.app.state.request_status_service`;\n- `def get_request_vote_service(request: Request) -> RequestVoteService`, reading `request.app.state.request_vote_service`.\nBoth are written like `get_devops_agent_service`, with a DEBUG log.\n\n`api/app.py`, `AppFactory`:\n- `application.state.request_status_service = RequestStatusService(request_status, intake)`;\n- `application.state.request_vote_service = RequestVoteService(request_status, intake, statuses=<that status service>)`;\n- it includes `status_router` and `vote_router` (`from erp_devops.api.v1.request.status import router as status_router`, and the same for vote);\n- its Notes say the two services are stored on `app.state` like the others.\n\n`api/exception_handlers/run_problem.py`:\n- `SERequestStatusNotShippedError` and `SERequestStatusOfferChoiceMadeError` map to `(ProblemHandler.REQUEST_CODE, 409)`;\n- `SEInvalidCommentPostingException`, `SEInvalidRatingGivingException`, `SEInvalidOfferChoosingException`, `SEInvalidRequestVoteQueryException` and the base exception of `RequestStatusQuery` join `INVALID_REQUESTS` (422).\n\n`conf/catalogs/assistant-tools.yaml` adds six tools (name, method, path, roles, effect), with `excluded` unchanged:\n- request-comment-list: GET /v1/request-statuses/{request_id}/comments, owner and administrator, read;\n- request-comment-add: POST /v1/request-statuses/{request_id}/comments, owner and administrator, write;\n- request-rating-give: PUT /v1/request-statuses/{request_id}/rating, owner, write;\n- request-factory-offer-get: GET /v1/request-statuses/{request_id}/factory-offer, owner and administrator, read;\n- request-factory-offer-choose: POST /v1/request-statuses/{request_id}/factory-offer/choice, owner, write;\n- request-vote-company-list: GET /v1/request-votes, owner and administrator, read.\n\n`tests/api/openapi-before.json` is regenerated from `AppFactory(DevOpsConfig()).build().openapi()`, with sorted keys and an indent of 2.",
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
    "brief": "Add these lazily imported routes to `frontend/devops/src/router/routes.ts`, with their `titleKey` and the role guard of `src/router/requireRole.ts` as the other devops routes use it. The paths are the ones the Playwright tests K01 to K06 open:\n- `/my-requests` to MyRequestsView;\n- `/shipped/:request` to ShippedView;\n- `/custom-offer/:request` to CustomOfferView;\n- `/requests-assistant` to RequestsAssistantView;\n- `/public-requests` to PublicRequestsView;\n- `/request-status` to RequestStatusListView;\n- `/votes` to VotesListView.\n\nIn `src/navigation/items.ts`, add the DevOps agents menu entries My requests, Public requests, Requests assistant, Request status and Votes (D495, as the lists' Entry points say), with K10's `nav.*` keys. Keep T1.09's entries and routes.\n\nSpecifications:\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- S-F25-14: docs/specs/02-functional/f25-devops-agents/screens/05-tell-the-customer/s-f25-14-my-requests.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n\nInterface (the tests and the code meet on it): frontend/devops/src/router/routes.ts: add these lazily imported RouteRecordRaw entries to the exported routes array (keep the others).\n- {path:'/my-requests', name:'my-requests', component:()=>import('@/views/tell-the-customer/MyRequestsView.vue'), meta:{titleKey:'myRequests.title'}}\n- {path:'/shipped/:request', name:'shipped', component:()=>import('@/views/tell-the-customer/ShippedView.vue'), meta:{titleKey:'shipped.title'}}\n- {path:'/custom-offer/:request', name:'custom-offer', component:()=>import('@/views/tell-the-customer/CustomOfferView.vue'), meta:{titleKey:'customOffer.title'}}\n- {path:'/requests-assistant', name:'requests-assistant', component:()=>import('@/views/tell-the-customer/RequestsAssistantView.vue'), meta:{titleKey:'requestsAssistant.title'}}\n- {path:'/public-requests', name:'public-requests', component:()=>import('@/views/tell-the-customer/PublicRequestsView.vue'), meta:{titleKey:'publicRequests.title'}}\n- {path:'/request-status', name:'request-status', component:()=>import('@/views/lists/RequestStatusListView.vue'), meta:{titleKey:'requestStatus.title'}}\n- {path:'/votes', name:'votes', component:()=>import('@/views/lists/VotesListView.vue'), meta:{titleKey:'votes.title'}}\nThey carry no meta.roles: the integrated Playwright tests stub no GET /v1/me, and the server refuses by company and role.\n\nsrc/navigation/items.ts: append these NavigationItem entries ({id, labelKey, to, icon}, icons from lucide-vue-next):\n- {id:'my-requests', labelKey:'nav.myRequests', to:'/my-requests', icon:Inbox}\n- {id:'public-requests', labelKey:'nav.publicRequests', to:'/public-requests', icon:ThumbsUp}\n- {id:'requests-assistant', labelKey:'nav.requestsAssistant', to:'/requests-assistant', icon:Bot}\n- {id:'request-status', labelKey:'nav.requestStatus', to:'/request-status', icon:ListChecks}\n- {id:'votes', labelKey:'nav.votes', to:'/votes', icon:Vote}",
    "done_when": "`pnpm --filter ./frontend/devops run lint`, `run typecheck` and `run test` pass, and every Playwright file of K01 to K06 passes against the images of `compose.e2e.yaml` (`pnpm --filter ./frontend/devops exec playwright test -c e2e/playwright.config.ts e2e/tell-the-customer e2e/lists`).",
    "interface": "frontend/devops/src/router/routes.ts: add these lazily imported RouteRecordRaw entries to the exported routes array (keep the others).\n- {path:'/my-requests', name:'my-requests', component:()=>import('@/views/tell-the-customer/MyRequestsView.vue'), meta:{titleKey:'myRequests.title'}}\n- {path:'/shipped/:request', name:'shipped', component:()=>import('@/views/tell-the-customer/ShippedView.vue'), meta:{titleKey:'shipped.title'}}\n- {path:'/custom-offer/:request', name:'custom-offer', component:()=>import('@/views/tell-the-customer/CustomOfferView.vue'), meta:{titleKey:'customOffer.title'}}\n- {path:'/requests-assistant', name:'requests-assistant', component:()=>import('@/views/tell-the-customer/RequestsAssistantView.vue'), meta:{titleKey:'requestsAssistant.title'}}\n- {path:'/public-requests', name:'public-requests', component:()=>import('@/views/tell-the-customer/PublicRequestsView.vue'), meta:{titleKey:'publicRequests.title'}}\n- {path:'/request-status', name:'request-status', component:()=>import('@/views/lists/RequestStatusListView.vue'), meta:{titleKey:'requestStatus.title'}}\n- {path:'/votes', name:'votes', component:()=>import('@/views/lists/VotesListView.vue'), meta:{titleKey:'votes.title'}}\nThey carry no meta.roles: the integrated Playwright tests stub no GET /v1/me, and the server refuses by company and role.\n\nsrc/navigation/items.ts: append these NavigationItem entries ({id, labelKey, to, icon}, icons from lucide-vue-next):\n- {id:'my-requests', labelKey:'nav.myRequests', to:'/my-requests', icon:Inbox}\n- {id:'public-requests', labelKey:'nav.publicRequests', to:'/public-requests', icon:ThumbsUp}\n- {id:'requests-assistant', labelKey:'nav.requestsAssistant', to:'/requests-assistant', icon:Bot}\n- {id:'request-status', labelKey:'nav.requestStatus', to:'/request-status', icon:ListChecks}\n- {id:'votes', labelKey:'nav.votes', to:'/votes', icon:Vote}",
    "wave": 6
  },
  {
    "id": "K37",
    "title": "READMEs of backend/devops and backend/models",
    "agent": "doc-writer",
    "depends_on": [
      "K36"
    ],
    "files": [
      "backend/devops/README.md",
      "backend/devops/.graphify/graph.svg",
      "backend/devops/.graphify/GRAPH_REPORT.md",
      "backend/models/README.md",
      "backend/models/.graphify/graph.svg",
      "backend/models/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `backend/devops/README.md` and `backend/models/README.md` with the `readme` skill (`.claude/skills/readme/`, TKT-29). Keep their shape.\n\nIn `backend/devops/README.md`:\n- **Business logic:** the customer's comment on its own request (UC-F25-14), the rating of a shipped feature (UC-F25-15), and the owner's choice on the feature-factory offer (UC-F25-16, BR-F25-10). Say that P1 records the choice and changes no status: the request already stays public as a vote (BR-F25-17), and F19 comes in P11.\n- **How it works:** the new routes of the request statuses and votes, with the views, filters and facets of S-F25-L09 and S-F25-L14, and their six assistant tools (BR-F3-34). Each step links to its file.\n- **Structure:** the new files, if they are listed there.\n\nIn `backend/models/README.md`, add the new models (`RequestComment`, `RequestRating`, `RequestOfferChoice`, `OfferChoice`, `CommentPosting`, `RatingGiving`, `OfferChoosing`, `RequestVoteQuery`, `FactoryOffer`, `RequestVotePage`, `ReadView.OPEN_COUNTED`) where it lists its kinds.\n\nRedraw both graphs with `python3 .claude/scripts/docs/readmes.py graph --folder backend/devops` and `--folder backend/models`. `backend` is a container folder and `backend/models/importers.yaml` belongs to no task: `ticket_tree.py integrate` redraws them. Invent nothing (TKT-8). Write plain British English, with no em dash.\n\nSpecifications:\n- UC-F25-14: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-14-follow-my-request-s-status.md\n- UC-F25-15: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-15-be-told-when-it-ships.md\n- UC-F25-16: docs/specs/02-functional/f25-devops-agents/use-cases/05-tell-the-customer/uc-f25-16-offer-the-feature-factory-for-a-custom-need.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F3-34: docs/specs/02-functional/f03-assistant/business-rules/br-f03-34-every-capability-is-reachable-from-the-assistant.md\n- S-F25-L09: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l09-request-status.md\n- S-F25-L14: docs/specs/02-functional/f25-devops-agents/screens/00-lists/s-f25-l14-votes.md\n- DevOps: docs/technical/operations/devops.md\n- D438: docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder backend/devops` and `python3 .claude/scripts/docs/readmes.py check --folder backend/models` print nothing.",
    "interface": "",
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
      "frontend/devops/.graphify/GRAPH_REPORT.md"
    ],
    "brief": "Update `frontend/devops/README.md` with the `readme` skill (`.claude/skills/readme/`, TKT-29), keeping its shape.\n- **Overview:** the five customer screens and two lists of FL-F25-05.\n- **Business logic:**\n  - statuses in plain words (BR-F25-09);\n  - the public declined list with no company or person name, one vote per company, and studied again past the threshold (BR-F25-17);\n  - the custom offer: in P1 the owner's choice is recorded with no price, and F19 comes in P11 (BR-F25-10).\n- **How it works:** view, then store, then API client, then the devops v1 paths, and for the Requests assistant T1.27's A2A agent `POST /a2a/` with structured skills. Each step links to its file, with a Mermaid diagram.\n- **Structure:** `src/requests`, `src/api/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/stores/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/locales/{requestStatus,requestVote,factoryOffer,requestsAssistant}`, `src/views/tell-the-customer`, `src/views/lists`, `src/components/requests`, `e2e/tell-the-customer` and `e2e/lists`.\n- **Testing:** names the Playwright and Vitest files.\n\nRedraw the graph with `python3 .claude/scripts/docs/readmes.py graph --folder frontend/devops`. `frontend` is a container folder, which `ticket_tree.py integrate` redraws: do not edit it. Invent nothing (TKT-8). Write plain British English, with no em dash.\n\nSpecifications:\n- FL-F25-05: docs/specs/02-functional/f25-devops-agents/flows/fl-f25-05-tell-the-customer.md\n- BR-F25-09: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-09-customer-told-in-plain-words.md\n- BR-F25-17: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-17-declined-requests-stay-public-as-votes.md\n- BR-F25-10: docs/specs/02-functional/f25-devops-agents/business-rules/br-f25-10-custom-needs-go-to-the-factory.md\n- D412: docs/specs/06-decisions/technical/d412-a2a-agents.md\n- Repository layout: docs/technical/architecture/repository-layout.md\n- DevOps: docs/technical/operations/devops.md\n- D438: docs/specs/06-decisions/technical/d438-repository-layout.md",
    "done_when": "`python3 .claude/scripts/docs/readmes.py check --folder frontend/devops` prints nothing.",
    "interface": "",
    "wave": 7
  }
]
```

</details>
