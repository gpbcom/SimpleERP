from __future__ import annotations

# Standard library imports
import argparse
import json
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.models.json_types import JsonTypes
from erp_ci.spec_checks.report.report import SpecCheckReport
from erp_ci.spec_checks.spec_ids.models.exceptions import SESpecIdsFailed


class ReportCommand(CiCommand):
    """The command ``report.py``: build the spec check report of an agent's spec pull request (E-F25-13, UC-F25-23).

    Attributes:
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/spec_checks/report.py --root <repo> --pull-request <owner/name#n>
            --tools <tools.json> --statements <statements.json>
            [--findings <findings.json>] --out <report.json> --comment <comment.md>

        Exit codes: 0 when the report passed, 1 when it goes back to the agent, 2 on a usage error, an unreadable
        tools or statements file, or a resolver that failed. A missing or unreadable findings file means the AI
        checker did not run, so the report never passes.
    """

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger)
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _read(self, path: Path) -> JsonTypes.Object:
        """Read a JSON object from a file.

        Args:
            path (Path): The file.

        Returns:
            JsonTypes.Object: The object.

        Raises:
            ValueError: When the file holds no JSON object.
            OSError: When the file cannot be read.
        """
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            self.logger.error("%s holds no JSON object.", path)
            raise ValueError(f"{path} holds no JSON object.")
        return {str(key): value for key, value in data.items()}

    def _parser(self) -> argparse.ArgumentParser:
        """Return the parser of the command line.

        Returns:
            argparse.ArgumentParser: The parser.
        """
        parser = argparse.ArgumentParser(prog="report.py", description="Build the spec check report.")
        parser.add_argument("--root", required=True, type=Path, help="The root of the repository.")
        parser.add_argument("--pull-request", required=True, help="The pull request, owner/name#number.")
        parser.add_argument("--tools", required=True, type=Path, help="The tool checks, JSON.")
        parser.add_argument("--statements", required=True, type=Path, help="The new statements, JSON.")
        parser.add_argument("--findings", type=Path, help="The AI checker's findings, JSON.")
        parser.add_argument("--out", required=True, type=Path, help="Where to write the report, JSON.")
        parser.add_argument("--comment", required=True, type=Path, help="Where to write the comment, Markdown.")
        self.logger.debug("Built the parser of the report.")
        return parser

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Build the report, write its JSON and its comment, and return the exit code.

        Args:
            argv (List[str]): The arguments of the command line, without the program name.

        Returns:
            int: 0 when passed, 1 when back to the agent, 2 on a usage error or an unreadable input.

        Raises:
            ValueError: The root is not a folder. It is caught in the method, which returns 2.
        """
        args = self._parser().parse_args(argv)
        try:
            if not args.root.is_dir():
                self.logger.error("%s is not a folder.", args.root)
                raise ValueError(f"{args.root} is not a folder.")
            tools = self._read(args.tools)
            statements = self._read(args.statements)
        except (OSError, ValueError) as error:
            self.logger.error("Unreadable input: %s.", type(error).__name__)
            print(f"Unreadable input: {error}", file=sys.stderr)
            return 2
        findings: Optional[JsonTypes.Object] = None
        if args.findings is not None:
            try:
                findings = self._read(args.findings)
            except (OSError, ValueError):
                self.logger.warning("The findings file is unreadable, so the AI checker did not run.")
        step = SpecCheckReport(args.root)
        try:
            report = step.build(args.pull_request, tools, statements, findings)
        except SESpecIdsFailed as error:
            print(f"The IDs could not be resolved: {error}", file=sys.stderr)
            return 2
        args.out.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        args.comment.write_text(step.comment(report), encoding="utf-8")
        return 0 if report["result"] == SpecCheckReport.PASSED else 1
