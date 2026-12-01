"""The stop hook checks only what the worker changed, and nothing for documentation (TKT-13).

On 2026-12-01 a doc-writer's ``.md`` under ``.claude/`` ran the whole repository suite (2,413 tests) in its worktree, as
CI's ``repository`` flag selects it, and a package change ran it too, in up to 8 worktrees at once. The verifier's
``checks.py`` stays the full gate (TKT-6).
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.harness.check_touched.helpers import (
    add_worktree,
    catalogue_text,
    detector_files,
    make_repo,
    real_catalogue,
    run_hook,
    write,
)

WHOLE_SUITE = "pytest tests -q -n 2 -o verbosity_assertions=2"
PRESENT = [
    "tests/harness/checks",
    "tests/conventions",
    "backend/models/tests/sales",
    "backend/shared/lifecycle/tests/x",
]
DOCUMENTATION = [
    ".claude/agents/doc-writer.md",
    "docs/technical/architecture/x.md",
    "backend/shared/lifecycle/README.md",
    "backend/shared/lifecycle/.graphify/graph.svg",
]


class TestCheckTouchedScope:
    def dry_run(self, tmp_path: Path, changed: List[str]) -> List[str]:
        main = make_repo(tmp_path, real_catalogue(), detector_files())
        worker = add_worktree(main, tmp_path)
        for folder in PRESENT:
            (worker / folder).mkdir(parents=True, exist_ok=True)
        write(worker, {relative: "x = 1\n" for relative in changed})
        return run_hook(worker, "--dry-run").stdout.splitlines()

    def test_a_documentation_only_change_runs_nothing(self, tmp_path: Path) -> None:
        rule: Dict[str, JsonValue] = {"name": "anything", "match": ".", "run": [sys.executable, "-c", "exit(1)"]}
        main = make_repo(tmp_path, catalogue_text([rule]))
        worker = add_worktree(main, tmp_path)
        write(worker, {relative: "# x\n" for relative in DOCUMENTATION})
        assert run_hook(worker, "--dry-run").stdout == ""
        result = run_hook(worker)
        assert result.returncode == 0, result.stderr

    @pytest.mark.parametrize("page", [".claude/agents/doc-writer.md", ".claude/skills/readme/SKILL.md"])
    def test_a_harness_markdown_page_lists_no_check(self, tmp_path: Path, page: str) -> None:
        assert self.dry_run(tmp_path, [page]) == []

    def test_a_package_change_runs_its_own_tests_and_the_conventions_never_the_whole_suite(
        self, tmp_path: Path
    ) -> None:
        lines = self.dry_run(tmp_path, ["backend/shared/lifecycle/src/erp_lifecycle/runnables/runnable.py"])
        runs = [line for line in lines if line.startswith("pytest ")]
        assert any(
            line.endswith("pytest backend/shared/lifecycle/tests -q -n 2 -o verbosity_assertions=2") for line in runs
        )
        assert any(line.endswith("pytest tests/conventions -q -n 2 -o verbosity_assertions=2") for line in runs)
        assert not any(line.endswith(WHOLE_SUITE) for line in runs), runs
        assert not any("backend/models/tests" in line for line in runs), runs

    def test_a_harness_script_change_runs_the_conventions_and_its_own_test_folder_never_the_whole_suite(
        self, tmp_path: Path
    ) -> None:
        changed = [".claude/scripts/erp_harness/checks/x.py", "tests/harness/checks/test_x.py"]
        runs = [line for line in self.dry_run(tmp_path, changed) if line.startswith("pytest ")]
        assert any(line.endswith("pytest tests/conventions -q -n 2 -o verbosity_assertions=2") for line in runs)
        assert any(line.endswith("pytest tests/harness/checks -q -n 2 -o verbosity_assertions=2") for line in runs)
        assert not any(line.endswith(WHOLE_SUITE) for line in runs), runs

    def test_pnpm_install_runs_only_where_node_modules_is_missing(self, tmp_path: Path) -> None:
        app = "frontend/backoffice"
        committed = {f"{app}/package.json": "{}\n", "pnpm-workspace.yaml": "packages: []\n"}
        install = "pnpm install: pnpm install --frozen-lockfile --prefer-offline"
        main = make_repo(tmp_path, real_catalogue(), {**detector_files(), **committed})
        worker = add_worktree(main, tmp_path)
        write(worker, {f"{app}/src/main.ts": "export {}\n"})
        assert install in run_hook(worker, "--dry-run").stdout.splitlines()
        (worker / "node_modules").mkdir()
        assert install not in run_hook(worker, "--dry-run").stdout.splitlines()
