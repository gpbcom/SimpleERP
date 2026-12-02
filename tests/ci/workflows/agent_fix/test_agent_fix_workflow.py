from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, Set

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import WORKFLOWS, jobs, runs, steps, triggers, workflow, workflow_paths

NAME = "agent-fix.yml"
ORDER = ["branch", "test", "red", "fix", "green", "pull-request", "product-ticket"]


class TestAgentFixWorkflow:
    SCRIPTS: ClassVar[str] = ".github/scripts/agent_fix/"
    FORBIDDEN: ClassVar[List[str]] = [
        "gh pr merge",
        "gh pr ready",
        "automerge",
        "--remove-label",
        "gh project",
        "item-edit",
    ]
    DETERMINISTIC: ClassVar[List[str]] = ["branch", "red", "green", "pull-request", "product-ticket"]
    WRITERS: ClassVar[Dict[str, List[str]]] = {
        "contents": ["branch"],
        "pull-requests": ["pull-request"],
        "issues": ["red", "product-ticket"],
    }

    def job(self, name: str) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)[name])

    def reusable(self) -> str:
        """Return the file name of T1.04's reusable workflow, found by what it is and what it runs."""
        found: List[str] = []
        for path in workflow_paths():
            text = path.read_text(encoding="utf-8")
            if "workflow_call" in triggers(path.name) and "anthropics/claude-code-action" in text:
                found.append(path.name)
        assert len(found) == 1, f"Expected one reusable agent workflow, found {found}."
        return found[0]

    def reusable_job(self) -> Dict[str, JsonValue]:
        return dict(next(iter(jobs(self.reusable()).values())))

    def needs(self, name: str) -> Set[str]:
        given = self.job(name).get("needs", [])
        if isinstance(given, str):
            return {given}
        assert isinstance(given, list)
        return {str(item) for item in given}

    def passed(self, name: str) -> Dict[str, JsonValue]:
        given = self.job(name).get("with", {})
        assert isinstance(given, dict)
        return dict(given)

    def permissions(self, name: str) -> Dict[str, JsonValue]:
        given = self.job(name).get("permissions", {})
        assert isinstance(given, dict), f"{name}: permissions must be a mapping."
        return dict(given)

    def artifact_names(self, name: str, action: str) -> List[JsonValue]:
        names: List[JsonValue] = []
        for step in steps(NAME, name):
            given = step.get("with")
            if str(step.get("uses", "")).startswith(action + "@") and isinstance(given, dict):
                names.append(given.get("name"))
        return names

    @pytest.mark.parametrize("trigger", ["workflow_call", "workflow_dispatch"])
    @pytest.mark.parametrize("field", ["issue", "cause"])
    def test_both_triggers_require_the_issue_and_the_cause(self, trigger: str, field: str) -> None:
        given = triggers(NAME)[trigger]["inputs"]
        assert isinstance(given, dict)
        assert field in given
        assert dict(given[field])["required"] is True

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(NAME).get("permissions") == {"contents": "read"}

    def test_the_jobs_run_in_order_each_needing_the_one_before(self) -> None:
        assert list(jobs(NAME)) == ORDER
        for index, name in enumerate(ORDER[1:]):
            previous = ORDER[index]
            assert previous in self.needs(name), f"{name} does not need {previous}."

    @pytest.mark.parametrize("name", ["test", "fix"])
    def test_the_agent_jobs_call_the_reusable_agent_workflow(self, name: str) -> None:
        assert self.job(name).get("uses") == f"./.github/workflows/{self.reusable()}"
        assert "claude-code-action" in (WORKFLOWS / self.reusable()).read_text(encoding="utf-8")

    @pytest.mark.parametrize("name", ["test", "fix"])
    @pytest.mark.parametrize("command", ["git add", "git commit", "git push"])
    def test_the_agent_jobs_may_commit_and_push_on_the_fix_branch(self, name: str, command: str) -> None:
        assert f"Bash({command}:*)" in str(self.passed(name).get("extra_allowed_tools", ""))

    @pytest.mark.parametrize("name", ["red", "green"])
    def test_every_checkout_drops_its_credentials(self, name: str) -> None:
        checkouts = [step for step in steps(NAME, name) if str(step.get("uses", "")).startswith("actions/checkout@")]
        assert checkouts
        for step in checkouts:
            given = step.get("with")
            assert isinstance(given, dict)
            assert given.get("persist-credentials") is False
            assert "token" not in given

    def test_red_creates_its_app_token_after_the_step_that_runs_the_tests(self) -> None:
        listed = steps(NAME, "red")
        ran = next(i for i, step in enumerate(listed) if step.get("id") == "red")
        made = [
            i
            for i, step in enumerate(listed)
            if str(step.get("uses", "")).startswith("actions/create-github-app-token@")
        ]
        assert made
        assert all(index > ran for index in made)

    @pytest.mark.parametrize("name", ["test", "fix"])
    def test_the_agent_prompts_name_the_branch(self, name: str) -> None:
        prompt = str(self.passed(name).get("prompt", ""))
        assert "branch" in prompt.lower()
        assert "needs.branch.outputs" in prompt

    def test_the_test_prompt_says_only_test_files_are_written(self) -> None:
        assert "only test files" in str(self.passed("test").get("prompt", "")).lower()

    def test_the_fix_prompt_says_the_red_test_files_are_not_changed(self) -> None:
        prompt = str(self.passed("fix").get("prompt", "")).lower()
        assert "red test" in prompt
        assert any(phrase in prompt for phrase in ["not change", "never change", "do not modify"])

    def test_red_runs_the_red_script_and_uploads_the_red_run(self) -> None:
        assert f"{self.SCRIPTS}fix_test_first.py red" in runs(NAME, "red")
        assert self.artifact_names("red", "actions/upload-artifact") == ["red-run"]

    def test_red_exposes_the_verdict_and_the_commit(self) -> None:
        outputs = self.job("red").get("outputs")
        assert isinstance(outputs, dict)
        assert {"verdict", "commit"} <= set(outputs)

    def test_fix_runs_only_when_the_red_verdict_is_red(self) -> None:
        assert "needs.red.outputs.verdict == 'red'" in str(self.job("fix").get("if"))

    def test_a_verdict_that_is_not_red_comments_that_the_bug_was_not_reproduced(self) -> None:
        commenting = [
            step
            for step in steps(NAME, "red")
            if "!= 'red'" in str(step.get("if", "")) and "comment" in str(step.get("run", ""))
        ]
        assert commenting, "No step of red comments when the verdict is not red."
        text = str(commenting[0]["run"]).lower()
        assert "not reproduced" in text
        assert "no fix" in text

    def test_green_runs_the_green_script_with_the_red_record_and_uploads_the_green_run(self) -> None:
        assert f"{self.SCRIPTS}fix_test_first.py green" in runs(NAME, "green")
        assert "red-run" in self.artifact_names("green", "actions/download-artifact")
        assert self.artifact_names("green", "actions/upload-artifact") == ["green-run"]

    def test_the_pull_request_opens_only_on_a_green_verdict(self) -> None:
        condition = str(self.job("pull-request").get("if"))
        assert "verdict" in condition
        assert "'green'" in condition
        assert f"{self.SCRIPTS}fix_pull_request.py open" in runs(NAME, "pull-request")

    def test_branch_runs_the_branch_script(self) -> None:
        assert f"{self.SCRIPTS}fix_pull_request.py branch" in runs(NAME, "branch")

    def test_the_product_ticket_is_made_with_the_pull_request_number(self) -> None:
        assert f"{self.SCRIPTS}product_ticket.py" in runs(NAME, "product-ticket")
        given = runs(NAME, "product-ticket") + str(self.job("product-ticket"))
        assert "needs.pull-request.outputs" in given

    @pytest.mark.parametrize("name", ORDER)
    @pytest.mark.parametrize("forbidden", FORBIDDEN)
    def test_no_run_merges_readies_labels_or_moves_a_card(self, name: str, forbidden: str) -> None:
        assert forbidden not in runs(NAME, name)

    @pytest.mark.parametrize("scope", ["contents", "pull-requests", "issues"])
    def test_a_write_scope_is_held_by_its_jobs_only(self, scope: str) -> None:
        holders = [name for name in ORDER if self.permissions(name).get(scope) == "write"]
        assert holders == self.WRITERS[scope]

    @pytest.mark.parametrize("name", ["test", "fix"])
    def test_the_agent_jobs_pass_the_permissions_the_reusable_workflow_declares(self, name: str) -> None:
        assert self.job(name).get("permissions") == self.reusable_job().get("permissions")

    @pytest.mark.parametrize("name", DETERMINISTIC)
    def test_every_deterministic_job_runs_on_the_isolated_runners(self, name: str) -> None:
        assert self.job(name).get("runs-on") == self.reusable_job().get("runs-on")
