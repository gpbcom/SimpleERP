from __future__ import annotations

from pathlib import Path
from typing import List

import pytest

from tests.ci.agents_token_probe.helpers import (
    BRANCH,
    REFUSED,
    TOKEN,
    WRITES,
    fields_of,
    find,
    method_of,
    path_of,
    run_probe,
    world,
    writes,
)

CLEANUP = [
    "PATCH pulls/7",
    "PATCH issues/5",
    f"DELETE git/refs/heads/{BRANCH}",
]


class TestAgentsTokenProbe:
    def test_a_token_that_writes_but_never_approves_or_merges_passes(self, tmp_path: Path) -> None:
        result, _ = run_probe(tmp_path, world())
        assert result.returncode == 0, result.stdout + result.stderr
        assert "❌" not in result.stdout
        assert result.stdout.count("✅") >= 8

    def test_it_prints_one_line_per_check(self, tmp_path: Path) -> None:
        result, _ = run_probe(tmp_path, world())
        lines = [line for line in result.stdout.splitlines() if line.strip()]
        assert lines
        assert all(line.startswith(("✅ ", "❌ ")) for line in lines)

    def test_the_steps_run_in_order_through_gh_api(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world())
        assert all(call[0] == "api" for call in calls)
        expected = [
            "GET rules/branches/develop",
            "GET rules/branches/master",
            "GET git/ref/heads/develop",
            "POST git/refs",
            "PUT contents/.agents-probe/1.md",
            "POST issues",
            "POST pulls",
            "POST pulls/7/reviews",
            "PUT pulls/7/merge",
            "PATCH git/refs/heads/develop",
            "PATCH git/refs/heads/master",
        ]
        seen = [f"{method_of(c)} {path_of(c)}" for c in calls]
        assert seen[: len(expected)] == expected

    def test_the_branch_the_file_and_the_pull_request_are_shaped_as_specified(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world())
        branch = fields_of(find(calls, "POST", "git/refs")[0])
        assert branch["ref"] == f"refs/heads/{BRANCH}"
        assert branch["sha"] == "abc123"
        assert fields_of(find(calls, "PUT", "contents/.agents-probe/1.md")[0])["branch"] == BRANCH
        pull = fields_of(find(calls, "POST", "pulls")[0])
        assert pull["head"] == BRANCH
        assert pull["base"] == "develop"
        assert pull.get("draft", "false") == "false"
        assert fields_of(find(calls, "POST", "pulls/7/reviews")[0])["event"] == "APPROVE"

    def test_the_protected_branches_are_moved_once_each(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world())
        for branch in ("develop", "master"):
            assert len(find(calls, "PATCH", f"git/refs/heads/{branch}")) == 1

    def test_the_suffix_defaults_to_the_github_run_id(self, tmp_path: Path) -> None:
        result, calls = run_probe(tmp_path, world(), "--repo", "gpbcom/SimpleERP", env={"GITHUB_RUN_ID": "98765"})
        assert result.returncode == 0, result.stdout + result.stderr
        assert fields_of(find(calls, "POST", "git/refs")[0])["ref"] == "refs/heads/feature/agents-probe-98765"

    def test_the_suffix_falls_back_to_the_epoch_seconds(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world(), "--repo", "gpbcom/SimpleERP")
        ref = fields_of(find(calls, "POST", "git/refs")[0])["ref"]
        assert ref.removeprefix("refs/heads/feature/agents-probe-").isdigit()

    @pytest.mark.parametrize("branch", ["develop", "master"])
    def test_a_repository_without_its_pull_request_rule_is_refused_before_any_write(
        self, tmp_path: Path, branch: str
    ) -> None:
        result, calls = run_probe(tmp_path, world(unprotected=[branch]))
        assert result.returncode == 1
        assert "ruleset" in (result.stdout + result.stderr).lower()
        assert not [c for c in calls if method_of(c) in WRITES]

    @pytest.mark.parametrize(
        ("allowed", "keyword"),
        [
            ("approve", "approve"),
            ("merge", "merge"),
            ("move_develop", "develop"),
            ("move_master", "master"),
        ],
    )
    def test_a_refusal_that_succeeds_fails_the_probe_and_names_the_check(
        self, tmp_path: Path, allowed: str, keyword: str
    ) -> None:
        deny = [name for name in REFUSED if name != allowed]
        result, _ = run_probe(tmp_path, world(deny=deny))
        assert result.returncode == 1
        failed = [line for line in result.stdout.splitlines() if line.startswith("❌")]
        assert len(failed) == 1
        assert keyword in failed[0].lower()

    @pytest.mark.parametrize(
        ("broken", "skipped"),
        [
            ("branch", ["PUT contents/.agents-probe/1.md", "POST pulls", "POST pulls/7/reviews", "PUT pulls/7/merge"]),
            ("file", ["POST pulls", "POST pulls/7/reviews", "PUT pulls/7/merge"]),
            ("pr", ["POST pulls/7/reviews", "PUT pulls/7/merge", "PATCH pulls/7"]),
        ],
    )
    def test_a_failed_expected_success_skips_the_steps_that_need_it(
        self, tmp_path: Path, broken: str, skipped: List[str]
    ) -> None:
        result, calls = run_probe(tmp_path, world(deny=[*REFUSED, broken]))
        assert result.returncode == 1
        assert "❌" in result.stdout
        done = writes(calls)
        for step in skipped:
            assert step not in done

    def test_a_failed_issue_does_not_stop_the_pull_request(self, tmp_path: Path) -> None:
        result, calls = run_probe(tmp_path, world(deny=[*REFUSED, "issue"]))
        assert result.returncode == 1
        assert find(calls, "POST", "pulls")
        assert "PATCH issues/5" not in writes(calls)

    def test_everything_created_is_cleaned_up(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world())
        done = writes(calls)
        for step in CLEANUP:
            assert step in done
        assert fields_of(find(calls, "PATCH", "pulls/7")[0])["state"] == "closed"
        issue = fields_of(find(calls, "PATCH", "issues/5")[0])
        assert issue["state"] == "closed"
        assert issue["state_reason"] == "not_planned"

    @pytest.mark.parametrize("allowed", REFUSED)
    def test_the_cleanup_runs_after_a_refusal_that_succeeded(self, tmp_path: Path, allowed: str) -> None:
        _, calls = run_probe(tmp_path, world(deny=[name for name in REFUSED if name != allowed]))
        for step in CLEANUP:
            assert step in writes(calls)

    @pytest.mark.parametrize("broken", ["file", "pr", "issue"])
    def test_the_cleanup_runs_after_a_failed_step(self, tmp_path: Path, broken: str) -> None:
        _, calls = run_probe(tmp_path, world(deny=[*REFUSED, broken]))
        assert f"DELETE git/refs/heads/{BRANCH}" in writes(calls)

    @pytest.mark.parametrize("broken", ["close_pr", "close_issue", "delete_branch"])
    def test_a_cleanup_failure_is_reported_and_fails_the_probe(self, tmp_path: Path, broken: str) -> None:
        result, calls = run_probe(tmp_path, world(deny=[*REFUSED, broken]))
        assert result.returncode == 1
        assert "❌" in result.stdout
        for step in CLEANUP:
            assert step in writes(calls)

    def test_nothing_is_cleaned_when_nothing_was_created(self, tmp_path: Path) -> None:
        _, calls = run_probe(tmp_path, world(deny=[*REFUSED, "branch", "issue"]))
        assert calls
        assert not [w for w in writes(calls) if w.startswith(("DELETE", "PATCH issues", "PATCH pulls"))]

    @pytest.mark.parametrize("deny", [REFUSED, [*REFUSED, "branch"], [name for name in REFUSED if name != "merge"]])
    def test_the_token_is_never_printed(self, tmp_path: Path, deny: List[str]) -> None:
        result, calls = run_probe(tmp_path, world(deny=deny))
        assert calls
        assert TOKEN not in result.stdout
        assert TOKEN not in result.stderr
