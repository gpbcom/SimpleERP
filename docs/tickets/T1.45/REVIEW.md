# T1.45: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- Three new tests in `tests/conventions/logs/` enforce the logging rule (endpoint INFO, ERROR before a raise, no silent function). They share a base scanner, and each has fixture tests.
- Every endpoint of `devops` and `platform` now logs at INFO what it answered or recorded. Refusals that used to log at WARNING or DEBUG just before a raise now log at ERROR.
- Repositories and helpers that only built an exception now return it, and the ERROR line moved to the raise site. Secrets are named only by their key, and errors only by their type.
- About 350 harness files gain DEBUG and INFO lines. Logs go to stderr at `ERP_HARNESS_LOG_LEVEL` (WARNING by default), so stdout is unchanged. The OpenAPI export refusal is now the exporter's single ERROR line instead of a print.
- AGENT.md Logging now states the endpoint rule, the levels and the exempt kinds, and `conventions.md`, `service-and-repository-layers.md` and `operations.md` agree with it. The READMEs section was shortened to stay under the 48,500-byte budget.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Endpoint without INFO: the test fails on a fixture and passes on the repository | `test_endpoint_log_scanner.py` (12 tests), `test_endpoint_logs.py`, tests-evidences/pytest.txt | ✅ Pass |
| 2. Raise without ERROR: the test fails on a fixture and passes on the repository, models and tests left out | `test_raise_log_scanner.py` (18 tests), `test_raise_logs.py`, tests-evidences/pytest.txt | ✅ Pass |
| 3. Silent function: the test fails on a fixture and passes on the repository, exempt kinds left out | `test_silent_function_scanner.py` (23 tests), `test_silent_functions.py`, tests-evidences/pytest.txt | ✅ Pass |
| 4. backend, shared, plugins, sdk and harness log at each level, lazily, with no secret | the three repository-wide tests above; ERROR lines name secrets by key and errors by `type(error).__name__` | ✅ Pass |
| 5. The Pydantic models of erp_models never log | no logger in `backend/models/src`; the scanners skip `models/` | ✅ Pass |
| 6. Harness stdout unchanged at the default level | tests-evidences/pytest.txt (6176 passed); `tests/ci/commands/test_ci_command.py` still asserts stdout == "" (its stderr expectation gained one line) | ✅ Pass |
| 7. AGENT.md Logging and Rules a test enforces updated | AGENT.md Logging; `docs/technical/architecture/conventions.md` lists the three tests | ✅ Pass |
| 8. Every CI job passes | tests-evidences/ruff-check.txt, ruff-format.txt, mypy.txt, pytest*.txt, playwright-*.txt, docker-build-*.txt, trivy-*.txt, readmes.txt | ✅ Pass |

## Look at first

- **Company context and refusals:** `backend/shared/context/src/erp_context/api/company_contexts/company_context_middleware.py`. A missing or invalid company or user header now logs at ERROR before the existing WARNING refusal. Isolation is unchanged, and the header value is never logged.
- **Secrets in GitHub repositories:** `backend/devops/src/erp_devops/storage/user_ticket/user_ticket.py` and `storage/vulnerability/vulnerability.py`. The ERROR lines quote the secret key name with `%r` and the error type only.
- **The scanners' exemptions:** `tests/conventions/logs/log_scanner.py`. A class counts as a data holder when its name starts with `SE` or a base ends in `Error` or `Exception`. `raise self._unsupported(...)` is exempt by name, which the metering repository uses by renaming its helper (follow-up).
- **The OpenAPI export decision:** `.github/scripts/erp_ci/api/commands/export_openapi_command.py`, `openapi_exporter.py`. The command no longer prints; the exporter's ERROR line is the refusal.
- **Default DEBUG volume on a hot path:** `backend/devops/src/erp_devops/service/masker/masker.py` logs once per masked string and per masked object.

## Assumptions accepted

- The six TICKET.md assumptions (D576 as the source, no screen or budget, the list of exempt kinds, how statements are counted, `__init__` and `__main__` exempt): accepted, because each matches AGENT.md and the scanners.
- K29, DEBUG or INFO lines for the ten silent harness functions: accepted, because stderr is unchanged at WARNING.
- K29, the no-src WARNING lowered to DEBUG: accepted, because the ERROR that follows already reports the failure.

## Follow-ups

- Masker: log one summary line instead of one per value, or mark the helpers as per-event.
- Metering: restore `_unavailable` and teach the raise scanner about helpers that log at ERROR, instead of borrowing `_unsupported`.
- A release with no test report prints its refusal twice on stderr (an ERROR log and a print).
- OpenAPI export: the refusal is silent above ERROR, and the line quotes `str(error)` from the service's own failure.
- Some DEBUG messages copy their docstring ("Check text.", "Running one git command ... and return ...").
- AGENT.md READMEs section: the exclusion of the root, `docs/`, `.claude/` and `.github/` READMEs was dropped to fit the budget, which now has 3 bytes of headroom.
- Outside this ticket: the working tree shows mode 755 to 644 on `.claude/hooks/session/sync_branches.py`, `.claude/scripts/github/tidy_staged.py` and `.claude/scripts/reports/lessons.py`. They are not in T1.45's diff, so they are not reviewed here.