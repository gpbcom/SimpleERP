from __future__ import annotations

from pathlib import Path

import pytest

from tests.harness.tickets.helpers import (
    APPROVED,
    AWAITING,
    NEXT,
    PHASE,
    SAME_AREA,
    lines,
    make_repo,
    open_ticket,
    plan_run,
    run,
    write_plan,
)


class TestLivePlanRuns:
    def test_approve_says_why_it_leaves_a_plan_still_being_written(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        plan = write_plan(main, NEXT, AWAITING)
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
        plan_run(tmp_path / "config", main, NEXT, returned=False, age_s=0)
        result = run(main, "approve", NEXT)
        assert result.returncode == 1
        assert f"🛠️ {NEXT}: plan still being written" in result.stdout
        assert AWAITING in plan.read_text(encoding="utf-8")

    def test_approve_says_a_ticket_has_no_plan_yet(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        result = run(main, "approve", NEXT)
        assert result.returncode == 1
        assert f"⬜ {NEXT}: no plan yet" in result.stdout

    def test_approve_says_a_plan_is_already_approved(self, tmp_path: Path) -> None:
        main = make_repo(tmp_path)
        write_plan(main, NEXT, APPROVED)
        result = run(main, "approve", NEXT)
        assert result.returncode == 0, result.stderr
        assert f"✅ {NEXT}: plan already approved" in result.stdout

    def test_approve_works_as_soon_as_the_plan_run_returned_its_last_step(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        plan = write_plan(main, NEXT, AWAITING)
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
        plan_run(tmp_path / "config", main, NEXT, returned=True, age_s=5, last_step="check PLAN.md")
        result = run(main, "approve", NEXT)
        assert result.returncode == 0, result.stderr
        assert f"🟢 {NEXT}: plan approved" in result.stdout
        assert APPROVED in plan.read_text(encoding="utf-8")

    def test_a_ticket_planned_again_is_being_planned_not_approved(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        write_plan(main, NEXT, APPROVED)
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
        plan_run(tmp_path / "config", main, NEXT, returned=False, age_s=0)
        report = run(main, "watch", PHASE, "--once").stdout
        assert f"🛠️ {NEXT}" in report
        assert f"CAN START {NEXT}" not in report
        assert lines(run(main, "next", NEXT)) == []
        check = run(main, "check", "--ticket", NEXT)
        assert check.returncode == 1
        assert "ticket-plan run is writing its plan again" in check.stdout

    def test_the_watch_goes_on_while_a_held_ticket_is_planned_again(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = make_repo(tmp_path)
        write_plan(main, SAME_AREA, APPROVED)
        open_ticket(main, NEXT)
        monkeypatch.setenv("CLAUDE_CONFIG_DIR", str(tmp_path / "config"))
        plan_run(tmp_path / "config", main, SAME_AREA, returned=False, age_s=0)
        report = run(main, "watch", PHASE, "--once").stdout
        assert f"🛠️ {SAME_AREA}" in report
        assert "Waiting for the person" not in report
