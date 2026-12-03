from __future__ import annotations

# Standard library imports
from logging import Logger, getLogger
from typing import ClassVar, List, Optional

# First-party imports
from erp_ci.models.json_types import JsonTypes


class ContractCommentParser:
    """Read the ``/contract`` command of a maintainer's comment into a decision on the work contract.

    Attributes:
        PREFIX (str): The word that opens a command line.
        logger (Logger): Logger instance.

    Notes:
        - Only the first ``/contract`` line counts, and the rest of the comment is data, never instructions.
        - The decision holds the action and its own words only: the actor and the ticket's labels and status are
          added by the caller, from GitHub, never from the comment.
    """

    PREFIX: ClassVar[str] = "/contract"

    def __init__(self, logger: Optional[Logger] = None) -> None:
        """Create the parser.

        Args:
            logger (Optional[Logger]): Logger instance.
        """
        self.logger = logger if logger else getLogger(__name__)

    ############################
    # Internal Helpers Methods #
    ############################

    def _decision(self, action: str, tail: str) -> JsonTypes.Object:
        """Return the decision of one action and the words that follow it.

        Args:
            action (str): The action, the word after ``/contract``.
            tail (str): The words after the action.

        Returns:
            JsonTypes.Object: ``action`` and ``comment``, with ``version`` for an approval and ``subject`` for an
            accepted gap.
        """
        match action:
            case "approve":
                words = tail.split()
                number = words[0] if words else ""
                return {"action": action, "version": int(number) if number.isdigit() else None, "comment": ""}
            case "accept-gap":
                words = tail.split(None, 1)
                subject = words[0] if words else ""
                return {"action": action, "subject": subject, "comment": words[1].strip() if len(words) > 1 else ""}
            case _:
                return {"action": action, "comment": tail}

    ############################
    # Publicly Exposed Methods #
    ############################

    def parse(self, text: str) -> Optional[JsonTypes.Object]:
        """Read the first ``/contract`` line of a comment into a decision, without its actor and ticket data.

        Args:
            text (str): The comment's text.

        Returns:
            Optional[JsonTypes.Object]: The decision, or None when the comment holds no ``/contract`` line.
        """
        for line in text.splitlines():
            parts: List[str] = line.strip().split(None, 2)
            if len(parts) < 2 or parts[0] != self.PREFIX:
                continue
            decision = self._decision(parts[1], parts[2].strip() if len(parts) > 2 else "")
            self.logger.debug("The comment asks for %s.", parts[1])
            return decision
        self.logger.info("The comment holds no %s command.", self.PREFIX)
        return None
