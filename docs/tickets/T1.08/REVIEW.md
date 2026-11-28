# T1.08: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

This round only confirmed the fixes (round 2, TKT-12). Round 1 left one blocking finding, on the devops README, and it is resolved. The fix diff changes only README prose and the regenerated evidence. No code or test changed.

## What changed

- The README now names the real intake endpoint, `POST /v1/intake/requests`, in the status callout, the Mermaid diagram and step 6 of How it works.
- The README no longer says the API is closed by itself. Who can reach it depends on the deployment, because the service checks no caller.
- The Configuration section and the tree describe what `conf/` really holds: the `intake` and `github` sections of app.yaml, and three catalogues, error_codes.yaml (D122) among them.
- The evidence was regenerated. readmes.py check is clean and the repository pytest run passes (2806 passed, 4 skipped).

## Acceptance criteria

This round changed no code. The round-1 results stand, and the evidence is the fresh run.

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A bug report becomes one USER feature with one ticket labelled `USER-REPORTED-BUG`, with no personal or company data, and the answer is "received" | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |
| 2. A feature request becomes one ticket labelled `USER-FEATURE-REQUEST`, linked to the reporter, and the answer is "received" | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |
| 3. A screenshot is masked | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |
| 4. A possible vulnerability goes to a private advisory and no public issue is created | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |
| 5. A report from a company holding health data goes to a person and no agent runs on it | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |
| 6. A failed send is retried and what was typed is kept | tests-evidences/pytest-backend-services-devops.txt | ✅ Pass |

## Look at first

- **The intake API has no caller check.** The README now says so plainly. Before any hosted deployment, make sure the network keeps the endpoint reachable from SimpleERP only. Files: backend/services/devops/src/erp_devops/api/http/intake_router.py and backend/services/devops/README.md (lines 17 and 25).
- **The error codes are wired as the README says.** AppBuilder passes conf/catalogs/error_codes.yaml to ProblemHandler. Files: backend/services/devops/src/erp_devops/api/http/app_builder.py (lines 38 and 93) and backend/services/devops/src/erp_devops/api/http/problem_handler.py.

## Assumptions accepted

- This round reported no new assumption. The round-1 verdicts stand.

## Follow-ups

- README line 22 still calls it "the closed intake API". Line 17 reads as a comma splice. Lines 17, 22, 25, 61 and 76 go past the 120-character wrap the rest of the file keeps.
