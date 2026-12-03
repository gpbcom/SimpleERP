from __future__ import annotations

# Standard library imports
import argparse
import os
import time
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.agents.agents_token_probe import AgentsTokenProbe
from erp_ci.commands.ci_command import CiCommand


class AgentsTokenProbeCommand(CiCommand):
    """The command ``agents_token_probe.py``: prove a live agents' token writes but cannot approve, merge or push.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Prove a live agents' token writes but cannot approve, merge or push to a protected branch (BR-F25-05, D435).

        Usage:
            GH_TOKEN=<the agents' installation token> python3 .github/scripts/agents/agents_token_probe.py
                --repo <owner/name> [--suffix <text>]

        The suffix defaults to ``GITHUB_RUN_ID``, then to the epoch seconds. Nothing is written unless ``develop`` and
        ``master`` both hold a pull request rule. The probe then creates a branch, a file, an issue and a pull request,
        tries to approve and merge the pull request and to move ``develop`` and ``master``, and expects GitHub to refuse
        each of those four. It closes and deletes what it made, and exits 0 only if everything is as expected.

        The suffix of the probe's names is ``--suffix``, else ``GITHUB_RUN_ID``, else the epoch seconds. The exit code
        is the probe's: 0 only if everything is as expected.
    """

    DESCRIPTION: ClassVar[str] = (
        "Prove a live agents' token writes but cannot approve, merge or push to a protected branch."
    )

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
        """Run the probe against the repository given on the command line.

        Args:
            argv (List[str]): ``--repo <owner/name> [--suffix <text>]``.

        Returns:
            int: The exit code of the probe.
        """
        self.logger.debug("Reading the arguments of the token probe.")
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--suffix", default=None)
        args = parser.parse_args(argv)
        suffix = args.suffix or os.environ.get("GITHUB_RUN_ID") or str(int(time.time()))
        return AgentsTokenProbe(args.repo, suffix, print).run()
