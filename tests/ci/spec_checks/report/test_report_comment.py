from __future__ import annotations

# Standard library imports
from pathlib import Path

# First-party imports
from tests.ci.spec_checks.report.helpers import (
    COMMENT_MARKER,
    DECIDED_PAGE,
    HOURS,
    SEATS,
    broken_link_check,
    contradiction,
    findings,
    run_report,
    statement,
    tool_check,
    unsourced,
)


class TestReportComment:
    def test_the_first_line_is_the_marker(self, tmp_path: Path) -> None:
        _, _, comment = run_report(tmp_path)
        assert comment.splitlines()[0] == COMMENT_MARKER

    def test_a_passed_report_says_the_maintainers_are_asked_to_review(self, tmp_path: Path) -> None:
        _, _, comment = run_report(tmp_path, tools=[tool_check("links"), tool_check("ids")])
        assert "passed" in comment
        assert "maintainers" in comment
        assert "review" in comment
        assert "links" in comment
        assert "ids" in comment

    def test_a_contradiction_is_listed_with_its_decision_and_a_link_to_its_page(self, tmp_path: Path) -> None:
        _, _, comment = run_report(
            tmp_path, statements=[statement()], ai_findings=findings(contradictions=[contradiction("D443")])
        )
        assert "back to the agent" in comment
        assert SEATS in comment
        assert "D443" in comment
        assert DECIDED_PAGE in comment

    def test_a_back_to_the_agent_report_addresses_the_agent_with_the_list(self, tmp_path: Path) -> None:
        _, _, comment = run_report(
            tmp_path,
            tools=[broken_link_check()],
            statements=[statement(text=HOURS)],
            unsourced_by_tools=[unsourced(text=HOURS)],
        )
        assert "agent" in comment
        assert HOURS in comment
        assert "The link ../missing.md is broken." in comment
        assert "maintainers are asked" not in comment
