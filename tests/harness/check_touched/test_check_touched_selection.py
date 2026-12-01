"""The stop hook selects the checks of the worker's change, as CI selects the front ends (TKT-13, LV-P0-01).

In P0, 39 of 97 verify rounds failed, mostly on checks the worker never ran: a front end that a shared package breaks,
a lock file out of date. Its Python tests are only the changed parts' own since 2026-12-01: every package's tests and
the whole repository suite, in up to 8 worktrees at once, overloaded the machine; the verifier runs them, once.
"""

from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict, List

# First-party imports
from tests.harness.check_touched.helpers import (
    add_worktree,
    detector_files,
    make_repo,
    real_catalogue,
    run_hook,
    write,
)

APP = "frontend/backoffice"
UI = "frontend/packages/ui"
PACKAGE_JSON = "{}\n"


class TestCheckTouchedSelection:
    def dry_run(self, tmp_path: Path, committed: Dict[str, str], changed: List[str]) -> List[str]:
        tmp_path.mkdir(parents=True, exist_ok=True)
        main = make_repo(tmp_path, real_catalogue(), {**detector_files(), **committed})
        worker = add_worktree(main, tmp_path)
        write(worker, {relative: "x = 1\n" for relative in changed})
        return run_hook(worker, "--dry-run").stdout.splitlines()

    def test_a_shared_front_end_package_change_checks_every_front_end_that_uses_it(self, tmp_path: Path) -> None:
        committed = {f"{APP}/package.json": PACKAGE_JSON, f"{UI}/package.json": PACKAGE_JSON}
        lines = self.dry_run(tmp_path, committed, [f"{UI}/src/button.ts"])
        assert f"pnpm typecheck {APP}: pnpm --filter ./{APP} run --if-present typecheck" in lines
        assert f"pnpm typecheck {UI}: pnpm --filter ./{UI} run --if-present typecheck" in lines

    def test_a_shared_models_change_runs_its_own_tests_not_every_package_s(self, tmp_path: Path) -> None:
        committed = {
            "backend/services/sales/tests/test_quote.py": "x = 1\n",
            "backend/models/tests/sales/test_quote.py": "x = 1\n",
        }
        lines = self.dry_run(tmp_path, committed, ["backend/models/src/erp_models/sales/quote.py"])
        assert any(line.endswith("pytest backend/models/tests -q -n 2 -o verbosity_assertions=2") for line in lines)
        assert not any("pytest backend/services/sales/tests" in line for line in lines)

    def test_a_front_end_change_installs_the_workspace_from_its_lock_once_it_exists(self, tmp_path: Path) -> None:
        install = "pnpm install: pnpm install --frozen-lockfile --prefer-offline"
        without = self.dry_run(tmp_path / "a", {f"{APP}/package.json": PACKAGE_JSON}, [f"{APP}/src/main.ts"])
        assert install not in without
        committed = {f"{APP}/package.json": PACKAGE_JSON, "pnpm-workspace.yaml": "packages: []\n"}
        assert install in self.dry_run(tmp_path / "b", committed, [f"{APP}/src/main.ts"])

    def test_a_playwright_test_change_lists_the_playwright_tests(self, tmp_path: Path) -> None:
        committed = {f"{APP}/package.json": PACKAGE_JSON, f"{APP}/e2e/playwright.config.ts": "export default {}\n"}
        lines = self.dry_run(tmp_path, committed, [f"{APP}/e2e/quotes/list.e2e.ts"])
        listing = "playwright test --list --config e2e/playwright.config.ts"
        expected = f"playwright list {APP}: pnpm --filter ./{APP} exec {listing}"
        assert expected in lines
        assert not any(line.startswith(f"pnpm test {APP}") for line in lines)

    def test_a_specification_page_selects_nothing(self, tmp_path: Path) -> None:
        assert self.dry_run(tmp_path, {}, ["docs/specs/02-functional/f06-sales/README.md"]) == []
