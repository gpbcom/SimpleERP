"""A fixer blocked only by its own files keeps its work and is sent those files back in the same round (TKT-19, L-66).

On T1.46 (2026-12-04) a fixer changed 21 files, then named a file its own task owns as its blocker. A blocked hand-off
was never integrated and nobody was sent the file, so the next verifier ran on the same tree and failed the same way.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, calls_of, gate_commands, simulate

FAILED: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [{"check": "pytest", "file": "src/a.py", "detail": "test_a fails"}],
}
PASSED: Dict[str, JsonValue] = {"passed": True, "failures": []}
OWN: Dict[str, JsonValue] = {
    **DONE,
    "status": "blocked",
    "blocked_by": [{"file": "src/a.py", "problem": "No newline at end of file."}],
}


def labels(ran: Dict[str, JsonValue]) -> List[str]:
    calls = ran["calls"]
    assert isinstance(calls, list)
    return [str(c["label"]) for c in calls if isinstance(c, dict)]


class TestOwnFileBlockers:
    def test_the_work_is_integrated_and_the_own_file_sent_back_before_the_next_verifier(self, tmp_path: Path) -> None:
        answers = {"implementer": [DONE, OWN, DONE], "verifier": [FAILED, PASSED]}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        ordered = labels(ran)
        fix = ordered.index("K02 implementer (fix)")
        integrated = ordered.index("integrate Verify", fix)
        back = ordered.index("K02 implementer (fix)", fix + 1)
        assert fix < integrated < back < ordered.index("verifier round 2")
        assert "This file is yours" in str(calls_of(ran, "implementer")[2]["prompt"])
        assert [c["label"] for c in calls_of(ran, "test-writer")] == ["K01 test-writer"]
        assert [line for line in ran["logs"] if "blocked only by its own files" in line and "(L-66)" in line]
        assert "stopped" not in ran["result"]
