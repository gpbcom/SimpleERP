from __future__ import annotations

# Standard library imports
from typing import Dict, cast

# Third-party imports
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, runs, triggers, workflow

NAME = "work-contract-gate.yml"


class TestWorkContractGateWorkflow:
    def call(self) -> Dict[str, JsonValue]:
        return triggers(NAME)["workflow_call"]

    def test_the_only_trigger_is_workflow_call(self) -> None:
        assert list(triggers(NAME)) == ["workflow_call"]

    def test_the_issue_is_a_required_input(self) -> None:
        inputs = cast(Dict[str, Dict[str, JsonValue]], self.call()["inputs"])
        assert list(inputs) == ["issue"]
        assert inputs["issue"]["required"] is True

    def test_the_may_start_output_comes_from_the_gate_job(self) -> None:
        outputs = cast(Dict[str, Dict[str, JsonValue]], self.call()["outputs"])
        assert "jobs.gate.outputs" in str(outputs["may_start"]["value"])

    def test_the_workflow_has_one_job_called_gate(self) -> None:
        assert list(jobs(NAME)) == ["gate"]

    def test_the_gate_runs_the_gate_command_of_the_script(self) -> None:
        assert ".github/scripts/work_contract_github.py gate" in runs(NAME, "gate")

    def test_the_gate_job_exposes_the_may_start_output(self) -> None:
        assert "may_start" in cast(Dict[str, JsonValue], jobs(NAME)["gate"]["outputs"])

    def test_the_gate_holds_no_write_permission(self) -> None:
        permissions = jobs(NAME)["gate"].get("permissions", {})
        assert "write" not in cast(Dict[str, str], permissions).values()
        assert workflow(NAME)["permissions"] == {"contents": "read"}

    def test_the_gate_fails_when_the_script_refuses(self) -> None:
        body = jobs(NAME)["gate"]
        text = runs(NAME, "gate")
        assert "continue-on-error" not in body
        assert "|| true" not in text
        assert "set +e" not in text

    def test_the_issue_reaches_the_script_through_env(self) -> None:
        assert "${{ inputs." not in runs(NAME, "gate")
