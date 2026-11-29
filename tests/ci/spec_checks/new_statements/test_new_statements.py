from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import List

# Third-party imports
import pytest

# First-party imports
from tests.ci.spec_checks.new_statements.helpers import (
    HEADER,
    PAGE,
    commit_head,
    make_repo,
    report_of,
    run_raw,
    run_script,
    texts,
)


class TestNewStatements:
    def test_an_added_line_is_a_statement_with_the_line_of_the_head_page(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nThe invoice is sent.\n")
        (statement,) = report["statements"]
        assert statement["page"] == PAGE
        assert statement["line"] == 5
        assert statement["text"] == "The invoice is sent."

    def test_an_unchanged_line_is_never_a_statement(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nThe invoice is sent.\n")
        assert "An intro line." not in texts(report)

    @pytest.mark.parametrize(
        "line",
        [
            "## A heading",
            "🏠 [Home](../../index.md) > Page",
            "⬅️ [Previous](other-page.md)",
            "⬆️ [Up](other-page.md)",
            "➡️ [Next](other-page.md)",
            "---",
            "**Status:** Draft",
        ],
    )
    def test_headings_navigation_and_status_are_never_statements(self, tmp_path: Path, line: str) -> None:
        report = report_of(tmp_path, HEADER + "\n" + line + "\n")
        assert report["statements"] == []

    def test_lines_inside_a_fence_are_never_statements(self, tmp_path: Path) -> None:
        fence = "```mermaid\ngraph TD\n  A --> B\n```\n"
        report = report_of(tmp_path, HEADER + "\n" + fence)
        assert report["statements"] == []

    def test_a_table_row_is_a_statement_of_its_own_without_header_and_separator(self, tmp_path: Path) -> None:
        table = "| Name | Value |\n| --- | --- |\n| Alpha | one |\n| Beta | two |\n"
        report = report_of(tmp_path, HEADER + "\n" + table)
        assert texts(report) == ["| Alpha | one |", "| Beta | two |"]

    def test_a_decision_cited_in_a_paragraph_is_a_source_of_each_line(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nFirst line, see D454.\nSecond line.\n")
        assert [s["sources"] for s in report["statements"]] == [["D454"], ["D454"]]

    def test_a_relative_link_to_an_existing_page_is_a_source(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nSee [the other page](other-page.md).\n")
        (statement,) = report["statements"]
        assert statement["sources"] == ["other-page.md"]

    def test_a_link_to_a_missing_file_and_an_unknown_id_are_no_source(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nSee [gone](missing.md) and D999.\n")
        (statement,) = report["statements"]
        assert statement["sources"] == []

    def test_a_table_row_takes_its_sources_from_the_row_alone(self, tmp_path: Path) -> None:
        table = "| A | B |\n| --- | --- |\n| Alpha | D454 |\n| Beta | none |\n"
        report = report_of(tmp_path, HEADER + "\n" + table)
        assert [s["sources"] for s in report["statements"]] == [["D454"], []]

    @pytest.mark.parametrize("marker", ["(Proposed)", "(Proposed, pending the owner)"])
    def test_the_proposed_marker_and_its_variant_are_found_in_the_paragraph(self, tmp_path: Path, marker: str) -> None:
        report = report_of(tmp_path, HEADER + f"\nFirst line {marker}.\nSecond line.\n")
        assert [s["proposed"] for s in report["statements"]] == [True, True]

    def test_a_statement_without_the_marker_is_not_proposed(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nThe invoice is sent.\n")
        assert report["statements"][0]["proposed"] is False

    @pytest.mark.parametrize(
        "path",
        [
            "docs/specs/04-ux/mockups/screen.md",
            "docs/specs/_templates/page.md",
            "README.md",
            "docs/specs/data.txt",
        ],
    )
    def test_excluded_folders_and_other_files_hold_no_statement(self, tmp_path: Path, path: str) -> None:
        repo = make_repo(tmp_path)
        commit_head(repo, {path: "A rule of 48 hours.\n"})
        result, out = run_script(repo)
        assert result.returncode == 0, result.stderr
        assert json.loads(out.read_text(encoding="utf-8")) == {"statements": [], "unsourced": []}

    @pytest.mark.parametrize("args", [[], ["--base", "base"]])
    def test_a_usage_error_exits_with_2(self, args: List[str]) -> None:
        assert run_raw(*args).returncode == 2

    def test_an_unknown_ref_is_a_git_failure_that_exits_with_2(self, tmp_path: Path) -> None:
        repo = make_repo(tmp_path)
        commit_head(repo, {PAGE: HEADER + "\nA line.\n"})
        result, out = run_script(repo, base="no-such-ref")
        assert result.returncode == 2
        assert result.stderr.strip()
        assert not out.exists()
