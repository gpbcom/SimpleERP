# T1.57: Review note

**Verdict:** ✅ Approved (confirm fixes) · **Branch:** `ticket/T1.57`

This round checked only the fix for the one blocking finding from the previous run (per-row INFO logs from `Statements.column_values`). That finding is resolved, and the fix adds no blocking defect.

## What changed

- **Per-row logs back at DEBUG:** `Statements.column_values` (backend/shared/common-storage-lib/src/common_storage_lib/database/statements.py) logs `Reading the columns of one %s.` at DEBUG. Both it and `_values` are marked `Runs for every event`, and point to the INFO lines of `add` and of the repositories that call `_values_of`. A masked copy of 1,000 value rows no longer writes 1,000 INFO lines.
- **Direct test of the column rule:** the new `tests/database/statements/test_column_values.py` checks four things. The pairs come in column order. Identity and server-default columns left `None` are left out. A value given for them is kept. One `add` of 1 or of 25 rows writes the same two INFO lines.

## Acceptance criteria

Unchanged from round 1. This delta changes no criterion's evidence. `checks.py` ran again after the fix: tests-evidences/verdict.json passed, pytest-backend-shared-common-storage-lib.txt shows 615 passed, and pytest.txt shows 7227 passed and 4 skipped. All 12 criteria stay ✅ Pass.

## Look at first

- statements.py lines 45-90: the DEBUG level and the two `Runs for every event` notes.
- test_column_values.py, `test_one_add_of_many_rows_logs_no_info_line_per_row`: it is parametrised on 1 and 25 rows and expects exactly two INFO lines from the Statements logger, so a per-row INFO line would fail it.
- Identity, permissions and company isolation are untouched by this delta.

## Assumptions accepted

- `_values` has no log line of its own: it is marked as running for every event, and `column_values` keeps the DEBUG line.
- The test counts only the Statements logger's records, which is the scope of the finding.

## Follow-ups

- No sample table has a column with a client-side default, so that case of the rule is untested. The test named for a server default actually sets the identity column `id`: rename it. Owner: K02.
- Regenerate EXPLAIN.md and IMPLEMENTATION.md for the DEBUG level and the new test (TKT-14).
- Carried over: the empty `Database` alias in `erp_devops/storage/bases/database.py`; the Helm `database.port`; `validate_database` silently dropping fields; `importers.yaml` trusted as written; the `databases.yaml` path outside an editable install.
