"""Report how an agent run of the CI stopped, from its execution file (BR-F25-30, BR-F25-11, D437).

Usage:
    python3 .github/scripts/agent_run_report.py run --outcome <outcome> --execution-file <path> --max-turns <n>
    python3 .github/scripts/agent_run_report.py verdict --result <result> --stop-reason <reason> --max-turns <n>

``run`` reads the last ``result`` element of the execution file and reads only its ``subtype``, ``num_turns`` and
``total_cost_usd``. It never prints, logs or writes the text of a message. It appends ``stop_reason``, ``turns`` and
``cost_usd`` to ``GITHUB_OUTPUT``, and one line to ``GITHUB_STEP_SUMMARY`` with the runner's name and environment.
The stop reasons are ``completed``, ``turn_limit``, ``budget``, ``error`` and ``timeout``. A missing or malformed file
gives ``timeout`` when the step was cancelled and ``error`` otherwise, never a traceback.

``verdict`` prints ``::error::`` and exits 1 when the run stopped on its timeout, its turns, its budget or an error.
"""

from __future__ import annotations

# Standard library imports
import argparse
import json
import os
import sys
from pathlib import Path
from typing import Dict, Optional, Sequence, Tuple


class AgentRunReport:
    """The stop reason, turns and cost of one agent run, and the verdict on them.

    Attributes:
        SUBTYPES (Dict[str, str]): The stop reason of each known subtype of the result element.
        TIMEOUT_MINUTES (int): The timeout of the agent job, in minutes.
    """

    SUBTYPES: Dict[str, str] = {
        "success": "completed",
        "error_max_turns": "turn_limit",
        "error_max_budget_usd": "budget",
        "error_during_execution": "error",
    }
    TIMEOUT_MINUTES = 30

    ############################
    # Internal Helpers Methods #
    ############################

    def _read_result(self, path: Path) -> Optional[Dict[str, object]]:
        """Read the last ``result`` element of an execution file.

        Args:
            path (Path): The execution file.

        Returns:
            Optional[Dict[str, object]]: The element, or ``None`` when the file is missing, malformed or has none.
        """
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return None
        if not isinstance(data, list):
            return None
        found: Optional[Dict[str, object]] = None
        for element in data:
            if isinstance(element, dict) and element.get("type") == "result":
                found = element
        return found

    def _number(self, value: object) -> float:
        """Return a number read from the file, or zero when it is not one.

        Args:
            value (object): The raw value.

        Returns:
            float: The number.
        """
        if isinstance(value, bool) or not isinstance(value, (int, float)):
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

    ############################
    # Publicly Exposed Methods #
    ############################

    def run(self, outcome: str, execution_file: Path) -> Tuple[str, int, float]:
        """Work out and publish how a run stopped.

        Args:
            outcome (str): The outcome of the agent step: ``success``, ``failure`` or ``cancelled``.
            execution_file (Path): The execution file of the action.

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
        self._append("GITHUB_OUTPUT", f"stop_reason={stop_reason}\nturns={turns}\ncost_usd={cost}\n")
        runner = os.environ.get("RUNNER_NAME", "unknown")
        environment = os.environ.get("RUNNER_ENVIRONMENT", "unknown")
        self._append(
            "GITHUB_STEP_SUMMARY",
            f"Agent run stopped: {stop_reason}, {turns} turns, {cost} USD, on runner {runner} ({environment}).\n",
        )
        return stop_reason, turns, cost

    def verdict(self, result: str, stop_reason: str, max_turns: int) -> int:
        """Judge a run and print the reason when it did not complete.

        Args:
            result (str): The result of the agent job.
            stop_reason (str): The stop reason ``run`` published, empty when it never ran.
            max_turns (int): The turn limit of the run.

        Returns:
            int: 0 when the run completed, 1 otherwise.
        """
        if stop_reason == "completed":
            self._append("GITHUB_STEP_SUMMARY", "Agent run completed.\n")
            return 0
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
        print(f"::error::{message}")
        self._append("GITHUB_STEP_SUMMARY", message + "\n")
        return 1

    def main(self, argv: Optional[Sequence[str]] = None) -> int:
        """Run the sub-command named on the command line.

        Args:
            argv (Optional[Sequence[str]]): The arguments, ``sys.argv`` without the program by default.

        Returns:
            int: The exit code.
        """
        parser = argparse.ArgumentParser(description=__doc__)
        commands = parser.add_subparsers(dest="command", required=True)
        run = commands.add_parser("run")
        run.add_argument("--outcome", required=True)
        run.add_argument("--execution-file", required=True)
        run.add_argument("--max-turns", type=int, default=0)
        verdict = commands.add_parser("verdict")
        verdict.add_argument("--result", required=True)
        verdict.add_argument("--stop-reason", default="")
        verdict.add_argument("--max-turns", type=int, required=True)
        args = parser.parse_args(argv)
        if args.command == "run":
            self.run(args.outcome, Path(args.execution_file))
            return 0
        return self.verdict(args.result, args.stop_reason, args.max_turns)


if __name__ == "__main__":
    sys.exit(AgentRunReport().main())
