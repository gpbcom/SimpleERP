from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.resume_run.helpers import (
    INTEGRATION_BRANCH,
    WORKER_BRANCHES,
    a_checkpoint,
    a_run_checkout,
    outputs,
    run_resume,
)
from tests.harness.ticket_tree.helpers import git


class TestResumeRun:
    def test_a_run_interrupted_after_the_integration_resumes_at_the_verification(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run, stage="integrated"))
        assert result.returncode == 0, result.stderr
        assert outputs(result)["resume_at"] == "verification"
        assert outputs(result)["candidate_commit"] == run["candidate"]
        for role, branch in WORKER_BRANCHES.items():
            head = git(Path(run["clone"]), "rev-parse", f"origin/{branch}")
            for number in (1, 2):
                git(Path(run["clone"]), "merge-base", "--is-ancestor", run[f"{role}-{number}"], head)

    def test_a_checkpoint_naming_a_draft_pull_request_prints_its_number(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        checkpoint = a_checkpoint(run, stage="pull_request_open", draft_pull_request=57)
        result = run_resume(tmp_path, Path(run["clone"]), checkpoint)
        assert result.returncode == 0, result.stderr
        assert "pull_request=57" in result.stdout.splitlines()

    def test_a_checkpoint_without_a_draft_pull_request_prints_an_empty_number(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run, stage="integrated"))
        assert "pull_request=" in result.stdout.splitlines()

    @pytest.mark.parametrize(
        ("stage", "resume_at"),
        [
            ("started", "workers"),
            ("workers_done", "integration"),
            ("integrated", "verification"),
            ("pull_request_open", "pull_request"),
        ],
    )
    def test_each_stage_resumes_at_the_next_one(self, tmp_path: Path, stage: str, resume_at: str) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run, stage=stage))
        assert result.returncode == 0, result.stderr
        assert outputs(result)["resume_at"] == resume_at

    def test_a_verified_commit_that_is_the_integration_head_resumes_at_the_pull_request(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        checkpoint = a_checkpoint(run, stage="verified", verified_commit=run["candidate"])
        result = run_resume(tmp_path, Path(run["clone"]), checkpoint)
        assert result.returncode == 0, result.stderr
        assert outputs(result)["resume_at"] == "pull_request"

    def test_a_verified_commit_that_is_no_longer_the_integration_head_resumes_at_the_verification(
        self, tmp_path: Path
    ) -> None:
        run = a_run_checkout(tmp_path)
        clone = Path(run["clone"])
        git(clone, "checkout", "-q", "-b", "moving", f"origin/{INTEGRATION_BRANCH}")
        (clone / "late.txt").write_text("late\n", encoding="utf-8")
        git(clone, "add", "-A")
        git(clone, "commit", "-q", "-m", "a later commit")
        git(clone, "push", "-q", "origin", f"moving:{INTEGRATION_BRANCH}")
        git(clone, "checkout", "-q", "main")
        git(clone, "branch", "-q", "-D", "moving")
        git(clone, "fetch", "-q", "origin")
        checkpoint = a_checkpoint(run, stage="verified", verified_commit=run["candidate"])
        result = run_resume(tmp_path, clone, checkpoint)
        assert result.returncode == 0, result.stderr
        assert outputs(result)["resume_at"] == "verification"

    def test_an_active_checkpoint_left_by_a_lost_runner_resumes(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run, stage="workers_done", state="active"))
        assert result.returncode == 0, result.stderr
        assert outputs(result)["resume_at"] == "integration"
