from __future__ import annotations

# Standard library imports
import argparse
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.triage.triage_prompt import TriagePrompt


class TriagePromptCommand(CiCommand):
    """The command ``prompt.py``: build the fenced triage prompt of one request.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/triage/prompt.py --repo <owner/name> --event <file> --template <file>
                --prompt-out <file> --candidates-out <file>

        Writes the prompt and the candidate numbers through ``TriagePrompt``. The exit code is 0 when both files are
        written, and non-zero with a message when ``gh`` fails.
    """

    DESCRIPTION: ClassVar[str] = "Build the fenced triage prompt of one request."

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
        """Build the prompt and the candidates files.

        Args:
            argv (List[str]): The five options of the command.

        Returns:
            int: 0 once both files are written.
        """
        self.logger.debug("Building the triage prompt from %d arguments.", len(argv))
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--repo", required=True)
        parser.add_argument("--event", type=Path, required=True)
        parser.add_argument("--template", type=Path, required=True)
        parser.add_argument("--prompt-out", type=Path, required=True)
        parser.add_argument("--candidates-out", type=Path, required=True)
        args = parser.parse_args(argv)
        TriagePrompt(args.repo, args.event, args.template, args.prompt_out, args.candidates_out).build()
        return 0
