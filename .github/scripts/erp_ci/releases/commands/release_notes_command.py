from __future__ import annotations

# Standard library imports
import argparse
import sys
from datetime import date
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.releases.models.exceptions import SEReleaseVersionInvalid
from erp_ci.releases.release_git import ReleaseGit
from erp_ci.releases.release_writer import ReleaseWriter


class ReleaseNotesCommand(CiCommand):
    """The command ``release_notes.py``: pick the version of a release and write what it delivers (TKT-26).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        USAGE_EXIT (int): The exit code of a malformed version.
        logger (Logger): Logger instance.

    Notes:
        Write what a release delivers to master: changelog, release notes and test reports (TKT-26).

        Usage:
            python3 .github/scripts/releases/release_notes.py version [--requested <x.y.z>] [--root <repo root>]
            python3 .github/scripts/releases/release_notes.py write --version <x.y.z> --reports <dir>
                [--root <repo root>] [--date <yyyy-mm-dd>]

        ``version`` prints ``version=<x.y.z>``: the requested one, or the next minor version after the last ``v*`` tag
        (``0.1.0`` when there is none). It exits 1 when the tag already exists and 2 on a malformed version.

        ``write`` compares ``HEAD`` with the previous release (the last ``v*`` tag, else ``origin/master``, else the
        first commit) and writes, from the repository and the CI test reports only:

        - ``CHANGELOG.md``: a new section on top, one line per commit of each pull request merged since, grouped by
          kind;
        - ``docs/releases/v<x.y.z>/RELEASE_NOTES.md``: the tickets delivered (with the features, use cases, business
          rules and requirements their ``TICKET.md`` links), the test summary, the changes by kind;
        - ``docs/releases/v<x.y.z>/TEST_REPORT.md``: one row per test suite (passed, failed, skipped, time) and the
          overall verdict, from the JUnit XML and the logs that CI uploads as ``test-report-*`` artifacts;
        - ``docs/releases/v<x.y.z>/tests/``: those raw reports.

        It exits 1, writing nothing, when ``--reports`` holds no report: a release never reaches master without its
        tests.

        ``version`` exits 1 when the tag already exists and 2 on a malformed version. ``write`` exits 1, writing
        nothing, when its reports folder holds no report.
    """

    DESCRIPTION: ClassVar[str] = (
        "Write what a release delivers to master: changelog, release notes and test reports (TKT-26)."
    )
    USAGE_EXIT: ClassVar[int] = 2

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Run the ``version`` or the ``write`` sub-command.

        Args:
            argv (List[str]): ``--root <dir>`` and ``version`` or ``write`` with their options.

        Returns:
            int: The exit code.
        """
        self.logger.debug("Preparing a release from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--root", type=Path, default=Path.cwd())
        sub = parser.add_subparsers(dest="command", required=True)
        pick = sub.add_parser("version")
        pick.add_argument("--requested", default="")
        pick.set_defaults(releasing=False)
        out = sub.add_parser("write")
        out.add_argument("--version", dest="requested", required=True)
        out.add_argument("--reports", type=Path, required=True)
        out.add_argument("--date", default=date.today().isoformat())
        out.set_defaults(releasing=True)
        args = parser.parse_args(argv)
        root = args.root.resolve()
        git = ReleaseGit(root)
        try:
            version = git.next_version(args.requested)
        except SEReleaseVersionInvalid as error:
            self.logger.warning("The requested version is invalid.")
            print(str(error), file=sys.stderr)
            return self.USAGE_EXIT
        if args.releasing:
            summary = ReleaseWriter(root, git).write(version, args.reports.resolve(), args.date)
            self.logger.info("Wrote the release v%s.", version)
            print(
                f"v{version}: {summary.changes} changes, {summary.tickets} tickets, {summary.suites} test suites, "
                f"written to {summary.folder}"
            )
            return 0
        if f"v{version}" in git.tags():
            self.logger.warning("The version v%s is already released.", version)
            print(f"v{version} is already released: ask for another version.", file=sys.stderr)
            return 1
        print(f"version={version}")
        return 0
