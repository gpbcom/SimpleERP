from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.runs.models.exceptions import SECheckpointRefused, SECheckpointUnreadable
from erp_ci.runs.run_checkpoint import RunCheckpoint


class RunCheckpointCommand(CiCommand):
    """The command ``run_checkpoint.py <save|mark|load>``: the run checkpoint of the agent team.

    Attributes:
        USAGE (str): The help text of the command line.
        logger (Logger): Logger instance.

    Notes:
        Save, mark and load the run checkpoint of the agent team (E-F25-23, UC-F25-37, BR-F25-30).

        Usage:
            python3 .github/scripts/run_checkpoint.py save --repo R --issue N --file F
            python3 .github/scripts/run_checkpoint.py mark --repo R --issue N --run ID --stage S [--state S]
                [--stop-cause C] [--verified-commit SHA] [--candidate-commit SHA] [--integration-branch B]
                [--pull-request N]
            python3 .github/scripts/run_checkpoint.py load --repo R --issue N --run ID --out F

        The checkpoint is one comment per run on the ticket's issue, never a file of the checkout nor a commit. An empty
        option of ``mark`` means not given. ``--file`` and ``--out`` stay outside the checkout.

        Exit codes: 0 done, 1 refused with nothing written, 2 usage, 3 unreadable, 4 no checkpoint for the run.
    """

    USAGE: ClassVar[str] = """Save, mark and load the run checkpoint of the agent team (E-F25-23, UC-F25-37, BR-F25-30).

Usage:
    python3 .github/scripts/run_checkpoint.py save --repo R --issue N --file F
    python3 .github/scripts/run_checkpoint.py mark --repo R --issue N --run ID --stage S [--state S] [--stop-cause C]
        [--verified-commit SHA] [--candidate-commit SHA] [--integration-branch B] [--pull-request N]
    python3 .github/scripts/run_checkpoint.py load --repo R --issue N --run ID --out F

The checkpoint is one comment per run on the ticket's issue, never a file of the checkout nor a commit. An empty
option of ``mark`` means not given. ``--file`` and ``--out`` stay outside the checkout.

Exit codes: 0 done, 1 refused with nothing written, 2 usage, 3 unreadable, 4 no checkpoint for the run.
"""

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _parser(self) -> argparse.ArgumentParser:
        """Build the command line.

        Returns:
            argparse.ArgumentParser: The parser, with its three subcommands.
        """
        self.logger.debug("Building the argument parser.")
        parser = argparse.ArgumentParser(prog="run_checkpoint.py", usage=self.USAGE)
        commands = parser.add_subparsers(dest="command", required=True)
        for name in ("save", "mark", "load"):
            command = commands.add_parser(name, usage=self.USAGE)
            command.add_argument("--repo", required=True)
            command.add_argument("--issue", required=True, type=int)
            if name != "save":
                command.add_argument("--run", required=True)
        commands.choices["save"].add_argument("--file", required=True, type=Path)
        commands.choices["load"].add_argument("--out", required=True, type=Path)
        mark = commands.choices["mark"]
        mark.add_argument("--stage", required=True)
        for option in (
            "state",
            "stop-cause",
            "verified-commit",
            "candidate-commit",
            "integration-branch",
            "pull-request",
        ):
            mark.add_argument(f"--{option}", default="")
        return parser

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run one sub-command and return its exit code.

        Args:
            argv (List[str]): The command line without the program name.

        Returns:
            int: ``0`` done, ``1`` refused, ``3`` unreadable, ``4`` when the run has no checkpoint.
        """
        self.logger.debug("Running a checkpoint command from %d arguments.", len(argv))
        arguments = self._parser().parse_args(argv)
        store = RunCheckpoint(arguments.repo, arguments.issue)
        try:
            match arguments.command:
                case "save":
                    store.save(arguments.file)
                    return RunCheckpoint.DONE
                case "mark":
                    options = {
                        "state": arguments.state,
                        "stop_cause": arguments.stop_cause,
                        "verified_commit": arguments.verified_commit,
                        "candidate_commit": arguments.candidate_commit,
                        "integration_branch": arguments.integration_branch,
                        "draft_pull_request": arguments.pull_request,
                    }
                    return store.mark(arguments.run, arguments.stage, options)
                case _:
                    return store.load(arguments.run, arguments.out)
        except (SECheckpointRefused, ValueError) as error:
            self.logger.warning("The checkpoint command is refused: %s.", type(error).__name__)
            print(f"Refused: {error}", file=sys.stderr)
            return RunCheckpoint.REFUSED
        except (SECheckpointUnreadable, RuntimeError) as error:
            self.logger.warning("The checkpoint cannot be read: %s.", type(error).__name__)
            print(str(error), file=sys.stderr)
            return RunCheckpoint.UNREADABLE
