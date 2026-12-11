# T1.50: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`, uncommitted

The three blocking findings of the first review are fixed, and the fixes bring no new blocking defect. This round read only the fixes; the first round read the whole change. I ran no test myself. The recorded checks were run after the last code change, on `origin/develop` aef129cc0579, and they pass.

The workflow also showed me the message "Yes, fix both errors and restart T1.50". It was meant for the coordinator, so I did nothing for it.

## What changed

- Every endpoint, public service method and public repository method starts with an `INFO` line `Start ...`, and every `case` logs its branch. Three new convention tests enforce this and the JSON-lines configuration.
- Each HTTP request is bound to a request id, a company, a feature and an endpoint, written on every log line. `platform` uses the middleware of `erp_logging`; `devops` has its own (D388).
- The request id is sent back on every response, now including an unexpected 500, and forwarded on calls to other services.
- Company, record, user and request identifiers are typed, with the new `UserId` and `RequestId`. They are read and written as plain text, so the HTTP contract stays.
- The PostgreSQL packages are declared for T1.53 and T1.54, and no code uses them yet.

## Blocking findings of the first review, now fixed

1. **A request id held as `str`:** the `erp_logging` middleware now builds one `RequestId` and passes it everywhere.
2. **Unchecked caller text in two `Start` lines:** the raw repository and the raw country are no longer logged, with one test for each.
3. **A 500 without its request id:** a new handler in each package binds the request's tags again and adds `X-Request-ID`. The 500 bodies are unchanged.

## Acceptance criteria

Criteria 4 to 7 were checked again where the fixes touch them. The other results come from the first review, with the checks run again since.

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. The three log tests fail on their breach and pass on the repository | `tests/conventions/logs/`, `tests-evidences/pytest.txt` | ✅ Pass |
| 2. Every entry point starts with an `INFO` log | `test_entry_logs.py` | ✅ Pass |
| 3. Every `case` logs its branch | `test_case_logs.py` | ✅ Pass |
| 4. One request keeps its tags through the layers, and the response carries `X-Request-ID` | `test_request_context_trace.py`, and `test_request_context_failure.py` for a 500 | ✅ Pass |
| 5. An accepted id is kept, another replaced, and the id forwarded | `test_request_context.py` of each package, `test_metering_server_request_id.py` | ✅ Pass |
| 6. No secret and no typed value in a log, and silent models | `test_a_refused_repository_appears_in_no_log_message`, `test_a_refused_country_appears_in_no_log_message` | ✅ Pass, with one older follow-up below |
| 7. No identifier held as `str` | Reading of the middleware, search of the main id names, `tests-evidences/mypy.txt` | ✅ Pass |
| 8. Ids written as text, and the OpenAPI documents unchanged | `test_opaque_id.py`, `test_openapi.py` | ✅ Pass, model descriptions left out of the comparison |
| 9. The description of `vote_threshold` | `erp_models/configuration/request/status.py` | ✅ Pass |
| 10. The database packages | `tests/layout/dependencies/test_database_packages.py` | ✅ Pass |
| 11. The documents and READMEs | `tests-evidences/readmes.txt` prints no gap | ✅ Pass; the CI itself runs after the push |

## Look at first

- **Company isolation, line by line:** the company comparisons now use typed ids. Read `service/request/status.py`, `service/request/vote.py`, `storage/request/status.py`, `storage/request/vote.py` and `service/jobs/copy_refresh_job.py`, in `backend/devops/src/erp_devops/`. The first review found no changed decision, and the fixes do not touch these files.
- **The customer check of a masked copy:** `decide_read` in `backend/devops/src/erp_devops/service/agent/devops_agent.py`. Another customer is still refused with 403.
- **The answer to an unexpected failure:** `backend/shared/logging/src/erp_logging/middlewares/request_context_error.py`, its wiring in `backend/platform/src/erp_platform/api/app.py`, and `backend/devops/src/erp_devops/api/request_context/request_context_error.py`. The message of the failure reaches neither the body nor these handlers' logs.
- **The licence boundary (D388):** the two failure handlers came from one fix step and share some wording. The boundary test passes, but check that you are comfortable with it.
- **How an id is read and written:** `backend/models/src/erp_models/base/opaque_id.py`. Every model with an id depends on it.

## Assumptions accepted

- **No convention test for D591:** accepted, D591 leaves the check to the reviewer.
- **The F25 customer is a `RecordId`; ids of other systems and request numbers keep their types:** accepted, as D591 records.
- **`devops` keeps its own middleware and failure handler:** accepted, D388 forbids the import. The cost is two versions to keep aligned.
- **An unsupported operation logs one line before it raises:** accepted, its scanner refuses anything else.
- **The OpenAPI comparison leaves out model descriptions:** accepted, only docstring texts differ.
- **`AGENT.md` shortened to stay in its size budget:** accepted, the changed passages keep their rules.
- **The plan's file lists gained the files of the fixes:** accepted, the tasks deliver the same things.

## Follow-ups

New in this round:

- The three READMEs do not name the new failure handler, and the setup example of `erp_logging` leaves it out.
- The `devops` failure handler shares wording with the `erp_logging` one and should be reworded.
- No `devops` test checks the tags of the line written while a 500 is answered.
- The tags kept for the failure handler are an untyped tuple read by position.

From the first review (the logger passed to the `devops` middleware is now fixed):

- The company is still named in messages of `erp_context` and `erp_metering`, against the new sentence of `AGENT.md`.
- Run ids, advisories and tool names are logged before their form is checked, mostly as before the ticket.
- `AGENT.md` says every service mounts the `erp_logging` middleware, which is not true of `devops`.
- Some local sets and dictionaries are keyed by the text of a company instead of its `CompanyId`.
- Both middlewares rely on private FastAPI methods to find the route.
- The `platform` README quotes source line numbers that will go stale.
