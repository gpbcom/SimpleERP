"""A fixer keeps the interfaces the plan pins, and a check that contradicts one stops the run (TKT-19, L-71).

On T1.46 (2026-12-04) a convention test, which no task owned, still allowed a repository only its five methods. Three
fixers in a row made it pass by undoing the merges of BudgetRepository and CopyRepository that the plan pins.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, TASKS, calls_of, gate_commands, simulate, step

INTERFACE = "BudgetRepository carries create_notice in src/a.py"
CHECK = "tests/conventions/test_rule.py"
PLAN: List[Dict[str, JsonValue]] = [
    *TASKS,
    {
        "id": "K03",
        "title": "Merge",
        "agent": "implementer",
        "depends_on": ["K02"],
        "files": ["src/a.py", "src/b.py"],
        "wave": 3,
        "interface": INTERFACE,
    },
]
FAILED: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [{"check": "pytest", "file": "src/a.py", "detail": "src/a.py:12: create_notice is not one of five"}],
}
BLOCKED: Dict[str, JsonValue] = {
    **DONE,
    "status": "blocked",
    "blocked_by": [{"file": CHECK, "problem": "It rejects create_notice of src/a.py, which K03's interface pins."}],
}


def run_with(tmp_path: Path, fixer: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
    commands = gate_commands(**{"plan.py outline": step([json.dumps(PLAN)])})
    answers = {"implementer": [DONE, DONE, fixer, DONE], "verifier": [FAILED, {"passed": True, "failures": []}]}
    return simulate(tmp_path, RUN, commands, answers)


class TestFixerInterfaces:
    def test_a_fixer_is_given_the_interfaces_of_its_tasks(self, tmp_path: Path) -> None:
        ran = run_with(tmp_path, DONE)
        fixer = [c for c in calls_of(ran, "implementer") if "(fix)" in str(c["label"])]
        assert [c["label"] for c in fixer] == ["FIX-K02+K03 implementer (fix)"]
        prompt = str(fixer[0]["prompt"])
        assert f"K03: {INTERFACE}" in prompt
        assert "never bring back what the plan removed" in prompt

    def test_a_check_that_contradicts_an_interface_stops_for_a_plan_change(self, tmp_path: Path) -> None:
        ran = run_with(tmp_path, BLOCKED)
        labels = [str(c["label"]) for c in calls_of(ran, "implementer")]
        assert labels == ["K02 implementer", "K03 implementer", "FIX-K02+K03 implementer (fix)"]
        assert not [c for c in calls_of(ran, "implementer") if "This file is yours" in str(c["prompt"])]
        stopped = str(ran["result"]["stopped"])
        assert "blocked by file(s) no task of the approved plan owns" in stopped
        assert CHECK in stopped
