from __future__ import annotations

from pathlib import Path

import pytest

from tests.ci.rulesets.helpers import REPO, on_github, ruleset, run_script, write_folder, write_world, writes


class TestRulesetsCheck:
    def test_matching_active_rulesets_print_nothing_and_exit_zero(self, tmp_path: Path) -> None:
        first, second = ruleset(), ruleset("protect-master")
        folder = write_folder(tmp_path, first, second)
        write_world(tmp_path, on_github(first, 1), on_github(second, 2))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert result.stdout == ""
        assert result.stderr == ""

    def test_rules_in_another_order_still_match(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset(rules=["deletion", "pull_request"]))
        write_world(tmp_path, on_github(ruleset(rules=["pull_request", "deletion"]), 1))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 0, result.stderr
        assert result.stdout == ""

    def test_a_missing_ruleset_is_reported_on_one_line(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset())
        write_world(tmp_path)
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        lines = (result.stdout + result.stderr).strip().splitlines()
        assert len(lines) == 1
        assert "protect-develop" in lines[0]
        assert "missing" in lines[0]

    def test_a_different_ruleset_is_reported_on_one_line(self, tmp_path: Path) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        write_world(tmp_path, on_github(wanted, 1, rules=[{"type": "deletion"}]))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        lines = (result.stdout + result.stderr).strip().splitlines()
        assert len(lines) == 1
        assert "protect-develop" in lines[0]
        assert "different" in lines[0]

    @pytest.mark.parametrize("enforcement", ["disabled", "evaluate"])
    def test_a_ruleset_that_is_not_active_is_reported(self, tmp_path: Path, enforcement: str) -> None:
        wanted = ruleset()
        folder = write_folder(tmp_path, wanted)
        write_world(tmp_path, on_github(wanted, 1, enforcement=enforcement))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        assert "protect-develop" in result.stdout + result.stderr
        assert "active" in result.stdout + result.stderr

    def test_one_line_is_printed_for_each_ruleset_that_fails(self, tmp_path: Path) -> None:
        good, bad, gone = ruleset(), ruleset("protect-master"), ruleset("protect-release")
        folder = write_folder(tmp_path, good, bad, gone)
        write_world(tmp_path, on_github(good, 1), on_github(bad, 2, enforcement="disabled"))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        output = result.stdout + result.stderr
        assert len(output.strip().splitlines()) == 2
        assert "protect-develop" not in output
        assert "protect-master" in output
        assert "protect-release" in output

    def test_it_makes_no_write_call(self, tmp_path: Path) -> None:
        folder = write_folder(tmp_path, ruleset(), ruleset("protect-master"))
        write_world(tmp_path, on_github(ruleset(), 1, enforcement="disabled"))
        result = run_script(tmp_path, "check", "--repo", REPO, "--folder", str(folder))
        assert result.returncode == 1
        assert writes(tmp_path) == []
