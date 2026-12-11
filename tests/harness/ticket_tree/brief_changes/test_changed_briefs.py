"""A task whose brief changed in ``PLAN.md`` after its own work was integrated runs again (TKT-11, L-94).

Notes:
    On 2026-12-11 the approved fifth plan change of T1.57 gave K20 a new brief, but K20 was already listed as
    integrated, so every later run skipped it and three verify rounds failed on the test that wanted its new work.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.harness.ticket_tree.fixer_files.helpers import TASKS, THING, plan_text, planned_repo
from tests.harness.ticket_tree.helpers import TICKET, TICKET_FOLDER, run_json, state_path, worker_writes

TASK = "K02"
CHANGED_KEY = "changed_briefs"


def plan_with(main: Path, field: str, value: JsonValue) -> None:
    """Rewrite the ticket's ``PLAN.md`` with one field of ``K02`` changed, as an approved plan change does.

    Args:
        main (Path): The main checkout.
        field (str): The field of the task to change.
        value (JsonValue): Its new value.
    """
    tasks: List[Dict[str, JsonValue]] = [{**task, field: value} if task["id"] == TASK else task for task in TASKS]
    (main / TICKET_FOLDER / "PLAN.md").write_text(plan_text(TICKET, tasks), encoding="utf-8")


def integrated_once(tmp_path: Path) -> Path:
    """Return a checkout whose ticket integrated the own work of ``K02`` under its first brief.

    Args:
        tmp_path (Path): The test's folder.

    Returns:
        Path: The main checkout.
    """
    main = planned_repo(tmp_path)
    worker_writes(main, "w1", TASK, {THING: "THING = 2\n"})
    assert run_json(main, "integrate", "--task", TASK)["integrated"] == [TASK]
    assert run_json(main, "status")["integrated"] == [TASK]
    return main


class TestChangedBriefs:
    """The tests of the tasks whose brief changed after their integration."""

    @pytest.mark.parametrize(
        ("field", "value"),
        [("brief", "Write the other thing, and wrap its database error."), ("done_when", "Its wrap test passes.")],
        ids=["T1.57 K20, a new brief", "a new done_when"],
    )
    def test_a_task_whose_brief_changed_after_its_integration_is_no_longer_integrated(
        self, tmp_path: Path, field: str, value: str
    ) -> None:
        """Check that status leaves out a task whose brief changed since its own work was integrated.

        Args:
            tmp_path (Path): The test's folder.
            field (str): The field of the task that changes.
            value (str): Its new value.
        """
        main = integrated_once(tmp_path)
        plan_with(main, field, value)
        status = run_json(main, "status")
        assert status["integrated"] == []
        assert status[CHANGED_KEY] == [TASK]
        assert run_json(main, "prepare")["integrated"] == []

    def test_a_file_added_to_the_task_does_not_run_it_again(self, tmp_path: Path) -> None:
        """Check that a task whose files only grew, as integrate adds a fixer's new paths, stays integrated.

        Args:
            tmp_path (Path): The test's folder.
        """
        main = integrated_once(tmp_path)
        task = next(task for task in TASKS if task["id"] == TASK)
        files = task["files"]
        assert isinstance(files, list)
        plan_with(main, "files", [*files, "backend/svc/src/erp_svc/other/added.py"])
        assert run_json(main, "status")["integrated"] == [TASK]

    def test_its_own_work_integrated_under_the_new_brief_counts_again(self, tmp_path: Path) -> None:
        """Check that the task's own work, run again under its new brief, makes it integrated once more.

        Args:
            tmp_path (Path): The test's folder.
        """
        main = integrated_once(tmp_path)
        plan_with(main, "brief", "Write the other thing, and wrap its database error.")
        worker_writes(main, "w2", TASK, {THING: "THING = 3\n"})
        assert run_json(main, "integrate", "--task", TASK)["integrated"] == [TASK]
        status = run_json(main, "status")
        assert status["integrated"] == [TASK]
        assert status[CHANGED_KEY] == []

    def test_a_task_integrated_before_its_print_stays_until_reopened(self, tmp_path: Path) -> None:
        """Check that a task with no print stays integrated, and that reopen takes it out once.

        Args:
            tmp_path (Path): The test's folder.
        """
        main = integrated_once(tmp_path)
        path = state_path(main, TICKET)
        state = json.loads(path.read_text(encoding="utf-8"))
        state.pop("prints")
        path.write_text(json.dumps(state), encoding="utf-8")
        plan_with(main, "brief", "Write the other thing, and wrap its database error.")
        assert run_json(main, "status")["integrated"] == [TASK]
        reopened = run_json(main, "reopen", "--task", TASK)
        assert reopened["reopened"] == [TASK]
        assert reopened["integrated"] == []
        assert run_json(main, "status")["integrated"] == []
        again = run_json(main, "reopen", "--task", TASK)
        assert again["reopened"] == []
        assert again["not_integrated"] == [TASK]
