# T1.42: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.42`

Round 2 (confirm fixes). Both blocking findings from round 1 are fixed. The fix diff only changes `/home/guillaume/Documents/Projects/Others/simple-erp/AGENT.md` and refreshes `tests-evidences/`.

## What changed

- Every model, enum and model exception of the open packages moves into `erp_models`, filed by kind (D576). No open service or shared library keeps a `models/` package.
- The conventions tests reject a Pydantic model outside `backend/models/src/` and a `models/` package in an open package. Only the closed devops service keeps its own models.
- AGENT.md gets a Models library section. To stay under the always-loaded budget, its illustrative code blocks were cut. The six-tests-per-model rule is now one prose bullet under Tests.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. No open package has a `models/` package, and every model is in `erp_models` by kind | tests-evidences/pytest.txt (test_no_open_package_has_a_models_package) | ✅ Pass |
| 2. The models rule finds no Pydantic model outside `backend/models/src/` except in the closed service | tests-evidences/pytest.txt (tests/conventions) | ✅ Pass |
| 3. `importers.yaml` test passes and fails on an import it does not list | tests-evidences/pytest-backend-models.txt, tests-evidences/pytest.txt | ✅ Pass |
| 4. mypy and pytest pass, and both images build | tests-evidences/mypy.txt (no issues in 475 files), tests-evidences/pytest.txt (5139 passed), tests-evidences/docker-build-backend-platform.txt, tests-evidences/compose-up.txt | ✅ Pass |
| 5. Docs, specs, READMEs and graphs are updated, `test_repository_paths.py` passes and `readmes.py check` is clean | tests-evidences/pytest.txt | ✅ Pass |

## Look at first

- **AGENT.md's always-loaded budget:** the cut to the File shape, Docstrings, Pydantic models and Tests examples needs the person's decision. Keep it or raise `ALWAYS_LOADED_BUDGET` in `tests/harness/rules/helpers.py`. Files: `AGENT.md`, `tests/harness/rules/helpers.py`.
- **The rule bullet now matches the scanner:** `AGENT.md` line 204 against `tests/conventions/convention_scanner.py` (`models_packages_outside_the_library`, the Pydantic model check).

## Assumptions accepted

- **Trimming the illustrative examples to fit the budget:** accepted for the merge. The rules stay written in prose and the six-tests rule is back. The person has the final say, through IMPLEMENTATION.md.

## Follow-ups

- AGENT.md line 204: say that the closed service's `models/` package is the exception.
- AGENT.md line 454: wrap the six-tests bullet at 120 characters.
- IMPLEMENTATION.md: record the removal of the examples as a decision, with raising the budget as the alternative.