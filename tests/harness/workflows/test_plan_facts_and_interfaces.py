from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Dict

import pytest
from pydantic import JsonValue

from erp_harness.plans.plan_graph import PlanGraph
from tests.harness.workflows.helpers import PLAN, calls_of, js_constant, simulate, step

FACTS = "docs/tickets/T9.99/tests-evidences/planner-facts.md"
INTERFACE = "erp_demo.thing.Thing: def make(self, count: int) -> str; raises SEThingInvalidCount."
TICKET: Dict[str, JsonValue] = {"id": "T9.99", "title": "Demo", "criteria": 1, "specs": ["D438"], "assumptions": []}
PLANNED: Dict[str, JsonValue] = {
    "summary": "Two tasks.",
    "assumptions": [],
    "tasks": [
        {
            "id": "K01",
            "title": "Tests",
            "agent": "test-writer",
            "depends_on": [],
            "files": ["backend/shared/demo/tests/test_thing.py"],
            "brief": "Write the tests.",
            "done_when": "They fail.",
            "interface": INTERFACE,
        },
        {
            "id": "K02",
            "title": "Code",
            "agent": "implementer",
            "depends_on": ["K01"],
            "files": ["backend/shared/demo/src/erp_demo/thing.py"],
            "brief": "Write the code.",
            "done_when": "The tests pass.",
            "interface": INTERFACE,
        },
    ],
}
ANSWERS: Dict[str, JsonValue] = {"ticket-writer": TICKET, "planner": PLANNED}
SHAPE = '{"tasks":2,"waves":2,"widest":1,"notes":["K02: unknown dependencies dropped."]}'
LONG_BRIEF = "Write the long thing. " * 3_000
PROMPT_BUDGET_CHARS = 3_000


class TestPlanFactsAndInterfaces:
    """LV-P0-06 and LV-P0-03: the planner gets its facts ready, and pins one interface for the tests and the code."""

    def commands(self, facts_exit: int = 0, write_exit: int = 0) -> Dict[str, Dict[str, JsonValue]]:
        return {
            "tickets.py done": step([], 1),
            "plan.py write": step([SHAPE] if write_exit == 0 else ["PLAN.md: not written: a cycle."], write_exit),
            "check_ticket.py": step([]),
            "planner_facts.py": step([f"{FACTS} (0 open tickets)"], facts_exit),
            "check_plan.py": step([]),
            "ticket_refs.py check": step([]),
            "plan.py check": step([]),
        }

    def test_the_planner_reads_the_facts_the_script_wrote(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, PLAN, self.commands(), ANSWERS)
        runners = [str(c["prompt"]) for c in calls_of(ran, "runner")]
        assert any("planner_facts.py --ticket T9.99" in p and "check_ticket.py T9.99" in p for p in runners)
        planner = str(calls_of(ran, "planner")[0]["prompt"])
        assert f"Read {FACTS} first" in planner
        assert "do not search for them again" in planner
        assert ran["result"]["plannerFacts"] == FACTS

    def test_without_facts_the_planner_is_not_sent_to_a_missing_file(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, PLAN, self.commands(facts_exit=1), ANSWERS)
        assert FACTS not in str(calls_of(ran, "planner")[0]["prompt"])
        assert ran["result"]["plannerFacts"] == "not written"

    def test_the_planner_must_return_an_interface_for_every_task(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, PLAN, self.commands(), ANSWERS)
        schema = calls_of(ran, "planner")[0]["schema"]
        assert isinstance(schema, dict)
        task = schema["properties"]["tasks"]["items"]
        assert "interface" in task["required"]

    def test_no_agent_is_given_the_task_graph_which_a_command_writes(self, tmp_path: Path) -> None:
        tasks = PLANNED["tasks"]
        assert isinstance(tasks, list)
        planned = {**PLANNED, "tasks": [{**task, "brief": LONG_BRIEF} for task in tasks if isinstance(task, dict)]}
        ran = simulate(tmp_path, PLAN, self.commands(), {**ANSWERS, "planner": planned})
        calls = ran["calls"]
        assert isinstance(calls, list)
        prompts = [str(call["prompt"]) for call in calls if isinstance(call, dict) and call["agentType"] != "planner"]
        assert max(len(prompt) for prompt in prompts) < PROMPT_BUDGET_CHARS
        assert not calls_of(ran, "scribe")
        writes = [p for p in prompts if "plan.py write --ticket T9.99" in p]
        assert len(writes) == 1
        assert "check_plan.py" not in writes[0]
        assert ran["result"]["tasks"] == 2
        assert ran["result"]["waves"] == 2
        assert "K02: unknown dependencies dropped." in ran["logs"]

    def test_a_plan_that_cannot_be_written_stops_the_run_before_its_checks(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, PLAN, self.commands(write_exit=1), ANSWERS)
        assert ran["result"]["stopped"] == "plan.py write did not write PLAN.md"
        assert ran["result"]["problems"] == ["PLAN.md: not written: a cycle."]
        assert not [c for c in calls_of(ran, "runner") if "check_plan.py" in str(c["prompt"])]

    @pytest.mark.parametrize("field", PlanGraph.TEXT_FIELDS)
    def test_the_planner_schema_refuses_an_empty_text_that_check_plan_refuses(self, field: str, tmp_path: Path) -> None:
        schema = calls_of(simulate(tmp_path, PLAN, self.commands(), ANSWERS), "planner")[0]["schema"]
        assert isinstance(schema, dict)
        task = schema["properties"]["tasks"]["items"]
        assert task["properties"]["files"]["minItems"] == 1
        pattern = task["properties"][field]["pattern"]
        probe = (
            f"const p = new RegExp({json.dumps(pattern)}); "
            "process.stdout.write(JSON.stringify(['', '  ', 'x'].map(s => p.test(s))))"
        )
        found = subprocess.run(["node", "-e", probe], capture_output=True, text=True, check=True).stdout
        assert json.loads(found) == [False, False, True]
        assert js_constant(PLAN, "TEXT_PATTERN") == "const TEXT_PATTERN = '\\\\S'"

    def test_the_written_plan_is_checked_in_one_runner_step(self, tmp_path: Path) -> None:
        ran = simulate(tmp_path, PLAN, self.commands(), ANSWERS)
        checks = [str(c["prompt"]) for c in calls_of(ran, "runner") if "check_plan.py T9.99" in str(c["prompt"])]
        assert len(checks) == 1
        assert "ticket_refs.py check --ticket T9.99" in checks[0]
        assert "plan.py check --ticket T9.99" in checks[0]
        assert ran["result"]["planCheck"] == "passed"
        assert ran["result"]["checks"] == "passed"
        assert len(calls_of(ran, "runner")) == 4
