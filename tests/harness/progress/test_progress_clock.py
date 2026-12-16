from __future__ import annotations

import json
from pathlib import Path
from typing import ClassVar, List

from tests.harness.progress.test_progress_tokens import FIRST, RUN_ID, SECOND, TICKET, a_run, progress, row


class TestProgressClock:
    """An agent's time starts at its own first row, never at a message copied before it (L-97).

    Attributes:
        REPLAYED (ClassVar[str]): A person's message of four days earlier, as Claude Code copies it in a transcript.
    """

    REPLAYED: ClassVar[str] = json.dumps({"type": "attachment", "timestamp": "2026-11-24T10:00:00"})

    def _a_run_with_a_replayed_message(self, config_dir: Path) -> None:
        """Write a run whose agent worked one minute, its transcript opening with an earlier message.

        Args:
            config_dir (Path): The Claude Code configuration folder of the test.
        """
        a_run(config_dir)
        transcript = next(config_dir.rglob("agent-a1.jsonl"))
        own: List[str] = [row("10:00:00", "m1", FIRST), row("10:01:00", "m2", SECOND)]
        transcript.write_text("\n".join([self.REPLAYED, *own]) + "\n", encoding="utf-8")

    def test_the_report_leaves_the_replayed_message_out_of_the_agent_s_time(self, tmp_path: Path) -> None:
        """Check that the live report shows the minute the agent worked.

        Args:
            tmp_path (Path): The Claude Code configuration folder of the test.
        """
        self._a_run_with_a_replayed_message(tmp_path)
        text = progress(tmp_path, "once", "--run", RUN_ID)
        assert f"| ✅ | {TICKET} K01 implementer | 🔵 sonnet | 1m00s | 150k | status: done |" in text

    def test_the_timings_leave_the_replayed_message_out_of_the_step_s_time(self, tmp_path: Path) -> None:
        """Check that the timings of PROGRESS.md start at the agent's own first row.

        Args:
            tmp_path (Path): The Claude Code configuration folder of the test.
        """
        self._a_run_with_a_replayed_message(tmp_path)
        text = progress(tmp_path, "timings", "--ticket", TICKET)
        assert "1m00s" in text
        assert "2026-11-24" not in text
