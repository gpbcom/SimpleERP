from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, TASKS, calls_of, gate_commands, simulate, step

PROBLEM = "The image still makes the data folder."


def blocked(*files: str) -> Dict[str, JsonValue]:
    """Return a worker result blocked by the given files.

    Args:
        files (str): The files that block the worker.

    Returns:
        Dict[str, JsonValue]: The blocked result.
    """
    return {**DONE, "status": "blocked", "blocked_by": [{"file": f, "problem": PROBLEM} for f in files]}


def later_task() -> Dict[str, Dict[str, JsonValue]]:
    """Return the gate commands of the default plan with a third task in a later wave, owning ``Dockerfile``.

    Returns:
        Dict[str, Dict[str, JsonValue]]: The gate commands.
    """
    later = {"id": "K03", "title": "Image", "agent": "implementer", "depends_on": ["K02"], "wave": 3}
    tasks: List[Dict[str, JsonValue]] = [*TASKS, {**later, "files": ["Dockerfile"]}]
    return gate_commands(**{"plan.py outline": step([json.dumps(tasks)])})


class TestUnstartedOwners:
    """Tests of a fixer blocked by a file whose owner has not done its own work yet (TKT-19, L-90).

    Notes:
        - On 2026-12-10 T1.53's wave 10 sent ``backend/devops/Dockerfile``, which blocked K01's fixer, to K43, a task of
          a later wave. K43's fix was integrated, so every later run skipped K43's wave, and its chart and Compose
          changes were never made.
    """

    def test_t1_53_a_file_of_a_later_wave_is_not_sent_to_its_owner(self, tmp_path: Path) -> None:
        """Check that a fixer's blocking file owned by a task of a later wave sends no fixer to that task.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        answers: Dict[str, JsonValue] = {
            "implementer": [blocked("tests/a.py"), DONE],
            "test-writer": [DONE, blocked("Dockerfile"), DONE],
        }
        ran = simulate(tmp_path, RUN, later_task(), answers)
        labels = [c["label"] for c in calls_of(ran, "implementer")]
        assert "K03 implementer (fix)" not in labels
        assert "K03 implementer" in labels

    def test_the_fixer_blocked_only_by_a_later_wave_counts_as_done(self, tmp_path: Path) -> None:
        """Check that the fixer blocked only by a later wave's file is integrated at once, never retried.

        Args:
            tmp_path (Path): The test's temporary folder.
        """
        answers: Dict[str, JsonValue] = {
            "implementer": [blocked("tests/a.py"), DONE],
            "test-writer": [DONE, blocked("Dockerfile"), DONE],
        }
        ran = simulate(tmp_path, RUN, later_task(), answers)
        integrations = [c["prompt"] for c in calls_of(ran, "runner") if "ticket_tree.py integrate" in str(c["prompt"])]
        fixers = [c["label"] for c in calls_of(ran, "test-writer") if c["label"] == "K01 test-writer (fix)"]
        assert "stopped" not in ran["result"]
        assert len(fixers) == 1
        assert sum('--task "K01"' in str(p) for p in integrations) >= 2
