from __future__ import annotations

# Standard library imports
import json
import os
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, Optional, Tuple

# First-party imports
from erp_ci.models.json_types import JsonTypes


class AgentRunReport:
    """The stop reason, turns, cost and effort of one agent run, and the verdict on them (BR-F25-30, BR-F25-11, D437).

    Attributes:
        SUBTYPES (Dict[str, str]): The stop reason of each known subtype of the result element.
        TIMEOUT_MINUTES (int): The timeout of the agent job, in minutes.
        logger (Logger): Logger instance.

    Notes:
        - **The text of a message is never read, logged or written**: only ``subtype``, ``num_turns`` and
          ``total_cost_usd`` of the last ``result`` element are.
        - **The effort level of the run is recorded beside its turns and cost** (TKT-7, L-84): ``agent.yml`` passes
          the level its caller set, so the routes can be compared level by level.
        - What the report recovers from (a missing or malformed file) and the verdict it gives are logged at ``INFO``:
          the command prints the verdict itself, and a ``WARNING`` would add a line to its stderr.
    """

    SUBTYPES: ClassVar[Dict[str, str]] = {
        "success": "completed",
        "error_max_turns": "turn_limit",
        "error_max_budget_usd": "budget",
        "error_during_execution": "error",
    }
    TIMEOUT_MINUTES: ClassVar[int] = 30

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the report.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_result(self, path: Path) -> Optional[JsonTypes.Object]:
        """Read the last ``result`` element of an execution file.

        Args:
            path (Path): The execution file.

        Returns:
            Optional[JsonTypes.Object]: The element, or ``None`` when the file is missing, malformed or has none.
        """
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError) as error:
            self.logger.info("The execution file cannot be read (%s).", type(error).__name__)
            return None
        if not isinstance(data, list):
            self.logger.info("The execution file holds no list.")
            return None
        found: Optional[JsonTypes.Object] = None
        for element in data:
            if isinstance(element, dict) and element.get("type") == "result":
                found = element
        self.logger.debug("The execution file holds %d elements.", len(data))
        return found

    def _number(self, value: JsonTypes.Value) -> float:
        """Return a number read from the file, or zero when it is not one.

        Args:
            value (JsonTypes.Value): The raw value.

        Returns:
            float: The number.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            self.logger.debug("The value is no number: it counts as zero.")
            return 0.0
        return float(value)

    def _append(self, variable: str, text: str) -> None:
        """Append text to the file a GitHub variable names, when it is set.

        Args:
            variable (str): The environment variable holding the file path.
            text (str): The text to append.
        """
        target = os.environ.get(variable)
        if target:
            with open(target, "a", encoding="utf-8") as handle:
                handle.write(text)
            self.logger.debug("Appended %d characters to the file of %s.", len(text), variable)

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self, outcome: str, execution_file: Path, effort: str = "") -> Tuple[str, int, float]:
        """Work out and publish how a run stopped, with its effort level.

        Args:
            outcome (str): The outcome of the agent step: ``success``, ``failure`` or ``cancelled``.
            execution_file (Path): The execution file of the action.
            effort (str): The effort level the run was started with, empty when none was set.

        Returns:
            Tuple[str, int, float]: The stop reason, the turns and the cost in US dollars.
        """
        element = self._read_result(execution_file)
        if element is None:
            stop_reason = "timeout" if outcome == "cancelled" else "error"
            turns, cost = 0, 0.0
        else:
            subtype = element.get("subtype")
            stop_reason = self.SUBTYPES.get(subtype, "error") if isinstance(subtype, str) else "error"
            turns = int(self._number(element.get("num_turns")))
            cost = self._number(element.get("total_cost_usd"))
        self._append("GITHUB_OUTPUT", f"stop_reason={stop_reason}\nturns={turns}\ncost_usd={cost}\neffort={effort}\n")
        runner = os.environ.get("RUNNER_NAME", "unknown")
        environment = os.environ.get("RUNNER_ENVIRONMENT", "unknown")
        self._append(
            "GITHUB_STEP_SUMMARY",
            f"Agent run stopped: {stop_reason}, {turns} turns, {cost} USD, effort {effort or 'not set'}, "
            f"on runner {runner} ({environment}).\n",
        )
        self.logger.info(
            "The agent run stopped on %s after %d turns, at effort %s.", stop_reason, turns, effort or "not set"
        )
        return stop_reason, turns, cost

    def verdict(self, result: str, stop_reason: str, max_turns: int) -> Optional[str]:
        """Judge a run and give the reason when it did not complete.

        Args:
            result (str): The result of the agent job.
            stop_reason (str): The stop reason ``run`` published, empty when it never ran.
            max_turns (int): The turn limit of the run.

        Returns:
            Optional[str]: ``None`` when the run completed, otherwise the message the command prints as an error.
        """
        if stop_reason == "completed":
            self._append("GITHUB_STEP_SUMMARY", "Agent run completed.\n")
            self.logger.info("The agent run completed.")
            return None
        messages: Dict[str, str] = {
            "turn_limit": f"The agent run stopped on its turn limit of {max_turns} turns.",
            "budget": "The agent run stopped on its budget.",
            "error": "The agent run failed.",
        }
        message = messages.get(
            stop_reason,
            f"The agent run stopped before it finished, on its {self.TIMEOUT_MINUTES}-minute timeout "
            f"or because it was cancelled (job result: {result}).",
        )
        self._append("GITHUB_STEP_SUMMARY", message + "\n")
        self.logger.info("The agent run did not complete (%s).", stop_reason or "no stop reason")
        return message
