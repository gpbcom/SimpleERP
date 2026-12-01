from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.maintainer_comment.helpers import (
    MAINTAINER,
    collaborator,
    comment_event,
    empty_world,
    maintainer_world,
    run_maintainer_comment,
)


class TestMaintainerRecognition:
    @pytest.mark.parametrize("role", ["admin", "maintain"])
    def test_an_admin_or_a_maintainer_is_a_maintainer(self, tmp_path: Path, role: str) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(role), comment_event("/approve"))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "approve"
        assert after.outputs["maintainer"] == MAINTAINER

    @pytest.mark.parametrize("role", ["write", "triage", "read"])
    def test_a_role_below_maintain_is_not_a_maintainer(self, tmp_path: Path, role: str) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world(role), comment_event("/approve"))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"

    def test_a_user_who_is_not_a_collaborator_is_not_a_maintainer(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, empty_world(), comment_event("/approve"))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"

    @pytest.mark.parametrize(
        ("login", "user_type"),
        [("simple-erp-agents", "Bot"), ("simple-erp-agents[bot]", "User"), ("intake[bot]", "Bot")],
    )
    def test_a_bot_is_never_a_maintainer_and_no_permission_is_read(
        self, tmp_path: Path, login: str, user_type: str
    ) -> None:
        world = empty_world()
        collaborator(world, login, "admin")
        after = run_maintainer_comment(tmp_path, world, comment_event("/approve", login=login, user_type=user_type))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"
        assert not after.permission_calls()

    def test_a_failing_gh_call_gives_none_and_exits_zero(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        world["failing"] = True
        after = run_maintainer_comment(tmp_path, world, comment_event("/approve"))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "none"

    def test_the_permission_is_read_for_the_commenter(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world("admin"), comment_event("/approve"))
        assert any(f"/collaborators/{MAINTAINER}/permission" in part for call in after.calls for part in call)
