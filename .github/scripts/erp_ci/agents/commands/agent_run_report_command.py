from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agents.agent_run_report import AgentRunReport
from erp_ci.commands.ci_command import CiCommand


class AgentRunReportCommand(CiCommand):
    """The command ``agent_run_report.py``: report how an agent run of the CI stopped, and judge it.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        report (AgentRunReport): The report the sub-commands run.
        logger (Logger): Logger instance.

    Notes:
        Report how an agent run of the CI stopped, from its execution file (BR-F25-30, BR-F25-11, D437).

        Usage:
            python3 .github/scripts/agents/agent_run_report.py run --outcome <outcome> --execution-file <path>
                --max-turns <n> [--effort <level>]
            python3 .github/scripts/agents/agent_run_report.py verdict --result <result> --stop-reason <reason>
                --max-turns <n>

        ``run`` reads the last ``result`` element of the execution file and reads only its ``subtype``, ``num_turns``
        and ``total_cost_usd``. It never prints, logs or writes the text of a message. It appends ``stop_reason``,
        ``turns``, ``cost_usd`` and ``effort`` to ``GITHUB_OUTPUT``, and one line to ``GITHUB_STEP_SUMMARY`` with the
        effort level and the runner's name and environment. The stop reasons are ``completed``, ``turn_limit``,
        ``budget``, ``error`` and ``timeout``. A missing or malformed file gives ``timeout`` when the step was cancelled
        and ``error`` otherwise, never a traceback.

        ``verdict`` prints ``::error::`` and exits 1 when the run stopped on its timeout, its turns, its budget or an
        error.

        ``run`` always exits 0. ``verdict`` prints ``::error::`` and exits 1 when the run stopped on its timeout, its
        turns, its budget or an error, and exits 0 when it completed.
    """

    DESCRIPTION: ClassVar[str] = """Report how an agent run of the CI stopped, from its execution file
(BR-F25-30, BR-F25-11, D437).

Usage:
    python3 .github/scripts/agents/agent_run_report.py run --outcome <outcome> --execution-file <path> --max-turns <n>
        [--effort <level>]
    python3 .github/scripts/agents/agent_run_report.py verdict --result <result> --stop-reason <reason> --max-turns <n>

``run`` reads the last ``result`` element of the execution file and reads only its ``subtype``, ``num_turns`` and
``total_cost_usd``. It never prints, logs or writes the text of a message. It appends ``stop_reason``, ``turns``,
``cost_usd`` and ``effort`` to ``GITHUB_OUTPUT``, and one line to ``GITHUB_STEP_SUMMARY`` with the effort level and
the runner's name and environment.
The stop reasons are ``completed``, ``turn_limit``, ``budget``, ``error`` and ``timeout``. A missing or malformed file
gives ``timeout`` when the step was cancelled and ``error`` otherwise, never a traceback.

``verdict`` prints ``::error::`` and exits 1 when the run stopped on its timeout, its turns, its budget or an error.
"""

    def __init__(self, report: Optional[AgentRunReport] = None, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            report (Optional[AgentRunReport]): The report to run. A new one by default.
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))
        self.report = report if report else AgentRunReport()

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run the sub-command named on the command line.

        Args:
            argv (List[str]): ``run`` or ``verdict`` and their options.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Reading the arguments of the run report.")
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        commands = parser.add_subparsers(dest="command", required=True)
        run = commands.add_parser("run")
        run.add_argument("--outcome", required=True)
        run.add_argument("--execution-file", required=True)
        run.add_argument("--max-turns", type=int, default=0)
        run.add_argument("--effort", default="")
        verdict = commands.add_parser("verdict")
        verdict.add_argument("--result", required=True)
        verdict.add_argument("--stop-reason", default="")
        verdict.add_argument("--max-turns", type=int, required=True)
        args = parser.parse_args(argv)
        if args.command == "run":
            self.report.run(args.outcome, Path(args.execution_file), args.effort)
            return 0
        message = self.report.verdict(args.result, args.stop_reason, args.max_turns)
        if message is None:
            return 0
        print(f"::error::{message}")
        return 1
