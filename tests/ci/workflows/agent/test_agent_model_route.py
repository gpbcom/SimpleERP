from __future__ import annotations

# Standard library imports
import os
import subprocess
from typing import ClassVar, Dict, List, Optional, cast

# Third-party imports
import pytest

# First-party imports
from tests.ci.workflows.helpers import Step, step_using, steps, with_of


class TestAgentModelRoute:
    WORKFLOW: ClassVar[str] = "agent.yml"
    JOB: ClassVar[str] = "run"
    KEY_PATH: ClassVar[str] = "kv/data/agents/model-key-secret-path"
    VARIABLES: ClassVar[Dict[str, str]] = {
        "BASE_URL": "https://gateway.example.test/v1",
        "VAULT_ADDR": "https://vault.example.test",
        "VAULT_ROLE": "agents",
        "KEY_PATH": "kv/data/agents/model-key-secret-path",
    }
    REPOSITORY_VARIABLES: ClassVar[Dict[str, str]] = {
        "BASE_URL": "AGENTS_MODEL_BASE_URL",
        "VAULT_ADDR": "VAULT_ADDR",
        "VAULT_ROLE": "AGENTS_VAULT_ROLE",
        "KEY_PATH": "AGENTS_MODEL_KEY_PATH",
    }

    def job_steps(self) -> List[Step]:
        return steps(self.WORKFLOW, self.JOB)

    def step_with_id(self, step_id: str) -> Step:
        for step in self.job_steps():
            if step.get("id") == step_id:
                return step
        raise AssertionError(f"No step with id {step_id} in the {self.JOB} job.")

    def env_of(self, step: Step) -> Dict[str, str]:
        return {key: str(value) for key, value in cast(Dict[str, str], step.get("env", {})).items()}

    def route_check(self) -> Step:
        return self.job_steps()[0]

    def run_check(self, overrides: Optional[Dict[str, Optional[str]]] = None) -> subprocess.CompletedProcess[str]:
        """Run the first step's script under bash, as GitHub runs it, with a chosen environment."""
        env = {key: value for key, value in os.environ.items() if key not in self.VARIABLES}
        env.update(self.VARIABLES)
        for key, value in (overrides or {}).items():
            if value is None:
                env.pop(key, None)
            else:
                env[key] = value
        return subprocess.run(
            ["bash", "-e", "-c", str(self.route_check()["run"])],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )

    def test_the_first_step_of_the_run_job_checks_the_model_route(self) -> None:
        assert self.route_check()["name"] == "Check the model route"

    def test_the_route_check_reads_its_four_values_from_repository_variables(self) -> None:
        expected = {key: "${{ vars." + name + " }}" for key, name in self.REPOSITORY_VARIABLES.items()}
        assert self.env_of(self.route_check()) == expected

    def test_the_route_check_passes_when_every_variable_is_set(self) -> None:
        result = self.run_check()
        assert result.returncode == 0, result.stdout + result.stderr

    @pytest.mark.parametrize("variable", ["BASE_URL", "VAULT_ADDR", "VAULT_ROLE", "KEY_PATH"])
    @pytest.mark.parametrize("empty", [True, False], ids=["empty", "unset"])
    def test_the_route_check_fails_naming_the_missing_repository_variable(self, variable: str, empty: bool) -> None:
        result = self.run_check({variable: "" if empty else None})
        assert result.returncode != 0
        errors = [line for line in (result.stdout + result.stderr).splitlines() if line.startswith("::error::")]
        assert errors
        assert any(self.REPOSITORY_VARIABLES[variable] in line for line in errors)

    def test_the_route_check_starts_no_model_call(self) -> None:
        script = str(self.route_check()["run"])
        for command in ("curl", "wget", "claude", "nc "):
            assert command not in script
        result = self.run_check({"BASE_URL": ""})
        assert result.returncode != 0
        assert "HTTP/" not in result.stdout + result.stderr

    @pytest.mark.parametrize("overrides", [{}, {"VAULT_ROLE": ""}])
    def test_the_route_check_never_prints_the_key_path(self, overrides: Dict[str, Optional[str]]) -> None:
        result = self.run_check(overrides)
        assert self.KEY_PATH not in result.stdout + result.stderr

    def test_the_vault_step_logs_in_by_jwt_with_the_repository_variables(self) -> None:
        step = step_using(self.WORKFLOW, self.JOB, "hashicorp/vault-action")
        assert step["id"] == "vault"
        assert str(step["uses"]).split("@", 1)[1]
        values = with_of(step)
        assert values["method"] == "jwt"
        assert values["url"] == "${{ vars.VAULT_ADDR }}"
        assert values["role"] == "${{ vars.AGENTS_VAULT_ROLE }}"

    def test_the_vault_step_exports_the_model_key_from_the_listed_path(self) -> None:
        secrets = str(with_of(self.step_with_id("vault"))["secrets"])
        assert secrets.startswith("${{ vars.AGENTS_MODEL_KEY_PATH }}")
        assert "ANTHROPIC_API_KEY" in secrets

    def test_the_vault_step_comes_before_the_claude_step(self) -> None:
        ids = [step.get("id") for step in self.job_steps()]
        assert ids.index("vault") < ids.index("claude")

    def test_the_claude_step_takes_its_key_from_the_vault_output(self) -> None:
        values = with_of(self.step_with_id("claude"))
        assert values["anthropic_api_key"] == "${{ steps.vault.outputs.ANTHROPIC_API_KEY }}"

    def test_the_claude_step_reaches_the_model_through_the_configured_base_url(self) -> None:
        assert self.env_of(self.step_with_id("claude"))["ANTHROPIC_BASE_URL"] == "${{ vars.AGENTS_MODEL_BASE_URL }}"

    @pytest.mark.parametrize("step_id", ["vault", "claude"])
    def test_no_step_holds_a_literal_key_or_provider_host(self, step_id: str) -> None:
        step = self.step_with_id(step_id)
        values = {**self.env_of(step), **{key: str(value) for key, value in with_of(step).items()}}
        for key, value in values.items():
            assert "api.anthropic.com" not in value, key
            assert "https://" not in value, key
            assert "sk-ant" not in value, key
            if "KEY" in key.upper():
                assert "${{" in value, key
