from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.maintainer_comment.helpers import (
    AGENTS,
    MAINTAINER,
    REPO,
    comment_event,
    maintainer_world,
    pull_request,
    run_maintainer_comment,
)


class TestCommentCommands:
    @pytest.mark.parametrize(
        ("body", "decision"),
        [("/approve", "approve"), ("/approve go ahead", "approve"), ("/refuse not now", "refuse")],
    )
    def test_a_command_gives_its_decision(self, tmp_path: Path, body: str, decision: str) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event(body))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == decision
        assert after.outputs["number"] == "7"
        assert after.outputs["kind"] == "issue"

    def test_a_revise_on_a_pull_request_gives_revise_and_its_request(self, tmp_path: Path) -> None:
        world = maintainer_world()
        pull_request(world, 7)
        event = comment_event("/revise rename the helper", is_pull_request=True, author=AGENTS, labels=[])
        after = run_maintainer_comment(tmp_path, world, event)
        assert after.outputs["decision"] == "revise"
        assert after.outputs["kind"] == "pull_request"
        assert after.outputs["request"] == "rename the helper"

    @pytest.mark.parametrize("body", ["/APPROVE", "/Approve", "   /approve", "\n\n  /approve"])
    def test_the_command_is_case_insensitive_and_may_have_leading_spaces(self, tmp_path: Path, body: str) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event(body))
        assert after.outputs["decision"] == "approve"

    def test_the_reason_after_the_command_is_kept(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event("/refuse out of scope"))
        assert after.outputs["reason"] == "out of scope"

    def test_a_multi_line_reason_is_kept_whole(self, tmp_path: Path) -> None:
        body = "/refuse first line\nsecond line\n\nthird paragraph"
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event(body))
        assert after.outputs["reason"] == "first line\nsecond line\n\nthird paragraph"

    def test_a_multi_line_revision_request_is_kept_whole(self, tmp_path: Path) -> None:
        world = maintainer_world()
        pull_request(world, 7)
        body = "/revise change the name\nand add a test"
        event = comment_event(body, is_pull_request=True, author=AGENTS, labels=[])
        after = run_maintainer_comment(tmp_path, world, event)
        assert after.outputs["request"] == "change the name\nand add a test"

    def test_the_decision_time_the_maintainer_and_the_comment_are_written(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event("/approve"))
        assert after.outputs["decided_at"] == "2026-12-01T10:00:00Z"
        assert after.outputs["maintainer"] == MAINTAINER
        assert after.outputs["comment_url"] == f"https://github.com/{REPO}/issues/7#issuecomment-1"

    @pytest.mark.parametrize(
        "body", ["", "looks good to me", "approve", "I would /approve this", "/approved", "/merge"]
    )
    def test_any_other_comment_gives_none_even_from_a_maintainer(self, tmp_path: Path, body: str) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event(body))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"

    def test_a_command_below_the_first_non_empty_line_is_ignored(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(), comment_event("thanks\n/approve"))
        assert after.outputs["decision"] == "none"

    def test_an_issue_with_the_approval_label_is_agents_work(self, tmp_path: Path) -> None:
        event = comment_event("/approve", labels=["needs-maintainer-approval"], author="someone")
        after = run_maintainer_comment(tmp_path, maintainer_world(), event)
        assert after.outputs["decision"] == "approve"

    def test_an_issue_by_the_agents_login_is_agents_work(self, tmp_path: Path) -> None:
        event = comment_event("/approve", labels=[], author=AGENTS)
        after = run_maintainer_comment(tmp_path, maintainer_world(), event)
        assert after.outputs["decision"] == "approve"

    @pytest.mark.parametrize("body", ["/approve", "/refuse no", "/revise change it"])
    def test_a_target_that_is_not_agents_work_gives_none(self, tmp_path: Path, body: str) -> None:
        event = comment_event(body, labels=["bug"], author="someone")
        after = run_maintainer_comment(tmp_path, maintainer_world(), event)
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"
