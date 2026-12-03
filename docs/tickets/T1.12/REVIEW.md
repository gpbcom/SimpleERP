# T1.12: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets` (uncommitted, awaiting the person's code review)

## What changed

- The closed `devops` service records each agent run (E-F25-10) once, with its reads, writes, turns, tokens and cost. It audits the run, then each read, then each write. Recording the same run id a second time gets 409, and nothing more is audited.
- Every read is decided on the server and audited. A masked copy can be read only for the run's own customer, and only while `masked_copy_read` is in force. The repository and the specifications can always be read (BR-F25-04).
- A maintainer or the hosting engineer can grant or revoke a right, and the change applies at once. A grant of merge, deploy, set_ready or remove_approval_label is refused with 403, audited as REFUSED, and never saved (BR-F25-05).
- Storage is three append-only JSON-lines files under `store` in `conf/app.yaml`, all on one `JsonLinesRepository` base. `GET /v1/audit` filters and pages on the server.
- K31: `AuditService` now subclasses `AuditingService`, so `_record` is the only audit entry builder. `record` is a thin public wrapper that keeps its INFO and WARNING lines.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A run of the T1.04 workflow leaves one record with reads, writes, turns, tokens and cost | `test_a_run_shaped_like_the_example_leaves_exactly_one_record_that_get_returns_equal`, `test_a_run_is_recorded_and_returned_with_201`; `tests-evidences/pytest-backend-devops.txt` (2667 passed, after K31) | ✅ Pass |
| 2. A read of another customer's copy is refused and recorded | `test_a_run_reading_another_customers_masked_copy_has_that_read_refused_and_the_others_allowed`, `test_a_read_of_another_customers_copy_is_refused_with_403_and_the_entry`, `test_a_refused_read_is_recorded_in_the_audit` | ✅ Pass |
| 3. A stored run record holds no customer data | `test_the_stored_line_keeps_only_the_fields_of_a_run`, `test_no_audit_entry_holds_anything_but_references`, the models' `test_rejects_*` tests (`extra="forbid"`, single-token references) | ✅ Pass |
| 4. A removed right is applied once saved | `test_a_right_removed_by_the_hosting_engineer_is_applied_once_saved`, `test_a_revoke_applies_at_once_to_a_masked_copy_read`, `test_a_revoke_applies_at_once_to_the_writes_of_a_run` | ✅ Pass |
| 5. A merge right asked for is refused | `test_a_forbidden_right_is_refused_recorded_and_never_saved`, `test_a_grant_of_a_forbidden_right_is_refused_with_403` | ✅ Pass |
| 6. The audit shows all the reads | `test_the_audit_of_reads_returns_every_read_allowed_and_refused`, `test_the_read_audit_shows_every_read_with_its_decision` | ✅ Pass |

The checks ran after K31 on 365c15848 (origin/develop): `ruff-check.txt` (all passed), `mypy.txt` (538 files, no issue), `pytest.txt` (5202 passed, conventions included) and `compose-up.txt` (healthy). `readmes.txt` and `ticket-refs.txt` print nothing. Running `readmes.py check --folder backend/devops --folder backend` again also prints nothing.

## Look at first

- **Who may change a right (identity):** `backend/devops/src/erp_devops/api/v1/devops_agent_rights/devops_agent_rights_router.py` and `backend/devops/src/erp_devops/models/rights/right_change.py`. The actor role comes from the request body, and no caller is authenticated. Anyone who can reach the service can grant `contents` or `masked_copy_read`. The open question for `docs/specs/07-questions/` has still not been written.
- **Customer isolation of masked copies:** `backend/devops/src/erp_devops/service/devops_agent_run/devops_agent_run.py`, `decide_read` and `authorise`. `run_customer_ref` is supplied by the caller, so the refusal only holds against an honest caller until T1.20.
- **The forbidden-grant rule:** `backend/devops/src/erp_devops/service/devops_agent_rights/devops_agent_rights.py`, `_is_forbidden` and `create`. The rule is in code, as 'Configurable: No' requires. The refusal is audited before the exception is raised.
- **The two bases:** `backend/devops/src/erp_devops/entities/services/auditing.py` (`_record`, the only builder, now also used by `AuditService.record`) and `backend/devops/src/erp_devops/storage/json_lines/json_lines.py` (`_append` refuses CR and LF, and logs only the error type).

## Assumptions accepted

- K31: no test read the old `repository` attribute. Accepted: searching the tests and the api layer finds no reader.
- K31 decisions (subclassing the base, holding the repository once as `audit`). Accepted: they remove the third copy, and the extra DEBUG line is harmless.
- The area `backend/devops`, turns and tokens from the roadmap row, the rights of UC-F25-17 and D435, references only, and append-only JSON lines. Accepted as recorded.
- Unauthenticated callers. Accepted only as an open point that still has to be recorded.

## Follow-ups

- README step 1 of the agent section should name `AuditService` among the `AuditingService` subclasses.
- Update the Follow-ups table of `PROGRESS.md`: mark the K30 and K31 rows resolved and repoint the old folder paths.
- Write the open question on authenticating the rights actor in `docs/specs/07-questions/`.
- Derive the run's customer on the server (T1.20).
- Add a retention purge that counts its deletions in the audit.
- Stop `GET /v1/audit` echoing query values in its 422 `detail`.
- Add a timing test or an index for the whole-file reads, and serialise the duplicate run check.
- Refresh the stale E1.10 status sentence in `backend/README.md`.
- Still open from earlier rounds: rename the `agent-rights` tag, sort `ActorRole` and `AuditKind`, and fold `RunProblemBuilder` into the shared problem handler.
