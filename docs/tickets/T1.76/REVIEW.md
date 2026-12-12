# T1.76: Review note

**Verdict:** ✅ Approved (round 2, fixes confirmed) · **Branch:** `ticket/T1.76`

## What changed

- The devops, entities and metering READMEs now describe the code as it is. A repository's other records are options of the five operations. The `record` enum sends each kind to a private helper of the repository class. BaseRepository's five operations, not its constructors, take `**kwargs: Unpack[RepositoryOptions]`. The metering start log lines are named correctly.
- Decision, approved by the person as a plan change: the code was brought in line with AGENT.md and D602, rather than the docs being weakened. All 16 option TypedDicts (15 in devops, 1 in metering) now extend their base's `RepositoryOptions`.
- D602, AGENT.md and `RepositoryOptionScanner` now let an `internals/` module import the bases' `internals/options.py`. Every other `internals/` module stays private. Five new scanner fixtures cover this: 2 allowed and 3 refused.
- `verdict.json` is now passing. The earlier pytest failure (the always-loaded budget of AGENT.md) is fixed.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. Only create/read/update/delete/list on repositories | tests/conventions/repository_options/, tests-evidences/pytest.txt | ✅ Pass |
| 2. mypy refuses a missing, wrong or unknown option | tests-evidences/mypy.txt | ✅ Pass |
| 3. Each D602 conventions test fails on its fixture | test_repository_option_scanner.py (5 new cases), tests-evidences/pytest.txt | ✅ Pass |
| 4. No `Any` or plain dictionary added | tests-evidences/ruff-check.txt, mypy.txt | ✅ Pass |
| 5. SQL statement count unchanged | tests-evidences/pytest-backend-devops.txt | ✅ Pass |
| 6. OpenAPI of devops and platform unchanged | tests-evidences/pytest-backend-devops.txt, pytest-backend-platform.txt | ✅ Pass |
| 7. Service tests pass, changed only at repository calls | tests-evidences/pytest-backend-*.txt | ✅ Pass |
| 8. Every CI job passes | tests-evidences/verdict.json (passed: true) | ✅ Pass (local); CI on the PR |

## Look at first

- The scanner exemption for the bases' options module: `tests/conventions/repository_options/repository_option_scanner.py` (line 409), with its fixtures in `test_repository_option_scanner.py`.
- The README prose that was rewritten: `backend/devops/README.md` lines 308-316 and 1041-1042, `backend/shared/entities/README.md` line 39, `backend/shared/metering/README.md` line 114.
- The fix changes no identity, permission or company-isolation path. The option TypedDicts declare the same keys as before. Only their base changed, and `RepositoryOptions` declares no keys.

## Assumptions accepted

- The TypedDicts extend `RepositoryOptions` (plan change approved by the person on 2026-12-12 at 21:57): accepted, because it makes the code match AGENT.md and D602.
- OutboxStore and RequestContextStore are not repositories: accepted, per D602.
- The criteria cite only D602 and D578: accepted, because the roadmap row names nothing else.
- `backend/shared/country-rules` holds CountryPackRepository: accepted.

## Follow-ups

- Re-wrap the AGENT.md line 56 and metering README line 114, which now run past 120 characters.
- Limit the scanner's `storage/internals/options` exemption to `erp_entities`, and add a fixture for another package.
- Redraw the devops and metering graphs for the new import edges if `readmes.py check` flags them.
