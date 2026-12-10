from __future__ import annotations

# Standard library imports
import json
import os
import re
import time
from datetime import UTC, datetime, timedelta
from pathlib import Path
from typing import Dict, List, Optional

# Third-party imports
import pytest

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.progress.report.sections.runs_section import RunsSection
from erp_harness.tickets.start.live_workflows import LiveWorkflows
from tests.harness.progress.report.helpers import (
    RUN_ID,
    TICKET,
    a_repository,
    a_ticket_run,
    gate_done_verify_running,
    returned,
    running_ticket,
    started,
    waiting_on_a_call,
)


def section_text(main: Path, config: Path) -> str:
    section = RunsSection()
    return "\n".join(section.lines(main, section.live_runs(main, None)))


class TestRunsSection:
    def test_a_rerun_whose_plan_is_integrated_counts_its_waves_done(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01", "K02"], ["K01", "K02"])
        a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        text = section_text(main, tmp_path / "config")
        assert "📶 Steps 🟦🟦🟦🟦🟦▫️▫️▫️▫️▫️ 50% · 2/5 done, now Verify" in text
        assert "🧩 Tasks 🟩🟩🟩🟩🟩🟩🟩🟩🟩🟩 100% · 2/2 plan tasks integrated" in text

    def test_a_fix_task_integrated_does_not_fill_the_tasks_bar(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01", "K02"], ["K01", "FIX-tests/test_a.py"])
        a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        text = section_text(main, tmp_path / "config")
        assert "🧩 Tasks 🟦🟦🟦🟦🟦▫️▫️▫️▫️▫️ 50% · 1/2 plan tasks integrated" in text
        assert "⬜ Waves" in text

    def test_every_agent_is_a_row_and_a_blocked_one_says_why(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], [])
        blocked = {"status": "blocked", "blocked_by": [{"file": "tests/test_a.py", "problem": "imports a.b"}]}
        events = [started("a1", "K01 implementer", "Waves"), returned("a1", blocked), started("a2", "K02", "Waves")]
        a_ticket_run(tmp_path / "config", main, events)
        text = section_text(main, tmp_path / "config")
        assert "| ⛔ | T9.01 K01 implementer | 🟢 haiku |" in text
        assert "⛔ blocked by tests/test_a.py: imports a.b" in text
        assert "| 🔄 | T9.01 K02 |" in text
        assert "💰 Tokens by model:" in text

    @pytest.mark.parametrize(
        ("events", "age_s"),
        [
            ([*gate_done_verify_running(), {"type": "killed"}], 0),
            (gate_done_verify_running(), 30 * 60),
        ],
        ids=["stopped on purpose", "silent for 30 minutes"],
    )
    def test_a_run_stopped_or_silent_is_not_live(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, events: list, age_s: float
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        a_ticket_run(tmp_path / "config", main, events, age_s)
        assert "no workflow run is live" in section_text(main, tmp_path / "config")

    @pytest.mark.parametrize(
        ("timeout_ms", "age_s", "live"),
        [
            (7_200_000, 30 * 60, True),
            (None, 30 * 60, False),
            (7_200_000, 2 * 60 * 60 + 30 * 60, False),
        ],
        ids=[
            "a checks.py call of two hours, 30 minutes in",
            "a call of the default timeout",
            "past the call's timeout",
        ],
    )
    def test_a_run_waiting_on_one_long_tool_call_stays_live_until_the_call_times_out(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, timeout_ms: Optional[int], age_s: float, live: bool
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        run = a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        waiting_on_a_call(run, "a2", timeout_ms, age_s)
        text = section_text(main, tmp_path / "config")
        assert ("no workflow run is live" not in text) is live
        assert (RUN_ID in LiveWorkflows().running_runs(main)) is live

    def test_a_run_whose_agent_failed_and_is_retried_stays_live(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], [])
        events = [
            started("a1", "K01 implementer", "Waves"),
            {"type": "failed", "key": "a1", "agentId": "a1"},
            started("a2", "K01 implementer (retry)", "Waves"),
        ]
        a_ticket_run(tmp_path / "config", main, events)
        text = section_text(main, tmp_path / "config")
        assert "no workflow run is live" not in text
        assert "| ❌ | T9.01 K01 implementer |" in text
        assert "| 🔄 | T9.01 K01 implementer (retry) |" in text
        assert RUN_ID in LiveWorkflows().running_runs(main)

    def test_a_run_started_by_its_script_path_is_read_as_its_workflow_with_every_step(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], [])
        run = a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        (run.parents[2] / "workflows" / "scripts" / f"ticket-run-{RUN_ID}.js").unlink()
        text = section_text(main, tmp_path / "config")
        assert f"· ticket-run · run {RUN_ID}" in text
        assert "1/5 done, now Verify" in text

    def test_a_working_agent_blocked_in_one_long_call_shows_the_time_since_it_started(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], [])
        run = a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        stamp = (datetime.now(UTC) - timedelta(minutes=16)).isoformat()
        entry = {"timestamp": stamp, "type": "assistant", "message": {"content": [{"type": "text", "text": "Run."}]}}
        (run / "agent-a2.jsonl").write_text(json.dumps(entry) + "\n", encoding="utf-8")
        text = section_text(main, tmp_path / "config")
        assert re.search(r"\| 🔄 \| T9\.01 verifier \|[^|]*\| 1[67]m\d\ds \|", text), text

    def test_t1_53_tasks_that_block_each_other_show_a_deadlocked_line(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that K02 waiting on K01's test while K01's fixer waits on K02's code is named as a deadlock (L-88)."""
        main = a_repository(tmp_path, monkeypatch)
        plan_with_files(main, {"K01": ["tests/**"], "K02": ["src/a.py"]})
        events = [
            started("a1", "K02 implementer", "Waves"),
            returned("a1", blocked_by("tests/test_a.py")),
            started("a2", "K01 test-writer (fix)", "Waves"),
            returned("a2", blocked_by("src/a.py")),
            started("a3", "K02 implementer (fix)", "Waves"),
        ]
        a_ticket_run(tmp_path / "config", main, events)
        text = section_text(main, tmp_path / "config")
        assert "- ⛔ deadlocked: K01 ⇄ K02 block each other" in text

    def test_a_blocked_task_whose_owner_finished_later_is_no_deadlock(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that a task counts with its last returned agent: K01's fixer done later ends the cycle."""
        main = a_repository(tmp_path, monkeypatch)
        plan_with_files(main, {"K01": ["tests/**"], "K02": ["src/a.py"]})
        events = [
            started("a1", "K02 implementer", "Waves"),
            returned("a1", blocked_by("tests/test_a.py")),
            started("a2", "K01 test-writer (fix)", "Waves"),
            returned("a2", blocked_by("src/a.py")),
            started("a3", "FIX-K01+K02 test-writer (fix)", "Waves"),
            returned("a3", {"status": "done"}),
        ]
        a_ticket_run(tmp_path / "config", main, events)
        assert "deadlocked" not in section_text(main, tmp_path / "config")

    def test_an_agent_that_returned_but_is_not_recorded_shows_a_warning(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        """Check that a transcript ended on its structured result 5 minutes ago, with no journal result, shows ⚠️."""
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], [])
        run = a_ticket_run(tmp_path / "config", main, [started("a1", "K01 implementer", "Waves")])
        last = {"type": "user", "message": {"content": [{"type": "tool_result", "content": RETURNED}]}}
        transcript = run / "agent-a1.jsonl"
        transcript.write_text(json.dumps(last) + "\n", encoding="utf-8")
        moment = time.time() - 5 * 60
        os.utime(transcript, (moment, moment))
        text = section_text(main, tmp_path / "config")
        assert "| ⚠️ | T9.01 K01 implementer |" in text
        assert "- ⚠️ T9.01 K01 implementer: returned 5 min ago, its result not recorded by the workflow" in text


RETURNED = "Structured output provided successfully"


def blocked_by(*files: str) -> JsonTypes.Object:
    """Return the result of an agent blocked by files of other tasks.

    Args:
        *files (str): The blocking files.

    Returns:
        JsonTypes.Object: The result.
    """
    return {"status": "blocked", "blocked_by": [{"file": name, "problem": "needs the other task"} for name in files]}


def plan_with_files(main: Path, files: Dict[str, List[str]]) -> None:
    """Give TICKET an approved plan whose tasks own ``files``, and record it running.

    Args:
        main (Path): The main checkout.
        files (Dict[str, List[str]]): Each task with its files.
    """
    running_ticket(main, list(files), [])
    plan = main / "docs" / "tickets" / TICKET / "PLAN.md"
    tasks = [
        {"id": task, "title": task, "agent": "implementer", "depends_on": [], "files": own, "brief": task}
        | {"done_when": "it passes", "wave": wave}
        for wave, (task, own) in enumerate(files.items(), start=1)
    ]
    plan.write_text(
        plan.read_text(encoding="utf-8").split("```json")[0] + f"```json\n{json.dumps(tasks)}\n```\n", encoding="utf-8"
    )
