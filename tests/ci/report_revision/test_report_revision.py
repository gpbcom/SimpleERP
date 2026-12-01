from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.report_revision.helpers import (
    HEAD_BEFORE,
    MAINTAINER,
    NUMBER,
    REPO,
    RUN_URL,
    run_report_revision,
)


class TestReportRevision:
    def test_a_revision_that_pushed_commits_is_announced_on_the_pull_request_once(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success")
        assert after.result.returncode == 0, after.result.stderr
        assert after.comment_paths() == [f"repos/{REPO}/issues/{NUMBER}/comments"]
        body = after.comments()[0].lower()
        assert "revised" in body
        assert "checks" in body
        assert "new commits" in body
        assert f"@{MAINTAINER}" in body
        assert "review" in body

    def test_a_revision_that_pushed_commits_requests_the_maintainers_review(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success")
        assert after.review_paths() == [f"repos/{REPO}/pulls/{NUMBER}/requested_reviewers"]
        assert after.reviewers() == [MAINTAINER]

    def test_a_revision_that_pushed_commits_reads_the_head_of_the_pull_request(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success")
        assert f"repos/{REPO}/pulls/{NUMBER}" in [call[1] for call in after.calls if len(call) > 1]

    def test_a_revision_never_merges_approves_labels_or_puts(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success")
        assert after.comments()
        assert not after.others()
        for call in after.calls:
            path = call[1].lower() if len(call) > 1 else ""
            assert "PUT" not in call
            assert "merge" not in path
            assert "labels" not in path
            assert not path.endswith("/reviews")

    def test_a_head_that_did_not_move_is_treated_as_stuck(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success", head=HEAD_BEFORE)
        assert after.result.returncode == 0, after.result.stderr
        assert len(after.comments()) == 1
        body = after.comments()[0]
        assert f"@{MAINTAINER}" in body
        assert "could not" in body.lower()
        assert after.reviewers() == []

    def test_a_head_that_did_not_move_posts_the_same_comment_as_a_stuck_run(self, tmp_path: Path) -> None:
        unmoved = run_report_revision(tmp_path / "a", "success", head=HEAD_BEFORE)
        stuck = run_report_revision(tmp_path / "b", "stuck")
        assert unmoved.comments()
        assert unmoved.comments() == stuck.comments()

    def test_a_success_without_a_head_before_is_announced(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "success", head_before=None)
        assert after.result.returncode == 0, after.result.stderr
        assert after.reviewers() == [MAINTAINER]

    @pytest.mark.parametrize("outcome", ["failure", "stuck"])
    def test_a_revision_that_could_not_be_made_goes_back_to_the_maintainer(self, tmp_path: Path, outcome: str) -> None:
        after = run_report_revision(tmp_path, outcome, problem="the checks keep failing")
        assert after.result.returncode == 0, after.result.stderr
        assert after.comment_paths() == [f"repos/{REPO}/issues/{NUMBER}/comments"]
        body = after.comments()[0]
        assert f"@{MAINTAINER}" in body
        assert "could not" in body.lower()
        assert "revision" in body.lower()
        assert "yours" in body.lower()

    @pytest.mark.parametrize("outcome", ["failure", "stuck"])
    def test_the_problem_and_the_run_address_are_quoted(self, tmp_path: Path, outcome: str) -> None:
        after = run_report_revision(tmp_path, outcome, problem="the checks keep failing")
        body = after.comments()[0]
        assert "the checks keep failing" in body
        assert RUN_URL in body

    @pytest.mark.parametrize("outcome", ["failure", "stuck"])
    def test_a_revision_that_could_not_be_made_requests_no_review_and_changes_nothing_else(
        self, tmp_path: Path, outcome: str
    ) -> None:
        after = run_report_revision(tmp_path, outcome, problem="x")
        assert after.reviewers() == []
        assert not after.others()
        assert len(after.writes()) == 1

    @pytest.mark.parametrize("outcome", ["failure", "stuck"])
    def test_a_problem_is_optional(self, tmp_path: Path, outcome: str) -> None:
        after = run_report_revision(tmp_path, outcome)
        assert after.result.returncode == 0, after.result.stderr
        assert len(after.comments()) == 1
        assert f"@{MAINTAINER}" in after.comments()[0]

    def test_a_failure_is_reported_on_the_number_asked_on_without_a_pull_request(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "failure", pull_request=None, head_before=None)
        assert after.result.returncode == 0, after.result.stderr
        assert after.comment_paths() == [f"repos/{REPO}/issues/{NUMBER}/comments"]

    def test_the_run_address_is_left_out_when_the_variables_are_not_set(self, tmp_path: Path) -> None:
        after = run_report_revision(tmp_path, "failure", run_address=False)
        assert after.result.returncode == 0, after.result.stderr
        assert "/actions/runs/" not in after.comments()[0]

    @pytest.mark.parametrize("outcome", ["success", "failure", "stuck"])
    def test_it_exits_non_zero_when_gh_cannot_post(self, tmp_path: Path, outcome: str) -> None:
        after = run_report_revision(tmp_path, outcome, fail_post=True)
        assert after.comment_paths()
        assert after.result.returncode != 0
