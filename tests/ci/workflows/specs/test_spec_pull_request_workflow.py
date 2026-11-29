from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT, jobs, runs, steps, triggers, workflow


class TestSpecPullRequestWorkflow:
    NAME: ClassVar[str] = "spec-pull-request.yml"
    REUSABLE: ClassVar[str] = "./.github/workflows/agent.yml"
    SCRIPT: ClassVar[str] = "python3 .github/scripts/specs/spec_pull_request.py"

    def text(self) -> str:
        return (ROOT / ".github" / "workflows" / self.NAME).read_text(encoding="utf-8")

    def needs(self, job: str) -> List[str]:
        value = jobs(self.NAME)[job].get("needs")
        if isinstance(value, str):
            return [value]
        return [str(item) for item in cast(List[JsonValue], value or [])]

    def test_the_only_triggers_are_dispatch_and_call(self) -> None:
        assert sorted(triggers(self.NAME)) == ["workflow_call", "workflow_dispatch"]

    @pytest.mark.parametrize("trigger", ["workflow_dispatch", "workflow_call"])
    def test_each_trigger_requires_the_issue_input(self, trigger: str) -> None:
        inputs = cast(Dict[str, Dict[str, JsonValue]], triggers(self.NAME)[trigger]["inputs"])
        assert inputs["issue"]["required"] is True

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(self.NAME).get("permissions") == {"contents": "read"}

    def test_the_draft_job_calls_the_reusable_agent_workflow(self) -> None:
        assert jobs(self.NAME)["draft"].get("uses") == self.REUSABLE

    def test_the_draft_prompt_names_the_branch_the_folder_and_the_merge_ban(self) -> None:
        with_ = cast(Dict[str, JsonValue], jobs(self.NAME)["draft"].get("with", {}))
        prompt = str(with_.get("prompt", ""))
        assert "feature/specs-${{ inputs.issue }}" in prompt
        assert "docs/specs/" in prompt
        assert "never merge" in prompt.lower()

    def test_the_open_job_needs_the_draft_job(self) -> None:
        assert "draft" in self.needs("open")

    def test_the_open_job_runs_the_script_with_repo_issue_and_branch(self) -> None:
        script = runs(self.NAME, "open")
        assert self.SCRIPT in script
        for option in ["--repo", "--issue", "--branch"]:
            assert option in script

    def test_the_open_job_has_a_push_step_then_the_script_step(self) -> None:
        assert len([step for step in steps(self.NAME, "open") if "run" in step]) == 2

    def test_the_draft_job_hands_off_docs_specs_as_an_artifact(self) -> None:
        with_ = cast(Dict[str, JsonValue], jobs(self.NAME)["draft"].get("with", {}))
        assert with_.get("artifact_name") == "spec-changes"
        assert with_.get("artifact_paths") == "docs/specs/"
        assert "extra_allowed_tools" not in with_

    def test_the_open_job_downloads_the_artifact(self) -> None:
        downloads = [
            step
            for step in steps(self.NAME, "open")
            if str(step.get("uses", "")).startswith("actions/download-artifact@")
        ]
        assert len(downloads) == 1
        assert cast(Dict[str, JsonValue], downloads[0]["with"])["name"] == "spec-changes"

    def test_the_open_job_checks_out_the_full_history(self) -> None:
        checkout = next(
            step for step in steps(self.NAME, "open") if str(step.get("uses", "")).startswith("actions/checkout@")
        )
        assert cast(Dict[str, JsonValue], checkout["with"])["fetch-depth"] == 0

    def test_the_push_step_commits_only_docs_specs_to_the_branch(self) -> None:
        push = next(step for step in steps(self.NAME, "open") if "git push" in str(step.get("run", "")))
        run = str(push["run"])
        assert 'git checkout -B "$BRANCH" origin/develop' in run
        assert "git add -- docs/specs/" in run
        assert "-- docs/specs/" in run.split("commit", 1)[1]
        assert "${{" not in run
        assert isinstance(push.get("env"), dict)

    def test_only_the_open_job_token_may_write_contents(self) -> None:
        token = next(
            step for step in steps(self.NAME, "open") if "create-github-app-token" in str(step.get("uses", ""))
        )
        assert cast(Dict[str, JsonValue], token["with"])["permission-contents"] == "write"
        assert jobs(self.NAME)["draft"].get("permissions") == {"contents": "read", "id-token": "write"}
        assert cast(Dict[str, JsonValue], jobs(self.NAME)["open"]["permissions"])["contents"] == "read"

    def test_the_open_job_passes_values_through_env_and_never_interpolates_inputs(self) -> None:
        assert "${{ inputs." not in runs(self.NAME, "open")
        envs = [step.get("env") for step in steps(self.NAME, "open") if "run" in step]
        assert all(isinstance(env, dict) and env for env in envs)

    def test_the_open_job_may_write_pull_requests(self) -> None:
        permissions = jobs(self.NAME)["open"].get("permissions")
        assert isinstance(permissions, dict)
        assert permissions.get("pull-requests") == "write"

    @pytest.mark.parametrize("job", ["draft", "open"])
    def test_no_job_is_granted_write_all(self, job: str) -> None:
        assert jobs(self.NAME)[job].get("permissions") != "write-all"

    @pytest.mark.parametrize("text", ["gh pr merge", "automerge", "--remove-label", "--approve"])
    def test_the_file_holds_no_merge_approval_or_label_removal(self, text: str) -> None:
        assert text not in self.text()
