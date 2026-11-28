"""The stop hook runs its checks in a clean tree, as the verifier does (TKT-6, TKT-13, TKT-27).

T0.15's tests passed where `dist/tokens.css` had been built and failed in the verifier's clean checkout, where it is
not committed: a worktree's ignored files hide what a clean checkout lacks.
"""

from __future__ import annotations

# Standard library imports
import sys
from pathlib import Path
from typing import Dict

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.harness.check_touched.helpers import (
    add_worktree,
    catalogue_text,
    make_repo,
    run_hook,
    start_ticket_worker,
    write,
)

IGNORED = "dist/tokens.css"


def exits_when(condition: str) -> Dict[str, JsonValue]:
    """Return a rule on ``.txt`` files that fails when ``condition`` holds in the folder it runs in."""
    code = f"import os, pathlib, sys\nprint(os.getcwd())\nsys.exit(1 if {condition} else 0)"
    return {"name": "probe", "match": r"\.txt$", "run": [sys.executable, "-c", code]}


class TestCheckTouchedCleanTree:
    def test_a_built_file_ignored_by_git_is_not_in_the_tree_the_checks_run_in(self, tmp_path: Path) -> None:
        rule = exits_when(f"pathlib.Path({IGNORED!r}).exists()")
        main = make_repo(tmp_path, catalogue_text([rule]), {".gitignore": "dist/\n"})
        worker = add_worktree(main, tmp_path)
        write(worker, {IGNORED: "built\n", "a.txt": "a\n"})
        result = run_hook(worker)
        assert result.returncode == 0, result.stderr

    def test_the_tree_holds_the_ticket_s_earlier_waves_and_the_worker_s_files(self, tmp_path: Path) -> None:
        rule = exits_when("not (pathlib.Path('earlier.txt').is_file() and pathlib.Path('mine.txt').is_file())")
        main = make_repo(tmp_path, catalogue_text([rule]))
        worker = start_ticket_worker(main, tmp_path, {"earlier.txt": "wave 1\n"})
        write(worker, {"mine.txt": "mine\n"})
        result = run_hook(worker)
        assert result.returncode == 0, result.stderr

    def test_the_tree_is_removed_once_the_checks_end_even_when_they_fail(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path, catalogue_text([exits_when("True")]))
        worker = add_worktree(main, tmp_path)
        write(worker, {"a.txt": "a\n"})
        result = run_hook(worker)
        assert result.returncode == 2
        folder = tmp_path / ".main-erp-checks"
        assert not list(folder.glob("erp-checks-*")) if folder.is_dir() else True

    def test_a_failure_names_the_worker_s_folder_not_the_clean_tree(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path, catalogue_text([exits_when("True")]))
        worker = add_worktree(main, tmp_path)
        write(worker, {"a.txt": "a\n"})
        result = run_hook(worker)
        assert result.returncode == 2
        assert str(worker) in result.stderr
        assert ".main-erp-checks" not in result.stderr
