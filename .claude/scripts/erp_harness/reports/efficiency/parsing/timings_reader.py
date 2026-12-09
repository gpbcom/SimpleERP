from __future__ import annotations

# Standard library imports
import re
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional, Pattern, Tuple

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.efficiency.parsing.progress_text import ProgressText
from erp_harness.reports.progress.transcripts.agent_file import AgentFile


class TimingsReader:
    """The timings block of a ``PROGRESS.md``, as written by ``progress.py timings`` (TKT-10).

    Attributes:
        TOKEN_NAMES (Tuple[str, ...]): The short names of the token kinds, in the order of the table's cells.
        RUN_HEADING (Pattern[str]): The heading of one run's section.
        progress (ProgressText): Reads the text of ``PROGRESS.md``.
        logger (Logger): Logger instance.
    """

    TOKEN_NAMES: ClassVar[Tuple[str, ...]] = ("in", "out", "cache_write", "cache_read")
    RUN_HEADING: ClassVar[Pattern[str]] = re.compile(r"^### (\d+)\. (\S+) · (\S+ \S+) to (\S+) · ⏱️ (\S+)$")

    def __init__(self, progress: Optional[ProgressText] = None, logger: Optional[Logger] = None) -> None:
        """Create the reader.

        Args:
            progress (Optional[ProgressText]): Reads the text of ``PROGRESS.md``. Defaults to a new one.
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)
        self.progress = progress if progress else ProgressText()

    ############################
    # Publicly Exposed Methods #
    ############################

    def timings(self, text: str) -> JsonTypes.Object:
        """Return the timings block of a ``PROGRESS.md``, as written by ``progress.py timings`` (TKT-10).

        Args:
            text (str): The text.

        Returns:
            JsonTypes.Object: Timings block of a ``PROGRESS.md``, as written by ``progress.py timings`` (TKT-10).
        """
        self.logger.debug(
            "Returning the timings block of a ``PROGRESS.md``, as written by ``progress.py timings`` (TKT-10)."
        )
        block = (
            text.split("<!-- timings -->", 1)[1].split("<!-- /timings -->", 1)[0] if "<!-- timings -->" in text else ""
        )
        measures: Dict[str, str] = {}
        by_model: Dict[str, Dict[str, int]] = {}
        runs: List[JsonTypes.Object] = []
        current: Optional[JsonTypes.Object] = None
        for line in block.splitlines():
            heading = self.RUN_HEADING.match(line)
            if heading:
                current = {
                    "number": int(heading.group(1)),
                    "workflow": heading.group(2),
                    "start": heading.group(3),
                    "elapsed_s": self.progress.seconds(heading.group(5)),
                    "phases": [],
                    "steps": [],
                }
                runs.append(current)
                continue
            if not line.startswith("|") or re.match(r"^\|\s*-{3}", line):
                continue
            row = self.progress.cells(line)
            if current is None and len(row) == 2:
                measures[row[0]] = row[1]
            elif current is None and len(row) == 6 and row[0] not in ("Model", "**All models**"):
                by_model[row[0]] = dict(
                    zip((*self.TOKEN_NAMES, "total"), (self.progress.tokens(cell) for cell in row[1:]), strict=False)
                )
            elif current is not None and len(row) == 5 and row[0] != "Phase":
                current["phases"].append(  # type: ignore
                    {"phase": row[0], "elapsed_s": self.progress.seconds(row[3]), "steps": int(row[4] or 0)}
                )  # type: ignore
            elif current is not None and len(row) in (10, 12) and row[0] != "Step":
                current["steps"].append(self.step(row))  # type: ignore

        return {
            "found": bool(block.strip()),
            "started": self.progress.measure(measures, "Ticket started"),
            "last_activity": self.progress.measure(measures, "Last activity"),
            "overall_s": self.progress.seconds(self.progress.measure(measures, "Overall ticket time")),
            "agent_s": self.progress.seconds(self.progress.measure(measures, "Time with agents working")),
            "between_s": self.progress.seconds(self.progress.measure(measures, "Time between runs")),
            "runs": int(self.progress.measure(measures, "Workflow runs") or 0),
            "tokens_total": self.progress.tokens(self.progress.measure(measures, "Tokens consumed")),
            "context_first_call": self.context_sizes(self.progress.measure(measures, "Context of a step's first call")),  # type: ignore
            "by_model": by_model,  # type: ignore
            "run_list": runs,  # type: ignore
        }

    def step(self, row: List[str]) -> JsonTypes.Object:
        """Return one step of a run's table: its icon, label, model, effort, turns, ending, time and tokens.

        Args:
            row (List[str]): The cells of the step's row: ten before the effort and the turns were recorded, twelve
                since.

        Returns:
            JsonTypes.Object: The step, its ``effort`` empty and its ``turns`` ``None`` in a ten-cell row.

        Notes:
            - Runs for every event: its outcome is logged one level up by ``timings``.
            - **A turns cell names how the step ended without its result** (``80 · 🧱 capped at 80 turns``, ``3 ·
              ended without its result``, L-81): ``capped`` and ``unfinished`` come from it.
        """
        icon, _, label = row[0].partition(" ")
        recorded = len(row) == 12
        turns_cell = row[3] if recorded else ""
        effort = row[2] if recorded and row[2] != "not known" else ""
        count = re.match(r"\d+", turns_cell)
        capped = "capped at" in turns_cell
        return {
            "icon": icon,
            "label": label,
            "model": row[1],
            "effort": effort,
            "turns": int(count.group(0)) if count else None,
            "capped": capped,
            "unfinished": capped or AgentFile.UNFINISHED in turns_cell,
            "elapsed_s": self.progress.seconds(row[6] if recorded else row[4]),
            "tokens": dict(
                zip(
                    (*self.TOKEN_NAMES, "total"),
                    (self.progress.tokens(cell) for cell in row[7 if recorded else 5 :]),
                    strict=False,
                )
            ),
        }

    def context_sizes(self, text: str) -> Optional[Dict[str, int]]:
        """Return the smallest, median and largest context of the steps' first calls (``34k · 37k · 54k``), or None.

        Args:
            text (str): The text.

        Returns:
            Optional[Dict[str, int]]: Smallest, median and largest context of the steps' first calls (``34k · 37k · 54k``), or None.
        """  # noqa: E501
        self.logger.debug("Returning the smallest.")
        parts = [part.strip() for part in text.split("·")]
        if len(parts) != 3 or not all(re.fullmatch(r"[\d.]+[kM]", part) for part in parts):
            return None
        return dict(
            zip(("smallest", "median", "largest"), (self.progress.tokens(part) for part in parts), strict=False)
        )
