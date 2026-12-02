from __future__ import annotations

import json
from pathlib import Path
from typing import Dict, List, cast

import pytest
from pydantic import JsonValue

from tests.ci.product_ticket.helpers import MARKER, REPO, a_world, body_of, calls_of, run_product_ticket


class TestProductTicket:
    def test_the_ticket_is_created_with_both_labels_and_the_title_of_the_user_ticket(self, tmp_path: Path) -> None:
        result, _, calls = run_product_ticket(tmp_path, a_world())
        assert result.returncode == 0, result.stderr
        (create,) = calls_of(calls, "issue", "create")
        assert create[create.index("--title") + 1] == "GH-42: The total is wrong"
        labels = [create[i + 1] for i, arg in enumerate(create) if arg == "--label"]
        assert sorted(labels) == ["PRODUCT", "needs-maintainer-approval"]
        assert create[create.index("-R") + 1] == REPO

    def test_the_body_links_the_feature_the_ticket_and_the_pull_request(self, tmp_path: Path) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world())
        body = body_of(calls, "issue", "create")
        for line in (
            MARKER,
            "USER feature: #7",
            "USER ticket: #42",
            "Pull request: #55",
            "This ticket stays in Backlog until a maintainer removes needs-maintainer-approval.",
        ):
            assert line in body

    @pytest.mark.parametrize("keyword", ["close", "closes", "closed", "fix", "fixes", "fixed", "resolve", "resolves"])
    def test_the_body_holds_no_closing_keyword(self, tmp_path: Path, keyword: str) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world())
        body = body_of(calls, "issue", "create").lower()
        assert f"{keyword} #" not in body
        assert f"{keyword}: #" not in body

    def test_the_feature_gets_one_comment_naming_the_ticket(self, tmp_path: Path) -> None:
        _, world, calls = run_product_ticket(tmp_path, a_world())
        (comment,) = calls_of(calls, "issue", "comment")
        assert comment[2] == "7"
        assert comment[comment.index("-R") + 1] == REPO
        (text,) = cast(Dict[str, List[str]], world["comments"])["7"]
        assert "#77" in text
        assert "<!-- simpleerp-product: 77 -->" in text

    def test_the_comments_of_the_feature_are_read_before_commenting(self, tmp_path: Path) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world())
        order = [cast(List[str], call["args"]) for call in calls]
        read = order.index(["api", f"repos/{REPO}/issues/7/comments"])
        assert read < next(i for i, args in enumerate(order) if args[:2] == ["issue", "comment"])

    def test_the_number_is_printed_and_appended_to_the_github_output(self, tmp_path: Path) -> None:
        output = tmp_path / "github_output"
        result, _, _ = run_product_ticket(tmp_path, a_world(), output)
        assert "product-ticket: 77" in result.stdout.splitlines()
        assert output.read_text(encoding="utf-8").splitlines() == ["number=77"]

    def test_a_rerun_reuses_the_ticket_and_adds_no_second_comment(self, tmp_path: Path) -> None:
        _, world, _ = run_product_ticket(tmp_path, a_world())
        result, again, calls = run_product_ticket(tmp_path, world)
        assert result.returncode == 0, result.stderr
        assert "product-ticket: 77" in result.stdout.splitlines()
        assert not calls_of(calls, "issue", "create")
        assert not calls_of(calls, "issue", "comment")
        assert len(cast(Dict[str, List[str]], again["comments"])["7"]) == 1

    def test_an_open_ticket_with_the_marker_is_reused(self, tmp_path: Path) -> None:
        existing: List[Dict[str, JsonValue]] = [{"number": 5, "body": "other"}, {"number": 9, "body": f"x\n{MARKER}\n"}]
        result, _, calls = run_product_ticket(tmp_path, a_world(existing=existing))
        assert "product-ticket: 9" in result.stdout.splitlines()
        assert not calls_of(calls, "issue", "create")
        assert len(calls_of(calls, "issue", "comment")) == 1

    def test_a_user_ticket_without_a_parent_creates_nothing_and_exits_2(self, tmp_path: Path) -> None:
        result, _, calls = run_product_ticket(tmp_path, a_world(parent=None))
        assert result.returncode == 2
        assert calls_of(calls, "api", "graphql")
        assert not calls_of(calls, "issue", "create")
        assert not calls_of(calls, "issue", "comment")

    def test_the_parent_is_read_with_graphql_and_the_number_flag(self, tmp_path: Path) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world())
        (graphql,) = calls_of(calls, "api", "graphql")
        assert "number=42" in graphql
        assert any("parent{ number }" in arg.replace("\n", " ") for arg in graphql)

    def test_the_existing_tickets_are_listed_as_open_product_issues(self, tmp_path: Path) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world())
        listing = calls_of(calls, "issue", "list")[0]
        assert listing[listing.index("--label") + 1] == "PRODUCT"
        assert listing[listing.index("--state") + 1] == "open"
        assert listing[listing.index("--json") + 1] == "number,body"

    @pytest.mark.parametrize("parent", [7, None])
    def test_no_call_removes_a_label_closes_edits_nests_or_touches_a_project(self, tmp_path: Path, parent: int) -> None:
        _, _, calls = run_product_ticket(tmp_path, a_world(parent=parent))
        assert calls_of(calls, "api", "graphql")
        text = json.dumps([call["args"] for call in calls]).lower()
        assert not calls_of(calls, "issue", "edit")
        assert not calls_of(calls, "issue", "close")
        assert "--remove-label" not in text
        assert "patch" not in text
        assert "sub_issue" not in text
        assert "project" not in text
