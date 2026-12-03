# T1.44: Review note (confirm fixes)

**Verdict:** ✅ Approved · **Branch:** `ticket/T1.44`

## What changed

- The coordinator fix you chose rewrote the links in the done tickets' documents (T0.10, T1.12, T1.20, T1.25, T1.28, T1.30 to T1.32, T1.34, T1.38, T1.40, T1.42, T1.43) to the final D580/D581 paths: `service/assemblies`, `service/jobs`, `service/masker`, `service/health_data_guard`, and `erp_outbox/service/factories`.
- In `retired-paths.yaml`, each original file path now maps to its final destination instead of its round-1 target.
- The T1.44 evidence was refreshed. The code checks verdict was reused, because the code tree did not change.

## Acceptance criteria

This round only confirms fixes. The criteria not listed here are unchanged since the round that passed them.

| Criterion | Evidence | Result |
| --- | --- | --- |
| 3. `ticket_tree.py docs` prints nothing on every done ticket | All 306 link targets added by the fix exist. Every named ticket has 0 dead links and 0 out-of-range anchors (T0.10/EXPLAIN.md had 26 dead links on develop). Only the changes-table line is left, which every done ticket shows; you accepted it in PROGRESS.md at 11:37. | ✅ Pass (with your recorded decision) |
| 32. The moved paths are retired paths | `tests-evidences/retired-paths.yaml` file-path entries are final. The guard in `tests/layout/test_repository_paths.py` is unchanged and green under the reused verdict. | ✅ Pass |

## Look at first

- `docs/tickets/T1.20/EXPLAIN.md`, steps 2 to 7: the copy flow and the company binding (`SECopyRunBoundToAnotherCompanyError`) now link to `service/jobs/copy_refresh_job.py` and `service/health_data_guard/health_data_guard.py`. The prose was updated to three repositories, which matches the current code.
- `docs/tickets/T1.44/tests-evidences/retired-paths.yaml`, lines 1143 to 1290 and 1578 to 1590: the remapped entries.

I could not run `ticket_tree.py docs` myself, because my tools are read-only. I checked every link and line anchor of these documents against the working tree and against `origin/develop` instead.

## Assumptions accepted

- The changes-table line that `ticket_tree.py docs` still prints: accepted, as you recorded. It appears on every done ticket, and this ticket does not make it worse.
- The reused code verdict: accepted. The fix changes only documents and evidence.

## Follow-ups

- `retired-paths.yaml`: some module-path entries for tests still map to round-1 modules (`tests.wiring.*`, `tests.lifecycle.*`, `tests.masking.*`, `tests.quality.*`, `tests.eligibility.*`), and two entries map a path to itself.
- The historical changes tables of T0.10 and T1.20 now have duplicate or mis-mapped rows: six 'Added' rows for `event_envelope_exceptions.py`, and `conftest.py` mapped onto `test_copy_read.py`. T0.10 also still mentions `exceptions/fields/`.
- Follow-ups from earlier rounds, kept in PROGRESS.md: imports of exceptions from their files rather than their package, singular folder names against D580's example, the stray `# isort : skip`, the duplicated BASE_NAMES, the wording of criteria 24, 25, 28 and 32, the factories carve-out in the shared-name rule, and a sub-folder for `CopyRefreshJobFactory`.
