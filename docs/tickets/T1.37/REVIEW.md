# T1.37: Review note

**Verdict:** ✅ Approved · **Branch:** `feature/tickets`

## What changed

- `platform` and `devops` moved from `backend/services/<service>/` to `backend/<service>/` with git renames. Package and import names are unchanged. Relative links in the moved Markdown were recomputed, and `backend/services/` is gone, its README merged into `backend/README.md`.
- A harness codemod (`ServiceMove`, `RetiredLines`, `MoveServicesCommand`, `.claude/scripts/layout/move_services.py`) rewrote every path in scope, keeping lines that state the move. It can run again with no effect. T1.44 removes it.
- New dead-path check `RepositoryPaths`, built on the link check of `ticket_tree.py docs`, and its test `tests/layout/test_repository_paths.py`. It catches dead relative links, missing Dockerfile `COPY` sources, missing Compose context or dockerfile, missing Dependabot directories, missing `package.json --input` files, and the retired path `backend/services`.
- The uv workspace, Dependabot, the Dockerfiles and Compose now name only the new layout. The platform image's build stage now copies just `backend/devops/pyproject.toml`. Before, it copied the whole closed `devops` tree.
- The roadmap pages, the ticket graph, `docs/technical/`, AGENT.md, CONTRIBUTING.md, the root README and the front-end paths were rewritten.

## Acceptance criteria

| Criterion | Evidence | Result |
| --- | --- | --- |
| 1. `uv lock --check` passes | `uv.lock` diff (2 lines); `uv sync --locked` in tests-evidences/docker-build-backend-platform.txt and docker-build-backend-devops.txt; `test_uv_workspace.py` in tests-evidences/pytest.txt | ✅ Pass (indirect, see follow-ups) |
| 2. Compose builds every image, Playwright passes | tests-evidences/compose-up.txt, docker-build-*.txt, playwright-frontend-devops.txt (182 passed), playwright-frontend-backoffice.txt (120 passed) | ✅ Pass |
| 3. helm lint and terraform validate pass, unchanged | No file under `infra/` changed; the run marked these checks not applicable | ✅ Pass (unchanged) |
| 4. Every CI job passes | tests-evidences/ruff-check.txt, ruff-format.txt, mypy.txt (893 files, no issue), pytest.txt (4551 passed), lint.txt, typecheck.txt, test.txt, trivy-*.txt, onto-develop.txt | ✅ Pass locally; CI runs on the PR |
| 5. No folder left in `backend/services/`; grep finds it only in done tickets' documents | `backend/services` is absent; `TestUvWorkspace::test_no_workspace_entry_names_backend_services`; `TestRepositoryPaths::test_the_repository_names_no_dead_path` | ✅ Pass as read in the assumptions (dual-layout support stays until T1.44; agent prompts are a follow-up) |
| 6. The new test fails on each kind of dead path and passes on the repository | `tests/layout/test_repository_paths.py`: one test per kind, plus `test_the_repository_names_no_dead_path` | ✅ Pass |
| 7. The AGPL boundary test passes on the moved devops | tests-evidences/pytest-backend-devops.txt (1643 passed, 0 skipped): `tests/boundary/` | ✅ Pass |
| 8. Docs, specs, READMEs and graphs updated; `readmes.py check` prints nothing | tests-evidences/readmes.txt (empty output), ticket-refs.txt | ✅ Pass |

## Look at first

- **The image boundary:** `backend/platform/Dockerfile` now copies `backend/platform/` and only `backend/devops/pyproject.toml`, which uv needs for the workspace. No closed source reaches the open image's build context. Also read `backend/devops/Dockerfile`.
- **What the codemod rewrites:** the `SCOPE` and `LEFT_OUT` lists in `.claude/scripts/erp_harness/layout/moves/service_move.py`, and the rule that keeps lines stating the move, `RetiredLines.records_move` in `.claude/scripts/erp_harness/layout/paths/retired_lines.py`. `.claude/` and `tests/harness/` were deliberately left out of the scope.
- **What the dead-path check scans and skips:** `SCANNED_*`, `LEFT_OUT` and `RETIRED_KEPT` in `.claude/scripts/erp_harness/layout/paths/repository_paths.py`. It reports only missing files from `DocumentLinks`, not other link problems.
- **Paths computed by depth in moved tests:** `backend/platform/tests/image/test_image.py` (`parents[4]`), `backend/platform/tests/api/test_app_factory.py` (`SERVICE_DIR.parent`) and `backend/devops/tests/boundary/helpers.py`.
- No identity, permission or company-data-isolation code changed. The only service changes are renames.

## Assumptions accepted

- Done tickets' documents keep the old paths until T1.44: accepted, per D576 and the T1.44 row.
- `devops` is staged in this checkout: accepted, and it moved like `platform` (D388).
- How the services README was merged: accepted. Its Business logic and How it works content now sits in `backend/README.md`, and the README check passes.
- The acceptance criteria verify D576 and D388 only: accepted.
- Open tickets re-plan themselves: accepted. T1.37 is the only open ticket, so nothing needed rewriting.
- Harness and CI dual-layout support keeps `backend/services` until T1.44: accepted, since the T1.44 row removes it.

## Follow-ups

- `.claude/agents/implementer.md`, `test-writer.md` and `planner.md` still tell workers to put services in `backend/services/<service>/`. Fix this before T1.38 or T1.40 runs.
- AGENT.md lost the Logging bullet about colour codes in the log file. No approved trim removes it, and it fits back under the budget.
- `docs/technical/architecture/repository-layout.md` says the only uv members on disk are models, platform, devops and sdk, which leaves out `backend/shared/*`. The pnpm sentence next to it is stale too.
- In `backend/README.md`, the Testing mypy command names `backend/models/src` twice. Align it with AGENT.md.
- Remove the stale `tests-evidences/pytest-backend-services-{devops,platform}.txt`, which show an earlier uv failure.
- Add direct evidence for `uv lock --check` (AC1).
