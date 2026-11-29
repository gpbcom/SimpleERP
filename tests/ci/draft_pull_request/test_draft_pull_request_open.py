from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.draft_pull_request.helpers import (
    BASE,
    BRANCH,
    OTHER_SHA,
    REPO,
    a_verification,
    a_world,
    pull_request,
    run_draft,
)


class TestDraftPullRequestOpen:
    def test_a_passed_verification_on_an_unchanged_head_opens_one_draft(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world())
        assert after.result.returncode == 0, after.result.stderr
        assert len(after.creates()) == 1
        create = after.creates()[0]
        assert "--draft" in create
        assert create[create.index("--head") + 1] == BRANCH
        assert create[create.index("--base") + 1] == BASE
        assert create[create.index("-R") + 1] == REPO
        assert not after.edits()
        assert "pull_request=101" in after.result.stdout

    def test_a_head_that_differs_from_the_verified_commit_is_refused(self, tmp_path: Path) -> None:
        world = {**a_world(), "remote_head": OTHER_SHA}
        after = run_draft(tmp_path, world)
        assert after.result.returncode == 1
        assert after.sha in after.result.stderr
        assert OTHER_SHA in after.result.stderr
        assert not after.writes()

    def test_an_open_pull_request_of_the_branch_is_updated_not_duplicated(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world((12, pull_request())))
        assert after.result.returncode == 0, after.result.stderr
        assert not after.creates()
        assert [call[2] for call in after.edits()] == ["12"]
        assert "pull_request=12" in after.result.stdout

    def test_a_checkpoint_naming_an_open_pull_request_updates_that_one(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world((57, pull_request())), checkpoint={"draft_pull_request": 57})
        assert after.result.returncode == 0, after.result.stderr
        assert not after.creates()
        assert [call[2] for call in after.edits()] == ["57"]
        assert "pull_request=57" in after.result.stdout

    def test_a_checkpoint_without_a_pull_request_opens_one(self, tmp_path: Path) -> None:
        after = run_draft(tmp_path, a_world(), checkpoint={"draft_pull_request": None})
        assert after.result.returncode == 0, after.result.stderr
        assert len(after.creates()) == 1

    @pytest.mark.parametrize("state", ["CLOSED", "MERGED"])
    def test_a_checkpoint_naming_a_closed_or_merged_pull_request_is_refused(self, tmp_path: Path, state: str) -> None:
        after = run_draft(tmp_path, a_world((57, pull_request(state=state))), checkpoint={"draft_pull_request": 57})
        assert after.result.returncode == 1
        assert "57" in after.result.stderr
        assert not after.writes()

    @pytest.mark.parametrize(
        ("state", "verdict"),
        [("Failed", "FAIL"), ("Passed", "FAIL"), ("Failed", "PASS"), ("Running", "PASS"), ("Blocked", "BLOCKED")],
    )
    def test_a_verification_that_is_not_passed_and_pass_is_refused(
        self, tmp_path: Path, state: str, verdict: str
    ) -> None:
        after = run_draft(tmp_path, a_world(), verification=a_verification(state=state, verdict=verdict))
        assert after.result.returncode == 1
        assert after.result.stderr.strip()
        assert not after.writes()
