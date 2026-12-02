from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.fix_test_first.helpers import (
    BROKEN_TEST,
    FIXED_SOURCE,
    PASSING_TEST,
    RUNNER,
    a_repository,
    add_failing_test,
    commit_files,
    git,
    run_red,
    run_script,
)


class TestRedRun:
    def test_a_tests_only_commit_whose_test_fails_is_red(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        commit = add_failing_test(repo)
        result, record = run_red(repo)
        assert result.returncode == 0, result.stderr
        assert "verdict: red" in result.stdout
        assert record is not None
        assert record["verdict"] == "red"
        assert record["commit"] == commit
        assert record["base"] == git(repo, "rev-parse", "main")
        assert record["command"] == RUNNER
        assert record["exit_code"] == 1
        assert record["files"] == ["tests/test_bug.py"]
        assert record["tests"] == ["tests/test_bug.py"]
        assert isinstance(record["reason"], str)
        assert isinstance(record["started_at"], str)
        assert isinstance(record["finished_at"], str)
        assert isinstance(record["log"], str)

    def test_a_test_that_passes_before_the_fix_is_not_reproduced(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo, PASSING_TEST)
        result, record = run_red(repo)
        assert result.returncode == 0, result.stderr
        assert "verdict: not-reproduced" in result.stdout
        assert record is not None
        assert record["verdict"] == "not-reproduced"
        assert record["exit_code"] == 0

    def test_a_commit_that_also_changes_a_source_file_is_refused_and_runs_nothing(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        commit_files(repo, {"tests/test_bug.py": "def test_it() -> None:\n    assert False\n", "app.py": FIXED_SOURCE})
        result, record = run_red(repo)
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    @pytest.mark.parametrize("path", ["docs/tests_notes.py", "tests/data.txt", "tests/conftest.txt", "src/test_bug.py"])
    def test_a_changed_file_that_is_not_a_python_file_of_a_tests_folder_is_refused(
        self, tmp_path: Path, path: str
    ) -> None:
        repo = a_repository(tmp_path)
        commit_files(repo, {path: "x = 1\n"})
        _, record = run_red(repo)
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_changes_without_any_test_file_are_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        commit_files(repo, {"tests/helpers.py": "x = 1\n"})
        _, record = run_red(repo)
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_no_changed_file_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        result, record = run_red(repo)
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["files"] == []
        assert record["exit_code"] is None

    def test_a_test_with_a_collection_error_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo, BROKEN_TEST)
        result, record = run_red(repo)
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] == 2

    def test_a_head_that_is_not_the_checkout_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        first = add_failing_test(repo)
        commit_files(repo, {"tests/test_other.py": PASSING_TEST})
        _, record = run_red(repo, head=first)
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_the_verdict_and_the_commit_are_appended_to_the_github_output(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        commit = add_failing_test(repo)
        output = tmp_path / "github-output.txt"
        summary = tmp_path / "summary.md"
        result, _ = run_red(repo, env={"GITHUB_OUTPUT": str(output), "GITHUB_STEP_SUMMARY": str(summary)})
        assert result.returncode == 0, result.stderr
        lines = output.read_text(encoding="utf-8").splitlines()
        assert "verdict=red" in lines
        assert f"commit={commit}" in lines
        assert summary.read_text(encoding="utf-8").strip() != ""

    def test_an_unknown_base_is_a_usage_error(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        result, _ = run_script(repo, "red", "--base", "no-such-ref", "--head", "HEAD")
        assert result.returncode == 2
