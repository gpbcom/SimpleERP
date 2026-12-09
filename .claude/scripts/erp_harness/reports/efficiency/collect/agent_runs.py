from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_harness.models.json_types import JsonTypes
from erp_harness.reports.progress.timings.timings_report import TimingsReport


class AgentRuns:
    """The runs of a group of agents (one kind, one ticket, or one role at one effort level): tokens, turns, endings.

    Attributes:
        NOT_RECORDED (str): The effort level of a step whose timings predate the measure.
        logger (Logger): Logger instance.

    Notes:
        - **TKT-7 changes an effort level only on these figures** (L-83): per role and level, the runs, the median
          tokens and turns, the agents capped at their ``maxTurns``, those that ended without their result, and the
          check or review rounds that failed.
        - A step without a turn count (timings written before turns were recorded) counts in the runs and the tokens,
          never in the turns.
    """

    NOT_RECORDED: ClassVar[str] = "not recorded"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the counter.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _median(self, values: List[int]) -> Optional[int]:
        """Return the median of whole numbers, the lower middle one of an even count.

        Args:
            values (List[int]): The numbers.

        Returns:
            Optional[int]: The median, ``None`` without numbers.

        Notes:
            - Runs for every event: its outcome is logged one level up by ``summary``.
        """
        ordered = sorted(values)
        return ordered[(len(ordered) - 1) // 2] if ordered else None

    ############################
    # Publicly Exposed Methods #
    ############################

    def add(
        self, buckets: Dict[str, JsonTypes.Object], key: str, step: JsonTypes.Object, labels: Dict[str, str]
    ) -> None:
        """Count one step of the timings in the bucket of its group, made when missing.

        Args:
            buckets (Dict[str, JsonTypes.Object]): The buckets by group, changed in place.
            key (str): The group of the step.
            step (JsonTypes.Object): The step, as ``TimingsReader.step`` reads it.
            labels (Dict[str, str]): What names the group (``role``, ``effort``), copied into a new bucket.

        Notes:
            - Runs for every event: its outcome is logged one level up by ``summary``.
        """
        bucket = buckets.setdefault(
            key,
            {**labels, "runs": 0, "tokens": [], "turns": [], "capped": 0, "unfinished": 0, "rounds_failed": 0},
        )
        bucket["runs"] += 1  # type: ignore
        bucket["tokens"].append(int(step["tokens"].get("total", 0)))  # type: ignore
        if step.get("turns") is not None:
            bucket["turns"].append(int(step["turns"]))  # type: ignore
        bucket["capped"] += 1 if step.get("capped") else 0  # type: ignore
        bucket["unfinished"] += 1 if step.get("unfinished") else 0  # type: ignore
        bucket["rounds_failed"] += 1 if step.get("icon") == TimingsReport.ROUND_FAILED else 0  # type: ignore

    def summary(self, buckets: Dict[str, JsonTypes.Object]) -> Dict[str, JsonTypes.Object]:
        """Return each group's runs, median tokens, median and largest turns, capped, unfinished and failed rounds.

        Args:
            buckets (Dict[str, JsonTypes.Object]): The buckets by group, as ``add`` fills them.

        Returns:
            Dict[str, JsonTypes.Object]: Each group with its figures, its turns ``None`` when none was recorded.
        """
        self.logger.debug("Summing the runs of %d groups of agents.", len(buckets))
        found: Dict[str, JsonTypes.Object] = {}
        for key, bucket in buckets.items():
            turns: List[int] = bucket["turns"]  # type: ignore
            found[key] = {
                **{name: value for name, value in bucket.items() if name not in ("tokens", "turns")},
                "median_tokens": self._median(bucket["tokens"]),  # type: ignore
                "median_turns": self._median(turns),
                "max_turns": max(turns) if turns else None,
            }
        return found
