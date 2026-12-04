"""A blocker that names the check instead of the file goes to the owner of the file its problem names (TKT-19, L-64).

On T1.46 (2026-12-04) K27 named three convention tests, in one string, as its blocker. No task owns them, so the run
stopped for a plan change, though the problem named a devops test file that K19 owns.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, calls_of, gate_commands, simulate

CHECKERS = "tests/conventions/shapes/test_shapes.py, tests/conventions/test_structure.py (findings"


def blocked(problem: str) -> Dict[str, JsonValue]:
    return {**DONE, "status": "blocked", "blocked_by": [{"file": CHECKERS, "problem": problem}]}


class TestCheckerBlockers:
    def test_the_file_the_problem_names_goes_to_its_owner_and_the_task_is_retried(self, tmp_path: Path) -> None:
        answers = {"implementer": [blocked("The async tests of tests/a.py come before the sync ones."), DONE]}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        assert [c["label"] for c in calls_of(ran, "test-writer")] == ["K01 test-writer", "K01 test-writer (fix)"]
        assert [c["label"] for c in calls_of(ran, "implementer")] == ["K02 implementer", "K02 implementer"]
        assert "stopped" not in ran["result"]
        fix = str(calls_of(ran, "test-writer")[1]["prompt"])
        assert "tests/a.py" in fix
        assert "found by tests/conventions/shapes/test_shapes.py, tests/conventions/test_structure.py" in fix
        assert [line for line in ran["logs"] if "K02: no task owns its blocker" in line and "(L-64)" in line]

    def test_a_problem_that_names_no_file_of_the_plan_still_stops_for_a_plan_change(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, RUN, gate_commands(), {"implementer": blocked("The exceptions are misplaced.")})
        assert [c["label"] for c in calls_of(ran, "implementer")] == ["K02 implementer"]
        assert str(ran["result"]["stopped"]).startswith("Wave 2: blocked by file(s) no task of the approved plan owns")
