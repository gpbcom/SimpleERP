# T1.20: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.20`

This round only confirms the fix for the one blocking finding from round 1.

## What changed

- A run now stays tied to the company of its first copy. If a later `POST /v1/copies` names another company, nothing is saved, the old copy is kept and the answer is `409` on `company_id`.
- A refresh of the same run for the same company still replaces the copy.
- The refused move logs a WARNING with ids only and raises the new `SECopyRunBoundToAnotherCompanyError` (in the `SECopyError` family).
- The README (How it works and the route table) and the OpenAPI snapshot state the new `409`.
- A dev dependency `httpx2` was added for `starlette.testclient`. Nothing in the ticket's code imports it.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Bug run reads only the masked copy | tests-evidences/pytest-backend-devops.txt (3200 passed) | ✅ Pass |
| 2. Personal data and secrets masked | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 3. Writes refused, reads audited | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 4. Another customer's copy or logs refused | test_a_run_cannot_be_moved_onto_another_company (job and wiring), test_a_refresh_naming_another_company_for_the_run_answers_409, in tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 5. Health-data company held for a person | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 6. Copy follows the country pack | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 7. Tests run on a seeded laptop company | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 8. One CopyRepository, storage/copies/ gone | tests-evidences/pytest-backend-devops.txt, tests-evidences/mypy.txt | ✅ Pass |

## Look at first

- **The company check before any save:** `backend/devops/src/erp_devops/service/copies/copy_refresh_job.py`, the top of `run`. It compares the existing copy's `company_id` with the requested one before the profile, snapshot or save.
- **The 409 mapping:** `backend/devops/src/erp_devops/api/v1/copies/copies_router.py`, in `refresh`. The new `except` comes before the `SECopyRefreshFailedError` branch.
- **The end-to-end proof:** `backend/devops/tests/api/v1/copies/test_copies_wiring.py::test_a_run_cannot_be_moved_onto_another_company`. The MCP read for the other company is still refused by `copy_read_service.py` (the company check).

## Assumptions accepted

- **A run is tied to the company of its first copy record:** accepted. It is the most conservative reading of BR-F25-04 and D442.

## Follow-ups

- **Two refreshes at the same time:** the check and the save are separate steps. Two concurrent refreshes of a new run for different companies could both pass the check. Make the check and the save one step when the store becomes shared.
- **A failed first refresh still ties the run:** a first refresh that fails (for example a mistyped company id) or is held for a person ties the run to that company. Either tie the run only on a `ready` copy, or document this.
- **Record the `httpx2` reason:** write in IMPLEMENTATION.md why the dev dependency was added.
