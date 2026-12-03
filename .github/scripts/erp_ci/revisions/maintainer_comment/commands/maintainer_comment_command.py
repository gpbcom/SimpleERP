from __future__ import annotations

# Standard library imports
import argparse
import json
import secrets
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, Dict, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.revisions.maintainer_comment.maintainer_comment import MaintainerComment


class MaintainerCommentCommand(CiCommand):
    """The command ``maintainer_comment.py``: decide what a maintainer's comment asks of the agents' work (D434).

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        - Usage, one command per line:
          python3 .github/scripts/revisions/maintainer_comment.py --repo <owner/name> --event <path> --output <file>
            [--agents-login <login>]
        - The event is an ``issue_comment`` payload. The first non-empty line of the comment is a
          command, ``/approve [reason]``, ``/refuse <reason>`` or ``/revise <request>``, case-
          insensitive, and the rest of the body joins the reason or the request. The commenter must be
          an admin or a maintainer of the repository, and the issue or pull request must be the agents'
          work. The decision is ``approve``, ``refuse``, ``revise``, ``stuck`` or ``none``, and is
          appended to ``--output`` in the ``$GITHUB_OUTPUT`` format with ``number``, ``kind``,
          ``maintainer``, ``decided_at``, ``reason``, ``request``, ``branch``, ``pull_request``,
          ``head_sha``, ``comment_url`` and ``problem``. A value of several lines uses the heredoc form
          with a random delimiter.
        It exits 0 on every decision. The comment is never passed to a shell.
    """

    DESCRIPTION: ClassVar[str] = "Decide what a maintainer's comment asks of the agents' work (UC-F25-12, D434)."

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the command.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        super().__init__(logger if logger else getLogger(__name__))

    ############################
    # Internal Helpers Methods #
    ############################

    def _format(self, outputs: Dict[str, str]) -> str:
        """Write outputs in the ``$GITHUB_OUTPUT`` format.

        Args:
            outputs (Dict[str, str]): Each output name with its value.

        Returns:
            str: One ``name=value`` line, or a heredoc block with a random delimiter for a multi-line value.
        """
        lines: List[str] = []
        for name, value in outputs.items():
            if "\n" not in value and "\r" not in value:
                lines.append(f"{name}={value}")
                continue
            delimiter = f"EOF_{secrets.token_hex(16)}"
            lines.extend([f"{name}<<{delimiter}", value, delimiter])
        self.logger.debug("Formatted %d outputs.", len(outputs))
        return "\n".join(lines) + "\n"

    ############################
    # Publicly Exposed Methods #
    ############################

    def handle(self, argv: List[str]) -> int:
        """Decide what the comment asks and append it to the output file.

        Args:
            argv (List[str]): ``--repo``, ``--event``, ``--output`` and ``--agents-login``.

        Returns:
            int: 0, on every decision.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--event", required=True)
        parser.add_argument("--output", required=True)
        parser.add_argument("--agents-login", default="")
        args = parser.parse_args(argv)
        self.logger.debug("Deciding what the comment of the event file asks.")
        event = json.loads(Path(args.event).read_text(encoding="utf-8"))
        decision = MaintainerComment(args.repo, args.agents_login).decide(event)
        with Path(args.output).open("a", encoding="utf-8") as output:
            output.write(self._format(decision.outputs()))
        self.logger.info("Decided %s.", decision.decision)
        print(f"Decision: {decision.decision}.")
        return 0
