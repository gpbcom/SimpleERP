from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.spec_checks.report.helpers import (
    DECIDED_PAGE,
    HOURS,
    OTHER_PAGE,
    SEATS,
    contradiction,
    findings,
    run_report,
    statement,
    unsourced,
)


class TestAiFindings:
    def test_a_contradiction_of_a_decided_decision_is_listed_with_it(self, tmp_path: Path) -> None:
        result, report, _ = run_report(
            tmp_path, statements=[statement()], ai_findings=findings(contradictions=[contradiction("D443")])
        )
        assert result.returncode == 1
        [entry] = report["contradictions"]
        assert entry["decision"] == "D443"
        assert entry["statement"] == SEATS
        assert entry["reason"] == "D443 sells no seats."
        assert entry["decision_page"].endswith(DECIDED_PAGE)
        assert report["ai_checker"]["ignored"] == []

    @pytest.mark.parametrize("decision", ["D999", "D900", "not a decision"])
    def test_a_contradiction_of_an_unknown_or_undecided_decision_is_ignored(
        self, tmp_path: Path, decision: str
    ) -> None:
        item = contradiction(decision)
        result, report, _ = run_report(tmp_path, statements=[statement()], ai_findings=findings(contradictions=[item]))
        assert result.returncode == 0
        assert report["contradictions"] == []
        [ignored] = report["ai_checker"]["ignored"]
        assert ignored["finding"] == item
        assert ignored["why"]

    def test_a_contradiction_of_a_statement_that_is_not_new_is_ignored(self, tmp_path: Path) -> None:
        item = contradiction(page=OTHER_PAGE, line=3)
        result, report, _ = run_report(tmp_path, statements=[statement()], ai_findings=findings(contradictions=[item]))
        assert result.returncode == 0
        assert report["contradictions"] == []
        assert [entry["finding"] for entry in report["ai_checker"]["ignored"]] == [item]

    def test_an_unsourced_item_of_the_ai_checker_is_kept_for_a_new_statement(self, tmp_path: Path) -> None:
        item = unsourced(text=HOURS)
        result, report, _ = run_report(
            tmp_path, statements=[statement(text=HOURS)], ai_findings=findings(unsourced_items=[item])
        )
        assert result.returncode == 1
        assert report["unsourced"] == [{**item, "found_by": "ai checker"}]

    def test_an_unsourced_item_of_a_statement_that_is_not_new_is_ignored(self, tmp_path: Path) -> None:
        item = unsourced(page=OTHER_PAGE, line=3, text=HOURS)
        result, report, _ = run_report(
            tmp_path, statements=[statement(text=HOURS)], ai_findings=findings(unsourced_items=[item])
        )
        assert result.returncode == 0
        assert report["unsourced"] == []
        assert [entry["finding"] for entry in report["ai_checker"]["ignored"]] == [item]

    def test_an_item_found_by_both_is_listed_once(self, tmp_path: Path) -> None:
        item = unsourced(text=HOURS)
        _, report, _ = run_report(
            tmp_path,
            statements=[statement(text=HOURS)],
            unsourced_by_tools=[item],
            ai_findings=findings(unsourced_items=[item]),
        )
        assert report["unsourced"] == [{**item, "found_by": "tools"}]
