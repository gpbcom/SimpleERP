from __future__ import annotations

import json
import subprocess
from pathlib import Path
from typing import Dict, List

import pytest
from pydantic import JsonValue

from tests.harness.workflows.helpers import PLAN, RUN, js_constant, js_function

FUNCTIONS = ("stepLine", "batchLine", "parseSteps", "verdictOf", "unreportedOf", "runSteps")


class TestBatchedSteps:
    """LV-P0-04: every fixed command of one gate runs in one runner step, each verdict still its own exit code."""

    def node(self, workflow: str, code: str) -> str:
        source = "\n".join(
            [js_constant(workflow, "EXIT_MARK"), js_constant(workflow, "STEP_MARK")]
            + [js_function(workflow, name) for name in FUNCTIONS]
        )
        result = subprocess.run(["node", "-e", f"{source}\n{code}"], capture_output=True, text=True, check=True)
        return result.stdout

    def run_batch(self, workflow: str, folder: Path, steps: List[Dict[str, JsonValue]]) -> Dict[str, JsonValue]:
        line = self.node(workflow, f"process.stdout.write(batchLine({json.dumps(str(folder))}, {json.dumps(steps)}))")
        shell = subprocess.run(["bash", "-c", line], capture_output=True, text=True, check=False)
        names = [str(s["name"]) for s in steps]
        printed = shell.stdout.splitlines()
        code = f"process.stdout.write(JSON.stringify(parseSteps({json.dumps(printed)}, {json.dumps(names)}, 0)))"
        return json.loads(self.node(workflow, code))

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_each_command_keeps_its_own_output_and_exit_code(self, workflow: str, tmp_path: Path) -> None:
        steps: List[Dict[str, JsonValue]] = [
            {"name": "first", "command": "echo one; echo two >&2"},
            {"name": "second", "command": "echo three; sh -c 'exit 3'"},
            {"name": "third", "command": "pwd"},
        ]
        found = self.run_batch(workflow, tmp_path, steps)
        assert found["first"] == {"exit_code": 0, "output": ["one", "two"]}
        assert found["second"] == {"exit_code": 3, "output": ["three"]}
        assert found["third"] == {"exit_code": 0, "output": [str(tmp_path)]}

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_a_guarded_command_runs_only_when_the_steps_it_names_passed(self, workflow: str, tmp_path: Path) -> None:
        steps: List[Dict[str, JsonValue]] = [
            {"name": "ok", "command": "true"},
            {"name": "bad", "command": "false"},
            {"name": "after_ok", "command": "echo ran", "when": ["ok"]},
            {"name": "after_bad", "command": "touch should-not-exist", "when": ["ok", "bad"]},
        ]
        found = self.run_batch(workflow, tmp_path, steps)
        assert found["after_ok"] == {"exit_code": 0, "output": ["ran"]}
        assert found["after_bad"]["exit_code"] is None
        assert not (tmp_path / "should-not-exist").exists()

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_a_command_whose_marks_are_missing_never_passes(self, workflow: str) -> None:
        lines = ["ERP_STEP=plan", "all is well"]
        code = (
            f"const s = parseSteps({json.dumps(lines)}, ['plan', 'start'], 0); "
            "process.stdout.write(JSON.stringify([verdictOf(s.plan, {exit: 0, quiet: false}).passed, "
            "verdictOf(s.start, {exit: 0, quiet: false}).passed]))"
        )
        assert json.loads(self.node(workflow, code)) == [False, False]

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    @pytest.mark.parametrize(
        "lines",
        [
            ["ERP_STEP=outline", "[1, 2]\nERP_EXIT_CODE=outline:0"],
            ["ERP_STEP=outline\n[1, 2]\nERP_EXIT_CODE=outline:0"],
        ],
    )
    def test_lines_reported_in_one_item_are_read_one_by_one(self, workflow: str, lines: List[str]) -> None:
        """Check that a step's output is kept when the runner joins it with a mark in one item (L-98).

        Args:
            workflow (str): The workflow whose parser is run.
            lines (List[str]): The items the runner reported.
        """
        code = f"process.stdout.write(JSON.stringify(parseSteps({json.dumps(lines)}, ['outline'], 0)))"
        assert json.loads(self.node(workflow, code)) == {"outline": {"exit_code": 0, "output": ["[1, 2]"]}}

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_a_quiet_check_fails_on_any_line_it_prints(self, workflow: str) -> None:
        lines = ["ERP_STEP=plan", "PLAN.md: a problem.", "ERP_EXIT_CODE=plan:0"]
        code = (
            f"const s = parseSteps({json.dumps(lines)}, ['plan'], 0); "
            "process.stdout.write(JSON.stringify(verdictOf(s.plan, {exit: 0, quiet: true})))"
        )
        assert json.loads(self.node(workflow, code)) == {
            "passed": False,
            "problems": ["PLAN.md: a problem."],
            "exit_code": 0,
        }

    def test_both_workflows_share_the_same_runner_helpers(self) -> None:
        for name in FUNCTIONS:
            assert js_function(RUN, name) == js_function(PLAN, name), name

    def run_from(self, workflow: str, folder: Path) -> subprocess.CompletedProcess[str]:
        steps = [{"name": "where", "command": "pwd"}]
        line = self.node(workflow, f"process.stdout.write(batchLine('', {json.dumps(steps)}))")
        return subprocess.run(["bash", "-c", line], cwd=folder, capture_output=True, text=True, check=False)

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_a_step_without_its_own_folder_runs_from_the_repository_root(self, workflow: str, tmp_path: Path) -> None:
        subprocess.run(["git", "init", "-q", str(tmp_path)], check=True)
        inside = tmp_path / "docs" / "tickets" / "T9.99"
        inside.mkdir(parents=True)
        shell = self.run_from(workflow, inside)
        assert shell.stdout.splitlines() == ["ERP_STEP=where", str(tmp_path), "ERP_EXIT_CODE=where:0"]

    @pytest.mark.parametrize("workflow", [RUN, PLAN])
    def test_outside_a_repository_no_step_runs(self, workflow: str, tmp_path: Path) -> None:
        shell = self.run_from(workflow, tmp_path)
        assert "ERP_STEP=where" not in shell.stdout
        assert shell.returncode != 0
