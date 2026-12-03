"""Once develop moves, GitHub rebases every open pull request to develop that is behind it (TKT-25)."""

from __future__ import annotations

from typing import Dict, cast

from pydantic import JsonValue

from tests.ci.workflows.helpers import jobs, runs, steps, triggers, workflow

NAME = "rebase-branches.yml"


class TestRebaseBranchesWorkflow:
    def test_it_runs_when_automerge_ends_and_when_a_person_pushes_to_develop(self) -> None:
        on = triggers(NAME)
        assert on["workflow_run"] == {"workflows": ["automerge"], "types": ["completed"]}
        assert on["push"] == {"branches": ["develop"]}
        assert set(on) == {"workflow_run", "push"}

    def test_it_runs_only_after_a_successful_automerge_run(self) -> None:
        condition = str(jobs(NAME)["rebase"]["if"])
        assert "github.event_name == 'push'" in condition
        assert "github.event.workflow_run.conclusion == 'success'" in condition

    def test_a_newer_run_replaces_an_older_one(self) -> None:
        assert workflow(NAME)["concurrency"] == {"group": "rebase-branches", "cancel-in-progress": True}

    def test_it_pushes_with_the_person_s_token_so_that_ci_checks_the_rebased_branch(self) -> None:
        [step] = steps(NAME, "rebase")
        env = cast(Dict[str, JsonValue], step["env"])
        assert env["GH_TOKEN"] == "${{ secrets.RELEASE_TOKEN }}"
        run = runs(NAME, "rebase")
        assert 'if [ -z "$GH_TOKEN" ]' in run
        assert run.index('if [ -z "$GH_TOKEN" ]') < run.index("gh pr list")

    def test_it_rebases_and_never_merges_develop_into_the_branch(self) -> None:
        run = runs(NAME, "rebase")
        assert "updatePullRequestBranch" in run
        assert "updateMethod: REBASE" in run
        assert "expectedHeadOid: $head" in run
        assert "update-branch" not in run
        assert "git push" not in run

    def test_it_takes_only_open_pull_requests_to_develop_that_are_behind_it(self) -> None:
        run = runs(NAME, "rebase")
        assert "--base develop --state open" in run
        assert ".behind_by" in run
        assert 'if [ "$behind" = 0 ]' in run

    def test_it_leaves_drafts_forks_the_shared_ticket_branch_and_the_protected_ones(self) -> None:
        run = runs(NAME, "rebase")
        assert "(.isCrossRepository | not) and (.isDraft | not)" in run
        assert "develop|master|main|feature/tickets)" in run

    def test_a_branch_that_cannot_be_rebased_is_reported_and_the_others_go_on(self) -> None:
        run = runs(NAME, "rebase")
        assert "::warning::" in run
        assert "exit 1" not in run

    def test_it_checks_out_no_code(self) -> None:
        assert all("uses" not in step for step in steps(NAME, "rebase"))
