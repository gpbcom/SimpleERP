from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.rulesets.helpers import (
    REPO,
    WRITE_FAILURE,
    on_github,
    read_world,
    ruleset,
    run_script,
    write_folder,
    write_world,
    writes,
)


class TestRulesetsApply:
    def test_a_ruleset_missing_from_github_is_created(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset())
        write_world(tmp_path)
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert "created protect-develop" in result.stdout
        assert len(writes(tmp_path)) == 1
        assert "POST" in writes(tmp_path)[0]
        assert f"repos/{REPO}/rulesets" in writes(tmp_path)[0]
        assert [r["name"] for r in read_world(tmp_path)] == ["protect-develop"]

    def test_a_different_ruleset_is_replaced_by_its_id(self, tmp_path: Path) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        write_world(tmp_path, on_github(wanted, 42, enforcement="disabled"))
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert "updated protect-develop" in result.stdout
        assert len(writes(tmp_path)) == 1
        assert "PUT" in writes(tmp_path)[0]
        assert f"repos/{REPO}/rulesets/42" in writes(tmp_path)[0]
        assert read_world(tmp_path)[0]["enforcement"] == "active"

    def test_an_equal_ruleset_gets_no_write(self, tmp_path: Path) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        write_world(tmp_path, on_github(wanted, 42))
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert "unchanged protect-develop" in result.stdout
        assert writes(tmp_path) == []

    def test_rules_are_compared_without_regard_to_order(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset(rules=["deletion", "pull_request"]))
        write_world(tmp_path, on_github(ruleset(rules=["pull_request", "deletion"]), 42))
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert "unchanged protect-develop" in result.stdout
        assert writes(tmp_path) == []

    def test_a_different_set_of_rules_is_replaced(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset(rules=["deletion", "pull_request"]))
        write_world(tmp_path, on_github(ruleset(rules=["deletion"]), 42))
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert "updated protect-develop" in result.stdout
        assert len(writes(tmp_path)) == 1

    def test_a_second_run_makes_no_write(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset(), ruleset("protect-master"))
        write_world(tmp_path)
        first = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert first.returncode == 0, first.stderr
        after_first = len(writes(tmp_path))
        assert after_first == 2
        second = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert second.returncode == 0, second.stderr
        assert len(writes(tmp_path)) == after_first
        assert "unchanged protect-develop" in second.stdout
        assert "unchanged protect-master" in second.stdout

    def test_a_dry_run_says_what_it_would_create_and_writes_nothing(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset())
        write_world(tmp_path)
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder), "--dry-run")
        assert result.returncode == 0, result.stderr
        assert "would create protect-develop" in result.stdout
        assert writes(tmp_path) == []
        assert read_world(tmp_path) == []

    def test_a_dry_run_says_what_it_would_update_and_writes_nothing(self, tmp_path: Path) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        write_world(tmp_path, on_github(wanted, 42, enforcement="evaluate"))
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder), "--dry-run")
        assert result.returncode == 0, result.stderr
        assert "would update protect-develop" in result.stdout
        assert writes(tmp_path) == []

    def test_a_ruleset_no_file_names_is_left_alone(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset())
        other = on_github(ruleset("someone-elses"), 7)
        write_world(tmp_path, other)
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert other in read_world(tmp_path)
        assert all("rulesets/7" not in " ".join(call) for call in writes(tmp_path))

    @pytest.mark.parametrize("present", [False, True])
    def test_a_failed_write_exits_one_naming_the_ruleset_and_quoting_github(
        self, tmp_path: Path, present: bool
    ) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        existing = [on_github(wanted, 42, enforcement="disabled")] if present else []
        write_world(tmp_path, *existing, fail_writes=True)
        result = run_script(tmp_path, "apply", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        assert "protect-develop" in result.stderr
        assert WRITE_FAILURE in result.stderr
