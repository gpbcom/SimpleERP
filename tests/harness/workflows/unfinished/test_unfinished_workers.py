"""A worker or a fixer that ends without its result is a task not finished, never a failed run (TKT-11, L-62).

On T1.46 (2026-12-04) a fixer that owned the files of ten tasks worked for hours, then ended without calling
StructuredOutput, out of context. The Workflow runtime threw, and the whole run failed with it, four times. The run
now takes such a task as not finished: it retries it once, continuing from its last hand-off, and stops with
``stopped`` and ``next`` when the retry ends the same way.
"""

from __future__ import annotations

from pathlib import Path
from typing import Dict, List

from pydantic import JsonValue

from tests.harness.workflows.helpers import DONE, RUN, calls_of, gate_commands, simulate

FIXER = "FIX-K01+K02"
THROW: Dict[str, JsonValue] = {
    "__throw__": "agent({schema}): subagent completed without calling StructuredOutput (after in-conversation nudge)"
}
FAILED: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [{"check": "pytest", "file": "src/a.py tests/a.py", "detail": "test_a fails"}],
}
REVERSED: Dict[str, JsonValue] = {
    "passed": False,
    "failures": [{"check": "pytest", "file": "tests/a.py src/a.py", "detail": "test_a fails"}],
}
PASSED: Dict[str, JsonValue] = {"passed": True, "failures": []}


def result_of(ran: Dict[str, JsonValue]) -> Dict[str, JsonValue]:
    result = ran["result"]
    assert isinstance(result, dict)
    return result


def logs_of(ran: Dict[str, JsonValue]) -> List[str]:
    logs = ran["logs"]
    assert isinstance(logs, list)
    return [str(line) for line in logs]


def labels(ran: Dict[str, JsonValue]) -> List[str]:
    calls = ran["calls"]
    assert isinstance(calls, list)
    return [str(c["label"]) for c in calls if isinstance(c, dict) and c.get("agentType") != "runner"]


class TestUnfinishedWorkers:
    def test_every_worker_continues_its_task_and_hands_off_after_each_batch(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, RUN, gate_commands(), {})
        prompt = str(calls_of(ran, "implementer")[0]["prompt"])
        assert 'ticket_tree.py start --ticket T9.99 --task "K02"' in prompt
        assert 'If start prints "continued"' in prompt
        assert "after each coherent batch of changes, not only at the end" in prompt

    def test_a_wave_worker_that_ends_without_its_result_is_retried_and_the_run_goes_on(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, RUN, gate_commands(), {"implementer": [THROW, DONE]})
        prompts = [str(c["prompt"]) for c in calls_of(ran, "implementer")]
        assert len(prompts) == 2
        assert "A first attempt did not finish: ended without its result." in prompts[1]
        assert "carried into your worktree by start" in prompts[1]
        assert [line for line in logs_of(ran) if "K02 implementer: ended without its result" in line]
        assert [c["label"] for c in calls_of(ran, "verifier")] == ["verifier round 1"]
        assert "stopped" not in result_of(ran)

    def test_a_wave_worker_that_ends_without_its_result_twice_stops_the_run(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, RUN, gate_commands(), {"implementer": [THROW]})
        assert len(calls_of(ran, "implementer")) == 2
        assert calls_of(ran, "verifier") == []
        stopped = str(result_of(ran)["stopped"])
        assert stopped.startswith("Wave 2: K02 ended without its result on its retry too")
        next_step = str(result_of(ran)["next"])
        assert "kept in its last hand-off" in next_step
        assert "/ticket-run T9.99 again" in next_step

    def test_a_fixer_that_ends_without_its_result_is_retried_in_the_same_round(self, tmp_path: Path) -> None:
        answers: Dict[str, JsonValue] = {"test-writer": [DONE, THROW, DONE], "verifier": [FAILED, PASSED]}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        ordered = labels(ran)
        fixer = f"{FIXER} test-writer (fix)"
        first = ordered.index(fixer)
        retry = ordered.index(fixer, first + 1)
        assert first < retry < ordered.index("verifier round 2")
        retry_prompt = str(calls_of(ran, "test-writer")[2]["prompt"])
        assert "An earlier attempt of this fix ended without its result" in retry_prompt
        assert "stopped" not in result_of(ran)

    def test_a_fixer_that_ends_without_its_result_twice_stops_before_the_next_verifier(self, tmp_path: Path) -> None:
        answers: Dict[str, JsonValue] = {"test-writer": [DONE, THROW, THROW], "verifier": FAILED}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        assert labels(ran).count(f"{FIXER} test-writer (fix)") == 2
        assert [c["label"] for c in calls_of(ran, "verifier")] == ["verifier round 1"]
        assert calls_of(ran, "reviewer") == []
        assert result_of(ran)["done"] is False
        stopped = str(result_of(ran)["stopped"])
        assert stopped.startswith(f"Verify: {FIXER} ended without its result on its retry too")
        assert "/ticket-run T9.99 again" in str(result_of(ran)["next"])

    def test_a_retried_fixer_is_told_its_attempt_may_have_hit_its_turn_limit(self, tmp_path: Path) -> None:
        answers: Dict[str, JsonValue] = {"test-writer": [DONE, THROW, DONE], "verifier": [FAILED, PASSED]}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        retry_prompt = str(calls_of(ran, "test-writer")[2]["prompt"])
        assert "ended without its result (out of context or at its turn limit)" in retry_prompt
        assert "most often out of context" not in retry_prompt

    def test_a_stop_after_a_second_end_names_the_turn_limit_and_the_transcript(self, tmp_path: Path) -> None:
        answers: Dict[str, JsonValue] = {"test-writer": [DONE, THROW, THROW], "verifier": FAILED}
        ran = simulate(tmp_path, RUN, gate_commands(), answers)
        stopped = str(result_of(ran)["stopped"])
        assert "(out of context or at its maxTurns limit; its transcript says which)" in stopped
        assert "most often out of context" not in stopped

    def test_the_same_owners_named_in_another_order_make_the_same_fix_task(self, tmp_path: Path) -> None:
        fixers = []
        for name, failed in (("first", FAILED), ("second", REVERSED)):
            folder = tmp_path / name
            folder.mkdir()
            ran = simulate(folder, RUN, gate_commands(), {"verifier": [failed, PASSED]})
            fixers.append([label for label in labels(ran) if label.endswith("(fix)")])
        assert fixers[0] == fixers[1] == [f"{FIXER} test-writer (fix)"]
