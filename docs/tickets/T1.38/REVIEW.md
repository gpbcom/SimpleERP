# T1.38: Review note

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.38`

## What changed

- The `devops` service has no `enums/` package left. Each model folder holds one sorted `enums.py`, mirrored by one `test_enums.py` with a single parametrised `TestEnums` class.
- Every `devops` exception, in models, service and storage, sits in a grouped file: `exceptions/<model>_exceptions.py` opened by its `SEInvalid<Model>Exception` base, or `exceptions/<domain>_errors.py` opened by its `SE<Domain>Error`. Each `exceptions/__init__.py` re-exports its file. Model exceptions moved next to their model, for example `models/github/issues/exceptions/`.
- A harness codemod, `.claude/scripts/layout/shape_codemod.py` (`ShapeCodemod`, with `EnumGrouper`, `ExceptionGrouper` and `ImportRewriter`), plans both groupings before any write and rewrites the imports of `src/` and `tests/`. It has a `--check` mode, and a second run does nothing.
- New conventions rules apply to converted packages, those with a name that is not in `LAYOUT_PENDING`. `devops` is removed from that list. The rules are: no `enums` folder, an enum only in `enums.py`, sorted enums, every `enums.py` with its `test_enums.py`, and an exception only in its model's or family's file. The one-class-per-file rule allows the two grouped shapes.
- `AGENT.md` now states the new shapes in File shape, Exceptions, Data and enums and Tests. Two plan changes were approved by the person: the TKT-22 always-loaded budget goes from 47,000 to 48,500 bytes, and `devops` tests run with `--import-mode=importlib`.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. No `enums/` folder left, one `enums.py` with its `test_enums.py` per folder | `tests/conventions/shapes/test_shape_conventions.py` (`test_no_folder_is_named_enums`, `test_every_enums_file_has_its_test_file`) in `tests-evidences/pytest.txt` | ✅ Pass in the clean tree. The main checkout still has 11 `enums/` folders holding only `__pycache__`, see the follow-ups |
| 2. No one-exception file, grouped per model or family, re-exported | `test_every_exception_is_in_the_file_of_its_model_or_family` and the ExceptionScanner exports in `tests-evidences/pytest.txt`. Every devops grouped file has 2 to 13 classes | ✅ Pass |
| 3. Each new rule fails on its fixture, and a pending package is skipped | `tests/conventions/shapes/test_shape_scanner.py` (`test_each_broken_tree_fails_its_rule_exactly_once`, `test_the_offences_of_a_pending_package_are_not_reported`), `test_grouped_files.py` | ✅ Pass |
| 4. devops pytest, mypy and conventions pass | `tests-evidences/pytest-backend-devops.txt` (1675 passed), `mypy.txt` (no issues in 677 files), `pytest.txt` (4675 passed) | ✅ Pass |
| 5. AGPL boundary test passes and the image builds | `backend/devops/tests/boundary/` in `pytest-backend-devops.txt`, `docker-build-backend-devops.txt`, `trivy-backend-devops.txt` | ✅ Pass |
| 6. Docs, READMEs and graphs updated, `test_repository_paths.py` passes, `AGENT.md` states the shapes | `tests-evidences/readmes.txt` (empty), `ticket-refs.txt`, `pytest.txt` (tests/layout). No tracked page names a removed devops module | ✅ Pass |

## Look at first

- The rule that lets grouped files hold several classes, which is the loosening of a hard rule: `tests/conventions/convention_scanner.py` (`grouped_file`) and `tests/conventions/shapes/shape_scanner.py` (`_breaks_shape`, `misplaced_exceptions`). Check that an `enums.py` allows only enum-derived classes, and that a grouped exceptions file needs `SE` classes in an `exceptions/` folder.
- `ExceptionScanner.misplaced_exceptions` now skips converted `src/` folders only. `misnamed_exceptions` and `unexported_exceptions` still read everything: `tests/conventions/exceptions/exception_scanner.py`, `tests/conventions/helpers.py` (`layout_converted`).
- The API error mapping depends on the exception hierarchy, which is kept, while the imports moved: `api/exception_handlers/problem_handler.py`, `read_problem_handler.py`, `models/reads/exceptions/__init__.py` (re-exports the filters, items and tickets sub-packages). There is no identity, permission or company-data path in this change.
- The budget raise and its reason: `docs/harness/rules/tkt-22.md`, `tests/harness/rules/helpers.py`.

## Assumptions accepted

- All worker assumptions (K02 to K11) and the ticket's assumptions are accepted. Each is conservative or follows AGENT.md and D576. The two person-approved plan changes (importlib mode, budget at 48,500) are recorded in PROGRESS.md.

## Follow-ups

- `ShapeScanner.enum_folders` reports a folder that holds only `__pycache__`, so `test_no_folder_is_named_enums` fails in the main checkout today. Remove the stale `backend/devops/**/enums/__pycache__` folders, and make the rule ignore folders with no `.py` file.
- Two codemod gaps before T1.41 reuses the codemod: it copies non-sibling relative imports of moved modules unchanged, and it drops a parent `exceptions/__init__.py`'s re-exports of its sub-packages. K10 fixed both by hand here.
- `ShapeCodemodCommand` prints its refusal without logging it at INFO (AGENT.md Harness code).
- AGENT.md's Exceptions section does not say that pending packages keep one file per exception, nor that a sub-model's exceptions share its parent model's file (`page_filter_exceptions.py`).
- The retired-path list of `test_repository_paths` (`retired_lines.py`) does not yet name the removed `enums/` folders, which the T1.37 row anticipates.
- No rule enforces "no file holds one exception alone". The devops tree meets it today.
