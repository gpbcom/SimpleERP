from __future__ import annotations

# Standard library imports
import re
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, triggers, workflow


class TestAgentCheckWorkflow:
    NAME: ClassVar[str] = "agent-check.yml"
    CALLED: ClassVar[str] = "agent.yml"
    MODELS: ClassVar[List[str]] = ["claude-opus-5-5", "claude-sonnet-5-5", "claude-haiku-5-5"]
    OTHER_COMMANDS: ClassVar[List[str]] = [
        "git",
        "gh",
        "rm",
        "curl",
        "wget",
        "pip",
        "npm",
        "pnpm",
        "docker",
        "kubectl",
        "sudo",
        "bash",
        "sh",
        "sed",
        "make",
        "terraform",
        "helm",
    ]

    def check_job(self) -> Dict[str, JsonValue]:
        return cast(Dict[str, JsonValue], jobs(self.NAME)["check"])

    def check_with(self) -> Dict[str, JsonValue]:
        return cast(Dict[str, JsonValue], self.check_job()["with"])

    def dispatch_inputs(self) -> Dict[str, Dict[str, JsonValue]]:
        dispatch = triggers(self.NAME)["workflow_dispatch"]
        return cast(Dict[str, Dict[str, JsonValue]], dispatch["inputs"])

    def required_inputs_of_agent(self) -> List[str]:
        data = workflow(self.CALLED)
        on = cast(Dict[str, Dict[str, Dict[str, Dict[str, JsonValue]]]], data.get("on", data.get(True)))
        declared = on["workflow_call"]["inputs"]
        return sorted(key for key, body in declared.items() if body.get("required") is True)

    def prompt(self) -> str:
        return str(self.check_with()["prompt"])

    def test_the_only_trigger_is_a_manual_dispatch(self) -> None:
        assert list(triggers(self.NAME)) == ["workflow_dispatch"]

    def test_the_model_is_a_required_choice_of_the_three_build_study_models(self) -> None:
        model = self.dispatch_inputs()["model"]
        assert model["type"] == "choice"
        assert model["required"] is True
        assert model["options"] == self.MODELS

    @pytest.mark.parametrize("name", ["max_turns", "max_budget_usd"])
    def test_the_limits_are_required_numbers_with_no_default(self, name: str) -> None:
        body = self.dispatch_inputs()[name]
        assert body["type"] == "number"
        assert body["required"] is True
        assert "default" not in body

    def test_the_workflow_can_only_read_the_contents(self) -> None:
        assert workflow(self.NAME)["permissions"] == {"contents": "read"}

    def test_there_is_exactly_one_job_called_check(self) -> None:
        assert list(jobs(self.NAME)) == ["check"]

    def test_the_job_calls_the_reusable_agent_workflow(self) -> None:
        assert self.check_job()["uses"] == "./.github/workflows/agent.yml"

    def test_the_job_may_read_the_contents_and_request_an_identity_token(self) -> None:
        assert self.check_job()["permissions"] == {"contents": "read", "id-token": "write"}

    def test_the_job_gives_every_required_input_of_the_agent_workflow(self) -> None:
        required = self.required_inputs_of_agent()
        assert required
        assert set(required) <= set(self.check_with())

    @pytest.mark.parametrize("name", ["model", "max_turns", "max_budget_usd"])
    def test_the_job_passes_the_dispatch_inputs_through(self, name: str) -> None:
        assert self.check_with()[name] == "${{ inputs." + name + " }}"

    @pytest.mark.parametrize("name", ["stable_prompt", "prompt"])
    def test_the_job_gives_a_non_empty_prompt(self, name: str) -> None:
        assert str(self.check_with()[name]).strip()

    def test_the_job_maps_the_app_key_explicitly(self) -> None:
        secrets = self.check_job()["secrets"]
        assert secrets != "inherit"
        assert isinstance(secrets, dict)
        assert secrets["AGENTS_APP_PRIVATE_KEY"] == "${{ secrets.AGENTS_APP_PRIVATE_KEY }}"

    def test_the_prompt_asks_for_the_test_command_only(self) -> None:
        assert "uv run pytest" in self.prompt()

    @pytest.mark.parametrize("command", OTHER_COMMANDS)
    def test_the_prompt_asks_for_no_other_shell_command(self, command: str) -> None:
        assert not re.search(rf"(?<![\w-]){re.escape(command)}(?![\w-])", self.prompt())

    def test_the_prompt_asks_for_no_file_change(self) -> None:
        assert re.search(r"\b(do not|don't|never|no)\b[^.]*\b(change|modify|edit|write)\b", self.prompt().lower())
