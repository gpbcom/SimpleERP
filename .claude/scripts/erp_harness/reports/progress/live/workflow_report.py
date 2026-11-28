from __future__ import annotations

# Standard library imports
import re
import time
from dataclasses import replace
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.reports.progress.models.journal_agent import JournalAgent
from erp_harness.reports.progress.progress_format import ProgressFormat
from erp_harness.reports.progress.progress_paths import ProgressPaths
from erp_harness.reports.progress.transcripts.transcript_reader import TranscriptReader


class WorkflowReport:
    """The exhaustive report of a running workflow, with colour icons: its phases, its agents and its tokens (TKT-9).

    Attributes:
        RUNNING_TYPES (Tuple[str, ...]): The journal events that say the workflow still runs.
        QUIET_END_S (int): The seconds a journal stays quiet, with every agent returned, before the run counts as ended.
        FAILED_WORDS (Tuple[str, ...]): The words of an end event that make the run failed.
        paths (ProgressPaths): Finds the run and its script.
        reader (TranscriptReader): Reads the journal and the transcripts.
        formatter (ProgressFormat): Writes the figures.
        logger (Logger): Logger instance.
    """

    RUNNING_TYPES: ClassVar[Tuple[str, ...]] = ("launched", "started", "result")
    QUIET_END_S: ClassVar[int] = 90
    FAILED_WORDS: ClassVar[Tuple[str, ...]] = ("fail", "error", "abort", "kill")

    def __init__(
        self,
        paths: Optional[ProgressPaths] = None,
        reader: Optional[TranscriptReader] = None,
        formatter: Optional[ProgressFormat] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the report.

        Args:
            paths (Optional[ProgressPaths]): Finds the run and its script. Defaults to a new one.
            reader (Optional[TranscriptReader]): Reads the journal and the transcripts. Defaults to a new one.
            formatter (Optional[ProgressFormat]): Writes the figures. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.reader = reader if reader else TranscriptReader(self.logger)
        self.paths = paths if paths else ProgressPaths(self.reader, self.logger)
        self.formatter = formatter if formatter else ProgressFormat(self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_journal(self, run: Path) -> Tuple[Dict[str, JournalAgent], List[str], Optional[str]]:
        """Read the journal of a run: its agents by key, the keys in the order they started and its end event."""
        agents: Dict[str, JournalAgent] = {}
        order: List[str] = []
        ended: Optional[str] = None
        for event in self.reader.read_jsonl(run / "journal.jsonl"):
            kind = str(event.get("type", ""))
            key = str(event.get("key", ""))
            if kind == "started":
                agents[key] = JournalAgent(
                    event.get("label", "agent"), event.get("phase", ""), event.get("agentId", ""), False, None
                )
                order.append(key)
            elif kind == "result" and key in agents:
                agents[key] = replace(agents[key], done=True, result=event.get("result"))
            elif kind not in self.RUNNING_TYPES:
                ended = kind
        return agents, order, ended

    def _phase_bar(self, phases: List[str], agents: Dict[str, JournalAgent], ended: Optional[str]) -> List[str]:
        """Return each phase of the workflow with its state icon."""
        running_phases = {str(agent.phase) for agent in agents.values() if not agent.done}
        seen_phases = {str(agent.phase) for agent in agents.values()}
        bar: List[str] = []
        for phase in phases or sorted(seen_phases):
            if phase in running_phases and not ended:
                bar.append(f"🔄 {phase}")
            elif phase in seen_phases:
                bar.append(f"✅ {phase}")
            else:
                bar.append(f"⬜ {phase}")
        return bar

    ############################
    # Publicly Exposed Methods #
    ############################

    def render(self, run: Path, started_at: float) -> Tuple[str, bool]:
        """Return the report of a run.

        Args:
            run (Path): The folder of the run.
            started_at (float): The moment the run started, in seconds since the epoch.

        Returns:
            Tuple[str, bool]: The report, and whether the run has ended.
        """
        meta = self.paths.workflow_meta(run)
        agents, order, ended = self._read_journal(run)
        quiet_s = time.time() - (run / "journal.jsonl").stat().st_mtime
        if not ended and agents and all(agent.done for agent in agents.values()) and quiet_s > self.QUIET_END_S:
            ended = "completed"
        tickets = sorted(set(re.findall(r"T\d{1,2}\.\d{2}", " ".join(str(agent.label) for agent in agents.values()))))
        total_tokens = 0
        by_model: Dict[str, int] = {}
        rows: List[str] = []
        for key in order:
            agent = agents[key]
            stats = self.reader.agent_stats(run, str(agent.agent_id))
            total_tokens += stats.used
            icon = self.formatter.model_icon(stats.model)
            by_model[icon] = by_model.get(icon, 0) + stats.used
            state = "✅" if agent.done else ("❌" if ended else "🔄")
            duration = self.formatter.short(stats.duration)
            line = f"  {state} {agent.label} · {icon} · ⏱️ {duration} · 🪙 {stats.used // 1000}k"
            if agent.done:
                line += f" · 📝 {self.formatter.summarise(agent.result)}"
            rows.append(line)
        done_count = sum(1 for agent in agents.values() if agent.done)
        head = "🏁" if ended and not any(word in ended for word in self.FAILED_WORDS) else ("❌" if ended else "⏳")
        elapsed_min = int((time.time() - started_at) // 60)
        lines = [
            f"{head} {meta.name} {' '.join(tickets)} · 🕒 {time.strftime('%H:%M')} · ⏱️ {elapsed_min} min"
            f" · 🪙 {total_tokens // 1000}k tokens" + (f" · ended: {ended}" if ended else ""),
            "📍 Phases: " + " ▸ ".join(self._phase_bar(meta.phases, agents, ended)),
            f"👥 Agents: ✅ {done_count} done · 🔄 {len(agents) - done_count} running · run {run.name}",
            *rows,
            "💰 Tokens by model: "
            + (" · ".join(f"{icon} {used // 1000}k" for icon, used in by_model.items()) or "none yet"),
        ]
        return "\n".join(lines), bool(ended)
