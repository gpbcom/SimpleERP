from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, TASKS, calls_of, gate_commands, simulate, step

PROBLEM = "The root dev group lacks erp-devops."


def blocked(*files: str) -> Dict[str, JsonValue]:
    """Return a worker result blocked by the given files.

    Args:
        files (str): The files that block the worker.

    Returns:
        Dict[str, JsonValue]: The blocked result.
    """
    return {**DONE, "status": "blocked", "blocked_by": [{"file": f, "problem": PROBLEM} for f in files]}


def plan_with(task: Dict[str, JsonValue]) -> Dict[str, Dict[str, JsonValue]]:
    """Return the gate commands of a plan holding the default tasks and one more.

    Args:
        task (Dict[str, JsonValue]): The task added to the plan.

    Returns:
        Dict[str, Dict[str, JsonValue]]: The gate commands.
    """
    tasks: List[Dict[str, JsonValue]] = [*TASKS, task]
    return gate_commands(**{"plan.py outline": step([json.dumps(tasks)])})


class TestRootFileOwners:
    """Tests of the owner of a file at the repository root that blocks a worker (TKT-19, L-89).

    Notes:
        - On 2026-12-10 T1.53 stopped in wave 10: K47 was blocked by ``pyproject.toml``, which K42 owned, and the run
          said no task of the plan owned it, because ``pathsOf`` dropped every name without a ``/``.
    """

    def test_t1_53_a_root_file_of_an_earlier_wave_goes_to_its_owner(self, tmp_path: Path) -> None:
        """Check that a root file an earlier task owns is fixed by that task, and the run does not stop.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        earlier = {"id": "K00", "title": "Lock", "agent": "test-writer", "depends_on": [], "wave": 1}
        commands = plan_with({**earlier, "files": ["pyproject.toml", "uv.lock"]})
        ran = simulate(tmp_path, RUN, commands, {"implementer": [blocked("pyproject.toml"), DONE]})
        assert "stopped" not in ran["result"]
        assert "K00 test-writer (fix)" in [c["label"] for c in calls_of(ran, "test-writer")]

    def test_a_root_file_no_task_owns_still_stops_the_run(self, tmp_path: Path) -> None:
        """Check that a root file no task owns still stops the run for a plan change.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        ran = simulate(tmp_path, RUN, gate_commands(), {"implementer": blocked("pyproject.toml")})
        assert "stopped" in ran["result"]
        assert "no task of the approved plan owns" in str(ran["result"]["stopped"])
