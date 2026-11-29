from __future__ import annotations

from pathlib import Path
from typing import Dict, cast

import pytest
from pydantic import JsonValue

from tests.ci.specs_feature.helpers import base_world, posts, refused_world, run_specs_feature, specs_issues


class TestSpecsFeatureDraft:
    @pytest.mark.parametrize(
        "case",
        [
            "no_review",
            "write_only_reviewer",
            "maintainer_latest_review_asks_for_changes",
            "maintainer_only_commented",
        ],
    )
    def test_a_pull_request_without_maintainer_approval_is_refused(self, tmp_path: Path, case: str) -> None:
        self.assert_refused(tmp_path, case)

    @pytest.mark.parametrize(
        "case",
        [
            "wrong_head_ref",
            "head_ref_of_another_kind",
            "fork_head",
            "marker_missing",
            "marker_of_another_feature",
        ],
    )
    def test_a_pull_request_that_is_not_the_specs_branch_of_the_user_feature_is_refused(
        self, tmp_path: Path, case: str
    ) -> None:
        self.assert_refused(tmp_path, case)

    @pytest.mark.parametrize(
        "case",
        [
            "draft_by_another_author",
            "no_draft",
            "unreadable_json",
            "no_json_block",
            "blank_title",
            "empty_summary",
            "blank_ticket_delivers",
            "empty_ticket_done_when",
            "missing_ticket_where",
            "unknown_key",
            "unknown_ticket_key",
            "no_tickets",
        ],
    )
    def test_a_missing_or_bad_draft_is_refused(self, tmp_path: Path, case: str) -> None:
        self.assert_refused(tmp_path, case)

    def test_an_empty_project_token_is_refused_before_anything_is_created(self, tmp_path: Path) -> None:
        world = base_world()
        result, after, calls = run_specs_feature(tmp_path, world, project_token="")
        assert result.returncode == 1, result.stdout + result.stderr
        assert "PROJECT_TOKEN" in result.stderr
        assert specs_issues(after) == {}
        assert posts(calls, "issues") == []
        assert posts(calls, "labels") == []
        assert posts(calls, "issues/12/comments") == []

    def assert_refused(self, tmp_path: Path, case: str) -> None:
        world = refused_world(case)
        result, after, calls = run_specs_feature(tmp_path, world)
        assert result.returncode == 1, result.stdout + result.stderr
        assert result.stderr.strip() != ""
        assert specs_issues(after) == {}
        assert set(cast(Dict[str, JsonValue], after["issues"])) == set(cast(Dict[str, JsonValue], world["issues"]))
        assert posts(calls, "issues") == []
        assert posts(calls, "labels") == []
        assert posts(calls, "issues/12/comments") == []
        assert not [call for call in calls if call[:2] == ["api", "graphql"]]
