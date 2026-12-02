from __future__ import annotations

from pathlib import Path

from tests.ci.fix_test_first.helpers import (
    PASSING_TEST,
    RUNNER,
    a_repository,
    add_failing_test,
    add_fix,
    commit_files,
    git,
    red_record_path,
    run_green,
    run_red,
    run_script,
    write_red_record,
)


class TestGreenRun:
    def test_a_fix_that_makes_the_red_test_pass_is_green(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        red_commit = add_failing_test(repo)
        run_red(repo)
        fix_commit = add_fix(repo)
        result, record = run_green(repo, red_record_path(repo))
        assert result.returncode == 0, result.stderr
        assert "verdict: green" in result.stdout
        assert record is not None
        assert record["verdict"] == "green"
        assert record["red_commit"] == red_commit
        assert record["commit"] == fix_commit
        assert record["tests"] == ["tests/test_bug.py"]
        assert record["command"] == RUNNER
        assert record["exit_code"] == 0
        assert isinstance(record["reason"], str)
        assert isinstance(record["started_at"], str)
        assert isinstance(record["finished_at"], str)
        assert isinstance(record["log"], str)

    def test_a_fix_that_leaves_the_test_failing_is_still_red(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        add_fix(repo, {"app.py": "def total(amount: int) -> int:\n    return amount + 1\n"})
        result, record = run_green(repo, red_record_path(repo))
        assert result.returncode == 0, result.stderr
        assert "verdict: still-red" in result.stdout
        assert record is not None
        assert record["verdict"] == "still-red"
        assert record["exit_code"] == 1

    def test_a_fix_commit_that_changes_the_red_test_file_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        add_fix(repo, {"tests/test_bug.py": PASSING_TEST})
        result, record = run_green(repo, red_record_path(repo))
        assert result.returncode == 0, result.stderr
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_a_red_record_whose_verdict_is_not_red_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        red_commit = add_failing_test(repo)
        add_fix(repo)
        handmade = write_red_record(repo, "not-reproduced", red_commit, ["tests/test_bug.py"])
        _, record = run_green(repo, handmade)
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_a_head_equal_to_the_red_commit_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        _, record = run_green(repo, red_record_path(repo))
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_a_head_that_does_not_descend_from_the_red_commit_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        git(repo, "checkout", "-q", "main")
        git(repo, "checkout", "-q", "-b", "other")
        commit_files(repo, {"app.py": "def total(amount: int) -> int:\n    return amount + 20\n"})
        _, record = run_green(repo, red_record_path(repo))
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_a_head_that_is_not_the_checkout_is_refused(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        fix_commit = add_fix(repo)
        commit_files(repo, {"notes.txt": "later\n"})
        _, record = run_green(repo, red_record_path(repo), head=fix_commit)
        assert record is not None
        assert record["verdict"] == "refused"
        assert record["exit_code"] is None

    def test_the_verdict_and_the_commit_are_appended_to_the_github_output(self, tmp_path: Path) -> None:
        repo = a_repository(tmp_path)
        add_failing_test(repo)
        run_red(repo)
        fix_commit = add_fix(repo)
        output = tmp_path / "github-output.txt"
        result, _ = run_script(
            repo,
            "green",
            "--red-record",
            str(red_record_path(repo)),
            "--head",
            "HEAD",
            env={"GITHUB_OUTPUT": str(output)},
        )
        assert result.returncode == 0, result.stderr
        lines = output.read_text(encoding="utf-8").splitlines()
        assert "verdict=green" in lines
        assert f"commit={fix_commit}" in lines
