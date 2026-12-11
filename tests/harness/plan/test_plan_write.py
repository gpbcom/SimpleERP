from __future__ import annotations

import json
import os
import re
from pathlib import Path
from typing import List

import pytest

from erp_harness.models.json_types import JsonTypes
from erp_harness.plans.commands.plan_command import PlanCommand
from erp_harness.plans.rendering.plan_page import PlanPage
from erp_harness.plans.rendering.plan_reader import PlanReader

TICKET = "T9.99"
INTERFACE = "erp_demo.thing.Thing: def make(self, count: int) -> str; raises SEThingInvalidCount."
LONG_TASKS = 26
LONG_BRIEF_CHARS = 11_000


def a_task(number: int, depends_on: List[str], brief: str = "Write it.") -> JsonTypes.Object:
    return {
        "id": f"K{number:02d}",
        "title": f"Task {number}",
        "agent": "test-writer" if number == 1 else "implementer",
        "depends_on": list(depends_on),
        "files": [f"src/thing_{number}.py"],
        "brief": brief,
        "done_when": "The tests pass.",
        "interface": "",
    }


def a_plan(tasks: List[JsonTypes.Object], summary: str = "Two tasks.") -> JsonTypes.Object:
    return {"summary": summary, "tasks": list(tasks), "assumptions": ["The planner assumed this."]}


def a_ticket(title: str = "Demo") -> JsonTypes.Object:
    return {"id": TICKET, "title": title, "criteria": 1, "specs": ["D438"], "assumptions": ["The writer assumed that."]}


class TestPlanWrite:
    @pytest.fixture(autouse=True)
    def config(self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
        folder = tmp_path / "config"
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(folder))
        return folder

    def root(self, tmp_path: Path) -> Path:
        root = tmp_path / "repo"
        (root / "docs" / "tickets" / TICKET).mkdir(parents=True, exist_ok=True)
        return root

    def record_run(
        self, tmp_path: Path, run: str, plan: JsonTypes.Object, ticket: JsonTypes.Object, age_s: int = 0
    ) -> None:
        project = (
            Path(os.environ["CLAUDE_CONFIG_DIR"]) / "projects" / re.sub(r"[^A-Za-z0-9]", "-", str(self.root(tmp_path)))
        )
        journal = project / "session" / "subagents" / "workflows" / run / "journal.jsonl"
        journal.parent.mkdir(parents=True)
        rows: List[JsonTypes.Object] = [{"type": "launched"}]
        for key, label, result in (("a", f"ticket-writer {TICKET}", ticket), ("b", f"planner {TICKET}", plan)):
            rows.append({"type": "started", "key": key, "agentId": key, "label": label, "phase": "Plan"})
            rows.append({"type": "result", "key": key, "agentId": key, "result": result})
        journal.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        stamp = journal.stat().st_mtime - age_s
        os.utime(journal, (stamp, stamp))

    def write(self, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> JsonTypes.Value:
        code = PlanCommand(root=self.root(tmp_path)).handle(["write", "--ticket", TICKET])
        printed = capsys.readouterr().out.strip()
        return {"code": code, "printed": printed}

    def page(self, tmp_path: Path) -> str:
        return (self.root(tmp_path) / "docs" / "tickets" / TICKET / "PLAN.md").read_text(encoding="utf-8")

    def graph(self, tmp_path: Path) -> List[JsonTypes.Object]:
        return PlanReader().read_graph(self.page(tmp_path))[1]

    def test_the_whole_graph_is_written_however_long_it_is(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        tasks = [a_task(1, [], "x" * LONG_BRIEF_CHARS)]
        tasks += [a_task(n, ["K01"], f"Brief {n}. " + "y" * LONG_BRIEF_CHARS) for n in range(2, LONG_TASKS + 1)]
        self.record_run(tmp_path, "wf_long", a_plan(tasks), a_ticket())
        ran = self.write(tmp_path, capsys)
        assert ran == {"code": 0, "printed": '{"tasks":26,"waves":2,"widest":25,"notes":[]}'}
        written = self.graph(tmp_path)
        assert [task["brief"] for task in written] == [task["brief"] for task in tasks]
        assert len(json.dumps(written)) > 286_000

    def test_the_page_awaits_approval_and_holds_the_summary_and_every_assumption(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        self.record_run(tmp_path, "wf_one", a_plan([a_task(1, []), a_task(2, ["K01"])], "The summary."), a_ticket())
        self.write(tmp_path, capsys)
        page = self.page(tmp_path)
        assert page.startswith(f"# {TICKET}: Demo, plan\n\n**Plan:** 🟡 Awaiting approval\n")
        assert "## Summary\n\nThe summary.\n" in page
        assert "- The writer assumed that.\n- The planner assumed this.\n" in page
        assert PlanPage().render(page) == page
        assert [(task["id"], task["wave"]) for task in self.graph(tmp_path)] == [("K01", 1), ("K02", 2)]

    def test_the_pinned_interface_reaches_both_briefs_once(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        tasks = [a_task(1, []), a_task(2, ["K01"], f"Write it. {INTERFACE}")]
        for task in tasks:
            task["interface"] = f"  {INTERFACE}  "
        self.record_run(tmp_path, "wf_one", a_plan(tasks), a_ticket())
        self.write(tmp_path, capsys)
        for task in self.graph(tmp_path):
            assert task["interface"] == INTERFACE
            assert str(task["brief"]).count(INTERFACE) == 1

    def test_the_answer_of_the_newest_run_is_written(self, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
        self.record_run(tmp_path, "wf_old", a_plan([a_task(1, [])], "Old."), a_ticket("Old"), age_s=600)
        self.record_run(tmp_path, "wf_new", a_plan([a_task(1, [])], "New."), a_ticket("New"))
        self.write(tmp_path, capsys)
        assert self.page(tmp_path).startswith(f"# {TICKET}: New, plan\n")
        assert "## Summary\n\nNew.\n" in self.page(tmp_path)

    def test_without_a_planner_answer_nothing_is_written(
        self, tmp_path: Path, capsys: pytest.CaptureFixture[str]
    ) -> None:
        self.record_run(tmp_path, "wf_empty", a_plan([]), a_ticket())
        ran = self.write(tmp_path, capsys)
        assert ran == {
            "code": 1,
            "printed": f"docs/tickets/{TICKET}/PLAN.md: not written: "
            f"no run of {TICKET} holds a planner's task graph in its journal.",
        }
        assert not (self.root(tmp_path) / "docs" / "tickets" / TICKET / "PLAN.md").exists()

    def test_a_dependency_cycle_is_refused(self, tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
        self.record_run(tmp_path, "wf_cycle", a_plan([a_task(1, ["K02"]), a_task(2, ["K01"])]), a_ticket())
        ran = self.write(tmp_path, capsys)
        assert ran == {
            "code": 1,
            "printed": f"docs/tickets/{TICKET}/PLAN.md: not written: dependency cycle through K01.",
        }
