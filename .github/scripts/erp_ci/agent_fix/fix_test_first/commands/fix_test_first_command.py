from __future__ import annotations

# Standard library imports
import argparse
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agent_fix.fix_test_first.fix_git import FixGit
from erp_ci.agent_fix.fix_test_first.fix_reporter import FixReporter
from erp_ci.agent_fix.fix_test_first.fix_test_first import FixTestFirst
from erp_ci.agent_fix.fix_test_first.models.exceptions import SEFixTestFirstError
from erp_ci.agent_fix.fix_test_first.models.fix_record import FixRecord
from erp_ci.commands.ci_command import CiCommand


class FixTestFirstCommand(CiCommand):
    """The command ``fix_test_first.py``: the red and green checks of a tests-first fix (BR-F25-08).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/agent_fix/fix_test_first.py red --base <ref> --head <ref> --runner <command>
            --record <file>
          python3 .github/scripts/agent_fix/fix_test_first.py green --red-record <file> --head <ref> --runner <command>
            --record <file>
        - The ``red`` check runs the test files of the agent's tests-only commit on the checkout and
          records ``red`` when they fail, ``not-reproduced`` when they pass and ``refused`` when the
          commit is not a tests-only change. The ``green`` check runs the same files on the fix and
          records ``green`` when they pass, ``still-red`` when they do not and ``refused`` when the red
          record is not red or the fix changes a test file.
        - It prints ``verdict: <verdict>``, writes the record, and appends ``verdict`` and ``commit`` to
          ``GITHUB_OUTPUT`` and a summary to ``GITHUB_STEP_SUMMARY``.
        - **The exit code is 0 whenever a verdict is written**, a refusal included, and 2 on a usage or git error.
    """

    DESCRIPTION: ClassVar[str] = (
        "Check that a tests-only commit reproduces the bug (red) and that the fix makes it pass unchanged (green)."
    )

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
        """Build the argument parser, with its two sub-commands.

        Returns:
            argparse.ArgumentParser: The parser.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        modes = parser.add_subparsers(dest="mode", required=True)
        red = modes.add_parser("red", help="Run the tests of the tests-only commit before any fix.")
        red.add_argument("--base", required=True)
        green = modes.add_parser("green", help="Run the same tests on the fix.")
        green.add_argument("--red-record", required=True)
        for sub in (red, green):
            sub.add_argument("--head", required=True)
            sub.add_argument("--runner", required=True)
            sub.add_argument("--record", required=True)
        self.logger.debug("Built the parser of the red and green checks.")
        return parser

    def _check(self, args: argparse.Namespace, git: FixGit, reporter: FixReporter) -> FixRecord:
        """Run the check the arguments name.

        Args:
            args (argparse.Namespace): The parsed arguments.
            git (FixGit): The reader of the repository.
            reporter (FixReporter): The reader of the red record.

        Returns:
            FixRecord: The record of the check.
        """
        checks = FixTestFirst(git, args.runner)
        self.logger.debug("Running the %s check.", args.mode)
        if args.mode == "red":
            return checks.red(args.base, args.head)
        return checks.green(reporter.read(Path(args.red_record)), args.head)

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run the red or the green check and write its record.

        Args:
            argv (List[str]): ``red`` or ``green`` and the options of that check.

        Returns:
            int: 0 once a verdict is written, 2 on a usage or git error.
        """
        args = self._parser().parse_args(argv)
        reporter = FixReporter()
        try:
            record = self._check(args, FixGit(Path.cwd()), reporter)
        except SEFixTestFirstError as error:
            self.logger.error("The check failed: %s.", type(error).__name__)
            print(str(error), file=sys.stderr)
            return 2
        reporter.write(record, Path(args.record))
        self.logger.info("Wrote the verdict %s.", record.verdict)
        print(f"verdict: {record.verdict}")
        print(f"reason: {record.reason}")
        return 0
