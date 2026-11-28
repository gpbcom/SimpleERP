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
            print(str(error), file=sys.stderr)
            return self.USAGE_EXIT
        if args.releasing:
            summary = ReleaseWriter(root, git).write(version, args.reports.resolve(), args.date)
            print(
                f"v{version}: {summary.changes} changes, {summary.tickets} tickets, {summary.suites} test suites, "
                f"written to {summary.folder}"
            )
            return 0
        if f"v{version}" in git.tags():
            print(f"v{version} is already released: ask for another version.", file=sys.stderr)
            return 1
        print(f"version={version}")
        return 0
