from __future__ import annotations

# Standard library imports
import json
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.spec_checks.new_statements.helpers import (
    HEADER,
    PAGE,
    commit_head,
    git,
    make_repo,
    report_of,
    run_script,
)

THRESHOLD = "A refund is refused after 48 hours."


class TestUnsourcedValues:
    def test_a_new_threshold_with_no_source_and_no_marker_is_listed(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\n" + THRESHOLD + "\n")
        (entry,) = report["unsourced"]
        assert entry == {"page": PAGE, "line": 5, "statement": THRESHOLD}
        assert report["statements"][0]["value"] is True

    def test_the_same_line_with_the_proposed_marker_passes_on_the_next_commit(self, tmp_path: Path) -> None:
        repo = make_repo(tmp_path)
        commit_head(repo, {PAGE: HEADER + "\n" + THRESHOLD + "\n"})
        first, out = run_script(repo)
        assert first.returncode == 0, first.stderr
        assert len(json.loads(out.read_text(encoding="utf-8"))["unsourced"]) == 1
        (repo / PAGE).write_text(HEADER + "\nA refund is refused after 48 hours (Proposed).\n", encoding="utf-8")
        report = json.loads(self.rerun(repo).read_text(encoding="utf-8"))
        assert report["unsourced"] == []
        assert report["statements"][0]["proposed"] is True

    def test_the_proposed_variant_with_a_reason_passes(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nA refund is refused after 48 hours (Proposed, to confirm).\n")
        assert report["unsourced"] == []

    @pytest.mark.parametrize(
        "text",
        [
            "A refund is refused after 48 hours, as D454 decides.",
            "A refund is refused after 48 hours, see [the other page](other-page.md).",
            "A refund is refused after 48 hours, see [the decision](../../06-decisions/f25/d454-a-decision.md).",
        ],
    )
    def test_a_value_citing_a_resolving_id_or_an_existing_page_passes(self, tmp_path: Path, text: str) -> None:
        report = report_of(tmp_path, HEADER + "\n" + text + "\n")
        assert report["unsourced"] == []

    def test_a_value_whose_source_is_on_the_wrapped_line_above_passes(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nThe rule is set by D454,\nso a refund is refused after 48 hours.\n")
        assert report["unsourced"] == []

    def test_a_value_citing_an_unknown_id_is_listed(self, tmp_path: Path) -> None:
        report = report_of(tmp_path, HEADER + "\nA refund is refused after 48 hours, as D999 decides.\n")
        assert [entry["line"] for entry in report["unsourced"]] == [5]

    @pytest.mark.parametrize(
        "text",
        [
            "The refund follows D454.",
            "See [the other page](other-page.md).",
            "Nothing here has a source but no number either.",
            "The `v1` code span holds a digit only.",
        ],
    )
    def test_a_line_with_no_value_is_never_unsourced(self, tmp_path: Path, text: str) -> None:
        report = report_of(tmp_path, HEADER + "\n" + text + "\n")
        assert report["unsourced"] == []
        assert report["statements"][0]["value"] is False

    def test_a_table_row_with_a_value_and_no_source_is_listed(self, tmp_path: Path) -> None:
        table = "| Rule | Delay |\n| --- | --- |\n| Refund | 48 hours |\n"
        report = report_of(tmp_path, HEADER + "\n" + table)
        assert [entry["statement"] for entry in report["unsourced"]] == ["| Refund | 48 hours |"]

    def rerun(self, repo: Path) -> Path:
        git(repo, "commit", "-am", "Mark it")
        result, out = run_script(repo)
        assert result.returncode == 0, result.stderr
        return out
