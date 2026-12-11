# T1.35: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.35`

## What changed

- Five customer screens (My requests, Shipped, Custom offer, Requests assistant, Public requests) and two lists (Request status, Votes) in `frontend/devops`, with Playwright tests for every state on their screen pages.
- Six new devops v1 paths: comments (GET and POST), rating (PUT, owner, shipped only, last one wins), the factory offer read and its one choice (owner, recorded only in P1), and the company's own votes (`GET /v1/request-votes`), plus views and filters on `GET /v1/request-statuses`. Each one is also an assistant tool (BR-F3-34).
- Under the plan change of 2026-12-09 (D585), the status and vote routers became module-level FastAPI endpoints with `Depends` providers. The HTTP contract and operationIds did not change.
- The Requests assistant sends structured A2A skill calls (no free text in P1), and a write waits for the person's confirmation.
- The public declined list is cut down to title, status, reason and vote count (`toPublicRequest`), so no company or person name can reach the screen.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Every state of the five screens and two lists matches its screen page and mock-ups | tests-evidences/playwright-frontend-devops.txt (2104 passed, 2 skipped; e2e/tell-the-customer/*, e2e/lists/request-status.e2e.ts, e2e/lists/votes.e2e.ts) | ✅ Pass |
| 2. A status reads in plain words (received, studied, planned, shipped, declined with reason) | tests/requests/plainStatus.spec.ts, tests/components/requests/RequestStatusBadge.spec.ts, 'Normal: each request shows its status in plain words' (my-requests.e2e.ts) | ✅ Pass |
| 3. The public declined list shows no company or person name | 'Anonymised: no company or person name appears even when the answer carries one (BR-F25-17)' (public-requests.e2e.ts), tests/requests/publicRequest.spec.ts | ✅ Pass |
| 4. Planned shows its release, declined shows reason and vote, a sent comment is added | my-requests.e2e.ts (Planned, Declined, Comment), test_comments.py (api and service) | ✅ Pass |
| 5. The reporter and voters are told on ship, and a rating is saved | shipped.e2e.ts (reporter, voter, Rating), test_rating.py, test_ratings.py | ✅ Pass |
| 6. A custom need is offered the factory, accepted is recorded for F19, declined stays a public vote | custom-offer.e2e.ts (Accepted, Declined), test_factory_offer_choice.py ('the request stays in the public votes whatever the choice') | ✅ Pass (accept is recorded only; F19 is P11) |
| 7. The assistant tells an own request's status, refuses another company's, and counts a vote | requests-assistant.e2e.ts (Normal, Refused, Vote) | ✅ Pass |
| 8. A second vote of a company is refused, and 26 votes against a threshold of 25 bring a new study | public-requests.e2e.ts ('Error: a second vote...', 'Studied again: 26 votes...') | ✅ Pass |
| 9. The first page of a list shows within 1 second | 'the first row shows within 1000 ms of page.goto' in request-status.e2e.ts and votes.e2e.ts | ✅ Pass |

All checks passed on the ticket's own changes merged onto origin/develop (onto-develop.txt): ruff, mypy (942 files), pytest (6506 repo, 2151 devops, 5523 models), vitest (772 devops), typecheck, lint (warnings only, none of them in T1.35's files), readmes, ticket-refs, Docker builds and Trivy.

## Look at first

- **Company isolation on every new path.** Each comment, rating and offer call first goes through `_owned` (the company must have reported the request), and the offer is read from that company's own app notices. Another company's request answers 404. The votes list is keyed by the header company only: the `company` query parameter (`voter`) can only narrow the caller's own rows. Files: `backend/devops/src/erp_devops/service/request/status.py` (`_owned`, `_offer_notice`, `list_comments`, `add_comment`, `rate`, `get_factory_offer`, `choose_factory_offer`), `backend/devops/src/erp_devops/service/request/vote.py` (`list_company`), `backend/devops/src/erp_devops/storage/request/vote.py` (`list_lines`).
- **Roles.** Owner only for rating and choice. Owner and administrator for the reads, comments and votes list. The maintainer alone makes the offer. Files: `backend/devops/src/erp_devops/api/v1/request/status.py`, `backend/devops/src/erp_devops/api/v1/request/vote.py`, `backend/devops/conf/catalogs/assistant-tools.yaml` (same roles per tool).
- **The router conversion.** The services are now on `app.state` and resolved through `get_request_status_service` and `get_request_vote_service`. T1.48 converts the other routers, so expect a small overlap there. Files: `backend/devops/src/erp_devops/api/app.py`, `backend/devops/src/erp_devops/api/dependencies.py`.
- **Customer bodies name no field in a 422.** See `UNNAMED_BODIES` in `backend/devops/src/erp_devops/api/exception_handlers/run_problem.py`.
- **Anonymisation in the front end.** `frontend/devops/src/requests/publicRequest.ts` and `frontend/devops/src/api/requestVote/requestVoteClient.ts`.

## Assumptions accepted

- Comments kept by devops for the reporting company only, capped at 2000 characters, never sent to GitHub: accepted (BR-F25-12, BR-F25-17).
- Rating 1 to 5, owner only, shipped only, last one wins: accepted. The specs give no scale.
- Offer choice made once, recorded only, no price, no F19 link in P1: accepted (P1 roadmap scope; F19 is P11).
- Assistant with structured skills and confirmed writes, no free text: accepted. I checked that the A2A agent and ToolRunner enforce `confirmed`.
- On S-F25-L09 state equals status; on S-F25-L14 a company sees only its own last line per request, and U47 has no row: accepted.
- New records as JSON-lines files of the request-status repository: accepted (D578, the T1.26 pattern).
- Worker assumptions (K24 to K37 and the e2e fixes) are accepted. The e2e tests were corrected to the P1 scope, and the final Playwright run is the checks.py run against the compose images.

## Follow-ups

- `backend/devops/README.md` says the offer comes 'with its price'. In P1 it has none, so say so as the front-end README does.
- `RequestVoteService._row` logs nothing. Add a DEBUG line.
- The banner width in `status_query.py` is one hash short.
- 'a offer choice' should read 'an offer choice' in `storage/request/status.py`.
- The new navigation items and routes carry no roles, so personas the back end refuses still see them.
- `views/tell-the-customer/` groups by flow rather than by entity (D580). Earlier folders like `views/intake` do the same.
