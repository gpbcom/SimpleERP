from __future__ import annotations

# Standard library imports
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.run_checkpoint.helpers import ISSUE, REPO, a_checkpoint, a_commit, a_world, comment_body, run_checkpoint
from tests.ci.run_checkpoint.stored import Stored


def mark(tmp_path: Path, world: Dict[str, JsonValue], *options: str, run: str = "81") -> Stored:
    return run_checkpoint(tmp_path, world, "mark", "--repo", REPO, "--issue", str(ISSUE), "--run", run, *options)


class TestRunCheckpointMark:
    def test_marking_integrated_keeps_every_worker_commit(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint()))
        stored = mark(
            tmp_path,
            world,
            "--stage",
            "integrated",
            "--candidate-commit",
            a_commit("e"),
            "--integration-branch",
            "agent/81/integration",
        )
        assert stored.exit_code == 0, stored.stderr
        saved = stored.checkpoint("81")
        assert saved is not None
        assert saved["stage"] == "integrated"
        assert saved["candidate_commit"] == a_commit("e")
        assert saved["integration_branch"] == "agent/81/integration"
        assert saved["worker_branches"] == a_checkpoint()["worker_branches"]
        assert saved["starting_commit"] == a_commit("a")
        assert len(stored.patches) == 1
        assert stored.posts == []
        assert stored.git_untouched

    def test_marking_verified_records_the_verified_commit(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint(stage="integrated", candidate_commit=a_commit("e"))))
        stored = mark(tmp_path, world, "--stage", "verified", "--verified-commit", a_commit("e"))
        assert stored.exit_code == 0, stored.stderr
        saved = stored.checkpoint("81")
        assert saved is not None
        assert saved["verified_commit"] == a_commit("e")
        assert saved["candidate_commit"] == a_commit("e")

    def test_marking_an_interruption_records_the_state_and_the_cause(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint()))
        stored = mark(tmp_path, world, "--stage", "workers_done", "--state", "interrupted", "--stop-cause", "timeout")
        assert stored.exit_code == 0, stored.stderr
        saved = stored.checkpoint("81")
        assert saved is not None
        assert saved["state"] == "interrupted"
        assert saved["stop_cause"] == "timeout"

    def test_marking_the_pull_request_open_records_it_and_a_second_one_is_refused(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint(stage="verified", verified_commit=a_commit("e"))))
        first = mark(tmp_path, world, "--stage", "pull_request_open", "--pull-request", "57", "--state", "finished")
        assert first.exit_code == 0, first.stderr
        saved = first.checkpoint("81")
        assert saved is not None
        assert saved["draft_pull_request"] == 57
        assert saved["state"] == "finished"
        second = mark(tmp_path, first.world, "--stage", "pull_request_open", "--pull-request", "58")
        assert second.exit_code == 1
        assert second.writes == []
        kept = second.checkpoint("81")
        assert kept is not None
        assert kept["draft_pull_request"] == 57

    def test_a_second_pull_request_is_refused_while_the_run_is_still_active(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint(stage="pull_request_open", draft_pull_request=57)))
        stored = mark(tmp_path, world, "--stage", "pull_request_open", "--pull-request", "58")
        assert stored.exit_code == 1
        assert stored.writes == []

    def test_empty_string_options_change_nothing(self, tmp_path: Path) -> None:
        before = a_checkpoint(stage="integrated", candidate_commit=a_commit("e"), integration_branch="agent/81/int")
        stored = mark(
            tmp_path,
            a_world(comment_body(before)),
            "--stage",
            "integrated",
            "--state",
            "",
            "--stop-cause",
            "",
            "--verified-commit",
            "",
            "--candidate-commit",
            "",
            "--integration-branch",
            "",
            "--pull-request",
            "",
        )
        assert stored.exit_code == 0, stored.stderr
        saved = stored.checkpoint("81")
        assert saved is not None
        assert {k: v for k, v in saved.items() if k != "saved_at"} == {
            k: v for k, v in before.items() if k != "saved_at"
        }

    def test_a_mark_without_a_stored_checkpoint_gives_exit_4(self, tmp_path: Path) -> None:
        stored = mark(tmp_path, a_world(comment_body(a_checkpoint(run="80"))), "--stage", "integrated")
        assert stored.exit_code == 4
        assert stored.writes == []

    @pytest.mark.parametrize("state", ["finished", "abandoned"])
    def test_a_run_that_has_ended_cannot_be_marked(self, tmp_path: Path, state: str) -> None:
        world = a_world(comment_body(a_checkpoint(state=state)))
        stored = mark(tmp_path, world, "--stage", "integrated")
        assert stored.exit_code == 1
        assert stored.writes == []

    @pytest.mark.parametrize(
        "options",
        [
            ["--stage", "unknown"],
            ["--stage", "integrated", "--state", "unknown"],
            ["--stage", "integrated", "--stop-cause", "unknown"],
            ["--stage", "integrated", "--candidate-commit", "abc"],
            ["--stage", "verified", "--verified-commit", "abc"],
        ],
        ids=["stage", "state", "stop-cause", "candidate-commit", "verified-commit"],
    )
    def test_invalid_values_are_refused_and_nothing_is_written(self, tmp_path: Path, options: List[str]) -> None:
        stored = mark(tmp_path, a_world(comment_body(a_checkpoint())), *options)
        assert stored.exit_code == 1
        assert stored.writes == []

    def test_a_mark_without_a_stage_is_a_usage_error(self, tmp_path: Path) -> None:
        stored = mark(tmp_path, a_world(comment_body(a_checkpoint())))
        assert stored.exit_code == 2
        assert "usage" in stored.stderr.lower()
