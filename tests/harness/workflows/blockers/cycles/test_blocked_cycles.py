from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, gate_commands, simulate

PROBLEM = "It needs the other task's change first."


def blocked(*files: str) -> Dict[str, JsonValue]:
    """Return the result of a worker blocked by files of other tasks.

    Args:
        *files (str): The blocking files.

    Returns:
        Dict[str, JsonValue]: The result.
    """
    return {**DONE, "status": "blocked", "blocked_by": [{"file": f, "problem": PROBLEM} for f in files]}


def labels(ran: Dict[str, JsonValue]) -> List[str]:
    """Return the label of every agent but the runners, in the order they were called.

    Args:
        ran (Dict[str, JsonValue]): What the simulated run did.

    Returns:
        List[str]: The labels.
    """
    calls = ran["calls"]
    assert isinstance(calls, list)
    return [str(c["label"]) for c in calls if isinstance(c, dict) and c.get("agentType") != "runner"]


class TestBlockedCycles:
    """The tests of fixers that block each other, merged into one fixer that owns all their files (L-88, TKT-19).

    Notes:
        - On T1.53 (2026-12-10) K42 was blocked by the test seeds of K12 and K13, whose fixers were blocked by K42's
          ``api/app.py``, which only K42's blocked hand-off repaired. Each round sent each file to its owner, each owner
          was blocked by the other's file, and four runs over five hours stopped "not done after one retry".
    """

    def test_two_tasks_that_block_each_other_are_fixed_by_one_merged_fixer(self, tmp_path: Path) -> None:
        """Check that K02 blocked by K01's test, and K01's fixer blocked by K02's code, get one fixer FIX-K01+K02.

        Args:
            tmp_path (Path): A folder of the test.
        """
        answers = {
            "test-writer": [DONE, blocked("src/a.py"), DONE],
            "implementer": [blocked("tests/a.py"), blocked("tests/a.py"), DONE],
        }
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        ordered = labels(ran)
        assert "FIX-K01+K02 test-writer (fix)" in ordered
        assert ordered.count("K01 test-writer (fix)") == 1
        assert ordered.index("FIX-K01+K02 test-writer (fix)") < len(ordered) - 1 - ordered[::-1].index(
            "K02 implementer"
        )
        assert any("K01, K02 block each other" in line for line in ran["logs"])
        assert "stopped" not in ran["result"]

    def test_the_merged_fixer_is_given_every_problem_of_the_cycle(self, tmp_path: Path) -> None:
        """Check that the merged fixer's prompt names both blocking files and says it owns them now.

        Args:
            tmp_path (Path): A folder of the test.
        """
        answers = {
            "test-writer": [DONE, blocked("src/a.py"), DONE],
            "implementer": [blocked("tests/a.py"), blocked("tests/a.py"), DONE],
        }
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        calls = ran["calls"]
        assert isinstance(calls, list)
        merged = [c for c in calls if isinstance(c, dict) and c.get("label") == "FIX-K01+K02 test-writer (fix)"]
        prompt = str(merged[0]["prompt"])
        assert "tests/a.py" in prompt
        assert "src/a.py" in prompt
        assert "never name one of these files in blocked_by (L-88)" in prompt

    def test_a_blocker_whose_owner_is_not_blocked_back_is_no_cycle(self, tmp_path: Path) -> None:
        """Check that an owner fixer that finishes leaves the round as before: no merged fixer.

        Args:
            tmp_path (Path): A folder of the test.
        """
        answers = {"test-writer": [DONE, DONE], "implementer": [blocked("tests/a.py"), DONE]}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        assert not [label for label in labels(ran) if label.startswith("FIX-")]
        assert not any("block each other" in line for line in ran["logs"])
