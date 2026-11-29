from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.spec_checks.report.helpers import (
    HOURS,
    PULL_REQUEST,
    broken_link_check,
    contradiction,
    findings,
    run_arguments,
    run_report,
    statement,
    tool_check,
    unsourced,
)


class TestReportResult:
    def test_a_clean_run_passes_with_exit_zero(self, tmp_path: Path) -> None:
        result, report, _ = run_report(tmp_path, statements=[statement(text="A plain sourced sentence.")])
        assert result.returncode == 0
        assert report["result"] == "passed"
        assert report["pull_request"] == PULL_REQUEST
        assert report["unsourced"] == []
        assert report["contradictions"] == []
        assert report["ai_checker"]["ran"] is True

    def test_an_unsourced_number_fails_with_exit_one(self, tmp_path: Path) -> None:
        item = unsourced(text=HOURS)
        result, report, _ = run_report(tmp_path, statements=[statement(text=HOURS)], unsourced_by_tools=[item])
        assert result.returncode == 1
        assert report["result"] == "back to the agent"
        assert report["unsourced"] == [{**item, "found_by": "tools"}]

    def test_the_same_item_marked_proposed_is_ignored_and_passes(self, tmp_path: Path) -> None:
        item = unsourced(text=HOURS)
        result, report, _ = run_report(
            tmp_path, statements=[statement(text=HOURS, proposed=True)], ai_findings=findings(unsourced_items=[item])
        )
        assert result.returncode == 0
        assert report["result"] == "passed"
        assert report["unsourced"] == []
        assert [entry["finding"] for entry in report["ai_checker"]["ignored"]] == [item]

    def test_a_failed_tool_check_fails(self, tmp_path: Path) -> None:
        result, report, _ = run_report(tmp_path, tools=[broken_link_check(), tool_check("ids")])
        assert result.returncode == 1
        assert report["result"] == "back to the agent"
        assert [check["name"] for check in report["tool_checks"]] == ["links", "ids"]

    def test_a_contradiction_fails_with_exit_one(self, tmp_path: Path) -> None:
        result, report, _ = run_report(
            tmp_path, statements=[statement()], ai_findings=findings(contradictions=[contradiction()])
        )
        assert result.returncode == 1
        assert report["result"] == "back to the agent"

    @pytest.mark.parametrize("findings_file", ["missing", "unreadable"])
    def test_without_usable_findings_the_result_is_never_passed(self, tmp_path: Path, findings_file: str) -> None:
        result, report, _ = run_report(tmp_path, findings_file=findings_file)
        assert result.returncode == 1
        assert report["ai_checker"]["ran"] is False
        assert report["result"] == "back to the agent"

    @pytest.mark.parametrize("broken", ["tools", "statements", "root"])
    def test_an_unreadable_input_is_a_usage_error(self, tmp_path: Path, broken: str) -> None:
        run_report(tmp_path)
        root = tmp_path / "nowhere" if broken == "root" else tmp_path
        tools = tmp_path / ("nowhere.json" if broken == "tools" else "tools.json")
        statements = tmp_path / ("nowhere.json" if broken == "statements" else "statements.json")
        arguments = [
            "--root", str(root),
            "--pull-request", PULL_REQUEST,
            "--tools", str(tools),
            "--statements", str(statements),
            "--out", str(tmp_path / "second.json"),
            "--comment", str(tmp_path / "second.md"),
        ]  # fmt: skip
        result, _, _ = run_arguments(arguments, tmp_path / "second.json", tmp_path / "second.md")
        assert result.returncode == 2

    def test_a_missing_required_option_is_a_usage_error(self, tmp_path: Path) -> None:
        result, _, _ = run_arguments(["--root", str(tmp_path)], tmp_path / "r.json", tmp_path / "c.md")
        assert result.returncode == 2
