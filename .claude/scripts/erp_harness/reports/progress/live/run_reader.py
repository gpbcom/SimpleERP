from __future__ import annotations

# Standard library imports
import re
import time
from dataclasses import replace
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.progress.live.check_hooks import CheckHooks
from erp_harness.reports.progress.models.journal_agent import JournalAgent
from erp_harness.reports.progress.models.report.live_run import LiveRun
from erp_harness.reports.progress.models.report.run_agent import RunAgent
from erp_harness.reports.progress.progress_format import ProgressFormat
from erp_harness.reports.progress.progress_paths import ProgressPaths
from erp_harness.reports.progress.transcripts.agent_file import AgentFile
from erp_harness.reports.progress.transcripts.transcript_reader import TranscriptReader


class RunReader:
    """Reads one workflow run: its phases, its agents and its tokens, for the progress report (TKT-9).

    Attributes:
        RUNNING_TYPES (Tuple[str, ...]): The journal events that say the workflow still runs.
        AGENT_FAILED (str): The journal event of one agent that failed, with that agent's ``key``: not the run's end.
        FAILED_RESULT (str): The result shown for an agent that failed below its turn limit.
        CAPPED_RESULT (str): The result shown for an agent that failed at its turn limit, with its label.
        QUIET_END_S (int): The seconds a journal stays quiet, with every agent returned, before the run counts as ended.
        FAILED_WORDS (Tuple[str, ...]): The words of an end event that make the run failed or stopped.
        TICKET_ID (re.Pattern[str]): A ticket ID in an agent's label.
        BLOCKED_WIDTH (int): The characters of each reason a blocked agent gives, before it is cut.
        TASK_ID (re.Pattern[str]): The task of the plan in an agent's label (``K42``, ``FIX-K12+K42``).
        RETURNED_MARK (str): What the last row of an agent's transcript holds once it gave its structured result.
        UNRECORDED_S (int): The seconds after that row before a result the journal lacks shows ⚠️ (L-88).
        TAIL_BYTES (int): The bytes read at the end of a transcript to find that row.
        HOOK_RESULT (str): The result shown for an agent that returned while its check hook still runs (L-95).
        paths (ProgressPaths): Finds the run's workflow script.
        reader (TranscriptReader): Reads the journal and the transcripts.
        formatter (ProgressFormat): Writes the models and the results.
        agents (AgentFile): Reads each kind of agent's turn limit.
        hooks (CheckHooks): Finds the check hook (TKT-13) still running in an agent's worktree.
        logger (Logger): Logger instance.

    Notes:
        - **An agent that failed at its ``maxTurns`` limit shows 🧱 and ``🧱 capped at <turns> turns``**, apart from
          one that ran out of context (L-62, L-81): its transcript counts its turns, its file sets the limit.
        - **An agent's ``failed`` event is not the end of its run.** The workflow retries a worker that ends without
          its result (L-62), so T1.46's run went on after one fixer failed, but the report listed it as stopped and
          showed no live run for an hour (2026-12-04, TKT-9). Only an event of another type, or one naming no agent,
          ends a run.
        - **A working agent's time runs from its first row to now.** An agent blocked in one long tool call writes no
          row until the call returns, so the time between its first and last row stayed at a second: T1.46's verifier
          showed 0m01s after 16 minutes of ``checks.py`` (2026-12-04, TKT-9).
        - **An agent that returned but that its workflow has not recorded shows ⚠️** (L-88): on T1.53 (2026-12-10)
          K42's transcript ended with its blocked result at 22:18, the journal still said it worked at 22:23, and the
          report showed it 🔄 working until the person looked.
        - **An agent whose check hook still runs stays 🔄, with no ⚠️** (L-95): Claude Code hands the result to the
          workflow only once the ``SubagentStop`` hook ``check_touched.py`` (TKT-13) ends, 5 to 6 minutes of
          ``pytest`` in the agent's worktree on T1.57 (2026-12-12), and the report raised "the run may be stuck" for
          each fixer meanwhile. A live hook, or a process it started, working in the worktree its meta file names
          (``CheckHooks``) tells that case apart from a result the workflow lost.
        - It reads only the run's own files (its journal, its agents' transcripts and meta files) and never a session's
        transcript, so the report shows what each agent did without reading what it said.
    """

    RUNNING_TYPES: ClassVar[Tuple[str, ...]] = ("launched", "started", "result")
    AGENT_FAILED: ClassVar[str] = "failed"
    FAILED_RESULT: ClassVar[str] = "failed: the workflow retries it or stops"
    CAPPED_RESULT: ClassVar[str] = "{ending}: the workflow retries it or stops"
    QUIET_END_S: ClassVar[int] = 90
    FAILED_WORDS: ClassVar[Tuple[str, ...]] = ("fail", "error", "abort", "kill", "stop", "cancel")
    TICKET_ID: ClassVar[re.Pattern[str]] = re.compile(r"T\d{1,2}\.\d{2}")
    BLOCKED_WIDTH: ClassVar[int] = 160
    TASK_ID: ClassVar[re.Pattern[str]] = re.compile(r"(?<![\w-])(FIX-\S+|K\d+)(?![\w-])")
    RETURNED_MARK: ClassVar[str] = "Structured output provided successfully"
    UNRECORDED_S: ClassVar[int] = 3 * 60
    TAIL_BYTES: ClassVar[int] = 4096
    HOOK_RESULT: ClassVar[str] = (
        "🧪 returned {minutes} min ago, its check hook (TKT-13) still runs its checks in its worktree: "
        "the workflow records its result once they end"
    )

    def __init__(
        self,
        paths: Optional[ProgressPaths] = None,
        reader: Optional[TranscriptReader] = None,
        formatter: Optional[ProgressFormat] = None,
        agents: Optional[AgentFile] = None,
        hooks: Optional[CheckHooks] = None,
        logger: Optional[Logger] = None,
    ) -> None:
        """Create the reader.

        Args:
            paths (Optional[ProgressPaths]): Finds the run's workflow script. Defaults to a new one.
            reader (Optional[TranscriptReader]): Reads the journal and the transcripts. Defaults to a new one.
            formatter (Optional[ProgressFormat]): Writes the models and the results. Defaults to a new one.
            agents (Optional[AgentFile]): Reads each kind of agent's turn limit. Defaults to a new one.
            hooks (Optional[CheckHooks]): Finds the check hooks still running. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.reader = reader if reader else TranscriptReader(self.logger)
        self.paths = paths if paths else ProgressPaths(self.reader, logger=self.logger)
        self.formatter = formatter if formatter else ProgressFormat(self.logger)
        self.agents = agents if agents else AgentFile(logger=self.logger)
        self.hooks = hooks if hooks else CheckHooks(logger=self.logger)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_journal(self, run: Path) -> Tuple[Dict[str, JournalAgent], List[str], Optional[str]]:
        """Read the journal of a run: its agents by key, the keys in the order they started and its end event.

        Args:
            run (Path): The folder of the run.

        Returns:
            Tuple[Dict[str, JournalAgent], List[str], Optional[str]]: The agents by key, the keys in start order
                and the end event, ``None`` while the run lives.
        """
        self.logger.debug(
            "Reading the journal of a run: its agents by key, the keys in the order they started and its end event."
        )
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
            elif kind == self.AGENT_FAILED and key in agents:
                agents[key] = replace(agents[key], done=True, failed=True)
            elif kind not in self.RUNNING_TYPES:
                ended = kind
        return agents, order, ended

    def _phase_states(
        self, phases: List[str], agents: Dict[str, JournalAgent], ended: Optional[str]
    ) -> Tuple[Tuple[str, str], ...]:
        """Return each phase of the workflow with its state icon.

        Args:
            phases (List[str]): The phases of the workflow, in order.
            agents (Dict[str, JournalAgent]): The agents of the journal, by key.
            ended (Optional[str]): The end event of the run, ``None`` while it lives.

        Returns:
            Tuple[Tuple[str, str], ...]: Each phase with its state icon.
        """
        self.logger.debug("Returning each phase of the workflow with its state icon.")
        running_phases = {str(agent.phase) for agent in agents.values() if not agent.done}
        seen_phases = {str(agent.phase) for agent in agents.values()}
        states: List[Tuple[str, str]] = []
        for phase in phases or sorted(seen_phases):
            if phase in running_phases and not ended:
                states.append(("🔄", phase))
            elif phase in seen_phases:
                states.append(("✅", phase))
            else:
                states.append(("⬜", phase))
        return tuple(states)

    def _blocked_reasons(self, result: JsonTypes.Value) -> List[str]:
        """Return the files another task must fix before an agent goes on (TKT-19), each with its problem.

        Args:
            result (JsonTypes.Value): The parsed result of an agent.

        Returns:
            List[str]: One text per blocking file, with its problem.
        """
        self.logger.debug(
            "Returning the files another task must fix before an agent goes on (TKT-19), each with its problem."
        )
        if not isinstance(result, dict):
            return []
        blocked = result.get("blocked_by")
        reasons: List[str] = []
        for item in blocked if isinstance(blocked, list) else []:
            text = f"{item.get('file', '?')}: {item.get('problem', '')}" if isinstance(item, dict) else str(item)
            reasons.append(text[: self.BLOCKED_WIDTH])
        if not reasons and result.get("status") == "blocked":
            reasons.append("blocked, no file named")
        return reasons

    def _blocked_files(self, result: JsonTypes.Value) -> Tuple[str, ...]:
        """Return the files another task must fix before an agent goes on (TKT-19).

        Args:
            result (JsonTypes.Value): The parsed result of an agent.

        Returns:
            Tuple[str, ...]: The files, none when the agent is not blocked.
        """
        if not isinstance(result, dict) or result.get("status") != "blocked":
            return ()
        blocked = result.get("blocked_by")
        items = blocked if isinstance(blocked, list) else []
        files = tuple(str(item.get("file")) for item in items if isinstance(item, dict) and item.get("file"))
        self.logger.debug("An agent waits on %d files of other tasks.", len(files))
        return files

    def _unrecorded_s(self, run: Path, agent_id: str) -> Optional[float]:
        """Return how long ago an agent gave its structured result, when its transcript says it did.

        Args:
            run (Path): The folder of the run.
            agent_id (str): The agent's ID.

        Returns:
            Optional[float]: The seconds since its transcript last changed, ``None`` when it has not returned.
        """
        transcript = run / f"agent-{agent_id}.jsonl"
        try:
            with transcript.open("rb") as handle:
                handle.seek(max(0, transcript.stat().st_size - self.TAIL_BYTES))
                tail = handle.read().decode("utf-8", "replace")
            age_s = time.time() - transcript.stat().st_mtime
        except OSError:
            self.logger.debug("No transcript of %s to read.", agent_id)
            return None
        lines = [line for line in tail.splitlines() if line.strip()]
        return age_s if lines and self.RETURNED_MARK in lines[-1] else None

    ############################
    # Publicly Exposed Methods #
    ############################

    def started_at(self, run: Path) -> float:
        """Return the moment a run started: the oldest change of its files.

        Args:
            run (Path): The folder of the run.

        Returns:
            float: The moment, in seconds since the epoch.
        """
        return min(path.stat().st_mtime for path in run.iterdir())

    def last_change(self, run: Path) -> float:
        """Return the moment a file of the run last changed: its journal, or an agent writing its transcript.

        Args:
            run (Path): The folder of the run.

        Returns:
            float: The moment, in seconds since the epoch.
        """
        return max(path.stat().st_mtime for path in run.iterdir())

    def read(self, run: Path) -> LiveRun:
        """Return what a run did so far.

        Args:
            run (Path): The folder of the run, with its ``journal.jsonl``.

        Returns:
            LiveRun: Its phases, its agents (state, model, time, tokens, result) and its tokens by model.
        """
        meta = self.paths.workflow_meta(run)
        agents, order, ended = self._read_journal(run)
        quiet_s = time.time() - (run / "journal.jsonl").stat().st_mtime
        if not ended and agents and all(agent.done for agent in agents.values()) and quiet_s > self.QUIET_END_S:
            ended = "completed"
        by_model: Dict[str, int] = {}
        rows: List[RunAgent] = []
        for key in order:
            agent = agents[key]
            stats = self.reader.agent_stats(run, str(agent.agent_id))
            icon = self.formatter.model_icon(stats.model)
            by_model[icon] = by_model.get(icon, 0) + stats.used
            blocked = self._blocked_reasons(agent.result) if agent.done else []
            capped = agent.failed and self.agents.is_capped(stats.agent_type, stats.turns)
            state = ("🧱" if capped else "❌") if agent.failed else ("⛔" if blocked else "✅") if agent.done else "🔄"
            state = "❌" if state == "🔄" and ended else state
            summary = self.formatter.summarise(agent.result) if agent.done else ""
            result = " · ".join([f"⛔ blocked by {reason}" for reason in blocked] + ([summary] if summary else []))
            if agent.failed:
                ending = self.agents.ending(stats.agent_type, stats.turns)
                result = self.CAPPED_RESULT.format(ending=ending) if capped else self.FAILED_RESULT
            working = state == "🔄" and stats.started is not None
            duration = time.time() - float(stats.started or 0) if working else stats.duration
            unrecorded = self._unrecorded_s(run, str(agent.agent_id)) if state == "🔄" else None
            if unrecorded is not None and self.hooks.running(stats.worktree):
                result = self.HOOK_RESULT.format(minutes=int(unrecorded // 60))
            elif unrecorded is not None and unrecorded > self.UNRECORDED_S:
                state = "⚠️"
                result = f"⚠️ returned {int(unrecorded // 60)} min ago, its result not recorded by the workflow"
                duration = stats.duration
            found = self.TASK_ID.search(str(agent.label))
            rows.append(
                RunAgent(
                    state,
                    str(agent.label),
                    str(agent.phase),
                    icon,
                    duration,
                    stats.used,
                    result,
                    found.group(1) if found else "",
                    self._blocked_files(agent.result) if agent.done else (),
                )
            )
        tickets = sorted(set(self.TICKET_ID.findall(" ".join(str(agent.label) for agent in agents.values()))))
        self.logger.debug("Read the run %s: %d agents.", run.name, len(rows))
        return LiveRun(
            run_id=run.name,
            workflow=meta.name,
            tickets=tuple(tickets),
            elapsed_s=time.time() - self.started_at(run),
            last_change=self.last_change(run),
            ended=ended or "",
            failed=bool(ended) and any(word in str(ended) for word in self.FAILED_WORDS),
            phases=self._phase_states(meta.phases, agents, ended),
            agents=tuple(rows),
            by_model=tuple(by_model.items()),
        )
