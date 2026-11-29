from __future__ import annotations

# Standard library imports
import json
from pathlib import Path
from typing import Dict

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.run_checkpoint.helpers import (
    ISSUE,
    REPO,
    a_checkpoint,
    a_planted_world,
    a_world,
    comment_body,
    run_checkpoint,
    run_checkpoint_as,
)
from tests.ci.run_checkpoint.stored import Stored


def load(tmp_path: Path, world: Dict[str, JsonValue], out: Path, run: str = "81") -> Stored:
    return run_checkpoint(
        tmp_path, world, "load", "--repo", REPO, "--issue", str(ISSUE), "--run", run, "--out", str(out)
    )


def an_out(tmp_path: Path) -> Path:
    folder = tmp_path / "out"
    folder.mkdir()
    return folder / "checkpoint.json"


class TestRunCheckpointLoad:
    def test_a_stored_checkpoint_is_written_to_out_as_saved(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = load(tmp_path, a_world(comment_body(a_checkpoint())), out)
        assert stored.exit_code == 0, stored.stderr
        assert json.loads(out.read_text(encoding="utf-8")) == a_checkpoint()
        assert stored.writes == []
        assert stored.git_untouched

    def test_the_comment_of_the_run_is_found_among_others(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        world = a_world(comment_body(a_checkpoint(run="80")), comment_body(a_checkpoint()))
        stored = load(tmp_path, world, out)
        assert stored.exit_code == 0, stored.stderr
        assert json.loads(out.read_text(encoding="utf-8"))["run"] == "81"

    def test_no_comment_for_the_run_gives_exit_4(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = load(tmp_path, a_world(comment_body(a_checkpoint(run="80"))), out)
        assert stored.exit_code == 4
        assert not out.exists()

    def test_a_checkpoint_planted_by_another_user_is_ignored(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = load(tmp_path, a_planted_world(comment_body(a_checkpoint(stage="verified"))), out)
        assert stored.exit_code == 4
        assert not out.exists()

    def test_a_planted_comment_never_counts_as_a_second_one(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        world = a_planted_world(comment_body(a_checkpoint(stage="verified")), comment_body(a_checkpoint()))
        stored = load(tmp_path, world, out)
        assert stored.exit_code == 0, stored.stderr
        assert json.loads(out.read_text(encoding="utf-8"))["stage"] == "workers_done"

    def test_a_checkpoint_written_by_the_app_is_found_whatever_its_login(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = load(tmp_path, a_world(comment_body(a_checkpoint(stage="verified"))), out)
        assert stored.exit_code == 0, stored.stderr
        assert json.loads(out.read_text(encoding="utf-8"))["stage"] == "verified"

    def test_a_checkpoint_of_the_default_actions_bot_is_ignored_for_another_app_login(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = run_checkpoint_as(
            tmp_path,
            a_world(comment_body(a_checkpoint())),
            "github-actions[bot]",
            "load",
            "--repo",
            REPO,
            "--issue",
            str(ISSUE),
            "--run",
            "81",
            "--out",
            str(out),
        )
        assert stored.exit_code == 4
        assert not out.exists()

    def test_a_missing_app_login_is_refused_not_guessed(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        stored = run_checkpoint_as(
            tmp_path,
            a_world(comment_body(a_checkpoint())),
            "",
            "load",
            "--repo",
            REPO,
            "--issue",
            str(ISSUE),
            "--run",
            "81",
            "--out",
            str(out),
        )
        assert stored.exit_code == 1
        assert "AGENT_APP_LOGIN" in stored.stderr
        assert not out.exists()

    def test_an_issue_without_checkpoint_comments_gives_exit_4(self, tmp_path: Path) -> None:
        assert load(tmp_path, a_world(), an_out(tmp_path)).exit_code == 4

    @pytest.mark.parametrize(
        ("body", "reason"),
        [
            ("<!-- agent-run-checkpoint run=81 -->\nSaved.\n\n```json\n{not json\n```\n", "json"),
            ("<!-- agent-run-checkpoint run=81 -->\nSaved.\n\nno block here\n", "json"),
            (comment_body(a_checkpoint(stage="unknown")), "stage"),
            (comment_body(a_checkpoint(starting_commit="abc")), "starting_commit"),
            (comment_body(a_checkpoint(owner="")), "owner"),
        ],
        ids=["broken-json", "no-block", "invalid-stage", "invalid-commit", "empty-owner"],
    )
    def test_an_unreadable_checkpoint_gives_exit_3_with_the_reason(
        self, tmp_path: Path, body: str, reason: str
    ) -> None:
        out = an_out(tmp_path)
        stored = load(tmp_path, a_world(body), out)
        assert stored.exit_code == 3
        assert reason in stored.stderr.lower()
        assert not out.exists()

    def test_two_comments_for_one_run_give_exit_3(self, tmp_path: Path) -> None:
        out = an_out(tmp_path)
        world = a_world(comment_body(a_checkpoint()), comment_body(a_checkpoint(stage="integrated")))
        stored = load(tmp_path, world, out)
        assert stored.exit_code == 3
        assert "81" in stored.stderr
        assert not out.exists()

    def test_an_out_inside_the_checkout_is_refused(self, tmp_path: Path) -> None:
        out = tmp_path / "checkout" / "checkpoint.json"
        stored = load(tmp_path, a_world(comment_body(a_checkpoint())), out)
        assert stored.exit_code == 1
        assert not out.exists()

    def test_a_missing_out_is_a_usage_error(self, tmp_path: Path) -> None:
        stored = run_checkpoint(
            tmp_path,
            a_world(comment_body(a_checkpoint())),
            "load",
            "--repo",
            REPO,
            "--issue",
            str(ISSUE),
            "--run",
            "81",
        )
        assert stored.exit_code == 2
        assert "usage" in stored.stderr.lower()
