from __future__ import annotations

from pathlib import Path

from tests.ci.maintainer_comment.helpers import (
    AGENTS,
    closes,
    closing_node,
    comment_event,
    maintainer_world,
    pull_data,
    pull_request,
    run_maintainer_comment,
)


class TestRevisionBranch:
    def test_a_revise_on_an_agents_pull_request_gives_its_branch_and_head(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        pull_request(world, 7, pull_data(ref="agents/T1.23", sha="deadbeef"))
        event = comment_event("/revise use a dataclass", number=7, labels=[], author=AGENTS, is_pull_request=True)
        after = run_maintainer_comment(tmp_path, world, event)
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "revise"
        assert after.outputs["branch"] == "agents/T1.23"
        assert after.outputs["head_sha"] == "deadbeef"
        assert after.outputs["pull_request"] == "7"

    def test_a_revise_on_a_pull_request_from_a_fork_is_stuck(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        pull_request(world, 7, pull_data(head_repo="stranger/SimpleERP"))
        event = comment_event("/revise use a dataclass", number=7, labels=[], author=AGENTS, is_pull_request=True)
        after = run_maintainer_comment(tmp_path, world, event)
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "stuck"
        assert after.outputs["problem"].strip()
        assert not after.outputs.get("branch")

    def test_a_revise_on_an_issue_takes_the_branch_of_the_pull_request_that_closes_it(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        closes(world, 7, closing_node(31, ref="agents/T1.23", sha="cafe01"))
        after = run_maintainer_comment(tmp_path, world, comment_event("/revise add a test", number=7))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "revise"
        assert after.outputs["kind"] == "issue"
        assert after.outputs["branch"] == "agents/T1.23"
        assert after.outputs["head_sha"] == "cafe01"
        assert after.outputs["pull_request"] == "31"

    def test_a_pull_request_by_someone_else_is_not_the_one_to_revise(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        closes(world, 7, closing_node(30, author="stranger"), closing_node(31, author=AGENTS))
        after = run_maintainer_comment(tmp_path, world, comment_event("/revise add a test", number=7))
        assert after.outputs["decision"] == "revise"
        assert after.outputs["pull_request"] == "31"

    def test_an_issue_with_no_pull_request_is_stuck(self, tmp_path: Path) -> None:
        after = run_maintainer_comment(tmp_path, maintainer_world("admin"), comment_event("/revise add", number=7))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "stuck"
        assert after.outputs["problem"].strip()

    def test_an_issue_with_two_pull_requests_is_stuck(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        closes(world, 7, closing_node(31), closing_node(32, ref="agents/T1.23-again"))
        after = run_maintainer_comment(tmp_path, world, comment_event("/revise add a test", number=7))
        assert after.result.returncode == 0, after.result.stderr
        assert after.outputs["decision"] == "stuck"
        assert after.outputs["problem"].strip()

    def test_an_issue_whose_only_pull_request_is_from_a_fork_is_stuck(self, tmp_path: Path) -> None:
        world = maintainer_world("admin")
        closes(world, 7, closing_node(31, head_repo="stranger/SimpleERP"))
        after = run_maintainer_comment(tmp_path, world, comment_event("/revise add a test", number=7))
        assert after.outputs["decision"] == "stuck"
        assert not after.outputs.get("branch")
