from __future__ import annotations

import json
from pathlib import Path
from typing import Dict

from pydantic import JsonValue

from tests.harness.ticket_tree.helpers import add_worktree, make_repo, run, run_json

MEMBERS_KEY = "members"


def write(worker: Path, relative: str, text: str) -> None:
    """Write one file of a worker worktree.

    Args:
        worker (Path): The worker worktree.
        relative (str): The file, relative to it.
        text (str): Its text.
    """
    path = worker / relative
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def started(worker: Path, task: str) -> Dict[str, JsonValue]:
    """Start a worker for a task and return what ``start`` printed.

    Args:
        worker (Path): The worker worktree.
        task (str): The task ID.

    Returns:
        Dict[str, JsonValue]: The printed result.
    """
    result = run(worker, "start", "--task", task)
    assert result.returncode == 0, result.stderr
    printed: Dict[str, JsonValue] = json.loads(result.stdout)
    return printed


def handed_off(main: Path, name: str, task: str, relative: str, text: str) -> None:
    """Start a worker for a task, write one file and hand it off.

    Args:
        main (Path): The main checkout.
        name (str): The name of the worker worktree.
        task (str): The task ID.
        relative (str): The file it writes.
        text (str): Its text.
    """
    worker = add_worktree(main, name)
    started(worker, task)
    write(worker, relative, text)
    assert run(worker, "handoff", "--task", task).returncode == 0


class TestMergedFixerContinuation:
    """The tests of a merged fixer that continues the work each of its tasks left (L-88, TKT-11).

    Notes:
        - On T1.53 (2026-12-10) K42 and the fixers of K12 and K13 blocked each other, and four runs stopped. The
          workflow now merges such a cycle into one fixer, ``FIX-K12+K13+K42``, whose ``ticket_tree.py start --task``
          carries the pending hand-off of each member, so that it finishes their work instead of redoing it.
    """

    def test_a_merged_fixer_carries_the_pending_hand_off_of_each_of_its_tasks(self, tmp_path: Path) -> None:
        """Check that ``start --task FIX-K01+K02`` applies the pending hand-offs of K01 and K02.

        Args:
            tmp_path (Path): A folder of the test.
        """
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        handed_off(main, "w1", "K01", "tests/test_seed.py", "seed = 1\n")
        handed_off(main, "w2", "K02", "src/app.py", "app = 2\n")
        merged = add_worktree(main, "w3")
        continued = started(merged, "FIX-K01+K02").get("continued")
        assert isinstance(continued, dict), continued
        members = continued[MEMBERS_KEY]
        assert isinstance(members, dict)
        assert sorted(members) == ["K01", "K02"]
        assert all(isinstance(one, dict) and one["applied"] is True for one in members.values())
        assert (merged / "tests/test_seed.py").read_text(encoding="utf-8") == "seed = 1\n"
        assert (merged / "src/app.py").read_text(encoding="utf-8") == "app = 2\n"

    def test_a_merged_fixer_with_its_own_earlier_attempt_continues_that_one_only(self, tmp_path: Path) -> None:
        """Check that a merged fixer taken again continues its own hand-off, which already holds its members' work.

        Args:
            tmp_path (Path): A folder of the test.
        """
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        handed_off(main, "w1", "K01", "tests/test_seed.py", "seed = 1\n")
        handed_off(main, "w2", "FIX-K01+K02", "src/app.py", "app = 3\n")
        again = add_worktree(main, "w3")
        continued = started(again, "FIX-K01+K02").get("continued")
        assert isinstance(continued, dict), continued
        assert MEMBERS_KEY not in continued
        assert continued["applied"] is True
        assert continued["files"] == ["src/app.py", "tests/test_seed.py"]

    def test_a_fix_task_named_after_a_file_has_no_members(self, tmp_path: Path) -> None:
        """Check that ``FIX-<file>`` continues nothing of the plan's tasks.

        Args:
            tmp_path (Path): A folder of the test.
        """
        main = make_repo(tmp_path)
        run_json(main, "prepare")
        handed_off(main, "w1", "K01", "tests/test_seed.py", "seed = 1\n")
        fixer = add_worktree(main, "w2")
        assert "continued" not in started(fixer, "FIX-tests/test_seed.py")
