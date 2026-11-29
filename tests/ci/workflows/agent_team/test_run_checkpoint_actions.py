from __future__ import annotations

# Standard library imports
from typing import ClassVar, Dict, List, cast

# Third-party imports
import pytest
import yaml
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import ROOT


class TestRunCheckpointActions:
    CHECKPOINT: ClassVar[str] = ".github/actions/run-checkpoint/action.yml"
    RESUME: ClassVar[str] = ".github/actions/run-resume/action.yml"
    CHECKPOINT_INPUTS: ClassVar[List[str]] = [
        "repo",
        "issue",
        "run",
        "stage",
        "state",
        "token",
        "app-login",
        "verified-commit",
        "candidate-commit",
        "integration-branch",
        "pull-request",
        "stop-cause",
    ]
    RESUME_OUTPUTS: ClassVar[List[str]] = ["resume-at", "pull-request", "candidate-commit"]

    def text(self, path: str) -> str:
        return (ROOT / path).read_text(encoding="utf-8")

    def action(self, path: str) -> Dict[str, JsonValue]:
        data = yaml.safe_load(self.text(path))
        assert isinstance(data, dict), path
        return cast(Dict[str, JsonValue], data)

    def action_steps(self, path: str) -> List[Dict[str, JsonValue]]:
        body = cast(Dict[str, JsonValue], self.action(path)["runs"])
        return cast(List[Dict[str, JsonValue]], body["steps"])

    def run_text(self, path: str) -> str:
        return "\n".join(str(step.get("run", "")) for step in self.action_steps(path))

    def env_text(self, path: str) -> str:
        return "\n".join(str(step.get("env", "")) for step in self.action_steps(path))

    @pytest.mark.parametrize("path", [CHECKPOINT, RESUME])
    def test_each_action_is_a_composite_action(self, path: str) -> None:
        assert cast(Dict[str, JsonValue], self.action(path)["runs"])["using"] == "composite"

    @pytest.mark.parametrize("name", CHECKPOINT_INPUTS)
    def test_the_checkpoint_action_declares_each_input(self, name: str) -> None:
        assert name in cast(Dict[str, JsonValue], self.action(self.CHECKPOINT)["inputs"])

    def test_the_checkpoint_action_marks_the_run_through_its_own_path(self) -> None:
        text = self.run_text(self.CHECKPOINT)
        assert "$GITHUB_ACTION_PATH" in text
        assert "run_checkpoint.py mark" in text

    @pytest.mark.parametrize("path", [CHECKPOINT, RESUME])
    def test_no_run_interpolates_an_input(self, path: str) -> None:
        assert "${{ inputs." not in self.run_text(path)

    @pytest.mark.parametrize("path", [CHECKPOINT, RESUME])
    def test_the_inputs_go_through_env(self, path: str) -> None:
        assert "inputs." in self.env_text(path)

    @pytest.mark.parametrize("path", [CHECKPOINT, RESUME])
    def test_each_action_takes_the_app_login_and_passes_it_through_env(self, path: str) -> None:
        assert "app-login" in cast(Dict[str, JsonValue], self.action(path)["inputs"])
        assert "AGENT_APP_LOGIN: ${{ inputs.app-login }}" in self.text(path)

    @pytest.mark.parametrize("word", ["git commit", "git push"])
    def test_the_checkpoint_action_never_commits_or_pushes(self, word: str) -> None:
        assert word not in self.text(self.CHECKPOINT)

    def test_the_resume_action_loads_then_resumes_through_its_own_path(self) -> None:
        text = self.run_text(self.RESUME)
        assert "$GITHUB_ACTION_PATH" in text
        assert "run_checkpoint.py load" in text
        assert "resume_run.py" in text
        assert "--checkpoint" in text
        assert text.index("run_checkpoint.py load") < text.index("resume_run.py")

    @pytest.mark.parametrize("name", RESUME_OUTPUTS)
    def test_the_resume_action_declares_each_output(self, name: str) -> None:
        assert name in cast(Dict[str, JsonValue], self.action(self.RESUME)["outputs"])

    def test_the_resume_action_writes_its_outputs_to_the_output_file(self) -> None:
        assert "$GITHUB_OUTPUT" in self.run_text(self.RESUME)
