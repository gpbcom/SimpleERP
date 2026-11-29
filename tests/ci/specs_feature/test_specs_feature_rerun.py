from __future__ import annotations

import copy
from pathlib import Path
from typing import Dict, List, cast

from pydantic import JsonValue

from tests.ci.specs_feature.helpers import (
    BACKLOG,
    NEEDS_APPROVAL,
    READY,
    USER_FEATURE,
    World,
    feature_number,
    graphql_calls,
    mentions,
    posts,
    run_specs_feature,
    specs_issues,
    status_of,
    ticket_numbers,
)


class TestSpecsFeatureRerun:
    def test_a_second_run_creates_nothing_and_posts_no_second_link_comment(self, tmp_path: Path, world: World) -> None:
        _, first, _ = run_specs_feature(tmp_path, world)
        result, second, calls = run_specs_feature(tmp_path, first)
        assert result.returncode == 0, result.stderr
        assert second == first
        assert posts(calls, "issues") == []
        assert posts(calls, "labels") == []
        assert posts(calls, "issues/12/comments") == []
        assert posts(calls, f"issues/{feature_number(first)}/sub_issues") == []
        assert graphql_calls(calls, "Project") == []
        comments = cast(Dict[str, List[JsonValue]], second["comments"])
        assert len(comments[str(USER_FEATURE)]) == 1

    def test_after_a_partial_first_run_only_the_missing_tickets_are_created(self, tmp_path: Path, world: World) -> None:
        _, first, _ = run_specs_feature(tmp_path, world)
        partial = copy.deepcopy(first)
        lost = ticket_numbers(first)[-1]
        kept = ticket_numbers(first)[:-1]
        feature = str(feature_number(first))
        cast(Dict[str, JsonValue], partial["issues"]).pop(lost)
        linked = cast(Dict[str, List[str]], partial["sub_issues"])[feature]
        linked.remove(lost)
        items = cast(Dict[str, Dict[str, JsonValue]], partial["items"])
        for key in [k for k, v in items.items() if v["content"] == f"NODE_{lost}"]:
            items.pop(key)
        result, after, calls = run_specs_feature(tmp_path, partial)
        assert result.returncode == 0, result.stderr
        assert len(posts(calls, "issues")) == 1
        assert len(ticket_numbers(after)) == 2
        assert feature_number(after) == feature
        assert ticket_numbers(after)[:-1] == kept
        created = ticket_numbers(after)[-1]
        assert status_of(after, created) == BACKLOG
        assert len(graphql_calls(calls, "addProjectV2ItemById")) == 1
        assert len(graphql_calls(calls, "updateProjectV2ItemFieldValue")) == 1
        assert sorted(cast(Dict[str, List[str]], after["sub_issues"])[feature]) == sorted(ticket_numbers(after))
        assert posts(calls, "issues/12/comments") == []

    def test_after_a_first_run_that_stopped_before_the_link_comment_only_the_comment_is_posted(
        self, tmp_path: Path, world: World
    ) -> None:
        _, first, _ = run_specs_feature(tmp_path, world)
        cast(Dict[str, List[JsonValue]], first["comments"])[str(USER_FEATURE)].clear()
        result, after, calls = run_specs_feature(tmp_path, first)
        assert result.returncode == 0, result.stderr
        assert len(posts(calls, "issues/12/comments")) == 1
        assert posts(calls, "issues") == []
        assert len(specs_issues(after)) == 3

    def test_a_ticket_a_maintainer_moved_to_ready_keeps_its_status_and_gets_no_label(
        self, tmp_path: Path, world: World
    ) -> None:
        _, first, _ = run_specs_feature(tmp_path, world)
        approved = ticket_numbers(first)[0]
        issues = cast(Dict[str, Dict[str, JsonValue]], first["issues"])
        cast(List[str], issues[approved]["labels"]).remove(NEEDS_APPROVAL)
        items = cast(Dict[str, Dict[str, JsonValue]], first["items"])
        for item in items.values():
            if item["content"] == f"NODE_{approved}":
                item["status"] = READY
        result, after, calls = run_specs_feature(tmp_path, first)
        assert result.returncode == 0, result.stderr
        assert cast(Dict[str, Dict[str, JsonValue]], after["issues"])[approved]["labels"] == ["SPECS"]
        assert status_of(after, approved) == READY
        assert mentions(calls, f"issues/{approved}/labels") == []
        assert mentions(calls, "-X", "PATCH") == []
        assert graphql_calls(calls, "updateProjectV2ItemFieldValue") == []
        assert graphql_calls(calls, "addProjectV2ItemById") == []
        others = [n for n in ticket_numbers(after) if n != approved]
        assert all(status_of(after, n) == BACKLOG for n in others)
