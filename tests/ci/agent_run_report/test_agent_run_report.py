from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import List, Optional

# Third-party imports
import pytest

# First-party imports
from tests.ci.agent_run_report.helpers import (
    RUNNER_ENVIRONMENT,
    RUNNER_NAME,
    SECRET_SENTENCE,
    assistant_message,
    result_message,
    run_report,
    run_script,
    run_verdict,
    write_execution,
)


class TestAgentRunReport:
    @pytest.mark.parametrize(
        ("subtype", "stop_reason"),
        [
            ("success", "completed"),
            ("error_max_turns", "turn_limit"),
            ("error_max_budget_usd", "budget"),
            ("error_during_execution", "error"),
            ("something_new", "error"),
        ],
    )
    def test_the_result_subtype_gives_the_stop_reason(self, tmp_path: Path, subtype: str, stop_reason: str) -> None:
        execution = write_execution(tmp_path, [assistant_message(), result_message(subtype, 12, 0.42)])
        result, values, _ = run_report(tmp_path, "success", execution)
        assert result.returncode == 0, result.stderr
        assert values["stop_reason"] == stop_reason
        assert values["turns"] == "12"
        assert float(values["cost_usd"]) == pytest.approx(0.42)

    @pytest.mark.parametrize(
        ("outcome", "stop_reason"),
        [("cancelled", "timeout"), ("failure", "error")],
    )
    @pytest.mark.parametrize("missing", [True, False])
    def test_an_outcome_with_no_result_gives_its_stop_reason(
        self, tmp_path: Path, outcome: str, stop_reason: str, missing: bool
    ) -> None:
        execution: Optional[Path] = None
        if not missing:
            execution = tmp_path / "execution.json"
            execution.write_text("", encoding="utf-8")
        result, values, _ = run_report(tmp_path, outcome, execution)
        assert result.returncode == 0, result.stderr
        assert values["stop_reason"] == stop_reason

    def test_the_last_result_message_is_the_one_read(self, tmp_path: Path) -> None:
        messages = [result_message("error_max_turns", 5, 0.1), assistant_message(), result_message("success", 9, 0.3)]
        result, values, _ = run_report(tmp_path, "success", write_execution(tmp_path, messages))
        assert result.returncode == 0, result.stderr
        assert values["stop_reason"] == "completed"
        assert values["turns"] == "9"

    def test_the_summary_line_names_the_stop_reason_turns_cost_and_runner(self, tmp_path: Path) -> None:
        execution = write_execution(tmp_path, [result_message("success", 12, 0.42)])
        result, _, summary = run_report(tmp_path, "success", execution)
        assert result.returncode == 0, result.stderr
        assert len(summary.strip().splitlines()) == 1
        for expected in ("completed", "12", "0.42", RUNNER_NAME, RUNNER_ENVIRONMENT):
            assert expected in summary

    def test_the_effort_of_the_run_is_recorded_in_the_output_and_the_summary(self, tmp_path: Path) -> None:
        execution = write_execution(tmp_path, [result_message("success", 12, 0.42)])
        result, values, summary = run_script(
            tmp_path, "run", "--outcome", "success", "--execution-file", str(execution), "--effort", "high"
        )
        assert result.returncode == 0, result.stderr
        assert values["effort"] == "high"
        assert "effort high" in summary

    def test_a_run_without_an_effort_says_so(self, tmp_path: Path) -> None:
        result, values, summary = run_report(
            tmp_path, "success", write_execution(tmp_path, [result_message("success")])
        )
        assert result.returncode == 0, result.stderr
        assert values["effort"] == ""
        assert "effort not set" in summary

    def test_a_malformed_execution_file_gives_an_error_not_a_crash(self, tmp_path: Path) -> None:
        execution = tmp_path / "execution.json"
        execution.write_text("{not json at all", encoding="utf-8")
        result, values, _ = run_report(tmp_path, "failure", execution)
        assert result.returncode == 0, result.stderr
        assert "Traceback" not in result.stderr
        assert values["stop_reason"] == "error"

    def test_the_text_of_the_messages_never_leaves_the_execution_file(self, tmp_path: Path) -> None:
        execution = write_execution(tmp_path, [assistant_message(), result_message("success")])
        result, values, summary = run_report(tmp_path, "success", execution)
        assert result.returncode == 0, result.stderr
        assert SECRET_SENTENCE not in result.stdout
        assert SECRET_SENTENCE not in result.stderr
        assert SECRET_SENTENCE not in summary
        assert SECRET_SENTENCE not in "".join(f"{key}={value}" for key, value in values.items())

    def test_a_completed_run_passes_the_verdict(self, tmp_path: Path) -> None:
        result, _, summary = run_verdict(tmp_path, "success", "completed")
        assert result.returncode == 0, result.stderr
        assert "::error::" not in result.stdout
        assert summary.strip() != ""

    @pytest.mark.parametrize(
        ("run_result", "stop_reason", "words"),
        [
            ("failure", "turn_limit", ["turn limit of 30 turns"]),
            ("failure", "budget", ["budget"]),
            ("failure", "error", ["failed"]),
            ("cancelled", "", ["before it finished", "30-minute timeout", "cancelled"]),
            ("failure", "", ["before it finished", "30-minute timeout", "cancelled"]),
            ("cancelled", "timeout", ["before it finished", "30-minute timeout", "cancelled"]),
            ("failure", "timeout", ["before it finished", "30-minute timeout", "cancelled"]),
        ],
    )
    def test_a_run_that_did_not_complete_fails_the_verdict_with_its_reason(
        self, tmp_path: Path, run_result: str, stop_reason: str, words: List[str]
    ) -> None:
        result, _, summary = run_verdict(tmp_path, run_result, stop_reason, 30)
        assert result.returncode == 1
        assert "::error::" in result.stdout
        for word in words:
            assert word in result.stdout
            assert word in summary
