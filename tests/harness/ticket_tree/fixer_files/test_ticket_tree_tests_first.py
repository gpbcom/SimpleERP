"""Only its writer deletes a test written first, when integrate judges a hand-off (TKT-4, L-69).

On 2026-12-04 a fixer of T1.46 whose task owned ``backend/devops/tests/storage/**`` deleted the tests K02 had written
first for the merge of ``budget_notice/`` into ``budget/``: the merge the plan pins was undone, and only the last
check of the last round failed.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.harness.ticket_tree.fixer_files.helpers import BASE_SERVICE, MOVED, MOVES, TASKS, planned_repo
from tests.harness.ticket_tree.helpers import add_worktree, run, run_json

FIRST_TEST = f"{MOVES}/{MOVED[0]}"


def tasks_with_k01_over_the_tests() -> List[Dict[str, JsonValue]]:
    """Return the default plan, its task K01 also owning the folder of K03's tests through a glob."""
    return [{**TASKS[0], "files": [BASE_SERVICE, f"{MOVES}/**"]}, *TASKS[1:]]


def hand_off_without_the_first_test(main: Path, task: str) -> None:
    worker = add_worktree(main, "w1")
    assert run(worker, "start").returncode == 0
    (worker / FIRST_TEST).unlink()
    assert run(worker, "handoff", "--task", task).returncode == 0


class TestTicketTreeTestsFirst:
    @pytest.mark.parametrize("task", ["FIX-K01", "K01"], ids=["T1.46, a fixer", "the task itself"])
    def test_a_hand_off_deleting_a_test_another_task_wrote_first_is_refused(self, tmp_path: Path, task: str) -> None:
        main = planned_repo(tmp_path, tasks_with_k01_over_the_tests())
        hand_off_without_the_first_test(main, task)
        result = run_json(main, "integrate", "--task", task)
        assert result["integrated"] == []
        assert result["refused"] == [
            {
                "task": task,
                "file": FIRST_TEST,
                "owner": "K03",
                "reason": "a test K03 wrote first, which only K03 deletes (TKT-4)",
            }
        ]
        assert (main / FIRST_TEST).is_file()

    def test_its_writer_deletes_its_own_test(self, tmp_path: Path) -> None:
        main = planned_repo(tmp_path, tasks_with_k01_over_the_tests())
        hand_off_without_the_first_test(main, "K03")
        result = run_json(main, "integrate", "--task", "K03")
        assert result["refused"] == []
        assert result["integrated"] == ["K03"]
        assert not (main / FIRST_TEST).exists()

    def test_a_task_whose_glob_covers_the_test_still_changes_it(self, tmp_path: Path) -> None:
        main = planned_repo(tmp_path, tasks_with_k01_over_the_tests())
        worker = add_worktree(main, "w1")
        assert run(worker, "start").returncode == 0
        (worker / FIRST_TEST).write_text("def test_0() -> None:\n    assert True\n", encoding="utf-8")
        assert run(worker, "handoff", "--task", "K01").returncode == 0
        result = run_json(main, "integrate", "--task", "K01")
        assert result["refused"] == []
        assert result["integrated"] == ["K01"]
        assert "assert True" in (main / FIRST_TEST).read_text(encoding="utf-8")
