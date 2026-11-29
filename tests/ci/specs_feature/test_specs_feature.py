from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, cast

import pytest
from pydantic import JsonValue

from tests.ci.specs_feature.helpers import (
    BACKLOG,
    LINK_MARKER,
    NEEDS_APPROVAL,
    PR,
    PROJECT_TOKEN,
    REPO_TOKEN,
    USER_FEATURE,
    World,
    call_tokens,
    draft_comment,
    draft_payload,
    feature_number,
    graphql_calls,
    mentions,
    posts,
    run_specs_feature,
    specs_issues,
    status_of,
    ticket_numbers,
)


class TestSpecsFeature:
    def test_the_feature_and_every_ticket_are_created_with_both_labels(self, tmp_path: Path, world: World) -> None:
        result, after, _ = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        feature = feature_number(after)
        assert feature is not None
        assert len(ticket_numbers(after)) == 2
        for number, issue in specs_issues(after).items():
            assert set(cast(List[str], issue["labels"])) == {"SPECS", NEEDS_APPROVAL}, number

    def test_the_labels_are_created_when_the_repository_lacks_them(self, tmp_path: Path, world: World) -> None:
        _, after, calls = run_specs_feature(tmp_path, world)
        assert {"SPECS", NEEDS_APPROVAL} <= set(cast(List[str], after["labels"]))
        assert len(posts(calls, "labels")) == 2

    def test_existing_labels_are_not_created_again(self, tmp_path: Path, world: World) -> None:
        cast(List[str], world["labels"]).extend(["SPECS", NEEDS_APPROVAL])
        result, _, calls = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        assert posts(calls, "labels") == []

    def test_the_feature_takes_the_title_and_names_the_pull_request_and_the_user_feature(
        self, tmp_path: Path, world: World
    ) -> None:
        _, after, _ = run_specs_feature(tmp_path, world)
        feature = specs_issues(after)[str(feature_number(after))]
        assert feature["title"] == "Invoice approvals"
        body = str(feature["body"])
        assert f"#{PR}" in body
        assert f"#{USER_FEATURE}" in body
        assert f"<!-- erp:specs-feature pr={PR} -->" in body

    def test_every_ticket_is_a_sub_issue_of_the_feature(self, tmp_path: Path, world: World) -> None:
        _, after, calls = run_specs_feature(tmp_path, world)
        feature = str(feature_number(after))
        linked = cast(Dict[str, List[str]], after["sub_issues"])[feature]
        assert sorted(linked) == sorted(ticket_numbers(after))
        assert len(posts(calls, f"issues/{feature}/sub_issues")) == 2

    def test_each_ticket_body_has_the_note_the_three_sections_and_its_marker(
        self, tmp_path: Path, world: World
    ) -> None:
        result, after, _ = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        feature = str(feature_number(after))
        assert len(ticket_numbers(after)) == 2
        for index, number in enumerate(ticket_numbers(after), start=1):
            body = str(specs_issues(after)[number]["body"])
            assert body.startswith("> [!NOTE]")
            assert f"#{feature}" in body.split("### ")[0]
            assert body.index("### 📦 Delivers") < body.index("### 🗂️ Where") < body.index("### ✅ Done when")
            assert f"What ticket {index} delivers." in body
            assert f"backend/services/invoices/part_{index}/" in body
            assert f"Check {index} passes." in body
            assert f"<!-- erp:specs-ticket pr={PR} index={index} -->" in body

    def test_each_created_card_is_set_to_backlog_and_to_nothing_else(self, tmp_path: Path, world: World) -> None:
        _, after, calls = run_specs_feature(tmp_path, world)
        numbers = [str(feature_number(after)), *ticket_numbers(after)]
        assert len(numbers) == 3
        for number in numbers:
            assert status_of(after, number) == BACKLOG
        assert len(graphql_calls(calls, "addProjectV2ItemById")) == 3
        updates = graphql_calls(calls, "updateProjectV2ItemFieldValue")
        assert len(updates) == 3
        assert all(BACKLOG in " ".join(call) for call in updates)
        assert mentions(calls, "OPT_ready") == []

    def test_graphql_calls_carry_the_project_token_and_repository_calls_the_repository_token(
        self, tmp_path: Path, world: World
    ) -> None:
        result, _, calls = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        tokens = call_tokens(tmp_path)
        assert len(tokens) == len(calls)
        graphql = [token for call, token in zip(calls, tokens, strict=True) if call[:2] == ["api", "graphql"]]
        repository = [token for call, token in zip(calls, tokens, strict=True) if call[:2] != ["api", "graphql"]]
        assert graphql
        assert set(graphql) == {PROJECT_TOKEN}
        assert repository
        assert set(repository) == {REPO_TOKEN}

    def test_the_user_feature_gets_one_comment_that_names_the_specs_feature(self, tmp_path: Path, world: World) -> None:
        _, after, calls = run_specs_feature(tmp_path, world)
        comments = cast(Dict[str, List[Dict[str, JsonValue]]], after["comments"])[str(USER_FEATURE)]
        assert len(comments) == 1
        assert f"#{feature_number(after)}" in str(comments[0]["body"])
        assert LINK_MARKER in str(comments[0]["body"])
        assert len(posts(calls, f"issues/{USER_FEATURE}/comments")) == 1

    def test_the_issues_of_other_features_are_left_alone(self, tmp_path: Path, world: World) -> None:
        result, after, _ = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        user_feature = cast(Dict[str, Dict[str, JsonValue]], after["issues"])[str(USER_FEATURE)]
        assert user_feature["labels"] == ["USER-FEATURE-REQUEST"]
        assert status_of(after, str(USER_FEATURE)) is None

    @pytest.mark.parametrize("permission", ["admin", "maintain"])
    def test_an_approval_of_an_admin_or_a_maintainer_is_enough(
        self, tmp_path: Path, world: World, permission: str
    ) -> None:
        cast(Dict[str, str], world["permissions"])["maint"] = permission
        result, after, _ = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        assert feature_number(after) is not None

    def test_a_later_changes_request_of_another_reviewer_does_not_undo_a_maintainer_approval(
        self, tmp_path: Path, world: World
    ) -> None:
        reviews = cast(Dict[str, List[JsonValue]], world["reviews"])[str(PR)]
        reviews.append({"user": {"login": "writer"}, "state": "CHANGES_REQUESTED"})
        result, after, _ = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        assert feature_number(after) is not None

    def test_the_latest_draft_of_the_author_is_the_one_used(self, tmp_path: Path, world: World) -> None:
        newer = draft_payload(tickets=3)
        newer["title"] = "Newer title"
        comments = cast(Dict[str, List[JsonValue]], world["comments"])[str(PR)]
        comments.append(draft_comment(newer))
        comments.append(draft_comment(draft_payload(tickets=1), login="someone"))
        _, after, _ = run_specs_feature(tmp_path, world)
        assert specs_issues(after)[str(feature_number(after))]["title"] == "Newer title"
        assert len(ticket_numbers(after)) == 3

    def test_the_script_never_merges_deletes_edits_or_sets_ready(self, tmp_path: Path, world: World) -> None:
        result, after, calls = run_specs_feature(tmp_path, world)
        assert result.returncode == 0, result.stderr
        text = json.dumps(calls)
        for forbidden in ("merge", "DELETE", "PATCH", "PUT", "OPT_ready"):
            assert forbidden not in text, forbidden
        assert all(status_of(after, n) == BACKLOG for n in ticket_numbers(after))
