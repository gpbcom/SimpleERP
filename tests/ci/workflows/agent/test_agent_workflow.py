from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, runs, step_using, steps, triggers, with_of, workflow

NAME = "agent.yml"


class TestAgentWorkflow:
    RUNNER: ClassVar[str] = "${{ vars.AGENTS_RUNNER_SET }}"
    RUN_PERMISSIONS: ClassVar[Dict[str, str]] = {"contents": "read", "id-token": "write"}
    FORBIDDEN_GROUP_PARTS: ClassVar[List[str]] = ["github.ref", "github.run_id", "github.sha", "inputs."]

    def inputs(self) -> Dict[str, Dict[str, JsonValue]]:
        return cast(Dict[str, Dict[str, JsonValue]], triggers(NAME)["workflow_call"]["inputs"])

    def job(self, name: str) -> Dict[str, JsonValue]:
        return jobs(NAME)[name]

    def test_the_only_trigger_is_workflow_call(self) -> None:
        assert list(triggers(NAME)) == ["workflow_call"]

    @pytest.mark.parametrize("name", ["stable_prompt", "prompt"])
    def test_the_prompts_are_required_strings(self, name: str) -> None:
        assert self.inputs()[name]["type"] == "string"
        assert self.inputs()[name]["required"] is True

    @pytest.mark.parametrize(
        ("name", "kind"),
        [("model", "string"), ("max_turns", "number"), ("max_budget_usd", "number")],
    )
    def test_the_run_limits_are_required_and_have_no_default(self, name: str, kind: str) -> None:
        assert self.inputs()[name]["type"] == kind
        assert self.inputs()[name]["required"] is True
        assert "default" not in self.inputs()[name]

    def test_the_inputs_are_exactly_the_agreed_ones(self) -> None:
        expected = {
            "stable_prompt",
            "prompt",
            "model",
            "effort",
            "max_turns",
            "max_budget_usd",
            "artifact_name",
            "artifact_paths",
            "extra_allowed_tools",
            "allowed_tools",
            "ref",
            "extra_claude_args",
            "result_schema",
        }
        assert set(self.inputs()) == expected

    @pytest.mark.parametrize("name", ["artifact_name", "artifact_paths"])
    def test_the_artifact_inputs_are_optional_strings_empty_by_default(self, name: str) -> None:
        assert self.inputs()[name]["type"] == "string"
        assert self.inputs()[name]["required"] is False
        assert self.inputs()[name]["default"] == ""

    @pytest.mark.parametrize("name", ["extra_claude_args", "result_schema"])
    def test_the_bug_inputs_are_optional_strings_empty_by_default(self, name: str) -> None:
        assert self.inputs()[name]["type"] == "string"
        assert self.inputs()[name]["required"] is False
        assert self.inputs()[name]["default"] == ""

    def test_the_extra_claude_args_end_the_command_line_and_are_empty_for_every_other_caller(self) -> None:
        args = str(with_of(step_using(NAME, "run", "anthropics/claude-code-action"))["claude_args"]).strip()
        assert args.endswith("${{ inputs.extra_claude_args }}")
        assert args.count("inputs.extra_claude_args") == 1

    def test_the_result_schema_is_passed_as_json_schema_only_when_set(self) -> None:
        args = str(with_of(step_using(NAME, "run", "anthropics/claude-code-action"))["claude_args"])
        assert "inputs.result_schema != ''" in args
        assert "--json-schema" in args
        schema = next(step for step in steps(NAME, "run") if step.get("id") == "schema")
        assert schema["if"] == "inputs.result_schema != ''"

    @pytest.mark.parametrize("name", ["MASKED_COPY_MCP_URL", "MASKED_COPY_MCP_TOKEN", "MASKED_COPY_RUN"])
    def test_the_masked_copy_values_are_optional_secrets_given_to_the_agent_through_env(self, name: str) -> None:
        secrets = cast(Dict[str, Dict[str, JsonValue]], triggers(NAME)["workflow_call"]["secrets"])
        assert secrets[name]["required"] is False
        env = cast(Dict[str, str], step_using(NAME, "run", "anthropics/claude-code-action")["env"])
        assert env[name] == f"${{{{ secrets.{name} }}}}"

    def test_the_upload_comes_after_the_agent_and_runs_only_when_an_artifact_is_named(self) -> None:
        run_steps = steps(NAME, "run")
        titles = [str(step.get("name", "")) for step in run_steps]
        upload = next(step for step in run_steps if "upload-artifact@" in str(step.get("uses", "")))
        assert titles.index("Run the agent") < run_steps.index(upload)
        assert upload["if"] == "inputs.artifact_name != ''"
        assert with_of(upload)["name"] == "${{ inputs.artifact_name }}"
        assert with_of(upload)["path"] == "${{ inputs.artifact_paths }}"

    def test_the_app_private_key_is_a_required_secret(self) -> None:
        secrets = cast(Dict[str, Dict[str, JsonValue]], triggers(NAME)["workflow_call"]["secrets"])
        assert secrets["AGENTS_APP_PRIVATE_KEY"]["required"] is True

    @pytest.mark.parametrize("name", ["stop_reason", "turns", "cost_usd", "result"])
    def test_the_outputs_come_from_the_run_job(self, name: str) -> None:
        outputs = cast(Dict[str, Dict[str, str]], triggers(NAME)["workflow_call"]["outputs"])
        assert outputs[name]["value"] == f"${{{{ jobs.run.outputs.{name} }}}}"

    def test_the_workflow_can_only_read_the_contents(self) -> None:
        assert workflow(NAME)["permissions"] == {"contents": "read"}

    def test_there_are_two_jobs_run_and_report(self) -> None:
        assert set(jobs(NAME)) == {"run", "report"}

    @pytest.mark.parametrize("name", ["run", "report"])
    def test_each_job_runs_on_the_isolated_runner_set(self, name: str) -> None:
        assert self.job(name)["runs-on"] == self.RUNNER

    def test_one_run_is_active_per_repository_and_the_others_queue(self) -> None:
        concurrency = cast(Dict[str, JsonValue], self.job("run")["concurrency"])
        group = str(concurrency["group"])
        assert "github.repository" in group
        for part in self.FORBIDDEN_GROUP_PARTS:
            assert part not in group
        assert concurrency["cancel-in-progress"] is False

    def test_the_run_is_stopped_after_a_fixed_thirty_minutes(self) -> None:
        timeout = self.job("run")["timeout-minutes"]
        assert timeout == 30
        assert isinstance(timeout, int)
        assert not isinstance(timeout, bool)

    def test_the_run_job_may_read_the_contents_and_ask_for_an_identity_token(self) -> None:
        assert self.job("run")["permissions"] == self.RUN_PERMISSIONS

    def test_the_last_step_of_the_run_job_always_writes_the_run_report(self) -> None:
        last = steps(NAME, "run")[-1]
        assert last["if"] == "always()"
        assert ".github/scripts/agents/agent_run_report.py run" in str(last["run"])

    def test_the_report_job_waits_for_the_run_and_always_gives_its_verdict(self) -> None:
        report = self.job("report")
        assert report["needs"] == "run"
        assert report["if"] == "always()"
        assert ".github/scripts/agents/agent_run_report.py verdict" in runs(NAME, "report")

    @pytest.mark.parametrize("name", ["run", "report"])
    def test_values_reach_the_scripts_through_env_never_inside_a_command(self, name: str) -> None:
        assert "${{" not in runs(NAME, name)
