# T1.54: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets` (uncommitted)

No blocking finding, six follow-ups. I read the code, the tests and the saved check outputs. I did not run the tests again.

## What changed

- Events wait in the PostgreSQL table `outbox_event` of each service's schema, written in the transaction of the change they announce. The SQLite store and its factory are gone.
- **A relay pass is now one batch** of at most 1,000 events, where it used to publish everything that waited. The service must schedule another pass when the batch was full.
- One relay publishes at a time, through a lock held for the transaction of the batch. The batch is marked in one statement, then events published more than 7 days ago are deleted in a second transaction.
- The usage event writer of `erp_metering` writes through this store in a worker thread, so it no longer blocks the event loop.
- PostgreSQL tests always start the image pinned in `infra/compose/compose.yaml` with Docker, and fail without it. The helper that used local PostgreSQL programs is removed, as you approved at 17:48.

## Acceptance criteria

The test results are in `tests-evidences/pytest-backend-shared-outbox.txt` (86 passed) and `tests-evidences/pytest-backend-shared-metering.txt` (64 passed).

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. A change rolled back leaves no event | `test_a_change_and_its_event_rolled_back_leave_neither`, and the asynchronous case of `test_an_event_added_through_an_asynchronous_connection_follows_its_transaction` | ✅ Pass |
| 2. A committed change leaves exactly one event | `test_a_change_and_its_event_committed_together_leave_both` | ✅ Pass |
| 3. Two relays at once publish no event twice | `test_two_threads_publish_each_event_exactly_once`, `test_a_second_relay_publishes_nothing_and_returns_while_the_first_one_holds_the_lock` | ✅ Pass |
| 4. Same number of statements for 10 and 1,000 events | `test_a_pass_over_ten_events_and_a_pass_over_a_thousand_run_the_same_number_of_statements` | ✅ Pass |
| 5. The table is the one of the data model | `test_outbox_event_table.py`, which reads the specification page and compares it with the PostgreSQL catalogue | ✅ Pass |
| 6. An old published event is deleted, a waiting one never | `test_a_published_event_older_than_the_retention_is_deleted_and_a_waiting_one_stays`, `test_a_pass_deletes_an_event_published_eight_days_ago_and_never_a_waiting_one` | ✅ Pass |
| 7. The usage event writer uses the PostgreSQL store | `test_the_row_is_in_the_outbox_event_table_of_the_schema` | ✅ Pass |
| 8. No `sqlite3` import, and both SQLite classes removed | `test_no_file_of_backend_imports_sqlite3_or_defines_a_sqlite_outbox` | ✅ Pass |
| 9. The checks and `readmes.py check` pass | `pytest.txt`, `mypy.txt`, `ruff-check.txt`, `readmes.txt`. CI itself runs after the push | ✅ Pass locally |

In `playwright-frontend-backoffice.txt`, 12 tests failed once and passed on the serial retry, on a loaded machine. The ticket changes no front end.

## Look at first

- **The relay pass:** `_publish` and `run` in `backend/shared/outbox/src/erp_outbox/service/outbox_relay/outbox_relay.py`. The marks of a batch are committed together, so a failure before that commit can send up to a whole batch again. The data model allows it.
- **Lock, batch and marks:** `lock`, `pending` and `mark_published` in `backend/shared/outbox/src/erp_outbox/storage/postgres/postgres_outbox.py`. Exact sequences are marked, never a range, so an event whose transaction commits late is not lost.
- **Company data isolation:** the same file and `outbox_event_table.py`. The relay reads every company's events and the table has no row-level security, which the data model lists as an exception. Each schema has its own table and lock, and each event carries its `company_id`.
- **Secrets:** the constructor and `add` in `postgres_outbox.py`. The logs hold only identifiers and error types. The two remaining edges are in the chained causes (follow-ups 3 and 4).
- **The graphs of `outbox`, `metering` and `testing`** are redrawn in the checkout but are not among the ticket's tracked files. `ticket_tree.py finish` is written to redraw stale ones for the commit, so check that the commit holds them.

## Assumptions accepted

- **7 days and 1,000 events as defaults:** accepted. The first is the data model's value, the second the largest batch criterion 4 names, and both can be changed in the constructor.
- **One pass is one batch, and a relay that finds the lock taken returns at once:** accepted. The lock must live in the transaction of each batch.
- **The relay deletes old events itself:** accepted. No other job is specified, and a failed deletion never undoes the marks.
- **The store creates its table, without a migration:** accepted for a library that no service runs yet. D593 asks for migrations in the services, see follow-up 5.
- **The outbox stays synchronous:** accepted. D593 says so, and the `run_sync` path is tested for a commit and a rollback.
- **`OutboxEvent` in `erp_outbox`, and constraint names chosen in the code:** accepted. The row never leaves the library, and the data model names no constraint.
- **Docker for every PostgreSQL test, with the change to `erp_testing` and `erp_models.testing`:** accepted. You approved it, and it is in the events of `PROGRESS.md`.
- **No Compose change:** accepted. No image or chart changes, and no service runs the outbox yet.
- **No new dependency, `alembic` kept though unused:** accepted. T1.50 added it and a layout test requires it.

## Follow-ups

1. `backend/shared/metering/tests/conftest.py`: close the database in a `finally`. Today a container that starts but is never ready stays up.
2. `backend/shared/testing/README.md`: its test command should use `--all-packages`, since the tests now import `psycopg`, which `erp-testing` does not declare.
3. `postgres_outbox.py`: an unescaped password holding `@` then `:` is partly quoted in the cause of the malformed-URL error. Raise it `from None` and test it. **Fixed after the review, before the push:** the error is raised without any cause, and the test covers that URL.
4. `postgres_outbox.py` and the outbox README: `hide_parameters` does not hide the row that PostgreSQL quotes on a check violation. Correct the note, or drop the cause.
5. Outbox README: say which database user the relay needs. It creates, marks and deletes through one URL, while the data model separates the owner from the limited user.
6. `TICKET.md`: "Out of scope" still excludes `backend/models`, which the approved plan change touches.
