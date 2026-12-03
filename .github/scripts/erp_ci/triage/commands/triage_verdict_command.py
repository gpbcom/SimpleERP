from __future__ import annotations

# Standard library imports
import argparse
import json
import math
import sys
from logging import Logger, getLogger
from pathlib import Path
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.commands.ci_command import CiCommand
from erp_ci.triage.triage_verdict import TriageVerdict


class TriageVerdictCommand(CiCommand):
    """The command ``verdict.py``: turn the triage agent's final text into a decision.

    Attributes:
        DESCRIPTION (str): The description ``--help`` prints.
        logger (Logger): Logger instance.

    Notes:
        Usage:
            python3 .github/scripts/triage/verdict.py --issue N --answer FILE --candidates FILE --threshold T
                --output FILE

        The exit code is 0 once the decision is written, and 2 for a threshold outside (0, 1].
    """

    DESCRIPTION: ClassVar[str] = "Turn a triage answer into a decision."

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
        """Write the decision for the answer file.

        Args:
            argv (List[str]): ``--issue``, ``--answer``, ``--candidates``, ``--threshold`` and ``--output``.

        Returns:
            int: The exit code.
        """
        parser = argparse.ArgumentParser(description=self.DESCRIPTION)
        parser.add_argument("--issue", type=int, required=True, help="The request being triaged.")
        parser.add_argument("--answer", required=True, help="The file holding the agent's final text.")
        parser.add_argument("--candidates", required=True, help="The JSON file listing the candidate numbers.")
        parser.add_argument("--threshold", required=True, help="The similarity threshold, in (0, 1].")
        parser.add_argument("--output", required=True, help="The file the decision is written to.")
        args = parser.parse_args(argv)
        try:
            threshold = float(args.threshold)
        except ValueError:
            threshold = math.nan
        if not math.isfinite(threshold) or not 0 < threshold <= 1:
            self.logger.error("Invalid threshold: %r.", args.threshold)
            sys.stderr.write(f"Invalid threshold: {args.threshold!r}. Must be in (0, 1].\n")
            return 2
        loaded = json.loads(Path(args.candidates).read_text(encoding="utf-8"))
        candidates = [item for item in loaded if isinstance(item, int) and not isinstance(item, bool)]
        text = Path(args.answer).read_text(encoding="utf-8")
        decision = TriageVerdict(args.issue, candidates, threshold).decide(text)
        Path(args.output).write_text(json.dumps(decision, indent=2) + "\n", encoding="utf-8")
        self.logger.info("Wrote the decision %s for issue %d.", decision["decision"], args.issue)
        return 0
