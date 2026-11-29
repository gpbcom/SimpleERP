from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import WORKFLOWS, jobs, runs, steps, triggers, workflow, workflow_paths

NAME = "specs-feature.yml"


class TestSpecsFeatureWorkflow:
    MARKER: ClassVar[str] = "<!-- erp:specs-feature-draft -->"
    KEYS: ClassVar[List[str]] = ["title", "summary", "tickets", "delivers", "where", "done_when"]
    SCRIPT: ClassVar[str] = "python3 .github/scripts/specs/specs_feature.py"
    FLAGS: ClassVar[List[str]] = ["--repo", "--pr", "--author"]
    FORBIDDEN_TRIGGERS: ClassVar[List[str]] = [
        "issues",
        "issue_comment",
        "label",
        "labeled",
        "unlabeled",
        "projects_v2_item",
        "pull_request",
        "pull_request_target",
        "workflow_dispatch",
        "push",
        "schedule",
    ]
    CONDITIONS: ClassVar[List[str]] = [
        "github.event.review.state == 'approved'",
        "startsWith(github.event.pull_request.head.ref, 'feature/specs-')",
        "github.event.pull_request.head.repo.full_name == github.repository",
        "github.event.pull_request.user.login == vars.AGENTS_APP_LOGIN",
        'contains(fromJSON(\'["OWNER","MEMBER","COLLABORATOR"]\'), github.event.review.author_association)',
    ]
    FORBIDDEN_TEXT: ClassVar[List[str]] = ["gh pr merge", "automerge", "--remove-label", "--approve"]

    def text(self) -> str:
        return (WORKFLOWS / NAME).read_text(encoding="utf-8")

    def reusable(self) -> str:
        """Return the file name of the local reusable agent workflow, found as task K03 finds it."""
        found: List[str] = []
        for path in workflow_paths():
            if path.name == NAME:
                continue
            if "workflow_call" in triggers(path.name) and any(
                str(step.get("uses", "")).startswith("anthropics/claude-code-action@")
                for job in jobs(path.name)
                for step in steps(path.name, job)
            ):
                found.append(path.name)
        assert len(found) == 1, f"Expected one reusable agent workflow, found {found}."
        return found[0]

    def draft(self) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)["draft"])

    def create(self) -> Dict[str, JsonValue]:
        return dict(jobs(NAME)["create"])

    def given(self) -> Dict[str, JsonValue]:
        value = self.draft().get("with", {})
        assert isinstance(value, dict)
        return dict(value)

    def prompt(self) -> str:
        return "\n".join(str(self.given().get(key, "")) for key in ("stable_prompt", "prompt"))

    def needs(self, job: Dict[str, JsonValue]) -> List[str]:
        value = job.get("needs", [])
        if isinstance(value, str):
            return [value]
        return [str(item) for item in value] if isinstance(value, list) else []

    def test_the_workflow_file_exists(self) -> None:
        assert (WORKFLOWS / NAME).is_file()

    def test_the_only_trigger_is_a_submitted_pull_request_review(self) -> None:
        on = triggers(NAME)
        assert list(on) == ["pull_request_review"]
        assert on["pull_request_review"] == {"types": ["submitted"]}

    @pytest.mark.parametrize("trigger", FORBIDDEN_TRIGGERS)
    def test_no_other_trigger_can_start_it(self, trigger: str) -> None:
        assert trigger not in triggers(NAME)

    def test_the_workflow_level_permissions_are_read_only(self) -> None:
        assert workflow(NAME).get("permissions") == {"contents": "read"}

    def test_the_workflow_has_a_draft_job_and_a_create_job(self) -> None:
        assert set(jobs(NAME)) == {"draft", "create"}

    @pytest.mark.parametrize("condition", CONDITIONS)
    def test_the_draft_job_runs_only_when_every_condition_holds(self, condition: str) -> None:
        assert condition in str(self.draft().get("if", ""))

    def test_the_draft_job_calls_the_reusable_agent_workflow(self) -> None:
        assert self.draft().get("uses") == f"./.github/workflows/{self.reusable()}"
        assert "steps" not in self.draft()

    def test_the_draft_job_passes_only_inputs_the_reusable_workflow_offers(self) -> None:
        offered = triggers(self.reusable())["workflow_call"]["inputs"]
        assert isinstance(offered, dict)
        extra = set(self.given()) - set(offered)
        assert not extra, f"The reusable workflow offers no input {sorted(extra)}."

    def test_the_draft_job_passes_the_secret_the_reusable_workflow_requires(self) -> None:
        secrets = self.draft().get("secrets")
        assert isinstance(secrets, dict)
        assert "AGENTS_APP_PRIVATE_KEY" in secrets

    def test_the_prompt_holds_the_draft_marker(self) -> None:
        assert self.MARKER in self.prompt()

    @pytest.mark.parametrize("key", KEYS)
    def test_the_prompt_names_each_key_of_the_draft(self, key: str) -> None:
        assert re.search(rf"\b{key}\b", self.prompt())

    def test_the_create_job_needs_the_draft_job(self) -> None:
        assert "draft" in self.needs(self.create())

    def test_the_create_job_grants_issues_write(self) -> None:
        permissions = self.create().get("permissions")
        assert isinstance(permissions, dict)
        assert permissions.get("issues") == "write"

    def test_the_create_job_runs_the_specs_feature_script_once(self) -> None:
        commands = [str(step["run"]) for step in steps(NAME, "create") if self.SCRIPT in str(step.get("run", ""))]
        assert len(commands) == 1

    @pytest.mark.parametrize("flag", FLAGS)
    def test_the_script_is_given_each_flag(self, flag: str) -> None:
        assert flag in runs(NAME, "create")

    @pytest.mark.parametrize("flag", FLAGS)
    def test_each_flag_value_comes_from_the_environment(self, flag: str) -> None:
        assert re.search(rf'{flag}\s+"?\$\{{?[A-Z_]+\}}?"?', runs(NAME, "create"))

    def test_the_run_step_receives_its_values_through_env(self) -> None:
        step = next(item for item in steps(NAME, "create") if self.SCRIPT in str(item.get("run", "")))
        env = step.get("env")
        assert isinstance(env, dict)
        assert len(env) >= len(self.FLAGS)

    def test_no_run_script_interpolates_an_expression(self) -> None:
        for job in jobs(NAME):
            assert "${{" not in runs(NAME, job), job

    @pytest.mark.parametrize("text", FORBIDDEN_TEXT)
    def test_the_file_holds_no_merge_approve_or_label_removal(self, text: str) -> None:
        assert text not in self.text()

    def test_the_file_never_deletes_the_approval_label(self) -> None:
        text = self.text()
        assert not ("labels/needs-maintainer-approval" in text and "-X DELETE" in text)
