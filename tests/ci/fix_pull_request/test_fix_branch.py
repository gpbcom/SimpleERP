from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.fix_pull_request.helpers import BASE_SHA, REPO, a_scenario, gh_args, run_branch


class TestFixBranch:
    @pytest.mark.parametrize(
        ("title", "slug"),
        [
            ("Invoice total is wrong", "invoice-total-is-wrong"),
            ("  Crash!!  on   save  ", "crash-on-save"),
            ("---Leading and trailing---", "leading-and-trailing"),
            ("Total: 10% off (VAT)", "total-10-off-vat"),
            ("!!!", "fix"),
            ("", "fix"),
            ("a" * 60, "a" * 40),
            ("word " * 10, "word-word-word-word-word-word-word-word"),
        ],
    )
    def test_the_branch_name_carries_the_slug_of_the_title(self, tmp_path: Path, title: str, slug: str) -> None:
        result, _, output = run_branch(tmp_path, a_scenario(title=title))
        assert result.returncode == 0, result.stderr
        assert f"branch: bugfix/GH-314-{slug}" in result.stdout
        assert f"branch=bugfix/GH-314-{slug}" in output

    def test_an_existing_branch_is_reused_and_nothing_is_created(self, tmp_path: Path) -> None:
        name = "bugfix/GH-314-invoice-total-is-wrong"
        scenario = a_scenario(refs={"develop": BASE_SHA, name: "e" * 40})
        result, calls, output = run_branch(tmp_path, scenario)
        assert result.returncode == 0, result.stderr
        assert [args for args in gh_args(calls) if args[:3] == ["api", "-X", "POST"]] == []
        assert f"branch: {name}" in result.stdout
        assert f"branch={name}" in output

    def test_a_new_branch_is_created_from_the_sha_of_the_base(self, tmp_path: Path) -> None:
        result, calls, _ = run_branch(tmp_path, a_scenario())
        assert result.returncode == 0, result.stderr
        creations = [args for args in gh_args(calls) if args[:3] == ["api", "-X", "POST"]]
        assert len(creations) == 1
        assert f"repos/{REPO}/git/refs" in creations[0]
        assert "ref=refs/heads/bugfix/GH-314-invoice-total-is-wrong" in creations[0]
        assert f"sha={BASE_SHA}" in creations[0]

    def test_the_title_is_read_with_gh_issue_view(self, tmp_path: Path) -> None:
        _, calls, _ = run_branch(tmp_path, a_scenario())
        views = [args for args in gh_args(calls) if args[:2] == ["issue", "view"]]
        assert len(views) == 1
        assert "314" in views[0]
        assert views[0][views[0].index("-R") + 1] == REPO
        assert views[0][views[0].index("--json") + 1] == "title"
