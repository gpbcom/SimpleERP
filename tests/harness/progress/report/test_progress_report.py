from __future__ import annotations

# Standard library imports
from pathlib import Path

# Third-party imports
import pytest

# First-party imports
from erp_harness.reports.progress.report.progress_report import ProgressReport
from tests.harness.progress.report.helpers import (
    SECTIONS,
    a_repository,
    a_ticket_run,
    gate_done_verify_running,
    running_ticket,
)
from tests.harness.tickets.helpers import PHASE

USAGE_LINE = "10:58 week 72 resets 2026-12-04T09:00 | five 31\n"


def render(main: Path, *refs: str) -> str:
    return ProgressReport(main).render(main, list(refs)).text


class TestProgressReport:
    def test_the_report_has_its_header_and_its_six_sections_in_order(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        running_ticket(main, ["K01", "K02"], ["K01", "K02"])
        a_ticket_run(tmp_path / "config", main, gate_done_verify_running())
        text = render(main, PHASE)
        assert text.splitlines()[0].startswith(f"# 📋 {PHASE} report · 🕒 ")
        positions = [text.index(heading) for heading in SECTIONS]
        assert positions == sorted(positions)
        assert "🏁 Milestone 🟦🟦🟦▫️▫️▫️▫️▫️▫️▫️ 25% · 1/4 tickets done · ⏳ 3 left" in text
        assert "- 🔄 T9.01" in text
        assert "### ⏳ T9.01 · ticket-run · run wf_ticket_run_probe" in text
        assert "| ✅ | T9.01 gate runner | 🟢 haiku | 4m05s | 42k | status: done |" in text
        assert "🔁 1 run(s) · 🤖 worked 4m05s in total" in text
        assert "⚠️" not in text

    def test_a_milestone_that_cannot_be_read_costs_one_line_and_the_rest_prints(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        text = render(a_repository(tmp_path, monkeypatch), "P42")
        milestone = text.split(SECTIONS[0])[1].split(SECTIONS[1])[0]
        shown = [line for line in milestone.splitlines() if line.strip()]
        assert len(shown) == 1
        assert shown[0].startswith("- ⚠️ milestone: could not be read (SETicketGroupError: P42 (P42) holds no ticket")
        assert "🧮 CPU" in text
        assert "💾 disk /:" in text

    def test_gh_offline_costs_one_line_and_the_machine_still_prints(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        text = render(a_repository(tmp_path, monkeypatch, gh_works=False), PHASE)
        assert "⚠️ pull requests: gh is missing, offline or has no GitHub remote here" in text
        assert "🧠 RAM" in text
        assert text.index("⚠️ pull requests") < text.index(SECTIONS[4]) < text.index(SECTIONS[5])

    def test_the_weekly_usage_shows_only_when_its_cache_is_named(
        self, tmp_path: Path, monkeypatch: pytest.MonkeyPatch
    ) -> None:
        main = a_repository(tmp_path, monkeypatch)
        assert "weekly usage" not in render(main, PHASE)
        cache = tmp_path / "usage.cache"
        cache.write_text(USAGE_LINE, encoding="utf-8")
        monkeypatch.setenv("ERP_USAGE_CACHE", str(cache))
        assert "📊 weekly usage: 72% (read at 10:58, resets 2026-12-04T09:00)" in render(main, PHASE)
