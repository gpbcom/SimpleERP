# T1.28: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.28`

## What changed

- A vulnerability case (E-F25-12) is kept in the devops service as an append-only list of versions, one per change, each with its time and its author. It moves Reported → Confirmed or Closed, then Confirmed → Fixed → Disclosed, under a fixed transition table. It is never deleted.
- The service computes the CRA deadlines from the case's own dates: early warning at +24 h and notification at +72 h after the exploitation is known, final report at +14 days after the fix of an exploited case, disclosure at +90 days (configurable) after the confirmation. A report is recorded as sent and is never sent to the EU platform.
- GitHub is called before the case changes. Closing the case closes its private advisory, and disclosing it publishes the advisory; both are retried once when GitHub does not answer, and a failure answers 502 and leaves the case unchanged. The advisory repository gained `update` (PATCH), and the case model now records a failing test with every fix.
- A `VulnerabilityDeadlineAlertJob` runs beside the application in `AppLifespan`. Every `alert_interval_s` it records one MAINTAINERS notice per deadline that is near or passed and not met, once each.
- Ten routes sit under `/v1/vulnerability-cases`: maintainers write, maintainers and hosting engineers read, and the author is taken from the role header, never from the body. The S-F25-22 case screen and the S-F25-L12 list are in `frontend/devops`, with Playwright tests for every state.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A reported vulnerability stays private, with no public USER issue | `test_creating_a_case_opens_no_issue_and_calls_no_advisory`, `test_a_case_never_opens_a_public_issue_or_calls_github`; Playwright "a report the intake answers as a possible vulnerability is told it was sent privately…" (tests-evidences/playwright-frontend-devops.txt) | ✅ Pass |
| 2. Exploited flaw confirmed 2026-11-12 09:00 → early warning due 13th 09:00, notification due 15th 09:00 | `test_a_confirmation_of_an_exploited_flaw_gives_the_deadlines_of_the_criterion`, `test_an_exploitation_gives_the_early_warning_in_24_hours_and_the_notification_in_72_hours` | ✅ Pass |
| 3. Fix released 2026-11-14 → final report due 2026-11-28 | `test_a_fix_keeps_its_failing_test_and_gives_the_final_report_deadline_of_the_criterion`, `test_a_fix_released_on_an_exploited_case_gives_the_final_report_in_14_days` | ✅ Pass |
| 4. Public disclosure before the fix is refused | `test_a_disclosure_before_the_fix_is_refused_with_409`, `test_disclosing_before_the_fix_is_refused_and_publishes_nothing`; Playwright "Publish advisory is disabled before the fix" | ✅ Pass |
| 5. Not a vulnerability → advisory closed, reporter told | `test_a_closure_closes_the_advisory_on_github_and_closes_the_case`, `test_closing_closes_the_advisory_then_records_the_closing_and_a_notice_to_the_reporter` | ✅ Pass |
| 6. Maintainers alerted before a deadline | `test_an_alert_is_recorded_once_for_a_deadline_that_is_near`, `test_the_alert_is_recorded_once_and_counted` (job); Playwright "Error shows a deadline near in red with its text" | ✅ Pass |
| 7. Not exploited → fixed by severity, no EU report | `test_a_case_that_is_not_exploited_has_no_report_deadline`, `test_a_report_of_a_flaw_not_exploited_answers_409` | ✅ Pass |
| 8. Fix starts with a failing test | `test_recording_the_fix_keeps_the_release_and_its_failing_test_and_notifies_the_reporter`; model `test_a_fix_without_its_failing_test_is_refused` | ✅ Pass |
| 9. Playwright covers each screen state | tests-evidences/playwright-frontend-devops.txt (1888 passed, both new specs: normal, empty, loading, error, read-only, offline, entity states, under 1 s) | ✅ Pass |
| 10. Six model tests; ruff, mypy, pytest pass | backend/models/tests/records/github/vulnerability_case/test_vulnerability_case.py; tests-evidences/ruff-check.txt, mypy.txt, pytest-backend-models.txt (5052), pytest-backend-devops.txt (1894), pytest.txt (6498) | ✅ Pass |

## Look at first

- **Permissions:** `backend/devops/src/erp_devops/api/v1/vulnerability_case/vulnerability_case.py`. HANDLERS is maintainer only and READERS is maintainer plus hosting engineer, set route by route in `router`. `_signed` refuses a `changed_by` in the body and signs the change with the role header. The rights are tested in `test_rights.py`.
- **Path to GitHub:** `service/github/vulnerability_case.py` `_move_advisory` and `storage/github/vulnerability/vulnerability.py` `update`. The advisory id goes unencoded into the App's authenticated PATCH path, and the model accepts any non-empty text (follow-up 1). Today a stored id cannot carry `/` through the routes.
- **State machine and deadlines:** `VulnerabilityCaseService.TRANSITIONS`, `deadlines`, `send_report` and `disclose`. The 90-day disclosure deadline is alerted but never allows disclosure before the fix.
- **Lifespan wiring:** `api/app.py` sets `application.router.lifespan_context` after the routers are included, and `api/lifespan.py` starts and stops the job tasks.
- **Company data isolation:** not applicable. Cases are product-level records of the closed devops service, and only advisory ids, states and counts are logged.

## Assumptions accepted

- No interface is specified for the EU platform, so reports are recorded and dated and the platform is not called: accepted, the conservative option (TKT-8).
- The disclosure delay (90 days) and the alert window (12 h) come from configuration: accepted. BR-F25-15 makes the delay configurable, and no specification fixes the window.
- The 10-year retention is provisional (D574): accepted. Cases are append-only and deletion is refused.
- The code lives in the closed service (D388): accepted.

## Follow-ups

- Accept only the GHSA form for `advisory`, and URL-encode the key in the GitHub PATCH path.
- `backend/devops/README.md`: the entity table row "none (its case comes with T1.28)", with only `create`, and the folder tree are stale against the new section.
- `AppLifespan`: log at ERROR when a job task crashes, instead of letting the error surface only at shutdown.
- Record three readings as TKT-8 assumptions: the 90-day path is alert-only; the maintainer alerts and reporter notices are recorded but not delivered, with no route to read them; the reporter is told only through that recorded notice and GitHub's advisory notice.
- Case storage parses the whole file on every read and update, and two concurrent transitions are not serialised. Add a lock, and drop the read that only serves a log line.
- Keep the canonical name `test_none_becomes_the_default` in `test_change.py` (advisory) and `test_fix.py`.
