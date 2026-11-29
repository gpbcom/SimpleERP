from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, Set

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT, WORKFLOWS, jobs, runs, steps, triggers, workflow, workflow_paths

NAME = "triage.yml"


class TestTriageWorkflow:
    LABELS: ClassVar[List[str]] = ["USER-FEATURE-REQUEST", "USER-REPORTED-BUG"]
    MODEL: ClassVar[str] = "claude-haiku-5-5"
    SCRIPTS: ClassVar[List[str]] = ["verdict.py", "links.py", "proposal.py"]
    TEMPLATE: ClassVar[str] = ".github/prompts/triage.md"
    FORBIDDEN_IN_RUN: ClassVar[List[str]] = ["${{ needs.", "${{ github.event", "${{ vars.", "${{ secrets."]
    FORBIDDEN_TOOLS: ClassVar[List[str]] = ["Bash", "Edit", "Write", "MultiEdit", "NotebookEdit"]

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

    def offered(self) -> Dict[str, Dict[str, JsonValue]]:
        inputs = triggers(self.reusable())["workflow_call"]["inputs"]
        assert isinstance(inputs, dict)
        return {str(key): dict(value) for key, value in inputs.items() if isinstance(value, dict)}

    def declared_outputs(self) -> Set[str]:
        outputs = triggers(self.reusable())["workflow_call"].get("outputs", {})
        assert isinstance(outputs, dict)
        return {str(key) for key in outputs}

    def passed(self) -> Dict[str, JsonValue]:
        given = self.job("agent").get("with", {})
        assert isinstance(given, dict)
        return dict(given)

    def permissions(self, name: str) -> Dict[str, JsonValue]:
        given = self.job(name).get("permissions")
        assert isinstance(given, dict), f"The {name} job must list its permissions."
        return dict(given)

    def tool_values(self) -> List[str]:
        values: List[str] = []
        for key, value in self.passed().items():
            if "tool" in key.lower():
                values.append(str(value))
        values += re.findall(r'--allowedTools\s+"([^"]*)"', str(self.passed().get("claude_args", "")))
        return values

    def step_running(self, script: str) -> Dict[str, JsonValue]:
        for step in steps(NAME, "apply"):
            if script in str(step.get("run", "")):
                return dict(step)
        raise AssertionError(f"No step of the apply job runs {script}.")

    def apply_env(self) -> str:
        return "\n".join(str(step.get("env", "")) for step in steps(NAME, "apply"))

    def test_the_only_trigger_is_an_issue_being_labelled(self) -> None:
        assert triggers(NAME) == {"issues": {"types": ["labeled"]}}

    def test_prepare_runs_only_for_the_two_request_labels_on_an_open_issue(self) -> None:
        condition = str(self.job("prepare").get("if"))
        assert "github.event.label.name" in condition
        for label in self.LABELS:
            assert label in condition
        assert "github.event.issue.state" in condition
        assert "open" in condition

    def test_a_run_per_issue_never_cancels_one_in_progress(self) -> None:
        concurrency = workflow(NAME)["concurrency"]
        assert isinstance(concurrency, dict)
        assert "github.event.issue.number" in str(concurrency["group"])
        assert concurrency["cancel-in-progress"] is False

    def test_the_jobs_are_prepare_agent_and_apply(self) -> None:
        assert list(jobs(NAME)) == ["prepare", "agent", "apply"]

    def test_agent_needs_prepare(self) -> None:
        assert self.job("agent").get("needs") in ("prepare", ["prepare"])

    def test_apply_needs_prepare_and_agent(self) -> None:
        needs = self.job("apply").get("needs")
        assert isinstance(needs, list)
        assert set(needs) == {"prepare", "agent"}

    def test_prepare_reads_the_repository_and_the_issues_only(self) -> None:
        assert self.permissions("prepare") == {"contents": "read", "issues": "read"}

    def test_prepare_builds_the_prompt_from_the_template_and_the_event_file(self) -> None:
        text = runs(NAME, "prepare")
        assert ".github/scripts/triage/prompt.py" in text
        assert f"--template {self.TEMPLATE}" in text
        assert "$GITHUB_EVENT_PATH" in text

    @pytest.mark.parametrize("output", ["prompt", "candidates"])
    def test_prepare_declares_its_outputs(self, output: str) -> None:
        outputs = self.job("prepare").get("outputs")
        assert isinstance(outputs, dict)
        assert output in outputs

    def test_agent_calls_the_reusable_agent_workflow_of_the_pipeline(self) -> None:
        assert self.job("agent").get("uses") == f"./.github/workflows/{self.reusable()}"
        assert "steps" not in self.job("agent")

    def test_agent_passes_the_prompt_prepare_wrote(self) -> None:
        assert "needs.prepare.outputs.prompt" in str(self.passed().get("prompt"))

    def test_agent_uses_the_haiku_model(self) -> None:
        named = self.passed().get("model") == self.MODEL
        flagged = f"--model {self.MODEL}" in str(self.passed().get("claude_args", ""))
        assert named or flagged

    def test_agent_works_at_low_effort_where_the_reusable_workflow_has_an_effort(self) -> None:
        for name in [key for key in self.offered() if "effort" in key]:
            assert self.passed().get(name) == "low"
        if "--effort" in str(self.passed().get("claude_args", "")):
            assert re.search(r"--effort\s+low\b", str(self.passed().get("claude_args")))

    @pytest.mark.parametrize("tool", FORBIDDEN_TOOLS)
    def test_agent_allows_no_bash_and_no_write_tool(self, tool: str) -> None:
        assert self.job("agent").get("uses") == f"./.github/workflows/{self.reusable()}"
        for value in self.tool_values():
            assert not re.search(rf"\b{tool}\b", value), value

    def test_agent_passes_only_inputs_the_reusable_workflow_declares(self) -> None:
        extra = set(self.passed()) - set(self.offered())
        assert not extra, f"The reusable workflow declares no input {sorted(extra)}."

    def test_agent_passes_every_required_input(self) -> None:
        required = {name for name, body in self.offered().items() if body.get("required") is True}
        missing = required - set(self.passed())
        assert not missing, f"The agent job does not pass {sorted(missing)}."

    def test_apply_reads_and_writes_issues_only(self) -> None:
        assert self.permissions("apply") == {"contents": "read", "issues": "write"}

    @pytest.mark.parametrize("name", ["prepare", "agent"])
    def test_no_other_job_has_a_write_scope(self, name: str) -> None:
        permissions = self.job(name).get("permissions", {})
        assert isinstance(permissions, dict)
        scopes = {key: str(value) for key, value in permissions.items() if key != "id-token"}
        assert "write" not in scopes.values()

    def test_apply_reads_the_answer_from_an_output_the_reusable_workflow_declares(self) -> None:
        used = set(re.findall(r"needs\.agent\.outputs\.(\w+)", str(self.job("apply"))))
        assert used, "The apply job reads no output of the agent job."
        assert used <= self.declared_outputs(), f"The reusable workflow declares no output {sorted(used)}."

    def test_apply_runs_verdict_links_and_proposal_in_that_order(self) -> None:
        text = runs(NAME, "apply")
        positions = [text.find(f".github/scripts/triage/{script}") for script in self.SCRIPTS]
        assert all(position != -1 for position in positions), positions
        assert positions == sorted(positions)

    def test_the_similarity_threshold_is_a_variable_defaulting_to_0_9(self) -> None:
        assert re.search(r"vars\.TRIAGE_SIMILARITY_THRESHOLD\s*\|\|\s*'0\.9'", self.apply_env())

    def test_the_triage_url_comes_from_a_variable(self) -> None:
        assert "vars.DEVOPS_TRIAGE_URL" in self.apply_env()

    def test_the_triage_token_comes_from_a_secret_on_the_proposal_step_only(self) -> None:
        step = self.step_running("proposal.py")
        assert "secrets.DEVOPS_TRIAGE_TOKEN" in str(step.get("env", ""))
        for other in steps(NAME, "apply"):
            if other != step:
                assert "DEVOPS_TRIAGE_TOKEN" not in str(other.get("env", ""))
        assert str(workflow(NAME)).count("secrets.DEVOPS_TRIAGE_TOKEN") == 1

    @pytest.mark.parametrize("expression", FORBIDDEN_IN_RUN)
    def test_no_run_holds_an_expression_values_reach_scripts_through_env(self, expression: str) -> None:
        for job in jobs(NAME):
            for step in steps(NAME, job):
                assert expression not in str(step.get("run", "")), f"{job}: {step.get('name')}"

    def test_every_script_and_the_template_the_workflow_names_exist(self) -> None:
        text = (WORKFLOWS / NAME).read_text(encoding="utf-8")
        named = set(re.findall(r"\.github/scripts/triage/\w+\.py", text))
        named |= {f".github/scripts/triage/{script}" for script in self.SCRIPTS}
        named |= {".github/scripts/triage/prompt.py", self.TEMPLATE}
        named |= set(re.findall(r"\.github/prompts/[\w.-]+", text))
        for path in sorted(named):
            assert (ROOT / path).is_file(), path
