# T1.46: Review note

**Verdict:** ✅ Approved (round 2, confirming fixes) · **Branch:** `ticket/T1.46`

## What changed

- The agent rights are now records of the DevOps agent entity. `DevOpsAgentRepository` takes `runs_path` and `rights_path`, and has async `create_right`, `read_right` and `list_rights`, which behave exactly like the deleted `AgentRightRepository`: the last line saved wins, rights are sorted by permission value, and an unreadable line raises `SEDevOpsAgentRightRecordUnreadableError`.
- `DevOpsAgentService` builds and holds only `devops_agent_repository` and the audit repository. `_is_granted`, `rights`, `right` and `change_right` call the repository's `*_right` methods. `CostService` and `QualityService` build the repository with both paths.
- Every `Devops` in a Python name of `backend/devops` and `backend/models` is now `DevOps`: services, repositories, error families and model exceptions, with their re-exports, handler mappings, docstrings and the OpenAPI snapshot. File names are unchanged.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. The package holds only api, service, storage and utils; no service has `models/` | `tests/conventions/service_packages/`, tests-evidences/pytest.txt | ✅ Pass (unchanged since round 1) |
| 2. The new test fails on its fixtures and passes on the repository | `test_service_package_scanner.py`, `test_service_entity_scanner.py`, tests-evidences/pytest.txt | ✅ Pass (unchanged since round 1) |
| 3. One folder and one Service or Repository per entity; no service outside `service/`; `api/` imports no `storage/` | `test_devops_agent_repository_rights.py`, `test_devops_agent_repository_rights_failures.py`, tests-evidences/pytest-backend-devops.txt (1237 passed); `storage/agent_right/` is gone | ✅ Pass |
| 4. No Python name holds `Devops`; no entity folder is plural | K23's grep on backend/devops and backend/models prints nothing; tests-evidences/pytest-backend-models.txt (4204 passed), mypy.txt (no issues) | ✅ Pass |
| 5. OpenAPI paths unchanged | `backend/devops/tests/api/test_openapi.py`; the snapshot diff only renames an exception in a description | ✅ Pass |
| 6. Boundary test, fresh importers.yaml, layout test, readmes check | tests-evidences/pytest.txt (6350 passed), readmes.txt (empty) | ✅ Pass |

## Look at first

- **Agent rights (permissions)**: read `backend/devops/src/erp_devops/storage/devops_agent/devops_agent.py` (`_parse_rights`, `_last_per_permission`, `create_right`, `read_right`, `list_rights`) and `backend/devops/src/erp_devops/service/devops_agent/devops_agent.py` (`_is_granted`, `change_right`) line by line. A forbidden grant is still audited as RIGHT_REFUSED and then raised. A missing rights file still means nothing is granted, because `read_right` returns `None` and `_is_granted` returns `False`.
- **Problem mapping**: `backend/devops/src/erp_devops/api/exception_handlers/run_problem_handler.py`. The renamed classes keep the 409 and 422 answers, and `FIELD_PATTERN` still matches the `SEDevOps...Invalid<Field>` names.

## Assumptions accepted

- The rights tests are split into a behaviour class and a failure class, one per file. Accepted: one class per file, and the folder holds four files.
- The rights' unsupported-operation test is dropped. Accepted: the right methods have no update or delete.
- The rights file is read and written through the path argument of the inherited `JsonLinesRepository` helpers. Accepted: one copy of the file I/O.

## Follow-ups

- `backend/devops/README.md`, step 2 says each repository "owns one file", but `DevOpsAgentRepository` now owns two. Step 6 says `AgentRight` where the model is `DevOpsAgentRight`.
- The twin-folder scanner should know which entities D581 merged, so that a folder like `agent_right/` next to `devops_agent/` cannot get past it again (carried over from round 1).
