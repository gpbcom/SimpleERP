from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from tests.ci.resume_run.helpers import (
    WORKER_BRANCHES,
    a_checkpoint,
    a_run_checkout,
    delete_remote_branch,
    force_push_without,
    run_resume,
)
from tests.harness.ticket_tree.helpers import git


class TestResumeRunRefusals:
    def test_a_worker_branch_force_pushed_without_a_recorded_commit_is_refused_naming_the_commit(
        self, tmp_path: Path
    ) -> None:
        run = a_run_checkout(tmp_path)
        force_push_without(run, "backend-engineer")
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run))
        assert result.returncode == 1
        assert run["backend-engineer-2"] in result.stderr
        assert "backend-engineer" in result.stderr
        assert WORKER_BRANCHES["backend-engineer"] in result.stderr

    def test_a_deleted_worker_branch_is_refused_naming_its_commits(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        delete_remote_branch(run, "test-engineer")
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run))
        assert result.returncode == 1
        assert run["test-engineer-1"] in result.stderr
        assert run["test-engineer-2"] in result.stderr
        assert WORKER_BRANCHES["test-engineer"] in result.stderr

    def test_a_candidate_commit_missing_from_the_integration_branch_is_refused(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        checkpoint = a_checkpoint(run)
        checkpoint["candidate_commit"] = "0123456789abcdef0123456789abcdef01234567"
        result = run_resume(tmp_path, Path(run["clone"]), checkpoint)
        assert result.returncode == 1
        assert "0123456789abcdef0123456789abcdef01234567" in result.stderr

    @pytest.mark.parametrize("state", ["finished", "abandoned", "queued"])
    def test_a_run_that_is_not_interrupted_is_not_resumed(self, tmp_path: Path, state: str) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), a_checkpoint(run, state=state))
        assert result.returncode == 1
        assert state in result.stderr
        assert "resume_at" not in result.stdout

    @pytest.mark.parametrize("content", ["{not json", "[]", ""])
    def test_a_broken_checkpoint_file_gives_exit_3(self, tmp_path: Path, content: str) -> None:
        run = a_run_checkout(tmp_path)
        result = run_resume(tmp_path, Path(run["clone"]), content)
        assert result.returncode == 3
        assert result.stderr.strip()

    def test_a_checkpoint_missing_a_field_gives_exit_3(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        checkpoint = a_checkpoint(run)
        del checkpoint["stage"]
        result = run_resume(tmp_path, Path(run["clone"]), checkpoint)
        assert result.returncode == 3
        assert "stage" in result.stderr

    def test_the_checkout_is_left_unchanged_by_a_refusal(self, tmp_path: Path) -> None:
        run = a_run_checkout(tmp_path)
        clone = Path(run["clone"])
        force_push_without(run, "backend-engineer")
        head = git(clone, "rev-parse", "HEAD")
        result = run_resume(tmp_path, clone, a_checkpoint(run))
        assert result.returncode == 1
        assert git(clone, "status", "--porcelain") == ""
        assert git(clone, "rev-parse", "HEAD") == head
