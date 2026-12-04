from __future__ import annotations

from pathlib import Path

import pytest

from erp_harness.reports.progress.commands.progress_command import ProgressCommand
from erp_harness.reports.progress.progress_paths import ProgressPaths
from erp_harness.reports.progress.report.sections.runs_section import RunsSection
from erp_harness.tickets.start.live_workflows import LiveWorkflows
from tests.harness.progress.report.helpers import (
    RUN_ID,
    a_repository,
    a_ticket_run,
    gate_done_verify_running,
    running_ticket,
)


def stopped(main: Path, *args: str) -> int:
    return ProgressCommand(ProgressPaths(repository=main)).handle(["stopped", *args])


def live_text(main: Path) -> str:
    section = RunsSection()
    return "\n".join(section.lines(main, section.live_runs(main, None)))


class TestStoppedRun:
    def test_a_run_stopped_by_hand_is_no_longer_live_once_recorded(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01"], ["K01"])
        a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        assert RUN_ID in LiveWorkflows().running_runs(main)
        assert stopped(main, "--run", RUN_ID) == 0
        assert "recorded as stopped" in capsys.readouterr().out
        assert RUN_ID not in LiveWorkflows().running_runs(main)
        assert "no workflow run is live" in live_text(main)

    def test_recording_the_stop_again_changes_nothing(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        run = a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        assert stopped(main, "--run", RUN_ID) == 0
        journal = (run / "journal.jsonl").read_text(encoding="utf-8")
        assert stopped(main, "--run", RUN_ID) == 0
        assert "already recorded as stopped" in capsys.readouterr().out
        assert (run / "journal.jsonl").read_text(encoding="utf-8") == journal

    @pytest.mark.parametrize(("args", "code"), [((), 2), (("--run", "wf_unknown"), 1)], ids=["no run", "unknown run"])
    def test_a_stop_without_a_known_run_is_refused(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch, args: tuple, code: int
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        assert stopped(main, *args) == code
        assert RUN_ID in LiveWorkflows().running_runs(main)
