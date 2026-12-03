"""A task whose ``files`` holds a glob owns every path the glob matches, when integrate judges its hand-off (TKT-19).

On 2026-12-03 T1.46 stopped in wave 2: K10 owned ``backend/models/src/erp_models/**`` and renamed its plural entity
folders to singular ones, but integrate read the glob as the literal prefix ``erp_models/**/`` and refused all 152
paths as "a new path outside the folders of K10".
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.harness.ticket_tree.fixer_files.helpers import (
    BASE_SERVICE,
    ENTITIES,
    OLD_SUB_FOLDER_FILE,
    TASKS,
    THING,
    planned_repo,
)
from tests.harness.ticket_tree.helpers import add_worktree, run, run_json, worker_writes

SINGULAR_FILE = f"{ENTITIES}/legacy_entity/old.py"
NEW_FOLDER_FILE = f"{ENTITIES}/country/__init__.py"
SIBLING = "backend/svc/src/erp_svc/other/new.py"


def tasks_owning(entry: str) -> List[Dict[str, JsonValue]]:
    """Return the default plan, its task K01 owning ``entry`` instead of its two files."""
    return [{**TASKS[0], "files": [entry]}, *TASKS[1:]]


class TestTicketTreeGlobFiles:
    @pytest.mark.parametrize(
        "entry",
        [f"{ENTITIES}/**", "backend/*/src/erp_svc/entities/**"],
        ids=["T1.46 K10, a ** folder", "a * folder above a ** folder"],
    )
    def test_t1_46_new_and_moved_paths_under_the_task_s_glob_are_integrated(self, tmp_path: Path, entry: str) -> None:
        main = planned_repo(tmp_path, tasks_owning(entry))
        worker = add_worktree(main, "w1")
        assert run(worker, "start").returncode == 0
        (worker / SINGULAR_FILE).parent.mkdir(parents=True)
        (worker / OLD_SUB_FOLDER_FILE).rename(worker / SINGULAR_FILE)
        (worker / NEW_FOLDER_FILE).parent.mkdir(parents=True)
        (worker / NEW_FOLDER_FILE).write_text("", encoding="utf-8")
        (worker / BASE_SERVICE).write_text("class BaseService:\n    x = 1\n", encoding="utf-8")
        assert run(worker, "handoff", "--task", "K01").returncode == 0
        result = run_json(main, "integrate", "--task", "K01")
        assert result["refused"] == []
        assert result["blocked_handoffs"] == []
        assert result["integrated"] == ["K01"]
        assert result["added"] == []
        assert (main / SINGULAR_FILE).read_text(encoding="utf-8") == "OLD = 1\n"
        assert (main / NEW_FOLDER_FILE).is_file()
        assert not (main / OLD_SUB_FOLDER_FILE).exists()

    def test_a_glob_does_not_cover_a_sibling_folder(self, tmp_path: Path) -> None:
        main = planned_repo(tmp_path, tasks_owning(f"{ENTITIES}/**"))
        worker_writes(main, "w1", "K01", {SIBLING: "x = 1\n"})
        result = run_json(main, "integrate", "--task", "K01")
        assert result["integrated"] == []
        assert [item["file"] for item in result["refused"]] == [SIBLING]
        assert not (main / SIBLING).exists()
        assert (main / THING).read_text(encoding="utf-8") == "THING = 1\n"
