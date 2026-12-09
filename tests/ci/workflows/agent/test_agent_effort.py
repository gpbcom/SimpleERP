from __future__ import annotations

# Standard library imports
import re
from pathlib import Path
from typing import ClassVar, Dict, List, Tuple, cast

# Third-party imports
import pytest
from pydantic import JsonValue

# First-party imports
from tests.ci.workflows.helpers import jobs, step_using, steps, triggers, with_of, workflow_paths

NAME = "agent.yml"
JOB = "run"
CLAUDE = "anthropics/claude-code-action"
REPOSITORY = Path(__file__).resolve().parents[4]


def tkt7_tiers() -> Dict[str, str]:
    page = (REPOSITORY / "docs" / "harness" / "rules" / "tkt-7.md").read_text(encoding="utf-8")
    table = page.split("| Agent |", 1)[1].split("\n\n", 1)[0]
    tiers: Dict[str, str] = {}
    for line in table.splitlines()[2:]:
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        tiers[cells[1]] = cells[2]
    return tiers


def agent_callers() -> List[Tuple[str, str, Dict[str, JsonValue]]]:
    found: List[Tuple[str, str, Dict[str, JsonValue]]] = []
    for path in workflow_paths():
        for job_name, job in jobs(path.name).items():
            if job.get("uses") == f"./.github/workflows/{NAME}":
                found.append((path.name, job_name, cast(Dict[str, JsonValue], job.get("with", {}))))
    return found


class TestAgentEffort:
    LEVELS: ClassVar[List[str]] = ["low", "medium", "high", "xhigh", "max"]

    def test_the_effort_is_a_required_string_input_without_default(self) -> None:
        effort = cast(Dict[str, JsonValue], triggers(NAME)["workflow_call"]["inputs"]["effort"])
        assert effort["type"] == "string"
        assert effort["required"] is True
        assert "default" not in effort

    def test_the_claude_step_passes_the_effort_after_the_model(self) -> None:
        args = str(with_of(step_using(NAME, JOB, CLAUDE))["claude_args"]).splitlines()
        assert "--effort ${{ inputs.effort }}" in args
        assert args.index("--effort ${{ inputs.effort }}") == args.index("--model ${{ inputs.model }}") + 1

    def test_the_run_report_records_the_effort(self) -> None:
        report = next(step for step in steps(NAME, JOB) if step.get("id") == "report")
        assert cast(Dict[str, str], report["env"])["EFFORT"] == "${{ inputs.effort }}"
        assert '--effort "$EFFORT"' in str(report["run"])

    def test_every_caller_sets_the_effort_of_its_model_s_tkt_7_tier(self) -> None:
        tiers = tkt7_tiers()
        assert set(tiers) == {"opus", "sonnet", "haiku"}
        callers = agent_callers()
        assert len(callers) >= 10
        wrong: Dict[str, Tuple[str, str]] = {}
        for name, job, values in callers:
            model = str(values.get("model", ""))
            if model.startswith("${{"):
                continue
            tier = [alias for alias in tiers if alias in model]
            assert len(tier) == 1, f"{name} {job}: no TKT-7 tier for the model {model}"
            if values.get("effort") != tiers[tier[0]]:
                wrong[f"{name} {job}"] = (model, str(values.get("effort")))
        assert wrong == {}, f"these callers do not set the effort of their model's TKT-7 tier: {wrong}"

    @pytest.mark.parametrize("name", ["agent-check.yml"])
    def test_a_caller_that_lets_the_person_pick_the_model_lets_them_pick_the_effort(self, name: str) -> None:
        values = [values for caller, _, values in agent_callers() if caller == name]
        assert values
        assert values[0]["effort"] == "${{ inputs.effort }}"
        effort = cast(Dict[str, JsonValue], triggers(name)["workflow_dispatch"]["inputs"]["effort"])
        assert effort["type"] == "choice"
        assert effort["required"] is True
        assert effort["options"] == self.LEVELS

    def test_every_level_a_caller_sets_is_one_claude_code_accepts(self) -> None:
        levels = {str(values["effort"]) for _, _, values in agent_callers()} - {"${{ inputs.effort }}"}
        assert levels
        assert levels <= set(self.LEVELS)
        assert all(re.fullmatch(r"[a-z]+", level) for level in levels)
