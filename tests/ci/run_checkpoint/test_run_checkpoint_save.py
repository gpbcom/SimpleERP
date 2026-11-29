from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import Dict, List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.run_checkpoint.helpers import (
    ISSUE,
    REPO,
    a_checkpoint,
    a_commit,
    a_planted_world,
    a_world,
    comment_body,
    run_checkpoint,
    run_checkpoint_as,
    write_checkpoint,
)
from tests.ci.run_checkpoint.stored import Stored


def save(tmp_path: Path, world: Dict[str, JsonValue], checkpoint: Dict[str, JsonValue], repo: str = REPO) -> Stored:
    file = write_checkpoint(tmp_path, checkpoint)
    return run_checkpoint(tmp_path, world, "save", "--repo", repo, "--issue", str(ISSUE), "--file", str(file))


def metrics(**changes: float) -> Dict[str, JsonValue]:
    base: Dict[str, JsonValue] = {
        "elapsed_s": 1800,
        "ai_cost_usd": 4.1,
        "repair_cycles": 1,
        "maintainer_interventions": 0,
    }
    base.update(changes)
    return base


def branches(*backend: str) -> List[JsonValue]:
    return [
        {"role": "backend-engineer", "branch": "agent/81/backend", "commits": list(backend)},
        {"role": "test-engineer", "branch": "agent/81/tests", "commits": [a_commit("d")]},
    ]


class TestRunCheckpointSave:
    def test_a_first_save_posts_one_comment_with_the_marker_and_the_json(self, tmp_path: Path) -> None:
        stored = save(tmp_path, a_world(), a_checkpoint())
        assert stored.exit_code == 0, stored.stderr
        assert len(stored.posts) == 1
        assert stored.patches == []
        assert len(stored.checkpoint_comments) == 1
        body = str(stored.checkpoint_comments[0]["body"])
        assert body.splitlines()[0] == "<!-- agent-run-checkpoint run=81 -->"
        assert "```json" in body
        saved = stored.checkpoint("81")
        assert saved is not None
        assert saved["starting_commit"] == a_commit("a")
        assert saved["worker_branches"] == a_checkpoint()["worker_branches"]

    def test_the_comment_is_written_with_the_documented_gh_calls(self, tmp_path: Path) -> None:
        stored = save(tmp_path, a_world(), a_checkpoint())
        listing = ["api", f"repos/{REPO}/issues/{ISSUE}/comments?per_page=100", "--paginate", "--jq"]
        assert stored.calls[0][:4] == listing
        assert stored.posts[0][:4] == ["api", "-X", "POST", f"repos/{REPO}/issues/{ISSUE}/comments"]

    def test_a_second_save_of_the_same_run_edits_that_comment_in_place(self, tmp_path: Path) -> None:
        first = save(tmp_path, a_world(), a_checkpoint())
        second = save(tmp_path, first.world, a_checkpoint(stage="integrated", candidate_commit=a_commit("e")))
        assert second.exit_code == 0, second.stderr
        assert second.posts == []
        assert len(second.patches) == 1
        assert len(second.checkpoint_comments) == 1
        saved = second.checkpoint("81")
        assert saved is not None
        assert saved["stage"] == "integrated"

    def test_another_run_gets_its_own_comment(self, tmp_path: Path) -> None:
        first = save(tmp_path, a_world(), a_checkpoint())
        second = save(tmp_path, first.world, a_checkpoint(run="82"))
        assert second.exit_code == 0, second.stderr
        assert len(second.posts) == 1
        assert len(second.checkpoint_comments) == 2
        assert second.checkpoint("81") is not None
        assert second.checkpoint("82") is not None

    def test_saved_at_is_set_by_the_script(self, tmp_path: Path) -> None:
        stored = save(tmp_path, a_world(), a_checkpoint())
        saved = stored.checkpoint("81")
        assert saved is not None
        value = str(saved["saved_at"])
        assert re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z", value)
        assert value != "2000-01-01T00:00:00Z"

    @pytest.mark.parametrize(
        "changes",
        [
            {"starting_commit": "abc123"},
            {"starting_commit": "A" * 40},
            {"stage": "unknown"},
            {"state": "unknown"},
            {"stop_cause": "unknown"},
            {"metrics": metrics(elapsed_s=-1)},
            {"metrics": metrics(ai_cost_usd=-0.5)},
            {"metrics": {**metrics(), "repair_cycles": True}},
            {"owner": ""},
            {"repository": "someone/else"},
        ],
        ids=[
            "short-commit",
            "uppercase-commit",
            "unknown-stage",
            "unknown-state",
            "unknown-stop-cause",
            "negative-elapsed",
            "negative-cost",
            "bool-metric",
            "empty-owner",
            "other-repository",
        ],
    )
    def test_invalid_values_are_refused_before_any_call(self, tmp_path: Path, changes: Dict[str, JsonValue]) -> None:
        stored = save(tmp_path, a_world(), a_checkpoint(**changes))
        assert stored.exit_code == 1
        assert stored.calls == []

    @pytest.mark.parametrize(
        ("stored_changes", "new_changes"),
        [
            ({}, {"starting_commit": a_commit("f")}),
            ({}, {"worker_branches": branches()}),
            ({}, {"worker_branches": branches(a_commit("b"))}),
            ({}, {"worker_branches": branches(a_commit("b"), a_commit("c"))[:1]}),
            ({"draft_pull_request": 57}, {"draft_pull_request": 58}),
            ({"draft_pull_request": 57}, {"draft_pull_request": None}),
            ({}, {"metrics": metrics(elapsed_s=1000)}),
            ({}, {"metrics": metrics(ai_cost_usd=1.0)}),
            ({}, {"metrics": metrics(repair_cycles=0)}),
            ({"metrics": metrics(maintainer_interventions=2)}, {"metrics": metrics(maintainer_interventions=1)}),
            ({"state": "finished"}, {"stage": "integrated"}),
            ({"state": "abandoned"}, {"stage": "integrated"}),
        ],
        ids=[
            "starting-commit-changes",
            "worker-commits-disappear",
            "one-worker-commit-disappears",
            "worker-branch-disappears",
            "second-pull-request",
            "pull-request-removed",
            "elapsed-decreases",
            "cost-decreases",
            "repair-cycles-decrease",
            "interventions-decrease",
            "finished-run",
            "abandoned-run",
        ],
    )
    def test_a_save_that_loses_or_rewrites_recorded_work_is_refused(
        self, tmp_path: Path, stored_changes: Dict[str, JsonValue], new_changes: Dict[str, JsonValue]
    ) -> None:
        world = a_world(comment_body(a_checkpoint(**stored_changes)))
        stored = save(tmp_path, world, a_checkpoint(**new_changes))
        assert stored.exit_code == 1
        assert stored.writes == []
        assert stored.checkpoint("81") == a_checkpoint(**stored_changes)

    def test_a_save_that_adds_work_is_accepted(self, tmp_path: Path) -> None:
        world = a_world(comment_body(a_checkpoint()))
        extra = {"role": "frontend-engineer", "branch": "agent/81/front", "commits": []}
        grown = a_checkpoint(
            metrics=metrics(elapsed_s=2400, ai_cost_usd=6.0, repair_cycles=2),
            stage="integrated",
            worker_branches=[*branches(a_commit("b"), a_commit("c"), a_commit("e")), extra],
        )
        stored = save(tmp_path, world, grown)
        assert stored.exit_code == 0, stored.stderr
        assert len(stored.patches) == 1

    @pytest.mark.parametrize("stage", ["started", "workers_done", "integrated", "verified", "pull_request_open"])
    def test_every_stage_is_saved(self, tmp_path: Path, stage: str) -> None:
        stored = save(tmp_path, a_world(), a_checkpoint(stage=stage))
        assert stored.exit_code == 0, stored.stderr

    @pytest.mark.parametrize("first_save", [True, False], ids=["post", "patch"])
    def test_a_save_leaves_the_checkout_untouched(self, tmp_path: Path, first_save: bool) -> None:
        world = a_world() if first_save else a_world(comment_body(a_checkpoint()))
        stored = save(tmp_path, world, a_checkpoint(stage="integrated"))
        assert stored.exit_code == 0, stored.stderr
        assert stored.git_untouched
        assert stored.git_before["head"] == stored.git_after["head"]
        assert not (tmp_path / "checkout" / "checkpoint.json").exists()

    def test_the_comment_of_another_run_is_not_edited(self, tmp_path: Path) -> None:
        other = comment_body(a_checkpoint(run="82"))
        stored = save(tmp_path, a_world(other), a_checkpoint())
        assert stored.exit_code == 0, stored.stderr
        assert stored.patches == []
        assert stored.checkpoint("82") == a_checkpoint(run="82")

    def test_a_comment_planted_by_another_user_is_never_edited(self, tmp_path: Path) -> None:
        planted = comment_body(a_checkpoint(stage="verified"))
        stored = save(tmp_path, a_planted_world(planted), a_checkpoint())
        assert stored.exit_code == 0, stored.stderr
        assert stored.patches == []
        assert len(stored.posts) == 1
        assert [c["body"] for c in stored.comments if c["id"] == 50] == [planted]

    def test_a_save_without_the_app_login_is_refused_before_any_write(self, tmp_path: Path) -> None:
        file = write_checkpoint(tmp_path, a_checkpoint())
        stored = run_checkpoint_as(
            tmp_path, a_world(), "", "save", "--repo", REPO, "--issue", str(ISSUE), "--file", str(file)
        )
        assert stored.exit_code == 1
        assert "AGENT_APP_LOGIN" in stored.stderr
        assert stored.posts == []
        assert stored.patches == []

    def test_a_missing_file_is_a_usage_error(self, tmp_path: Path) -> None:
        stored = run_checkpoint(tmp_path, a_world(), "save", "--repo", REPO, "--issue", str(ISSUE))
        assert stored.exit_code == 2
        assert "usage" in stored.stderr.lower()
        assert stored.calls == []

    def test_an_unreadable_file_is_not_saved(self, tmp_path: Path) -> None:
        folder = tmp_path / "input"
        folder.mkdir()
        broken = folder / "checkpoint.json"
        broken.write_text("{not json", encoding="utf-8")
        stored = run_checkpoint(
            tmp_path, a_world(), "save", "--repo", REPO, "--issue", str(ISSUE), "--file", str(broken)
        )
        assert stored.exit_code in (1, 3)
        assert stored.writes == []
