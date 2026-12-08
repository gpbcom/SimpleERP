# T1.26: Review note

**Verdict:** ✅ Approved (0 blocking, 6 follow-ups) · **Branch:** `feature/tickets`

## What changed

- A request's status (received, studied, planned, shipped, declined with its reason) is worked out from the GitHub events a maintainer forwards. The `TRANSITIONS` table only allows certain moves, and a replayed or impossible event is skipped without an error.
- Each change writes an in-app notice and an email-outbox notice to each public reporter, in the plain words of `conf/catalogs/request-notices.yaml` with the AI named, plus one "request status changed" webhook per reporting company. Voters are told when the request ships or is studied again. A need of one company is declined with the feature-factory offer.
- Declined requests form an anonymised public list. A company has one counted vote and can withdraw it. With more than 25 counted votes, the request is studied again.
- The request routers now sit in one folder, `api/v1/request/` (`request.py`, `status.py`, `vote.py`), with their tests mirrored. The conventions accept `api/v1/<domain>/<entity>.py` inside a domain area (D582 extended to api/v1, a decision of the person).
- No class in `backend/devops/src` is built with a logger any more: each class makes its own. The new test `tests/conventions/logger_passing/` enforces this for devops.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. GitHub reports a status change, then the reporter is told in the app and by email in plain words, with the AI named | `test_a_status_change_tells_the_reporter_in_the_app_in_plain_words_with_the_ai_disclosed`, `test_a_status_change_also_writes_an_email_notice_to_the_notices_file`; `tests-evidences/pytest-backend-devops.txt` (1553 passed) | ✅ Pass (the email is written to the outbox, not sent) |
| 2. Declined, then the reason shows | `test_a_declined_request_shows_its_reason` | ✅ Pass |
| 3. Planned, then the release shows | `test_a_planned_request_shows_its_release` | ✅ Pass |
| 4. Shipped, then the owner and the voters are told | `test_a_published_release_ships_the_planned_request_and_tells_its_owner_and_its_voters` | ✅ Pass |
| 5. A need of one customer, then the factory offer is made | `test_a_request_of_one_company_is_offered_the_factory_in_the_app_and_by_email`, `test_offering_the_factory_twice_writes_one_set_of_notices` | ✅ Pass |
| 6. A declined request is listed, then no company or person name shows | `test_the_list_shows_no_company_and_no_person_name` | ✅ Pass |
| 7. A second vote of the same company is refused | `test_a_second_vote_of_the_same_company_is_answered_409` | ✅ Pass |
| 8. 26 votes with a threshold of 25, then the request is studied again | `test_twenty_six_votes_make_the_request_studied_again`, `test_twenty_five_votes_leave_the_request_declined` | ✅ Pass |
| 9. A customer lists only its own requests | `test_a_customer_lists_only_its_own_requests`, `test_a_request_of_another_company_is_answered_404` | ✅ Pass |
| 10. A recorded status change sends the "request status changed" webhook | `test_a_change_writes_one_webhook_per_reporting_company` | ✅ Pass (written to the webhook outbox, nothing relays it yet) |

The checks ran after K24, on the ticket's changes merged onto `origin/develop` e701f5d96f04 (`onto-develop.txt`). Results: `pytest.txt` 6478 passed, `mypy.txt` no issues, `ruff-check.txt` and `ruff-format.txt` clean, `readmes.txt` empty. The `➖ No screen` entry is sound: T1.35 builds the screens.

## Look at first

- **Company isolation, line by line.** `backend/devops/src/erp_devops/api/dependencies.py` (`get_company`: 403 on a blank header, and the company is never logged). In `backend/devops/src/erp_devops/service/request/status.py`, `get_own`, `list` and `list_notices` filter by company, and another company's request gets the same 404 as an unknown one. `backend/devops/src/erp_devops/storage/request/status.py` (`list_notices` filters by company and channel).
- **Anonymity.** `backend/models/src/erp_models/schema/responses/request/public_request/public_request.py` has no company or person field. In `service/request/vote.py`, `voted` is only the caller's own flag. The title comes from the GitHub issue (follow-up).
- **Permissions.** In `api/v1/request/status.py`, only maintainers record events and offer the factory, and owners and administrators read. In `api/v1/request/vote.py`, owners and administrators vote. The role and company headers are trusted until T1.04 and T1.23.
- **Private routes never reach a status.** `_reporters` and `_is_public` in `status.py` keep only `PUBLIC_ISSUE` records (BR-F25-12).
- **No logger passed.** `api/app.py` (AppFactory now uses its own module logger, and the root handlers of `conf/logger.yaml` still catch every line), plus `tests/conventions/logger_passing/logger_passing_scanner.py`.
- **Router grouping.** `_is_domain_area` and `_well_named` in `tests/conventions/file_names/layer_name_scanner.py`, and the new `DOMAIN_AREAS` entries in `tests/conventions/helpers.py`.

## Assumptions accepted

- K24, package `devops`: accepted, it is the uv package name.
- K24, `super().__init__(repo, logger)` stays: accepted, it passes the logger on to the class's own base and builds no other class.
- K24, the scanner's CapWords and `cls` heuristic: accepted, it is exact for this code (aliases are a follow-up).
- TICKET.md: a threshold of 25, the offer without an F19 link, "studied" as a status, and behaviour built from the functional specifications: accepted.
- K24 decisions: AST matching, scanned folders as a ClassVar, and constructors that keep their optional logger. All sound and within AGENT.md Logging.

## Follow-ups

- README line 332: the link text `requests.py` should be `request.py`. Line 694: "Every route reads the company" contradicts the two maintainer routes (K23).
- The layer-name message still says `not api/v1/<entity>/<entity>.py` inside a domain area (K22).
- D582 does not yet cover api/v1, which AGENT.md and conventions.md now cite. Update it on its spec branch. Also have the person confirm the AGENT.md trims beyond the router rule (K23).
- Scan backend/platform, shared/outbox and shared/testing for passed loggers in a later ticket. Aliases are not caught (K24).
- The public list shows the issue title: add a test or a sanitiser pass so that no company name reaches it (K13).
- Carried over: N+1 vote reads and full intake scans; votes from before an earlier decline still count; `ai_disclosed` accepts False; `PublicRequest` not yet recorded in D579; no cross-company read yet for maintainers.
