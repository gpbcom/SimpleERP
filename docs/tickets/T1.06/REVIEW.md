## Review: T1.06 Closed service skeleton and request models

**Verdict:** approve. No finding blocks the merge. 7 follow-ups.

### What changed

- A new uv package, `devops` (module `erp_devops`), staged in `backend/services/devops`. It is a regular FastAPI application built by `AppFactory.create()`: it configures its logs, then reads `conf/app.yaml` and refuses an invalid file before uvicorn listens. It serves `GET /v1/health`.
- It depends on third-party packages only (D388). Its configuration reading (`ConfigFileRepository`, `ConfigService`) and its logging (`LoggingService`) are its own, not the AGPL `erp_config` and `erp_logging`.
- Pydantic models, each with its own `SE` exceptions: `BugOrFeatureRequest` (E-F25-01), `UserFeature` (E-F25-02), `UserTicket` (E-F25-03), `RequestStatus` (E-F25-09: a shipped request must name its release) and `VulnerabilityCase` (E-F25-12: deadlines only when exploited, no disclosure before a fix).
- An open-core boundary check, `tests/boundary/`, that CI runs with the service's tests. It fails on a whole-file copy, on 20 consecutive copied lines, on an import of an AGPL package, or on a dependency on an AGPL project.
- The service joins the root uv workspace (`uv.lock`), so the platform Dockerfile now copies `backend/services/`. The READMEs of `backend/` and `backend/services/` say the service is staged here.

### Acceptance criteria

| # | Criterion | Evidence | Result |
| --- | --- | --- | --- |
| 1 | Each of the five models has its six model tests | `tests/models/requests/test_bug_or_feature_request.py`, `test_request_status.py`, `tests/models/github/test_user_feature.py`, `test_user_ticket.py`, `tests/models/vulnerabilities/test_vulnerability_case.py` (+ `_rules.py`); `tests-evidences/pytest-backend-services-devops.txt` (301 passed) | ✅ (E-F25-01's None test has another name, see follow-ups) |
| 2 | A copied SimpleERP file makes the boundary check fail | `TestAgplBoundaryScanner.test_a_file_copied_byte_for_byte_from_a_simpleerp_source_is_an_offender`, `..._reindented_with_blank_lines_...`, `test_twenty_copied_consecutive_lines_among_its_own_are_an_offender` | ✅ |
| 3 | The service as written passes the boundary check | `TestAgplBoundary.test_the_closed_service_copies_and_links_no_agpl_source` | ✅ |
| 4 | ruff, mypy and pytest pass in its CI | `tests-evidences/ruff-check.txt`, `ruff-format.txt`, `mypy.txt`, `pytest.txt` (1818 passed), `docker-build-backend-services-devops.txt`, `trivy-backend-services-devops.txt`, `readmes.txt` | ✅ |

### What to look at first

- **Where the closed code lands.** `backend/services/devops` carries `license = "LicenseRef-Proprietary"` (`backend/services/devops/pyproject.toml`), and committing this ticket pushes it into `gpbcom/SimpleERP` and `develop`. You approved this with the plan. Confirm you accept it until the private repository exists.
- **The boundary scanner**, `backend/services/devops/tests/boundary/agpl_boundary_scanner.py`, `offenders()`:
  - it skips the closed folder inside the AGPL tree, plus `docs/`, lock files and generated folders;
  - it finds the AGPL tree through `ERP_AGPL_SOURCES`, or else the parent whose `pyproject.toml` is named `simpleerp` (`tests/boundary/helpers.py`);
  - it fails rather than skips when neither is found.
- **Cross-field rules**: `RequestStatus.validate_shipped_has_release` (`models/requests/request_status.py`) and `VulnerabilityCase.validate_rules` (`models/vulnerabilities/vulnerability_case.py`).
- **Personal data**: `BugOrFeatureRequest` holds a company, a reporter and their text. No layer logs a value. `ConfigService` and `ConfigFileRepository` log only the path and `type(error).__name__`.
- **Company isolation** is not exercised yet: no endpoint reads requests until T1.08.

### Assumptions accepted

- Staging in this checkout: the plan flagged it, you approved it, and the READMEs say so.
- Third-party-only dependencies and a proprietary licence: D388.
- An empty `DevopsConfig`: the specifications name no setting for the skeleton.
- The boundary method: the most conservative reading of "CI checks that no AGPL source is copied".
- The model fields: taken from each entity page and its rules (BR-F25-02, BR-F25-03, BR-F25-09, D433).
- `release` is optional until shipped: a planned request has no release yet.
- The E-F25-12 deadlines and disclosure rules: from "if exploited" and "after the fix".

### Follow-ups

- Move `backend/services/devops`, its `uv.lock` entry and the platform Dockerfile's `COPY backend/services/` to the private repository before the repository or a release goes public.
- Platform Dockerfile: copy only each member's `pyproject.toml` instead of all of `backend/services/`.
- Devops Dockerfile: it lists the AGPL members by hand, which breaks when another ticket adds one, and pins the uv image by tag. Pin it by digest.
- Rename the E-F25-01 and E-F25-09 None tests to `test_none_becomes_the_default`, and assert each field's own exception.
- `test_user_feature.py` and `test_user_ticket.py`: use `Dict` and `Type` from `typing`.
- Add an `__init__.py` to `models/requests/exceptions/bug_or_feature_request/` and `request_status/`.
- Write the label enums' members with their types under `Attributes:`.
